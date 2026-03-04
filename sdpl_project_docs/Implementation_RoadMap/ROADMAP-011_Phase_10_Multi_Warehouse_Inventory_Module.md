# Phase 10: Multi-Warehouse Inventory Module (sd_multi_warehouse)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-011 |
| **Version** | 1.0 |
| **Phase Number** | Phase 10 |
| **Phase Duration** | Week 18 - Week 20 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Developer 2 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Expiry management uses native Odoo 19 `product_expiry` (Tier 1) — the former custom `sd_expiry_alert` module has been eliminated. Barcode scanning uses OCA `stock_barcodes` + `stock_barcodes_gs1`. Batch picking enhanced by OCA `stock_picking_batch_extended`. The custom `sd_multi_warehouse` module extends (not replaces) these native and OCA capabilities with Bangladesh-specific FEFO enforcement and 3-warehouse management. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Implement FEFO (First Expiry First Out) | Critical |
| 2 | Create batch/lot tracking system | Critical |
| 3 | Develop expiry management | Critical |
| 4 | Configure 3 warehouses with locations | High |
| 5 | Implement inter-warehouse transfers | High |
| 6 | Create quarantine management | High |
| 7 | Develop stock alerts (low stock, expiry) | Medium |
| 8 | Implement barcode integration | Medium |
| 9 | Create inventory reports | Medium |
| 10 | Achieve 80%+ test coverage | High |

### 1.2 Warehouse Configuration

| Code | Name | Type | Locations |
|------|------|------|-----------|
| WH-DM | Dhaka Main | Primary | 15+ |
| WH-DS | Dhaka Secondary | Buffer | 5+ |
| WH-CG | Chittagong | Regional | 8+ |

---

## 2. Milestone 1: FEFO Implementation

### 2.1 FEFO Reservation Strategy

```python
# models/stock_quant.py
from odoo import api, fields, models


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    expiry_date = fields.Date(related='lot_id.expiry_date', store=True)
    days_to_expiry = fields.Integer(compute='_compute_days_to_expiry', store=True)
    is_near_expiry = fields.Boolean(compute='_compute_days_to_expiry', store=True)
    is_expired = fields.Boolean(compute='_compute_days_to_expiry', store=True)

    @api.depends('expiry_date')
    def _compute_days_to_expiry(self):
        today = fields.Date.today()
        for quant in self:
            if quant.expiry_date:
                delta = (quant.expiry_date - today).days
                quant.days_to_expiry = delta
                quant.is_near_expiry = 0 < delta <= 30  # Within 30 days
                quant.is_expired = delta <= 0
            else:
                quant.days_to_expiry = 999
                quant.is_near_expiry = False
                quant.is_expired = False

    @api.model
    def _get_removal_strategy_order(self, removal_strategy):
        """Override to implement FEFO strategy."""
        if removal_strategy == 'fefo':
            return 'expiry_date, in_date, id'
        return super()._get_removal_strategy_order(removal_strategy)


class StockLocation(models.Model):
    _inherit = 'stock.location'

    removal_strategy_id = fields.Many2one(
        default=lambda self: self.env.ref('sd_multi_warehouse.removal_fefo', raise_if_not_found=False)
    )
```

---

## 3. Milestone 2: Batch/Lot Tracking

### 3.1 Enhanced Lot Model

```python
# models/stock_lot.py
class StockLot(models.Model):
    _inherit = 'stock.lot'

    # Expiry Management
    manufacturing_date = fields.Date(string='Manufacturing Date')
    expiry_date = fields.Date(string='Expiry Date', required=True)
    shelf_life_days = fields.Integer(string='Shelf Life (Days)', compute='_compute_shelf_life', store=True)
    remaining_life_days = fields.Integer(string='Remaining Life', compute='_compute_remaining_life')
    remaining_life_percent = fields.Float(string='Remaining Life %', compute='_compute_remaining_life')

    # Batch Information
    batch_number = fields.Char(string='Batch Number')
    supplier_lot = fields.Char(string='Supplier Lot')
    certificate_number = fields.Char(string='Certificate Number')

    # Quality
    quality_status = fields.Selection([
        ('pending', 'Pending Inspection'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('quarantine', 'Quarantine'),
    ], string='Quality Status', default='pending')

    # Import Information
    lc_id = fields.Many2one('sd.lc.master', string='LC Reference')
    landing_cost_id = fields.Many2one('sd.landing.cost', string='Landing Cost')

    # Traceability
    country_of_origin = fields.Many2one('res.country', string='Country of Origin')

    @api.depends('manufacturing_date', 'expiry_date')
    def _compute_shelf_life(self):
        for lot in self:
            if lot.manufacturing_date and lot.expiry_date:
                lot.shelf_life_days = (lot.expiry_date - lot.manufacturing_date).days
            else:
                lot.shelf_life_days = 0

    @api.depends('expiry_date', 'shelf_life_days')
    def _compute_remaining_life(self):
        today = fields.Date.today()
        for lot in self:
            if lot.expiry_date:
                lot.remaining_life_days = (lot.expiry_date - today).days
                if lot.shelf_life_days:
                    lot.remaining_life_percent = (lot.remaining_life_days / lot.shelf_life_days) * 100
                else:
                    lot.remaining_life_percent = 0
            else:
                lot.remaining_life_days = 0
                lot.remaining_life_percent = 0
```

---

## 4. Milestone 3: Expiry Alerts

> **v2.0 Note:** Core expiry date tracking and alerting is now handled by **native Odoo 19 `product_expiry`** module, which provides built-in expiry date fields on lots/serial numbers and configurable alert lead times. The custom `sd.expiry.alert.config` model below extends the native functionality with multi-warehouse filtering, per-category configuration, and Bangladesh-specific alert routing. The `_cron_check_expiry_alerts` method complements (not replaces) the native `product_expiry` scheduled actions.

### 4.1 Alert Configuration

```python
# models/expiry_alert.py
class ExpiryAlertConfig(models.Model):
    """Expiry Alert Configuration"""
    _name = 'sd.expiry.alert.config'
    _description = 'Expiry Alert Configuration'

    name = fields.Char(string='Alert Name', required=True)
    days_before_expiry = fields.Integer(string='Days Before Expiry', required=True)
    alert_type = fields.Selection([
        ('email', 'Email'),
        ('activity', 'Activity'),
        ('both', 'Both'),
    ], string='Alert Type', default='both')
    user_ids = fields.Many2many('res.users', string='Notify Users')
    product_category_ids = fields.Many2many('product.category', string='Product Categories')
    warehouse_ids = fields.Many2many('stock.warehouse', string='Warehouses')
    active = fields.Boolean(default=True)

    @api.model
    def _cron_check_expiry_alerts(self):
        """Scheduled action to check and send expiry alerts."""
        today = fields.Date.today()
        for config in self.search([('active', '=', True)]):
            alert_date = today + timedelta(days=config.days_before_expiry)

            # Find lots expiring before alert date
            domain = [
                ('expiry_date', '<=', alert_date),
                ('expiry_date', '>', today),
            ]
            if config.product_category_ids:
                domain.append(('product_id.categ_id', 'in', config.product_category_ids.ids))

            lots = self.env['stock.lot'].search(domain)

            for lot in lots:
                quants = lot.quant_ids.filtered(
                    lambda q: q.quantity > 0 and (
                        not config.warehouse_ids or
                        q.location_id.warehouse_id in config.warehouse_ids
                    )
                )
                if quants:
                    config._send_expiry_alert(lot, quants)

    def _send_expiry_alert(self, lot, quants):
        """Send expiry alert for a lot."""
        self.ensure_one()
        total_qty = sum(quants.mapped('quantity'))
        days_remaining = (lot.expiry_date - fields.Date.today()).days

        subject = _("Expiry Alert: %s - %s days remaining") % (lot.product_id.name, days_remaining)
        body = _("""
            <p>Product: %s</p>
            <p>Lot: %s</p>
            <p>Expiry Date: %s</p>
            <p>Days Remaining: %s</p>
            <p>Available Quantity: %s</p>
        """) % (lot.product_id.name, lot.name, lot.expiry_date, days_remaining, total_qty)

        if self.alert_type in ('email', 'both'):
            # Send email
            self.env['mail.mail'].create({
                'subject': subject,
                'body_html': body,
                'email_to': ','.join(self.user_ids.mapped('email')),
            }).send()

        if self.alert_type in ('activity', 'both'):
            # Create activity
            for user in self.user_ids:
                self.env['mail.activity'].create({
                    'activity_type_id': self.env.ref('mail.mail_activity_data_todo').id,
                    'summary': subject,
                    'note': body,
                    'user_id': user.id,
                    'res_model_id': self.env['ir.model']._get('stock.lot').id,
                    'res_id': lot.id,
                })
```

---

## 5-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M10.4: Warehouse Config | 3 warehouses, 40+ locations |
| M10.5: Inter-WH Transfer | Transfer orders |
| M10.6: Quarantine | QC workflow |
| M10.7: Stock Alerts | Low stock notifications |
| M10.8: Barcode | Barcode integration |
| M10.9: Testing | 80% coverage |
| M10.10: Sign-off | Review and release |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| FEFO implemented | Working |
| Batch tracking | Complete |
| Warehouses | 3 |
| Locations | 40+ |
| Test coverage | 80%+ |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `stock_barcodes` | OCA/stock-logistics-barcode | AGPL-3 | Barcode scanner interface for stock operations |
| `stock_barcodes_gs1` | OCA/stock-logistics-barcode | AGPL-3 | GS1-128 barcode standard support |
| `stock_picking_batch_extended` | OCA/stock-logistics-workflow | AGPL-3 | Extended batch picking with grouping and wave planning |
| `product_expiry` | Odoo 19 CE (Tier 1) | LGPL-3 | Native expiry date fields on lots/serial numbers |

> **Note:** The `sd_expiry_alert` custom module from v1.0 has been eliminated. Expiry tracking is now handled entirely by native Odoo 19 `product_expiry` module, which provides lot-level expiration dates, red banner warnings, and FEFO removal strategy.

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 6.2.1 | Multi-Warehouse Management (3 warehouses) | Dhaka Main, Dhaka Secondary, Chittagong | Full |
| RFP 6.2.4 | Batch/Lot & Expiry Management | Native product_expiry + custom FEFO enforcement | Full |
| RFP 6.2.7 | Barcode Scanning | OCA stock_barcodes + stock_barcodes_gs1 | Full |
| RFP 9.13 | Product Expiry Date Management | Native Odoo 19 product_expiry (replaces sd_expiry_alert) | Full |
| BRD 5.4 | Inventory & Warehouse Module | 99%+ accuracy, FEFO, lot traceability | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| MOD-008 | Inventory Module Customizations | Detailed spec for expiry, lot, barcode features |
| ODOO-005 | Warehouse Locations Setup | 3-warehouse hierarchy and stock location routes |

**END OF PHASE 10 DOCUMENT**
