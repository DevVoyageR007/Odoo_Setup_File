# Phase 12: Manufacturing Extension Module (sd_mrp_extension)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-013 |
| **Version** | 1.0 |
| **Phase Number** | Phase 12 |
| **Phase Duration** | Week 22 - Week 24 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Developer 2 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Quality control inspections now use OCA `quality_control_oca` module alongside native Odoo QC. Production cost reports enhanced by OCA `report_xlsx` for Excel export. The `sd_mrp_extension` module extends native MRP with Bangladesh manufacturing specifics (wet wipes, air fresheners, private label). See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Extend Odoo MRP for SD requirements | Critical |
| 2 | Implement multi-level BOM management | Critical |
| 3 | Create production cost tracking | Critical |
| 4 | Implement batch production | High |
| 5 | Create work order management | High |
| 6 | Implement quality control integration | High |
| 7 | Create production reporting | Medium |
| 8 | Implement scrap management | Medium |
| 9 | Create production planning dashboard | Medium |
| 10 | Achieve 80%+ test coverage | High |

### 1.2 Manufacturing Context

| Parameter | Value |
|-----------|-------|
| Manufacturing % | 20% of business |
| Products | Baby care, household items |
| BOM Levels | Up to 3 levels |
| Batch Tracking | Required |
| Cost Method | Actual costing |
| Quality Control | Integrated |

### 1.3 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | sd_mrp_extension module | Odoo Module |
| 2 | Enhanced BOM model | Python |
| 3 | Production cost calculator | Python |
| 4 | Work order extensions | Python |
| 5 | QC integration | Python |
| 6 | Production dashboard | QWeb Views |
| 7 | Production reports | QWeb Reports |
| 8 | Test suite | Python |

---

## 2. Milestone 1: Module Structure & BOM Enhancement

### 2.1 Module Manifest

```python
# __manifest__.py
{
    'name': 'SD Manufacturing Extension',
    'version': '19.0.1.0.0',
    'category': 'Manufacturing',
    'summary': 'Manufacturing Extension for Smart Distribution',
    'description': """
        Manufacturing Extension Module
        ==============================
        * Enhanced BOM Management
        * Production Cost Tracking
        * Batch Production
        * Work Order Management
        * Quality Control Integration
        * Production Reporting
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'sd_multi_warehouse',
        'mrp',
        'mrp_account',
        'quality_control',
        'stock_account',
    ],
    'data': [
        'security/mrp_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'views/mrp_bom_views.xml',
        'views/mrp_production_views.xml',
        'views/mrp_workorder_views.xml',
        'views/production_cost_views.xml',
        'views/mrp_dashboard_views.xml',
        'views/menus.xml',
        'reports/production_cost_report.xml',
        'reports/batch_production_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### 2.2 Enhanced BOM Model

```python
# models/mrp_bom.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError


class MrpBom(models.Model):
    """Enhanced Bill of Materials"""
    _inherit = 'mrp.bom'

    # SD Extensions
    sd_bom_type = fields.Selection([
        ('standard', 'Standard'),
        ('phantom', 'Kit/Phantom'),
        ('subcontract', 'Subcontract'),
    ], string='SD BOM Type', default='standard')

    # Cost Information
    standard_cost = fields.Float(
        string='Standard Cost',
        compute='_compute_standard_cost',
        store=True,
        digits='Product Price'
    )
    labor_cost_per_unit = fields.Float(
        string='Labor Cost/Unit',
        digits='Product Price'
    )
    overhead_cost_per_unit = fields.Float(
        string='Overhead Cost/Unit',
        digits='Product Price'
    )
    total_cost_per_unit = fields.Float(
        string='Total Cost/Unit',
        compute='_compute_total_cost',
        store=True,
        digits='Product Price'
    )

    # Production Settings
    default_batch_size = fields.Float(
        string='Default Batch Size',
        default=1.0
    )
    min_batch_size = fields.Float(
        string='Minimum Batch Size',
        default=1.0
    )
    max_batch_size = fields.Float(
        string='Maximum Batch Size',
        default=10000.0
    )

    # Quality Control
    qc_required = fields.Boolean(
        string='QC Required',
        default=True
    )
    qc_check_ids = fields.Many2many(
        'quality.point',
        string='Quality Checks'
    )

    # Yield & Loss
    expected_yield_percent = fields.Float(
        string='Expected Yield %',
        default=100.0
    )
    scrap_percent = fields.Float(
        string='Expected Scrap %',
        default=0.0
    )

    # Versioning
    version = fields.Integer(string='Version', default=1)
    is_active_version = fields.Boolean(string='Active Version', default=True)
    previous_version_id = fields.Many2one('mrp.bom', string='Previous Version')

    @api.depends('bom_line_ids.product_id', 'bom_line_ids.product_qty')
    def _compute_standard_cost(self):
        for bom in self:
            total = 0.0
            for line in bom.bom_line_ids:
                total += line.product_id.standard_price * line.product_qty
            bom.standard_cost = total / (bom.product_qty or 1)

    @api.depends('standard_cost', 'labor_cost_per_unit', 'overhead_cost_per_unit')
    def _compute_total_cost(self):
        for bom in self:
            bom.total_cost_per_unit = (
                bom.standard_cost +
                bom.labor_cost_per_unit +
                bom.overhead_cost_per_unit
            )

    def action_create_new_version(self):
        """Create a new version of BOM."""
        self.ensure_one()
        new_bom = self.copy({
            'version': self.version + 1,
            'is_active_version': True,
            'previous_version_id': self.id,
        })
        self.write({'is_active_version': False})
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.bom',
            'res_id': new_bom.id,
            'view_mode': 'form',
        }

    @api.constrains('expected_yield_percent')
    def _check_yield_percent(self):
        for bom in self:
            if not (0 < bom.expected_yield_percent <= 100):
                raise ValidationError(_('Expected yield must be between 0 and 100%'))


class MrpBomLine(models.Model):
    """Enhanced BOM Line"""
    _inherit = 'mrp.bom.line'

    # Cost tracking
    line_cost = fields.Float(
        string='Line Cost',
        compute='_compute_line_cost',
        store=True,
        digits='Product Price'
    )

    # Alternative components
    is_alternative = fields.Boolean(string='Has Alternatives')
    alternative_product_ids = fields.Many2many(
        'product.product',
        string='Alternative Products'
    )

    # Scrap
    scrap_percent = fields.Float(
        string='Scrap %',
        default=0.0
    )
    qty_with_scrap = fields.Float(
        string='Qty with Scrap',
        compute='_compute_qty_with_scrap',
        store=True
    )

    @api.depends('product_id', 'product_qty')
    def _compute_line_cost(self):
        for line in self:
            line.line_cost = line.product_id.standard_price * line.product_qty

    @api.depends('product_qty', 'scrap_percent')
    def _compute_qty_with_scrap(self):
        for line in self:
            line.qty_with_scrap = line.product_qty * (1 + line.scrap_percent / 100)
```

---

## 3. Milestone 2: Production Order Extensions

### 3.1 Enhanced Manufacturing Order

```python
# models/mrp_production.py
class MrpProduction(models.Model):
    """Enhanced Manufacturing Order"""
    _inherit = 'mrp.production'

    # SD Extensions
    sd_production_type = fields.Selection([
        ('standard', 'Standard Production'),
        ('batch', 'Batch Production'),
        ('rework', 'Rework'),
        ('sample', 'Sample/Trial'),
    ], string='Production Type', default='standard')

    # Batch Information
    batch_number = fields.Char(string='Batch Number', readonly=True, copy=False)
    lot_producing_id = fields.Many2one('stock.lot', string='Lot/Batch')

    # Cost Tracking
    production_cost_ids = fields.One2many(
        'sd.production.cost',
        'production_id',
        string='Production Costs'
    )
    total_material_cost = fields.Float(
        string='Total Material Cost',
        compute='_compute_costs',
        store=True,
        digits='Product Price'
    )
    total_labor_cost = fields.Float(
        string='Total Labor Cost',
        compute='_compute_costs',
        store=True,
        digits='Product Price'
    )
    total_overhead_cost = fields.Float(
        string='Total Overhead Cost',
        compute='_compute_costs',
        store=True,
        digits='Product Price'
    )
    total_production_cost = fields.Float(
        string='Total Production Cost',
        compute='_compute_costs',
        store=True,
        digits='Product Price'
    )
    unit_cost = fields.Float(
        string='Unit Cost',
        compute='_compute_costs',
        store=True,
        digits='Product Price'
    )

    # Variance
    standard_cost = fields.Float(
        string='Standard Cost',
        related='bom_id.total_cost_per_unit'
    )
    cost_variance = fields.Float(
        string='Cost Variance',
        compute='_compute_variance',
        store=True
    )
    cost_variance_percent = fields.Float(
        string='Variance %',
        compute='_compute_variance',
        store=True
    )

    # Quality Control
    qc_status = fields.Selection([
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
    ], string='QC Status', default='pending')
    qc_check_ids = fields.One2many(
        'sd.production.qc.check',
        'production_id',
        string='QC Checks'
    )

    # Yield Tracking
    expected_qty = fields.Float(
        string='Expected Qty',
        compute='_compute_expected_qty'
    )
    actual_yield_percent = fields.Float(
        string='Actual Yield %',
        compute='_compute_actual_yield',
        store=True
    )
    scrap_qty = fields.Float(string='Scrap Qty')
    scrap_reason = fields.Text(string='Scrap Reason')

    # Timestamps
    actual_start_date = fields.Datetime(string='Actual Start')
    actual_end_date = fields.Datetime(string='Actual End')
    production_duration = fields.Float(
        string='Duration (hours)',
        compute='_compute_duration'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('batch_number'):
                vals['batch_number'] = self.env['ir.sequence'].next_by_code(
                    'sd.mrp.production.batch'
                ) or 'New'
        return super().create(vals_list)

    @api.depends('production_cost_ids', 'production_cost_ids.amount')
    def _compute_costs(self):
        for production in self:
            costs = production.production_cost_ids
            production.total_material_cost = sum(
                costs.filtered(lambda c: c.cost_type == 'material').mapped('amount')
            )
            production.total_labor_cost = sum(
                costs.filtered(lambda c: c.cost_type == 'labor').mapped('amount')
            )
            production.total_overhead_cost = sum(
                costs.filtered(lambda c: c.cost_type == 'overhead').mapped('amount')
            )
            production.total_production_cost = (
                production.total_material_cost +
                production.total_labor_cost +
                production.total_overhead_cost
            )
            if production.qty_produced:
                production.unit_cost = production.total_production_cost / production.qty_produced
            else:
                production.unit_cost = 0

    @api.depends('unit_cost', 'standard_cost')
    def _compute_variance(self):
        for production in self:
            production.cost_variance = production.unit_cost - (production.standard_cost or 0)
            if production.standard_cost:
                production.cost_variance_percent = (
                    production.cost_variance / production.standard_cost
                ) * 100
            else:
                production.cost_variance_percent = 0

    @api.depends('product_qty', 'bom_id.expected_yield_percent')
    def _compute_expected_qty(self):
        for production in self:
            yield_pct = production.bom_id.expected_yield_percent or 100
            production.expected_qty = production.product_qty * (yield_pct / 100)

    @api.depends('qty_produced', 'expected_qty')
    def _compute_actual_yield(self):
        for production in self:
            if production.expected_qty:
                production.actual_yield_percent = (
                    production.qty_produced / production.expected_qty
                ) * 100
            else:
                production.actual_yield_percent = 0

    @api.depends('actual_start_date', 'actual_end_date')
    def _compute_duration(self):
        for production in self:
            if production.actual_start_date and production.actual_end_date:
                delta = production.actual_end_date - production.actual_start_date
                production.production_duration = delta.total_seconds() / 3600
            else:
                production.production_duration = 0

    def button_mark_done(self):
        """Override to add cost calculation."""
        res = super().button_mark_done()
        for production in self:
            production._calculate_production_costs()
            production.actual_end_date = fields.Datetime.now()
        return res

    def _calculate_production_costs(self):
        """Calculate and record production costs."""
        self.ensure_one()
        ProductionCost = self.env['sd.production.cost']

        # Clear existing costs
        self.production_cost_ids.unlink()

        # Material costs from consumed components
        for move in self.move_raw_ids.filtered(lambda m: m.state == 'done'):
            ProductionCost.create({
                'production_id': self.id,
                'cost_type': 'material',
                'description': f"Raw Material: {move.product_id.name}",
                'quantity': move.quantity,
                'unit_cost': move.product_id.standard_price,
                'amount': move.quantity * move.product_id.standard_price,
            })

        # Labor costs from work orders
        for workorder in self.workorder_ids:
            if workorder.duration:
                labor_rate = workorder.workcenter_id.costs_hour or 0
                ProductionCost.create({
                    'production_id': self.id,
                    'cost_type': 'labor',
                    'description': f"Labor: {workorder.name}",
                    'quantity': workorder.duration / 60,  # Hours
                    'unit_cost': labor_rate,
                    'amount': (workorder.duration / 60) * labor_rate,
                })

        # Overhead costs (from BOM)
        if self.bom_id.overhead_cost_per_unit:
            ProductionCost.create({
                'production_id': self.id,
                'cost_type': 'overhead',
                'description': 'Manufacturing Overhead',
                'quantity': self.qty_produced,
                'unit_cost': self.bom_id.overhead_cost_per_unit,
                'amount': self.qty_produced * self.bom_id.overhead_cost_per_unit,
            })
```

### 3.2 Production Cost Model

```python
# models/production_cost.py
class ProductionCost(models.Model):
    """Production Cost Tracking"""
    _name = 'sd.production.cost'
    _description = 'Production Cost'

    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order',
        required=True,
        ondelete='cascade'
    )
    cost_type = fields.Selection([
        ('material', 'Material'),
        ('labor', 'Labor'),
        ('overhead', 'Overhead'),
        ('other', 'Other'),
    ], string='Cost Type', required=True)
    description = fields.Char(string='Description')
    quantity = fields.Float(string='Quantity')
    uom_id = fields.Many2one('uom.uom', string='UOM')
    unit_cost = fields.Float(string='Unit Cost', digits='Product Price')
    amount = fields.Float(string='Amount', digits='Product Price')
    currency_id = fields.Many2one(
        'res.currency',
        related='production_id.company_id.currency_id'
    )

    # Reference
    move_id = fields.Many2one('stock.move', string='Stock Move')
    workorder_id = fields.Many2one('mrp.workorder', string='Work Order')
    account_id = fields.Many2one('account.account', string='Account')
```

---

## 4. Milestone 3: Work Order Extensions

### 4.1 Enhanced Work Order

```python
# models/mrp_workorder.py
class MrpWorkorder(models.Model):
    """Enhanced Work Order"""
    _inherit = 'mrp.workorder'

    # SD Extensions
    planned_start = fields.Datetime(string='Planned Start')
    planned_end = fields.Datetime(string='Planned End')

    # Labor Tracking
    worker_ids = fields.Many2many('hr.employee', string='Workers')
    labor_hours = fields.Float(string='Labor Hours')
    labor_cost = fields.Float(
        string='Labor Cost',
        compute='_compute_labor_cost',
        store=True
    )

    # Instructions
    work_instructions = fields.Html(string='Work Instructions')
    safety_notes = fields.Text(string='Safety Notes')

    # Quality
    qc_check_required = fields.Boolean(string='QC Required')
    qc_passed = fields.Boolean(string='QC Passed')
    qc_notes = fields.Text(string='QC Notes')

    # Scrap
    scrap_qty = fields.Float(string='Scrap Qty')
    scrap_reason_id = fields.Many2one('sd.scrap.reason', string='Scrap Reason')

    @api.depends('duration', 'workcenter_id.costs_hour')
    def _compute_labor_cost(self):
        for workorder in self:
            hours = workorder.duration / 60 if workorder.duration else 0
            rate = workorder.workcenter_id.costs_hour or 0
            workorder.labor_cost = hours * rate

    def record_production_with_qc(self):
        """Record production with QC check."""
        self.ensure_one()
        if self.qc_check_required and not self.qc_passed:
            raise UserError(_('QC check must pass before recording production.'))
        return self.record_production()


class ScrapReason(models.Model):
    """Scrap Reason Master"""
    _name = 'sd.scrap.reason'
    _description = 'Scrap Reason'

    name = fields.Char(string='Reason', required=True)
    code = fields.Char(string='Code')
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)
```

---

## 5. Milestone 4: Quality Control Integration

### 5.1 Production QC Check

```python
# models/production_qc.py
class ProductionQCCheck(models.Model):
    """Production Quality Control Check"""
    _name = 'sd.production.qc.check'
    _description = 'Production QC Check'
    _inherit = ['mail.thread']

    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order',
        required=True,
        ondelete='cascade'
    )
    name = fields.Char(string='Check Name', required=True)
    check_type = fields.Selection([
        ('visual', 'Visual Inspection'),
        ('measurement', 'Measurement'),
        ('weight', 'Weight Check'),
        ('functional', 'Functional Test'),
        ('chemical', 'Chemical Test'),
    ], string='Check Type', required=True)

    # Specification
    specification = fields.Text(string='Specification')
    min_value = fields.Float(string='Min Value')
    max_value = fields.Float(string='Max Value')
    target_value = fields.Float(string='Target Value')
    uom_id = fields.Many2one('uom.uom', string='UOM')

    # Result
    actual_value = fields.Float(string='Actual Value')
    result = fields.Selection([
        ('pending', 'Pending'),
        ('pass', 'Pass'),
        ('fail', 'Fail'),
        ('conditional', 'Conditional Pass'),
    ], string='Result', default='pending')
    notes = fields.Text(string='Notes')

    # Performed by
    checked_by_id = fields.Many2one('res.users', string='Checked By')
    check_date = fields.Datetime(string='Check Date')

    # Attachments
    attachment_ids = fields.Many2many(
        'ir.attachment',
        string='Attachments'
    )

    def action_pass(self):
        """Mark QC check as passed."""
        self.write({
            'result': 'pass',
            'checked_by_id': self.env.uid,
            'check_date': fields.Datetime.now()
        })
        self._update_production_qc_status()

    def action_fail(self):
        """Mark QC check as failed."""
        self.write({
            'result': 'fail',
            'checked_by_id': self.env.uid,
            'check_date': fields.Datetime.now()
        })
        self._update_production_qc_status()

    def _update_production_qc_status(self):
        """Update production order QC status."""
        production = self.production_id
        checks = production.qc_check_ids

        if all(c.result == 'pass' for c in checks):
            production.qc_status = 'passed'
        elif any(c.result == 'fail' for c in checks):
            production.qc_status = 'failed'
        elif any(c.result in ('pass', 'fail', 'conditional') for c in checks):
            production.qc_status = 'in_progress'
```

---

## 6. Milestone 5: Production Planning

### 6.1 Production Schedule

```python
# models/production_schedule.py
class ProductionSchedule(models.Model):
    """Production Schedule"""
    _name = 'sd.production.schedule'
    _description = 'Production Schedule'
    _order = 'scheduled_date'

    name = fields.Char(string='Reference', required=True, default='New')
    scheduled_date = fields.Date(string='Scheduled Date', required=True)
    workcenter_id = fields.Many2one(
        'mrp.workcenter',
        string='Work Center',
        required=True
    )
    shift = fields.Selection([
        ('day', 'Day Shift'),
        ('evening', 'Evening Shift'),
        ('night', 'Night Shift'),
    ], string='Shift', default='day')

    # Capacity
    available_hours = fields.Float(string='Available Hours', default=8.0)
    scheduled_hours = fields.Float(
        string='Scheduled Hours',
        compute='_compute_scheduled_hours'
    )
    utilization_percent = fields.Float(
        string='Utilization %',
        compute='_compute_scheduled_hours'
    )

    # Schedule Lines
    line_ids = fields.One2many(
        'sd.production.schedule.line',
        'schedule_id',
        string='Schedule Lines'
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
    ], default='draft')

    @api.depends('line_ids.planned_hours', 'available_hours')
    def _compute_scheduled_hours(self):
        for schedule in self:
            schedule.scheduled_hours = sum(schedule.line_ids.mapped('planned_hours'))
            if schedule.available_hours:
                schedule.utilization_percent = (
                    schedule.scheduled_hours / schedule.available_hours
                ) * 100
            else:
                schedule.utilization_percent = 0


class ProductionScheduleLine(models.Model):
    """Production Schedule Line"""
    _name = 'sd.production.schedule.line'
    _description = 'Production Schedule Line'
    _order = 'sequence'

    schedule_id = fields.Many2one(
        'sd.production.schedule',
        string='Schedule',
        required=True,
        ondelete='cascade'
    )
    sequence = fields.Integer(string='Sequence', default=10)
    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order',
        required=True
    )
    product_id = fields.Many2one(
        related='production_id.product_id',
        string='Product'
    )
    product_qty = fields.Float(
        related='production_id.product_qty',
        string='Quantity'
    )
    planned_hours = fields.Float(string='Planned Hours')
    start_time = fields.Float(string='Start Time')
    end_time = fields.Float(string='End Time')
    priority = fields.Selection([
        ('0', 'Normal'),
        ('1', 'Low'),
        ('2', 'High'),
        ('3', 'Urgent'),
    ], string='Priority', default='0')
```

---

## 7. Milestone 6: Scrap Management

### 7.1 Scrap Tracking

```python
# models/mrp_scrap.py
class StockScrap(models.Model):
    """Enhanced Scrap"""
    _inherit = 'stock.scrap'

    # SD Extensions
    production_id = fields.Many2one('mrp.production', string='Manufacturing Order')
    workorder_id = fields.Many2one('mrp.workorder', string='Work Order')
    scrap_reason_id = fields.Many2one('sd.scrap.reason', string='Scrap Reason')

    # Cost
    scrap_cost = fields.Float(
        string='Scrap Cost',
        compute='_compute_scrap_cost',
        store=True
    )

    # Analysis
    is_reworkable = fields.Boolean(string='Can be Reworked')
    rework_production_id = fields.Many2one(
        'mrp.production',
        string='Rework MO'
    )

    @api.depends('scrap_qty', 'product_id.standard_price')
    def _compute_scrap_cost(self):
        for scrap in self:
            scrap.scrap_cost = scrap.scrap_qty * scrap.product_id.standard_price

    def action_create_rework_mo(self):
        """Create rework manufacturing order."""
        self.ensure_one()
        if not self.is_reworkable:
            raise UserError(_('This scrap cannot be reworked.'))

        # Find rework BOM
        rework_bom = self.env['mrp.bom'].search([
            ('product_tmpl_id', '=', self.product_id.product_tmpl_id.id),
            ('sd_bom_type', '=', 'standard'),  # Or create specific rework BOM type
        ], limit=1)

        if not rework_bom:
            raise UserError(_('No rework BOM found for this product.'))

        mo = self.env['mrp.production'].create({
            'product_id': self.product_id.id,
            'product_qty': self.scrap_qty,
            'bom_id': rework_bom.id,
            'sd_production_type': 'rework',
            'origin': f'Rework: {self.name}',
        })

        self.rework_production_id = mo.id

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.production',
            'res_id': mo.id,
            'view_mode': 'form',
        }
```

---

## 8. Milestone 7: Reports & Dashboard

### 8.1 Production Cost Report

```xml
<!-- reports/production_cost_report.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <template id="report_production_cost">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="o">
                <t t-call="web.external_layout">
                    <div class="page">
                        <h2>Production Cost Report</h2>
                        <h3><t t-esc="o.name"/> - <t t-esc="o.product_id.name"/></h3>

                        <table class="table table-sm">
                            <tr>
                                <td><strong>Batch Number:</strong></td>
                                <td><t t-esc="o.batch_number"/></td>
                                <td><strong>Quantity Produced:</strong></td>
                                <td><t t-esc="o.qty_produced"/> <t t-esc="o.product_uom_id.name"/></td>
                            </tr>
                            <tr>
                                <td><strong>Start Date:</strong></td>
                                <td><t t-esc="o.actual_start_date" t-options="{'widget': 'datetime'}"/></td>
                                <td><strong>End Date:</strong></td>
                                <td><t t-esc="o.actual_end_date" t-options="{'widget': 'datetime'}"/></td>
                            </tr>
                        </table>

                        <h4>Cost Breakdown</h4>
                        <table class="table table-bordered">
                            <thead>
                                <tr>
                                    <th>Cost Type</th>
                                    <th>Description</th>
                                    <th class="text-end">Amount</th>
                                </tr>
                            </thead>
                            <tbody>
                                <t t-foreach="o.production_cost_ids" t-as="cost">
                                    <tr>
                                        <td><t t-esc="dict(cost._fields['cost_type'].selection).get(cost.cost_type)"/></td>
                                        <td><t t-esc="cost.description"/></td>
                                        <td class="text-end">
                                            <t t-esc="cost.amount" t-options="{'widget': 'monetary', 'display_currency': o.company_id.currency_id}"/>
                                        </td>
                                    </tr>
                                </t>
                            </tbody>
                            <tfoot>
                                <tr class="fw-bold">
                                    <td colspan="2">Total Production Cost</td>
                                    <td class="text-end">
                                        <t t-esc="o.total_production_cost" t-options="{'widget': 'monetary', 'display_currency': o.company_id.currency_id}"/>
                                    </td>
                                </tr>
                                <tr class="fw-bold">
                                    <td colspan="2">Unit Cost</td>
                                    <td class="text-end">
                                        <t t-esc="o.unit_cost" t-options="{'widget': 'monetary', 'display_currency': o.company_id.currency_id}"/>
                                    </td>
                                </tr>
                                <tr>
                                    <td colspan="2">Standard Cost</td>
                                    <td class="text-end">
                                        <t t-esc="o.standard_cost" t-options="{'widget': 'monetary', 'display_currency': o.company_id.currency_id}"/>
                                    </td>
                                </tr>
                                <tr t-att-class="'text-danger' if o.cost_variance > 0 else 'text-success'">
                                    <td colspan="2">Variance</td>
                                    <td class="text-end">
                                        <t t-esc="o.cost_variance" t-options="{'widget': 'monetary', 'display_currency': o.company_id.currency_id}"/>
                                        (<t t-esc="'%.2f' % o.cost_variance_percent"/>%)
                                    </td>
                                </tr>
                            </tfoot>
                        </table>

                        <h4>Quality Control</h4>
                        <table class="table table-bordered">
                            <thead>
                                <tr>
                                    <th>Check</th>
                                    <th>Type</th>
                                    <th>Specification</th>
                                    <th>Actual</th>
                                    <th>Result</th>
                                </tr>
                            </thead>
                            <tbody>
                                <t t-foreach="o.qc_check_ids" t-as="qc">
                                    <tr>
                                        <td><t t-esc="qc.name"/></td>
                                        <td><t t-esc="dict(qc._fields['check_type'].selection).get(qc.check_type)"/></td>
                                        <td><t t-esc="qc.specification"/></td>
                                        <td><t t-esc="qc.actual_value"/></td>
                                        <td t-att-class="'text-success' if qc.result == 'pass' else 'text-danger' if qc.result == 'fail' else ''">
                                            <t t-esc="dict(qc._fields['result'].selection).get(qc.result)"/>
                                        </td>
                                    </tr>
                                </t>
                            </tbody>
                        </table>
                    </div>
                </t>
            </t>
        </t>
    </template>

    <record id="action_report_production_cost" model="ir.actions.report">
        <field name="name">Production Cost Report</field>
        <field name="model">mrp.production</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">sd_mrp_extension.report_production_cost</field>
        <field name="report_file">sd_mrp_extension.report_production_cost</field>
        <field name="binding_model_id" ref="mrp.model_mrp_production"/>
        <field name="binding_type">report</field>
    </record>
</odoo>
```

---

## 9-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M12.8: Subcontracting | Subcontract production support |
| M12.9: Testing | Unit tests, integration tests |
| M12.10: Sign-off | Documentation, deployment |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| BOM enhancement | Complete |
| Cost tracking | Actual costing |
| Work orders | Extended |
| QC integration | Working |
| Production reports | 3+ reports |
| Test coverage | 80%+ |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `quality_control_oca` | OCA/manufacture | AGPL-3 | Quality control inspections on stock moves and production |
| `report_xlsx` | OCA/reporting-engine | AGPL-3 | Excel export for production cost and wastage reports |

> **Note:** The `quality_control` dependency in the module manifest refers to native Odoo QC. The OCA `quality_control_oca` extends this with additional inspection triggers on stock moves, configurable test types, and quality alert escalation.

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 6.3.1 | Bill of Materials (BoM) | Multi-level BoM with phantom and kit support | Full |
| RFP 6.3.2 | Manufacturing Orders (MO) | Automated MRP scheduling and production tracking | Full |
| RFP 6.3.5 | Quality Control in Manufacturing | OCA quality_control_oca + native QC checkpoints | Full |
| RFP 6.3.6 | Scrap & Wastage Management | Automated scrap valuation with journal entries | Full |
| RFP 5.1.4 | Manufacturing (MRP) Module Scope | Complete MRP with 480 hours development effort | Full |
| BRD 5.5 | Manufacturing Module | 40% reduction in production lead time (10→6 days) | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| MOD-009 | Manufacturing Module Technical Specification | Detailed spec (480 hours, 5-star priority) |

**END OF PHASE 12 DOCUMENT**
