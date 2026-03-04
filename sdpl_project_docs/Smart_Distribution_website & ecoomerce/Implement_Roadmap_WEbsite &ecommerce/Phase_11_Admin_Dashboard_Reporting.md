# Phase 11: Admin Dashboard & Reporting System

**Duration:** Week 12 (5 days, 40 hours)
**Target Completion:** End of Week 12
**Module Name:** `sd_admin_dashboard`
**Odoo Version:** 19 CE
**Currency:** BDT (Bangladeshi Taka)

---

## Phase Overview

### Objective

Build a comprehensive Odoo 19 CE admin dashboard providing real-time business intelligence for Smart Distribution's multi-channel FMCG e-commerce operations in Bangladesh. The system covers KPI dashboards, sales analytics across D2C and 4 marketplaces (Foodpanda, Rokomari, Othoba, Chaldal), inventory reports, customer analytics, order fulfillment metrics, financial reports with Bangladesh VAT/AIT compliance, marketplace performance comparison, automated report scheduling, data export for BI tools, and dashboard performance optimization.

### Key Deliverables

- [ ] Real-time admin dashboard with KPI widgets (BDT currency)
- [ ] Multi-channel sales reports (D2C + 4 marketplaces)
- [ ] Inventory management reports with stock aging
- [ ] Customer analytics with CLV and segmentation
- [ ] Order fulfillment metrics with courier comparison
- [ ] Financial reports with VAT/AIT Bangladesh compliance
- [ ] Marketplace performance comparison dashboard
- [ ] Automated report scheduling via ir.cron
- [ ] Data export and BI tool integration (Power BI, Tableau)
- [ ] Dashboard performance optimization with caching and indexes

### Success Criteria

- Dashboard loads in under 2 seconds with 50,000+ orders
- All KPIs calculate accurately against raw database totals
- Reports generate correctly for all 5 channels
- VAT/AIT reports match Bangladesh NBR requirements
- Automated reports deliver on schedule via email
- Data exports work in CSV, Excel, JSON, and PDF formats
- Materialized views refresh within 15 minutes
- Role-based access control enforced on all reports

### Total Hours

**40 hours** across 10 milestones over 1 week

| Milestone | Title | Hours |
|-----------|-------|-------|
| 11.1 | Admin Dashboard Overview & KPIs | 5h |
| 11.2 | Sales Reports | 5h |
| 11.3 | Inventory Reports | 4h |
| 11.4 | Customer Analytics | 4h |
| 11.5 | Order Fulfillment Metrics | 4h |
| 11.6 | Financial Reports | 5h |
| 11.7 | Marketplace Performance Dashboard | 3h |
| 11.8 | Automated Report Scheduling | 3h |
| 11.9 | Data Export & BI Integration | 3h |
| 11.10 | Dashboard Performance Optimization | 4h |
| **Total** | | **40h** |

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 5 completed (Orders processing with sale.order pipeline)
- [ ] Phase 6-9 completed (All marketplace integrations operational)
- [ ] Phase 10 completed (Customer engagement tracking active)
- [ ] PostgreSQL 16+ with reporting extensions
- [ ] Redis 7+ installed for report caching
- [ ] Odoo 19 CE running with all sd_* custom modules
- [ ] Admin user roles configured (sale_manager, inventory_manager groups)
- [ ] sd_bangladesh_vat module installed with tax configuration

### Required Modules & Dependencies

```
sd_marketplace_connector   # Phase 6-9: marketplace order sync
sd_inventory_sync          # Phase 7: stock management
sd_courier_integration     # Phase 7: Pathao/Redx delivery data
sd_bangladesh_vat          # Phase 5: VAT/AIT tax configuration
sd_customer_engagement     # Phase 10: customer tracking
```

### Required Python Packages

```txt
# requirements.txt additions for Phase 11
openpyxl==3.1.5            # Excel report generation
xlsxwriter==3.2.0          # Advanced Excel formatting
redis==5.0.8               # Report caching
celery==5.4.0              # Background report processing
google-api-python-client==2.143.0  # Google Sheets export (optional)
```

### Required Knowledge

- Odoo 19 QWeb report engine and report actions
- PostgreSQL SQL views and materialized views
- Odoo dashboard actions and act_window
- ir.cron scheduled actions
- Python data aggregation with ORM read_group
- Redis caching patterns

---

## Milestones

---

### Milestone 11.1: Admin Dashboard Overview & KPIs

**Objective:** Build the main Odoo admin dashboard action with real-time KPI widgets showing today's orders, revenue in BDT, pending/processing orders, active products, low stock alerts, channel distribution pie chart, 30-day revenue trend line chart, top 5 products bar chart, customer acquisition stats, and quick action buttons. Auto-refresh every 5 minutes.

**Dependencies:**
- `sale.order` model with `sd_channel` field (from Phase 6-9)
- `product.template` with `qty_available` (Odoo stock module)
- `stock.quant` for inventory data
- `res.partner` with `customer_rank` for customer tracking

**Tasks:**

**Task 1:** Create the dashboard data provider transient model.

```python
# sd_admin_dashboard/models/dashboard_kpi.py
from odoo import models, fields, api
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class SdDashboardKpi(models.TransientModel):
    _name = 'sd.dashboard.kpi'
    _description = 'Smart Distribution Dashboard KPI Provider'

    @api.model
    def get_dashboard_data(self):
        """Return all KPI data for the main dashboard."""
        today_start = fields.Datetime.now().replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        today_end = fields.Datetime.now()

        return {
            'today_orders': self._count_today_orders(today_start, today_end),
            'today_revenue_bdt': self._sum_today_revenue(today_start, today_end),
            'pending_orders': self._count_by_state('draft'),
            'processing_orders': self._count_by_state('sale'),
            'active_products': self._count_active_products(),
            'low_stock_alerts': self._count_low_stock(),
            'channel_distribution': self._get_channel_distribution(today_start, today_end),
            'revenue_trend_30d': self._get_revenue_trend_30d(),
            'top_5_products': self._get_top_products(today_start - timedelta(days=30), today_end, 5),
            'new_customers_week': self._count_new_customers(today_start - timedelta(days=7), today_end),
            'new_customers_month': self._count_new_customers(today_start - timedelta(days=30), today_end),
        }

    def _count_today_orders(self, date_from, date_to):
        return self.env['sale.order'].search_count([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ['sale', 'done']),
        ])

    def _sum_today_revenue(self, date_from, date_to):
        orders = self.env['sale.order'].search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ['sale', 'done']),
        ])
        return sum(orders.mapped('amount_total'))

    def _count_by_state(self, state):
        return self.env['sale.order'].search_count([('state', '=', state)])

    def _count_active_products(self):
        return self.env['product.template'].search_count([
            ('sale_ok', '=', True),
            ('active', '=', True),
        ])

    def _count_low_stock(self):
        """Products where qty_available <= reorder point (default 10)."""
        self.env.cr.execute("""
            SELECT COUNT(*) FROM product_template pt
            JOIN product_product pp ON pp.product_tmpl_id = pt.id
            JOIN stock_quant sq ON sq.product_id = pp.id
            WHERE pt.sale_ok = TRUE AND pt.active = TRUE
            GROUP BY pp.id
            HAVING SUM(sq.quantity - sq.reserved_quantity) <= 10
        """)
        rows = self.env.cr.fetchall()
        return len(rows) if rows else 0

    def _get_channel_distribution(self, date_from, date_to):
        """Pie chart data: orders per channel."""
        self.env.cr.execute("""
            SELECT COALESCE(sd_channel, 'D2C') AS channel,
                   COUNT(*) AS order_count,
                   SUM(amount_total) AS revenue
            FROM sale_order
            WHERE state IN ('sale', 'done')
              AND date_order >= %s AND date_order <= %s
            GROUP BY sd_channel
            ORDER BY revenue DESC
        """, (date_from, date_to))
        return self.env.cr.dictfetchall()

    def _get_revenue_trend_30d(self):
        """Line chart data: daily revenue for last 30 days."""
        date_from = fields.Datetime.now() - timedelta(days=30)
        self.env.cr.execute("""
            SELECT date_order::date AS order_date,
                   SUM(amount_total) AS daily_revenue
            FROM sale_order
            WHERE state IN ('sale', 'done')
              AND date_order >= %s
            GROUP BY date_order::date
            ORDER BY order_date
        """, (date_from,))
        return self.env.cr.dictfetchall()

    def _get_top_products(self, date_from, date_to, limit):
        """Bar chart data: top N products by revenue."""
        self.env.cr.execute("""
            SELECT pt.name->>'en_US' AS product_name,
                   SUM(sol.price_subtotal) AS revenue,
                   SUM(sol.product_uom_qty) AS qty_sold
            FROM sale_order_line sol
            JOIN sale_order so ON sol.order_id = so.id
            JOIN product_product pp ON sol.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            WHERE so.state IN ('sale', 'done')
              AND so.date_order >= %s AND so.date_order <= %s
            GROUP BY pt.id, pt.name
            ORDER BY revenue DESC
            LIMIT %s
        """, (date_from, date_to, limit))
        return self.env.cr.dictfetchall()

    def _count_new_customers(self, date_from, date_to):
        return self.env['res.partner'].search_count([
            ('customer_rank', '>', 0),
            ('create_date', '>=', date_from),
            ('create_date', '<=', date_to),
        ])
```

**Task 2:** Create the dashboard QWeb template with KPI cards and chart placeholders.

```xml
<!-- sd_admin_dashboard/views/dashboard_templates.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <template id="sd_dashboard_main" name="SD Admin Dashboard">
        <div class="sd-dashboard-container o_action">
            <div class="row g-3 mb-4">
                <!-- KPI Card: Today's Orders -->
                <div class="col-lg-3 col-md-6">
                    <div class="card sd-kpi-card bg-primary text-white">
                        <div class="card-body">
                            <h6 class="card-title">Today's Orders</h6>
                            <h2 class="kpi-value" id="kpi_today_orders">0</h2>
                        </div>
                    </div>
                </div>
                <!-- KPI Card: Today's Revenue -->
                <div class="col-lg-3 col-md-6">
                    <div class="card sd-kpi-card bg-success text-white">
                        <div class="card-body">
                            <h6 class="card-title">Today's Revenue</h6>
                            <h2 class="kpi-value" id="kpi_today_revenue">৳0</h2>
                        </div>
                    </div>
                </div>
                <!-- KPI Card: Pending Orders -->
                <div class="col-lg-3 col-md-6">
                    <div class="card sd-kpi-card bg-warning text-dark">
                        <div class="card-body">
                            <h6 class="card-title">Pending Orders</h6>
                            <h2 class="kpi-value" id="kpi_pending">0</h2>
                        </div>
                    </div>
                </div>
                <!-- KPI Card: Low Stock Alerts -->
                <div class="col-lg-3 col-md-6">
                    <div class="card sd-kpi-card bg-danger text-white">
                        <div class="card-body">
                            <h6 class="card-title">Low Stock Alerts</h6>
                            <h2 class="kpi-value" id="kpi_low_stock">0</h2>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Charts Row -->
            <div class="row g-3 mb-4">
                <div class="col-lg-4">
                    <div class="card"><div class="card-body">
                        <h6>Channel Distribution</h6>
                        <canvas id="chart_channel_pie"></canvas>
                    </div></div>
                </div>
                <div class="col-lg-8">
                    <div class="card"><div class="card-body">
                        <h6>Revenue Trend (Last 30 Days) - BDT</h6>
                        <canvas id="chart_revenue_trend"></canvas>
                    </div></div>
                </div>
            </div>

            <!-- Top Products + Quick Actions -->
            <div class="row g-3 mb-4">
                <div class="col-lg-6">
                    <div class="card"><div class="card-body">
                        <h6>Top 5 Products by Revenue</h6>
                        <canvas id="chart_top_products"></canvas>
                    </div></div>
                </div>
                <div class="col-lg-6">
                    <div class="card"><div class="card-body">
                        <h6>Quick Actions</h6>
                        <a class="btn btn-primary m-1" href="/web#action=sale.action_quotations_with_onboarding">Process Orders</a>
                        <a class="btn btn-info m-1" href="/web#action=stock.action_stock_inventory">Check Inventory</a>
                        <a class="btn btn-secondary m-1" href="/web#action=sd_marketplace_connector.action_sync_status">Sync Status</a>
                        <hr/>
                        <h6>New Customers</h6>
                        <p>This Week: <strong id="kpi_new_cust_week">0</strong> |
                           This Month: <strong id="kpi_new_cust_month">0</strong></p>
                    </div></div>
                </div>
            </div>
        </div>
    </template>
</odoo>
```

**Task 3:** Create the OWL JavaScript component to load data and render charts.

```javascript
/** @odoo-module **/
// sd_admin_dashboard/static/src/js/dashboard.js
import { Component, onWillStart, onMounted, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { loadJS } from "@web/core/assets";

export class SdDashboard extends Component {
    setup() {
        this.orm = useService("orm");
        this.state = useState({ data: {} });

        onWillStart(async () => {
            await loadJS("/sd_admin_dashboard/static/lib/chart.js/chart.umd.min.js");
            await this._fetchData();
        });

        onMounted(() => {
            this._renderCharts();
            // Auto-refresh every 5 minutes (300000 ms)
            this._refreshInterval = setInterval(async () => {
                await this._fetchData();
                this._renderCharts();
            }, 300000);
        });
    }

    async _fetchData() {
        this.state.data = await this.orm.call(
            "sd.dashboard.kpi", "get_dashboard_data", []
        );
    }

    _renderCharts() {
        const d = this.state.data;
        if (!d.channel_distribution) return;

        // Channel pie chart
        new Chart(document.getElementById("chart_channel_pie"), {
            type: "pie",
            data: {
                labels: d.channel_distribution.map(c => c.channel),
                datasets: [{
                    data: d.channel_distribution.map(c => c.order_count),
                    backgroundColor: ["#3b82f6","#ef4444","#22c55e","#f59e0b","#8b5cf6"],
                }],
            },
        });

        // Revenue trend line chart
        new Chart(document.getElementById("chart_revenue_trend"), {
            type: "line",
            data: {
                labels: d.revenue_trend_30d.map(r => r.order_date),
                datasets: [{
                    label: "Revenue (BDT)",
                    data: d.revenue_trend_30d.map(r => r.daily_revenue),
                    borderColor: "#3b82f6",
                    fill: false,
                }],
            },
        });

        // Top 5 products bar chart
        new Chart(document.getElementById("chart_top_products"), {
            type: "bar",
            data: {
                labels: d.top_5_products.map(p => p.product_name),
                datasets: [{
                    label: "Revenue (BDT)",
                    data: d.top_5_products.map(p => p.revenue),
                    backgroundColor: "#22c55e",
                }],
            },
            options: { indexAxis: "y" },
        });
    }

    willUnmount() {
        clearInterval(this._refreshInterval);
    }
}

SdDashboard.template = "sd_admin_dashboard.DashboardMain";
registry.category("actions").add("sd_admin_dashboard.dashboard", SdDashboard);
```

**Task 4:** Register the dashboard action in Odoo.

```xml
<!-- sd_admin_dashboard/views/dashboard_action.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="action_sd_dashboard" model="ir.actions.client">
        <field name="name">Smart Distribution Dashboard</field>
        <field name="tag">sd_admin_dashboard.dashboard</field>
        <field name="target">main</field>
    </record>

    <menuitem id="menu_sd_dashboard_root"
              name="SD Dashboard"
              action="action_sd_dashboard"
              sequence="1"
              web_icon="sd_admin_dashboard,static/description/icon.png"
              groups="sales_team.group_sale_manager"/>
</odoo>
```

**Task 5:** Create the module manifest.

```python
# sd_admin_dashboard/__manifest__.py
{
    'name': 'Smart Distribution Admin Dashboard',
    'version': '19.0.1.0.0',
    'category': 'Sales/Reporting',
    'summary': 'Admin dashboard with KPIs, reports, and BI for FMCG e-commerce Bangladesh',
    'author': 'Smart Distribution',
    'depends': [
        'sale', 'stock', 'account',
        'sd_marketplace_connector',
        'sd_inventory_sync',
        'sd_courier_integration',
        'sd_bangladesh_vat',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/dashboard_action.xml',
        'views/dashboard_templates.xml',
        'report/sales_report_views.xml',
        'report/inventory_report_views.xml',
        'report/financial_report_views.xml',
        'data/cron_jobs.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sd_admin_dashboard/static/src/js/dashboard.js',
            'sd_admin_dashboard/static/src/css/dashboard.css',
            'sd_admin_dashboard/static/lib/chart.js/chart.umd.min.js',
        ],
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
```

**Task 6:** Create security access rules.

```csv
# sd_admin_dashboard/security/ir.model.access.csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_sd_dashboard_kpi_manager,sd.dashboard.kpi.manager,model_sd_dashboard_kpi,sales_team.group_sale_manager,1,1,1,0
access_sd_dashboard_kpi_user,sd.dashboard.kpi.user,model_sd_dashboard_kpi,sales_team.group_sale_salesman,1,0,0,0
```

**Task 7:** Add BDT currency formatting helper.

```python
# sd_admin_dashboard/models/bdt_formatter.py
from odoo import models, api


class BdtFormatter(models.AbstractModel):
    _name = 'sd.bdt.formatter'
    _description = 'BDT Currency Formatter'

    @api.model
    def format_bdt(self, amount):
        """Format amount in Bangladeshi Taka with ৳ symbol."""
        if amount >= 10000000:  # 1 crore
            return f"৳{amount / 10000000:.2f} Cr"
        elif amount >= 100000:  # 1 lakh
            return f"৳{amount / 100000:.2f} L"
        return f"৳{amount:,.2f}"
```

**Task 8:** Create dashboard CSS styles.

```css
/* sd_admin_dashboard/static/src/css/dashboard.css */
.sd-dashboard-container { padding: 20px; background: #f8f9fa; }
.sd-kpi-card { border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); transition: transform 0.2s; }
.sd-kpi-card:hover { transform: translateY(-2px); }
.kpi-value { font-size: 2.2rem; font-weight: 700; }
.sd-dashboard-container .card { border-radius: 12px; border: none; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
```

**Technologies:**
| Technology | Version | Purpose |
|---|---|---|
| Odoo 19 CE | 19.0 | Backend framework, ORM, actions |
| OWL (Odoo Web Library) | 2.x | Frontend dashboard component |
| Chart.js | 4.4.x | Pie, line, and bar charts |
| PostgreSQL | 16+ | SQL aggregation queries |
| Python | 3.12+ | Backend data provider |

**Time Estimate:** 5 hours

**Success Criteria:**
- Dashboard action loads under 2 seconds
- All 6 KPI cards display accurate numbers matching database
- Channel distribution pie chart renders all active channels
- Revenue trend line chart shows 30 days of data points
- Top 5 products bar chart matches sales order line totals
- Customer acquisition counts match res.partner create_date records
- Quick action buttons navigate to correct Odoo views
- Auto-refresh triggers every 5 minutes without page reload
- BDT (৳) currency symbol displays correctly

**Validation Steps:**

```bash
# 1. Install the module
cd /opt/odoo19
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Verify model is registered
./odoo-bin shell -c odoo.conf <<< "print(env['sd.dashboard.kpi'].get_dashboard_data())"

# 3. Verify dashboard action loads
# Navigate to: Settings > Technical > Actions > Client Actions
# Search for "Smart Distribution Dashboard"
# Click to test it opens correctly

# 4. Test KPI accuracy against raw SQL
psql -d smart_distribution -c "
  SELECT COUNT(*), SUM(amount_total)
  FROM sale_order
  WHERE state IN ('sale','done')
    AND date_order::date = CURRENT_DATE;
"

# 5. Verify auto-refresh: open browser console, wait 5 min, confirm XHR call
```

**Troubleshooting Tips:**
- **Dashboard blank / no data:** Ensure `sd_channel` field exists on `sale.order`. If migrating from older phases, run: `ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS sd_channel VARCHAR(50) DEFAULT 'D2C';`
- **Chart.js not loading:** Verify `chart.umd.min.js` is in `static/lib/chart.js/`. Run `./odoo-bin --dev=assets` to force asset recompilation.
- **Access denied error:** Confirm current user belongs to `sales_team.group_sale_manager` group. Check `ir.model.access.csv` is loaded.
- **Slow KPI queries:** Add index: `CREATE INDEX idx_sale_order_date_state ON sale_order(date_order, state);`
- **BDT symbol not rendering:** Ensure UTF-8 encoding in all templates. Check `<meta charset="UTF-8">` in page header.

---

### Milestone 11.2: Sales Reports

**Objective:** Build comprehensive sales reporting with SQL views for multi-channel analysis (D2C, Foodpanda, Rokomari, Othoba, Chaldal), product category breakdown, date range filters, trend graphs with period comparison, AOV by channel, conversion rate tracking, Excel/PDF export, top 20 products, and sales by payment method (bKash, Nagad, SSLCommerz, COD).

**Dependencies:**

- Milestone 11.1 completed (dashboard framework)
- `sale.order` with `sd_channel` and `sd_payment_method` fields
- `product.category` configured with FMCG categories (Baby Care, Adult Care, Household, Food, Oral Care, Medical)
- `sale.order.line` populated with confirmed orders

**Tasks:**

**Task 1:** Create the SQL view for channel-wise sales reporting.

```python
# sd_admin_dashboard/report/sd_sales_by_channel.py
from odoo import models, fields, tools


class SdSalesByChannel(models.Model):
    _name = 'sd.sales.by.channel'
    _description = 'Sales by Channel Report'
    _auto = False
    _order = 'date_order desc'

    date_order = fields.Date('Order Date', readonly=True)
    sd_channel = fields.Char('Sales Channel', readonly=True)
    partner_id = fields.Many2one('res.partner', 'Customer', readonly=True)
    order_count = fields.Integer('# Orders', readonly=True)
    total_revenue = fields.Float('Revenue (BDT)', readonly=True)
    total_qty = fields.Float('Qty Sold', readonly=True)
    avg_order_value = fields.Float('AOV (BDT)', readonly=True)
    sd_payment_method = fields.Char('Payment Method', readonly=True)
    state = fields.Selection([
        ('draft', 'Draft'), ('sale', 'Confirmed'), ('done', 'Done'),
        ('cancel', 'Cancelled'),
    ], 'Status', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    row_number() OVER () AS id,
                    so.date_order::date AS date_order,
                    COALESCE(so.sd_channel, 'D2C') AS sd_channel,
                    so.partner_id,
                    COUNT(so.id) AS order_count,
                    SUM(so.amount_total) AS total_revenue,
                    SUM(sol.product_uom_qty) AS total_qty,
                    CASE WHEN COUNT(so.id) > 0
                         THEN SUM(so.amount_total) / COUNT(so.id)
                         ELSE 0 END AS avg_order_value,
                    COALESCE(so.sd_payment_method, 'COD') AS sd_payment_method,
                    so.state
                FROM sale_order so
                LEFT JOIN sale_order_line sol ON sol.order_id = so.id
                WHERE so.state IN ('sale', 'done')
                GROUP BY so.date_order::date, so.sd_channel, so.partner_id,
                         so.sd_payment_method, so.state
            )
        """ % self._table)
```

**Task 2:** Create the SQL view for sales by product category.

```python
# sd_admin_dashboard/report/sd_sales_by_category.py
from odoo import models, fields, tools


class SdSalesByCategory(models.Model):
    _name = 'sd.sales.by.category'
    _description = 'Sales by Product Category Report'
    _auto = False
    _order = 'total_revenue desc'

    date_order = fields.Date('Order Date', readonly=True)
    categ_id = fields.Many2one('product.category', 'Category', readonly=True)
    sd_channel = fields.Char('Channel', readonly=True)
    product_count = fields.Integer('# Products', readonly=True)
    total_qty = fields.Float('Qty Sold', readonly=True)
    total_revenue = fields.Float('Revenue (BDT)', readonly=True)
    avg_unit_price = fields.Float('Avg Price (BDT)', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    row_number() OVER () AS id,
                    so.date_order::date AS date_order,
                    pt.categ_id,
                    COALESCE(so.sd_channel, 'D2C') AS sd_channel,
                    COUNT(DISTINCT pp.id) AS product_count,
                    SUM(sol.product_uom_qty) AS total_qty,
                    SUM(sol.price_subtotal) AS total_revenue,
                    CASE WHEN SUM(sol.product_uom_qty) > 0
                         THEN SUM(sol.price_subtotal) / SUM(sol.product_uom_qty)
                         ELSE 0 END AS avg_unit_price
                FROM sale_order_line sol
                JOIN sale_order so ON sol.order_id = so.id
                JOIN product_product pp ON sol.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                WHERE so.state IN ('sale', 'done')
                GROUP BY so.date_order::date, pt.categ_id, so.sd_channel
            )
        """ % self._table)
```

**Task 3:** Register SQL view models and create Odoo tree/pivot/graph views.

```xml
<!-- sd_admin_dashboard/report/sales_report_views.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Sales by Channel: Tree View -->
    <record id="view_sd_sales_channel_tree" model="ir.ui.view">
        <field name="name">sd.sales.by.channel.tree</field>
        <field name="model">sd.sales.by.channel</field>
        <field name="arch" type="xml">
            <tree string="Sales by Channel" create="false" edit="false">
                <field name="date_order"/>
                <field name="sd_channel"/>
                <field name="order_count" sum="Total Orders"/>
                <field name="total_revenue" sum="Total Revenue (BDT)" widget="monetary"/>
                <field name="avg_order_value" widget="monetary"/>
                <field name="sd_payment_method"/>
            </tree>
        </field>
    </record>

    <!-- Sales by Channel: Pivot View -->
    <record id="view_sd_sales_channel_pivot" model="ir.ui.view">
        <field name="name">sd.sales.by.channel.pivot</field>
        <field name="model">sd.sales.by.channel</field>
        <field name="arch" type="xml">
            <pivot string="Sales by Channel">
                <field name="sd_channel" type="row"/>
                <field name="date_order" type="col" interval="month"/>
                <field name="total_revenue" type="measure"/>
                <field name="order_count" type="measure"/>
                <field name="avg_order_value" type="measure"/>
            </pivot>
        </field>
    </record>

    <!-- Sales by Channel: Graph View -->
    <record id="view_sd_sales_channel_graph" model="ir.ui.view">
        <field name="name">sd.sales.by.channel.graph</field>
        <field name="model">sd.sales.by.channel</field>
        <field name="arch" type="xml">
            <graph string="Sales by Channel" type="bar">
                <field name="sd_channel" type="row"/>
                <field name="total_revenue" type="measure"/>
            </graph>
        </field>
    </record>

    <!-- Sales by Channel: Search View with date filters -->
    <record id="view_sd_sales_channel_search" model="ir.ui.view">
        <field name="name">sd.sales.by.channel.search</field>
        <field name="model">sd.sales.by.channel</field>
        <field name="arch" type="xml">
            <search string="Sales Search">
                <field name="sd_channel"/>
                <field name="sd_payment_method"/>
                <filter name="today" string="Today" domain="[('date_order','=',context_today().strftime('%Y-%m-%d'))]"/>
                <filter name="last_7" string="Last 7 Days" domain="[('date_order','>=', (context_today()-datetime.timedelta(days=7)).strftime('%Y-%m-%d'))]"/>
                <filter name="last_30" string="Last 30 Days" domain="[('date_order','>=', (context_today()-datetime.timedelta(days=30)).strftime('%Y-%m-%d'))]"/>
                <separator/>
                <filter name="group_channel" string="By Channel" context="{'group_by': 'sd_channel'}"/>
                <filter name="group_payment" string="By Payment" context="{'group_by': 'sd_payment_method'}"/>
                <filter name="group_month" string="By Month" context="{'group_by': 'date_order:month'}"/>
            </search>
        </field>
    </record>

    <!-- Sales by Channel: Action -->
    <record id="action_sd_sales_by_channel" model="ir.actions.act_window">
        <field name="name">Sales by Channel</field>
        <field name="res_model">sd.sales.by.channel</field>
        <field name="view_mode">pivot,graph,tree</field>
        <field name="search_view_id" ref="view_sd_sales_channel_search"/>
        <field name="context">{'search_default_last_30': 1}</field>
    </record>

    <!-- Sales by Category: Action -->
    <record id="action_sd_sales_by_category" model="ir.actions.act_window">
        <field name="name">Sales by Category</field>
        <field name="res_model">sd.sales.by.category</field>
        <field name="view_mode">pivot,graph,tree</field>
    </record>

    <!-- Menu Items -->
    <menuitem id="menu_sd_reports" name="SD Reports"
              parent="menu_sd_dashboard_root" sequence="10"/>
    <menuitem id="menu_sd_sales_reports" name="Sales Reports"
              parent="menu_sd_reports" sequence="1"/>
    <menuitem id="menu_sd_sales_by_channel" name="Sales by Channel"
              parent="menu_sd_sales_reports" action="action_sd_sales_by_channel" sequence="1"/>
    <menuitem id="menu_sd_sales_by_category" name="Sales by Category"
              parent="menu_sd_sales_reports" action="action_sd_sales_by_category" sequence="2"/>
</odoo>
```

**Task 4:** Create the sales trend comparison model (current vs previous period).

```python
# sd_admin_dashboard/models/sales_trend.py
from odoo import models, fields, api
from datetime import timedelta
import logging

_logger = logging.getLogger(__name__)


class SdSalesTrend(models.TransientModel):
    _name = 'sd.sales.trend'
    _description = 'Sales Trend with Period Comparison'

    @api.model
    def get_trend_data(self, period='daily', days=30):
        """Get sales trend with comparison to previous period.
        period: 'daily', 'weekly', 'monthly'
        """
        now = fields.Datetime.now()
        current_start = now - timedelta(days=days)
        prev_start = current_start - timedelta(days=days)

        trunc_map = {'daily': 'day', 'weekly': 'week', 'monthly': 'month'}
        trunc = trunc_map.get(period, 'day')

        self.env.cr.execute("""
            WITH current_period AS (
                SELECT date_trunc(%s, date_order) AS period_date,
                       SUM(amount_total) AS revenue,
                       COUNT(*) AS orders
                FROM sale_order
                WHERE state IN ('sale', 'done')
                  AND date_order >= %s AND date_order <= %s
                GROUP BY date_trunc(%s, date_order)
            ),
            previous_period AS (
                SELECT date_trunc(%s, date_order) AS period_date,
                       SUM(amount_total) AS revenue,
                       COUNT(*) AS orders
                FROM sale_order
                WHERE state IN ('sale', 'done')
                  AND date_order >= %s AND date_order < %s
                GROUP BY date_trunc(%s, date_order)
            )
            SELECT
                cp.period_date,
                cp.revenue AS current_revenue,
                cp.orders AS current_orders,
                pp.revenue AS prev_revenue,
                pp.orders AS prev_orders
            FROM current_period cp
            LEFT JOIN previous_period pp
                ON cp.period_date - INTERVAL '%s days' = pp.period_date
            ORDER BY cp.period_date
        """, (trunc, current_start, now, trunc,
              trunc, prev_start, current_start, trunc, days))
        return self.env.cr.dictfetchall()

    @api.model
    def get_conversion_rate(self, days=30):
        """Conversion rate: confirmed orders / total website visits."""
        now = fields.Datetime.now()
        date_from = now - timedelta(days=days)
        confirmed = self.env['sale.order'].search_count([
            ('state', 'in', ['sale', 'done']),
            ('date_order', '>=', date_from),
        ])
        # Draft + cancelled represent abandoned
        total_attempts = self.env['sale.order'].search_count([
            ('create_date', '>=', date_from),
        ])
        if total_attempts == 0:
            return 0.0
        return round((confirmed / total_attempts) * 100, 2)
```

**Task 5:** Build top 20 products by revenue report.

```python
# sd_admin_dashboard/models/top_products_report.py
from odoo import models, fields, api
from datetime import timedelta


class SdTopProductsReport(models.TransientModel):
    _name = 'sd.top.products.report'
    _description = 'Top Products by Revenue'

    @api.model
    def get_top_products(self, days=30, limit=20):
        """Top N products by revenue over given days."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                pt.id AS product_tmpl_id,
                pt.name->>'en_US' AS product_name,
                pc.name->>'en_US' AS category_name,
                SUM(sol.product_uom_qty) AS qty_sold,
                SUM(sol.price_subtotal) AS revenue,
                COUNT(DISTINCT so.id) AS order_count,
                CASE WHEN SUM(sol.product_uom_qty) > 0
                     THEN SUM(sol.price_subtotal) / SUM(sol.product_uom_qty)
                     ELSE 0 END AS avg_selling_price
            FROM sale_order_line sol
            JOIN sale_order so ON sol.order_id = so.id
            JOIN product_product pp ON sol.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            LEFT JOIN product_category pc ON pt.categ_id = pc.id
            WHERE so.state IN ('sale', 'done')
              AND so.date_order >= %s
            GROUP BY pt.id, pt.name, pc.name
            ORDER BY revenue DESC
            LIMIT %s
        """, (date_from, limit))
        return self.env.cr.dictfetchall()
```

**Task 6:** Create sales by payment method report.

```python
# sd_admin_dashboard/models/sales_payment_method.py
from odoo import models, fields, api
from datetime import timedelta


class SdSalesPaymentMethod(models.TransientModel):
    _name = 'sd.sales.payment.method'
    _description = 'Sales by Payment Method'

    @api.model
    def get_payment_breakdown(self, days=30):
        """Sales breakdown by payment method: bKash, Nagad, SSLCommerz, COD."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(sd_payment_method, 'COD') AS payment_method,
                COUNT(*) AS order_count,
                SUM(amount_total) AS total_revenue,
                ROUND(AVG(amount_total), 2) AS avg_order_value,
                ROUND(
                    COUNT(*)::numeric / NULLIF(SUM(COUNT(*)) OVER (), 0) * 100, 2
                ) AS percentage
            FROM sale_order
            WHERE state IN ('sale', 'done')
              AND date_order >= %s
            GROUP BY sd_payment_method
            ORDER BY total_revenue DESC
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Task 7:** Build Excel export action for sales reports.

```python
# sd_admin_dashboard/wizard/sales_report_export.py
import io
from odoo import models, fields, api
from datetime import timedelta

try:
    import xlsxwriter
except ImportError:
    xlsxwriter = None


class SdSalesReportExport(models.TransientModel):
    _name = 'sd.sales.report.export'
    _description = 'Export Sales Report to Excel'

    date_from = fields.Date('From', required=True,
                            default=lambda self: fields.Date.today() - timedelta(days=30))
    date_to = fields.Date('To', required=True,
                          default=fields.Date.today)
    channel_filter = fields.Selection([
        ('all', 'All Channels'), ('D2C', 'D2C Website'),
        ('foodpanda', 'Foodpanda'), ('rokomari', 'Rokomari'),
        ('othoba', 'Othoba'), ('chaldal', 'Chaldal'),
    ], default='all', string='Channel')
    export_file = fields.Binary('Download', readonly=True)
    export_filename = fields.Char('Filename', readonly=True)

    def action_export_xlsx(self):
        """Generate Excel file and attach for download."""
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('Sales Report')

        # Header format
        hdr_fmt = workbook.add_format({'bold': True, 'bg_color': '#4472C4',
                                        'font_color': 'white', 'border': 1})
        bdt_fmt = workbook.add_format({'num_format': '৳#,##0.00', 'border': 1})
        cell_fmt = workbook.add_format({'border': 1})

        headers = ['Date', 'Channel', 'Payment Method', 'Orders', 'Revenue (BDT)', 'AOV (BDT)']
        for col, h in enumerate(headers):
            sheet.write(0, col, h, hdr_fmt)

        # Query data
        domain = [
            ('date_order', '>=', self.date_from),
            ('date_order', '<=', self.date_to),
        ]
        if self.channel_filter != 'all':
            domain.append(('sd_channel', '=', self.channel_filter))

        records = self.env['sd.sales.by.channel'].search(domain, order='date_order desc')

        for row, rec in enumerate(records, start=1):
            sheet.write(row, 0, str(rec.date_order), cell_fmt)
            sheet.write(row, 1, rec.sd_channel, cell_fmt)
            sheet.write(row, 2, rec.sd_payment_method, cell_fmt)
            sheet.write(row, 3, rec.order_count, cell_fmt)
            sheet.write(row, 4, rec.total_revenue, bdt_fmt)
            sheet.write(row, 5, rec.avg_order_value, bdt_fmt)

        sheet.set_column('A:F', 18)
        workbook.close()

        import base64
        self.export_file = base64.b64encode(output.getvalue())
        self.export_filename = f"sales_report_{self.date_from}_{self.date_to}.xlsx"

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sd.sales.report.export',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }
```

**Task 8:** Create QWeb PDF report for sales summary.

```xml
<!-- sd_admin_dashboard/report/sales_pdf_report.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <report id="report_sd_sales_summary"
            model="sd.sales.by.channel"
            string="Sales Summary PDF"
            report_type="qweb-pdf"
            name="sd_admin_dashboard.report_sales_summary_template"
            file="sd_admin_dashboard.report_sales_summary"/>

    <template id="report_sales_summary_template">
        <t t-call="web.html_container">
            <t t-call="web.external_layout">
                <div class="page">
                    <h2>Smart Distribution - Sales Summary Report</h2>
                    <p>Generated: <span t-esc="context_timestamp(datetime.datetime.now()).strftime('%Y-%m-%d %H:%M')"/></p>
                    <p>Currency: BDT (Bangladeshi Taka)</p>

                    <table class="table table-sm table-bordered">
                        <thead>
                            <tr>
                                <th>Date</th>
                                <th>Channel</th>
                                <th>Orders</th>
                                <th>Revenue (BDT)</th>
                                <th>AOV (BDT)</th>
                                <th>Payment</th>
                            </tr>
                        </thead>
                        <tbody>
                            <t t-foreach="docs" t-as="rec">
                                <tr>
                                    <td><t t-esc="rec.date_order"/></td>
                                    <td><t t-esc="rec.sd_channel"/></td>
                                    <td><t t-esc="rec.order_count"/></td>
                                    <td class="text-end"><t t-esc="'৳{:,.2f}'.format(rec.total_revenue)"/></td>
                                    <td class="text-end"><t t-esc="'৳{:,.2f}'.format(rec.avg_order_value)"/></td>
                                    <td><t t-esc="rec.sd_payment_method"/></td>
                                </tr>
                            </t>
                        </tbody>
                    </table>
                </div>
            </t>
        </t>
    </template>
</odoo>
```

**Task 9:** Add security access for all new report models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_sales_channel_manager,sd.sales.by.channel.manager,model_sd_sales_by_channel,sales_team.group_sale_manager,1,0,0,0
access_sd_sales_category_manager,sd.sales.by.category.manager,model_sd_sales_by_category,sales_team.group_sale_manager,1,0,0,0
access_sd_sales_trend_manager,sd.sales.trend.manager,model_sd_sales_trend,sales_team.group_sale_manager,1,1,1,0
access_sd_top_products_manager,sd.top.products.report.manager,model_sd_top_products_report,sales_team.group_sale_manager,1,1,1,0
access_sd_sales_payment_manager,sd.sales.payment.method.manager,model_sd_sales_payment_method,sales_team.group_sale_manager,1,1,1,0
access_sd_sales_export_manager,sd.sales.report.export.manager,model_sd_sales_report_export,sales_team.group_sale_manager,1,1,1,0
```

**Task 10:** Create conversion rate tracking with order funnel.

```python
# sd_admin_dashboard/models/conversion_tracker.py
from odoo import models, fields, api
from datetime import timedelta


class SdConversionTracker(models.TransientModel):
    _name = 'sd.conversion.tracker'
    _description = 'Sales Conversion Rate Tracker'

    @api.model
    def get_funnel_data(self, days=30):
        """Order funnel: draft -> confirmed -> shipped -> delivered."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(sd_channel, 'D2C') AS channel,
                COUNT(*) FILTER (WHERE state != 'cancel') AS total_orders,
                COUNT(*) FILTER (WHERE state IN ('sale','done')) AS confirmed,
                COUNT(*) FILTER (WHERE state = 'done') AS completed,
                COUNT(*) FILTER (WHERE state = 'cancel') AS cancelled,
                ROUND(
                    COUNT(*) FILTER (WHERE state IN ('sale','done'))::numeric
                    / NULLIF(COUNT(*), 0) * 100, 2
                ) AS confirmation_rate
            FROM sale_order
            WHERE create_date >= %s
            GROUP BY sd_channel
            ORDER BY total_orders DESC
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | SQL views, report engine, act_window |
| PostgreSQL | 16+ | CREATE VIEW, date_trunc, window functions |
| XlsxWriter | 3.2.0 | Excel report generation with BDT formatting |
| QWeb | 19.0 | PDF report template rendering |
| Python | 3.12+ | Data aggregation and export logic |

**Time Estimate:** 5 hours

**Success Criteria:**

- Sales by Channel pivot shows all 5 channels with correct revenue totals
- Sales by Category breaks down into 6 FMCG categories
- Date range filters (today, 7d, 30d, custom) produce correct subsets
- Sales trend graph shows current vs previous period comparison
- AOV calculated correctly per channel (total revenue / order count)
- Conversion rate percentage matches manual calculation
- Excel export downloads valid .xlsx with BDT formatting
- PDF report renders with proper table layout and ৳ symbol
- Top 20 products list matches ORDER BY revenue DESC from raw SQL
- Payment method breakdown covers bKash, Nagad, SSLCommerz, COD

**Validation Steps:**

```bash
# 1. Update module to load new SQL views
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Verify SQL view exists in PostgreSQL
psql -d smart_distribution -c "\dv sd_sales_by_channel"

# 3. Test channel report data
psql -d smart_distribution -c "
  SELECT sd_channel, SUM(total_revenue), COUNT(*)
  FROM sd_sales_by_channel
  GROUP BY sd_channel;
"

# 4. Test Excel export wizard
# Navigate: SD Dashboard > SD Reports > Sales Reports > Sales by Channel
# Click Action > Export Sales Report
# Select date range, click Export, download file

# 5. Test PDF generation
# Navigate to Sales by Channel list view
# Select records > Print > Sales Summary PDF

# 6. Verify pivot view aggregation matches raw SQL
psql -d smart_distribution -c "
  SELECT COALESCE(sd_channel,'D2C'), COUNT(*), SUM(amount_total)
  FROM sale_order WHERE state IN ('sale','done')
  AND date_order >= CURRENT_DATE - INTERVAL '30 days'
  GROUP BY sd_channel;
"
```

**Troubleshooting Tips:**

- **SQL view not created:** Check PostgreSQL logs for syntax errors. Run `SELECT * FROM sd_sales_by_channel LIMIT 1;` manually. If table missing, the `init()` method did not execute -- force with `-u sd_admin_dashboard`.
- **Pivot view empty:** Ensure date filter is not too restrictive. Remove all filters and check if any data appears. Verify `sale.order` has records with `state = 'sale'`.
- **Excel export fails with ImportError:** Install xlsxwriter: `pip install xlsxwriter==3.2.0`. Restart Odoo service.
- **PDF shows wrong currency:** Verify company currency is set to BDT in Settings > General Settings > Currency. Alternatively, the QWeb template uses hardcoded ৳ symbol.
- **Payment method shows NULL:** Run `UPDATE sale_order SET sd_payment_method = 'COD' WHERE sd_payment_method IS NULL;` to set default for existing orders.
- **Slow pivot report:** Add compound index: `CREATE INDEX idx_so_channel_date ON sale_order(sd_channel, date_order, state);`

---

### Milestone 11.3: Inventory Reports

**Objective:** Create inventory reporting suite including stock summary by warehouse/category/brand as a pivot table, stock movement report (GRN in, sales out, returns in, adjustments), low stock alert report with reorder suggestions, slow-moving stock identification (no sales in 90 days), stock valuation report (FIFO/weighted average), out-of-stock products with marketplace impact, stock aging report, and inventory turnover ratio per category.

**Dependencies:**

- `stock.quant` and `stock.move` models (Odoo stock module)
- `stock.picking` for GRN and delivery data
- `product.template` with `categ_id` and brand fields
- `stock.warehouse` configured for Smart Distribution warehouses
- Milestone 11.1 completed (dashboard framework)

**Tasks:**

**Task 1:** Create stock summary SQL view with warehouse/category/brand breakdown.

```python
# sd_admin_dashboard/report/sd_stock_summary.py
from odoo import models, fields, tools


class SdStockSummary(models.Model):
    _name = 'sd.stock.summary'
    _description = 'Stock Summary by Warehouse/Category/Brand'
    _auto = False
    _order = 'qty_available desc'

    product_id = fields.Many2one('product.product', 'Product', readonly=True)
    product_tmpl_id = fields.Many2one('product.template', 'Template', readonly=True)
    categ_id = fields.Many2one('product.category', 'Category', readonly=True)
    warehouse_id = fields.Many2one('stock.warehouse', 'Warehouse', readonly=True)
    location_id = fields.Many2one('stock.location', 'Location', readonly=True)
    qty_available = fields.Float('On Hand', readonly=True)
    qty_reserved = fields.Float('Reserved', readonly=True)
    qty_unreserved = fields.Float('Available', readonly=True)
    reorder_point = fields.Float('Reorder Point', readonly=True)
    standard_price = fields.Float('Unit Cost (BDT)', readonly=True)
    stock_value = fields.Float('Stock Value (BDT)', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    row_number() OVER () AS id,
                    sq.product_id,
                    pp.product_tmpl_id,
                    pt.categ_id,
                    sw.id AS warehouse_id,
                    sq.location_id,
                    SUM(sq.quantity) AS qty_available,
                    SUM(sq.reserved_quantity) AS qty_reserved,
                    SUM(sq.quantity - sq.reserved_quantity) AS qty_unreserved,
                    COALESCE(orl.product_min_qty, 10) AS reorder_point,
                    pt.standard_price,
                    SUM(sq.quantity) * pt.standard_price AS stock_value
                FROM stock_quant sq
                JOIN product_product pp ON sq.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                JOIN stock_location sl ON sq.location_id = sl.id
                LEFT JOIN stock_warehouse sw ON sl.warehouse_id = sw.id
                LEFT JOIN stock_warehouse_orderpoint orl
                    ON orl.product_id = pp.id AND orl.warehouse_id = sw.id
                WHERE sl.usage = 'internal'
                GROUP BY sq.product_id, pp.product_tmpl_id, pt.categ_id,
                         sw.id, sq.location_id, orl.product_min_qty,
                         pt.standard_price
            )
        """ % self._table)
```

**Task 2:** Create stock movement report (GRN in, sales out, returns, adjustments).

```python
# sd_admin_dashboard/report/sd_stock_movement.py
from odoo import models, fields, tools


class SdStockMovement(models.Model):
    _name = 'sd.stock.movement'
    _description = 'Stock Movement Report'
    _auto = False
    _order = 'move_date desc'

    move_date = fields.Date('Date', readonly=True)
    product_id = fields.Many2one('product.product', 'Product', readonly=True)
    categ_id = fields.Many2one('product.category', 'Category', readonly=True)
    movement_type = fields.Selection([
        ('grn', 'GRN (In)'),
        ('sale', 'Sale (Out)'),
        ('return', 'Return (In)'),
        ('adjustment', 'Adjustment'),
    ], 'Movement Type', readonly=True)
    qty_moved = fields.Float('Quantity', readonly=True)
    reference = fields.Char('Reference', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    row_number() OVER () AS id,
                    sm.date::date AS move_date,
                    sm.product_id,
                    pt.categ_id,
                    CASE
                        WHEN sp.picking_type_id IN (
                            SELECT id FROM stock_picking_type WHERE code = 'incoming'
                        ) AND sm.origin LIKE 'Return%%' THEN 'return'
                        WHEN sp.picking_type_id IN (
                            SELECT id FROM stock_picking_type WHERE code = 'incoming'
                        ) THEN 'grn'
                        WHEN sp.picking_type_id IN (
                            SELECT id FROM stock_picking_type WHERE code = 'outgoing'
                        ) THEN 'sale'
                        ELSE 'adjustment'
                    END AS movement_type,
                    sm.quantity AS qty_moved,
                    sm.reference
                FROM stock_move sm
                JOIN product_product pp ON sm.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                LEFT JOIN stock_picking sp ON sm.picking_id = sp.id
                WHERE sm.state = 'done'
            )
        """ % self._table)
```

**Task 3:** Build low stock alert report with reorder suggestions.

```python
# sd_admin_dashboard/models/low_stock_report.py
from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)


class SdLowStockReport(models.TransientModel):
    _name = 'sd.low.stock.report'
    _description = 'Low Stock Alert Report with Reorder Suggestions'

    @api.model
    def get_low_stock_products(self):
        """Products where available qty <= reorder point."""
        self.env.cr.execute("""
            SELECT
                pp.id AS product_id,
                pt.name->>'en_US' AS product_name,
                pp.default_code AS sku,
                pc.name->>'en_US' AS category,
                SUM(sq.quantity - sq.reserved_quantity) AS available_qty,
                COALESCE(orl.product_min_qty, 10) AS reorder_point,
                COALESCE(orl.product_max_qty, 50) AS max_qty,
                COALESCE(orl.product_max_qty, 50)
                    - SUM(sq.quantity - sq.reserved_quantity) AS suggested_order_qty,
                pt.standard_price AS unit_cost,
                (COALESCE(orl.product_max_qty, 50)
                    - SUM(sq.quantity - sq.reserved_quantity))
                    * pt.standard_price AS order_value_bdt
            FROM stock_quant sq
            JOIN product_product pp ON sq.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            JOIN product_category pc ON pt.categ_id = pc.id
            JOIN stock_location sl ON sq.location_id = sl.id
            LEFT JOIN stock_warehouse_orderpoint orl
                ON orl.product_id = pp.id
            WHERE sl.usage = 'internal'
              AND pt.sale_ok = TRUE AND pt.active = TRUE
            GROUP BY pp.id, pt.name, pp.default_code, pc.name,
                     orl.product_min_qty, orl.product_max_qty, pt.standard_price
            HAVING SUM(sq.quantity - sq.reserved_quantity)
                   <= COALESCE(orl.product_min_qty, 10)
            ORDER BY available_qty ASC
        """)
        return self.env.cr.dictfetchall()
```

**Task 4:** Identify slow-moving stock (no sales in 90 days).

```python
# sd_admin_dashboard/models/slow_moving_stock.py
from odoo import models, fields, api
from datetime import timedelta


class SdSlowMovingStock(models.TransientModel):
    _name = 'sd.slow.moving.stock'
    _description = 'Slow-Moving Stock Identification'

    @api.model
    def get_slow_movers(self, days=90):
        """Products with stock on hand but no sales in N days."""
        cutoff = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                pp.id AS product_id,
                pt.name->>'en_US' AS product_name,
                pp.default_code AS sku,
                pc.name->>'en_US' AS category,
                SUM(sq.quantity) AS qty_on_hand,
                SUM(sq.quantity) * pt.standard_price AS stock_value_bdt,
                MAX(so.date_order) AS last_sale_date,
                CURRENT_DATE - MAX(so.date_order)::date AS days_since_last_sale
            FROM stock_quant sq
            JOIN product_product pp ON sq.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            JOIN product_category pc ON pt.categ_id = pc.id
            JOIN stock_location sl ON sq.location_id = sl.id
            LEFT JOIN sale_order_line sol ON sol.product_id = pp.id
            LEFT JOIN sale_order so ON sol.order_id = so.id
                AND so.state IN ('sale', 'done')
            WHERE sl.usage = 'internal'
              AND sq.quantity > 0
            GROUP BY pp.id, pt.name, pp.default_code, pc.name, pt.standard_price
            HAVING MAX(so.date_order) IS NULL
               OR MAX(so.date_order) < %s
            ORDER BY stock_value_bdt DESC
        """, (cutoff,))
        return self.env.cr.dictfetchall()
```

**Task 5:** Create stock valuation report (weighted average method).

```python
# sd_admin_dashboard/models/stock_valuation_report.py
from odoo import models, fields, api


class SdStockValuation(models.TransientModel):
    _name = 'sd.stock.valuation'
    _description = 'Stock Valuation Report'

    @api.model
    def get_valuation_summary(self):
        """Stock valuation by category using weighted average cost."""
        self.env.cr.execute("""
            SELECT
                pc.name->>'en_US' AS category,
                COUNT(DISTINCT pp.id) AS product_count,
                SUM(sq.quantity) AS total_qty,
                SUM(sq.quantity * pt.standard_price) AS total_value_bdt,
                CASE WHEN SUM(sq.quantity) > 0
                     THEN SUM(sq.quantity * pt.standard_price) / SUM(sq.quantity)
                     ELSE 0 END AS avg_unit_cost
            FROM stock_quant sq
            JOIN product_product pp ON sq.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            JOIN product_category pc ON pt.categ_id = pc.id
            JOIN stock_location sl ON sq.location_id = sl.id
            WHERE sl.usage = 'internal'
              AND sq.quantity > 0
            GROUP BY pc.id, pc.name
            ORDER BY total_value_bdt DESC
        """)
        return self.env.cr.dictfetchall()
```

**Task 6:** Build out-of-stock report with marketplace impact assessment.

```python
# sd_admin_dashboard/models/out_of_stock_report.py
from odoo import models, fields, api


class SdOutOfStockReport(models.TransientModel):
    _name = 'sd.out.of.stock.report'
    _description = 'Out of Stock Products with Marketplace Impact'

    @api.model
    def get_oos_products(self):
        """Products with zero available stock and their marketplace listings."""
        self.env.cr.execute("""
            WITH oos_products AS (
                SELECT pp.id AS product_id,
                       pt.name->>'en_US' AS product_name,
                       pp.default_code AS sku,
                       pc.name->>'en_US' AS category,
                       COALESCE(SUM(sq.quantity - sq.reserved_quantity), 0) AS available
                FROM product_product pp
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                JOIN product_category pc ON pt.categ_id = pc.id
                LEFT JOIN stock_quant sq ON sq.product_id = pp.id
                    AND sq.location_id IN (
                        SELECT id FROM stock_location WHERE usage = 'internal')
                WHERE pt.sale_ok = TRUE AND pt.active = TRUE
                GROUP BY pp.id, pt.name, pp.default_code, pc.name
                HAVING COALESCE(SUM(sq.quantity - sq.reserved_quantity), 0) <= 0
            ),
            marketplace_listings AS (
                SELECT product_id,
                       string_agg(DISTINCT marketplace, ', ') AS active_marketplaces,
                       COUNT(DISTINCT marketplace) AS channel_count
                FROM sd_marketplace_listing
                WHERE active = TRUE
                GROUP BY product_id
            )
            SELECT oos.*,
                   COALESCE(ml.active_marketplaces, 'None') AS affected_channels,
                   COALESCE(ml.channel_count, 0) AS affected_channel_count
            FROM oos_products oos
            LEFT JOIN marketplace_listings ml ON oos.product_id = ml.product_id
            ORDER BY ml.channel_count DESC NULLS LAST, oos.product_name
        """)
        return self.env.cr.dictfetchall()
```

**Task 7:** Create stock aging report.

```python
# sd_admin_dashboard/models/stock_aging_report.py
from odoo import models, fields, api


class SdStockAging(models.TransientModel):
    _name = 'sd.stock.aging'
    _description = 'Stock Aging Report'

    @api.model
    def get_aging_summary(self):
        """Stock aging buckets: 0-30, 31-60, 61-90, 90+ days."""
        self.env.cr.execute("""
            SELECT
                pt.name->>'en_US' AS product_name,
                pp.default_code AS sku,
                pc.name->>'en_US' AS category,
                SUM(CASE WHEN CURRENT_DATE - sm.date::date <= 30
                         THEN sm.quantity ELSE 0 END) AS age_0_30,
                SUM(CASE WHEN CURRENT_DATE - sm.date::date BETWEEN 31 AND 60
                         THEN sm.quantity ELSE 0 END) AS age_31_60,
                SUM(CASE WHEN CURRENT_DATE - sm.date::date BETWEEN 61 AND 90
                         THEN sm.quantity ELSE 0 END) AS age_61_90,
                SUM(CASE WHEN CURRENT_DATE - sm.date::date > 90
                         THEN sm.quantity ELSE 0 END) AS age_over_90,
                SUM(sm.quantity) AS total_qty,
                SUM(sm.quantity) * pt.standard_price AS total_value_bdt
            FROM stock_move sm
            JOIN product_product pp ON sm.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            JOIN product_category pc ON pt.categ_id = pc.id
            WHERE sm.state = 'done'
              AND sm.location_dest_id IN (
                  SELECT id FROM stock_location WHERE usage = 'internal')
              AND sm.location_id NOT IN (
                  SELECT id FROM stock_location WHERE usage = 'internal')
            GROUP BY pp.id, pt.name, pp.default_code, pc.name, pt.standard_price
            HAVING SUM(sm.quantity) > 0
            ORDER BY age_over_90 DESC
        """)
        return self.env.cr.dictfetchall()
```

**Task 8:** Calculate inventory turnover ratio per category.

```python
# sd_admin_dashboard/models/inventory_turnover.py
from odoo import models, fields, api
from datetime import timedelta


class SdInventoryTurnover(models.TransientModel):
    _name = 'sd.inventory.turnover'
    _description = 'Inventory Turnover Ratio by Category'

    @api.model
    def get_turnover_ratios(self, days=365):
        """Turnover = COGS / Average Inventory Value per category."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            WITH cogs_by_category AS (
                SELECT pt.categ_id,
                       SUM(sol.product_uom_qty * pt.standard_price) AS cogs
                FROM sale_order_line sol
                JOIN sale_order so ON sol.order_id = so.id
                JOIN product_product pp ON sol.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                WHERE so.state IN ('sale', 'done')
                  AND so.date_order >= %s
                GROUP BY pt.categ_id
            ),
            avg_inventory AS (
                SELECT pt.categ_id,
                       SUM(sq.quantity * pt.standard_price) AS inventory_value
                FROM stock_quant sq
                JOIN product_product pp ON sq.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                JOIN stock_location sl ON sq.location_id = sl.id
                WHERE sl.usage = 'internal'
                GROUP BY pt.categ_id
            )
            SELECT
                pc.name->>'en_US' AS category,
                COALESCE(c.cogs, 0) AS cogs_bdt,
                COALESCE(ai.inventory_value, 0) AS avg_inventory_bdt,
                CASE WHEN COALESCE(ai.inventory_value, 0) > 0
                     THEN ROUND(c.cogs / ai.inventory_value, 2)
                     ELSE 0 END AS turnover_ratio,
                CASE WHEN COALESCE(c.cogs, 0) > 0
                     THEN ROUND(ai.inventory_value / (c.cogs / %s), 0)
                     ELSE 0 END AS days_inventory_outstanding
            FROM product_category pc
            LEFT JOIN cogs_by_category c ON pc.id = c.categ_id
            LEFT JOIN avg_inventory ai ON pc.id = ai.categ_id
            WHERE COALESCE(c.cogs, 0) > 0 OR COALESCE(ai.inventory_value, 0) > 0
            ORDER BY turnover_ratio DESC
        """, (date_from, days))
        return self.env.cr.dictfetchall()
```

**Task 9:** Register inventory report views in Odoo.

```xml
<!-- sd_admin_dashboard/report/inventory_report_views.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Stock Summary: Pivot View -->
    <record id="view_sd_stock_summary_pivot" model="ir.ui.view">
        <field name="name">sd.stock.summary.pivot</field>
        <field name="model">sd.stock.summary</field>
        <field name="arch" type="xml">
            <pivot string="Stock Summary">
                <field name="warehouse_id" type="row"/>
                <field name="categ_id" type="row"/>
                <field name="qty_available" type="measure"/>
                <field name="qty_unreserved" type="measure"/>
                <field name="stock_value" type="measure"/>
            </pivot>
        </field>
    </record>

    <!-- Stock Summary: Tree View -->
    <record id="view_sd_stock_summary_tree" model="ir.ui.view">
        <field name="name">sd.stock.summary.tree</field>
        <field name="model">sd.stock.summary</field>
        <field name="arch" type="xml">
            <tree string="Stock Summary" create="false" edit="false"
                  decoration-danger="qty_unreserved &lt;= reorder_point">
                <field name="product_id"/>
                <field name="categ_id"/>
                <field name="warehouse_id"/>
                <field name="qty_available" sum="Total On Hand"/>
                <field name="qty_reserved" sum="Total Reserved"/>
                <field name="qty_unreserved" sum="Total Available"/>
                <field name="reorder_point"/>
                <field name="stock_value" sum="Total Value" widget="monetary"/>
            </tree>
        </field>
    </record>

    <!-- Stock Movement: Tree View -->
    <record id="view_sd_stock_movement_tree" model="ir.ui.view">
        <field name="name">sd.stock.movement.tree</field>
        <field name="model">sd.stock.movement</field>
        <field name="arch" type="xml">
            <tree string="Stock Movements" create="false" edit="false">
                <field name="move_date"/>
                <field name="product_id"/>
                <field name="categ_id"/>
                <field name="movement_type"/>
                <field name="qty_moved" sum="Total Qty"/>
                <field name="reference"/>
            </tree>
        </field>
    </record>

    <!-- Stock Movement: Search View -->
    <record id="view_sd_stock_movement_search" model="ir.ui.view">
        <field name="name">sd.stock.movement.search</field>
        <field name="model">sd.stock.movement</field>
        <field name="arch" type="xml">
            <search string="Stock Movement Search">
                <field name="product_id"/>
                <field name="movement_type"/>
                <filter name="grn" string="GRN (In)" domain="[('movement_type','=','grn')]"/>
                <filter name="sale" string="Sales (Out)" domain="[('movement_type','=','sale')]"/>
                <filter name="return" string="Returns" domain="[('movement_type','=','return')]"/>
                <filter name="adjustment" string="Adjustments" domain="[('movement_type','=','adjustment')]"/>
                <separator/>
                <filter name="group_type" string="By Type" context="{'group_by': 'movement_type'}"/>
                <filter name="group_category" string="By Category" context="{'group_by': 'categ_id'}"/>
            </search>
        </field>
    </record>

    <!-- Actions -->
    <record id="action_sd_stock_summary" model="ir.actions.act_window">
        <field name="name">Stock Summary</field>
        <field name="res_model">sd.stock.summary</field>
        <field name="view_mode">pivot,tree</field>
    </record>

    <record id="action_sd_stock_movement" model="ir.actions.act_window">
        <field name="name">Stock Movements</field>
        <field name="res_model">sd.stock.movement</field>
        <field name="view_mode">tree,pivot</field>
        <field name="search_view_id" ref="view_sd_stock_movement_search"/>
    </record>

    <!-- Menu Items -->
    <menuitem id="menu_sd_inventory_reports" name="Inventory Reports"
              parent="menu_sd_reports" sequence="2"/>
    <menuitem id="menu_sd_stock_summary" name="Stock Summary"
              parent="menu_sd_inventory_reports" action="action_sd_stock_summary" sequence="1"/>
    <menuitem id="menu_sd_stock_movement" name="Stock Movements"
              parent="menu_sd_inventory_reports" action="action_sd_stock_movement" sequence="2"/>
</odoo>
```

**Task 10:** Add security access for inventory report models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_stock_summary_mgr,sd.stock.summary.mgr,model_sd_stock_summary,stock.group_stock_manager,1,0,0,0
access_sd_stock_movement_mgr,sd.stock.movement.mgr,model_sd_stock_movement,stock.group_stock_manager,1,0,0,0
access_sd_low_stock_mgr,sd.low.stock.report.mgr,model_sd_low_stock_report,stock.group_stock_manager,1,1,1,0
access_sd_slow_moving_mgr,sd.slow.moving.stock.mgr,model_sd_slow_moving_stock,stock.group_stock_manager,1,1,1,0
access_sd_stock_valuation_mgr,sd.stock.valuation.mgr,model_sd_stock_valuation,stock.group_stock_manager,1,1,1,0
access_sd_oos_report_mgr,sd.out.of.stock.report.mgr,model_sd_out_of_stock_report,stock.group_stock_manager,1,1,1,0
access_sd_stock_aging_mgr,sd.stock.aging.mgr,model_sd_stock_aging,stock.group_stock_manager,1,1,1,0
access_sd_inv_turnover_mgr,sd.inventory.turnover.mgr,model_sd_inventory_turnover,stock.group_stock_manager,1,1,1,0
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | SQL views, pivot/tree views, stock module |
| PostgreSQL | 16+ | CREATE VIEW, CTEs, CASE expressions |
| Python | 3.12+ | Transient model report generators |
| Odoo Stock | 19.0 | stock.quant, stock.move, warehouse data |

**Time Estimate:** 4 hours

**Success Criteria:**

- Stock summary pivot shows correct on-hand qty per warehouse and category
- Stock movement report correctly classifies GRN, sales, returns, adjustments
- Low stock report lists all products below reorder point with suggested qty
- Slow-moving stock identifies products with no sales in 90+ days
- Stock valuation totals match Odoo Inventory Valuation report
- Out-of-stock report shows which marketplaces are affected per product
- Stock aging buckets (0-30, 31-60, 61-90, 90+) sum correctly to total
- Inventory turnover ratio calculated per category with days outstanding

**Validation Steps:**

```bash
# 1. Update module
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Verify SQL views exist
psql -d smart_distribution -c "\dv sd_stock_summary"
psql -d smart_distribution -c "\dv sd_stock_movement"

# 3. Test stock summary data
psql -d smart_distribution -c "
  SELECT warehouse_id, COUNT(*), SUM(qty_available), SUM(stock_value)
  FROM sd_stock_summary GROUP BY warehouse_id;
"

# 4. Test low stock report via shell
./odoo-bin shell -c odoo.conf <<< "
results = env['sd.low.stock.report'].get_low_stock_products()
print(f'Low stock products: {len(results)}')
for r in results[:5]: print(r['product_name'], r['available_qty'])
"

# 5. Test slow-moving stock
./odoo-bin shell -c odoo.conf <<< "
results = env['sd.slow.moving.stock'].get_slow_movers(days=90)
print(f'Slow movers: {len(results)}')
"

# 6. Verify turnover ratios
./odoo-bin shell -c odoo.conf <<< "
results = env['sd.inventory.turnover'].get_turnover_ratios()
for r in results: print(r['category'], r['turnover_ratio'])
"
```

**Troubleshooting Tips:**

- **Stock summary shows zero:** Ensure `stock.quant` has records. Run inventory adjustment in Odoo to create initial quant records. Check `stock_location.usage = 'internal'` filter.
- **Movement type all 'adjustment':** Verify `stock_picking_type.code` values are set correctly ('incoming', 'outgoing'). Check that GRN pickings have correct picking type.
- **Reorder point always 10:** Default fallback is 10. Configure proper reorder rules via Inventory > Configuration > Reorder Rules (`stock.warehouse.orderpoint`).
- **OOS marketplace impact shows 'None':** Ensure `sd_marketplace_listing` table exists from Phase 6-9. If table missing, the CTE falls back to 'None'.
- **Stock aging inaccurate:** The report uses `stock_move.date` for age calculation. Ensure completed moves have accurate dates. Backdated adjustments will affect aging buckets.
- **Turnover ratio = 0:** Means either zero COGS (no sales) or zero inventory. Check that `standard_price` is set on product templates.

---

### Milestone 11.4: Customer Analytics

**Objective:** Build customer analytics including acquisition report by channel, Customer Lifetime Value (CLV) calculation and ranking, repeat purchase rate, customer segmentation (active/dormant/churned), top 20 customers by revenue, geographic distribution by Bangladesh division/district, retention cohort analysis, and average time between orders.

**Dependencies:**

- `res.partner` with `customer_rank`, address fields (division/district)
- `sale.order` with `sd_channel`, `partner_id`, `date_order`
- Milestone 11.1 completed (dashboard framework)
- Phase 10 customer engagement data

**Tasks:**

**Task 1:** Create customer acquisition report by channel and month.

```python
# sd_admin_dashboard/models/customer_acquisition.py
from odoo import models, fields, api
from datetime import timedelta


class SdCustomerAcquisition(models.TransientModel):
    _name = 'sd.customer.acquisition'
    _description = 'Customer Acquisition Report'

    @api.model
    def get_acquisition_by_channel(self, months=12):
        """New customers per month grouped by acquisition channel."""
        date_from = fields.Datetime.now() - timedelta(days=months * 30)
        self.env.cr.execute("""
            SELECT
                date_trunc('month', rp.create_date)::date AS month,
                COALESCE(
                    (SELECT COALESCE(so.sd_channel, 'D2C')
                     FROM sale_order so
                     WHERE so.partner_id = rp.id
                     ORDER BY so.date_order ASC LIMIT 1),
                    'D2C'
                ) AS acquisition_channel,
                COUNT(rp.id) AS new_customers
            FROM res_partner rp
            WHERE rp.customer_rank > 0
              AND rp.create_date >= %s
            GROUP BY date_trunc('month', rp.create_date)::date, rp.id
            ORDER BY month DESC
        """, (date_from,))
        raw = self.env.cr.dictfetchall()

        # Aggregate by month + channel
        from collections import defaultdict
        agg = defaultdict(lambda: defaultdict(int))
        for row in raw:
            agg[str(row['month'])][row['acquisition_channel']] += 1

        result = []
        for month, channels in sorted(agg.items(), reverse=True):
            for ch, count in channels.items():
                result.append({'month': month, 'channel': ch, 'new_customers': count})
        return result
```

**Task 2:** Calculate Customer Lifetime Value (CLV) and ranking.

```python
# sd_admin_dashboard/models/customer_clv.py
from odoo import models, fields, api


class SdCustomerCLV(models.TransientModel):
    _name = 'sd.customer.clv'
    _description = 'Customer Lifetime Value Calculator'

    @api.model
    def get_clv_ranking(self, limit=50):
        """Calculate CLV = total revenue per customer, ranked."""
        self.env.cr.execute("""
            SELECT
                rp.id AS partner_id,
                rp.name AS customer_name,
                rp.email,
                rp.phone,
                COUNT(DISTINCT so.id) AS total_orders,
                SUM(so.amount_total) AS total_revenue_bdt,
                ROUND(AVG(so.amount_total), 2) AS avg_order_value_bdt,
                MIN(so.date_order)::date AS first_order_date,
                MAX(so.date_order)::date AS last_order_date,
                MAX(so.date_order)::date - MIN(so.date_order)::date AS customer_lifespan_days,
                CASE WHEN COUNT(DISTINCT so.id) > 1
                     THEN ROUND(
                         (MAX(so.date_order)::date - MIN(so.date_order)::date)::numeric
                         / (COUNT(DISTINCT so.id) - 1), 1)
                     ELSE NULL END AS avg_days_between_orders
            FROM res_partner rp
            JOIN sale_order so ON so.partner_id = rp.id
            WHERE rp.customer_rank > 0
              AND so.state IN ('sale', 'done')
            GROUP BY rp.id, rp.name, rp.email, rp.phone
            ORDER BY total_revenue_bdt DESC
            LIMIT %s
        """, (limit,))
        return self.env.cr.dictfetchall()
```

**Task 3:** Calculate repeat purchase rate.

```python
# sd_admin_dashboard/models/repeat_purchase.py
from odoo import models, fields, api
from datetime import timedelta


class SdRepeatPurchase(models.TransientModel):
    _name = 'sd.repeat.purchase'
    _description = 'Repeat Purchase Rate Analysis'

    @api.model
    def get_repeat_rate(self, days=None):
        """Percentage of customers with 2+ orders."""
        date_filter = ""
        params = ()
        if days:
            date_filter = "AND so.date_order >= %s"
            params = (fields.Datetime.now() - timedelta(days=days),)

        self.env.cr.execute(f"""
            WITH customer_orders AS (
                SELECT so.partner_id,
                       COUNT(DISTINCT so.id) AS order_count
                FROM sale_order so
                WHERE so.state IN ('sale', 'done')
                  {date_filter}
                GROUP BY so.partner_id
            )
            SELECT
                COUNT(*) AS total_customers,
                COUNT(*) FILTER (WHERE order_count >= 2) AS repeat_customers,
                COUNT(*) FILTER (WHERE order_count >= 3) AS loyal_customers,
                ROUND(
                    COUNT(*) FILTER (WHERE order_count >= 2)::numeric
                    / NULLIF(COUNT(*), 0) * 100, 2
                ) AS repeat_rate_pct,
                ROUND(AVG(order_count), 2) AS avg_orders_per_customer
        FROM customer_orders
        """, params)
        return self.env.cr.dictfetchone()
```

**Task 4:** Build customer segmentation (active, dormant, churned).

```python
# sd_admin_dashboard/models/customer_segmentation.py
from odoo import models, fields, api
from datetime import timedelta


class SdCustomerSegmentation(models.TransientModel):
    _name = 'sd.customer.segmentation'
    _description = 'Customer Segmentation: Active/Dormant/Churned'

    @api.model
    def get_segments(self):
        """
        Active: ordered in last 30 days
        Dormant: last order 30-90 days ago
        Churned: last order >90 days ago
        """
        now = fields.Datetime.now()
        d30 = now - timedelta(days=30)
        d90 = now - timedelta(days=90)

        self.env.cr.execute("""
            WITH last_orders AS (
                SELECT so.partner_id,
                       MAX(so.date_order) AS last_order_date,
                       COUNT(so.id) AS order_count,
                       SUM(so.amount_total) AS total_spent
                FROM sale_order so
                WHERE so.state IN ('sale', 'done')
                GROUP BY so.partner_id
            )
            SELECT
                CASE
                    WHEN last_order_date >= %s THEN 'active'
                    WHEN last_order_date >= %s THEN 'dormant'
                    ELSE 'churned'
                END AS segment,
                COUNT(*) AS customer_count,
                ROUND(AVG(total_spent), 2) AS avg_revenue_bdt,
                ROUND(AVG(order_count), 2) AS avg_orders,
                SUM(total_spent) AS segment_total_bdt
            FROM last_orders
            GROUP BY
                CASE
                    WHEN last_order_date >= %s THEN 'active'
                    WHEN last_order_date >= %s THEN 'dormant'
                    ELSE 'churned'
                END
            ORDER BY
                CASE
                    WHEN last_order_date >= %s THEN 1
                    WHEN last_order_date >= %s THEN 2
                    ELSE 3
                END
        """, (d30, d90, d30, d90, d30, d90))
        return self.env.cr.dictfetchall()
```

**Task 5:** Get top 20 customers by total revenue.

```python
# sd_admin_dashboard/models/top_customers.py
from odoo import models, fields, api


class SdTopCustomers(models.TransientModel):
    _name = 'sd.top.customers'
    _description = 'Top Customers by Revenue'

    @api.model
    def get_top_customers(self, limit=20):
        """Top N customers by total spend in BDT."""
        self.env.cr.execute("""
            SELECT
                rp.id AS partner_id,
                rp.name AS customer_name,
                rp.phone,
                rp.city AS district,
                rp.state_id,  -- division
                COUNT(DISTINCT so.id) AS total_orders,
                SUM(so.amount_total) AS total_revenue_bdt,
                MAX(so.date_order)::date AS last_order,
                ROUND(AVG(so.amount_total), 2) AS aov_bdt
            FROM res_partner rp
            JOIN sale_order so ON so.partner_id = rp.id
            WHERE rp.customer_rank > 0
              AND so.state IN ('sale', 'done')
            GROUP BY rp.id, rp.name, rp.phone, rp.city, rp.state_id
            ORDER BY total_revenue_bdt DESC
            LIMIT %s
        """, (limit,))
        return self.env.cr.dictfetchall()
```

**Task 6:** Customer geographic distribution by division/district.

```python
# sd_admin_dashboard/models/customer_geography.py
from odoo import models, fields, api


class SdCustomerGeography(models.TransientModel):
    _name = 'sd.customer.geography'
    _description = 'Customer Geographic Distribution'

    @api.model
    def get_distribution(self):
        """Customer count and revenue by Bangladesh division and district."""
        self.env.cr.execute("""
            SELECT
                COALESCE(cs.name->>'en_US', 'Unknown') AS division,
                COALESCE(rp.city, 'Unknown') AS district,
                COUNT(DISTINCT rp.id) AS customer_count,
                COUNT(DISTINCT so.id) AS order_count,
                SUM(so.amount_total) AS revenue_bdt
            FROM res_partner rp
            LEFT JOIN res_country_state cs ON rp.state_id = cs.id
            LEFT JOIN sale_order so ON so.partner_id = rp.id
                AND so.state IN ('sale', 'done')
            WHERE rp.customer_rank > 0
            GROUP BY cs.name, rp.city
            ORDER BY customer_count DESC
        """)
        return self.env.cr.dictfetchall()

    @api.model
    def get_division_summary(self):
        """Summary by division only (8 divisions of Bangladesh)."""
        self.env.cr.execute("""
            SELECT
                COALESCE(cs.name->>'en_US', 'Unknown') AS division,
                COUNT(DISTINCT rp.id) AS customer_count,
                SUM(so.amount_total) AS revenue_bdt,
                ROUND(AVG(so.amount_total), 2) AS avg_order_bdt
            FROM res_partner rp
            LEFT JOIN res_country_state cs ON rp.state_id = cs.id
            LEFT JOIN sale_order so ON so.partner_id = rp.id
                AND so.state IN ('sale', 'done')
            WHERE rp.customer_rank > 0
            GROUP BY cs.name
            ORDER BY customer_count DESC
        """)
        return self.env.cr.dictfetchall()
```

**Task 7:** Build customer retention cohort analysis.

```python
# sd_admin_dashboard/models/retention_cohort.py
from odoo import models, fields, api


class SdRetentionCohort(models.TransientModel):
    _name = 'sd.retention.cohort'
    _description = 'Customer Retention Cohort Analysis'

    @api.model
    def get_cohort_data(self, months=6):
        """Monthly cohort: customers grouped by first-order month,
        tracked across subsequent months for retention."""
        self.env.cr.execute("""
            WITH first_orders AS (
                SELECT partner_id,
                       date_trunc('month', MIN(date_order))::date AS cohort_month
                FROM sale_order
                WHERE state IN ('sale', 'done')
                GROUP BY partner_id
            ),
            monthly_activity AS (
                SELECT so.partner_id,
                       fo.cohort_month,
                       date_trunc('month', so.date_order)::date AS activity_month
                FROM sale_order so
                JOIN first_orders fo ON so.partner_id = fo.partner_id
                WHERE so.state IN ('sale', 'done')
                GROUP BY so.partner_id, fo.cohort_month,
                         date_trunc('month', so.date_order)::date
            )
            SELECT
                cohort_month,
                (EXTRACT(YEAR FROM activity_month) * 12
                 + EXTRACT(MONTH FROM activity_month))
                - (EXTRACT(YEAR FROM cohort_month) * 12
                   + EXTRACT(MONTH FROM cohort_month)) AS months_after,
                COUNT(DISTINCT partner_id) AS active_customers
            FROM monthly_activity
            WHERE cohort_month >= (CURRENT_DATE - INTERVAL '%s months')::date
            GROUP BY cohort_month, months_after
            ORDER BY cohort_month, months_after
        """ % int(months))
        return self.env.cr.dictfetchall()
```

**Task 8:** Calculate average time between orders.

```python
# sd_admin_dashboard/models/order_frequency.py
from odoo import models, fields, api


class SdOrderFrequency(models.TransientModel):
    _name = 'sd.order.frequency'
    _description = 'Average Time Between Orders'

    @api.model
    def get_avg_order_gap(self):
        """Average days between consecutive orders per customer."""
        self.env.cr.execute("""
            WITH ordered AS (
                SELECT partner_id, date_order,
                       LAG(date_order) OVER (
                           PARTITION BY partner_id ORDER BY date_order
                       ) AS prev_order_date
                FROM sale_order
                WHERE state IN ('sale', 'done')
            ),
            gaps AS (
                SELECT partner_id,
                       EXTRACT(DAY FROM date_order - prev_order_date) AS gap_days
                FROM ordered
                WHERE prev_order_date IS NOT NULL
            )
            SELECT
                ROUND(AVG(gap_days), 1) AS avg_gap_days,
                ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY gap_days), 1) AS median_gap_days,
                MIN(gap_days) AS min_gap_days,
                MAX(gap_days) AS max_gap_days,
                COUNT(*) AS total_repeat_purchases
            FROM gaps
        """)
        return self.env.cr.dictfetchone()

    @api.model
    def get_gap_by_channel(self):
        """Average order gap segmented by channel."""
        self.env.cr.execute("""
            WITH ordered AS (
                SELECT partner_id, date_order, sd_channel,
                       LAG(date_order) OVER (
                           PARTITION BY partner_id ORDER BY date_order
                       ) AS prev_order_date
                FROM sale_order
                WHERE state IN ('sale', 'done')
            ),
            gaps AS (
                SELECT COALESCE(sd_channel, 'D2C') AS channel,
                       EXTRACT(DAY FROM date_order - prev_order_date) AS gap_days
                FROM ordered
                WHERE prev_order_date IS NOT NULL
            )
            SELECT channel,
                   ROUND(AVG(gap_days), 1) AS avg_gap_days,
                   COUNT(*) AS repeat_purchases
            FROM gaps
            GROUP BY channel
            ORDER BY avg_gap_days
        """)
        return self.env.cr.dictfetchall()
```

**Task 9:** Add security access for customer analytics models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_cust_acquisition_mgr,sd.customer.acquisition.mgr,model_sd_customer_acquisition,sales_team.group_sale_manager,1,1,1,0
access_sd_cust_clv_mgr,sd.customer.clv.mgr,model_sd_customer_clv,sales_team.group_sale_manager,1,1,1,0
access_sd_repeat_purchase_mgr,sd.repeat.purchase.mgr,model_sd_repeat_purchase,sales_team.group_sale_manager,1,1,1,0
access_sd_cust_segment_mgr,sd.customer.segmentation.mgr,model_sd_customer_segmentation,sales_team.group_sale_manager,1,1,1,0
access_sd_top_customers_mgr,sd.top.customers.mgr,model_sd_top_customers,sales_team.group_sale_manager,1,1,1,0
access_sd_cust_geo_mgr,sd.customer.geography.mgr,model_sd_customer_geography,sales_team.group_sale_manager,1,1,1,0
access_sd_retention_cohort_mgr,sd.retention.cohort.mgr,model_sd_retention_cohort,sales_team.group_sale_manager,1,1,1,0
access_sd_order_freq_mgr,sd.order.frequency.mgr,model_sd_order_frequency,sales_team.group_sale_manager,1,1,1,0
```

**Task 10:** Wire customer analytics into the dashboard OWL component.

```javascript
// Add to sd_admin_dashboard/static/src/js/dashboard.js - extend _fetchData()
async _fetchCustomerData() {
    const [segments, repeatRate, topCustomers, geoData] = await Promise.all([
        this.orm.call("sd.customer.segmentation", "get_segments", []),
        this.orm.call("sd.repeat.purchase", "get_repeat_rate", []),
        this.orm.call("sd.top.customers", "get_top_customers", [20]),
        this.orm.call("sd.customer.geography", "get_division_summary", []),
    ]);
    this.state.segments = segments;
    this.state.repeatRate = repeatRate;
    this.state.topCustomers = topCustomers;
    this.state.geoData = geoData;
}
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | ORM, transient models, partner data |
| PostgreSQL | 16+ | Window functions (LAG), CTEs, PERCENTILE_CONT |
| Python | 3.12+ | Data aggregation and cohort logic |
| OWL | 2.x | Dashboard widget rendering |

**Time Estimate:** 4 hours

**Success Criteria:**

- Acquisition report shows new customers per month per channel accurately
- CLV ranking top 50 matches manual SUM(amount_total) per partner
- Repeat purchase rate % matches manual count of partners with 2+ orders
- Segmentation correctly classifies: active (30d), dormant (30-90d), churned (90d+)
- Top 20 customers list sorted by total_revenue_bdt DESC
- Geographic distribution covers all 8 Bangladesh divisions (Dhaka, Chattogram, Rajshahi, Khulna, Barishal, Sylhet, Rangpur, Mymensingh)
- Cohort analysis table shows retention percentages per monthly cohort
- Average days between orders calculated with median and mean

**Validation Steps:**

```bash
# 1. Update module
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Test CLV ranking
./odoo-bin shell -c odoo.conf <<< "
clv = env['sd.customer.clv'].get_clv_ranking(limit=5)
for c in clv: print(c['customer_name'], c['total_revenue_bdt'])
"

# 3. Test repeat rate
./odoo-bin shell -c odoo.conf <<< "
rr = env['sd.repeat.purchase'].get_repeat_rate()
print(f\"Repeat rate: {rr['repeat_rate_pct']}%\")
"

# 4. Test segmentation
./odoo-bin shell -c odoo.conf <<< "
segs = env['sd.customer.segmentation'].get_segments()
for s in segs: print(s['segment'], s['customer_count'])
"

# 5. Verify geographic data
./odoo-bin shell -c odoo.conf <<< "
geo = env['sd.customer.geography'].get_division_summary()
for g in geo: print(g['division'], g['customer_count'])
"

# 6. Cross-check CLV with raw SQL
psql -d smart_distribution -c "
  SELECT partner_id, SUM(amount_total)
  FROM sale_order WHERE state IN ('sale','done')
  GROUP BY partner_id ORDER BY sum DESC LIMIT 5;
"
```

**Troubleshooting Tips:**

- **CLV shows 0 for all:** Ensure `sale_order.state` includes 'sale' and 'done'. Check that `partner_id` is linked correctly on orders.
- **Geographic shows 'Unknown':** Bangladesh divisions must be loaded in `res.country.state`. Run: `Settings > Technical > Countries > Bangladesh > States` and verify 8 divisions are listed. If missing, import from `base` module data.
- **Cohort analysis returns empty:** Requires at least 2 months of order history. For testing, create backdated orders via shell.
- **Segmentation counts don't add up:** Some partners may have `customer_rank = 0`. The segmentation only counts partners who have placed at least one confirmed order.
- **PERCENTILE_CONT not found:** Ensure PostgreSQL 16+. This aggregate function is standard SQL but requires a recent version. Fallback: use `AVG` instead.
- **Slow cohort query:** Add index: `CREATE INDEX idx_so_partner_date ON sale_order(partner_id, date_order);`

---

### Milestone 11.5: Order Fulfillment Metrics

**Objective:** Build order fulfillment reporting including processing time metrics (average, median, P95 from placement to shipment), on-time delivery rate targeting 90%+, cancellation report with reason breakdown, courier performance comparison (Pathao vs Redx), delivery exception report (failed/RTO), SLA compliance, zone-wise delivery performance, and same-day delivery fulfillment rate for Dhaka.

**Dependencies:**

- `sale.order` with `date_order`, `sd_channel`
- `stock.picking` with `scheduled_date`, `date_done` for shipment tracking
- `sd.courier.shipment` model from Phase 7 (sd_courier_integration)
- `sd.delivery.zone` model from Phase 7
- Milestone 11.1 completed (dashboard framework)

**Tasks:**

**Task 1:** Create order processing time metrics (avg, median, P95).

```python
# sd_admin_dashboard/models/order_processing_time.py
from odoo import models, fields, api
from datetime import timedelta


class SdOrderProcessingTime(models.TransientModel):
    _name = 'sd.order.processing.time'
    _description = 'Order Processing Time Metrics'

    @api.model
    def get_processing_metrics(self, days=30):
        """Order placement to shipment: avg, median, P95 in hours."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            WITH processing_times AS (
                SELECT
                    so.id AS order_id,
                    so.date_order,
                    sp.date_done AS ship_date,
                    EXTRACT(EPOCH FROM (sp.date_done - so.date_order)) / 3600
                        AS hours_to_ship
                FROM sale_order so
                JOIN stock_picking sp ON sp.origin = so.name
                WHERE so.state IN ('sale', 'done')
                  AND sp.state = 'done'
                  AND sp.picking_type_code = 'outgoing'
                  AND so.date_order >= %s
                  AND sp.date_done IS NOT NULL
            )
            SELECT
                COUNT(*) AS total_shipments,
                ROUND(AVG(hours_to_ship), 1) AS avg_hours,
                ROUND(PERCENTILE_CONT(0.5)
                    WITHIN GROUP (ORDER BY hours_to_ship), 1) AS median_hours,
                ROUND(PERCENTILE_CONT(0.95)
                    WITHIN GROUP (ORDER BY hours_to_ship), 1) AS p95_hours,
                ROUND(MIN(hours_to_ship), 1) AS min_hours,
                ROUND(MAX(hours_to_ship), 1) AS max_hours
            FROM processing_times
        """, (date_from,))
        return self.env.cr.dictfetchone()

    @api.model
    def get_processing_by_channel(self, days=30):
        """Processing time breakdown per channel."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(so.sd_channel, 'D2C') AS channel,
                COUNT(*) AS shipments,
                ROUND(AVG(
                    EXTRACT(EPOCH FROM (sp.date_done - so.date_order)) / 3600
                ), 1) AS avg_hours,
                ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (
                    ORDER BY EXTRACT(EPOCH FROM (sp.date_done - so.date_order)) / 3600
                ), 1) AS median_hours
            FROM sale_order so
            JOIN stock_picking sp ON sp.origin = so.name
            WHERE so.state IN ('sale', 'done')
              AND sp.state = 'done'
              AND sp.picking_type_code = 'outgoing'
              AND so.date_order >= %s
              AND sp.date_done IS NOT NULL
            GROUP BY so.sd_channel
            ORDER BY avg_hours
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Task 2:** Calculate on-time delivery rate (target 90%+).

```python
# sd_admin_dashboard/models/ontime_delivery.py
from odoo import models, fields, api
from datetime import timedelta


class SdOntimeDelivery(models.TransientModel):
    _name = 'sd.ontime.delivery'
    _description = 'On-Time Delivery Rate'

    @api.model
    def get_ontime_rate(self, days=30):
        """On-time = delivered by scheduled_date. Target: 90%+."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COUNT(*) AS total_deliveries,
                COUNT(*) FILTER (
                    WHERE sp.date_done <= sp.scheduled_date
                ) AS on_time,
                COUNT(*) FILTER (
                    WHERE sp.date_done > sp.scheduled_date
                ) AS late,
                ROUND(
                    COUNT(*) FILTER (WHERE sp.date_done <= sp.scheduled_date)::numeric
                    / NULLIF(COUNT(*), 0) * 100, 2
                ) AS ontime_rate_pct
            FROM stock_picking sp
            WHERE sp.state = 'done'
              AND sp.picking_type_code = 'outgoing'
              AND sp.date_done IS NOT NULL
              AND sp.scheduled_date IS NOT NULL
              AND sp.date_done >= %s
        """, (date_from,))
        return self.env.cr.dictfetchone()
```

**Task 3:** Build order cancellation report with reasons breakdown.

```python
# sd_admin_dashboard/models/cancellation_report.py
from odoo import models, fields, api
from datetime import timedelta


class SdCancellationReport(models.TransientModel):
    _name = 'sd.cancellation.report'
    _description = 'Order Cancellation Report'

    @api.model
    def get_cancellation_stats(self, days=30):
        """Cancelled orders with reason breakdown."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(so.sd_channel, 'D2C') AS channel,
                COUNT(*) AS total_orders,
                COUNT(*) FILTER (WHERE so.state = 'cancel') AS cancelled,
                ROUND(
                    COUNT(*) FILTER (WHERE so.state = 'cancel')::numeric
                    / NULLIF(COUNT(*), 0) * 100, 2
                ) AS cancel_rate_pct,
                SUM(CASE WHEN so.state = 'cancel' THEN so.amount_total ELSE 0 END)
                    AS lost_revenue_bdt
            FROM sale_order so
            WHERE so.create_date >= %s
            GROUP BY so.sd_channel
            ORDER BY cancel_rate_pct DESC
        """, (date_from,))
        channel_stats = self.env.cr.dictfetchall()

        # Cancellation reasons (from sd_cancel_reason field if exists)
        self.env.cr.execute("""
            SELECT
                COALESCE(so.sd_cancel_reason, 'Not specified') AS reason,
                COUNT(*) AS count,
                SUM(so.amount_total) AS lost_revenue_bdt
            FROM sale_order so
            WHERE so.state = 'cancel'
              AND so.create_date >= %s
            GROUP BY so.sd_cancel_reason
            ORDER BY count DESC
        """, (date_from,))
        reasons = self.env.cr.dictfetchall()

        return {'by_channel': channel_stats, 'by_reason': reasons}
```

**Task 4:** Create courier performance comparison (Pathao vs Redx).

```python
# sd_admin_dashboard/models/courier_performance.py
from odoo import models, fields, api
from datetime import timedelta


class SdCourierPerformance(models.TransientModel):
    _name = 'sd.courier.performance'
    _description = 'Courier Performance Comparison'

    @api.model
    def get_courier_comparison(self, days=30):
        """Compare Pathao vs Redx: delivery time, success rate, COD collection."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                cs.courier_name,
                COUNT(*) AS total_shipments,
                COUNT(*) FILTER (WHERE cs.status = 'delivered') AS delivered,
                COUNT(*) FILTER (WHERE cs.status = 'returned') AS returned_rto,
                COUNT(*) FILTER (WHERE cs.status = 'failed') AS failed,
                ROUND(
                    COUNT(*) FILTER (WHERE cs.status = 'delivered')::numeric
                    / NULLIF(COUNT(*), 0) * 100, 2
                ) AS success_rate_pct,
                ROUND(AVG(
                    CASE WHEN cs.delivered_date IS NOT NULL
                    THEN EXTRACT(EPOCH FROM (cs.delivered_date - cs.pickup_date)) / 3600
                    ELSE NULL END
                ), 1) AS avg_delivery_hours,
                SUM(CASE WHEN cs.cod_collected = TRUE
                    THEN cs.cod_amount ELSE 0 END) AS cod_collected_bdt,
                SUM(CASE WHEN cs.cod_collected = FALSE AND cs.payment_method = 'cod'
                    THEN cs.cod_amount ELSE 0 END) AS cod_pending_bdt
            FROM sd_courier_shipment cs
            WHERE cs.create_date >= %s
            GROUP BY cs.courier_name
            ORDER BY success_rate_pct DESC
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Task 5:** Build delivery exception report (failed deliveries, RTOs).

```python
# sd_admin_dashboard/models/delivery_exceptions.py
from odoo import models, fields, api
from datetime import timedelta


class SdDeliveryExceptions(models.TransientModel):
    _name = 'sd.delivery.exceptions'
    _description = 'Delivery Exception Report'

    @api.model
    def get_exceptions(self, days=30):
        """Failed deliveries and Return-To-Origin (RTO) shipments."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                cs.courier_name,
                cs.tracking_number,
                so.name AS order_ref,
                rp.name AS customer_name,
                cs.status,
                cs.failure_reason,
                cs.cod_amount AS order_value_bdt,
                cs.delivery_zone,
                cs.create_date::date AS ship_date
            FROM sd_courier_shipment cs
            JOIN sale_order so ON cs.sale_order_id = so.id
            JOIN res_partner rp ON so.partner_id = rp.id
            WHERE cs.status IN ('failed', 'returned')
              AND cs.create_date >= %s
            ORDER BY cs.create_date DESC
        """, (date_from,))
        exceptions = self.env.cr.dictfetchall()

        # Summary stats
        self.env.cr.execute("""
            SELECT
                COUNT(*) FILTER (WHERE status = 'failed') AS total_failed,
                COUNT(*) FILTER (WHERE status = 'returned') AS total_rto,
                SUM(CASE WHEN status IN ('failed','returned')
                    THEN cod_amount ELSE 0 END) AS total_loss_bdt
            FROM sd_courier_shipment
            WHERE status IN ('failed', 'returned')
              AND create_date >= %s
        """, (date_from,))
        summary = self.env.cr.dictfetchone()

        return {'exceptions': exceptions, 'summary': summary}
```

**Task 6:** Build SLA compliance tracking.

```python
# sd_admin_dashboard/models/sla_compliance.py
from odoo import models, fields, api
from datetime import timedelta


class SdSlaCompliance(models.TransientModel):
    _name = 'sd.sla.compliance'
    _description = 'Order-to-Delivery SLA Compliance'

    # SLA targets in hours
    SLA_DHAKA_SAME_DAY = 12       # 12 hours for Dhaka same-day
    SLA_DHAKA_STANDARD = 48       # 48 hours for Dhaka standard
    SLA_OUTSIDE_DHAKA = 120       # 5 days for outside Dhaka

    @api.model
    def get_sla_report(self, days=30):
        """SLA compliance: order-to-delivery within target hours."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                cs.delivery_zone,
                COUNT(*) AS total,
                COUNT(*) FILTER (
                    WHERE cs.delivered_date IS NOT NULL
                    AND EXTRACT(EPOCH FROM (cs.delivered_date - so.date_order)) / 3600
                        <= CASE
                            WHEN cs.delivery_zone = 'dhaka_metro' THEN %s
                            WHEN cs.delivery_zone LIKE 'dhaka%%' THEN %s
                            ELSE %s
                        END
                ) AS within_sla,
                ROUND(
                    COUNT(*) FILTER (
                        WHERE cs.delivered_date IS NOT NULL
                        AND EXTRACT(EPOCH FROM (cs.delivered_date - so.date_order)) / 3600
                            <= CASE
                                WHEN cs.delivery_zone = 'dhaka_metro' THEN %s
                                WHEN cs.delivery_zone LIKE 'dhaka%%' THEN %s
                                ELSE %s
                            END
                    )::numeric / NULLIF(COUNT(*), 0) * 100, 2
                ) AS sla_pct
            FROM sd_courier_shipment cs
            JOIN sale_order so ON cs.sale_order_id = so.id
            WHERE cs.create_date >= %s
              AND cs.status = 'delivered'
            GROUP BY cs.delivery_zone
            ORDER BY sla_pct DESC
        """, (self.SLA_DHAKA_SAME_DAY, self.SLA_DHAKA_STANDARD,
              self.SLA_OUTSIDE_DHAKA, self.SLA_DHAKA_SAME_DAY,
              self.SLA_DHAKA_STANDARD, self.SLA_OUTSIDE_DHAKA, date_from))
        return self.env.cr.dictfetchall()
```

**Task 7:** Zone-wise delivery performance report.

```python
# sd_admin_dashboard/models/zone_delivery.py
from odoo import models, fields, api
from datetime import timedelta


class SdZoneDelivery(models.TransientModel):
    _name = 'sd.zone.delivery'
    _description = 'Zone-wise Delivery Performance'

    @api.model
    def get_zone_performance(self, days=30):
        """Delivery stats per zone."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(cs.delivery_zone, 'Unknown') AS zone,
                COUNT(*) AS total_shipments,
                COUNT(*) FILTER (WHERE cs.status = 'delivered') AS delivered,
                COUNT(*) FILTER (WHERE cs.status = 'returned') AS rto,
                ROUND(
                    COUNT(*) FILTER (WHERE cs.status = 'delivered')::numeric
                    / NULLIF(COUNT(*), 0) * 100, 2
                ) AS delivery_rate_pct,
                ROUND(AVG(
                    CASE WHEN cs.delivered_date IS NOT NULL
                    THEN EXTRACT(EPOCH FROM (cs.delivered_date - cs.pickup_date)) / 3600
                    ELSE NULL END
                ), 1) AS avg_hours
            FROM sd_courier_shipment cs
            WHERE cs.create_date >= %s
            GROUP BY cs.delivery_zone
            ORDER BY total_shipments DESC
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Task 8:** Same-day delivery fulfillment rate for Dhaka.

```python
# sd_admin_dashboard/models/same_day_delivery.py
from odoo import models, fields, api
from datetime import timedelta


class SdSameDayDelivery(models.TransientModel):
    _name = 'sd.same.day.delivery'
    _description = 'Same-Day Delivery Rate (Dhaka)'

    @api.model
    def get_same_day_rate(self, days=30):
        """Orders placed and delivered same day in Dhaka metro."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COUNT(*) AS dhaka_orders,
                COUNT(*) FILTER (
                    WHERE cs.delivered_date::date = so.date_order::date
                ) AS same_day_delivered,
                ROUND(
                    COUNT(*) FILTER (
                        WHERE cs.delivered_date::date = so.date_order::date
                    )::numeric / NULLIF(COUNT(*), 0) * 100, 2
                ) AS same_day_rate_pct
            FROM sd_courier_shipment cs
            JOIN sale_order so ON cs.sale_order_id = so.id
            WHERE cs.delivery_zone LIKE 'dhaka%%'
              AND cs.status = 'delivered'
              AND cs.create_date >= %s
        """, (date_from,))
        return self.env.cr.dictfetchone()
```

**Task 9:** Add security access for fulfillment models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_proc_time_mgr,sd.order.processing.time.mgr,model_sd_order_processing_time,sales_team.group_sale_manager,1,1,1,0
access_sd_ontime_mgr,sd.ontime.delivery.mgr,model_sd_ontime_delivery,sales_team.group_sale_manager,1,1,1,0
access_sd_cancel_rpt_mgr,sd.cancellation.report.mgr,model_sd_cancellation_report,sales_team.group_sale_manager,1,1,1,0
access_sd_courier_perf_mgr,sd.courier.performance.mgr,model_sd_courier_performance,sales_team.group_sale_manager,1,1,1,0
access_sd_delivery_exc_mgr,sd.delivery.exceptions.mgr,model_sd_delivery_exceptions,sales_team.group_sale_manager,1,1,1,0
access_sd_sla_mgr,sd.sla.compliance.mgr,model_sd_sla_compliance,sales_team.group_sale_manager,1,1,1,0
access_sd_zone_del_mgr,sd.zone.delivery.mgr,model_sd_zone_delivery,sales_team.group_sale_manager,1,1,1,0
access_sd_same_day_mgr,sd.same.day.delivery.mgr,model_sd_same_day_delivery,sales_team.group_sale_manager,1,1,1,0
```

**Task 10:** Create fulfillment metrics summary for dashboard widget.

```python
# sd_admin_dashboard/models/fulfillment_summary.py
from odoo import models, api


class SdFulfillmentSummary(models.TransientModel):
    _name = 'sd.fulfillment.summary'
    _description = 'Fulfillment Dashboard Summary'

    @api.model
    def get_summary(self, days=30):
        """Aggregate fulfillment KPIs for dashboard widget."""
        processing = self.env['sd.order.processing.time'].get_processing_metrics(days)
        ontime = self.env['sd.ontime.delivery'].get_ontime_rate(days)
        same_day = self.env['sd.same.day.delivery'].get_same_day_rate(days)
        couriers = self.env['sd.courier.performance'].get_courier_comparison(days)

        return {
            'avg_processing_hours': processing.get('avg_hours', 0),
            'median_processing_hours': processing.get('median_hours', 0),
            'p95_processing_hours': processing.get('p95_hours', 0),
            'ontime_rate': ontime.get('ontime_rate_pct', 0),
            'same_day_rate_dhaka': same_day.get('same_day_rate_pct', 0) if same_day else 0,
            'courier_stats': couriers,
        }
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | ORM, stock.picking, sale.order |
| PostgreSQL | 16+ | PERCENTILE_CONT, FILTER, window functions |
| sd_courier_integration | 19.0 | sd_courier_shipment model data |
| Python | 3.12+ | Transient model aggregation |

**Time Estimate:** 4 hours

**Success Criteria:**

- Processing time avg/median/P95 calculated in hours with correct values
- On-time delivery rate shows percentage, target 90%+ highlighted
- Cancellation report breaks down by channel and by reason
- Courier comparison shows Pathao vs Redx side-by-side metrics
- Delivery exceptions list all failed and RTO shipments with reasons
- SLA compliance percentage calculated per zone with correct thresholds
- Zone-wise performance covers all configured delivery zones
- Same-day delivery rate calculated only for Dhaka metro orders

**Validation Steps:**

```bash
# 1. Update module
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Test processing time
./odoo-bin shell -c odoo.conf <<< "
pt = env['sd.order.processing.time'].get_processing_metrics(30)
print(f\"Avg: {pt['avg_hours']}h, Median: {pt['median_hours']}h, P95: {pt['p95_hours']}h\")
"

# 3. Test on-time rate
./odoo-bin shell -c odoo.conf <<< "
ot = env['sd.ontime.delivery'].get_ontime_rate(30)
print(f\"On-time: {ot['ontime_rate_pct']}% ({ot['on_time']}/{ot['total_deliveries']})\")
"

# 4. Test courier comparison
./odoo-bin shell -c odoo.conf <<< "
cc = env['sd.courier.performance'].get_courier_comparison(30)
for c in cc: print(f\"{c['courier_name']}: {c['success_rate_pct']}% success\")
"

# 5. Test same-day Dhaka rate
./odoo-bin shell -c odoo.conf <<< "
sd = env['sd.same.day.delivery'].get_same_day_rate(30)
print(f\"Dhaka same-day: {sd['same_day_rate_pct']}%\")
"

# 6. Verify processing time against raw data
psql -d smart_distribution -c "
  SELECT AVG(EXTRACT(EPOCH FROM (sp.date_done - so.date_order))/3600)
  FROM sale_order so JOIN stock_picking sp ON sp.origin = so.name
  WHERE so.state IN ('sale','done') AND sp.state = 'done'
  AND sp.picking_type_code = 'outgoing' AND sp.date_done IS NOT NULL;
"
```

**Troubleshooting Tips:**

- **Processing time returns NULL:** Ensure `stock_picking.date_done` is populated. Pickings must be validated (state='done') to have `date_done`. Check that `picking.origin` matches `sale_order.name`.
- **On-time rate is 0%:** Verify `scheduled_date` is set on pickings. Odoo auto-sets this from commitment date or lead time. If always NULL, set default delivery lead time in Settings.
- **Courier table not found:** `sd_courier_shipment` comes from `sd_courier_integration` module (Phase 7). Ensure it is installed. If testing without it, create a stub model.
- **Cancellation reasons all 'Not specified':** The field `sd_cancel_reason` must be added to `sale.order` if not present. Add via: `ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS sd_cancel_reason VARCHAR(200);`
- **SLA zones wrong:** Ensure `delivery_zone` values in `sd_courier_shipment` match the CASE expressions (e.g., 'dhaka_metro', 'dhaka_sub', 'ctg', 'rajshahi', etc.).
- **Same-day rate inaccurate:** Date comparison uses `::date` cast which depends on server timezone. Ensure Odoo is configured for Asia/Dhaka timezone.

---

### Milestone 11.6: Financial Reports

**Objective:** Build financial reporting including daily sales summary (orders, revenue, refunds, net), payment method breakdown (COD vs digital), COD collection report (collected/pending/failed), accounts receivable aging, VAT/AIT report for Bangladesh NBR tax compliance from sd_bangladesh_vat module, marketplace commission/fee tracking, refund and return financial impact, monthly P&L summary, and accounting format export.

**Dependencies:**

- `account.move` and `account.move.line` (Odoo accounting module)
- `sd_bangladesh_vat` module with tax configuration (VAT 15%, AIT rates)
- `sd_marketplace_connector` with commission tracking fields
- `sale.order` with `sd_payment_method` and `sd_channel`
- `sd_courier_shipment` with COD collection fields
- Milestones 11.1-11.2 completed

**Tasks:**

**Task 1:** Create daily sales summary report.

```python
# sd_admin_dashboard/models/daily_sales_summary.py
from odoo import models, fields, api, tools


class SdDailySalesSummary(models.Model):
    _name = 'sd.daily.sales.summary'
    _description = 'Daily Sales Summary'
    _auto = False
    _order = 'sale_date desc'

    sale_date = fields.Date('Date', readonly=True)
    total_orders = fields.Integer('Orders', readonly=True)
    gross_revenue = fields.Float('Gross Revenue (BDT)', readonly=True)
    refund_amount = fields.Float('Refunds (BDT)', readonly=True)
    net_revenue = fields.Float('Net Revenue (BDT)', readonly=True)
    avg_order_value = fields.Float('AOV (BDT)', readonly=True)
    total_items_sold = fields.Float('Items Sold', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                WITH daily_sales AS (
                    SELECT
                        so.date_order::date AS sale_date,
                        COUNT(DISTINCT so.id) AS total_orders,
                        SUM(so.amount_total) AS gross_revenue,
                        SUM(sol.product_uom_qty) AS total_items_sold
                    FROM sale_order so
                    JOIN sale_order_line sol ON sol.order_id = so.id
                    WHERE so.state IN ('sale', 'done')
                    GROUP BY so.date_order::date
                ),
                daily_refunds AS (
                    SELECT
                        am.invoice_date AS refund_date,
                        SUM(am.amount_total) AS refund_amount
                    FROM account_move am
                    WHERE am.move_type = 'out_refund'
                      AND am.state = 'posted'
                    GROUP BY am.invoice_date
                )
                SELECT
                    row_number() OVER () AS id,
                    ds.sale_date,
                    ds.total_orders,
                    ds.gross_revenue,
                    COALESCE(dr.refund_amount, 0) AS refund_amount,
                    ds.gross_revenue - COALESCE(dr.refund_amount, 0) AS net_revenue,
                    CASE WHEN ds.total_orders > 0
                         THEN ds.gross_revenue / ds.total_orders
                         ELSE 0 END AS avg_order_value,
                    ds.total_items_sold
                FROM daily_sales ds
                LEFT JOIN daily_refunds dr ON ds.sale_date = dr.refund_date
            )
        """ % self._table)
```

**Task 2:** Build payment method breakdown (COD vs digital).

```python
# sd_admin_dashboard/models/payment_breakdown.py
from odoo import models, fields, api
from datetime import timedelta


class SdPaymentBreakdown(models.TransientModel):
    _name = 'sd.payment.breakdown'
    _description = 'Payment Method Breakdown: COD vs Digital'

    @api.model
    def get_breakdown(self, days=30):
        """COD vs digital payments pie chart data."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                CASE
                    WHEN COALESCE(sd_payment_method, 'COD') = 'COD' THEN 'COD'
                    ELSE 'Digital'
                END AS payment_type,
                COALESCE(sd_payment_method, 'COD') AS method,
                COUNT(*) AS order_count,
                SUM(amount_total) AS revenue_bdt,
                ROUND(
                    SUM(amount_total) / NULLIF(SUM(SUM(amount_total)) OVER (), 0) * 100, 2
                ) AS pct_revenue
            FROM sale_order
            WHERE state IN ('sale', 'done')
              AND date_order >= %s
            GROUP BY sd_payment_method
            ORDER BY revenue_bdt DESC
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Task 3:** Create COD collection tracking report.

```python
# sd_admin_dashboard/models/cod_collection.py
from odoo import models, fields, api
from datetime import timedelta


class SdCodCollection(models.TransientModel):
    _name = 'sd.cod.collection'
    _description = 'COD Collection Report'

    @api.model
    def get_cod_status(self, days=30):
        """COD collection: collected, pending, failed."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                cs.courier_name,
                COUNT(*) FILTER (WHERE cs.payment_method = 'cod') AS total_cod_orders,
                SUM(CASE WHEN cs.cod_collected = TRUE
                    THEN cs.cod_amount ELSE 0 END) AS collected_bdt,
                SUM(CASE WHEN cs.cod_collected = FALSE
                    AND cs.status = 'delivered'
                    THEN cs.cod_amount ELSE 0 END) AS pending_bdt,
                SUM(CASE WHEN cs.status IN ('failed', 'returned')
                    AND cs.payment_method = 'cod'
                    THEN cs.cod_amount ELSE 0 END) AS failed_bdt,
                ROUND(
                    SUM(CASE WHEN cs.cod_collected = TRUE
                        THEN cs.cod_amount ELSE 0 END)
                    / NULLIF(SUM(cs.cod_amount), 0) * 100, 2
                ) AS collection_rate_pct
            FROM sd_courier_shipment cs
            WHERE cs.payment_method = 'cod'
              AND cs.create_date >= %s
            GROUP BY cs.courier_name
            ORDER BY total_cod_orders DESC
        """, (date_from,))
        by_courier = self.env.cr.dictfetchall()

        # Overall totals
        self.env.cr.execute("""
            SELECT
                SUM(CASE WHEN cod_collected = TRUE THEN cod_amount ELSE 0 END) AS total_collected,
                SUM(CASE WHEN cod_collected = FALSE AND status = 'delivered'
                    THEN cod_amount ELSE 0 END) AS total_pending,
                SUM(CASE WHEN status IN ('failed','returned') AND payment_method = 'cod'
                    THEN cod_amount ELSE 0 END) AS total_failed
            FROM sd_courier_shipment
            WHERE payment_method = 'cod' AND create_date >= %s
        """, (date_from,))
        totals = self.env.cr.dictfetchone()

        return {'by_courier': by_courier, 'totals': totals}
```

**Task 4:** Build VAT/AIT report for Bangladesh NBR compliance.

```python
# sd_admin_dashboard/models/vat_ait_report.py
from odoo import models, fields, api
from datetime import timedelta


class SdVatAitReport(models.TransientModel):
    _name = 'sd.vat.ait.report'
    _description = 'Bangladesh VAT/AIT Tax Compliance Report'

    @api.model
    def get_vat_summary(self, date_from=None, date_to=None):
        """VAT (15%) and AIT summary from posted invoices.
        Uses sd_bangladesh_vat tax configuration.
        """
        if not date_from:
            date_from = fields.Date.today().replace(day=1)
        if not date_to:
            date_to = fields.Date.today()

        self.env.cr.execute("""
            SELECT
                at.name->>'en_US' AS tax_name,
                at.amount AS tax_rate,
                CASE
                    WHEN at.name->>'en_US' ILIKE '%%VAT%%' THEN 'VAT'
                    WHEN at.name->>'en_US' ILIKE '%%AIT%%' THEN 'AIT'
                    ELSE 'Other'
                END AS tax_type,
                COUNT(DISTINCT am.id) AS invoice_count,
                SUM(aml.price_subtotal) AS taxable_amount_bdt,
                SUM(aml.price_total - aml.price_subtotal) AS tax_amount_bdt
            FROM account_move_line aml
            JOIN account_move am ON aml.move_id = am.id
            JOIN account_move_line_account_tax_rel amltr
                ON amltr.account_move_line_id = aml.id
            JOIN account_tax at ON amltr.account_tax_id = at.id
            WHERE am.state = 'posted'
              AND am.move_type IN ('out_invoice', 'out_refund')
              AND am.invoice_date >= %s
              AND am.invoice_date <= %s
            GROUP BY at.id, at.name, at.amount
            ORDER BY tax_type, tax_rate DESC
        """, (date_from, date_to))
        tax_lines = self.env.cr.dictfetchall()

        # Aggregate by type
        vat_total = sum(r['tax_amount_bdt'] for r in tax_lines
                        if r['tax_type'] == 'VAT')
        ait_total = sum(r['tax_amount_bdt'] for r in tax_lines
                        if r['tax_type'] == 'AIT')

        return {
            'period': {'from': str(date_from), 'to': str(date_to)},
            'tax_lines': tax_lines,
            'vat_total_bdt': vat_total,
            'ait_total_bdt': ait_total,
            'total_tax_bdt': vat_total + ait_total,
        }
```

**Task 5:** Create marketplace commission/fee tracking report.

```python
# sd_admin_dashboard/models/marketplace_commission.py
from odoo import models, fields, api
from datetime import timedelta


class SdMarketplaceCommission(models.TransientModel):
    _name = 'sd.marketplace.commission'
    _description = 'Marketplace Commission & Fee Tracking'

    @api.model
    def get_commission_report(self, days=30):
        """Track commissions and fees deducted by each marketplace."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(so.sd_channel, 'D2C') AS channel,
                COUNT(so.id) AS order_count,
                SUM(so.amount_total) AS gross_revenue_bdt,
                SUM(COALESCE(so.sd_marketplace_commission, 0)) AS commission_bdt,
                SUM(COALESCE(so.sd_marketplace_fee, 0)) AS platform_fee_bdt,
                SUM(COALESCE(so.sd_marketplace_commission, 0))
                    + SUM(COALESCE(so.sd_marketplace_fee, 0)) AS total_deductions_bdt,
                SUM(so.amount_total)
                    - SUM(COALESCE(so.sd_marketplace_commission, 0))
                    - SUM(COALESCE(so.sd_marketplace_fee, 0)) AS net_after_fees_bdt,
                ROUND(
                    (SUM(COALESCE(so.sd_marketplace_commission, 0))
                     + SUM(COALESCE(so.sd_marketplace_fee, 0)))
                    / NULLIF(SUM(so.amount_total), 0) * 100, 2
                ) AS fee_pct
            FROM sale_order so
            WHERE so.state IN ('sale', 'done')
              AND so.date_order >= %s
            GROUP BY so.sd_channel
            ORDER BY gross_revenue_bdt DESC
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Task 6:** Build refund and return financial impact report.

```python
# sd_admin_dashboard/models/refund_impact.py
from odoo import models, fields, api
from datetime import timedelta


class SdRefundImpact(models.TransientModel):
    _name = 'sd.refund.impact'
    _description = 'Refund & Return Financial Impact'

    @api.model
    def get_refund_report(self, days=30):
        """Financial impact of refunds and returns."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(so.sd_channel, 'D2C') AS channel,
                COUNT(DISTINCT am.id) AS refund_count,
                SUM(am.amount_total) AS refund_amount_bdt,
                SUM(COALESCE(cs.delivery_charge, 0)) AS delivery_cost_lost_bdt,
                SUM(am.amount_total) + SUM(COALESCE(cs.delivery_charge, 0))
                    AS total_impact_bdt
            FROM account_move am
            LEFT JOIN sale_order so ON am.invoice_origin = so.name
            LEFT JOIN sd_courier_shipment cs ON cs.sale_order_id = so.id
            WHERE am.move_type = 'out_refund'
              AND am.state = 'posted'
              AND am.invoice_date >= %s
            GROUP BY so.sd_channel
            ORDER BY refund_amount_bdt DESC
        """, (date_from,))
        by_channel = self.env.cr.dictfetchall()

        # Monthly trend
        self.env.cr.execute("""
            SELECT
                date_trunc('month', am.invoice_date)::date AS month,
                COUNT(*) AS refund_count,
                SUM(am.amount_total) AS refund_amount_bdt
            FROM account_move am
            WHERE am.move_type = 'out_refund'
              AND am.state = 'posted'
              AND am.invoice_date >= %s
            GROUP BY date_trunc('month', am.invoice_date)
            ORDER BY month
        """, (date_from,))
        trend = self.env.cr.dictfetchall()

        return {'by_channel': by_channel, 'monthly_trend': trend}
```

**Task 7:** Create monthly P&L summary.

```python
# sd_admin_dashboard/models/monthly_pnl.py
from odoo import models, fields, api


class SdMonthlyPnl(models.TransientModel):
    _name = 'sd.monthly.pnl'
    _description = 'Monthly Profit & Loss Summary'

    @api.model
    def get_pnl(self, date_from=None, date_to=None):
        """Monthly P&L: Revenue - COGS - Commissions - Delivery Costs."""
        if not date_from:
            date_from = fields.Date.today().replace(day=1)
        if not date_to:
            date_to = fields.Date.today()

        # Revenue
        self.env.cr.execute("""
            SELECT COALESCE(SUM(amount_total), 0) AS gross_revenue
            FROM sale_order
            WHERE state IN ('sale', 'done')
              AND date_order::date >= %s AND date_order::date <= %s
        """, (date_from, date_to))
        revenue = self.env.cr.dictfetchone()['gross_revenue']

        # COGS (Cost of Goods Sold)
        self.env.cr.execute("""
            SELECT COALESCE(SUM(sol.product_uom_qty * pt.standard_price), 0) AS cogs
            FROM sale_order_line sol
            JOIN sale_order so ON sol.order_id = so.id
            JOIN product_product pp ON sol.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            WHERE so.state IN ('sale', 'done')
              AND so.date_order::date >= %s AND so.date_order::date <= %s
        """, (date_from, date_to))
        cogs = self.env.cr.dictfetchone()['cogs']

        # Marketplace Commissions
        self.env.cr.execute("""
            SELECT COALESCE(SUM(sd_marketplace_commission), 0)
                 + COALESCE(SUM(sd_marketplace_fee), 0) AS total_commissions
            FROM sale_order
            WHERE state IN ('sale', 'done')
              AND date_order::date >= %s AND date_order::date <= %s
        """, (date_from, date_to))
        commissions = self.env.cr.dictfetchone()['total_commissions']

        # Delivery Costs
        self.env.cr.execute("""
            SELECT COALESCE(SUM(delivery_charge), 0) AS delivery_costs
            FROM sd_courier_shipment cs
            JOIN sale_order so ON cs.sale_order_id = so.id
            WHERE so.date_order::date >= %s AND so.date_order::date <= %s
        """, (date_from, date_to))
        delivery = self.env.cr.dictfetchone()['delivery_costs']

        # Refunds
        self.env.cr.execute("""
            SELECT COALESCE(SUM(amount_total), 0) AS refunds
            FROM account_move
            WHERE move_type = 'out_refund' AND state = 'posted'
              AND invoice_date >= %s AND invoice_date <= %s
        """, (date_from, date_to))
        refunds = self.env.cr.dictfetchone()['refunds']

        gross_profit = revenue - cogs
        net_profit = gross_profit - commissions - delivery - refunds

        return {
            'period': {'from': str(date_from), 'to': str(date_to)},
            'gross_revenue_bdt': revenue,
            'cogs_bdt': cogs,
            'gross_profit_bdt': gross_profit,
            'gross_margin_pct': round((gross_profit / revenue * 100), 2) if revenue else 0,
            'marketplace_commissions_bdt': commissions,
            'delivery_costs_bdt': delivery,
            'refunds_bdt': refunds,
            'net_profit_bdt': net_profit,
            'net_margin_pct': round((net_profit / revenue * 100), 2) if revenue else 0,
        }
```

**Task 8:** Register financial report views and QWeb PDF template.

```xml
<!-- sd_admin_dashboard/report/financial_report_views.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Daily Sales Summary: Tree -->
    <record id="view_sd_daily_sales_tree" model="ir.ui.view">
        <field name="name">sd.daily.sales.summary.tree</field>
        <field name="model">sd.daily.sales.summary</field>
        <field name="arch" type="xml">
            <tree string="Daily Sales Summary" create="false" edit="false">
                <field name="sale_date"/>
                <field name="total_orders" sum="Total Orders"/>
                <field name="gross_revenue" sum="Total Gross" widget="monetary"/>
                <field name="refund_amount" sum="Total Refunds" widget="monetary"/>
                <field name="net_revenue" sum="Total Net" widget="monetary"/>
                <field name="avg_order_value" widget="monetary"/>
                <field name="total_items_sold" sum="Total Items"/>
            </tree>
        </field>
    </record>

    <!-- Daily Sales Summary: Graph -->
    <record id="view_sd_daily_sales_graph" model="ir.ui.view">
        <field name="name">sd.daily.sales.summary.graph</field>
        <field name="model">sd.daily.sales.summary</field>
        <field name="arch" type="xml">
            <graph string="Daily Sales" type="line">
                <field name="sale_date" type="row"/>
                <field name="net_revenue" type="measure"/>
            </graph>
        </field>
    </record>

    <!-- Actions -->
    <record id="action_sd_daily_sales" model="ir.actions.act_window">
        <field name="name">Daily Sales Summary</field>
        <field name="res_model">sd.daily.sales.summary</field>
        <field name="view_mode">tree,graph</field>
    </record>

    <!-- Financial Reports Menu -->
    <menuitem id="menu_sd_financial_reports" name="Financial Reports"
              parent="menu_sd_reports" sequence="3"/>
    <menuitem id="menu_sd_daily_sales" name="Daily Sales Summary"
              parent="menu_sd_financial_reports" action="action_sd_daily_sales" sequence="1"/>

    <!-- P&L PDF Report -->
    <report id="report_sd_pnl_summary"
            model="sd.monthly.pnl"
            string="Monthly P&amp;L Report"
            report_type="qweb-pdf"
            name="sd_admin_dashboard.report_pnl_template"
            file="sd_admin_dashboard.report_pnl"/>

    <template id="report_pnl_template">
        <t t-call="web.html_container">
            <t t-call="web.external_layout">
                <div class="page">
                    <h2>Smart Distribution - Profit &amp; Loss Statement</h2>
                    <p>Period: <t t-esc="docs.get('period', {}).get('from', '')"/>
                       to <t t-esc="docs.get('period', {}).get('to', '')"/></p>
                    <p>Currency: BDT (Bangladeshi Taka)</p>

                    <table class="table table-bordered">
                        <tr class="bg-light">
                            <td><strong>Gross Revenue</strong></td>
                            <td class="text-end"><t t-esc="'৳{:,.2f}'.format(docs.get('gross_revenue_bdt', 0))"/></td>
                        </tr>
                        <tr>
                            <td>Less: Cost of Goods Sold (COGS)</td>
                            <td class="text-end">(<t t-esc="'৳{:,.2f}'.format(docs.get('cogs_bdt', 0))"/>)</td>
                        </tr>
                        <tr class="bg-light">
                            <td><strong>Gross Profit</strong></td>
                            <td class="text-end">
                                <strong><t t-esc="'৳{:,.2f}'.format(docs.get('gross_profit_bdt', 0))"/></strong>
                                (<t t-esc="docs.get('gross_margin_pct', 0)"/>%)
                            </td>
                        </tr>
                        <tr>
                            <td>Less: Marketplace Commissions</td>
                            <td class="text-end">(<t t-esc="'৳{:,.2f}'.format(docs.get('marketplace_commissions_bdt', 0))"/>)</td>
                        </tr>
                        <tr>
                            <td>Less: Delivery Costs</td>
                            <td class="text-end">(<t t-esc="'৳{:,.2f}'.format(docs.get('delivery_costs_bdt', 0))"/>)</td>
                        </tr>
                        <tr>
                            <td>Less: Refunds</td>
                            <td class="text-end">(<t t-esc="'৳{:,.2f}'.format(docs.get('refunds_bdt', 0))"/>)</td>
                        </tr>
                        <tr class="table-success">
                            <td><strong>Net Profit</strong></td>
                            <td class="text-end">
                                <strong><t t-esc="'৳{:,.2f}'.format(docs.get('net_profit_bdt', 0))"/></strong>
                                (<t t-esc="docs.get('net_margin_pct', 0)"/>%)
                            </td>
                        </tr>
                    </table>
                </div>
            </t>
        </t>
    </template>
</odoo>
```

**Task 9:** Build export to accounting CSV format.

```python
# sd_admin_dashboard/wizard/financial_export.py
import io
import csv
import base64
from odoo import models, fields, api
from datetime import timedelta


class SdFinancialExport(models.TransientModel):
    _name = 'sd.financial.export'
    _description = 'Export Financial Data to Accounting Format'

    date_from = fields.Date('From', required=True,
                            default=lambda self: fields.Date.today().replace(day=1))
    date_to = fields.Date('To', required=True, default=fields.Date.today)
    export_type = fields.Selection([
        ('daily_sales', 'Daily Sales Summary'),
        ('vat_ait', 'VAT/AIT Report'),
        ('pnl', 'P&L Summary'),
    ], default='daily_sales', required=True)
    export_file = fields.Binary('Download', readonly=True)
    export_filename = fields.Char('Filename', readonly=True)

    def action_export_csv(self):
        """Export selected financial report as CSV."""
        output = io.StringIO()
        writer = csv.writer(output)

        if self.export_type == 'daily_sales':
            writer.writerow(['Date', 'Orders', 'Gross Revenue (BDT)',
                             'Refunds (BDT)', 'Net Revenue (BDT)', 'AOV (BDT)'])
            records = self.env['sd.daily.sales.summary'].search([
                ('sale_date', '>=', self.date_from),
                ('sale_date', '<=', self.date_to),
            ], order='sale_date')
            for r in records:
                writer.writerow([r.sale_date, r.total_orders, r.gross_revenue,
                                 r.refund_amount, r.net_revenue, r.avg_order_value])

        elif self.export_type == 'vat_ait':
            data = self.env['sd.vat.ait.report'].get_vat_summary(
                self.date_from, self.date_to)
            writer.writerow(['Tax Name', 'Rate (%)', 'Type', 'Invoices',
                             'Taxable Amount (BDT)', 'Tax Amount (BDT)'])
            for t in data['tax_lines']:
                writer.writerow([t['tax_name'], t['tax_rate'], t['tax_type'],
                                 t['invoice_count'], t['taxable_amount_bdt'],
                                 t['tax_amount_bdt']])
            writer.writerow([])
            writer.writerow(['', '', '', '', 'VAT Total:', data['vat_total_bdt']])
            writer.writerow(['', '', '', '', 'AIT Total:', data['ait_total_bdt']])

        elif self.export_type == 'pnl':
            data = self.env['sd.monthly.pnl'].get_pnl(self.date_from, self.date_to)
            writer.writerow(['Line Item', 'Amount (BDT)'])
            for key, label in [
                ('gross_revenue_bdt', 'Gross Revenue'),
                ('cogs_bdt', 'COGS'),
                ('gross_profit_bdt', 'Gross Profit'),
                ('marketplace_commissions_bdt', 'Marketplace Commissions'),
                ('delivery_costs_bdt', 'Delivery Costs'),
                ('refunds_bdt', 'Refunds'),
                ('net_profit_bdt', 'Net Profit'),
            ]:
                writer.writerow([label, data.get(key, 0)])

        csv_data = output.getvalue().encode('utf-8-sig')  # BOM for Excel
        self.export_file = base64.b64encode(csv_data)
        self.export_filename = f"{self.export_type}_{self.date_from}_{self.date_to}.csv"

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sd.financial.export',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }
```

**Task 10:** Add security access for financial report models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_daily_sales_mgr,sd.daily.sales.summary.mgr,model_sd_daily_sales_summary,account.group_account_manager,1,0,0,0
access_sd_payment_brkdn_mgr,sd.payment.breakdown.mgr,model_sd_payment_breakdown,account.group_account_manager,1,1,1,0
access_sd_cod_collection_mgr,sd.cod.collection.mgr,model_sd_cod_collection,account.group_account_manager,1,1,1,0
access_sd_vat_ait_mgr,sd.vat.ait.report.mgr,model_sd_vat_ait_report,account.group_account_manager,1,1,1,0
access_sd_mkt_commission_mgr,sd.marketplace.commission.mgr,model_sd_marketplace_commission,account.group_account_manager,1,1,1,0
access_sd_refund_impact_mgr,sd.refund.impact.mgr,model_sd_refund_impact,account.group_account_manager,1,1,1,0
access_sd_monthly_pnl_mgr,sd.monthly.pnl.mgr,model_sd_monthly_pnl,account.group_account_manager,1,1,1,0
access_sd_fin_export_mgr,sd.financial.export.mgr,model_sd_financial_export,account.group_account_manager,1,1,1,1
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | account.move, QWeb PDF, SQL views |
| PostgreSQL | 16+ | CTEs, aggregate queries, date_trunc |
| sd_bangladesh_vat | 19.0 | Tax configuration (VAT 15%, AIT) |
| sd_courier_integration | 19.0 | COD collection and delivery charges |
| Python csv | stdlib | Accounting CSV export |
| QWeb | 19.0 | P&L PDF rendering |

**Time Estimate:** 5 hours

**Success Criteria:**

- Daily sales summary shows correct orders, revenue, refunds, net per day
- Payment breakdown percentages sum to 100% across methods
- COD collection report shows collected/pending/failed with per-courier breakdown
- VAT report totals match Odoo Tax Report (Accounting > Reports > Tax Report)
- AIT amounts calculated from posted invoices with AIT tax lines
- Marketplace commissions tracked per channel with fee percentage
- Refund impact shows lost revenue and associated delivery costs
- P&L net profit = revenue - COGS - commissions - delivery - refunds
- CSV export opens correctly in Excel with BDT amounts
- PDF P&L renders with proper ৳ formatting

**Validation Steps:**

```bash
# 1. Update module
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Verify daily sales SQL view
psql -d smart_distribution -c "
  SELECT sale_date, total_orders, net_revenue
  FROM sd_daily_sales_summary ORDER BY sale_date DESC LIMIT 5;
"

# 3. Test VAT report
./odoo-bin shell -c odoo.conf <<< "
vat = env['sd.vat.ait.report'].get_vat_summary()
print(f\"VAT: {vat['vat_total_bdt']}, AIT: {vat['ait_total_bdt']}\")
"

# 4. Test P&L
./odoo-bin shell -c odoo.conf <<< "
pnl = env['sd.monthly.pnl'].get_pnl()
print(f\"Revenue: {pnl['gross_revenue_bdt']}, Net: {pnl['net_profit_bdt']}\")
"

# 5. Test COD collection
./odoo-bin shell -c odoo.conf <<< "
cod = env['sd.cod.collection'].get_cod_status(30)
print(cod['totals'])
"

# 6. Verify VAT against Odoo native report
# Navigate: Accounting > Reporting > Tax Report
# Compare totals with sd.vat.ait.report output
```

**Troubleshooting Tips:**

- **Daily sales summary shows zero refunds:** Ensure credit notes (account.move with move_type='out_refund') are in 'posted' state. Draft refunds are not counted.
- **VAT report empty:** Verify `account_tax` records exist with names containing 'VAT' or 'AIT'. Check `sd_bangladesh_vat` module is installed and taxes are linked to invoice lines.
- **COD collection data missing:** Requires `sd_courier_shipment.cod_collected` boolean and `cod_amount` float fields from Phase 7. If fields missing, the query returns zeros.
- **P&L COGS = 0:** Ensure `product_template.standard_price` (cost) is set for all products. COGS = qty_sold * standard_price.
- **Marketplace commissions = 0:** Fields `sd_marketplace_commission` and `sd_marketplace_fee` must exist on `sale.order`. Add them: `ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS sd_marketplace_commission NUMERIC DEFAULT 0;`
- **CSV encoding issues:** The export uses UTF-8 BOM (`utf-8-sig`) for Excel compatibility. If still garbled, open in Excel via Data > From Text with UTF-8 encoding selected.

---

### Milestone 11.7: Marketplace Performance Dashboard

**Objective:** Build a unified marketplace comparison dashboard showing orders, revenue, AOV, cancellation rate, and return rate per channel (D2C, Foodpanda, Rokomari, Othoba, Chaldal). Include revenue contribution stacked bar chart, channel-wise profitability, fee/commission tracking, best products per channel, month-over-month growth trends, settlement tracking, and channel health indicators.

**Dependencies:**

- `sale.order` with `sd_channel`, `sd_marketplace_commission`, `sd_marketplace_fee`
- `sd_marketplace_connector` module with settlement data
- Milestones 11.1, 11.2, 11.6 completed
- Account module for refund data

**Tasks:**

**Task 1:** Create comprehensive channel comparison SQL view.

```python
# sd_admin_dashboard/report/sd_channel_comparison.py
from odoo import models, fields, tools


class SdChannelComparison(models.Model):
    _name = 'sd.channel.comparison'
    _description = 'Channel Performance Comparison'
    _auto = False
    _order = 'total_revenue desc'

    sd_channel = fields.Char('Channel', readonly=True)
    period_month = fields.Date('Month', readonly=True)
    order_count = fields.Integer('Orders', readonly=True)
    total_revenue = fields.Float('Revenue (BDT)', readonly=True)
    avg_order_value = fields.Float('AOV (BDT)', readonly=True)
    cancelled_orders = fields.Integer('Cancelled', readonly=True)
    cancel_rate = fields.Float('Cancel Rate %', readonly=True)
    returned_orders = fields.Integer('Returns', readonly=True)
    return_rate = fields.Float('Return Rate %', readonly=True)
    commission_total = fields.Float('Commission (BDT)', readonly=True)
    delivery_cost = fields.Float('Delivery Cost (BDT)', readonly=True)
    net_profit = fields.Float('Net Profit (BDT)', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                WITH channel_orders AS (
                    SELECT
                        COALESCE(so.sd_channel, 'D2C') AS sd_channel,
                        date_trunc('month', so.date_order)::date AS period_month,
                        COUNT(*) FILTER (WHERE so.state IN ('sale','done')) AS order_count,
                        SUM(CASE WHEN so.state IN ('sale','done')
                            THEN so.amount_total ELSE 0 END) AS total_revenue,
                        COUNT(*) FILTER (WHERE so.state = 'cancel') AS cancelled_orders,
                        SUM(COALESCE(so.sd_marketplace_commission, 0)) AS commission_total,
                        SUM(COALESCE(so.sd_marketplace_fee, 0)) AS fee_total
                    FROM sale_order so
                    GROUP BY so.sd_channel, date_trunc('month', so.date_order)
                ),
                channel_returns AS (
                    SELECT
                        COALESCE(so.sd_channel, 'D2C') AS sd_channel,
                        date_trunc('month', am.invoice_date)::date AS period_month,
                        COUNT(DISTINCT am.id) AS returned_orders
                    FROM account_move am
                    LEFT JOIN sale_order so ON am.invoice_origin = so.name
                    WHERE am.move_type = 'out_refund' AND am.state = 'posted'
                    GROUP BY so.sd_channel, date_trunc('month', am.invoice_date)
                ),
                channel_delivery AS (
                    SELECT
                        COALESCE(so.sd_channel, 'D2C') AS sd_channel,
                        date_trunc('month', cs.create_date)::date AS period_month,
                        SUM(cs.delivery_charge) AS delivery_cost
                    FROM sd_courier_shipment cs
                    JOIN sale_order so ON cs.sale_order_id = so.id
                    GROUP BY so.sd_channel, date_trunc('month', cs.create_date)
                )
                SELECT
                    row_number() OVER () AS id,
                    co.sd_channel,
                    co.period_month,
                    co.order_count,
                    co.total_revenue,
                    CASE WHEN co.order_count > 0
                         THEN co.total_revenue / co.order_count ELSE 0
                    END AS avg_order_value,
                    co.cancelled_orders,
                    CASE WHEN (co.order_count + co.cancelled_orders) > 0
                         THEN ROUND(co.cancelled_orders::numeric
                              / (co.order_count + co.cancelled_orders) * 100, 2)
                         ELSE 0 END AS cancel_rate,
                    COALESCE(cr.returned_orders, 0) AS returned_orders,
                    CASE WHEN co.order_count > 0
                         THEN ROUND(COALESCE(cr.returned_orders, 0)::numeric
                              / co.order_count * 100, 2)
                         ELSE 0 END AS return_rate,
                    co.commission_total + co.fee_total AS commission_total,
                    COALESCE(cd.delivery_cost, 0) AS delivery_cost,
                    co.total_revenue - co.commission_total - co.fee_total
                        - COALESCE(cd.delivery_cost, 0) AS net_profit
                FROM channel_orders co
                LEFT JOIN channel_returns cr
                    ON co.sd_channel = cr.sd_channel
                    AND co.period_month = cr.period_month
                LEFT JOIN channel_delivery cd
                    ON co.sd_channel = cd.sd_channel
                    AND co.period_month = cd.period_month
                WHERE co.order_count > 0
            )
        """ % self._table)
```

**Task 2:** Create best-performing products per channel report.

```python
# sd_admin_dashboard/models/channel_top_products.py
from odoo import models, fields, api
from datetime import timedelta


class SdChannelTopProducts(models.TransientModel):
    _name = 'sd.channel.top.products'
    _description = 'Best Products per Channel'

    @api.model
    def get_top_by_channel(self, days=30, limit_per_channel=5):
        """Top N products for each sales channel."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            WITH ranked AS (
                SELECT
                    COALESCE(so.sd_channel, 'D2C') AS channel,
                    pt.name->>'en_US' AS product_name,
                    SUM(sol.price_subtotal) AS revenue,
                    SUM(sol.product_uom_qty) AS qty_sold,
                    ROW_NUMBER() OVER (
                        PARTITION BY so.sd_channel
                        ORDER BY SUM(sol.price_subtotal) DESC
                    ) AS rank
                FROM sale_order_line sol
                JOIN sale_order so ON sol.order_id = so.id
                JOIN product_product pp ON sol.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                WHERE so.state IN ('sale', 'done')
                  AND so.date_order >= %s
                GROUP BY so.sd_channel, pt.id, pt.name
            )
            SELECT channel, product_name, revenue, qty_sold, rank
            FROM ranked
            WHERE rank <= %s
            ORDER BY channel, rank
        """, (date_from, limit_per_channel))
        return self.env.cr.dictfetchall()
```

**Task 3:** Build month-over-month channel growth trends.

```python
# sd_admin_dashboard/models/channel_growth.py
from odoo import models, fields, api


class SdChannelGrowth(models.TransientModel):
    _name = 'sd.channel.growth'
    _description = 'Channel Growth Trends MoM'

    @api.model
    def get_growth_trends(self, months=6):
        """Month-over-month growth rate per channel."""
        self.env.cr.execute("""
            WITH monthly AS (
                SELECT
                    COALESCE(sd_channel, 'D2C') AS channel,
                    date_trunc('month', date_order)::date AS month,
                    SUM(amount_total) AS revenue,
                    COUNT(*) AS orders
                FROM sale_order
                WHERE state IN ('sale', 'done')
                  AND date_order >= (CURRENT_DATE - INTERVAL '%s months')
                GROUP BY sd_channel, date_trunc('month', date_order)
            ),
            with_prev AS (
                SELECT *,
                    LAG(revenue) OVER (PARTITION BY channel ORDER BY month) AS prev_revenue,
                    LAG(orders) OVER (PARTITION BY channel ORDER BY month) AS prev_orders
                FROM monthly
            )
            SELECT
                channel, month, revenue, orders,
                ROUND(
                    CASE WHEN prev_revenue > 0
                    THEN (revenue - prev_revenue) / prev_revenue * 100
                    ELSE NULL END, 2
                ) AS revenue_growth_pct,
                ROUND(
                    CASE WHEN prev_orders > 0
                    THEN (orders - prev_orders)::numeric / prev_orders * 100
                    ELSE NULL END, 2
                ) AS order_growth_pct
            FROM with_prev
            ORDER BY channel, month
        """ % int(months))
        return self.env.cr.dictfetchall()
```

**Task 4:** Create marketplace settlement tracking.

```python
# sd_admin_dashboard/models/settlement_tracking.py
from odoo import models, fields, api
from datetime import timedelta


class SdSettlementTracking(models.TransientModel):
    _name = 'sd.settlement.tracking'
    _description = 'Marketplace Settlement Tracking'

    @api.model
    def get_settlement_status(self, days=60):
        """Track payments received from each marketplace."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(so.sd_channel, 'D2C') AS channel,
                SUM(so.amount_total) AS total_sales_bdt,
                SUM(COALESCE(so.sd_marketplace_commission, 0)
                    + COALESCE(so.sd_marketplace_fee, 0)) AS total_deductions_bdt,
                SUM(so.amount_total)
                    - SUM(COALESCE(so.sd_marketplace_commission, 0)
                          + COALESCE(so.sd_marketplace_fee, 0)) AS expected_settlement_bdt,
                SUM(CASE WHEN so.sd_settlement_received = TRUE
                    THEN so.sd_settlement_amount ELSE 0 END) AS received_bdt,
                SUM(CASE WHEN so.sd_settlement_received = FALSE
                    OR so.sd_settlement_received IS NULL
                    THEN so.amount_total
                         - COALESCE(so.sd_marketplace_commission, 0)
                         - COALESCE(so.sd_marketplace_fee, 0)
                    ELSE 0 END) AS pending_bdt
            FROM sale_order so
            WHERE so.state IN ('sale', 'done')
              AND so.sd_channel IS NOT NULL
              AND so.sd_channel != 'D2C'
              AND so.date_order >= %s
            GROUP BY so.sd_channel
            ORDER BY total_sales_bdt DESC
        """, (date_from,))
        return self.env.cr.dictfetchall()
```

**Task 5:** Build channel health status indicator.

```python
# sd_admin_dashboard/models/channel_health.py
from odoo import models, fields, api
from datetime import timedelta


class SdChannelHealth(models.TransientModel):
    _name = 'sd.channel.health'
    _description = 'Channel Health Status Indicators'

    # Thresholds
    CANCEL_RATE_WARN = 10.0   # > 10% = warning
    CANCEL_RATE_CRIT = 20.0   # > 20% = critical
    RETURN_RATE_WARN = 8.0
    RETURN_RATE_CRIT = 15.0

    @api.model
    def get_health_status(self, days=30):
        """Health status per channel: healthy, warning, critical."""
        date_from = fields.Datetime.now() - timedelta(days=days)
        self.env.cr.execute("""
            SELECT
                COALESCE(sd_channel, 'D2C') AS channel,
                COUNT(*) AS total_orders,
                COUNT(*) FILTER (WHERE state = 'cancel') AS cancelled,
                ROUND(
                    COUNT(*) FILTER (WHERE state = 'cancel')::numeric
                    / NULLIF(COUNT(*), 0) * 100, 2
                ) AS cancel_rate
            FROM sale_order
            WHERE create_date >= %s
            GROUP BY sd_channel
        """, (date_from,))
        channels = self.env.cr.dictfetchall()

        result = []
        for ch in channels:
            cr = ch['cancel_rate'] or 0
            if cr >= self.CANCEL_RATE_CRIT:
                status = 'critical'
            elif cr >= self.CANCEL_RATE_WARN:
                status = 'warning'
            else:
                status = 'healthy'

            result.append({
                'channel': ch['channel'],
                'total_orders': ch['total_orders'],
                'cancel_rate': cr,
                'status': status,
                'status_icon': '🔴' if status == 'critical'
                               else '🟡' if status == 'warning' else '🟢',
            })

        return result
```

**Task 6:** Register channel comparison views in Odoo.

```xml
<!-- Add to sd_admin_dashboard/report/sales_report_views.xml -->
<!-- Channel Comparison: Pivot -->
<record id="view_sd_channel_comparison_pivot" model="ir.ui.view">
    <field name="name">sd.channel.comparison.pivot</field>
    <field name="model">sd.channel.comparison</field>
    <field name="arch" type="xml">
        <pivot string="Channel Comparison">
            <field name="sd_channel" type="row"/>
            <field name="period_month" type="col" interval="month"/>
            <field name="total_revenue" type="measure"/>
            <field name="order_count" type="measure"/>
            <field name="avg_order_value" type="measure"/>
            <field name="cancel_rate" type="measure"/>
            <field name="net_profit" type="measure"/>
        </pivot>
    </field>
</record>

<!-- Channel Comparison: Stacked Bar Graph -->
<record id="view_sd_channel_comparison_graph" model="ir.ui.view">
    <field name="name">sd.channel.comparison.graph</field>
    <field name="model">sd.channel.comparison</field>
    <field name="arch" type="xml">
        <graph string="Revenue Contribution" type="bar" stacked="1">
            <field name="period_month" type="row"/>
            <field name="sd_channel" type="col"/>
            <field name="total_revenue" type="measure"/>
        </graph>
    </field>
</record>

<!-- Action -->
<record id="action_sd_channel_comparison" model="ir.actions.act_window">
    <field name="name">Channel Comparison</field>
    <field name="res_model">sd.channel.comparison</field>
    <field name="view_mode">pivot,graph,tree</field>
</record>

<!-- Menu -->
<menuitem id="menu_sd_marketplace_reports" name="Marketplace Reports"
          parent="menu_sd_reports" sequence="4"/>
<menuitem id="menu_sd_channel_comparison" name="Channel Comparison"
          parent="menu_sd_marketplace_reports"
          action="action_sd_channel_comparison" sequence="1"/>
```

**Task 7:** Wire marketplace dashboard into OWL component.

```javascript
// Extend dashboard.js for marketplace section
async _fetchMarketplaceData() {
    const [growth, health, settlements, topProducts] = await Promise.all([
        this.orm.call("sd.channel.growth", "get_growth_trends", [6]),
        this.orm.call("sd.channel.health", "get_health_status", [30]),
        this.orm.call("sd.settlement.tracking", "get_settlement_status", [60]),
        this.orm.call("sd.channel.top.products", "get_top_by_channel", [30, 5]),
    ]);
    this.state.channelGrowth = growth;
    this.state.channelHealth = health;
    this.state.settlements = settlements;
    this.state.channelTopProducts = topProducts;
}
```

**Task 8:** Add security access for marketplace report models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_channel_comp_mgr,sd.channel.comparison.mgr,model_sd_channel_comparison,sales_team.group_sale_manager,1,0,0,0
access_sd_ch_top_prod_mgr,sd.channel.top.products.mgr,model_sd_channel_top_products,sales_team.group_sale_manager,1,1,1,0
access_sd_ch_growth_mgr,sd.channel.growth.mgr,model_sd_channel_growth,sales_team.group_sale_manager,1,1,1,0
access_sd_settlement_mgr,sd.settlement.tracking.mgr,model_sd_settlement_tracking,sales_team.group_sale_manager,1,1,1,0
access_sd_ch_health_mgr,sd.channel.health.mgr,model_sd_channel_health,sales_team.group_sale_manager,1,1,1,0
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | SQL views, pivot/graph views, stacked bar |
| PostgreSQL | 16+ | CTEs, LAG window function, FILTER |
| OWL | 2.x | Dashboard marketplace widgets |
| Python | 3.12+ | Health status logic, transient models |

**Time Estimate:** 3 hours

**Success Criteria:**

- Channel comparison shows all 5 channels side-by-side with correct KPIs
- Revenue contribution stacked bar chart displays monthly breakdown per channel
- Channel profitability correctly subtracts commissions and delivery costs
- Commission percentages match marketplace agreements (Foodpanda ~15%, Rokomari ~10%, etc.)
- Best products per channel show top 5 with revenue and qty sold
- MoM growth rate calculated correctly with LAG window function
- Settlement tracking shows received vs pending amounts per marketplace
- Health indicators show green/yellow/red based on cancel rate thresholds

**Validation Steps:**

```bash
# 1. Update module
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Verify channel comparison view
psql -d smart_distribution -c "
  SELECT sd_channel, SUM(total_revenue), AVG(cancel_rate)
  FROM sd_channel_comparison GROUP BY sd_channel;
"

# 3. Test channel growth
./odoo-bin shell -c odoo.conf <<< "
growth = env['sd.channel.growth'].get_growth_trends(6)
for g in growth[:5]: print(g['channel'], g['month'], g['revenue_growth_pct'])
"

# 4. Test health status
./odoo-bin shell -c odoo.conf <<< "
health = env['sd.channel.health'].get_health_status(30)
for h in health: print(h['channel'], h['status'], h['cancel_rate'])
"

# 5. Verify stacked bar chart in Odoo
# Navigate: SD Dashboard > SD Reports > Marketplace Reports > Channel Comparison
# Switch to Graph view, verify stacked bar renders correctly
```

**Troubleshooting Tips:**

- **Channel comparison view empty:** Ensure `sd_channel` field is populated on `sale.order`. D2C orders should have NULL or 'D2C' as channel value.
- **Commission shows zero for all:** Verify `sd_marketplace_commission` and `sd_marketplace_fee` columns exist and are populated. Marketplace integration modules should set these during order sync.
- **Settlement fields missing:** Fields `sd_settlement_received` and `sd_settlement_amount` may need to be added to `sale.order` if not present from Phase 6-9.
- **Stacked bar not stacking:** Ensure Odoo graph view has `stacked="1"` attribute. Verify `type="bar"` not `type="line"`.
- **Growth rate NULL for first month:** Expected behavior since LAG returns NULL for the first row in each partition (no previous month to compare).
- **Health status all 'healthy':** May indicate no cancelled orders or very low cancel rate, which is good. To test, create some cancelled orders and re-check.

---

### Milestone 11.8: Automated Report Scheduling

**Objective:** Implement automated report generation and email distribution using Odoo ir.cron scheduled actions. Set up daily sales summary email to management, weekly comprehensive report to CEO/COO, monthly analytics PDF package. Build a custom report builder for selecting metrics/date range/channels/format. Create report template library for saving favorites. Implement report caching with Redis for performance. Optionally integrate scheduled export to Google Sheets API.

**Dependencies:**

- All report models from Milestones 11.1-11.7 operational
- Odoo SMTP mail server configured (Settings > Technical > Email > Outgoing Mail Servers)
- Redis 7+ for report caching
- `sd_admin_dashboard` module installed and working

**Tasks:**

**Task 1:** Create ir.cron scheduled actions for daily/weekly/monthly reports.

```xml
<!-- sd_admin_dashboard/data/cron_jobs.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- Daily Sales Summary Email - runs daily at 23:30 BDT -->
        <record id="cron_daily_sales_email" model="ir.cron">
            <field name="name">SD Report: Daily Sales Summary Email</field>
            <field name="model_id" ref="model_sd_report_scheduler"/>
            <field name="state">code</field>
            <field name="code">model.send_daily_sales_summary()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="nextcall">2025-01-01 17:30:00</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
            <field name="priority">5</field>
        </record>

        <!-- Weekly Comprehensive Report - runs every Sunday at 20:00 BDT -->
        <record id="cron_weekly_report" model="ir.cron">
            <field name="name">SD Report: Weekly Comprehensive to CEO/COO</field>
            <field name="model_id" ref="model_sd_report_scheduler"/>
            <field name="state">code</field>
            <field name="code">model.send_weekly_comprehensive_report()</field>
            <field name="interval_number">7</field>
            <field name="interval_type">days</field>
            <field name="nextcall">2025-01-05 14:00:00</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
            <field name="priority">10</field>
        </record>

        <!-- Monthly Analytics PDF - runs 1st of each month at 08:00 BDT -->
        <record id="cron_monthly_analytics" model="ir.cron">
            <field name="name">SD Report: Monthly Analytics Package PDF</field>
            <field name="model_id" ref="model_sd_report_scheduler"/>
            <field name="state">code</field>
            <field name="code">model.send_monthly_analytics_package()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">months</field>
            <field name="nextcall">2025-02-01 02:00:00</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
            <field name="priority">15</field>
        </record>

        <!-- Redis cache refresh for report data - every 15 minutes -->
        <record id="cron_report_cache_refresh" model="ir.cron">
            <field name="name">SD Report: Refresh Redis Cache</field>
            <field name="model_id" ref="model_sd_report_cache"/>
            <field name="state">code</field>
            <field name="code">model.refresh_report_cache()</field>
            <field name="interval_number">15</field>
            <field name="interval_type">minutes</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
            <field name="priority">1</field>
        </record>

    </data>
</odoo>
```

**Task 2:** Create the report scheduler model with email distribution.

```python
# sd_admin_dashboard/models/report_scheduler.py
from odoo import models, fields, api
from datetime import datetime, timedelta
import logging
import base64

_logger = logging.getLogger(__name__)


class SdReportScheduler(models.Model):
    _name = 'sd.report.scheduler'
    _description = 'Automated Report Scheduler'

    name = fields.Char('Report Name', required=True)
    report_type = fields.Selection([
        ('daily_sales', 'Daily Sales Summary'),
        ('weekly_comprehensive', 'Weekly Comprehensive'),
        ('monthly_analytics', 'Monthly Analytics Package'),
    ], required=True)
    recipient_ids = fields.Many2many('res.partner', string='Recipients')
    active = fields.Boolean(default=True)
    last_run = fields.Datetime('Last Run')

    @api.model
    def send_daily_sales_summary(self):
        """Send daily sales summary email to management team."""
        _logger.info("Generating daily sales summary report...")

        # Gather data
        today = fields.Date.today()
        pnl = self.env['sd.monthly.pnl'].get_pnl(today, today)
        channel_data = self.env['sd.sales.payment.method'].get_payment_breakdown(1)
        kpi = self.env['sd.dashboard.kpi'].get_dashboard_data()

        # Build email body
        body = f"""
        <h2>Smart Distribution - Daily Sales Summary</h2>
        <p><strong>Date:</strong> {today}</p>
        <table style="border-collapse: collapse; width: 100%;">
            <tr style="background: #4472C4; color: white;">
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>Metric</strong></td>
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>Value</strong></td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;">Total Orders</td>
                <td style="padding: 8px; border: 1px solid #ddd;">{kpi.get('today_orders', 0)}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;">Gross Revenue</td>
                <td style="padding: 8px; border: 1px solid #ddd;">
                    ৳{pnl.get('gross_revenue_bdt', 0):,.2f}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;">Net Revenue</td>
                <td style="padding: 8px; border: 1px solid #ddd;">
                    ৳{pnl.get('net_profit_bdt', 0):,.2f}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;">Pending Orders</td>
                <td style="padding: 8px; border: 1px solid #ddd;">{kpi.get('pending_orders', 0)}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;">Low Stock Alerts</td>
                <td style="padding: 8px; border: 1px solid #ddd;">{kpi.get('low_stock_alerts', 0)}</td>
            </tr>
        </table>
        """

        # Get recipients (management group)
        managers = self.env['res.users'].search([
            ('groups_id', 'in', self.env.ref('sales_team.group_sale_manager').id)
        ])

        for manager in managers:
            if manager.partner_id.email:
                mail_values = {
                    'subject': f'[SD] Daily Sales Summary - {today}',
                    'body_html': body,
                    'email_to': manager.partner_id.email,
                    'email_from': self.env.company.email or 'noreply@smartdistribution.com.bd',
                }
                self.env['mail.mail'].sudo().create(mail_values).send()

        _logger.info("Daily sales summary sent to %d recipients", len(managers))

    @api.model
    def send_weekly_comprehensive_report(self):
        """Send weekly comprehensive report to CEO/COO as PDF attachment."""
        _logger.info("Generating weekly comprehensive report...")

        today = fields.Date.today()
        week_start = today - timedelta(days=7)

        # Generate PDF report content
        pnl = self.env['sd.monthly.pnl'].get_pnl(week_start, today)
        segments = self.env['sd.customer.segmentation'].get_segments()
        fulfillment = self.env['sd.fulfillment.summary'].get_summary(7)
        health = self.env['sd.channel.health'].get_health_status(7)

        body = self._build_weekly_html(pnl, segments, fulfillment, health, week_start, today)

        # Send to configured CEO/COO partners
        exec_group = self.env.ref('sd_admin_dashboard.group_sd_executive', raise_if_not_found=False)
        recipients = self.env['res.users'].search([
            ('groups_id', 'in', exec_group.id)
        ]) if exec_group else self.env['res.users'].browse()

        # Fallback to sale managers if no exec group
        if not recipients:
            recipients = self.env['res.users'].search([
                ('groups_id', 'in', self.env.ref('sales_team.group_sale_manager').id)
            ])

        for user in recipients:
            if user.partner_id.email:
                self.env['mail.mail'].sudo().create({
                    'subject': f'[SD] Weekly Report - {week_start} to {today}',
                    'body_html': body,
                    'email_to': user.partner_id.email,
                }).send()

        _logger.info("Weekly report sent to %d recipients", len(recipients))

    @api.model
    def send_monthly_analytics_package(self):
        """Generate and send monthly analytics PDF package."""
        _logger.info("Generating monthly analytics package...")
        today = fields.Date.today()
        month_start = today.replace(day=1) - timedelta(days=1)
        month_start = month_start.replace(day=1)
        month_end = today.replace(day=1) - timedelta(days=1)

        # Generate PDF using QWeb
        pnl_data = self.env['sd.monthly.pnl'].get_pnl(month_start, month_end)
        report_action = self.env.ref('sd_admin_dashboard.report_sd_pnl_summary')
        pdf_content, _ = report_action._render_qweb_pdf(
            report_action.id, data=pnl_data)

        attachment = self.env['ir.attachment'].create({
            'name': f'Monthly_Analytics_{month_start.strftime("%Y_%m")}.pdf',
            'type': 'binary',
            'datas': base64.b64encode(pdf_content),
            'mimetype': 'application/pdf',
        })

        managers = self.env['res.users'].search([
            ('groups_id', 'in', self.env.ref('sales_team.group_sale_manager').id)
        ])

        for user in managers:
            if user.partner_id.email:
                self.env['mail.mail'].sudo().create({
                    'subject': f'[SD] Monthly Analytics - {month_start.strftime("%B %Y")}',
                    'body_html': '<p>Please find attached the monthly analytics package.</p>',
                    'email_to': user.partner_id.email,
                    'attachment_ids': [(4, attachment.id)],
                }).send()

        _logger.info("Monthly analytics package sent")

    def _build_weekly_html(self, pnl, segments, fulfillment, health,
                           week_start, today):
        """Build HTML body for weekly report."""
        segment_rows = ''.join(
            f"<tr><td style='padding:6px;border:1px solid #ddd;'>{s['segment']}</td>"
            f"<td style='padding:6px;border:1px solid #ddd;'>{s['customer_count']}</td></tr>"
            for s in segments
        )
        return f"""
        <h2>Smart Distribution - Weekly Report</h2>
        <p>{week_start} to {today}</p>
        <h3>Financial Summary</h3>
        <p>Revenue: ৳{pnl['gross_revenue_bdt']:,.2f} |
           Net Profit: ৳{pnl['net_profit_bdt']:,.2f} |
           Margin: {pnl['net_margin_pct']}%</p>
        <h3>Customer Segments</h3>
        <table style="border-collapse:collapse;">
            <tr style="background:#4472C4;color:white;">
                <td style="padding:6px;border:1px solid #ddd;">Segment</td>
                <td style="padding:6px;border:1px solid #ddd;">Count</td>
            </tr>
            {segment_rows}
        </table>
        <h3>Fulfillment</h3>
        <p>Avg Processing: {fulfillment.get('avg_processing_hours', 0)}h |
           On-time Rate: {fulfillment.get('ontime_rate', 0)}%</p>
        """
```

**Task 3:** Build report template library (save/load favorite configurations).

```python
# sd_admin_dashboard/models/report_template.py
from odoo import models, fields, api
import json


class SdReportTemplate(models.Model):
    _name = 'sd.report.template'
    _description = 'Saved Report Configuration Template'
    _order = 'name'

    name = fields.Char('Template Name', required=True)
    user_id = fields.Many2one('res.users', 'Created By', default=lambda self: self.env.user)
    report_type = fields.Selection([
        ('sales', 'Sales Report'),
        ('inventory', 'Inventory Report'),
        ('financial', 'Financial Report'),
        ('customer', 'Customer Report'),
        ('fulfillment', 'Fulfillment Report'),
        ('marketplace', 'Marketplace Report'),
    ], required=True)
    config_json = fields.Text('Configuration (JSON)')
    date_range_type = fields.Selection([
        ('today', 'Today'), ('7d', 'Last 7 Days'),
        ('30d', 'Last 30 Days'), ('custom', 'Custom Range'),
    ], default='30d')
    channel_filter = fields.Char('Channel Filter', default='all')
    output_format = fields.Selection([
        ('screen', 'On Screen'), ('pdf', 'PDF'),
        ('xlsx', 'Excel'), ('csv', 'CSV'),
    ], default='screen')
    is_shared = fields.Boolean('Shared with Team', default=False)

    def load_config(self):
        """Load saved configuration and redirect to report."""
        config = json.loads(self.config_json) if self.config_json else {}
        return {
            'type': 'ir.actions.act_window',
            'name': self.name,
            'res_model': config.get('model', 'sd.sales.by.channel'),
            'view_mode': config.get('view_mode', 'pivot,graph,tree'),
            'context': config.get('context', {}),
            'domain': config.get('domain', []),
        }
```

**Task 4:** Create custom report builder wizard.

```python
# sd_admin_dashboard/wizard/report_builder.py
from odoo import models, fields, api
from datetime import timedelta
import json


class SdReportBuilder(models.TransientModel):
    _name = 'sd.report.builder'
    _description = 'Custom Report Builder'

    name = fields.Char('Report Title', default='Custom Report')
    report_type = fields.Selection([
        ('sales', 'Sales Metrics'),
        ('inventory', 'Inventory Metrics'),
        ('financial', 'Financial Metrics'),
        ('customer', 'Customer Metrics'),
        ('fulfillment', 'Fulfillment Metrics'),
    ], required=True, default='sales')

    date_from = fields.Date('From', default=lambda self: fields.Date.today() - timedelta(days=30))
    date_to = fields.Date('To', default=fields.Date.today)

    channel_ids = fields.Selection([
        ('all', 'All Channels'), ('D2C', 'D2C Only'),
        ('foodpanda', 'Foodpanda'), ('rokomari', 'Rokomari'),
        ('othoba', 'Othoba'), ('chaldal', 'Chaldal'),
    ], default='all', string='Channel')

    output_format = fields.Selection([
        ('pivot', 'Pivot Table'), ('graph', 'Chart'),
        ('pdf', 'PDF Download'), ('xlsx', 'Excel Download'),
    ], default='pivot', required=True)

    save_as_template = fields.Boolean('Save as Template', default=False)
    template_name = fields.Char('Template Name')

    def action_generate(self):
        """Generate the custom report based on selections."""
        model_map = {
            'sales': 'sd.sales.by.channel',
            'inventory': 'sd.stock.summary',
            'financial': 'sd.daily.sales.summary',
            'customer': 'sd.customer.clv',
            'fulfillment': 'sd.order.processing.time',
        }
        model = model_map.get(self.report_type, 'sd.sales.by.channel')

        domain = []
        if hasattr(self.env[model], 'date_order'):
            domain += [
                ('date_order', '>=', self.date_from),
                ('date_order', '<=', self.date_to),
            ]
        if self.channel_ids != 'all' and hasattr(self.env[model], 'sd_channel'):
            domain.append(('sd_channel', '=', self.channel_ids))

        # Save template if requested
        if self.save_as_template and self.template_name:
            self.env['sd.report.template'].create({
                'name': self.template_name,
                'report_type': self.report_type,
                'config_json': json.dumps({
                    'model': model,
                    'view_mode': self.output_format + ',tree',
                    'domain': domain,
                }),
                'date_range_type': 'custom',
                'channel_filter': self.channel_ids,
                'output_format': self.output_format,
            })

        if self.output_format in ('pdf', 'xlsx'):
            # Redirect to export wizard
            return self._trigger_export(model, domain)

        return {
            'type': 'ir.actions.act_window',
            'name': self.name,
            'res_model': model,
            'view_mode': f'{self.output_format},tree',
            'domain': domain,
            'target': 'current',
        }

    def _trigger_export(self, model, domain):
        """Trigger PDF or Excel export."""
        if self.output_format == 'xlsx':
            wizard = self.env['sd.sales.report.export'].create({
                'date_from': self.date_from,
                'date_to': self.date_to,
                'channel_filter': self.channel_ids,
            })
            return wizard.action_export_xlsx()
        # PDF fallback
        return {'type': 'ir.actions.report', 'report_type': 'qweb-pdf'}
```

**Task 5:** Implement Redis caching for report data.

```python
# sd_admin_dashboard/models/report_cache.py
from odoo import models, fields, api
import json
import logging

_logger = logging.getLogger(__name__)

try:
    import redis
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False
    _logger.warning("redis package not installed. Report caching disabled.")


class SdReportCache(models.Model):
    _name = 'sd.report.cache'
    _description = 'Report Cache Manager (Redis)'

    # TTL settings in seconds
    TTL_REALTIME = 900       # 15 minutes for real-time KPIs
    TTL_DAILY = 3600         # 1 hour for daily reports
    TTL_MONTHLY = 86400      # 24 hours for monthly reports

    @api.model
    def _get_redis(self):
        """Get Redis client connection."""
        if not REDIS_AVAILABLE:
            return None
        try:
            config = self.env['ir.config_parameter'].sudo()
            host = config.get_param('sd_dashboard.redis_host', 'localhost')
            port = int(config.get_param('sd_dashboard.redis_port', '6379'))
            db = int(config.get_param('sd_dashboard.redis_db', '4'))
            return redis.Redis(host=host, port=port, db=db, decode_responses=True)
        except Exception as e:
            _logger.error("Redis connection failed: %s", e)
            return None

    @api.model
    def get_cached(self, cache_key):
        """Get report data from Redis cache."""
        r = self._get_redis()
        if not r:
            return None
        try:
            data = r.get(f"sd_report:{cache_key}")
            return json.loads(data) if data else None
        except Exception:
            return None

    @api.model
    def set_cached(self, cache_key, data, ttl=None):
        """Store report data in Redis cache."""
        r = self._get_redis()
        if not r:
            return False
        try:
            ttl = ttl or self.TTL_DAILY
            r.setex(f"sd_report:{cache_key}", ttl, json.dumps(data, default=str))
            return True
        except Exception as e:
            _logger.error("Redis cache set failed: %s", e)
            return False

    @api.model
    def invalidate(self, pattern='*'):
        """Invalidate cache entries matching pattern."""
        r = self._get_redis()
        if not r:
            return
        keys = r.keys(f"sd_report:{pattern}")
        if keys:
            r.delete(*keys)
            _logger.info("Invalidated %d cache keys", len(keys))

    @api.model
    def refresh_report_cache(self):
        """Cron job: refresh commonly used report caches."""
        _logger.info("Refreshing report caches...")

        # Dashboard KPIs (15 min TTL)
        kpi_data = self.env['sd.dashboard.kpi'].get_dashboard_data()
        self.set_cached('dashboard_kpi', kpi_data, self.TTL_REALTIME)

        # Channel comparison (1 hour TTL)
        self.env.cr.execute("SELECT * FROM sd_channel_comparison")
        channel_data = self.env.cr.dictfetchall()
        self.set_cached('channel_comparison', channel_data, self.TTL_DAILY)

        # Customer segments (1 hour TTL)
        segments = self.env['sd.customer.segmentation'].get_segments()
        self.set_cached('customer_segments', segments, self.TTL_DAILY)

        _logger.info("Report cache refresh complete")
```

**Task 6:** Optional Google Sheets export integration.

```python
# sd_admin_dashboard/models/gsheets_export.py
from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)

try:
    from googleapiclient.discovery import build
    from google.oauth2.service_account import Credentials
    GSHEETS_AVAILABLE = True
except ImportError:
    GSHEETS_AVAILABLE = False


class SdGsheetsExport(models.TransientModel):
    _name = 'sd.gsheets.export'
    _description = 'Google Sheets Scheduled Export (Optional)'

    @api.model
    def export_daily_to_sheets(self):
        """Export daily sales data to Google Sheets (if configured)."""
        if not GSHEETS_AVAILABLE:
            _logger.info("Google Sheets API not available. Skipping export.")
            return

        config = self.env['ir.config_parameter'].sudo()
        spreadsheet_id = config.get_param('sd_dashboard.gsheets_spreadsheet_id')
        credentials_path = config.get_param('sd_dashboard.gsheets_credentials_path')

        if not spreadsheet_id or not credentials_path:
            _logger.info("Google Sheets not configured. Skipping.")
            return

        try:
            creds = Credentials.from_service_account_file(
                credentials_path,
                scopes=['https://www.googleapis.com/auth/spreadsheets']
            )
            service = build('sheets', 'v4', credentials=creds)

            # Get today's sales data
            today = fields.Date.today()
            pnl = self.env['sd.monthly.pnl'].get_pnl(today, today)

            values = [[
                str(today),
                pnl.get('gross_revenue_bdt', 0),
                pnl.get('cogs_bdt', 0),
                pnl.get('net_profit_bdt', 0),
                pnl.get('net_margin_pct', 0),
            ]]

            service.spreadsheets().values().append(
                spreadsheetId=spreadsheet_id,
                range='DailySales!A:E',
                valueInputOption='USER_ENTERED',
                body={'values': values},
            ).execute()

            _logger.info("Exported daily sales to Google Sheets")
        except Exception as e:
            _logger.error("Google Sheets export failed: %s", e)
```

**Task 7:** Register report builder wizard view.

```xml
<!-- sd_admin_dashboard/wizard/report_builder_views.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="view_sd_report_builder_form" model="ir.ui.view">
        <field name="name">sd.report.builder.form</field>
        <field name="model">sd.report.builder</field>
        <field name="arch" type="xml">
            <form string="Custom Report Builder">
                <group>
                    <field name="name"/>
                    <field name="report_type"/>
                    <field name="date_from"/>
                    <field name="date_to"/>
                    <field name="channel_ids"/>
                    <field name="output_format"/>
                </group>
                <group string="Save as Template">
                    <field name="save_as_template"/>
                    <field name="template_name"
                           attrs="{'invisible': [('save_as_template', '=', False)]}"/>
                </group>
                <footer>
                    <button name="action_generate" string="Generate Report"
                            type="object" class="btn-primary"/>
                    <button string="Cancel" class="btn-secondary" special="cancel"/>
                </footer>
            </form>
        </field>
    </record>

    <record id="action_sd_report_builder" model="ir.actions.act_window">
        <field name="name">Custom Report Builder</field>
        <field name="res_model">sd.report.builder</field>
        <field name="view_mode">form</field>
        <field name="target">new</field>
    </record>

    <!-- Report Templates List -->
    <record id="view_sd_report_template_tree" model="ir.ui.view">
        <field name="name">sd.report.template.tree</field>
        <field name="model">sd.report.template</field>
        <field name="arch" type="xml">
            <tree string="Report Templates">
                <field name="name"/>
                <field name="report_type"/>
                <field name="date_range_type"/>
                <field name="output_format"/>
                <field name="user_id"/>
                <field name="is_shared"/>
            </tree>
        </field>
    </record>

    <record id="action_sd_report_templates" model="ir.actions.act_window">
        <field name="name">Report Templates</field>
        <field name="res_model">sd.report.template</field>
        <field name="view_mode">tree,form</field>
    </record>

    <!-- Menu Items -->
    <menuitem id="menu_sd_report_tools" name="Report Tools"
              parent="menu_sd_reports" sequence="10"/>
    <menuitem id="menu_sd_report_builder" name="Custom Report Builder"
              parent="menu_sd_report_tools" action="action_sd_report_builder" sequence="1"/>
    <menuitem id="menu_sd_report_templates" name="Saved Templates"
              parent="menu_sd_report_tools" action="action_sd_report_templates" sequence="2"/>
</odoo>
```

**Task 8:** Add security access for scheduling models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_report_sched_mgr,sd.report.scheduler.mgr,model_sd_report_scheduler,sales_team.group_sale_manager,1,1,1,0
access_sd_report_cache_mgr,sd.report.cache.mgr,model_sd_report_cache,sales_team.group_sale_manager,1,1,1,0
access_sd_report_template_mgr,sd.report.template.mgr,model_sd_report_template,sales_team.group_sale_manager,1,1,1,1
access_sd_report_template_user,sd.report.template.user,model_sd_report_template,sales_team.group_sale_salesman,1,0,0,0
access_sd_report_builder_mgr,sd.report.builder.mgr,model_sd_report_builder,sales_team.group_sale_manager,1,1,1,0
access_sd_gsheets_mgr,sd.gsheets.export.mgr,model_sd_gsheets_export,sales_team.group_sale_manager,1,1,1,0
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | ir.cron, mail.mail, QWeb PDF |
| Redis | 7.x | Report caching with TTL |
| Python redis | 5.0.8 | Redis client library |
| Google Sheets API | v4 | Optional scheduled export |
| Python | 3.12+ | Scheduler logic, HTML templates |

**Time Estimate:** 3 hours

**Success Criteria:**

- Daily cron triggers at 23:30 BDT and sends sales summary email
- Weekly cron triggers every Sunday and emails comprehensive report
- Monthly cron generates PDF attachment and emails to management
- Custom report builder wizard opens, accepts parameters, generates report
- Report templates save and load correctly
- Redis caching reduces repeated query load (cache hit vs miss logged)
- Cache invalidation works when new data arrives
- Google Sheets export appends daily row (when configured)

**Validation Steps:**

```bash
# 1. Update module (loads cron records)
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Verify cron jobs created
psql -d smart_distribution -c "
  SELECT name, interval_number, interval_type, active
  FROM ir_cron WHERE name LIKE 'SD Report%%';
"

# 3. Manually trigger daily report
./odoo-bin shell -c odoo.conf <<< "
env['sd.report.scheduler'].send_daily_sales_summary()
"

# 4. Check email was queued
psql -d smart_distribution -c "
  SELECT subject, email_to, state FROM mail_mail
  WHERE subject LIKE '%%Daily Sales%%' ORDER BY id DESC LIMIT 3;
"

# 5. Test Redis cache
./odoo-bin shell -c odoo.conf <<< "
cache = env['sd.report.cache']
cache.set_cached('test_key', {'hello': 'world'}, 60)
print(cache.get_cached('test_key'))
"

# 6. Test report builder wizard
# Navigate: SD Dashboard > SD Reports > Report Tools > Custom Report Builder
# Fill form, click Generate Report, verify output
```

**Troubleshooting Tips:**

- **Cron not executing:** Check Settings > Technical > Automation > Scheduled Actions. Ensure cron is active. Verify `nextcall` date is in the past for immediate test. Odoo cron requires the Odoo service to be running (not `--stop-after-init`).
- **Email not sending:** Verify SMTP outgoing mail server in Settings > Technical > Email > Outgoing Mail Servers. Test with Settings > Technical > Email > Send Test Email.
- **Redis connection refused:** Ensure Redis is running: `redis-cli ping` should return PONG. Check host/port in system parameters.
- **PDF attachment empty:** Ensure QWeb report template renders correctly. Test manually: Reporting > Sales Summary PDF first.
- **Report builder returns empty:** The builder relies on SQL views. Ensure all views from previous milestones are created.
- **Google Sheets auth error:** Service account credentials file must be accessible. Share the spreadsheet with the service account email address.

---

### Milestone 11.9: Data Export & Business Intelligence Integration

**Objective:** Build bulk data export tools for products, customers, orders, and inventory in CSV, Excel, and JSON formats. Create REST API endpoints for third-party BI tools (Power BI, Tableau, Google Data Studio). Set up scheduled automated exports (daily order data dump). Implement data anonymization for GDPR-like compliance (mask customer PII in exports). Create custom SQL views for reporting queries, REST API for real-time dashboard widgets, webhook for real-time data streaming, and data dictionary documentation.

**Dependencies:**

- All report models from Milestones 11.1-11.8 operational
- Odoo REST controller infrastructure (Phase 3)
- Redis for webhook queuing
- `sd_admin_dashboard` module installed

**Tasks:**

**Task 1:** Create bulk data export controller with CSV, Excel, JSON support.

```python
# sd_admin_dashboard/controllers/data_export.py
import io
import csv
import json
import base64
from odoo import http
from odoo.http import request, content_disposition
import logging

_logger = logging.getLogger(__name__)

try:
    import xlsxwriter
except ImportError:
    xlsxwriter = None


class SdDataExportController(http.Controller):

    EXPORT_MODELS = {
        'products': {
            'model': 'product.template',
            'domain': [('sale_ok', '=', True)],
            'fields': ['name', 'default_code', 'list_price', 'standard_price',
                        'categ_id', 'qty_available', 'active'],
        },
        'customers': {
            'model': 'res.partner',
            'domain': [('customer_rank', '>', 0)],
            'fields': ['name', 'email', 'phone', 'city', 'state_id',
                        'country_id', 'create_date'],
        },
        'orders': {
            'model': 'sale.order',
            'domain': [('state', 'in', ['sale', 'done'])],
            'fields': ['name', 'partner_id', 'date_order', 'amount_total',
                        'state', 'sd_channel', 'sd_payment_method'],
        },
        'inventory': {
            'model': 'stock.quant',
            'domain': [('location_id.usage', '=', 'internal')],
            'fields': ['product_id', 'location_id', 'quantity',
                        'reserved_quantity'],
        },
    }

    @http.route('/api/v1/export/<string:data_type>',
                type='http', auth='user', methods=['GET'])
    def export_data(self, data_type, format='csv', anonymize='false', **kwargs):
        """Bulk data export endpoint.
        GET /api/v1/export/products?format=csv
        GET /api/v1/export/customers?format=xlsx&anonymize=true
        GET /api/v1/export/orders?format=json
        """
        if not request.env.user.has_group('sales_team.group_sale_manager'):
            return request.make_json_response(
                {'error': 'Unauthorized'}, status=403)

        config = self.EXPORT_MODELS.get(data_type)
        if not config:
            return request.make_json_response(
                {'error': f'Unknown data type: {data_type}'}, status=400)

        records = request.env[config['model']].sudo().search(config['domain'])
        data = records.read(config['fields'])

        # Anonymize PII if requested
        if anonymize == 'true' and data_type == 'customers':
            data = self._anonymize_pii(data)

        if format == 'json':
            return self._export_json(data, data_type)
        elif format == 'xlsx':
            return self._export_xlsx(data, data_type, config['fields'])
        else:
            return self._export_csv(data, data_type, config['fields'])

    def _anonymize_pii(self, data):
        """Mask customer PII fields for compliance."""
        for record in data:
            if 'email' in record and record['email']:
                parts = record['email'].split('@')
                record['email'] = parts[0][:2] + '***@' + parts[1] if len(parts) == 2 else '***'
            if 'phone' in record and record['phone']:
                record['phone'] = record['phone'][:4] + '****' + record['phone'][-2:]
            if 'name' in record and record['name']:
                words = record['name'].split()
                record['name'] = words[0][0] + '***' + (' ' + words[-1][0] + '***' if len(words) > 1 else '')
        return data

    def _export_csv(self, data, data_type, fields_list):
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=fields_list, extrasaction='ignore')
        writer.writeheader()
        for row in data:
            clean_row = {}
            for k, v in row.items():
                if k in fields_list:
                    clean_row[k] = v[1] if isinstance(v, (list, tuple)) else v
            writer.writerow(clean_row)

        content = output.getvalue().encode('utf-8-sig')
        return request.make_response(content, headers=[
            ('Content-Type', 'text/csv; charset=utf-8'),
            ('Content-Disposition', content_disposition(f'{data_type}_export.csv')),
        ])

    def _export_json(self, data, data_type):
        """Export as JSON with serialization of Odoo types."""
        clean_data = []
        for row in data:
            clean = {}
            for k, v in row.items():
                if isinstance(v, (list, tuple)):
                    clean[k] = v[1] if len(v) == 2 else str(v)
                else:
                    clean[k] = str(v) if hasattr(v, 'isoformat') else v
            clean_data.append(clean)

        content = json.dumps({
            'data_type': data_type,
            'count': len(clean_data),
            'records': clean_data,
        }, indent=2, ensure_ascii=False).encode('utf-8')

        return request.make_response(content, headers=[
            ('Content-Type', 'application/json; charset=utf-8'),
            ('Content-Disposition', content_disposition(f'{data_type}_export.json')),
        ])

    def _export_xlsx(self, data, data_type, fields_list):
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet(data_type.capitalize())
        hdr_fmt = workbook.add_format({'bold': True, 'bg_color': '#4472C4',
                                        'font_color': 'white'})

        for col, field in enumerate(fields_list):
            sheet.write(0, col, field, hdr_fmt)

        for row_idx, row in enumerate(data, start=1):
            for col, field in enumerate(fields_list):
                val = row.get(field, '')
                if isinstance(val, (list, tuple)):
                    val = val[1] if len(val) == 2 else str(val)
                sheet.write(row_idx, col, str(val) if val else '')

        sheet.set_column(0, len(fields_list) - 1, 18)
        workbook.close()

        return request.make_response(output.getvalue(), headers=[
            ('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
            ('Content-Disposition', content_disposition(f'{data_type}_export.xlsx')),
        ])
```

**Task 2:** Create REST API endpoints for BI tools (Power BI, Tableau).

```python
# sd_admin_dashboard/controllers/bi_api.py
from odoo import http
from odoo.http import request
import json
import logging

_logger = logging.getLogger(__name__)


class SdBiApiController(http.Controller):
    """REST API for third-party BI tool integration."""

    @http.route('/api/v1/bi/sales-summary', type='http', auth='user',
                methods=['GET'], csrf=False)
    def bi_sales_summary(self, date_from=None, date_to=None, channel=None, **kw):
        """Sales summary endpoint for Power BI / Tableau.
        GET /api/v1/bi/sales-summary?date_from=2025-01-01&date_to=2025-01-31
        """
        if not request.env.user.has_group('sales_team.group_sale_manager'):
            return request.make_json_response({'error': 'Unauthorized'}, status=403)

        where_clauses = ["so.state IN ('sale', 'done')"]
        params = []
        if date_from:
            where_clauses.append("so.date_order >= %s")
            params.append(date_from)
        if date_to:
            where_clauses.append("so.date_order <= %s")
            params.append(date_to)
        if channel and channel != 'all':
            where_clauses.append("COALESCE(so.sd_channel, 'D2C') = %s")
            params.append(channel)

        where = " AND ".join(where_clauses)

        request.env.cr.execute(f"""
            SELECT
                so.date_order::date AS date,
                COALESCE(so.sd_channel, 'D2C') AS channel,
                COUNT(*) AS orders,
                SUM(so.amount_total) AS revenue_bdt,
                AVG(so.amount_total) AS aov_bdt
            FROM sale_order so
            WHERE {where}
            GROUP BY so.date_order::date, so.sd_channel
            ORDER BY date DESC
        """, params)

        data = request.env.cr.dictfetchall()
        # Serialize dates
        for row in data:
            row['date'] = str(row['date'])
            row['revenue_bdt'] = float(row['revenue_bdt'] or 0)
            row['aov_bdt'] = float(row['aov_bdt'] or 0)

        return request.make_json_response({
            'endpoint': 'sales-summary',
            'count': len(data),
            'data': data,
        })

    @http.route('/api/v1/bi/inventory-snapshot', type='http', auth='user',
                methods=['GET'], csrf=False)
    def bi_inventory_snapshot(self, **kw):
        """Current inventory snapshot for BI dashboards."""
        if not request.env.user.has_group('stock.group_stock_manager'):
            return request.make_json_response({'error': 'Unauthorized'}, status=403)

        request.env.cr.execute("""
            SELECT
                pp.default_code AS sku,
                pt.name->>'en_US' AS product_name,
                pc.name->>'en_US' AS category,
                SUM(sq.quantity) AS on_hand,
                SUM(sq.reserved_quantity) AS reserved,
                SUM(sq.quantity - sq.reserved_quantity) AS available,
                pt.standard_price AS unit_cost_bdt,
                SUM(sq.quantity) * pt.standard_price AS stock_value_bdt
            FROM stock_quant sq
            JOIN product_product pp ON sq.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            JOIN product_category pc ON pt.categ_id = pc.id
            JOIN stock_location sl ON sq.location_id = sl.id
            WHERE sl.usage = 'internal'
            GROUP BY pp.default_code, pt.name, pc.name, pt.standard_price
            ORDER BY stock_value_bdt DESC
        """)
        data = request.env.cr.dictfetchall()
        for row in data:
            for k in ('on_hand', 'reserved', 'available', 'unit_cost_bdt', 'stock_value_bdt'):
                row[k] = float(row.get(k) or 0)

        return request.make_json_response({
            'endpoint': 'inventory-snapshot',
            'count': len(data),
            'data': data,
        })

    @http.route('/api/v1/bi/customer-metrics', type='http', auth='user',
                methods=['GET'], csrf=False)
    def bi_customer_metrics(self, **kw):
        """Customer metrics for BI tools."""
        if not request.env.user.has_group('sales_team.group_sale_manager'):
            return request.make_json_response({'error': 'Unauthorized'}, status=403)

        segments = request.env['sd.customer.segmentation'].get_segments()
        repeat = request.env['sd.repeat.purchase'].get_repeat_rate()

        return request.make_json_response({
            'endpoint': 'customer-metrics',
            'segments': segments,
            'repeat_rate': repeat,
        })
```

**Task 3:** Create scheduled automated daily order data dump.

```python
# sd_admin_dashboard/models/daily_data_dump.py
from odoo import models, fields, api
import json
import os
import logging

_logger = logging.getLogger(__name__)


class SdDailyDataDump(models.Model):
    _name = 'sd.daily.data.dump'
    _description = 'Scheduled Daily Order Data Dump'

    @api.model
    def run_daily_dump(self):
        """Cron: export yesterday's orders to JSON file for BI ingestion."""
        yesterday = fields.Date.today() - __import__('datetime').timedelta(days=1)

        self.env.cr.execute("""
            SELECT
                so.name AS order_ref,
                so.date_order,
                rp.name AS customer,
                so.amount_total AS revenue_bdt,
                COALESCE(so.sd_channel, 'D2C') AS channel,
                COALESCE(so.sd_payment_method, 'COD') AS payment_method,
                so.state,
                json_agg(json_build_object(
                    'product', pt.name->>'en_US',
                    'sku', pp.default_code,
                    'qty', sol.product_uom_qty,
                    'unit_price', sol.price_unit,
                    'subtotal', sol.price_subtotal
                )) AS line_items
            FROM sale_order so
            JOIN res_partner rp ON so.partner_id = rp.id
            JOIN sale_order_line sol ON sol.order_id = so.id
            JOIN product_product pp ON sol.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            WHERE so.date_order::date = %s
              AND so.state IN ('sale', 'done')
            GROUP BY so.id, so.name, so.date_order, rp.name,
                     so.amount_total, so.sd_channel, so.sd_payment_method, so.state
            ORDER BY so.date_order
        """, (yesterday,))

        orders = self.env.cr.dictfetchall()

        # Serialize for JSON
        for order in orders:
            order['date_order'] = str(order['date_order'])
            order['revenue_bdt'] = float(order['revenue_bdt'])

        # Write to export directory
        config = self.env['ir.config_parameter'].sudo()
        export_dir = config.get_param(
            'sd_dashboard.export_dir', '/opt/odoo19/data_exports')
        os.makedirs(export_dir, exist_ok=True)

        filepath = os.path.join(export_dir, f"orders_{yesterday}.json")
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({
                'export_date': str(yesterday),
                'order_count': len(orders),
                'orders': orders,
            }, f, indent=2, ensure_ascii=False)

        _logger.info("Daily dump: %d orders exported to %s", len(orders), filepath)

        # Also store as attachment in Odoo
        import base64
        attachment = self.env['ir.attachment'].create({
            'name': f'orders_{yesterday}.json',
            'type': 'binary',
            'datas': base64.b64encode(
                json.dumps(orders, default=str).encode('utf-8')),
            'mimetype': 'application/json',
        })
        _logger.info("Attachment created: %s (id=%d)", attachment.name, attachment.id)
```

**Task 4:** Create webhook for real-time data streaming to BI platforms.

```python
# sd_admin_dashboard/models/webhook_streamer.py
from odoo import models, fields, api
import json
import logging

_logger = logging.getLogger(__name__)

try:
    import requests as py_requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False


class SdWebhookStreamer(models.Model):
    _name = 'sd.webhook.streamer'
    _description = 'Webhook for Real-Time Data Streaming'

    name = fields.Char('Webhook Name', required=True)
    url = fields.Char('Webhook URL', required=True)
    event_type = fields.Selection([
        ('order_created', 'New Order Created'),
        ('order_shipped', 'Order Shipped'),
        ('inventory_updated', 'Inventory Updated'),
        ('payment_received', 'Payment Received'),
    ], required=True)
    active = fields.Boolean(default=True)
    secret_key = fields.Char('Secret Key (for HMAC)')
    last_triggered = fields.Datetime('Last Triggered')
    failure_count = fields.Integer('Consecutive Failures', default=0)

    @api.model
    def trigger_webhook(self, event_type, payload):
        """Send webhook notification to all active subscribers."""
        if not REQUESTS_AVAILABLE:
            _logger.warning("requests library not available for webhooks")
            return

        webhooks = self.search([
            ('event_type', '=', event_type),
            ('active', '=', True),
            ('failure_count', '<', 5),  # disable after 5 failures
        ])

        for wh in webhooks:
            try:
                headers = {
                    'Content-Type': 'application/json',
                    'X-SD-Event': event_type,
                }
                if wh.secret_key:
                    import hmac, hashlib
                    sig = hmac.new(
                        wh.secret_key.encode(),
                        json.dumps(payload, default=str).encode(),
                        hashlib.sha256
                    ).hexdigest()
                    headers['X-SD-Signature'] = sig

                resp = py_requests.post(
                    wh.url,
                    json=payload,
                    headers=headers,
                    timeout=10,
                )
                if resp.status_code < 300:
                    wh.write({
                        'last_triggered': fields.Datetime.now(),
                        'failure_count': 0,
                    })
                else:
                    wh.failure_count += 1
                    _logger.warning("Webhook %s returned %d", wh.name, resp.status_code)
            except Exception as e:
                wh.failure_count += 1
                _logger.error("Webhook %s failed: %s", wh.name, e)
```

**Task 5:** Create custom SQL views for complex reporting queries.

```python
# sd_admin_dashboard/models/custom_sql_views.py
from odoo import models, api
import logging

_logger = logging.getLogger(__name__)


class SdCustomSqlViews(models.AbstractModel):
    _name = 'sd.custom.sql.views'
    _description = 'Custom SQL Views for Reporting'

    @api.model
    def create_reporting_views(self):
        """Create additional SQL views for BI tool consumption."""

        # View: Daily KPI summary (flattened for BI)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW sd_bi_daily_kpi AS
            SELECT
                so.date_order::date AS date,
                COALESCE(so.sd_channel, 'D2C') AS channel,
                COUNT(DISTINCT so.id) AS orders,
                COUNT(DISTINCT so.partner_id) AS unique_customers,
                SUM(so.amount_total) AS revenue_bdt,
                AVG(so.amount_total) AS aov_bdt,
                SUM(sol.product_uom_qty) AS items_sold,
                COUNT(DISTINCT CASE WHEN so.state = 'cancel'
                    THEN so.id END) AS cancellations
            FROM sale_order so
            LEFT JOIN sale_order_line sol ON sol.order_id = so.id
            WHERE so.date_order IS NOT NULL
            GROUP BY so.date_order::date, so.sd_channel;
        """)

        # View: Product performance (for Tableau)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW sd_bi_product_performance AS
            SELECT
                pt.id AS product_id,
                pt.name->>'en_US' AS product_name,
                pp.default_code AS sku,
                pc.name->>'en_US' AS category,
                COALESCE(so.sd_channel, 'D2C') AS channel,
                so.date_order::date AS date,
                SUM(sol.product_uom_qty) AS qty_sold,
                SUM(sol.price_subtotal) AS revenue_bdt,
                pt.standard_price AS cost_bdt,
                SUM(sol.price_subtotal) - SUM(sol.product_uom_qty) * pt.standard_price
                    AS profit_bdt
            FROM sale_order_line sol
            JOIN sale_order so ON sol.order_id = so.id
            JOIN product_product pp ON sol.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            JOIN product_category pc ON pt.categ_id = pc.id
            WHERE so.state IN ('sale', 'done')
            GROUP BY pt.id, pt.name, pp.default_code, pc.name,
                     so.sd_channel, so.date_order::date, pt.standard_price;
        """)

        _logger.info("Custom SQL views for BI created successfully")
```

**Task 6:** Build data dictionary documentation endpoint.

```python
# sd_admin_dashboard/controllers/data_dictionary.py
from odoo import http
from odoo.http import request


class SdDataDictionaryController(http.Controller):

    @http.route('/api/v1/data-dictionary', type='http', auth='user',
                methods=['GET'], csrf=False)
    def get_data_dictionary(self, **kw):
        """Return data dictionary of all SD reporting models."""
        dictionary = {
            'sd_bi_daily_kpi': {
                'description': 'Daily KPI summary flattened for BI tools',
                'columns': {
                    'date': 'DATE - Order date',
                    'channel': 'VARCHAR - Sales channel (D2C/Foodpanda/Rokomari/Othoba/Chaldal)',
                    'orders': 'INTEGER - Number of confirmed orders',
                    'unique_customers': 'INTEGER - Distinct customer count',
                    'revenue_bdt': 'NUMERIC - Total revenue in BDT',
                    'aov_bdt': 'NUMERIC - Average order value in BDT',
                    'items_sold': 'NUMERIC - Total quantity of items sold',
                    'cancellations': 'INTEGER - Cancelled order count',
                },
            },
            'sd_bi_product_performance': {
                'description': 'Product performance per channel per day',
                'columns': {
                    'product_id': 'INTEGER - Product template ID',
                    'product_name': 'VARCHAR - Product name (English)',
                    'sku': 'VARCHAR - Product SKU/barcode',
                    'category': 'VARCHAR - Product category name',
                    'channel': 'VARCHAR - Sales channel',
                    'date': 'DATE - Order date',
                    'qty_sold': 'NUMERIC - Quantity sold',
                    'revenue_bdt': 'NUMERIC - Revenue in BDT',
                    'cost_bdt': 'NUMERIC - Unit cost in BDT',
                    'profit_bdt': 'NUMERIC - Profit (revenue - cost)',
                },
            },
            'sd_sales_by_channel': {
                'description': 'Sales aggregated by channel, date, payment method',
                'columns': {
                    'date_order': 'DATE', 'sd_channel': 'VARCHAR',
                    'order_count': 'INTEGER', 'total_revenue': 'NUMERIC',
                    'avg_order_value': 'NUMERIC', 'sd_payment_method': 'VARCHAR',
                },
            },
            'sd_stock_summary': {
                'description': 'Current stock by warehouse, category, product',
                'columns': {
                    'product_id': 'INTEGER', 'categ_id': 'INTEGER',
                    'warehouse_id': 'INTEGER', 'qty_available': 'NUMERIC',
                    'qty_unreserved': 'NUMERIC', 'stock_value': 'NUMERIC',
                },
            },
        }

        return request.make_json_response({
            'data_dictionary': dictionary,
            'bi_endpoints': [
                'GET /api/v1/bi/sales-summary',
                'GET /api/v1/bi/inventory-snapshot',
                'GET /api/v1/bi/customer-metrics',
                'GET /api/v1/export/<data_type>?format=csv|xlsx|json',
            ],
            'sql_views_for_direct_connection': [
                'sd_bi_daily_kpi',
                'sd_bi_product_performance',
                'sd_sales_by_channel',
                'sd_sales_by_category',
                'sd_stock_summary',
                'sd_stock_movement',
                'sd_daily_sales_summary',
                'sd_channel_comparison',
            ],
        })
```

**Task 7:** Add cron for daily data dump and security for new models.

```xml
<!-- Append to sd_admin_dashboard/data/cron_jobs.xml -->
<record id="cron_daily_data_dump" model="ir.cron">
    <field name="name">SD Export: Daily Order Data Dump</field>
    <field name="model_id" ref="model_sd_daily_data_dump"/>
    <field name="state">code</field>
    <field name="code">model.run_daily_dump()</field>
    <field name="interval_number">1</field>
    <field name="interval_type">days</field>
    <field name="nextcall">2025-01-01 18:00:00</field>
    <field name="numbercall">-1</field>
    <field name="active">True</field>
</record>
```

**Task 8:** Add security access for export and BI models.

```csv
# Append to sd_admin_dashboard/security/ir.model.access.csv
access_sd_daily_dump_mgr,sd.daily.data.dump.mgr,model_sd_daily_data_dump,sales_team.group_sale_manager,1,1,1,0
access_sd_webhook_mgr,sd.webhook.streamer.mgr,model_sd_webhook_streamer,sales_team.group_sale_manager,1,1,1,1
access_sd_custom_sql_mgr,sd.custom.sql.views.mgr,model_sd_custom_sql_views,sales_team.group_sale_manager,1,0,0,0
```

**Technologies:**

| Technology | Version | Purpose |
| --- | --- | --- |
| Odoo 19 CE | 19.0 | HTTP controllers, ir.attachment |
| PostgreSQL | 16+ | CREATE VIEW, json_agg, json_build_object |
| XlsxWriter | 3.2.0 | Excel bulk export |
| Python csv/json | stdlib | CSV and JSON export |
| Python requests | 2.31+ | Webhook HTTP POST delivery |
| HMAC/SHA256 | stdlib | Webhook signature verification |

**Time Estimate:** 3 hours

**Success Criteria:**

- Bulk export works for products, customers, orders, inventory in CSV/XLSX/JSON
- PII anonymization masks email (ab***@domain.com) and phone (0170****89)
- BI API endpoints return valid JSON with correct data for Power BI/Tableau
- Inventory snapshot API reflects current stock.quant data
- Daily data dump cron creates JSON file and Odoo attachment
- Webhooks trigger on configured events with HMAC signature
- Webhooks auto-disable after 5 consecutive failures
- SQL views accessible via direct PostgreSQL connection for BI tools
- Data dictionary endpoint documents all available views and columns

**Validation Steps:**

```bash
# 1. Update module
./odoo-bin -c odoo.conf -u sd_admin_dashboard --stop-after-init

# 2. Test bulk CSV export
curl -s -b cookies.txt \
  "http://localhost:8069/api/v1/export/products?format=csv" \
  -o products.csv && head -5 products.csv

# 3. Test anonymized customer export
curl -s -b cookies.txt \
  "http://localhost:8069/api/v1/export/customers?format=json&anonymize=true" \
  | python -m json.tool | head -20

# 4. Test BI sales summary API
curl -s -b cookies.txt \
  "http://localhost:8069/api/v1/bi/sales-summary?date_from=2025-01-01" \
  | python -m json.tool

# 5. Test data dictionary
curl -s -b cookies.txt \
  "http://localhost:8069/api/v1/data-dictionary" \
  | python -m json.tool

# 6. Verify SQL views for direct BI connection
psql -d smart_distribution -c "SELECT * FROM sd_bi_daily_kpi LIMIT 5;"
psql -d smart_distribution -c "SELECT * FROM sd_bi_product_performance LIMIT 5;"

# 7. Test daily data dump
./odoo-bin shell -c odoo.conf <<< "env['sd.daily.data.dump'].run_daily_dump()"
ls -la /opt/odoo19/data_exports/
```

**Troubleshooting Tips:**

- **Export returns 403:** Ensure user session is authenticated. For API testing, first login via `/web/session/authenticate` and save cookies.
- **Excel export fails:** Install xlsxwriter: `pip install xlsxwriter==3.2.0`. The CSV fallback works without it.
- **JSON export has 'datetime' not serializable:** The export controller converts datetimes to strings. If error persists, add `default=str` to `json.dumps`.
- **BI SQL view not found:** Run `create_reporting_views()` method manually via shell. Then verify with `\dv sd_bi_*` in psql.
- **Webhook timeout:** Default timeout is 10 seconds. If the receiving endpoint is slow, increase timeout in `py_requests.post`. After 5 failures, webhook auto-disables (reset failure_count to reactivate).
- **Daily dump directory permission denied:** Ensure Odoo process has write permission to `/opt/odoo19/data_exports/`. Run: `sudo mkdir -p /opt/odoo19/data_exports && sudo chown odoo:odoo /opt/odoo19/data_exports`

---
