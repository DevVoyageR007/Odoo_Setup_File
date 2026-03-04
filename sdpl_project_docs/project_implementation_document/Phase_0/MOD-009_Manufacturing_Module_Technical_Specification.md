# MANUFACTURING MODULE - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-009 | Phase 0: Critical Pre-Development Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MOD-009 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | Critical |
| Review Cycle | 3-Phase Review (Technical, Functional, Security) |
| Estimated Implementation Effort | 480 Person-Hours |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Data Models](#3-data-models)
4. [Views and User Interface](#4-views-and-user-interface)
5. [Business Logic & Algorithms](#5-business-logic--algorithms)
6. [Reports](#6-reports)
7. [Integration Points](#7-integration-points)
8. [Security and Access Control](#8-security-and-access-control)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

**Current State Challenges:**

| Challenge | Impact | Quantified Loss |
|-----------|--------|-----------------|
| Manual BOM management in Excel | Error-prone, no version control | 15% costing errors |
| Paper-based work orders | No real-time tracking | 2 days delay in visibility |
| Manual production costing | Inaccurate cost analysis | 20% cost variance |
| No MRP automation | Stockouts and overstock | BDT 500K/month excess inventory |
| Quality checks on paper | No traceability | 5% wastage rate |
| No production scheduling | Resource conflicts | 25% idle time |

**Target State Benefits:**

| Benefit | Target Metric | Business Value |
|---------|--------------|----------------|
| Automated BOM management | 100% accuracy | Eliminate costing errors |
| Digital work orders | Real-time visibility | Same-day tracking |
| Automated cost calculation | 95% accuracy | Reduce variance to 5% |
| MRP automation | Optimal stock levels | 40% inventory reduction |
| Digital quality control | Full traceability | 3% wastage target |
| Production scheduling | 90% resource utilization | 15% capacity increase |

**Products Manufactured:**
- SmartCare Wet Wipes (160 pcs, 80 pcs, 40 pcs variants)
- SmartCare Baby Wipes (80 pcs, 40 pcs variants)
- Ermani Air Fresheners (Rose, Lavender, Jasmine - 300ml, 150ml)
- Ermani Room Fresheners (various fragrances)
- Private label products for retail partners

### 1.2 Module Objectives

| Objective ID | Description | Target Metric | Priority |
|--------------|-------------|---------------|----------|
| OBJ-MFG-001 | Implement multi-level BOM management | 100% BOM accuracy | Critical |
| OBJ-MFG-002 | Automate MRP functionality | Auto-generate purchase requisitions | Critical |
| OBJ-MFG-003 | Reduce production lead time | 10 days → 6 days (-40%) | High |
| OBJ-MFG-004 | Reduce material wastage | 5% → 3% (-40%) | High |
| OBJ-MFG-005 | Achieve production cost accuracy | 80% → 95% | Critical |
| OBJ-MFG-006 | Implement quality checkpoints | 100% inspection coverage | High |
| OBJ-MFG-007 | Enable real-time production tracking | Live dashboard updates | Medium |
| OBJ-MFG-008 | Automate scrap valuation | Auto journal entries | Medium |

### 1.3 Success Criteria

**Functional Success Criteria:**

| Criteria | Measurement | Target |
|----------|-------------|--------|
| BOM creation accuracy | Error-free BOMs | 100% |
| MRP calculation completion | Processing time | < 5 minutes for 100 products |
| Work order tracking | Real-time status updates | 100% coverage |
| Quality inspection coverage | Products inspected | 100% |
| Scrap tracking | Recorded with reason codes | 100% |

**Performance Success Criteria:**

| Criteria | Measurement | Target |
|----------|-------------|--------|
| BOM explosion time | For 5-level BOM | < 2 seconds |
| MRP run time | For 100 products | < 5 minutes |
| Dashboard load time | Initial load | < 3 seconds |
| Concurrent users | Manufacturing module | 15 users |

**Business Success Criteria:**

| Criteria | Baseline | Target | Timeline |
|----------|----------|--------|----------|
| Production lead time | 10 days | 6 days | 6 months post go-live |
| Material wastage | 5% | 3% | 6 months post go-live |
| Cost accuracy | 80% | 95% | 3 months post go-live |
| On-time delivery | 75% | 90% | 6 months post go-live |

### 1.4 Dependencies

**Internal Dependencies:**

| Module | Dependency Type | Integration Points |
|--------|-----------------|-------------------|
| Inventory (MOD-008) | Critical | Raw material availability, finished goods receipt |
| Purchase (MOD-007) | Critical | Auto-purchase requisition from MRP |
| Accounting | Critical | Production cost journal entries |
| Sales (MOD-006) | High | Make-to-order production |
| Landing Cost (MOD-002) | Medium | Raw material costing for imports |

**External Dependencies:**

| System | Dependency Type | Purpose |
|--------|-----------------|---------|
| Barcode Scanner | Medium | Work order scanning |
| Weighing Scale | Low | Production quantity verification |

**Technical Dependencies:**

| Component | Version | Purpose |
|-----------|---------|---------|
| Odoo MRP Module | 19.0 CE | Base manufacturing functionality |
| Odoo Quality Module | 19.0 CE | Quality control integration |
| PostgreSQL | 15+ | Database storage |
| Python | 3.11+ | Custom business logic |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 Multi-Level Bill of Materials (BOM)

#### 2.1.1 BOM Structure Levels

```
Level 0: Finished Goods (FG)
    └── Level 1: Semi-Finished Goods (SFG)
            └── Level 2: Raw Materials (RM)
                    └── Level 3: Sub-components (if applicable)
```

#### 2.1.2 BOM Types Supported

| BOM Type | Description | Use Case |
|----------|-------------|----------|
| Manufacturing | Standard production BOM | Regular production |
| Kit | Assembly without production order | Gift packs, bundles |
| Subcontracting | External processing | Printing, coating |
| Phantom | Intermediate BOM (not stocked) | Semi-finished components |

#### 2.1.3 BOM Example: SmartCare Wet Wipes 160 pcs

```
SmartCare Wet Wipes 160 pcs (FG) - 1 Unit
├── Wet Tissue Sheet (SFG) - 160 pcs
│   ├── Non-woven Fabric (RM) - 0.5 kg
│   ├── RO Water (RM) - 0.3 liters
│   ├── Preservative Solution (RM) - 0.02 liters
│   └── Fragrance Oil (RM) - 0.005 liters
├── Plastic Lid (RM) - 1 pc
├── Plastic Container (RM) - 1 pc
├── Label Sticker (RM) - 1 pc
└── Carton Box (RM) - 0.0833 (1/12 per unit)
```

#### 2.1.4 BOM Attributes

| Attribute | Description | Mandatory |
|-----------|-------------|-----------|
| BOM Reference | Unique identifier | Yes |
| Product | Finished product | Yes |
| Quantity | Output quantity | Yes |
| BOM Type | Manufacturing/Kit/Subcontracting | Yes |
| Version | BOM version number | Yes |
| Effective Date | Start date of validity | Yes |
| Expiry Date | End date of validity | No |
| Status | Draft/Active/Expired | Yes |
| Components | List of materials | Yes |
| Operations | Manufacturing steps | No |
| Notes | Production instructions | No |

#### 2.1.5 Component Line Attributes

| Attribute | Description | Example |
|-----------|-------------|---------|
| Product | Raw material/component | Non-woven Fabric |
| Quantity | Required quantity | 0.5 |
| UoM | Unit of measure | kg |
| Scrap % | Expected wastage | 2% |
| Consumption Type | Fixed/Variable | Variable |
| Operation | Linked operation | Cutting |

### 2.2 Manufacturing Order Workflow

#### 2.2.1 State Machine

```
┌─────────┐    Submit    ┌───────────┐    Confirm    ┌───────────┐
│  Draft  │ ──────────►  │ Submitted │ ────────────► │ Confirmed │
└─────────┘              └───────────┘               └─────────┬─┘
                                                               │
                                                          Reserve
                                                          Materials
                                                               │
                                                               ▼
┌─────────┐    Complete   ┌─────────────┐    Start   ┌─────────────┐
│ Closed  │ ◄──────────── │    Done     │ ◄───────── │ In Progress │
└─────────┘               └─────────────┘            └─────────────┘
                                │
                           Quality Check
                           (if required)
```

#### 2.2.2 State Definitions

| State | Description | Allowed Actions |
|-------|-------------|-----------------|
| Draft | Initial creation | Edit, Delete, Submit |
| Submitted | Pending approval | Approve, Reject, Cancel |
| Confirmed | Approved for production | Start, Cancel |
| In Progress | Production ongoing | Record production, Pause |
| Done | Production complete | Quality check, Close |
| Closed | Fully processed | Archive |
| Cancelled | Order cancelled | None |

#### 2.2.3 Transition Rules

| From State | To State | Condition | Auto-Actions |
|------------|----------|-----------|--------------|
| Draft | Submitted | User action | Email to Production Manager |
| Submitted | Confirmed | Manager approval | Reserve materials |
| Confirmed | In Progress | Materials available | Create work orders |
| In Progress | Done | All operations complete | Generate finished goods |
| Done | Closed | Quality passed | Update inventory, post costs |

### 2.3 Material Requirements Planning (MRP)

#### 2.3.1 MRP Process Flow

```
┌─────────────────────┐
│  Production Plan    │ (Input: Sales Forecast, Reorder Rules)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   BOM Explosion     │ (Calculate material requirements)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Stock Availability │ (Check current inventory)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Net Requirements   │ (Gross - Available - On Order)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Generate Actions   │ (Purchase Requisitions, MO Suggestions)
└─────────────────────┘
```

#### 2.3.2 MRP Parameters

| Parameter | Description | Configuration |
|-----------|-------------|---------------|
| Planning Horizon | Days to plan ahead | 90 days |
| Reorder Point | Trigger level | Per product |
| Safety Stock | Buffer inventory | Per product |
| Lead Time | Procurement/Production time | Per product |
| Lot Size | Minimum order quantity | Per product |

#### 2.3.3 MRP Output Actions

| Action Type | Trigger | Output |
|-------------|---------|--------|
| Purchase Requisition | Raw material below reorder | PR for procurement |
| Manufacturing Order | FG/SFG below reorder | MO suggestion |
| Reschedule | Lead time conflict | Date adjustment alert |
| Cancel | Excess inventory | Cancellation suggestion |

### 2.4 Work Order Management

#### 2.4.1 Work Center Configuration

| Attribute | Description | Example |
|-----------|-------------|---------|
| Name | Work center name | Cutting Station 1 |
| Code | Unique code | WC-CUT-01 |
| Working Hours | Operating schedule | 8:00 AM - 5:00 PM |
| Capacity | Units per hour | 500 units |
| Cost per Hour | Operating cost | BDT 200/hour |
| Efficiency | Performance factor | 95% |
| Setup Time | Preparation time | 15 minutes |

#### 2.4.2 Work Centers for Smart Distribution

| Work Center | Code | Operations | Capacity/Hour |
|-------------|------|------------|---------------|
| Fabric Cutting | WC-CUT-01 | Cut non-woven fabric | 1000 sheets |
| Solution Mixing | WC-MIX-01 | Prepare wet solution | 500 liters |
| Wetting Station | WC-WET-01 | Apply solution to fabric | 800 sheets |
| Folding Line | WC-FLD-01 | Fold and stack tissues | 600 units |
| Packaging Line | WC-PKG-01 | Pack into containers | 400 units |
| Labeling Station | WC-LBL-01 | Apply labels | 600 units |
| Carton Packing | WC-CTN-01 | Pack into cartons | 100 cartons |
| Quality Inspection | WC-QC-01 | Final inspection | 300 units |

#### 2.4.3 Work Order Attributes

| Attribute | Description | Source |
|-----------|-------------|--------|
| Work Order ID | Unique identifier | Auto-generated |
| Manufacturing Order | Parent MO | User selection |
| Operation | From BOM routing | BOM |
| Work Center | Processing location | BOM routing |
| Scheduled Start | Planned start time | MRP calculation |
| Scheduled End | Planned end time | MRP calculation |
| Quantity | Units to produce | MO quantity |
| Duration Expected | Standard time | BOM operation |
| Duration Actual | Recorded time | Shop floor |
| Status | Draft/Ready/In Progress/Done | Workflow |

### 2.5 Quality Control Checkpoints

#### 2.5.1 Quality Point Types

| Checkpoint | Trigger | Description |
|------------|---------|-------------|
| Incoming Inspection | Raw material receipt | Verify supplier quality |
| In-Process Check | During production | Monitor process quality |
| Final Inspection | Production complete | Verify finished goods |
| Periodic Audit | Scheduled | Random quality audit |

#### 2.5.2 Quality Checks by Product

**SmartCare Wet Wipes Quality Checks:**

| Check Point | Inspection | Criteria | Action if Fail |
|-------------|------------|----------|----------------|
| Raw Material | Fabric weight/texture | 40-45 GSM | Reject lot |
| Raw Material | Solution pH level | 5.5-6.5 pH | Adjust formulation |
| In-Process | Moisture content | 200-220% | Adjust application |
| In-Process | Fold accuracy | ±2mm tolerance | Recalibrate machine |
| Final | Seal integrity | No leakage | Rework/Scrap |
| Final | Label alignment | ±1mm | Rework |
| Final | Count accuracy | 160 ±0 pcs | Recount |

#### 2.5.3 Quality Alert System

| Alert Type | Trigger | Recipients | Response Time |
|------------|---------|------------|---------------|
| Critical | Major defect found | QC Manager, Production Manager | Immediate |
| Warning | Minor deviation | QC Officer | 1 hour |
| Information | Process suggestion | Production Team | End of shift |

### 2.6 Scrap and Wastage Management

#### 2.6.1 Scrap Reason Codes

| Code | Reason | Category |
|------|--------|----------|
| SCR-01 | Machine malfunction | Equipment |
| SCR-02 | Operator error | Human |
| SCR-03 | Raw material defect | Material |
| SCR-04 | Process deviation | Process |
| SCR-05 | Quality rejection | Quality |
| SCR-06 | Setup/Trial waste | Setup |
| SCR-07 | Expiry/Contamination | Storage |
| SCR-08 | Handling damage | Logistics |

#### 2.6.2 Scrap Workflow

```
Production Scrap Occurs
         │
         ▼
┌─────────────────────┐
│  Record Scrap       │ (Quantity, Reason, Work Order)
└──────────┬──────────┘
         │
         ▼
┌─────────────────────┐
│  Supervisor Review  │ (Verify and approve)
└──────────┬──────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌───────┐  ┌───────────┐
│ Sell  │  │ Dispose   │
│ Scrap │  │ (Write-off)│
└───┬───┘  └─────┬─────┘
    │            │
    ▼            ▼
┌─────────────────────┐
│  Accounting Entry   │ (Scrap expense/recovery)
└─────────────────────┘
```

#### 2.6.3 Wastage Targets

| Product Category | Current Wastage | Target Wastage | Timeline |
|------------------|-----------------|----------------|----------|
| Wet Wipes | 5.2% | 3.0% | 6 months |
| Air Fresheners | 3.8% | 2.5% | 6 months |
| Labels/Packaging | 4.5% | 3.0% | 6 months |
| Overall Average | 4.5% | 3.0% | 6 months |

---

## 3. DATA MODELS

### 3.1 Bill of Materials Model

```python
class MrpBom(models.Model):
    _name = 'mrp.bom'
    _description = 'Bill of Materials'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'sequence, id'

    # Identification Fields
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        tracking=True,
        help='Unique BOM reference number'
    )
    sequence = fields.Integer(
        string='Sequence',
        default=10
    )

    # Product Information
    product_tmpl_id = fields.Many2one(
        'product.template',
        string='Product',
        required=True,
        tracking=True,
        domain="[('type', 'in', ['product', 'consu'])]"
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product Variant',
        help='Specific product variant if applicable'
    )
    product_qty = fields.Float(
        string='Quantity',
        required=True,
        default=1.0,
        digits='Product Unit of Measure',
        tracking=True
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        required=True,
        tracking=True
    )

    # BOM Type and Configuration
    type = fields.Selection([
        ('normal', 'Manufacture this product'),
        ('phantom', 'Kit / Phantom'),
        ('subcontracting', 'Subcontracting')
    ], string='BOM Type', default='normal', required=True, tracking=True)

    # Version Control
    version = fields.Integer(
        string='Version',
        default=1,
        tracking=True
    )
    version_date = fields.Date(
        string='Version Date',
        default=fields.Date.today
    )

    # Validity Period
    effective_date = fields.Date(
        string='Effective Date',
        help='Date from which this BOM is valid'
    )
    expiry_date = fields.Date(
        string='Expiry Date',
        help='Date until which this BOM is valid'
    )

    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('expired', 'Expired'),
        ('archived', 'Archived')
    ], string='Status', default='draft', tracking=True)

    # Components and Operations
    bom_line_ids = fields.One2many(
        'mrp.bom.line',
        'bom_id',
        string='Components',
        copy=True
    )
    operation_ids = fields.One2many(
        'mrp.routing.workcenter',
        'bom_id',
        string='Operations',
        copy=True
    )

    # Costing
    total_cost = fields.Float(
        string='Total Cost',
        compute='_compute_total_cost',
        store=True,
        digits='Product Price'
    )

    # Relationships
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    # Additional Information
    notes = fields.Text(string='Notes')

    @api.depends('bom_line_ids.cost_subtotal', 'operation_ids.total_cost')
    def _compute_total_cost(self):
        for bom in self:
            material_cost = sum(bom.bom_line_ids.mapped('cost_subtotal'))
            operation_cost = sum(bom.operation_ids.mapped('total_cost'))
            bom.total_cost = material_cost + operation_cost

    @api.constrains('effective_date', 'expiry_date')
    def _check_dates(self):
        for bom in self:
            if bom.effective_date and bom.expiry_date:
                if bom.expiry_date < bom.effective_date:
                    raise ValidationError(
                        'Expiry date must be after effective date.'
                    )

    def action_activate(self):
        """Activate the BOM"""
        self.write({'state': 'active'})
        return True

    def action_archive(self):
        """Archive the BOM"""
        self.write({'state': 'archived'})
        return True

    def action_new_version(self):
        """Create new version of BOM"""
        self.ensure_one()
        new_bom = self.copy({
            'version': self.version + 1,
            'version_date': fields.Date.today(),
            'state': 'draft',
            'name': f"{self.name}-V{self.version + 1}"
        })
        # Archive current version
        self.write({'state': 'archived'})
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.bom',
            'res_id': new_bom.id,
            'view_mode': 'form',
        }


class MrpBomLine(models.Model):
    _name = 'mrp.bom.line'
    _description = 'BOM Component Line'
    _order = 'sequence, id'

    # Identification
    sequence = fields.Integer(string='Sequence', default=10)

    # Parent BOM
    bom_id = fields.Many2one(
        'mrp.bom',
        string='Parent BOM',
        required=True,
        ondelete='cascade',
        index=True
    )

    # Component Product
    product_id = fields.Many2one(
        'product.product',
        string='Component',
        required=True,
        domain="[('type', 'in', ['product', 'consu'])]"
    )
    product_qty = fields.Float(
        string='Quantity',
        required=True,
        default=1.0,
        digits='Product Unit of Measure'
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        required=True
    )

    # Wastage and Scrap
    scrap_percentage = fields.Float(
        string='Scrap %',
        default=0.0,
        help='Expected scrap percentage for this component'
    )

    # Consumption Type
    consumption_type = fields.Selection([
        ('variable', 'Variable'),
        ('fixed', 'Fixed')
    ], string='Consumption', default='variable',
       help='Variable: Quantity varies with BOM quantity. Fixed: Always same quantity.')

    # Operation Link
    operation_id = fields.Many2one(
        'mrp.routing.workcenter',
        string='Consumed in Operation',
        help='Operation where this component is consumed'
    )

    # Costing
    unit_cost = fields.Float(
        string='Unit Cost',
        related='product_id.standard_price',
        readonly=True,
        digits='Product Price'
    )
    cost_subtotal = fields.Float(
        string='Cost Subtotal',
        compute='_compute_cost_subtotal',
        store=True,
        digits='Product Price'
    )

    # Effective Quantity (including scrap)
    effective_qty = fields.Float(
        string='Effective Quantity',
        compute='_compute_effective_qty',
        store=True,
        digits='Product Unit of Measure',
        help='Quantity including scrap percentage'
    )

    @api.depends('product_qty', 'scrap_percentage')
    def _compute_effective_qty(self):
        for line in self:
            line.effective_qty = line.product_qty * (1 + line.scrap_percentage / 100)

    @api.depends('effective_qty', 'unit_cost')
    def _compute_cost_subtotal(self):
        for line in self:
            line.cost_subtotal = line.effective_qty * line.unit_cost

    @api.onchange('product_id')
    def _onchange_product_id(self):
        if self.product_id:
            self.product_uom_id = self.product_id.uom_id.id
```

### 3.2 Manufacturing Order Model

```python
class MrpProduction(models.Model):
    _name = 'mrp.production'
    _description = 'Manufacturing Order'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'priority desc, date_deadline asc, id desc'

    # Identification
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New',
        tracking=True
    )

    # Product Information
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        tracking=True,
        states={'draft': [('readonly', False)]},
        readonly=True
    )
    product_qty = fields.Float(
        string='Quantity',
        required=True,
        default=1.0,
        digits='Product Unit of Measure',
        tracking=True
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        required=True
    )
    qty_produced = fields.Float(
        string='Quantity Produced',
        compute='_compute_qty_produced',
        store=True,
        digits='Product Unit of Measure'
    )

    # BOM Reference
    bom_id = fields.Many2one(
        'mrp.bom',
        string='Bill of Materials',
        required=True,
        tracking=True
    )

    # Scheduling
    date_planned_start = fields.Datetime(
        string='Scheduled Start',
        required=True,
        default=fields.Datetime.now,
        tracking=True
    )
    date_planned_finished = fields.Datetime(
        string='Scheduled End',
        compute='_compute_date_finished',
        store=True
    )
    date_start = fields.Datetime(
        string='Actual Start',
        copy=False,
        tracking=True
    )
    date_finished = fields.Datetime(
        string='Actual End',
        copy=False,
        tracking=True
    )
    date_deadline = fields.Datetime(
        string='Deadline'
    )

    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('confirmed', 'Confirmed'),
        ('progress', 'In Progress'),
        ('to_close', 'To Close'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], string='Status', default='draft', tracking=True)

    # Priority
    priority = fields.Selection([
        ('0', 'Normal'),
        ('1', 'Urgent'),
        ('2', 'Very Urgent')
    ], string='Priority', default='0', tracking=True)

    # Source
    origin = fields.Char(
        string='Source',
        help='Reference of the document that generated this MO'
    )
    sale_order_id = fields.Many2one(
        'sale.order',
        string='Sales Order',
        help='Linked sales order for make-to-order'
    )

    # Components and Work Orders
    move_raw_ids = fields.One2many(
        'stock.move',
        'raw_material_production_id',
        string='Components'
    )
    workorder_ids = fields.One2many(
        'mrp.workorder',
        'production_id',
        string='Work Orders'
    )

    # Quality
    quality_check_ids = fields.One2many(
        'quality.check',
        'production_id',
        string='Quality Checks'
    )
    quality_check_todo = fields.Boolean(
        compute='_compute_quality_check_todo'
    )

    # Scrap
    scrap_ids = fields.One2many(
        'mrp.scrap',
        'production_id',
        string='Scraps'
    )
    scrap_count = fields.Integer(
        compute='_compute_scrap_count',
        string='Scrap Count'
    )

    # Costing
    total_cost = fields.Float(
        string='Total Cost',
        compute='_compute_total_cost',
        store=True,
        digits='Product Price'
    )
    unit_cost = fields.Float(
        string='Unit Cost',
        compute='_compute_unit_cost',
        store=True,
        digits='Product Price'
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    # Location
    location_src_id = fields.Many2one(
        'stock.location',
        string='Components Location',
        required=True
    )
    location_dest_id = fields.Many2one(
        'stock.location',
        string='Finished Products Location',
        required=True
    )

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('mrp.production') or 'New'
        return super().create(vals)

    @api.depends('bom_id', 'product_qty', 'date_planned_start')
    def _compute_date_finished(self):
        for mo in self:
            if mo.bom_id and mo.date_planned_start:
                total_duration = sum(mo.bom_id.operation_ids.mapped('time_cycle'))
                duration_hours = total_duration * mo.product_qty / 60
                mo.date_planned_finished = mo.date_planned_start + timedelta(hours=duration_hours)
            else:
                mo.date_planned_finished = mo.date_planned_start

    @api.depends('workorder_ids.qty_produced')
    def _compute_qty_produced(self):
        for mo in self:
            mo.qty_produced = sum(mo.workorder_ids.mapped('qty_produced'))

    @api.depends('move_raw_ids.price_unit', 'move_raw_ids.product_qty',
                 'workorder_ids.duration', 'workorder_ids.workcenter_id.costs_hour')
    def _compute_total_cost(self):
        for mo in self:
            material_cost = sum(
                move.price_unit * move.product_qty
                for move in mo.move_raw_ids.filtered(lambda m: m.state == 'done')
            )
            labor_cost = sum(
                wo.duration / 60 * wo.workcenter_id.costs_hour
                for wo in mo.workorder_ids
            )
            mo.total_cost = material_cost + labor_cost

    @api.depends('total_cost', 'qty_produced')
    def _compute_unit_cost(self):
        for mo in self:
            if mo.qty_produced:
                mo.unit_cost = mo.total_cost / mo.qty_produced
            else:
                mo.unit_cost = 0.0

    @api.depends('scrap_ids')
    def _compute_scrap_count(self):
        for mo in self:
            mo.scrap_count = len(mo.scrap_ids)

    @api.depends('quality_check_ids.quality_state')
    def _compute_quality_check_todo(self):
        for mo in self:
            mo.quality_check_todo = bool(
                mo.quality_check_ids.filtered(lambda qc: qc.quality_state == 'none')
            )

    def action_submit(self):
        """Submit MO for approval"""
        self.write({'state': 'submitted'})
        # Send notification to production manager
        self._send_notification('Production Manager', 'Manufacturing Order Submitted')
        return True

    def action_confirm(self):
        """Confirm MO and reserve materials"""
        self.write({'state': 'confirmed'})
        # Create material moves
        self._create_raw_material_moves()
        # Reserve materials
        self.move_raw_ids._action_confirm()
        self.move_raw_ids._action_assign()
        # Create work orders
        self._create_workorders()
        return True

    def action_start(self):
        """Start production"""
        self.write({
            'state': 'progress',
            'date_start': fields.Datetime.now()
        })
        return True

    def action_done(self):
        """Mark production as done"""
        # Check if quality checks are complete
        if self.quality_check_todo:
            raise UserError('Please complete all quality checks before closing.')

        # Complete material consumption
        self.move_raw_ids._action_done()

        # Create finished goods
        self._create_finished_goods()

        self.write({
            'state': 'done',
            'date_finished': fields.Datetime.now()
        })

        # Create accounting entries
        self._create_accounting_entries()
        return True

    def action_cancel(self):
        """Cancel MO"""
        self.write({'state': 'cancel'})
        self.move_raw_ids._action_cancel()
        return True

    def _create_raw_material_moves(self):
        """Create stock moves for raw materials"""
        for bom_line in self.bom_id.bom_line_ids:
            qty = bom_line.effective_qty * self.product_qty / self.bom_id.product_qty
            self.env['stock.move'].create({
                'name': f'{self.name}: {bom_line.product_id.name}',
                'product_id': bom_line.product_id.id,
                'product_uom_qty': qty,
                'product_uom': bom_line.product_uom_id.id,
                'location_id': self.location_src_id.id,
                'location_dest_id': self.product_id.property_stock_production.id,
                'raw_material_production_id': self.id,
                'company_id': self.company_id.id,
            })

    def _create_workorders(self):
        """Create work orders from BOM operations"""
        for operation in self.bom_id.operation_ids:
            self.env['mrp.workorder'].create({
                'name': f'{self.name}: {operation.name}',
                'production_id': self.id,
                'workcenter_id': operation.workcenter_id.id,
                'operation_id': operation.id,
                'qty_production': self.product_qty,
                'duration_expected': operation.time_cycle * self.product_qty,
            })

    def _create_finished_goods(self):
        """Create stock move for finished goods"""
        self.env['stock.move'].create({
            'name': f'{self.name}: Finished Goods',
            'product_id': self.product_id.id,
            'product_uom_qty': self.qty_produced,
            'product_uom': self.product_uom_id.id,
            'location_id': self.product_id.property_stock_production.id,
            'location_dest_id': self.location_dest_id.id,
            'production_id': self.id,
            'company_id': self.company_id.id,
        })._action_done()

    def _create_accounting_entries(self):
        """Create journal entries for production costs"""
        # Implementation for cost accounting
        pass

    def _send_notification(self, role, subject):
        """Send email notification"""
        # Implementation for email notifications
        pass
```

### 3.3 Work Order Model

```python
class MrpWorkorder(models.Model):
    _name = 'mrp.workorder'
    _description = 'Work Order'
    _order = 'sequence, id'
    _inherit = ['mail.thread']

    # Identification
    name = fields.Char(
        string='Work Order',
        required=True
    )
    sequence = fields.Integer(
        string='Sequence',
        default=10
    )

    # Parent Manufacturing Order
    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order',
        required=True,
        ondelete='cascade',
        index=True
    )

    # Operation Details
    operation_id = fields.Many2one(
        'mrp.routing.workcenter',
        string='Operation'
    )
    workcenter_id = fields.Many2one(
        'mrp.workcenter',
        string='Work Center',
        required=True
    )

    # Quantities
    qty_production = fields.Float(
        string='Quantity to Produce',
        digits='Product Unit of Measure'
    )
    qty_produced = fields.Float(
        string='Quantity Produced',
        digits='Product Unit of Measure',
        default=0.0
    )
    qty_remaining = fields.Float(
        string='Quantity Remaining',
        compute='_compute_qty_remaining',
        digits='Product Unit of Measure'
    )

    # Time Tracking
    duration_expected = fields.Float(
        string='Expected Duration',
        help='Expected duration in minutes'
    )
    duration = fields.Float(
        string='Actual Duration',
        help='Actual duration in minutes',
        compute='_compute_duration',
        store=True
    )

    # Time Log
    time_ids = fields.One2many(
        'mrp.workorder.time',
        'workorder_id',
        string='Time Logs'
    )

    # Scheduling
    date_planned_start = fields.Datetime(
        string='Scheduled Start'
    )
    date_planned_finished = fields.Datetime(
        string='Scheduled End'
    )
    date_start = fields.Datetime(
        string='Actual Start'
    )
    date_finished = fields.Datetime(
        string='Actual End'
    )

    # Status
    state = fields.Selection([
        ('pending', 'Waiting'),
        ('ready', 'Ready'),
        ('progress', 'In Progress'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], string='Status', default='pending', tracking=True)

    # Worker Assignment
    user_id = fields.Many2one(
        'res.users',
        string='Operator'
    )

    # Quality
    quality_check_ids = fields.One2many(
        'quality.check',
        'workorder_id',
        string='Quality Checks'
    )

    # Costing
    total_cost = fields.Float(
        string='Total Cost',
        compute='_compute_total_cost',
        store=True,
        digits='Product Price'
    )

    @api.depends('qty_production', 'qty_produced')
    def _compute_qty_remaining(self):
        for wo in self:
            wo.qty_remaining = wo.qty_production - wo.qty_produced

    @api.depends('time_ids.duration')
    def _compute_duration(self):
        for wo in self:
            wo.duration = sum(wo.time_ids.mapped('duration'))

    @api.depends('duration', 'workcenter_id.costs_hour')
    def _compute_total_cost(self):
        for wo in self:
            wo.total_cost = (wo.duration / 60) * wo.workcenter_id.costs_hour

    def action_start(self):
        """Start the work order"""
        self.write({
            'state': 'progress',
            'date_start': fields.Datetime.now()
        })
        # Create time log entry
        self.env['mrp.workorder.time'].create({
            'workorder_id': self.id,
            'user_id': self.env.user.id,
            'date_start': fields.Datetime.now(),
        })
        return True

    def action_pause(self):
        """Pause the work order"""
        # End current time log
        current_log = self.time_ids.filtered(lambda t: not t.date_end)
        if current_log:
            current_log.write({'date_end': fields.Datetime.now()})
        return True

    def action_resume(self):
        """Resume the work order"""
        self.env['mrp.workorder.time'].create({
            'workorder_id': self.id,
            'user_id': self.env.user.id,
            'date_start': fields.Datetime.now(),
        })
        return True

    def action_done(self):
        """Complete the work order"""
        # End current time log
        current_log = self.time_ids.filtered(lambda t: not t.date_end)
        if current_log:
            current_log.write({'date_end': fields.Datetime.now()})

        self.write({
            'state': 'done',
            'date_finished': fields.Datetime.now(),
            'qty_produced': self.qty_production
        })
        return True


class MrpWorkorderTime(models.Model):
    _name = 'mrp.workorder.time'
    _description = 'Work Order Time Log'
    _order = 'date_start desc'

    workorder_id = fields.Many2one(
        'mrp.workorder',
        string='Work Order',
        required=True,
        ondelete='cascade'
    )
    user_id = fields.Many2one(
        'res.users',
        string='Operator',
        required=True
    )
    date_start = fields.Datetime(
        string='Start Time',
        required=True
    )
    date_end = fields.Datetime(
        string='End Time'
    )
    duration = fields.Float(
        string='Duration (minutes)',
        compute='_compute_duration',
        store=True
    )

    @api.depends('date_start', 'date_end')
    def _compute_duration(self):
        for log in self:
            if log.date_start and log.date_end:
                delta = log.date_end - log.date_start
                log.duration = delta.total_seconds() / 60
            else:
                log.duration = 0.0
```

### 3.4 Work Center Model

```python
class MrpWorkcenter(models.Model):
    _name = 'mrp.workcenter'
    _description = 'Work Center'
    _inherit = ['mail.thread']

    # Identification
    name = fields.Char(
        string='Work Center',
        required=True,
        tracking=True
    )
    code = fields.Char(
        string='Code',
        required=True,
        copy=False
    )

    # Capacity
    capacity = fields.Float(
        string='Capacity',
        default=1.0,
        help='Units produced per hour'
    )
    time_efficiency = fields.Float(
        string='Time Efficiency (%)',
        default=100.0
    )

    # Working Hours
    resource_calendar_id = fields.Many2one(
        'resource.calendar',
        string='Working Hours'
    )

    # Costing
    costs_hour = fields.Float(
        string='Cost per Hour',
        default=0.0,
        digits='Product Price'
    )
    costs_hour_account_id = fields.Many2one(
        'account.account',
        string='Cost Account',
        help='Account for work center costs'
    )

    # Setup
    time_start = fields.Float(
        string='Setup Time',
        help='Time for setup before production (minutes)'
    )
    time_stop = fields.Float(
        string='Cleanup Time',
        help='Time for cleanup after production (minutes)'
    )

    # Status
    active = fields.Boolean(
        string='Active',
        default=True
    )

    # Statistics
    workorder_count = fields.Integer(
        compute='_compute_workorder_count',
        string='Work Orders'
    )
    workcenter_load = fields.Float(
        compute='_compute_workcenter_load',
        string='Load (%)'
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    def _compute_workorder_count(self):
        for wc in self:
            wc.workorder_count = self.env['mrp.workorder'].search_count([
                ('workcenter_id', '=', wc.id),
                ('state', 'not in', ['done', 'cancel'])
            ])

    def _compute_workcenter_load(self):
        for wc in self:
            # Calculate based on scheduled work orders
            workorders = self.env['mrp.workorder'].search([
                ('workcenter_id', '=', wc.id),
                ('state', 'in', ['pending', 'ready', 'progress'])
            ])
            total_expected = sum(workorders.mapped('duration_expected'))
            # Assuming 8 hours per day, 5 days
            available_hours = 8 * 5 * 60  # in minutes
            wc.workcenter_load = (total_expected / available_hours * 100) if available_hours else 0
```

### 3.5 Quality Check Model

```python
class QualityCheck(models.Model):
    _name = 'quality.check'
    _description = 'Quality Check'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Identification
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        default='New'
    )

    # Quality Point
    point_id = fields.Many2one(
        'quality.point',
        string='Quality Point',
        required=True
    )

    # Source Document
    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order'
    )
    workorder_id = fields.Many2one(
        'mrp.workorder',
        string='Work Order'
    )
    picking_id = fields.Many2one(
        'stock.picking',
        string='Picking'
    )

    # Product
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True
    )
    lot_id = fields.Many2one(
        'stock.lot',
        string='Lot/Serial Number'
    )

    # Check Type
    test_type = fields.Selection([
        ('passfail', 'Pass/Fail'),
        ('measure', 'Measure'),
        ('text', 'Text'),
        ('picture', 'Picture')
    ], string='Test Type', default='passfail')

    # Test Values
    measure = fields.Float(
        string='Measured Value',
        digits='Product Unit of Measure'
    )
    measure_min = fields.Float(
        string='Min Value',
        related='point_id.measure_min'
    )
    measure_max = fields.Float(
        string='Max Value',
        related='point_id.measure_max'
    )
    note = fields.Text(
        string='Notes'
    )
    picture = fields.Binary(
        string='Picture'
    )

    # Result
    quality_state = fields.Selection([
        ('none', 'To Do'),
        ('pass', 'Passed'),
        ('fail', 'Failed')
    ], string='Status', default='none', tracking=True)

    # User and Time
    user_id = fields.Many2one(
        'res.users',
        string='Responsible',
        default=lambda self: self.env.user
    )
    control_date = fields.Datetime(
        string='Control Date'
    )

    # Alert
    alert_count = fields.Integer(
        compute='_compute_alert_count'
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('quality.check') or 'New'
        return super().create(vals)

    def _compute_alert_count(self):
        for check in self:
            check.alert_count = self.env['quality.alert'].search_count([
                ('check_id', '=', check.id)
            ])

    def action_pass(self):
        """Mark check as passed"""
        self.write({
            'quality_state': 'pass',
            'control_date': fields.Datetime.now()
        })
        return True

    def action_fail(self):
        """Mark check as failed and create alert"""
        self.write({
            'quality_state': 'fail',
            'control_date': fields.Datetime.now()
        })
        # Create quality alert
        self.env['quality.alert'].create({
            'check_id': self.id,
            'product_id': self.product_id.id,
            'team_id': self.point_id.team_id.id,
            'title': f'Quality Check Failed: {self.name}'
        })
        return True


class QualityPoint(models.Model):
    _name = 'quality.point'
    _description = 'Quality Checkpoint'

    # Identification
    name = fields.Char(
        string='Title',
        required=True
    )

    # Trigger
    product_ids = fields.Many2many(
        'product.product',
        string='Products'
    )
    product_category_ids = fields.Many2many(
        'product.category',
        string='Product Categories'
    )

    # When to Check
    picking_type_ids = fields.Many2many(
        'stock.picking.type',
        string='Operation Types',
        help='Picking types that trigger this check'
    )
    operation_id = fields.Many2one(
        'mrp.routing.workcenter',
        string='Operation',
        help='Manufacturing operation that triggers this check'
    )

    # Check Type
    test_type = fields.Selection([
        ('passfail', 'Pass/Fail'),
        ('measure', 'Measure'),
        ('text', 'Text'),
        ('picture', 'Picture')
    ], string='Test Type', default='passfail', required=True)

    # Measurement Criteria
    measure_min = fields.Float(
        string='Min Value'
    )
    measure_max = fields.Float(
        string='Max Value'
    )
    norm = fields.Float(
        string='Norm'
    )
    norm_unit = fields.Char(
        string='Unit'
    )

    # Instructions
    note = fields.Html(
        string='Instructions'
    )

    # Team
    team_id = fields.Many2one(
        'quality.team',
        string='Quality Team'
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )
    active = fields.Boolean(
        default=True
    )
```

### 3.6 Scrap Model

```python
class MrpScrap(models.Model):
    _name = 'mrp.scrap'
    _description = 'Manufacturing Scrap'
    _inherit = ['mail.thread']
    _order = 'create_date desc'

    # Identification
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New'
    )

    # Source
    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order',
        index=True
    )
    workorder_id = fields.Many2one(
        'mrp.workorder',
        string='Work Order'
    )

    # Product
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        domain="[('type', 'in', ['product', 'consu'])]"
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        required=True
    )
    scrap_qty = fields.Float(
        string='Quantity',
        required=True,
        default=1.0,
        digits='Product Unit of Measure'
    )
    lot_id = fields.Many2one(
        'stock.lot',
        string='Lot/Serial Number'
    )

    # Reason
    scrap_reason_id = fields.Many2one(
        'mrp.scrap.reason',
        string='Reason',
        required=True
    )
    reason_notes = fields.Text(
        string='Reason Details'
    )

    # Location
    location_id = fields.Many2one(
        'stock.location',
        string='Source Location',
        required=True
    )
    scrap_location_id = fields.Many2one(
        'stock.location',
        string='Scrap Location',
        required=True,
        domain="[('scrap_location', '=', True)]"
    )

    # Valuation
    unit_cost = fields.Float(
        string='Unit Cost',
        compute='_compute_cost',
        store=True,
        digits='Product Price'
    )
    total_cost = fields.Float(
        string='Total Cost',
        compute='_compute_cost',
        store=True,
        digits='Product Price'
    )

    # Recovery (if scrap is sold)
    is_recoverable = fields.Boolean(
        string='Recoverable',
        help='Check if scrap can be sold or reused'
    )
    recovery_value = fields.Float(
        string='Recovery Value',
        digits='Product Price'
    )
    net_loss = fields.Float(
        string='Net Loss',
        compute='_compute_net_loss',
        store=True,
        digits='Product Price'
    )

    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done')
    ], string='Status', default='draft', tracking=True)

    # Stock Move
    move_id = fields.Many2one(
        'stock.move',
        string='Stock Move',
        readonly=True
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('mrp.scrap') or 'New'
        return super().create(vals)

    @api.depends('product_id', 'scrap_qty')
    def _compute_cost(self):
        for scrap in self:
            scrap.unit_cost = scrap.product_id.standard_price
            scrap.total_cost = scrap.unit_cost * scrap.scrap_qty

    @api.depends('total_cost', 'recovery_value')
    def _compute_net_loss(self):
        for scrap in self:
            scrap.net_loss = scrap.total_cost - (scrap.recovery_value or 0)

    @api.onchange('product_id')
    def _onchange_product_id(self):
        if self.product_id:
            self.product_uom_id = self.product_id.uom_id.id

    def action_validate(self):
        """Validate and create scrap stock move"""
        self.ensure_one()

        # Create stock move
        move = self.env['stock.move'].create({
            'name': f'Scrap: {self.name}',
            'product_id': self.product_id.id,
            'product_uom_qty': self.scrap_qty,
            'product_uom': self.product_uom_id.id,
            'location_id': self.location_id.id,
            'location_dest_id': self.scrap_location_id.id,
            'company_id': self.company_id.id,
            'origin': self.production_id.name if self.production_id else self.name,
        })
        move._action_confirm()
        move._action_done()

        self.write({
            'move_id': move.id,
            'state': 'done'
        })
        return True


class MrpScrapReason(models.Model):
    _name = 'mrp.scrap.reason'
    _description = 'Scrap Reason'

    name = fields.Char(
        string='Reason',
        required=True
    )
    code = fields.Char(
        string='Code',
        required=True
    )
    category = fields.Selection([
        ('equipment', 'Equipment'),
        ('human', 'Human Error'),
        ('material', 'Material Defect'),
        ('process', 'Process Deviation'),
        ('quality', 'Quality Rejection'),
        ('setup', 'Setup/Trial'),
        ('storage', 'Storage/Expiry'),
        ('logistics', 'Handling/Logistics')
    ], string='Category', required=True)
    active = fields.Boolean(
        default=True
    )
    description = fields.Text(
        string='Description'
    )
```

---

## 4. VIEWS AND USER INTERFACE

### 4.1 Bill of Materials Views

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- BOM Form View -->
    <record id="mrp_bom_form_view_smart" model="ir.ui.view">
        <field name="name">mrp.bom.form.smart</field>
        <field name="model">mrp.bom</field>
        <field name="priority">20</field>
        <field name="arch" type="xml">
            <form string="Bill of Materials">
                <header>
                    <button name="action_activate" type="object" string="Activate"
                            class="btn-primary"
                            attrs="{'invisible': [('state', '!=', 'draft')]}"/>
                    <button name="action_new_version" type="object" string="New Version"
                            class="btn-secondary"
                            attrs="{'invisible': [('state', '!=', 'active')]}"/>
                    <button name="action_archive" type="object" string="Archive"
                            class="btn-secondary"
                            attrs="{'invisible': [('state', 'in', ['draft', 'archived'])]}"/>
                    <field name="state" widget="statusbar"
                           statusbar_visible="draft,active"/>
                </header>
                <sheet>
                    <div class="oe_title">
                        <label for="name"/>
                        <h1>
                            <field name="name" placeholder="BOM Reference"/>
                        </h1>
                    </div>
                    <group>
                        <group string="Product">
                            <field name="product_tmpl_id"/>
                            <field name="product_id"
                                   groups="product.group_product_variant"/>
                            <field name="product_qty"/>
                            <field name="product_uom_id"/>
                        </group>
                        <group string="Configuration">
                            <field name="type"/>
                            <field name="version"/>
                            <field name="version_date"/>
                            <field name="company_id"
                                   groups="base.group_multi_company"/>
                        </group>
                    </group>
                    <group>
                        <group string="Validity">
                            <field name="effective_date"/>
                            <field name="expiry_date"/>
                        </group>
                        <group string="Costing">
                            <field name="total_cost" widget="monetary"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Components" name="components">
                            <field name="bom_line_ids">
                                <tree editable="bottom">
                                    <field name="sequence" widget="handle"/>
                                    <field name="product_id"/>
                                    <field name="product_qty"/>
                                    <field name="product_uom_id"/>
                                    <field name="scrap_percentage"/>
                                    <field name="effective_qty"/>
                                    <field name="unit_cost"/>
                                    <field name="cost_subtotal"/>
                                    <field name="consumption_type"/>
                                    <field name="operation_id"/>
                                </tree>
                            </field>
                        </page>
                        <page string="Operations" name="operations">
                            <field name="operation_ids">
                                <tree editable="bottom">
                                    <field name="sequence" widget="handle"/>
                                    <field name="name"/>
                                    <field name="workcenter_id"/>
                                    <field name="time_cycle"/>
                                    <field name="total_cost"/>
                                </tree>
                            </field>
                        </page>
                        <page string="Notes" name="notes">
                            <field name="notes" placeholder="Production notes and instructions..."/>
                        </page>
                    </notebook>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- BOM Tree View -->
    <record id="mrp_bom_tree_view_smart" model="ir.ui.view">
        <field name="name">mrp.bom.tree.smart</field>
        <field name="model">mrp.bom</field>
        <field name="priority">20</field>
        <field name="arch" type="xml">
            <tree string="Bills of Materials" decoration-muted="state == 'archived'"
                  decoration-info="state == 'draft'">
                <field name="name"/>
                <field name="product_tmpl_id"/>
                <field name="product_qty"/>
                <field name="product_uom_id"/>
                <field name="type"/>
                <field name="version"/>
                <field name="effective_date"/>
                <field name="total_cost" widget="monetary"/>
                <field name="state"/>
            </tree>
        </field>
    </record>

    <!-- BOM Search View -->
    <record id="mrp_bom_search_view_smart" model="ir.ui.view">
        <field name="name">mrp.bom.search.smart</field>
        <field name="model">mrp.bom</field>
        <field name="priority">20</field>
        <field name="arch" type="xml">
            <search string="Search BOM">
                <field name="name"/>
                <field name="product_tmpl_id"/>
                <field name="type"/>
                <separator/>
                <filter string="Active" name="active" domain="[('state', '=', 'active')]"/>
                <filter string="Draft" name="draft" domain="[('state', '=', 'draft')]"/>
                <separator/>
                <filter string="Manufacturing" name="manufacturing"
                        domain="[('type', '=', 'normal')]"/>
                <filter string="Kit" name="kit"
                        domain="[('type', '=', 'phantom')]"/>
                <group expand="0" string="Group By">
                    <filter string="Product" name="product"
                            context="{'group_by': 'product_tmpl_id'}"/>
                    <filter string="Type" name="type"
                            context="{'group_by': 'type'}"/>
                    <filter string="Status" name="state"
                            context="{'group_by': 'state'}"/>
                </group>
            </search>
        </field>
    </record>
</odoo>
```

### 4.2 Manufacturing Order Views

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Manufacturing Order Form View -->
    <record id="mrp_production_form_view_smart" model="ir.ui.view">
        <field name="name">mrp.production.form.smart</field>
        <field name="model">mrp.production</field>
        <field name="priority">20</field>
        <field name="arch" type="xml">
            <form string="Manufacturing Order">
                <header>
                    <button name="action_submit" type="object" string="Submit"
                            class="btn-primary"
                            attrs="{'invisible': [('state', '!=', 'draft')]}"/>
                    <button name="action_confirm" type="object" string="Confirm"
                            class="btn-primary"
                            attrs="{'invisible': [('state', '!=', 'submitted')]}"
                            groups="mrp.group_mrp_manager"/>
                    <button name="action_start" type="object" string="Start Production"
                            class="btn-primary"
                            attrs="{'invisible': [('state', '!=', 'confirmed')]}"/>
                    <button name="action_done" type="object" string="Done"
                            class="btn-success"
                            attrs="{'invisible': [('state', '!=', 'progress')]}"/>
                    <button name="action_cancel" type="object" string="Cancel"
                            class="btn-danger"
                            attrs="{'invisible': [('state', 'in', ['done', 'cancel'])]}"/>
                    <field name="state" widget="statusbar"
                           statusbar_visible="draft,submitted,confirmed,progress,done"/>
                </header>
                <sheet>
                    <div class="oe_button_box" name="button_box">
                        <button name="%(action_mrp_workorder)d" type="action"
                                class="oe_stat_button" icon="fa-cogs">
                            <field name="workorder_count" string="Work Orders"
                                   widget="statinfo"/>
                        </button>
                        <button name="%(action_mrp_scrap)d" type="action"
                                class="oe_stat_button" icon="fa-trash-o">
                            <field name="scrap_count" string="Scraps"
                                   widget="statinfo"/>
                        </button>
                    </div>
                    <widget name="web_ribbon" title="Quality Check Required"
                            bg_color="bg-warning"
                            attrs="{'invisible': [('quality_check_todo', '=', False)]}"/>
                    <div class="oe_title">
                        <label for="name"/>
                        <h1>
                            <field name="name" readonly="1"/>
                        </h1>
                    </div>
                    <group>
                        <group string="Product">
                            <field name="product_id"/>
                            <field name="bom_id" domain="[('product_id', '=', product_id)]"/>
                            <field name="product_qty"/>
                            <field name="product_uom_id"/>
                            <field name="qty_produced"/>
                        </group>
                        <group string="Scheduling">
                            <field name="date_planned_start"/>
                            <field name="date_planned_finished"/>
                            <field name="date_start" readonly="1"/>
                            <field name="date_finished" readonly="1"/>
                            <field name="date_deadline"/>
                            <field name="priority" widget="priority"/>
                        </group>
                    </group>
                    <group>
                        <group string="Source">
                            <field name="origin"/>
                            <field name="sale_order_id"/>
                            <field name="company_id" groups="base.group_multi_company"/>
                        </group>
                        <group string="Costing">
                            <field name="total_cost" widget="monetary"/>
                            <field name="unit_cost" widget="monetary"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Components" name="components">
                            <field name="move_raw_ids">
                                <tree editable="bottom">
                                    <field name="product_id"/>
                                    <field name="product_uom_qty"/>
                                    <field name="product_uom"/>
                                    <field name="quantity_done"/>
                                    <field name="price_unit"/>
                                    <field name="state"/>
                                </tree>
                            </field>
                        </page>
                        <page string="Work Orders" name="workorders">
                            <field name="workorder_ids">
                                <tree>
                                    <field name="name"/>
                                    <field name="workcenter_id"/>
                                    <field name="qty_production"/>
                                    <field name="qty_produced"/>
                                    <field name="duration_expected"/>
                                    <field name="duration"/>
                                    <field name="state"/>
                                </tree>
                            </field>
                        </page>
                        <page string="Quality Checks" name="quality">
                            <field name="quality_check_ids">
                                <tree>
                                    <field name="name"/>
                                    <field name="point_id"/>
                                    <field name="test_type"/>
                                    <field name="quality_state"/>
                                    <field name="user_id"/>
                                    <field name="control_date"/>
                                </tree>
                            </field>
                        </page>
                        <page string="Scraps" name="scraps">
                            <field name="scrap_ids">
                                <tree>
                                    <field name="name"/>
                                    <field name="product_id"/>
                                    <field name="scrap_qty"/>
                                    <field name="scrap_reason_id"/>
                                    <field name="total_cost"/>
                                    <field name="state"/>
                                </tree>
                            </field>
                        </page>
                    </notebook>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- Manufacturing Order Kanban View -->
    <record id="mrp_production_kanban_view_smart" model="ir.ui.view">
        <field name="name">mrp.production.kanban.smart</field>
        <field name="model">mrp.production</field>
        <field name="arch" type="xml">
            <kanban class="o_kanban_mobile" default_group_by="state">
                <field name="name"/>
                <field name="product_id"/>
                <field name="product_qty"/>
                <field name="qty_produced"/>
                <field name="date_planned_start"/>
                <field name="state"/>
                <field name="priority"/>
                <progressbar field="state" colors='{"draft": "secondary", "submitted": "info", "confirmed": "primary", "progress": "warning", "done": "success", "cancel": "danger"}'/>
                <templates>
                    <t t-name="kanban-box">
                        <div class="oe_kanban_global_click">
                            <div class="o_kanban_record_top mb8">
                                <div class="o_kanban_record_headings">
                                    <strong class="o_kanban_record_title">
                                        <field name="name"/>
                                    </strong>
                                </div>
                                <field name="priority" widget="priority"/>
                            </div>
                            <div class="o_kanban_record_body">
                                <field name="product_id"/>
                                <div>
                                    <strong>Qty: </strong>
                                    <field name="qty_produced"/>/<field name="product_qty"/>
                                </div>
                            </div>
                            <div class="o_kanban_record_bottom">
                                <div class="oe_kanban_bottom_left">
                                    <field name="date_planned_start" widget="date"/>
                                </div>
                                <div class="oe_kanban_bottom_right">
                                    <field name="state" widget="label_selection"
                                           options="{'classes': {'draft': 'secondary', 'submitted': 'info', 'confirmed': 'primary', 'progress': 'warning', 'done': 'success'}}"/>
                                </div>
                            </div>
                        </div>
                    </t>
                </templates>
            </kanban>
        </field>
    </record>
</odoo>
```

### 4.3 Manufacturing Dashboard

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Manufacturing Dashboard View -->
    <record id="mrp_dashboard_view" model="ir.ui.view">
        <field name="name">mrp.dashboard</field>
        <field name="model">mrp.production</field>
        <field name="priority">100</field>
        <field name="arch" type="xml">
            <dashboard>
                <view type="graph" ref="mrp_production_graph_view"/>
                <group>
                    <aggregate name="total_mo" string="Total MO"
                               field="id" group_operator="count"/>
                    <aggregate name="in_progress" string="In Progress"
                               field="id" group_operator="count"
                               domain="[('state', '=', 'progress')]"/>
                    <aggregate name="qty_produced" string="Total Produced"
                               field="qty_produced"/>
                    <formula name="efficiency" string="Efficiency %"
                             value="record.qty_produced / record.product_qty * 100"
                             widget="percentage"/>
                </group>
            </dashboard>
        </field>
    </record>
</odoo>
```

---

## 5. BUSINESS LOGIC & ALGORITHMS

### 5.1 MRP Calculation Algorithm

```python
class MrpCalculation:
    """
    Material Requirements Planning (MRP) Calculation Algorithm

    Purpose: Calculate material requirements and generate procurement/production actions
    """

    def run_mrp(self, products, planning_horizon_days=90):
        """
        Main MRP calculation function

        Args:
            products: List of products to plan
            planning_horizon_days: Number of days to plan ahead

        Returns:
            Dictionary of actions to take (purchase requisitions, MO suggestions)
        """
        actions = {
            'purchase_requisitions': [],
            'manufacturing_orders': [],
            'reschedule_alerts': [],
        }

        planning_end = datetime.now() + timedelta(days=planning_horizon_days)

        for product in products:
            # Step 1: Get demand forecast
            gross_requirements = self._get_gross_requirements(product, planning_end)

            # Step 2: Get current inventory and incoming
            on_hand = self._get_on_hand_quantity(product)
            incoming = self._get_incoming_quantity(product, planning_end)

            # Step 3: Calculate net requirements
            net_requirements = self._calculate_net_requirements(
                gross_requirements, on_hand, incoming, product.safety_stock
            )

            # Step 4: Check if action needed
            if net_requirements > 0:
                if product.type == 'product' and product.bom_ids:
                    # Product is manufactured
                    actions['manufacturing_orders'].append({
                        'product_id': product.id,
                        'quantity': self._round_to_lot_size(net_requirements, product),
                        'date_required': self._calculate_required_date(product),
                    })

                    # Explode BOM for raw materials
                    bom = product.bom_ids[0]
                    for component in bom.bom_line_ids:
                        self._add_component_requirement(
                            actions, component, net_requirements, product
                        )
                else:
                    # Product is purchased
                    actions['purchase_requisitions'].append({
                        'product_id': product.id,
                        'quantity': self._round_to_lot_size(net_requirements, product),
                        'date_required': self._calculate_required_date(product),
                    })

        return actions

    def _get_gross_requirements(self, product, planning_end):
        """Get total demand from sales orders, forecasts, and MO components"""
        gross = 0.0

        # From confirmed sales orders
        sales = self.env['sale.order.line'].search([
            ('product_id', '=', product.id),
            ('order_id.state', 'in', ['sale', 'done']),
            ('order_id.commitment_date', '<=', planning_end),
        ])
        gross += sum(sales.mapped(lambda l: l.product_uom_qty - l.qty_delivered))

        # From reorder rules
        reorder_rule = self.env['stock.warehouse.orderpoint'].search([
            ('product_id', '=', product.id)
        ], limit=1)
        if reorder_rule and product.qty_available < reorder_rule.product_min_qty:
            gross += reorder_rule.product_max_qty - product.qty_available

        return gross

    def _get_on_hand_quantity(self, product):
        """Get current available quantity"""
        return product.qty_available

    def _get_incoming_quantity(self, product, planning_end):
        """Get quantity from confirmed POs and MOs"""
        incoming = 0.0

        # From purchase orders
        po_lines = self.env['purchase.order.line'].search([
            ('product_id', '=', product.id),
            ('order_id.state', 'in', ['purchase', 'done']),
            ('date_planned', '<=', planning_end),
        ])
        incoming += sum(po_lines.mapped(lambda l: l.product_qty - l.qty_received))

        # From manufacturing orders
        mos = self.env['mrp.production'].search([
            ('product_id', '=', product.id),
            ('state', 'in', ['confirmed', 'progress']),
            ('date_planned_finished', '<=', planning_end),
        ])
        incoming += sum(mos.mapped(lambda m: m.product_qty - m.qty_produced))

        return incoming

    def _calculate_net_requirements(self, gross, on_hand, incoming, safety_stock):
        """
        Net Requirements = Gross Requirements - On Hand - Incoming + Safety Stock
        """
        net = gross - on_hand - incoming + safety_stock
        return max(0, net)

    def _round_to_lot_size(self, quantity, product):
        """Round up to lot size multiple"""
        if product.purchase_line_min_qty:
            lot_size = product.purchase_line_min_qty
            return math.ceil(quantity / lot_size) * lot_size
        return quantity

    def _calculate_required_date(self, product):
        """Calculate when materials/products are needed"""
        lead_time = product.sale_delay or product.produce_delay or 0
        return datetime.now() + timedelta(days=lead_time)
```

### 5.2 Production Cost Calculation Algorithm

```python
def calculate_production_cost(manufacturing_order):
    """
    Calculate total production cost for a manufacturing order

    Cost Components:
    1. Material Cost - Cost of raw materials consumed
    2. Labor Cost - Cost of work center time
    3. Overhead Cost - Fixed overhead allocation
    """

    # 1. Material Cost
    material_cost = 0.0
    for move in manufacturing_order.move_raw_ids.filtered(lambda m: m.state == 'done'):
        material_cost += move.product_qty * move.product_id.standard_price

    # 2. Labor Cost
    labor_cost = 0.0
    for workorder in manufacturing_order.workorder_ids:
        duration_hours = workorder.duration / 60  # Convert minutes to hours
        labor_cost += duration_hours * workorder.workcenter_id.costs_hour

    # 3. Overhead Cost (configurable percentage)
    overhead_rate = 0.10  # 10% overhead
    overhead_cost = (material_cost + labor_cost) * overhead_rate

    # Total Cost
    total_cost = material_cost + labor_cost + overhead_cost

    # Unit Cost
    unit_cost = total_cost / manufacturing_order.qty_produced if manufacturing_order.qty_produced else 0

    return {
        'material_cost': material_cost,
        'labor_cost': labor_cost,
        'overhead_cost': overhead_cost,
        'total_cost': total_cost,
        'unit_cost': unit_cost,
    }
```

### 5.3 BOM Explosion Algorithm

```python
def explode_bom(bom, quantity, level=0, max_level=10):
    """
    Recursively explode a BOM to get all components at all levels

    Args:
        bom: Bill of Materials record
        quantity: Quantity to produce
        level: Current recursion level
        max_level: Maximum recursion depth

    Returns:
        List of component dictionaries
    """
    if level > max_level:
        raise UserError('BOM explosion exceeded maximum level. Check for circular references.')

    components = []
    ratio = quantity / bom.product_qty

    for line in bom.bom_line_ids:
        effective_qty = line.effective_qty * ratio

        component = {
            'product_id': line.product_id.id,
            'product_name': line.product_id.name,
            'quantity': effective_qty,
            'uom_id': line.product_uom_id.id,
            'level': level,
            'parent_bom': bom.id,
            'cost': effective_qty * line.product_id.standard_price,
        }
        components.append(component)

        # Check if component has its own BOM (phantom or sub-assembly)
        sub_bom = line.product_id.bom_ids.filtered(
            lambda b: b.state == 'active' and b.type in ['normal', 'phantom']
        )
        if sub_bom and (line.bom_id.type == 'phantom' or sub_bom[0].type == 'phantom'):
            # Explode sub-BOM
            sub_components = explode_bom(
                sub_bom[0],
                effective_qty,
                level + 1,
                max_level
            )
            components.extend(sub_components)

    return components
```

---

## 6. REPORTS

### 6.1 Production Summary Report

| Report Name | Production Summary Report |
|-------------|---------------------------|
| Report ID | report_production_summary |
| Model | mrp.production |
| Format | PDF, Excel |
| Frequency | Daily, Weekly, Monthly |

**Report Sections:**
1. Production Overview (Total MOs, Completed, In Progress)
2. Product-wise Production Summary
3. Work Center Utilization
4. Quality Summary
5. Scrap Summary
6. Cost Analysis

### 6.2 BOM Cost Report

| Report Name | BOM Cost Analysis |
|-------------|-------------------|
| Report ID | report_bom_cost |
| Model | mrp.bom |
| Format | PDF, Excel |

**Report Content:**
- Multi-level BOM structure
- Component costs at each level
- Operation costs
- Total manufacturing cost
- Comparison with standard cost

### 6.3 Scrap and Wastage Report

| Report Name | Scrap Analysis Report |
|-------------|----------------------|
| Report ID | report_scrap_analysis |
| Model | mrp.scrap |
| Format | PDF, Excel |
| Frequency | Weekly, Monthly |

**Report Metrics:**
- Total scrap quantity and value
- Scrap by reason code
- Scrap by product
- Scrap by work center
- Trend analysis
- Wastage percentage

---

## 7. INTEGRATION POINTS

### 7.1 Inventory Integration

| Integration Point | Direction | Trigger | Data Flow |
|-------------------|-----------|---------|-----------|
| Raw Material Consumption | MFG → INV | MO Confirmation | Reserve materials |
| Material Move | MFG → INV | Production Start | Move to production location |
| Finished Goods Receipt | MFG → INV | Production Complete | Create FG stock |
| Scrap Recording | MFG → INV | Scrap Validation | Move to scrap location |

### 7.2 Purchase Integration

| Integration Point | Direction | Trigger | Data Flow |
|-------------------|-----------|---------|-----------|
| MRP Purchase Requisition | MFG → PUR | MRP Run | Create PR for materials |
| Subcontracting Order | MFG → PUR | Subcontracting MO | Create subcontract PO |

### 7.3 Accounting Integration

| Integration Point | Direction | Trigger | Data Flow |
|-------------------|-----------|---------|-----------|
| Material Consumption | MFG → ACC | Production Complete | Debit WIP, Credit Raw Materials |
| Labor Cost | MFG → ACC | Work Order Done | Debit WIP, Credit Labor Payable |
| Finished Goods | MFG → ACC | Production Close | Debit FG, Credit WIP |
| Scrap Expense | MFG → ACC | Scrap Validation | Debit Scrap Expense, Credit WIP |

### 7.4 Sales Integration

| Integration Point | Direction | Trigger | Data Flow |
|-------------------|-----------|---------|-----------|
| Make-to-Order | SALES → MFG | SO Confirmation | Create MO from SO |
| Available-to-Promise | SALES ← MFG | MO Progress | Update delivery date |

---

## 8. SECURITY AND ACCESS CONTROL

### 8.1 Security Groups

| Group | Description | Access Level |
|-------|-------------|--------------|
| mrp.group_mrp_user | Production User | View, Create MO |
| mrp.group_mrp_manager | Production Manager | All MO operations, Approve |
| mrp.group_mrp_planner | Production Planner | MRP, Scheduling |
| quality.group_quality_user | Quality Inspector | Quality checks |
| quality.group_quality_manager | Quality Manager | Quality points, Alerts |

### 8.2 Access Control Matrix

| Object | User | Manager | Planner | QC User | QC Manager |
|--------|------|---------|---------|---------|------------|
| mrp.bom | Read | Full | Full | Read | Read |
| mrp.production | Create/Read | Full | Full | Read | Read |
| mrp.workorder | Read/Write | Full | Full | Read | Read |
| mrp.scrap | Create/Read | Full | Read | Create | Full |
| quality.check | Read | Read | Read | Full | Full |
| quality.point | Read | Read | Read | Read | Full |

### 8.3 Record Rules

```xml
<!-- Production User can only see their company's MOs -->
<record id="mrp_production_rule_user" model="ir.rule">
    <field name="name">Production: User Company</field>
    <field name="model_id" ref="model_mrp_production"/>
    <field name="domain_force">[('company_id', 'in', company_ids)]</field>
    <field name="groups" eval="[(4, ref('mrp.group_mrp_user'))]"/>
</record>

<!-- Quality User can only edit their assigned checks -->
<record id="quality_check_rule_user" model="ir.rule">
    <field name="name">Quality: User Assigned Checks</field>
    <field name="model_id" ref="model_quality_check"/>
    <field name="domain_force">['|', ('user_id', '=', user.id), ('user_id', '=', False)]</field>
    <field name="groups" eval="[(4, ref('quality.group_quality_user'))]"/>
    <field name="perm_write">1</field>
    <field name="perm_read">0</field>
</record>
```

---

## 9. TESTING REQUIREMENTS

### 9.1 Unit Tests

| Test ID | Test Case | Expected Result |
|---------|-----------|-----------------|
| UT-MFG-001 | BOM creation with components | BOM created, cost calculated |
| UT-MFG-002 | BOM version creation | New version created, old archived |
| UT-MFG-003 | MO creation from BOM | MO created with correct components |
| UT-MFG-004 | MO state transitions | States change correctly |
| UT-MFG-005 | Work order creation | WO created per operation |
| UT-MFG-006 | Material reservation | Materials reserved from inventory |
| UT-MFG-007 | Scrap recording | Scrap created with cost |
| UT-MFG-008 | Quality check pass/fail | Correct status update |

### 9.2 Integration Tests

| Test ID | Test Case | Systems | Expected Result |
|---------|-----------|---------|-----------------|
| IT-MFG-001 | MO to Inventory | MFG, INV | Materials consumed, FG received |
| IT-MFG-002 | MRP to Purchase | MFG, PUR | PR created for shortages |
| IT-MFG-003 | Production to Accounting | MFG, ACC | Journal entries created |
| IT-MFG-004 | SO to MO (Make-to-Order) | SALES, MFG | MO created from SO |

### 9.3 User Acceptance Test Scenarios

| UAT ID | Scenario | Steps | Acceptance Criteria |
|--------|----------|-------|---------------------|
| UAT-MFG-001 | Complete production cycle | Create BOM → Create MO → Produce → Close | FG in stock, costs recorded |
| UAT-MFG-002 | Quality rejection flow | Start QC → Fail → Create scrap | Scrap recorded, alert raised |
| UAT-MFG-003 | MRP planning | Configure products → Run MRP | Correct suggestions generated |

---

## 10. PERFORMANCE CONSIDERATIONS

### 10.1 Database Optimization

| Table | Index | Purpose |
|-------|-------|---------|
| mrp_production | (company_id, state) | Filter by company and status |
| mrp_production | (product_id, date_planned_start) | Product scheduling |
| mrp_workorder | (production_id, state) | Work order queries |
| mrp_bom | (product_tmpl_id, state) | Active BOM lookup |
| quality_check | (production_id, quality_state) | Quality status queries |

### 10.2 Performance Targets

| Operation | Target Response Time |
|-----------|----------------------|
| BOM Form Load | < 1 second |
| MO Form Load | < 2 seconds |
| BOM Explosion (5 levels) | < 2 seconds |
| MRP Run (100 products) | < 5 minutes |
| Production Dashboard | < 3 seconds |
| Report Generation | < 30 seconds |

### 10.3 Caching Strategy

- Cache active BOMs for frequently produced products
- Cache work center availability for scheduling
- Invalidate cache on BOM/WC updates

---

## 11. IMPLEMENTATION GUIDELINES

### 11.1 Implementation Phases

| Phase | Activities | Duration | Deliverables |
|-------|------------|----------|--------------|
| Phase 1 | BOM setup, basic MO | 4 weeks | Active BOMs, MO workflow |
| Phase 2 | Work orders, time tracking | 3 weeks | WO management, time logs |
| Phase 3 | Quality integration | 2 weeks | Quality checkpoints |
| Phase 4 | MRP automation | 3 weeks | Automated planning |
| Phase 5 | Reporting, dashboards | 2 weeks | Reports, KPI dashboard |

### 11.2 Master Data Requirements

| Master Data | Source | Responsibility |
|-------------|--------|----------------|
| Product master (FG, SFG, RM) | Client | Production Team |
| BOMs for all products | Client | Production Team |
| Work centers | Client | Production Team |
| Operations/Routing | Client | Production Team |
| Quality checkpoints | Client | QC Team |
| Scrap reasons | Predefined | System |

### 11.3 Configuration Checklist

- [ ] Enable Manufacturing module
- [ ] Enable Quality module
- [ ] Configure work centers
- [ ] Set up scrap locations
- [ ] Configure quality points
- [ ] Set up MRP parameters
- [ ] Define user groups and permissions
- [ ] Configure email notifications
- [ ] Set up sequences for MO/WO

---

## 12. APPENDICES

### 12.1 Sample BOM: SmartCare Wet Wipes 160 pcs

```
BOM Reference: BOM-WW-160-001
Product: SmartCare Wet Wipes 160 pcs
Version: 1
Status: Active

COMPONENTS:
| Seq | Component | Qty | UoM | Scrap % | Cost |
|-----|-----------|-----|-----|---------|------|
| 10 | Non-woven Fabric | 0.50 | kg | 2% | 125.00 |
| 20 | RO Water | 0.30 | ltr | 0% | 1.50 |
| 30 | Preservative Solution | 0.02 | ltr | 1% | 15.00 |
| 40 | Fragrance Oil | 0.005 | ltr | 0% | 8.00 |
| 50 | Plastic Lid | 1.00 | pc | 1% | 5.50 |
| 60 | Plastic Container | 1.00 | pc | 1% | 12.00 |
| 70 | Label Sticker | 1.00 | pc | 2% | 2.00 |
| 80 | Carton Box (1/12) | 0.0833 | pc | 0% | 8.33 |

Total Material Cost: BDT 177.33

OPERATIONS:
| Seq | Operation | Work Center | Time (min) | Cost/hr |
|-----|-----------|-------------|------------|---------|
| 10 | Cutting | WC-CUT-01 | 0.5 | 200 |
| 20 | Mixing | WC-MIX-01 | 0.3 | 150 |
| 30 | Wetting | WC-WET-01 | 0.8 | 180 |
| 40 | Folding | WC-FLD-01 | 1.0 | 200 |
| 50 | Packaging | WC-PKG-01 | 1.5 | 200 |
| 60 | Labeling | WC-LBL-01 | 0.5 | 150 |
| 70 | QC Inspection | WC-QC-01 | 0.5 | 250 |

Total Operation Time: 5.1 minutes
Total Operation Cost: BDT 17.85

TOTAL MANUFACTURING COST: BDT 195.18
```

### 12.2 Glossary

| Term | Definition |
|------|------------|
| BOM | Bill of Materials - List of components to make a product |
| MO | Manufacturing Order - Production work order |
| MRP | Material Requirements Planning |
| WO | Work Order - Task for a specific operation |
| WC | Work Center - Location where operations are performed |
| FG | Finished Goods |
| SFG | Semi-Finished Goods |
| RM | Raw Materials |
| QC | Quality Control |
| Phantom BOM | BOM that explodes to components without stocking intermediate product |

### 12.3 Reference Documents

| Document | Purpose |
|----------|---------|
| RFP Section 6.3 | Manufacturing Requirements |
| URD Manufacturing Section | User Requirements |
| MOD-008 Inventory Module | Inventory Integration |
| DEV-003 Database Standards | Naming Conventions |
| DEV-005 API Standards | API Design |

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation Project*
*Version 1.0 | February 2026*
