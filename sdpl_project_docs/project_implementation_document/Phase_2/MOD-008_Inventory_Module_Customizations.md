# INVENTORY MODULE CUSTOMIZATIONS - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-008 | Phase 2: Module Technical Specifications

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | MOD-008 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 03, 2026 |
| Priority | Critical ⭐⭐⭐⭐⭐ |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Data Models (Complete Python Code)](#3-data-models-complete-python-code)
4. [Views and User Interface (Complete XML)](#4-views-and-user-interface-complete-xml)
5. [Workflow Implementations](#5-workflow-implementations)
6. [Report Definitions](#6-report-definitions)
7. [Integration Points](#7-integration-points)
8. [Security and Access Control](#8-security-and-access-control)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

The Inventory Module Customizations for Smart Distribution ERP address critical warehouse management needs for a multi-location distribution and manufacturing business. These customizations extend standard Odoo 19 Inventory functionality to support complex FMCG operations with strict expiry management, lot tracking, and specialized workflows.

**Current State Challenges:**
- Multi-location visibility: No unified view across warehouses (85% accuracy vs. 99%+ target)
- Expiry management: Manual Excel tracking resulting in BDT 500K/year expiry losses
- Lot traceability: Cannot track batch to customer for recalls
- Stock dispatch: No FEFO enforcement, older stock expires while newer stock sold
- Reorder management: Visual inspection only, frequent stockouts (BDT 600K/year lost sales)
- Repacking operations: Manual tracking with no systematic conversion records
- Barcode operations: Limited scanning capability, paper-based picking lists

**Target State Benefits:**
- 99%+ inventory accuracy across all warehouses
- Automated FEFO picking with expiry compliance
- Complete lot traceability (forward and backward)
- Proactive reorder notifications preventing stockouts
- Digitized repacking workflow with approval controls
- Full barcode integration for all warehouse operations
- Real-time multi-warehouse visibility

### 1.2 Module Objectives

| Objective ID | Objective Description | Target Metric |
|--------------|----------------------|---------------|
| OBJ-INV-001 | Achieve 99%+ inventory accuracy across all warehouses | 99% accuracy |
| OBJ-INV-002 | Eliminate expiry losses through FEFO enforcement | Zero expiry losses |
| OBJ-INV-003 | Enable complete lot traceability | 100% traceability |
| OBJ-INV-004 | Automate reorder point notifications | Real-time alerts |
| OBJ-INV-005 | Reduce stockout incidents by 90% | 90% reduction |
| OBJ-INV-006 | Implement digitized repacking workflow | 100% digital |
| OBJ-INV-007 | Enable barcode operations for all stock movements | Full coverage |
| OBJ-INV-008 | Provide real-time multi-warehouse visibility | Real-time |

### 1.3 Success Criteria

The Inventory Module Customizations will be considered successfully implemented when:

1. **Functional Success:**
   - All 3 warehouses (Dhaka Main, Dhaka Secondary, Chittagong) fully operational
   - FEFO picking automatically enforced on all deliveries
   - Complete lot traceability from supplier to customer
   - Automated reorder alerts functioning for all SKUs
   - Repacking workflow with approval controls operational
   - Barcode scanning operational for GRN, delivery, transfers, and counts

2. **Performance Success:**
   - Stock availability query: < 2 seconds
   - Pick list generation: < 5 seconds
   - Report generation: < 10 seconds for monthly data
   - Barcode scan response: < 1 second
   - Reorder alert processing: Real-time

3. **User Adoption Success:**
   - 100% warehouse operations migrated from paper to digital
   - User satisfaction score: > 4.0/5.0
   - Training completion: 100% of warehouse staff

4. **Business Success:**
   - Inventory accuracy > 99%
   - Expiry losses reduced to < 0.5% of inventory value
   - Stockout incidents reduced by 90%
   - Stock count time reduced by 80%

### 1.4 Dependencies

#### 1.4.1 Internal Dependencies

| Dependency | Module | Description | Criticality |
|------------|--------|-------------|-------------|
| DEP-001 | Purchase | GRN processing, vendor lot tracking | Critical |
| DEP-002 | Sales | Delivery orders, picking operations | Critical |
| DEP-003 | Manufacturing | Raw material issue, finished goods receipt | High |
| DEP-004 | Accounting | Stock valuation, inventory adjustments | Critical |
| DEP-005 | Product | Product master, category hierarchy | Critical |

#### 1.4.2 External Dependencies

| Dependency | Source | Description | Criticality |
|------------|--------|-------------|-------------|
| EXT-001 | Barcode Scanners | Hardware integration for warehouse | High |
| EXT-002 | Label Printers | Barcode label printing capability | Medium |
| EXT-003 | Mobile Devices | Tablet/smartphone for mobile operations | Medium |

#### 1.4.3 Technical Dependencies

| Dependency | Component | Version | Purpose |
|------------|-----------|---------|---------|
| TECH-001 | Odoo Framework | 19.0 Community | Base platform |
| TECH-002 | Python | 3.11+ | Development language |
| TECH-003 | PostgreSQL | 15+ | Database |
| TECH-004 | Barcode Module | 19.0 | Base barcode functionality |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 Multi-Warehouse Management

#### 2.1.1 Warehouse Configuration

Smart Distribution operates three warehouses with distinct characteristics:

| Warehouse | Code | Location | Type | Capacity | Primary Function |
|-----------|------|----------|------|----------|------------------|
| Dhaka Main | WH-DM | Dhaka Metro | Main | 2,500 sq ft | Primary storage, manufacturing input |
| Dhaka Secondary | WH-DS | Dhaka Outskirts | Buffer | 1,800 sq ft | Overflow, seasonal storage |
| Chittagong | WH-CG | Chittagong | Regional | 2,000 sq ft | Regional distribution hub |

**Warehouse Attributes:**

```python
WAREHOUSE_CONFIGURATION = {
    "wh_dm": {
        "name": "Dhaka Main Warehouse",
        "code": "WH-DM",
        "address": "Dhaka Metro",
        "manager_required": True,
        "valuation_method": "fifo",
        "allows_manufacturing": True,
        "is_main_warehouse": True
    },
    "wh_ds": {
        "name": "Dhaka Secondary Warehouse",
        "code": "WH-DS",
        "address": "Dhaka Outskirts",
        "manager_required": True,
        "valuation_method": "fifo",
        "allows_manufacturing": False,
        "is_main_warehouse": False
    },
    "wh_cg": {
        "name": "Chittagong Warehouse",
        "code": "WH-CG",
        "address": "Chittagong",
        "manager_required": True,
        "valuation_method": "fifo",
        "allows_manufacturing": False,
        "is_main_warehouse": False
    }
}
```

#### 2.1.2 Warehouse Selection Control

Warehouse selection is mandatory for all stock movements:

| Transaction Type | Warehouse Selection | Default Source | Validation |
|-----------------|---------------------|----------------|------------|
| Goods Receipt (GRN) | Mandatory | User's default warehouse | User must have GRN rights |
| Delivery Order | Mandatory | Warehouse with stock | Stock availability check |
| Stock Transfer | Mandatory (Source & Dest) | User's default | Inter-transfer approval |
| Manufacturing Issue | Mandatory | Production location | MO-linked validation |
| Inventory Adjustment | Mandatory | User's default warehouse | Adjustment reason required |

**Business Rules:**

```python
WAREHOUSE_SELECTION_RULES = {
    "BR_INV_001": "Warehouse field mandatory on all stock movements",
    "BR_INV_002": "User can only select warehouses assigned to them",
    "BR_INV_003": "Default warehouse per user based on employee record",
    "BR_INV_004": "Delivery warehouse must have sufficient stock",
    "BR_INV_005": "Inter-warehouse transfer requires manager approval",
    "BR_INV_006": "GRN warehouse determines landed cost allocation"
}
```

#### 2.1.3 Inter-Warehouse Transfer Workflow

```
┌─────────┐     ┌─────────────┐     ┌──────────────┐
│  DRAFT  │────▶│  REQUESTED  │────▶│  APPROVED    │
└─────────┘     └─────────────┘     └──────────────┘
                                           │
                                           ▼
┌─────────┐     ┌─────────────┐     ┌──────────────┐
│RECEIVED │◀────│  IN TRANSIT │◀────│  DISPATCHED  │
└─────────┘     └─────────────┘     └──────────────┘
```

| Status | Description | Stock Impact | Responsible Role |
|--------|-------------|--------------|------------------|
| Draft | Transfer being prepared | None | Warehouse Officer |
| Requested | Awaiting approval | Reserved at source | Warehouse Officer |
| Approved | Manager approved | Reserved at source | Warehouse Manager |
| Dispatched | Goods dispatched from source | Deducted from source | Warehouse Officer |
| In Transit | Goods in transit | In transit location | Logistics |
| Received | Goods received at destination | Added to destination | Warehouse Officer |
| Cancelled | Transfer cancelled | Reservation released | Warehouse Manager |

### 2.2 Batch/Lot Tracking with Expiry Dates

#### 2.2.1 Lot Number Generation Rules

| Scenario | Lot Number Format | Example |
|----------|-------------------|---------|
| Supplier provides lot | SUP-{SupplierLot}-{Date} | SUP-ABC123-20260201 |
| Auto-generated | LOT-{Date}-{Sequence} | LOT-20260201-001 |
| Manufacturing batch | MFG-{MO}-{Date} | MFG-MO00045-20260201 |
| Import container | IMP-{BL}-{Date} | IMP-MAEU123456-20260201 |

**Lot Number Validation:**

```python
LOT_VALIDATION_RULES = {
    "uniqueness": "Lot number must be unique within product",
    "format": "Alphanumeric, 3-50 characters",
    "supplier_lot": "Capture supplier's original lot number",
    "traceability": "Must link to source document (PO, MO)",
    "expiry_required": "Expiry date mandatory for FMCG products"
}
```

#### 2.2.2 Expiry Date Management

**Expiry Alert Schedule:**

| Alert Type | Days Before Expiry | Recipients | Action Required |
|------------|-------------------|------------|-----------------|
| Early Warning | 180 days | Warehouse Manager, Sales Manager | Monitor |
| Planning | 90 days | Warehouse Manager, Sales Team | Promote sale |
| Urgent | 60 days | Warehouse Manager, Sales Manager | Expedite dispatch |
| Critical | 30 days | All stakeholders | Immediate action |
| Expired | 0 days (expired) | Warehouse Manager, Accounts | Quarantine/dispose |

**Expiry Business Rules:**

```python
EXPIRY_MANAGEMENT_RULES = {
    "BR_EXP_001": "Expiry date mandatory for all FMCG products",
    "BR_EXP_002": "Manufacturing date + Shelf life = Expiry date",
    "BR_EXP_003": "Expired lots automatically blocked from delivery",
    "BR_EXP_004": "Near-expiry alerts sent daily at 08:00 AM",
    "BR_EXP_005": "Expiry report generated weekly for management",
    "BR_EXP_006": "FEFO is default and enforced dispatch strategy",
    "BR_EXP_007": "Lot with nearest expiry picked first",
    "BR_EXP_008": "Multiple lots: Partial picking allowed"
}
```

### 2.3 FEFO (First Expiry First Out) Picking

#### 2.3.1 FEFO Algorithm

```python
FEFO_PICKING_ALGORITHM = {
    "step_1": "Filter lots with available quantity > 0",
    "step_2": "Exclude expired lots (expiry_date < today)",
    "step_3": "Sort lots by expiry_date (ascending)",
    "step_4": "Pick from earliest expiry lot first",
    "step_5": "If quantity insufficient, pick from next lot",
    "step_6": "Record lot allocation per delivery line",
    "step_7": "Generate pick list ordered by location/zone"
}
```

#### 2.3.2 Pick List Generation

| Field | Description | Source |
|-------|-------------|--------|
| Product | Product name and code | Sales Order |
| Quantity Required | Ordered quantity | Sales Order |
| Lot Allocated | FEFO-selected lot number | FEFO Algorithm |
| Expiry Date | Expiry of allocated lot | Lot record |
| Location | Bin/Rack location | Stock Location |
| Quantity to Pick | Pick quantity per lot | Calculated |
| Picked | Checkbox for confirmation | User input |

### 2.4 Product Hierarchy Validation

#### 2.4.1 Product Category Structure

```
Product Category (Level 1)
├── Baby Care
│   ├── Brand: Nannys Baby Love
│   │   ├── SKU: Baby Diaper NB 5pcs
│   │   ├── SKU: Baby Diaper NB 30pcs
│   │   ├── SKU: Baby Diaper S 30pcs
│   │   └── SKU: Baby Diaper M 30pcs
│   └── Brand: SmartCare
│       ├── SKU: Baby Diaper S 5pcs
│       ├── SKU: Baby Diaper M 5pcs
│       └── SKU: Baby Diaper L 30pcs
├── Adult Care
│   ├── Brand: Tender
│   │   ├── SKU: Adult Diaper M 10pcs
│   │   └── SKU: Adult Diaper L 10pcs
│   └── ...
└── Household
    └── Brand: Ermani
        ├── SKU: Air Freshener Rose 300ml
        ├── SKU: Air Freshener Lavender 300ml
        └── SKU: Air Freshener Lemon 300ml
```

#### 2.4.2 Hierarchy Validation Rules

| Validation | Rule | Error Message |
|------------|------|---------------|
| Category Required | Product must have category | "Please select a product category" |
| Brand Required | Product must have brand | "Please specify product brand" |
| SKU Unique | SKU code must be unique | "SKU already exists" |
| Category Hierarchy | Must follow 3-level structure | "Invalid category hierarchy" |
| Reporting Level | All products must have report level | "Please specify reporting category" |

### 2.5 Repacking/Conversion Process

#### 2.5.1 Repacking Workflow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│    DRAFT    │────▶│   PENDING   │────▶│  APPROVED   │
└─────────────┘     │  APPROVAL   │     └──────┬──────┘
                    └─────────────┘            │
                                               ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  COMPLETED  │◀────│   POSTED    │◀────│  EXECUTED   │
└─────────────┘     └─────────────┘     └─────────────┘
```

#### 2.5.2 Repacking Configuration

| Field | Description | Example |
|-------|-------------|---------|
| Source Product | Product being repacked | Baby Diaper 30 pcs |
| Source Quantity | Quantity to repack | 10 packs (300 pcs) |
| Destination Product | Product after repacking | Baby Diaper 5 pcs |
| Conversion Ratio | Source:Destination | 1:6 (30pcs → 5pcs) |
| Output Quantity | Calculated output | 60 packs (300 pcs) |
| Source Lot | Lot being repacked | LOT-20260115-001 |
| Output Lot | New lot for output | LOT-20260201-R01 |

**Business Rules:**

```python
REPACKING_RULES = {
    "BR_REP_001": "Conversion ratio defined in Repacking BOM",
    "BR_REP_002": "Admin/Warehouse Manager approval required",
    "BR_REP_003": "Expiry date of output = Expiry date of input",
    "BR_REP_004": "Stock deducted from source, added to destination",
    "BR_REP_005": "Source lot must have sufficient quantity",
    "BR_REP_006": "Output lot number auto-generated",
    "BR_REP_007": "Repacking loss tolerance: ±1%",
    "BR_REP_008": "Complete audit trail maintained"
}
```

### 2.6 Reorder Level Notifications

#### 2.6.1 Reorder Point Calculation

```python
REORDER_CALCULATION = {
    "formula": "Reorder Point = Safety Stock + (Average Daily Usage × Lead Time)",
    "safety_stock": "Minimum buffer stock level",
    "average_daily_usage": "Calculated from historical sales (90-day average)",
    "lead_time": "Days from order to receipt",
    "max_stock": "Maximum stock level (reorder point + reorder quantity)",
    "reorder_quantity": "Economic order quantity or standard pack size"
}
```

#### 2.6.2 Notification Triggers

| Trigger Condition | Notification Level | Recipients | Action |
|-------------------|-------------------|------------|--------|
| Stock < Reorder Point | Low | Purchase Officer | Monitor |
| Stock < Safety Stock | Medium | Purchase Manager | Create RFQ |
| Stock = 0 | Critical | Purchase Manager, Warehouse Manager | Urgent purchase |
| Multiple items low | Summary | Purchase Manager | Weekly review |

### 2.7 Barcode Operations

#### 2.7.1 Barcode Types Supported

| Barcode Type | Use Case | Format |
|--------------|----------|--------|
| Product Barcode | Product identification | EAN-13, Code 128 |
| Lot Barcode | Lot tracking | Code 128 with lot number |
| Location Barcode | Warehouse location | Code 128 with location code |
| Picking Barcode | Pick list reference | Code 128 with document number |

#### 2.7.2 Barcode Operations Matrix

| Operation | Barcode Scan | Action |
|-----------|--------------|--------|
| GRN | Product → Lot → Location → Quantity | Receive stock |
| Delivery | Pick List → Product → Lot → Quantity | Pick and confirm |
| Transfer | Transfer Order → Product → Lot → Quantity | Transfer stock |
| Adjustment | Location → Product → Lot → Quantity | Adjust stock |
| Cycle Count | Location → Product → Lot → Quantity | Record count |

---

## 3. DATA MODELS (COMPLETE PYTHON CODE)

### 3.1 Model: stock.warehouse.extension (Warehouse Extension)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# Model: stock.warehouse.extension
# Description: Extended warehouse model with Smart Distribution attributes
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
# Date: February 2026
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)


class StockWarehouseExtension(models.Model):
    """
    Warehouse Extension for Smart Distribution
    
    Extends standard stock.warehouse with additional attributes for:
    - Warehouse manager assignment
    - Capacity tracking
    - Main/Secondary warehouse designation
    - Manufacturing capability flag
    
    Integration Points:
        - Stock: All stock movements reference warehouse
        - HR: Employee default warehouse assignment
        - Manufacturing: Production location determination
    """
    
    _inherit = 'stock.warehouse'
    
    ############################################################################
    # EXTENDED FIELDS
    ############################################################################
    
    warehouse_manager_id = fields.Many2one(
        'hr.employee',
        string='Warehouse Manager',
        help='Responsible manager for this warehouse',
        domain=[('department_id.name', 'ilike', 'warehouse')]
    )
    
    warehouse_capacity = fields.Float(
        string='Storage Capacity (sq ft)',
        help='Total storage capacity in square feet'
    )
    
    is_main_warehouse = fields.Boolean(
        string='Main Warehouse',
        default=False,
        help='Designates this as the primary/main warehouse'
    )
    
    allows_manufacturing = fields.Boolean(
        string='Allows Manufacturing',
        default=False,
        help='Whether manufacturing operations are permitted in this warehouse'
    )
    
    warehouse_code = fields.Char(
        string='Warehouse Code',
        size=10,
        help='Short code for warehouse (e.g., WH-DM, WH-DS)',
        copy=False
    )
    
    warehouse_type = fields.Selection([
        ('main', 'Main Warehouse'),
        ('secondary', 'Secondary Warehouse'),
        ('regional', 'Regional Hub'),
        ('production', 'Production Facility')
    ], string='Warehouse Type', default='main')
    
    active = fields.Boolean(default=True)
    
    ############################################################################
    # CONSTRAINTS
    ############################################################################
    
    @api.constrains('warehouse_code')
    def _check_warehouse_code_unique(self):
        """Ensure warehouse code is unique"""
        for warehouse in self:
            if warehouse.warehouse_code:
                existing = self.search([
                    ('warehouse_code', '=', warehouse.warehouse_code),
                    ('id', '!=', warehouse.id)
                ])
                if existing:
                    raise ValidationError(_(
                        'Warehouse code %s already exists. Please use a unique code.'
                    ) % warehouse.warehouse_code)
    
    @api.constrains('is_main_warehouse')
    def _check_single_main_warehouse(self):
        """Ensure only one main warehouse exists per company"""
        for warehouse in self:
            if warehouse.is_main_warehouse:
                existing = self.search([
                    ('is_main_warehouse', '=', True),
                    ('id', '!=', warehouse.id),
                    ('company_id', '=', warehouse.company_id.id)
                ])
                if existing:
                    raise ValidationError(_(
                        'Only one main warehouse is allowed per company. '
                        '%s is already designated as main warehouse.'
                    ) % existing[0].name)
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.model
    def get_user_default_warehouse(self, user_id=None):
        """Get default warehouse for given user"""
        if not user_id:
            user_id = self.env.user.id
        
        employee = self.env['hr.employee'].search([
            ('user_id', '=', user_id)
        ], limit=1)
        
        if employee and employee.default_warehouse_id:
            return employee.default_warehouse_id
        
        # Return main warehouse as fallback
        return self.search([
            ('is_main_warehouse', '=', True),
            ('company_id', '=', self.env.company.id)
        ], limit=1)


class HrEmployeeExtension(models.Model):
    """Extend HR Employee with default warehouse"""
    
    _inherit = 'hr.employee'
    
    default_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Default Warehouse',
        help='Default warehouse for this employee'
    )
```

### 3.2 Model: stock.production.lot.extension (Lot/Batch Extension)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# Model: stock.production.lot.extension
# Description: Extended lot model with expiry and traceability features
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
# Date: February 2026
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError, UserError
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class StockProductionLotExtension(models.Model):
    """
    Production Lot Extension for Smart Distribution
    
    Extends stock.production.lot with:
    - Expiry date tracking
    - Supplier lot number reference
    - Source document linkage (PO, MO)
    - Quality status tracking
    - FEFO picking priority calculation
    
    State Machine:
        quarantine → available → reserved → picked → empty
                          ↓
                     blocked (expired)
    """
    
    _inherit = 'stock.production.lot'
    
    ############################################################################
    # CONSTANTS
    ############################################################################
    
    ALERT_DAYS = [180, 90, 60, 30, 7]
    
    ############################################################################
    # EXTENDED FIELDS
    ############################################################################
    
    # Expiry Management
    expiry_date = fields.Date(
        string='Expiry Date',
        help='Date when product expires',
        tracking=True
    )
    
    manufacturing_date = fields.Date(
        string='Manufacturing Date',
        help='Date when product was manufactured'
    )
    
    shelf_life_days = fields.Integer(
        string='Shelf Life (Days)',
        related='product_id.shelf_life_days',
        store=True,
        help='Product shelf life in days'
    )
    
    days_to_expiry = fields.Integer(
        string='Days to Expiry',
        compute='_compute_days_to_expiry',
        store=True,
        help='Number of days remaining until expiry'
    )
    
    is_expired = fields.Boolean(
        string='Expired',
        compute='_compute_expiry_status',
        store=True,
        help='True if lot has expired'
    )
    
    is_near_expiry = fields.Boolean(
        string='Near Expiry',
        compute='_compute_expiry_status',
        store=True,
        help='True if lot is within alert period'
    )
    
    expiry_alert_level = fields.Selection([
        ('none', 'No Alert'),
        ('info', 'Info (180 days)'),
        ('low', 'Low (90 days)'),
        ('medium', 'Medium (60 days)'),
        ('high', 'High (30 days)'),
        ('critical', 'Critical (7 days)'),
        ('expired', 'Expired')
    ], string='Expiry Alert Level', compute='_compute_expiry_status', store=True)
    
    # Traceability
    supplier_lot_number = fields.Char(
        string='Supplier Lot Number',
        help='Lot number assigned by supplier'
    )
    
    source_purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Source Purchase Order',
        help='PO from which this lot was received'
    )
    
    source_manufacturing_order_id = fields.Many2one(
        'mrp.production',
        string='Source Manufacturing Order',
        help='MO from which this lot was produced'
    )
    
    grn_reference = fields.Char(
        string='GRN Reference',
        help='Goods Receipt Note reference'
    )
    
    # Quality & Status
    quality_status = fields.Selection([
        ('quarantine', 'Quarantine'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('hold', 'On Hold')
    ], string='Quality Status', default='quarantine', tracking=True)
    
    is_available_for_picking = fields.Boolean(
        string='Available for Picking',
        compute='_compute_availability',
        store=True,
        help='True if lot can be picked for delivery'
    )
    
    # FEFO Support
    fefo_priority = fields.Integer(
        string='FEFO Priority',
        compute='_compute_fefo_priority',
        store=True,
        help='Lower number = higher priority (earliest expiry)'
    )
    
    # Repacking Reference
    is_repacked = fields.Boolean(
        string='Is Repacked',
        default=False,
        help='True if this lot was created through repacking'
    )
    
    source_repacking_id = fields.Many2one(
        'stock.repacking.order',
        string='Source Repacking Order',
        help='Repacking order that created this lot'
    )
    
    parent_lot_id = fields.Many2one(
        'stock.production.lot',
        string='Parent Lot',
        help='Original lot for repacked items'
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('expiry_date')
    def _compute_days_to_expiry(self):
        """Calculate days remaining until expiry"""
        today = fields.Date.today()
        for lot in self:
            if lot.expiry_date:
                lot.days_to_expiry = (lot.expiry_date - today).days
            else:
                lot.days_to_expiry = 9999
    
    @api.depends('expiry_date', 'quality_status')
    def _compute_expiry_status(self):
        """Compute expiry status and alert level"""
        today = fields.Date.today()
        for lot in self:
            if not lot.expiry_date:
                lot.is_expired = False
                lot.is_near_expiry = False
                lot.expiry_alert_level = 'none'
                continue
            
            days = (lot.expiry_date - today).days
            lot.is_expired = days < 0
            lot.is_near_expiry = days <= 180
            
            if days < 0:
                lot.expiry_alert_level = 'expired'
            elif days <= 7:
                lot.expiry_alert_level = 'critical'
            elif days <= 30:
                lot.expiry_alert_level = 'high'
            elif days <= 60:
                lot.expiry_alert_level = 'medium'
            elif days <= 90:
                lot.expiry_alert_level = 'low'
            elif days <= 180:
                lot.expiry_alert_level = 'info'
            else:
                lot.expiry_alert_level = 'none'
    
    @api.depends('expiry_date', 'quality_status', 'is_expired', 'product_qty')
    def _compute_availability(self):
        """Determine if lot is available for picking"""
        for lot in self:
            lot.is_available_for_picking = (
                lot.product_qty > 0 and
                lot.quality_status == 'approved' and
                not lot.is_expired
            )
    
    @api.depends('expiry_date')
    def _compute_fefo_priority(self):
        """Compute FEFO priority (lower = earlier expiry)"""
        for lot in self:
            if lot.expiry_date:
                # Convert date to ordinal for priority calculation
                lot.fefo_priority = lot.expiry_date.toordinal()
            else:
                lot.fefo_priority = 999999
    
    ############################################################################
    # CONSTRAINTS
    ############################################################################
    
    @api.constrains('expiry_date', 'manufacturing_date')
    def _check_expiry_dates(self):
        """Validate expiry date relationships"""
        for lot in self:
            if lot.expiry_date and lot.manufacturing_date:
                if lot.expiry_date < lot.manufacturing_date:
                    raise ValidationError(_(
                        'Expiry date cannot be earlier than manufacturing date.'
                    ))
    
    @api.constrains('expiry_date', 'product_id')
    def _check_expiry_required(self):
        """Ensure expiry date is set for FMCG products"""
        for lot in self:
            if lot.product_id and lot.product_id.requires_expiry:
                if not lot.expiry_date:
                    raise ValidationError(_(
                        'Expiry date is required for product %s'
                    ) % lot.product_id.name)
    
    ############################################################################
    # CRON JOB: EXPIRY ALERTS
    ############################################################################
    
    @api.model
    def _cron_generate_expiry_alerts(self):
        """Generate alerts for lots nearing expiry"""
        today = fields.Date.today()
        
        for days in self.ALERT_DAYS:
            alert_date = today + timedelta(days=days)
            lots = self.search([
                ('expiry_date', '=', alert_date),
                ('product_qty', '>', 0),
                ('quality_status', '=', 'approved')
            ])
            
            for lot in lots:
                lot._send_expiry_alert(days)
        
        # Handle expired lots
        expired_lots = self.search([
            ('expiry_date', '<', today),
            ('product_qty', '>', 0)
        ])
        for lot in expired_lots:
            lot._block_expired_lot()
    
    def _send_expiry_alert(self, days_remaining):
        """Send expiry alert notification"""
        self.ensure_one()
        
        # Create activity for warehouse manager
        warehouse_mgr = self.env.user.company_id.warehouse_manager_id
        if warehouse_mgr and warehouse_mgr.user_id:
            self.activity_schedule(
                'mail.mail_activity_data_warning',
                user_id=warehouse_mgr.user_id.id,
                summary=_('Lot Expiring Soon: %s') % self.name,
                note=_('Lot %s for %s expires in %d days (%s)') % (
                    self.name, self.product_id.name, 
                    days_remaining, self.expiry_date
                )
            )
        
        # Send email notification
        template = self.env.ref('sd_inventory_customizations.email_template_expiry_alert')
        if template:
            template.send_mail(self.id, force_send=True)
    
    def _block_expired_lot(self):
        """Block expired lot from picking"""
        self.ensure_one()
        if self.quality_status != 'rejected':
            self.quality_status = 'rejected'
            self.message_post(
                body=_('Lot automatically blocked due to expiry on %s') % self.expiry_date
            )
    
    ############################################################################
    # BUSINESS METHODS
    ############################################################################
    
    def get_fefo_lots(self, product_id, warehouse_id, required_qty):
        """
        Get lots sorted by FEFO priority for picking
        
        Args:
            product_id: Product to pick
            warehouse_id: Warehouse location
            required_qty: Quantity required
            
        Returns:
            List of tuples (lot_id, available_qty, expiry_date)
        """
        self.env.cr.execute("""
            SELECT 
                spl.id as lot_id,
                SUM(sq.quantity) as available_qty,
                spl.expiry_date
            FROM stock_production_lot spl
            JOIN stock_quant sq ON sq.lot_id = spl.id
            JOIN stock_location sl ON sl.id = sq.location_id
            WHERE spl.product_id = %s
                AND sl.warehouse_id = %s
                AND spl.quality_status = 'approved'
                AND (spl.expiry_date IS NULL OR spl.expiry_date >= CURRENT_DATE)
                AND sq.quantity > 0
            GROUP BY spl.id, spl.expiry_date
            HAVING SUM(sq.quantity) > 0
            ORDER BY 
                CASE WHEN spl.expiry_date IS NULL THEN '9999-12-31' 
                     ELSE spl.expiry_date END ASC,
                spl.create_date ASC
        """, (product_id.id, warehouse_id.id))
        
        results = self.env.cr.dictfetchall()
        
        lots = []
        remaining = required_qty
        for row in results:
            if remaining <= 0:
                break
            qty_to_pick = min(row['available_qty'], remaining)
            lots.append((
                self.browse(row['lot_id']),
                qty_to_pick,
                row['expiry_date']
            ))
            remaining -= qty_to_pick
        
        return lots


class ProductTemplateExtension(models.Model):
    """Extend Product Template with expiry requirements"""
    
    _inherit = 'product.template'
    
    requires_expiry = fields.Boolean(
        string='Requires Expiry Date',
        default=False,
        help='Whether this product requires expiry date tracking'
    )
    
    shelf_life_days = fields.Integer(
        string='Shelf Life (Days)',
        help='Default shelf life in days from manufacturing'
    )
    
    @api.onchange('categ_id')
    def _onchange_category_set_expiry(self):
        """Auto-set expiry requirement based on category"""
        fmcg_categories = ['Baby Care', 'Adult Care', 'Food', 'Household']
        if self.categ_id and self.categ_id.name in fmcg_categories:
            self.requires_expiry = True
```

### 3.3 Model: stock.repacking.order (Repacking/Conversion)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# Model: stock.repacking.order
# Description: Repacking/Conversion order management
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
# Date: February 2026
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError, UserError
from datetime import datetime
import logging

_logger = logging.getLogger(__name__)


class StockRepackingOrder(models.Model):
    """
    Repacking Order Model for Smart Distribution
    
    Manages the conversion of products from one pack size to another:
    - Example: Baby Diaper 30 pcs → Baby Diaper 5 pcs
    
    Workflow:
        draft → pending_approval → approved → in_progress → done → cancelled
    
    Key Features:
    - Source lot tracking
    - Output lot generation
    - Expiry date inheritance
    - Approval workflow
    - Automatic stock movements
    """
    
    _name = 'stock.repacking.order'
    _description = 'Repacking Order'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    ############################################################################
    # CONSTANTS
    ############################################################################
    
    STATE_SELECTION = [
        ('draft', 'Draft'),
        ('pending_approval', 'Pending Approval'),
        ('approved', 'Approved'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ]
    
    ############################################################################
    # BASIC FIELDS
    ############################################################################
    
    name = fields.Char(
        string='Repacking Order',
        required=True,
        copy=False,
        default=lambda self: _('New'),
        index=True
    )
    
    state = fields.Selection(
        STATE_SELECTION,
        string='Status',
        default='draft',
        tracking=True,
        index=True
    )
    
    ############################################################################
    # SOURCE PRODUCT FIELDS
    ############################################################################
    
    source_product_id = fields.Many2one(
        'product.product',
        string='Source Product',
        required=True,
        domain=[('type', '=', 'product')],
        help='Product to be repacked'
    )
    
    source_lot_id = fields.Many2one(
        'stock.production.lot',
        string='Source Lot',
        required=True,
        domain="[('product_id', '=', source_product_id), ('product_qty', '>', 0)]",
        help='Specific lot to repack from'
    )
    
    source_quantity = fields.Float(
        string='Source Quantity',
        required=True,
        help='Quantity of source product to repack'
    )
    
    source_uom_id = fields.Many2one(
        'uom.uom',
        string='Source UOM',
        related='source_product_id.uom_id',
        store=True
    )
    
    source_location_id = fields.Many2one(
        'stock.location',
        string='Source Location',
        required=True,
        domain="[('usage', '=', 'internal')]"
    )
    
    ############################################################################
    # DESTINATION PRODUCT FIELDS
    ############################################################################
    
    dest_product_id = fields.Many2one(
        'product.product',
        string='Destination Product',
        required=True,
        domain=[('type', '=', 'product')],
        help='Product after repacking'
    )
    
    dest_lot_id = fields.Many2one(
        'stock.production.lot',
        string='Destination Lot',
        readonly=True,
        help='New lot created for repacked product',
        copy=False
    )
    
    dest_quantity = fields.Float(
        string='Destination Quantity',
        compute='_compute_dest_quantity',
        store=True,
        help='Calculated output quantity'
    )
    
    dest_uom_id = fields.Many2one(
        'uom.uom',
        string='Destination UOM',
        related='dest_product_id.uom_id',
        store=True
    )
    
    dest_location_id = fields.Many2one(
        'stock.location',
        string='Destination Location',
        required=True,
        domain="[('usage', '=', 'internal')]"
    )
    
    ############################################################################
    # CONVERSION FIELDS
    ############################################################################
    
    conversion_ratio = fields.Float(
        string='Conversion Ratio',
        compute='_compute_conversion_ratio',
        store=True,
        help='Source quantity : Destination quantity (e.g., 1:6)'
    )
    
    repacking_bom_id = fields.Many2one(
        'repacking.bom',
        string='Repacking BOM',
        domain="[('source_product_id', '=', source_product_id), ('dest_product_id', '=', dest_product_id)]",
        help='Predefined repacking configuration'
    )
    
    ############################################################################
    # TRACKING FIELDS
    ############################################################################
    
    requested_by = fields.Many2one(
        'res.users',
        string='Requested By',
        default=lambda self: self.env.user,
        readonly=True
    )
    
    requested_date = fields.Date(
        string='Request Date',
        default=fields.Date.today,
        readonly=True
    )
    
    approved_by = fields.Many2one(
        'res.users',
        string='Approved By',
        readonly=True
    )
    
    approved_date = fields.Date(
        string='Approval Date',
        readonly=True
    )
    
    completed_by = fields.Many2one(
        'res.users',
        string='Completed By',
        readonly=True
    )
    
    completed_date = fields.Date(
        string='Completion Date',
        readonly=True
    )
    
    notes = fields.Text(
        string='Notes',
        help='Additional notes or instructions'
    )
    
    move_ids = fields.One2many(
        'stock.move',
        'repacking_order_id',
        string='Stock Moves',
        readonly=True,
        copy=False
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.model_create_multi
    def create(self, vals_list):
        """Generate sequence number on create"""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('stock.repacking.order') or _('New')
        return super(StockRepackingOrder, self).create(vals_list)
    
    @api.depends('source_product_id', 'dest_product_id', 'source_quantity', 'repacking_bom_id')
    def _compute_dest_quantity(self):
        """Calculate destination quantity based on conversion ratio"""
        for order in self:
            if order.repacking_bom_id:
                ratio = order.repacking_bom_id.conversion_ratio
                order.dest_quantity = order.source_quantity * ratio
            elif order.source_product_id and order.dest_product_id:
                # Try to find matching BOM
                bom = self.env['repacking.bom'].search([
                    ('source_product_id', '=', order.source_product_id.id),
                    ('dest_product_id', '=', order.dest_product_id.id),
                    ('active', '=', True)
                ], limit=1)
                if bom:
                    order.dest_quantity = order.source_quantity * bom.conversion_ratio
                else:
                    order.dest_quantity = 0
            else:
                order.dest_quantity = 0
    
    @api.depends('repacking_bom_id')
    def _compute_conversion_ratio(self):
        """Get conversion ratio from BOM"""
        for order in self:
            if order.repacking_bom_id:
                order.conversion_ratio = order.repacking_bom_id.conversion_ratio
            else:
                order.conversion_ratio = 0
    
    ############################################################################
    # CONSTRAINTS
    ############################################################################
    
    @api.constrains('source_product_id', 'dest_product_id')
    def _check_different_products(self):
        """Ensure source and destination are different products"""
        for order in self:
            if order.source_product_id == order.dest_product_id:
                raise ValidationError(_(
                    'Source and destination products must be different.'
                ))
    
    @api.constrains('source_quantity')
    def _check_positive_quantity(self):
        """Ensure positive quantities"""
        for order in self:
            if order.source_quantity <= 0:
                raise ValidationError(_('Source quantity must be positive.'))
    
    ############################################################################
    # WORKFLOW ACTIONS
    ############################################################################
    
    def action_submit_for_approval(self):
        """Submit repacking order for approval"""
        self.ensure_one()
        if self.state != 'draft':
            raise UserError(_('Only draft orders can be submitted.'))
        
        # Validate lot availability
        available_qty = self.source_lot_id.product_qty
        if available_qty < self.source_quantity:
            raise UserError(_(
                'Insufficient quantity in source lot. Available: %s, Required: %s'
            ) % (available_qty, self.source_quantity))
        
        self.write({'state': 'pending_approval'})
        self._notify_approvers()
    
    def action_approve(self):
        """Approve repacking order"""
        self.ensure_one()
        if self.state != 'pending_approval':
            raise UserError(_('Only pending orders can be approved.'))
        
        self.write({
            'state': 'approved',
            'approved_by': self.env.user.id,
            'approved_date': fields.Date.today()
        })
        
        self.message_post(
            body=_('Repacking order approved by %s') % self.env.user.name
        )
    
    def action_reject(self):
        """Reject repacking order"""
        self.ensure_one()
        if self.state != 'pending_approval':
            raise UserError(_('Only pending orders can be rejected.'))
        
        self.write({'state': 'draft'})
        self.message_post(
            body=_('Repacking order rejected by %s') % self.env.user.name
        )
    
    def action_start_repacking(self):
        """Start repacking process"""
        self.ensure_one()
        if self.state != 'approved':
            raise UserError(_('Only approved orders can be started.'))
        
        self.write({'state': 'in_progress'})
    
    def action_complete(self):
        """Complete repacking and create stock moves"""
        self.ensure_one()
        if self.state != 'in_progress':
            raise UserError(_('Only in-progress orders can be completed.'))
        
        # Create destination lot
        dest_lot = self._create_destination_lot()
        
        # Create stock moves
        self._create_stock_moves(dest_lot)
        
        self.write({
            'state': 'done',
            'dest_lot_id': dest_lot.id,
            'completed_by': self.env.user.id,
            'completed_date': fields.Date.today()
        })
        
        self.message_post(
            body=_('Repacking completed. Destination lot: %s') % dest_lot.name
        )
    
    def action_cancel(self):
        """Cancel repacking order"""
        self.ensure_one()
        if self.state in ['done', 'cancelled']:
            raise UserError(_('Cannot cancel completed or already cancelled orders.'))
        
        self.write({'state': 'cancelled'})
        self.message_post(
            body=_('Repacking order cancelled by %s') % self.env.user.name
        )
    
    ############################################################################
    # HELPER METHODS
    ############################################################################
    
    def _create_destination_lot(self):
        """Create new lot for repacked product"""
        self.ensure_one()
        
        lot_vals = {
            'product_id': self.dest_product_id.id,
            'name': '%s-R%s' % (self.source_lot_id.name, self.id),
            'expiry_date': self.source_lot_id.expiry_date,
            'manufacturing_date': self.source_lot_id.manufacturing_date,
            'parent_lot_id': self.source_lot_id.id,
            'is_repacked': True,
            'source_repacking_id': self.id,
            'quality_status': 'approved'
        }
        
        return self.env['stock.production.lot'].create(lot_vals)
    
    def _create_stock_moves(self, dest_lot):
        """Create stock moves for repacking"""
        self.ensure_one()
        
        # Source move (negative - consumption)
        source_move = self.env['stock.move'].create({
            'name': _('Repacking Source: %s') % self.name,
            'product_id': self.source_product_id.id,
            'product_uom_qty': self.source_quantity,
            'product_uom': self.source_uom_id.id,
            'location_id': self.source_location_id.id,
            'location_dest_id': self.env.ref('stock.location_production').id,
            'repacking_order_id': self.id,
            'lot_ids': [(6, 0, [self.source_lot_id.id])]
        })
        source_move._action_confirm()
        source_move._action_done()
        
        # Destination move (positive - production)
        dest_move = self.env['stock.move'].create({
            'name': _('Repacking Output: %s') % self.name,
            'product_id': self.dest_product_id.id,
            'product_uom_qty': self.dest_quantity,
            'product_uom': self.dest_uom_id.id,
            'location_id': self.env.ref('stock.location_production').id,
            'location_dest_id': self.dest_location_id.id,
            'repacking_order_id': self.id,
            'lot_ids': [(6, 0, [dest_lot.id])]
        })
        dest_move._action_confirm()
        dest_move._action_done()
    
    def _notify_approvers(self):
        """Notify users with approval rights"""
        self.ensure_one()
        
        # Find users with approval group
        group = self.env.ref('sd_inventory_customizations.group_repacking_approval')
        approvers = group.users
        
        for approver in approvers:
            self.activity_schedule(
                'mail.mail_activity_data_todo',
                user_id=approver.id,
                summary=_('Repacking Approval Required: %s') % self.name,
                note=_('Please review and approve/reject this repacking order.')
            )


class RepackingBOM(models.Model):
    """Repacking Bill of Materials"""
    
    _name = 'repacking.bom'
    _description = 'Repacking BOM'
    
    name = fields.Char(string='BOM Name', required=True)
    
    source_product_id = fields.Many2one(
        'product.product',
        string='Source Product',
        required=True,
        domain=[('type', '=', 'product')]
    )
    
    dest_product_id = fields.Many2one(
        'product.product',
        string='Destination Product',
        required=True,
        domain=[('type', '=', 'product')]
    )
    
    conversion_ratio = fields.Float(
        string='Conversion Ratio',
        required=True,
        help='Output quantity per 1 unit of input (e.g., 6 means 1:6)',
        default=1.0
    )
    
    active = fields.Boolean(default=True)
    
    _sql_constraints = [
        ('unique_repacking_bom', 
         'unique(source_product_id, dest_product_id)', 
         'Repacking BOM already exists for this product combination!')
    ]
```

### 3.4 Model: stock.reorder.rule.extension (Reorder Notifications)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# Model: stock.reorder.rule.extension
# Description: Extended reorder rules with notification features
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
# Date: February 2026
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError, UserError
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class StockReorderRuleExtension(models.Model):
    """
    Reorder Rule Extension for Smart Distribution
    
    Extends standard stock.warehouse.orderpoint with:
    - Notification settings
    - Auto-requisition creation
    - Alert history tracking
    - Multi-level alert thresholds
    """
    
    _inherit = 'stock.warehouse.orderpoint'
    
    ############################################################################
    # EXTENDED FIELDS
    ############################################################################
    
    # Notification Settings
    notify_purchase_manager = fields.Boolean(
        string='Notify Purchase Manager',
        default=True,
        help='Send notification to purchase manager when triggered'
    )
    
    notify_warehouse_manager = fields.Boolean(
        string='Notify Warehouse Manager',
        default=True,
        help='Send notification to warehouse manager when triggered'
    )
    
    auto_create_requisition = fields.Boolean(
        string='Auto-Create Purchase Requisition',
        default=False,
        help='Automatically create purchase requisition when triggered'
    )
    
    # Alert History
    alert_count = fields.Integer(
        string='Alert Count',
        compute='_compute_alert_stats',
        help='Number of times reorder point was triggered'
    )
    
    last_alert_date = fields.Date(
        string='Last Alert Date',
        help='Date of last reorder alert'
    )
    
    is_low_stock = fields.Boolean(
        string='Low Stock',
        compute='_compute_stock_status',
        help='True if current stock is below minimum'
    )
    
    is_critical = fields.Boolean(
        string='Critical Stock',
        compute='_compute_stock_status',
        help='True if current stock is at or below zero'
    )
    
    current_stock = fields.Float(
        string='Current Stock',
        compute='_compute_stock_status',
        help='Current quantity on hand'
    )
    
    virtual_stock = fields.Float(
        string='Virtual Stock',
        compute='_compute_stock_status',
        help='Current quantity available (on hand - outgoing)'
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('product_id', 'location_id')
    def _compute_stock_status(self):
        """Compute current stock status"""
        for rule in self:
            if rule.product_id and rule.location_id:
                # Get quantities
                qty_available = rule.product_id.with_context(
                    location=rule.location_id.id
                ).qty_available
                
                virtual_available = rule.product_id.with_context(
                    location=rule.location_id.id
                ).virtual_available
                
                rule.current_stock = qty_available
                rule.virtual_stock = virtual_available
                rule.is_low_stock = qty_available < rule.product_min_qty
                rule.is_critical = qty_available <= 0
            else:
                rule.current_stock = 0
                rule.virtual_stock = 0
                rule.is_low_stock = False
                rule.is_critical = False
    
    @api.depends('product_id', 'location_id')
    def _compute_alert_stats(self):
        """Compute alert statistics"""
        for rule in self:
            alert_count = self.env['stock.reorder.alert'].search_count([
                ('orderpoint_id', '=', rule.id)
            ])
            rule.alert_count = alert_count
    
    ############################################################################
    # CRON JOB: CHECK REORDER POINTS
    ############################################################################
    
    @api.model
    def _cron_check_reorder_points(self):
        """Check all reorder points and generate alerts"""
        _logger.info('Starting reorder point check...')
        
        orderpoints = self.search([
            ('active', '=', True)
        ])
        
        triggered_count = 0
        for orderpoint in orderpoints:
            try:
                if orderpoint._check_trigger_condition():
                    orderpoint._trigger_reorder_alert()
                    triggered_count += 1
            except Exception as e:
                _logger.error('Error checking reorder point %s: %s', 
                             orderpoint.name, str(e))
        
        _logger.info('Reorder point check completed. Triggered: %s', triggered_count)
        return triggered_count
    
    def _check_trigger_condition(self):
        """Check if reorder point should be triggered"""
        self.ensure_one()
        
        # Get current quantity
        qty_available = self.product_id.with_context(
            location=self.location_id.id
        ).qty_available
        
        # Check if below minimum
        return qty_available < self.product_min_qty
    
    def _trigger_reorder_alert(self):
        """Generate reorder alert and notifications"""
        self.ensure_one()
        
        # Create alert record
        alert = self.env['stock.reorder.alert'].create({
            'orderpoint_id': self.id,
            'product_id': self.product_id.id,
            'warehouse_id': self.warehouse_id.id,
            'location_id': self.location_id.id,
            'minimum_qty': self.product_min_qty,
            'maximum_qty': self.product_max_qty,
            'current_qty': self.current_stock,
            'suggested_qty': self.product_max_qty - self.current_stock,
            'alert_type': 'critical' if self.is_critical else 'warning'
        })
        
        # Send notifications
        self._send_reorder_notifications(alert)
        
        # Auto-create requisition if enabled
        if self.auto_create_requisition:
            self._auto_create_requisition(alert)
        
        # Update last alert date
        self.write({'last_alert_date': fields.Date.today()})
    
    def _send_reorder_notifications(self, alert):
        """Send reorder notification to relevant users"""
        self.ensure_one()
        
        # Determine recipients
        recipients = []
        
        if self.notify_purchase_manager:
            purchase_mgr = self.env.ref('purchase.group_purchase_manager').users
            recipients.extend(purchase_mgr.ids)
        
        if self.notify_warehouse_manager:
            warehouse_mgr = self.warehouse_id.warehouse_manager_id
            if warehouse_mgr and warehouse_mgr.user_id:
                recipients.append(warehouse_mgr.user_id.id)
        
        # Send to each recipient
        for user_id in set(recipients):
            self.env['mail.activity'].create({
                'activity_type_id': self.env.ref('mail.mail_activity_data_warning').id,
                'res_model_id': self.env.ref('stock.model_stock_warehouse_orderpoint').id,
                'res_id': self.id,
                'user_id': user_id,
                'summary': _('Low Stock Alert: %s') % self.product_id.name,
                'note': _('Current stock (%s) is below minimum level (%s) for %s at %s. '
                         'Suggested reorder quantity: %s') % (
                    alert.current_qty,
                    alert.minimum_qty,
                    self.product_id.name,
                    self.location_id.name,
                    alert.suggested_qty
                )
            })
        
        # Send email notification
        template = self.env.ref('sd_inventory_customizations.email_template_reorder_alert')
        if template:
            template.send_mail(alert.id, force_send=True)
    
    def _auto_create_requisition(self, alert):
        """Automatically create purchase requisition"""
        self.ensure_one()
        
        requisition = self.env['purchase.requisition'].create({
            'name': _('Auto-Generated from Reorder: %s') % self.product_id.name,
            'ordering_date': fields.Date.today(),
            'line_ids': [(0, 0, {
                'product_id': self.product_id.id,
                'product_qty': alert.suggested_qty,
                'product_uom_id': self.product_uom.id
            })]
        })
        
        alert.write({'auto_requisition_id': requisition.id})
        
        self.message_post(
            body=_('Auto-generated purchase requisition: %s') % requisition.name
        )


class StockReorderAlert(models.Model):
    """Reorder Alert History"""
    
    _name = 'stock.reorder.alert'
    _description = 'Reorder Alert'
    _order = 'create_date desc'
    
    name = fields.Char(
        string='Alert Reference',
        default=lambda self: self.env['ir.sequence'].next_by_code('stock.reorder.alert') or _('New')
    )
    
    orderpoint_id = fields.Many2one(
        'stock.warehouse.orderpoint',
        string='Reorder Rule',
        required=True,
        ondelete='cascade'
    )
    
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True
    )
    
    warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Warehouse'
    )
    
    location_id = fields.Many2one(
        'stock.location',
        string='Location'
    )
    
    minimum_qty = fields.Float(string='Minimum Quantity')
    maximum_qty = fields.Float(string='Maximum Quantity')
    current_qty = fields.Float(string='Current Quantity')
    suggested_qty = fields.Float(string='Suggested Quantity')
    
    alert_type = fields.Selection([
        ('info', 'Info'),
        ('warning', 'Warning'),
        ('critical', 'Critical')
    ], string='Alert Type', default='warning')
    
    auto_requisition_id = fields.Many2one(
        'purchase.requisition',
        string='Auto-Generated Requisition'
    )
    
    state = fields.Selection([
        ('open', 'Open'),
        ('acknowledged', 'Acknowledged'),
        ('resolved', 'Resolved')
    ], string='Status', default='open')
    
    acknowledged_by = fields.Many2one('res.users', string='Acknowledged By')
    acknowledged_date = fields.Date(string='Acknowledged Date')
    
    def action_acknowledge(self):
        """Acknowledge the alert"""
        self.write({
            'state': 'acknowledged',
            'acknowledged_by': self.env.user.id,
            'acknowledged_date': fields.Date.today()
        })
    
    def action_resolve(self):
        """Mark alert as resolved"""
        self.write({'state': 'resolved'})
```

### 3.5 Model: stock.picking.extension (FEFO Picking Integration)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# Model: stock.picking.extension
# Description: Extended picking with FEFO lot allocation
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
# Date: February 2026
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)


class StockPickingExtension(models.Model):
    """
    Stock Picking Extension for FEFO Support
    
    Extends stock.picking with:
    - FEFO lot auto-allocation
    - Pick list generation
    - Expiry validation
    """
    
    _inherit = 'stock.picking'
    
    ############################################################################
    # EXTENDED FIELDS
    ############################################################################
    
    fefo_enforced = fields.Boolean(
        string='FEFO Enforced',
        default=True,
        help='Whether FEFO picking is enforced for this delivery'
    )
    
    pick_list_generated = fields.Boolean(
        string='Pick List Generated',
        default=False,
        help='True if pick list has been generated'
    )
    
    pick_list_date = fields.Date(
        string='Pick List Date',
        help='Date when pick list was generated'
    )
    
    has_expired_lots = fields.Boolean(
        string='Has Expired Lots',
        compute='_compute_expiry_status',
        help='True if any allocated lot is expired'
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('move_line_ids', 'move_line_ids.lot_id')
    def _compute_expiry_status(self):
        """Check for expired lots in picking"""
        for picking in self:
            expired = any(
                ml.lot_id and ml.lot_id.is_expired 
                for ml in picking.move_line_ids
            )
            picking.has_expired_lots = expired
    
    ############################################################################
    # FEFO ALLOCATION METHODS
    ############################################################################
    
    def action_assign_lots_fefo(self):
        """Auto-assign lots using FEFO algorithm"""
        self.ensure_one()
        
        if not self.fefo_enforced:
            _logger.info('FEFO not enforced for picking %s', self.name)
            return
        
        if self.state not in ['confirmed', 'assigned']:
            raise UserError(_('Picking must be in Confirmed or Assigned state.'))
        
        warehouse = self.location_id.warehouse_id
        
        for move in self.move_ids_without_package:
            if move.product_id.tracking == 'lot':
                self._allocate_lots_fefo(move, warehouse)
        
        self.write({
            'pick_list_generated': True,
            'pick_list_date': fields.Date.today()
        })
        
        self.message_post(body=_('Lots allocated using FEFO algorithm'))
    
    def _allocate_lots_fefo(self, move, warehouse):
        """Allocate lots for a move using FEFO"""
        # Clear existing allocations
        move.move_line_ids.unlink()
        
        # Get required quantity
        required_qty = move.product_uom_qty
        
        # Get FEFO lots
        lot_model = self.env['stock.production.lot']
        fefo_lots = lot_model.get_fefo_lots(
            move.product_id,
            warehouse,
            required_qty
        )
        
        if not fefo_lots:
            raise UserError(_(
                'No available lots found for product %s. '
                'Please check stock availability and expiry dates.'
            ) % move.product_id.name)
        
        # Create move lines for each lot
        for lot, qty, expiry_date in fefo_lots:
            self.env['stock.move.line'].create({
                'move_id': move.id,
                'product_id': move.product_id.id,
                'product_uom_id': move.product_uom.id,
                'lot_id': lot.id,
                'quantity': qty,
                'quantity_product_uom': qty,
                'location_id': move.location_id.id,
                'location_dest_id': move.location_dest_id.id,
                'state': move.state
            })
        
        # Validate total allocated
        total_allocated = sum(qty for _, qty, _ in fefo_lots)
        if total_allocated < required_qty:
            raise UserError(_(
                'Insufficient stock for product %s. Required: %s, Available: %s'
            ) % (move.product_id.name, required_qty, total_allocated))
    
    def generate_pick_list(self):
        """Generate pick list report"""
        self.ensure_one()
        
        # Ensure lots are allocated
        if not self.pick_list_generated:
            self.action_assign_lots_fefo()
        
        # Return report action
        return self.env.ref('sd_inventory_customizations.action_report_pick_list').report_action(self)
    
    ############################################################################
    # VALIDATION METHODS
    ############################################################################
    
    def button_validate(self):
        """Override validate to check expiry"""
        for picking in self:
            if picking.has_expired_lots:
                raise UserError(_(
                    'Cannot validate picking with expired lots. '
                    'Please reassign lots using FEFO.'
                ))
        
        return super(StockPickingExtension, self).button_validate()


class StockMoveExtension(models.Model):
    """Stock Move Extension"""
    
    _inherit = 'stock.move'
    
    repacking_order_id = fields.Many2one(
        'stock.repacking.order',
        string='Repacking Order',
        readonly=True,
        help='Linked repacking order'
    )


class StockMoveLineExtension(models.Model):
    """Stock Move Line Extension"""
    
    _inherit = 'stock.move.line'
    
    expiry_date = fields.Date(
        string='Expiry Date',
        related='lot_id.expiry_date',
        store=True,
        readonly=True
    )
    
    days_to_expiry = fields.Integer(
        string='Days to Expiry',
        related='lot_id.days_to_expiry',
        store=True,
        readonly=True
    )
```

### 3.6 Model: stock.warehouse.transfer (Inter-Warehouse Transfer)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# Model: stock.warehouse.transfer
# Description: Inter-warehouse transfer management
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
# Date: February 2026
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)


class StockWarehouseTransfer(models.Model):
    """
    Inter-Warehouse Transfer Model
    
    Manages stock transfers between warehouses with:
    - In-transit tracking
    - Approval workflow
    - Automatic stock movements
    """
    
    _name = 'stock.warehouse.transfer'
    _description = 'Warehouse Transfer'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    ############################################################################
    # CONSTANTS
    ############################################################################
    
    STATE_SELECTION = [
        ('draft', 'Draft'),
        ('requested', 'Requested'),
        ('approved', 'Approved'),
        ('dispatched', 'Dispatched'),
        ('in_transit', 'In Transit'),
        ('received', 'Received'),
        ('cancelled', 'Cancelled')
    ]
    
    ############################################################################
    # BASIC FIELDS
    ############################################################################
    
    name = fields.Char(
        string='Transfer Reference',
        required=True,
        copy=False,
        default=lambda self: _('New')
    )
    
    state = fields.Selection(
        STATE_SELECTION,
        string='Status',
        default='draft',
        tracking=True,
        index=True
    )
    
    ############################################################################
    # WAREHOUSE FIELDS
    ############################################################################
    
    source_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Source Warehouse',
        required=True
    )
    
    source_location_id = fields.Many2one(
        'stock.location',
        string='Source Location',
        required=True,
        domain="[('warehouse_id', '=', source_warehouse_id), ('usage', '=', 'internal')]"
    )
    
    dest_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Destination Warehouse',
        required=True
    )
    
    dest_location_id = fields.Many2one(
        'stock.location',
        string='Destination Location',
        required=True,
        domain="[('warehouse_id', '=', dest_warehouse_id), ('usage', '=', 'internal')]"
    )
    
    ############################################################################
    # TRANSFER DETAILS
    ############################################################################
    
    transfer_date = fields.Date(
        string='Transfer Date',
        default=fields.Date.today,
        required=True
    )
    
    expected_arrival = fields.Date(
        string='Expected Arrival',
        compute='_compute_expected_arrival',
        store=True
    )
    
    actual_arrival = fields.Date(
        string='Actual Arrival',
        readonly=True
    )
    
    line_ids = fields.One2many(
        'stock.warehouse.transfer.line',
        'transfer_id',
        string='Transfer Lines',
        copy=True
    )
    
    total_items = fields.Integer(
        string='Total Items',
        compute='_compute_totals',
        store=True
    )
    
    total_quantity = fields.Float(
        string='Total Quantity',
        compute='_compute_totals',
        store=True
    )
    
    ############################################################################
    # TRACKING FIELDS
    ############################################################################
    
    requested_by = fields.Many2one(
        'res.users',
        string='Requested By',
        default=lambda self: self.env.user,
        readonly=True
    )
    
    approved_by = fields.Many2one(
        'res.users',
        string='Approved By',
        readonly=True
    )
    
    approved_date = fields.Date(
        string='Approval Date',
        readonly=True
    )
    
    dispatch_by = fields.Many2one(
        'res.users',
        string='Dispatched By',
        readonly=True
    )
    
    received_by = fields.Many2one(
        'res.users',
        string='Received By',
        readonly=True
    )
    
    notes = fields.Text(string='Notes')
    
    picking_ids = fields.One2many(
        'stock.picking',
        'warehouse_transfer_id',
        string='Stock Pickings',
        readonly=True
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.model_create_multi
    def create(self, vals_list):
        """Generate sequence on create"""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('stock.warehouse.transfer') or _('New')
        return super(StockWarehouseTransfer, self).create(vals_list)
    
    @api.depends('transfer_date')
    def _compute_expected_arrival(self):
        """Calculate expected arrival date"""
        for transfer in self:
            if transfer.transfer_date:
                transfer.expected_arrival = transfer.transfer_date + timedelta(days=2)
    
    @api.depends('line_ids', 'line_ids.quantity')
    def _compute_totals(self):
        """Compute total items and quantity"""
        for transfer in self:
            transfer.total_items = len(transfer.line_ids)
            transfer.total_quantity = sum(line.quantity for line in transfer.line_ids)
    
    ############################################################################
    # CONSTRAINTS
    ############################################################################
    
    @api.constrains('source_warehouse_id', 'dest_warehouse_id')
    def _check_different_warehouses(self):
        """Ensure source and destination are different"""
        for transfer in self:
            if transfer.source_warehouse_id == transfer.dest_warehouse_id:
                raise ValidationError(_(
                    'Source and destination warehouses must be different.'
                ))
    
    ############################################################################
    # WORKFLOW ACTIONS
    ############################################################################
    
    def action_request(self):
        """Submit transfer request"""
        self.ensure_one()
        if self.state != 'draft':
            raise UserError(_('Only draft transfers can be requested.'))
        
        self.write({'state': 'requested'})
        self._notify_for_approval()
    
    def action_approve(self):
        """Approve transfer request"""
        self.ensure_one()
        if self.state != 'requested':
            raise UserError(_('Only requested transfers can be approved.'))
        
        self.write({
            'state': 'approved',
            'approved_by': self.env.user.id,
            'approved_date': fields.Date.today()
        })
    
    def action_reject(self):
        """Reject transfer request"""
        self.ensure_one()
        if self.state != 'requested':
            raise UserError(_('Only requested transfers can be rejected.'))
        
        self.write({'state': 'draft'})
    
    def action_dispatch(self):
        """Dispatch transfer"""
        self.ensure_one()
        if self.state != 'approved':
            raise UserError(_('Only approved transfers can be dispatched.'))
        
        # Create dispatch picking
        self._create_dispatch_picking()
        
        self.write({
            'state': 'dispatched',
            'dispatch_by': self.env.user.id
        })
    
    def action_in_transit(self):
        """Mark as in transit"""
        self.ensure_one()
        if self.state != 'dispatched':
            raise UserError(_('Only dispatched transfers can be marked in transit.'))
        
        self.write({'state': 'in_transit'})
    
    def action_receive(self):
        """Receive transfer"""
        self.ensure_one()
        if self.state not in ['dispatched', 'in_transit']:
            raise UserError(_('Only dispatched/in-transit transfers can be received.'))
        
        # Create receipt picking
        self._create_receipt_picking()
        
        self.write({
            'state': 'received',
            'received_by': self.env.user.id,
            'actual_arrival': fields.Date.today()
        })
    
    def action_cancel(self):
        """Cancel transfer"""
        self.ensure_one()
        if self.state in ['received', 'cancelled']:
            raise UserError(_('Cannot cancel received or already cancelled transfers.'))
        
        self.write({'state': 'cancelled'})
    
    ############################################################################
    # HELPER METHODS
    ############################################################################
    
    def _create_dispatch_picking(self):
        """Create picking for dispatch from source"""
        self.ensure_one()
        
        picking_type = self.env['stock.picking.type'].search([
            ('warehouse_id', '=', self.source_warehouse_id.id),
            ('code', '=', 'internal')
        ], limit=1)
        
        picking = self.env['stock.picking'].create({
            'picking_type_id': picking_type.id,
            'location_id': self.source_location_id.id,
            'location_dest_id': self.env.ref('stock.stock_location_inter_wh').id,
            'warehouse_transfer_id': self.id,
            'origin': self.name,
            'move_ids_without_package': [(0, 0, {
                'product_id': line.product_id.id,
                'product_uom_qty': line.quantity,
                'product_uom': line.product_uom_id.id,
                'name': line.product_id.name,
                'lot_ids': [(6, 0, [line.lot_id.id])] if line.lot_id else False
            }) for line in self.line_ids]
        })
        
        picking.action_confirm()
        picking.action_assign()
    
    def _create_receipt_picking(self):
        """Create picking for receipt at destination"""
        self.ensure_one()
        
        picking_type = self.env['stock.picking.type'].search([
            ('warehouse_id', '=', self.dest_warehouse_id.id),
            ('code', '=', 'internal')
        ], limit=1)
        
        picking = self.env['stock.picking'].create({
            'picking_type_id': picking_type.id,
            'location_id': self.env.ref('stock.stock_location_inter_wh').id,
            'location_dest_id': self.dest_location_id.id,
            'warehouse_transfer_id': self.id,
            'origin': self.name,
            'move_ids_without_package': [(0, 0, {
                'product_id': line.product_id.id,
                'product_uom_qty': line.quantity,
                'product_uom': line.product_uom_id.id,
                'name': line.product_id.name
            }) for line in self.line_ids]
        })
        
        picking.action_confirm()
        picking.action_assign()
    
    def _notify_for_approval(self):
        """Notify warehouse managers for approval"""
        self.ensure_one()
        
        # Notify source warehouse manager
        if self.source_warehouse_id.warehouse_manager_id:
            manager = self.source_warehouse_id.warehouse_manager_id
            if manager.user_id:
                self.activity_schedule(
                    'mail.mail_activity_data_todo',
                    user_id=manager.user_id.id,
                    summary=_('Transfer Approval Required: %s') % self.name,
                    note=_('Please review and approve the warehouse transfer request.')
                )


class StockWarehouseTransferLine(models.Model):
    """Warehouse Transfer Line"""
    
    _name = 'stock.warehouse.transfer.line'
    _description = 'Warehouse Transfer Line'
    
    transfer_id = fields.Many2one(
        'stock.warehouse.transfer',
        string='Transfer',
        required=True,
        ondelete='cascade'
    )
    
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        domain=[('type', '=', 'product')]
    )
    
    lot_id = fields.Many2one(
        'stock.production.lot',
        string='Lot/Serial',
        domain="[('product_id', '=', product_id), ('product_qty', '>', 0)]"
    )
    
    quantity = fields.Float(string='Quantity', required=True, default=1.0)
    
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='UOM',
        related='product_id.uom_id',
        store=True
    )
    
    expiry_date = fields.Date(
        string='Expiry Date',
        related='lot_id.expiry_date',
        store=True,
        readonly=True
    )
    
    notes = fields.Char(string='Notes')


class StockPickingTransferExtension(models.Model):
    """Link pickings to warehouse transfers"""
    
    _inherit = 'stock.picking'
    
    warehouse_transfer_id = fields.Many2one(
        'stock.warehouse.transfer',
        string='Warehouse Transfer',
        readonly=True,
        help='Linked warehouse transfer'
    )
```



## 4. VIEWS AND USER INTERFACE (COMPLETE XML)

### 4.1 Views: Warehouse Extension

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/warehouse_views.xml
    Description: Extended warehouse views
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Extended Warehouse Form View -->
        <record id="view_warehouse_form_extension" model="ir.ui.view">
            <field name="name">stock.warehouse.form.extension</field>
            <field name="model">stock.warehouse</field>
            <field name="inherit_id" ref="stock.view_warehouse"/>
            <field name="arch" type="xml">
                <field name="code" position="after">
                    <field name="warehouse_code"/>
                    <field name="warehouse_type"/>
                    <field name="is_main_warehouse"/>
                    <field name="allows_manufacturing"/>
                </field>
                <field name="partner_id" position="after">
                    <field name="warehouse_manager_id"/>
                    <field name="warehouse_capacity"/>
                </field>
            </field>
        </record>

        <!-- Extended Warehouse Tree View -->
        <record id="view_warehouse_tree_extension" model="ir.ui.view">
            <field name="name">stock.warehouse.tree.extension</field>
            <field name="model">stock.warehouse</field>
            <field name="inherit_id" ref="stock.view_warehouse_tree"/>
            <field name="arch" type="xml">
                <field name="code" position="after">
                    <field name="warehouse_code"/>
                    <field name="warehouse_type"/>
                    <field name="is_main_warehouse"/>
                    <field name="warehouse_manager_id"/>
                    <field name="active" invisible="1"/>
                </field>
            </field>
        </record>

        <!-- Warehouse Search View -->
        <record id="view_warehouse_search_extension" model="ir.ui.view">
            <field name="name">stock.warehouse.search.extension</field>
            <field name="model">stock.warehouse</field>
            <field name="arch" type="xml">
                <search>
                    <field name="name"/>
                    <field name="warehouse_code"/>
                    <field name="warehouse_manager_id"/>
                    <filter name="main_warehouse" string="Main Warehouses" 
                            domain="[('is_main_warehouse', '=', True)]"/>
                    <filter name="manufacturing" string="Manufacturing Enabled" 
                            domain="[('allows_manufacturing', '=', True)]"/>
                    <group expand="0" string="Group By">
                        <filter name="warehouse_type" string="Type" 
                                context="{'group_by': 'warehouse_type'}"/>
                        <filter name="manager" string="Manager" 
                                context="{'group_by': 'warehouse_manager_id'}"/>
                    </group>
                </search>
            </field>
        </record>
    </data>
</odoo>
```

### 4.2 Views: Production Lot Extension

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/lot_views.xml
    Description: Extended lot/batch views with expiry management
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Extended Lot Form View -->
        <record id="view_production_lot_form_extension" model="ir.ui.view">
            <field name="name">stock.production.lot.form.extension</field>
            <field name="model">stock.production.lot</field>
            <field name="inherit_id" ref="stock.view_production_lot_form"/>
            <field name="arch" type="xml">
                <field name="product_id" position="after">
                    <field name="expiry_date" 
                           decoration-danger="is_expired" 
                           decoration-warning="is_near_expiry and not is_expired"/>
                    <field name="manufacturing_date"/>
                    <field name="days_to_expiry" 
                           decoration-danger="days_to_expiry &lt; 0"
                           decoration-warning="days_to_expiry &lt;= 30 and days_to_expiry &gt;= 0"
                           decoration-info="days_to_expiry &lt;= 90 and days_to_expiry &gt; 30"/>
                    <field name="expiry_alert_level" widget="badge"
                           decoration-danger="expiry_alert_level == 'expired' or expiry_alert_level == 'critical'"
                           decoration-warning="expiry_alert_level == 'high' or expiry_alert_level == 'medium'"
                           decoration-info="expiry_alert_level == 'low' or expiry_alert_level == 'info'"
                           decoration-success="expiry_alert_level == 'none'"/>
                </field>
                <field name="ref" position="after">
                    <field name="supplier_lot_number"/>
                    <field name="grn_reference"/>
                </field>
                <xpath expr="//sheet" position="inside">
                    <notebook>
                        <page string="Traceability">
                            <group>
                                <group string="Source">
                                    <field name="source_purchase_order_id"/>
                                    <field name="source_manufacturing_order_id"/>
                                    <field name="create_date" string="Created On"/>
                                </group>
                                <group string="Repacking">
                                    <field name="is_repacked"/>
                                    <field name="source_repacking_id" 
                                           attrs="{'invisible': [('is_repacked', '=', False)]}"/>
                                    <field name="parent_lot_id"/>
                                </group>
                            </group>
                        </page>
                        <page string="Quality">
                            <group>
                                <field name="quality_status" widget="radio"/>
                                <field name="is_available_for_picking"/>
                                <field name="is_expired"/>
                            </group>
                        </page>
                    </notebook>
                </xpath>
            </field>
        </record>

        <!-- Extended Lot Tree View -->
        <record id="view_production_lot_tree_extension" model="ir.ui.view">
            <field name="name">stock.production.lot.tree.extension</field>
            <field name="model">stock.production.lot</field>
            <field name="inherit_id" ref="stock.view_production_lot_tree"/>
            <field name="arch" type="xml">
                <field name="product_qty" position="after">
                    <field name="expiry_date" 
                           optional="show"
                           decoration-danger="is_expired"
                           decoration-warning="is_near_expiry and not is_expired"/>
                    <field name="days_to_expiry" 
                           optional="show"
                           decoration-danger="days_to_expiry &lt; 0"
                           decoration-warning="days_to_expiry &lt;= 30"/>
                    <field name="quality_status" optional="show" widget="badge"
                           decoration-success="quality_status == 'approved'"
                           decoration-danger="quality_status == 'rejected'"
                           decoration-warning="quality_status == 'quarantine'"/>
                    <field name="is_available_for_picking" optional="hide"/>
                </field>
            </field>
        </record>

        <!-- Lot Search View -->
        <record id="view_production_lot_search_extension" model="ir.ui.view">
            <field name="name">stock.production.lot.search.extension</field>
            <field name="model">stock.production.lot</field>
            <field name="inherit_id" ref="stock.search_product_lot_filter"/>
            <field name="arch" type="xml">
                <field name="product_id" position="after">
                    <field name="expiry_date"/>
                    <field name="supplier_lot_number"/>
                    <field name="grn_reference"/>
                </field>
                <filter name="group_by_product" position="after">
                    <filter name="expiry_30_days" string="Expiring in 30 Days"
                            domain="[('days_to_expiry', '&lt;=', 30), ('days_to_expiry', '&gt;=', 0)]"/>
                    <filter name="expiry_90_days" string="Expiring in 90 Days"
                            domain="[('days_to_expiry', '&lt;=', 90), ('days_to_expiry', '&gt;=', 0)]"/>
                    <filter name="expired" string="Expired"
                            domain="[('is_expired', '=', True)]"/>
                    <filter name="available" string="Available for Picking"
                            domain="[('is_available_for_picking', '=', True)]"/>
                    <filter name="repacked" string="Repacked Lots"
                            domain="[('is_repacked', '=', True)]"/>
                    <separator/>
                    <filter name="quality_quarantine" string="Quarantine"
                            domain="[('quality_status', '=', 'quarantine')]"/>
                    <filter name="quality_approved" string="Approved"
                            domain="[('quality_status', '=', 'approved')]"/>
                    <filter name="quality_rejected" string="Rejected"
                            domain="[('quality_status', '=', 'rejected')]"/>
                </filter>
            </field>
        </record>

        <!-- Lot Kanban View for Dashboard -->
        <record id="view_production_lot_kanban" model="ir.ui.view">
            <field name="name">stock.production.lot.kanban</field>
            <field name="model">stock.production.lot</field>
            <field name="arch" type="xml">
                <kanban class="o_kanban_mobile">
                    <field name="name"/>
                    <field name="product_id"/>
                    <field name="product_qty"/>
                    <field name="expiry_date"/>
                    <field name="days_to_expiry"/>
                    <field name="expiry_alert_level"/>
                    <field name="quality_status"/>
                    <templates>
                        <t t-name="kanban-box">
                            <div t-attf-class="oe_kanban_card oe_kanban_global_click">
                                <div class="o_kanban_record_top">
                                    <div class="o_kanban_record_headings">
                                        <strong class="o_kanban_record_title">
                                            <span t-esc="record.product_id.value"/>
                                        </strong>
                                    </div>
                                    <span class="badge badge-pill" 
                                          t-attf-class="badge-{{ record.expiry_alert_level.raw_value == 'expired' ? 'danger' : 
                                                           record.expiry_alert_level.raw_value == 'critical' ? 'danger' :
                                                           record.expiry_alert_level.raw_value == 'high' ? 'warning' :
                                                           record.expiry_alert_level.raw_value == 'medium' ? 'warning' : 'success' }}"
                                          t-esc="record.expiry_alert_level.value"/>
                                </div>
                                <div class="o_kanban_record_body">
                                    <div>Lot: <t t-esc="record.name.value"/></div>
                                    <div>Qty: <t t-esc="record.product_qty.value"/></div>
                                    <div>Expiry: <t t-esc="record.expiry_date.value"/></div>
                                    <div>Days Left: <t t-esc="record.days_to_expiry.value"/></div>
                                </div>
                            </div>
                        </t>
                    </templates>
                </kanban>
            </field>
        </record>
    </data>
</odoo>
```

### 4.3 Views: Repacking Order

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/repacking_views.xml
    Description: Repacking order views
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Repacking Order Form View -->
        <record id="view_repacking_order_form" model="ir.ui.view">
            <field name="name">stock.repacking.order.form</field>
            <field name="model">stock.repacking.order</field>
            <field name="arch" type="xml">
                <form string="Repacking Order">
                    <header>
                        <button name="action_submit_for_approval" string="Submit for Approval" 
                                type="object" class="oe_highlight"
                                states="draft"/>
                        <button name="action_approve" string="Approve" 
                                type="object" class="oe_highlight"
                                states="pending_approval"
                                groups="sd_inventory_customizations.group_repacking_approval"/>
                        <button name="action_reject" string="Reject" 
                                type="object"
                                states="pending_approval"/>
                        <button name="action_start_repacking" string="Start Repacking" 
                                type="object" class="oe_highlight"
                                states="approved"/>
                        <button name="action_complete" string="Complete" 
                                type="object" class="oe_highlight"
                                states="in_progress"/>
                        <button name="action_cancel" string="Cancel" 
                                type="object"
                                states="draft,pending_approval,approved,in_progress"/>
                        <field name="state" widget="statusbar" 
                               statusbar_visible="draft,pending_approval,approved,in_progress,done"/>
                    </header>
                    <sheet>
                        <div class="oe_title">
                            <h1>
                                <field name="name" readonly="1"/>
                            </h1>
                        </div>
                        <group>
                            <group string="Source">
                                <field name="source_product_id" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                        <field name="default_code"/>
                                    </tree>
                                </field>
                                <field name="source_lot_id" 
                                       domain="[('product_id', '=', source_product_id), ('product_qty', '>', 0)]"
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                        <field name="expiry_date"/>
                                        <field name="product_qty"/>
                                    </tree>
                                </field>
                                <field name="source_location_id" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="complete_name"/>
                                    </tree>
                                </field>
                                <field name="source_quantity" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                    </tree>
                                </field>
                                <field name="source_uom_id"/>
                            </group>
                            <group string="Destination">
                                <field name="dest_product_id" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                        <field name="default_code"/>
                                    </tree>
                                </field>
                                <field name="dest_lot_id" readonly="1"/>
                                <field name="dest_location_id" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="complete_name"/>
                                    </tree>
                                </field>
                                <field name="dest_quantity" readonly="1"/>
                                <field name="dest_uom_id"/>
                            </group>
                        </group>
                        <group>
                            <group>
                                <field name="repacking_bom_id" 
                                       domain="[('source_product_id', '=', source_product_id), ('dest_product_id', '=', dest_product_id)]"
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                        <field name="conversion_ratio"/>
                                    </tree>
                                </field>
                                <field name="conversion_ratio" readonly="1"/>
                            </group>
                        </group>
                        <notebook>
                            <page string="Tracking">
                                <group>
                                    <group>
                                        <field name="requested_by"/>
                                        <field name="requested_date"/>
                                        <field name="approved_by"/>
                                        <field name="approved_date"/>
                                    </group>
                                    <group>
                                        <field name="completed_by"/>
                                        <field name="completed_date"/>
                                    </group>
                                </group>
                                <field name="notes"/>
                            </page>
                            <page string="Stock Moves">
                                <field name="move_ids" readonly="1">
                                    <tree>
                                        <field name="name"/>
                                        <field name="product_id"/>
                                        <field name="product_uom_qty"/>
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

        <!-- Repacking Order Tree View -->
        <record id="view_repacking_order_tree" model="ir.ui.view">
            <field name="name">stock.repacking.order.tree</field>
            <field name="model">stock.repacking.order</field>
            <field name="arch" type="xml">
                <tree string="Repacking Orders" decoration-muted="state == 'cancelled'" 
                      decoration-success="state == 'done'" 
                      decoration-info="state == 'draft'"
                      decoration-warning="state in ('pending_approval', 'in_progress')">
                    <field name="name"/>
                    <field name="source_product_id"/>
                    <field name="source_quantity"/>
                    <field name="dest_product_id"/>
                    <field name="dest_quantity"/>
                    <field name="requested_date"/>
                    <field name="requested_by"/>
                    <field name="state" widget="badge"
                           decoration-success="state == 'done'"
                           decoration-info="state == 'draft'"
                           decoration-warning="state == 'pending_approval'"
                           decoration-primary="state in ('approved', 'in_progress')"
                           decoration-muted="state == 'cancelled'"/>
                </tree>
            </field>
        </record>

        <!-- Repacking Order Search View -->
        <record id="view_repacking_order_search" model="ir.ui.view">
            <field name="name">stock.repacking.order.search</field>
            <field name="model">stock.repacking.order</field>
            <field name="arch" type="xml">
                <search>
                    <field name="name"/>
                    <field name="source_product_id"/>
                    <field name="dest_product_id"/>
                    <field name="requested_by"/>
                    <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                    <filter name="pending" string="Pending Approval" domain="[('state', '=', 'pending_approval')]"/>
                    <filter name="approved" string="Approved" domain="[('state', '=', 'approved')]"/>
                    <filter name="in_progress" string="In Progress" domain="[('state', '=', 'in_progress')]"/>
                    <filter name="done" string="Done" domain="[('state', '=', 'done')]"/>
                    <filter name="my_requests" string="My Requests" domain="[('requested_by', '=', uid)]"/>
                    <group expand="0" string="Group By">
                        <filter name="by_state" string="Status" context="{'group_by': 'state'}"/>
                        <filter name="by_source_product" string="Source Product" context="{'group_by': 'source_product_id'}"/>
                        <filter name="by_dest_product" string="Destination Product" context="{'group_by': 'dest_product_id'}"/>
                        <filter name="by_requester" string="Requester" context="{'group_by': 'requested_by'}"/>
                    </group>
                </search>
            </field>
        </record>

        <!-- Repacking Order Kanban View -->
        <record id="view_repacking_order_kanban" model="ir.ui.view">
            <field name="name">stock.repacking.order.kanban</field>
            <field name="model">stock.repacking.order</field>
            <field name="arch" type="xml">
                <kanban class="o_kanban_mobile">
                    <field name="name"/>
                    <field name="source_product_id"/>
                    <field name="dest_product_id"/>
                    <field name="state"/>
                    <templates>
                        <t t-name="kanban-box">
                            <div t-attf-class="oe_kanban_card oe_kanban_global_click">
                                <div class="o_kanban_record_top">
                                    <div class="o_kanban_record_headings">
                                        <strong class="o_kanban_record_title">
                                            <t t-esc="record.name.value"/>
                                        </strong>
                                    </div>
                                    <span class="badge badge-pill" 
                                          t-attf-class="badge-{{ record.state.raw_value == 'done' ? 'success' : 
                                                           record.state.raw_value == 'cancelled' ? 'muted' :
                                                           record.state.raw_value == 'draft' ? 'info' : 'warning' }}"
                                          t-esc="record.state.value"/>
                                </div>
                                <div class="o_kanban_record_body">
                                    <div>From: <t t-esc="record.source_product_id.value"/></div>
                                    <div>To: <t t-esc="record.dest_product_id.value"/></div>
                                </div>
                            </div>
                        </t>
                    </templates>
                </kanban>
            </field>
        </record>

        <!-- Repacking Order Action -->
        <record id="action_repacking_order" model="ir.actions.act_window">
            <field name="name">Repacking Orders</field>
            <field name="res_model">stock.repacking.order</field>
            <field name="view_mode">tree,form,kanban</field>
            <field name="search_view_id" ref="view_repacking_order_search"/>
            <field name="help" type="html">
                <p class="o_view_nocontent_smiling_face">
                    Create your first repacking order
                </p>
                <p>
                    Repacking orders allow you to convert products from one pack size to another,
                    e.g., 30-pack diapers to 5-pack diapers.
                </p>
            </field>
        </record>

        <!-- Repacking BOM Views -->
        <record id="view_repacking_bom_form" model="ir.ui.view">
            <field name="name">repacking.bom.form</field>
            <field name="model">repacking.bom</field>
            <field name="arch" type="xml">
                <form string="Repacking BOM">
                    <sheet>
                        <group>
                            <field name="name"/>
                            <field name="active" widget="boolean_toggle"/>
                        </group>
                        <group>
                            <group>
                                <field name="source_product_id"/>
                                <field name="dest_product_id"/>
                            </group>
                            <group>
                                <field name="conversion_ratio"/>
                                <div class="text-muted" colspan="2">
                                    e.g., Ratio 6 means 1 source pack = 6 destination packs
                                </div>
                            </group>
                        </group>
                    </sheet>
                </form>
            </field>
        </record>

        <record id="view_repacking_bom_tree" model="ir.ui.view">
            <field name="name">repacking.bom.tree</field>
            <field name="model">repacking.bom</field>
            <field name="arch" type="xml">
                <tree string="Repacking BOMs">
                    <field name="name"/>
                    <field name="source_product_id"/>
                    <field name="dest_product_id"/>
                    <field name="conversion_ratio"/>
                    <field name="active"/>
                </tree>
            </field>
        </record>

        <record id="action_repacking_bom" model="ir.actions.act_window">
            <field name="name">Repacking BOMs</field>
            <field name="res_model">repacking.bom</field>
            <field name="view_mode">tree,form</field>
        </record>

        <!-- Menu Items -->
        <menuitem id="menu_repacking_root" 
                  name="Repacking" 
                  parent="stock.menu_stock_warehouse_mgmt" 
                  sequence="50"/>
        
        <menuitem id="menu_repacking_order" 
                  name="Repacking Orders" 
                  parent="menu_repacking_root" 
                  action="action_repacking_order" 
                  sequence="10"/>
        
        <menuitem id="menu_repacking_bom" 
                  name="Repacking BOMs" 
                  parent="menu_repacking_root" 
                  action="action_repacking_bom" 
                  sequence="20"/>
    </data>
</odoo>
```

### 4.4 Views: Warehouse Transfer

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/transfer_views.xml
    Description: Inter-warehouse transfer views
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Warehouse Transfer Form View -->
        <record id="view_warehouse_transfer_form" model="ir.ui.view">
            <field name="name">stock.warehouse.transfer.form</field>
            <field name="model">stock.warehouse.transfer</field>
            <field name="arch" type="xml">
                <form string="Warehouse Transfer">
                    <header>
                        <button name="action_request" string="Request Transfer" 
                                type="object" class="oe_highlight"
                                states="draft"/>
                        <button name="action_approve" string="Approve" 
                                type="object" class="oe_highlight"
                                states="requested"/>
                        <button name="action_reject" string="Reject" 
                                type="object"
                                states="requested"/>
                        <button name="action_dispatch" string="Dispatch" 
                                type="object" class="oe_highlight"
                                states="approved"/>
                        <button name="action_in_transit" string="Mark In Transit" 
                                type="object"
                                states="dispatched"/>
                        <button name="action_receive" string="Receive" 
                                type="object" class="oe_highlight"
                                states="dispatched,in_transit"/>
                        <button name="action_cancel" string="Cancel" 
                                type="object"
                                states="draft,requested,approved,dispatched,in_transit"/>
                        <field name="state" widget="statusbar" 
                               statusbar_visible="draft,requested,approved,dispatched,in_transit,received"/>
                    </header>
                    <sheet>
                        <div class="oe_title">
                            <h1>
                                <field name="name" readonly="1"/>
                            </h1>
                        </div>
                        <group>
                            <group string="Source">
                                <field name="source_warehouse_id" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                        <field name="warehouse_code"/>
                                    </tree>
                                </field>
                                <field name="source_location_id" 
                                       domain="[('warehouse_id', '=', source_warehouse_id), ('usage', '=', 'internal')]"
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="complete_name"/>
                                    </tree>
                                </field>
                            </group>
                            <group string="Destination">
                                <field name="dest_warehouse_id" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                        <field name="warehouse_code"/>
                                    </tree>
                                </field>
                                <field name="dest_location_id" 
                                       domain="[('warehouse_id', '=', dest_warehouse_id), ('usage', '=', 'internal')]"
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="complete_name"/>
                                    </tree>
                                </field>
                            </group>
                        </group>
                        <group>
                            <group>
                                <field name="transfer_date" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree>
                                        <field name="name"/>
                                    </tree>
                                </field>
                                <field name="expected_arrival" readonly="1"/>
                                <field name="actual_arrival" readonly="1"/>
                            </group>
                            <group>
                                <field name="total_items" readonly="1"/>
                                <field name="total_quantity" readonly="1"/>
                            </group>
                        </group>
                        <notebook>
                            <page string="Transfer Lines">
                                <field name="line_ids" 
                                       attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree editable="bottom">
                                        <field name="product_id"/>
                                        <field name="lot_id" 
                                               domain="[('product_id', '=', product_id), ('product_qty', '>', 0)]"
                                               optional="show"/>
                                        <field name="expiry_date" optional="show" readonly="1"/>
                                        <field name="quantity"/>
                                        <field name="product_uom_id" readonly="1"/>
                                        <field name="notes" optional="hide"/>
                                    </tree>
                                    <form>
                                        <group>
                                            <field name="product_id"/>
                                            <field name="lot_id" 
                                                   domain="[('product_id', '=', product_id), ('product_qty', '>', 0)]"/>
                                            <field name="quantity"/>
                                            <field name="product_uom_id" readonly="1"/>
                                            <field name="notes"/>
                                        </group>
                                    </form>
                                </field>
                            </page>
                            <page string="Tracking">
                                <group>
                                    <group>
                                        <field name="requested_by"/>
                                        <field name="approved_by"/>
                                        <field name="approved_date"/>
                                    </group>
                                    <group>
                                        <field name="dispatch_by"/>
                                        <field name="received_by"/>
                                    </group>
                                </group>
                            </page>
                            <page string="Pickings">
                                <field name="picking_ids" readonly="1">
                                    <tree>
                                        <field name="name"/>
                                        <field name="state"/>
                                        <field name="origin"/>
                                    </tree>
                                </field>
                            </page>
                        </notebook>
                        <field name="notes"/>
                    </sheet>
                    <div class="oe_chatter">
                        <field name="message_follower_ids"/>
                        <field name="activity_ids"/>
                        <field name="message_ids"/>
                    </div>
                </form>
            </field>
        </record>

        <!-- Warehouse Transfer Tree View -->
        <record id="view_warehouse_transfer_tree" model="ir.ui.view">
            <field name="name">stock.warehouse.transfer.tree</field>
            <field name="model">stock.warehouse.transfer</field>
            <field name="arch" type="xml">
                <tree string="Warehouse Transfers" 
                      decoration-muted="state == 'cancelled'"
                      decoration-success="state == 'received'"
                      decoration-info="state == 'draft'"
                      decoration-warning="state in ('requested', 'approved', 'dispatched', 'in_transit')">
                    <field name="name"/>
                    <field name="source_warehouse_id"/>
                    <field name="dest_warehouse_id"/>
                    <field name="transfer_date"/>
                    <field name="expected_arrival"/>
                    <field name="total_items"/>
                    <field name="total_quantity"/>
                    <field name="state" widget="badge"
                           decoration-success="state == 'received'"
                           decoration-info="state == 'draft'"
                           decoration-warning="state == 'requested'"
                           decoration-primary="state in ('approved', 'dispatched', 'in_transit')"
                           decoration-muted="state == 'cancelled'"/>
                </tree>
            </field>
        </record>

        <!-- Warehouse Transfer Search View -->
        <record id="view_warehouse_transfer_search" model="ir.ui.view">
            <field name="name">stock.warehouse.transfer.search</field>
            <field name="model">stock.warehouse.transfer</field>
            <field name="arch" type="xml">
                <search>
                    <field name="name"/>
                    <field name="source_warehouse_id"/>
                    <field name="dest_warehouse_id"/>
                    <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                    <filter name="requested" string="Requested" domain="[('state', '=', 'requested')]"/>
                    <filter name="approved" string="Approved" domain="[('state', '=', 'approved')]"/>
                    <filter name="in_transit" string="In Transit" domain="[('state', 'in', ('dispatched', 'in_transit'))]"/>
                    <filter name="received" string="Received" domain="[('state', '=', 'received')]"/>
                    <group expand="0" string="Group By">
                        <filter name="by_state" string="Status" context="{'group_by': 'state'}"/>
                        <filter name="by_source" string="Source Warehouse" context="{'group_by': 'source_warehouse_id'}"/>
                        <filter name="by_dest" string="Destination Warehouse" context="{'group_by': 'dest_warehouse_id'}"/>
                    </group>
                </search>
            </field>
        </record>

        <!-- Warehouse Transfer Action -->
        <record id="action_warehouse_transfer" model="ir.actions.act_window">
            <field name="name">Warehouse Transfers</field>
            <field name="res_model">stock.warehouse.transfer</field>
            <field name="view_mode">tree,form,kanban</field>
            <field name="search_view_id" ref="view_warehouse_transfer_search"/>
            <field name="help" type="html">
                <p class="o_view_nocontent_smiling_face">
                    Create your first warehouse transfer
                </p>
                <p>
                    Transfer stock between warehouses with full tracking and approval workflow.
                </p>
            </field>
        </record>

        <!-- Menu Item -->
        <menuitem id="menu_warehouse_transfer" 
                  name="Inter-Warehouse Transfers" 
                  parent="stock.menu_stock_warehouse_mgmt" 
                  action="action_warehouse_transfer" 
                  sequence="40"/>
    </data>
</odoo>
```

### 4.5 Views: Reorder Alerts

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/reorder_alert_views.xml
    Description: Reorder alert and notification views
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Reorder Alert Form View -->
        <record id="view_reorder_alert_form" model="ir.ui.view">
            <field name="name">stock.reorder.alert.form</field>
            <field name="model">stock.reorder.alert</field>
            <field name="arch" type="xml">
                <form string="Reorder Alert">
                    <header>
                        <button name="action_acknowledge" string="Acknowledge" 
                                type="object" class="oe_highlight"
                                states="open"/>
                        <button name="action_resolve" string="Mark Resolved" 
                                type="object" class="oe_highlight"
                                states="acknowledged"/>
                        <field name="state" widget="statusbar" 
                               statusbar_visible="open,acknowledged,resolved"/>
                    </header>
                    <sheet>
                        <div class="oe_title">
                            <h1>
                                <field name="name" readonly="1"/>
                            </h1>
                        </div>
                        <group>
                            <group>
                                <field name="product_id" readonly="1">
                                    <tree>
                                        <field name="name"/>
                                    </tree>
                                </field>
                                <field name="warehouse_id" readonly="1">
                                    <tree>
                                        <field name="name"/>
                                    </tree>
                                </field>
                                <field name="location_id" readonly="1">
                                    <tree>
                                        <field name="complete_name"/>
                                    </tree>
                                </field>
                            </group>
                            <group>
                                <field name="alert_type" widget="badge"
                                       decoration-danger="alert_type == 'critical'"
                                       decoration-warning="alert_type == 'warning'"
                                       decoration-info="alert_type == 'info'"/>
                                <field name="create_date" readonly="1" string="Alert Date"/>
                            </group>
                        </group>
                        <group string="Stock Levels">
                            <group>
                                <field name="current_qty" readonly="1"/>
                                <field name="minimum_qty" readonly="1"/>
                            </group>
                            <group>
                                <field name="maximum_qty" readonly="1"/>
                                <field name="suggested_qty" readonly="1"/>
                            </group>
                        </group>
                        <group>
                            <field name="auto_requisition_id" readonly="1"/>
                            <field name="acknowledged_by" readonly="1"/>
                            <field name="acknowledged_date" readonly="1"/>
                        </group>
                    </sheet>
                </form>
            </field>
        </record>

        <!-- Reorder Alert Tree View -->
        <record id="view_reorder_alert_tree" model="ir.ui.view">
            <field name="name">stock.reorder.alert.tree</field>
            <field name="model">stock.reorder.alert</field>
            <field name="arch" type="xml">
                <tree string="Reorder Alerts" 
                      decoration-danger="alert_type == 'critical'"
                      decoration-warning="alert_type == 'warning'"
                      decoration-success="state == 'resolved'"
                      decoration-muted="state == 'resolved'">
                    <field name="name"/>
                    <field name="create_date"/>
                    <field name="product_id"/>
                    <field name="warehouse_id"/>
                    <field name="current_qty"/>
                    <field name="minimum_qty"/>
                    <field name="suggested_qty"/>
                    <field name="alert_type" widget="badge"
                           decoration-danger="alert_type == 'critical'"
                           decoration-warning="alert_type == 'warning'"
                           decoration-info="alert_type == 'info'"/>
                    <field name="state" widget="badge"
                           decoration-success="state == 'resolved'"
                           decoration-warning="state == 'acknowledged'"
                           decoration-danger="state == 'open'"/>
                    <field name="auto_requisition_id"/>
                </tree>
            </field>
        </record>

        <!-- Reorder Alert Search View -->
        <record id="view_reorder_alert_search" model="ir.ui.view">
            <field name="name">stock.reorder.alert.search</field>
            <field name="model">stock.reorder.alert</field>
            <field name="arch" type="xml">
                <search>
                    <field name="name"/>
                    <field name="product_id"/>
                    <field name="warehouse_id"/>
                    <filter name="open" string="Open" domain="[('state', '=', 'open')]"/>
                    <filter name="acknowledged" string="Acknowledged" domain="[('state', '=', 'acknowledged')]"/>
                    <filter name="resolved" string="Resolved" domain="[('state', '=', 'resolved')]"/>
                    <filter name="critical" string="Critical" domain="[('alert_type', '=', 'critical')]"/>
                    <filter name="warning" string="Warning" domain="[('alert_type', '=', 'warning')]"/>
                    <filter name="today" string="Today" domain="[('create_date', '>=', context_today().strftime('%Y-%m-%d'))]"/>
                    <group expand="0" string="Group By">
                        <filter name="by_state" string="Status" context="{'group_by': 'state'}"/>
                        <filter name="by_product" string="Product" context="{'group_by': 'product_id'}"/>
                        <filter name="by_warehouse" string="Warehouse" context="{'group_by': 'warehouse_id'}"/>
                        <filter name="by_type" string="Alert Type" context="{'group_by': 'alert_type'}"/>
                    </group>
                </search>
            </field>
        </record>

        <!-- Reorder Alert Action -->
        <record id="action_reorder_alert" model="ir.actions.act_window">
            <field name="name">Reorder Alerts</field>
            <field name="res_model">stock.reorder.alert</field>
            <field name="view_mode">tree,form</field>
            <field name="search_view_id" ref="view_reorder_alert_search"/>
            <field name="context">{'search_default_open': 1}</field>
            <field name="help" type="html">
                <p class="o_view_nocontent_smiling_face">
                    No reorder alerts found
                </p>
                <p>
                    Alerts are generated automatically when stock falls below reorder points.
                </p>
            </field>
        </record>

        <!-- Menu Item -->
        <menuitem id="menu_reorder_alert" 
                  name="Reorder Alerts" 
                  parent="stock.menu_stock_warehouse_mgmt" 
                  action="action_reorder_alert" 
                  sequence="60"/>

        <!-- Reorder Rule Extended Form View -->
        <record id="view_reorder_rule_form_extension" model="ir.ui.view">
            <field name="name">stock.warehouse.orderpoint.form.extension</field>
            <field name="model">stock.warehouse.orderpoint</field>
            <field name="inherit_id" ref="stock.view_warehouse_orderpoint_tree_editable"/>
            <field name="arch" type="xml">
                <field name="product_max_qty" position="after">
                    <field name="current_stock" readonly="1"/>
                    <field name="is_low_stock" readonly="1"/>
                    <field name="is_critical" readonly="1"/>
                    <field name="notify_purchase_manager"/>
                    <field name="notify_warehouse_manager"/>
                    <field name="auto_create_requisition"/>
                    <field name="alert_count" readonly="1"/>
                    <field name="last_alert_date" readonly="1"/>
                </field>
            </field>
        </record>
    </data>
</odoo>
```

### 4.6 Views: Product Extension

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/product_views.xml
    Description: Extended product views for hierarchy and expiry
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Product Template Form Extension -->
        <record id="view_product_template_form_extension" model="ir.ui.view">
            <field name="name">product.template.form.extension</field>
            <field name="model">product.template</field>
            <field name="inherit_id" ref="product.product_template_only_form_view"/>
            <field name="arch" type="xml">
                <field name="tracking" position="after">
                    <field name="requires_expiry"/>
                    <field name="shelf_life_days" attrs="{'invisible': [('requires_expiry', '=', False)], 'required': [('requires_expiry', '=', True)]}"/>
                </field>
            </field>
        </record>

        <!-- Product Category Form Extension -->
        <record id="view_product_category_form_extension" model="ir.ui.view">
            <field name="name">product.category.form.extension</field>
            <field name="model">product.category</field>
            <field name="inherit_id" ref="product.product_category_form_view"/>
            <field name="arch" type="xml">
                <field name="parent_id" position="after">
                    <field name="category_level"/>
                    <field name="brand_ids" widget="many2many_tags"/>
                </field>
            </field>
        </record>
    </data>
</odoo>
```

### 4.7 Views: Stock Picking Extension

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/picking_views.xml
    Description: Extended picking views with FEFO support
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Stock Picking Form Extension -->
        <record id="view_picking_form_extension" model="ir.ui.view">
            <field name="name">stock.picking.form.extension</field>
            <field name="model">stock.picking</field>
            <field name="inherit_id" ref="stock.view_picking_form"/>
            <field name="arch" type="xml">
                <field name="origin" position="after">
                    <field name="fefo_enforced" attrs="{'invisible': [('picking_type_code', '!=', 'outgoing')]}">
                        <tree>
                            <field name="name"/>
                        </tree>
                    </field>
                    <field name="pick_list_generated" invisible="1"/>
                    <field name="pick_list_date" attrs="{'invisible': [('pick_list_generated', '=', False)]}"/>
                    <field name="has_expired_lots" invisible="1"/>
                </field>
                <button name="action_assign" position="after">
                    <button name="action_assign_lots_fefo" 
                            string="Allocate Lots (FEFO)" 
                            type="object"
                            attrs="{'invisible': ['|', '|', ('state', 'not in', ('confirmed', 'assigned')), ('picking_type_code', '!=', 'outgoing'), ('pick_list_generated', '=', True)]}"
                            class="oe_highlight"/>
                    <button name="generate_pick_list" 
                            string="Generate Pick List" 
                            type="object"
                            attrs="{'invisible': ['|', ('state', 'not in', ('confirmed', 'assigned', 'done')), ('picking_type_code', '!=', 'outgoing')]}"/>
                </button>
                <xpath expr="//header" position="inside">
                    <div class="alert alert-danger" role="alert" 
                         attrs="{'invisible': [('has_expired_lots', '=', False)]}">
                        <strong>Warning:</strong> This picking contains expired lots. Please reallocate using FEFO.
                    </div>
                </xpath>
            </field>
        </record>

        <!-- Stock Move Line Tree Extension -->
        <record id="view_stock_move_line_tree_extension" model="ir.ui.view">
            <field name="name">stock.move.line.tree.extension</field>
            <field name="model">stock.move.line</field>
            <field name="inherit_id" ref="stock.view_stock_move_line_detailed_tree"/>
            <field name="arch" type="xml">
                <field name="lot_id" position="after">
                    <field name="expiry_date" optional="show" readonly="1"/>
                    <field name="days_to_expiry" optional="show" readonly="1"/>
                </field>
            </field>
        </record>
    </data>
</odoo>
```

### 4.8 Views: Dashboard

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    Module: Inventory Customizations
    File: views/dashboard_views.xml
    Description: Inventory dashboard views
    Author: Unisoft Solutions
    Version: 1.0
-->
<odoo>
    <data>
        <!-- Inventory Dashboard Action -->
        <record id="action_inventory_dashboard" model="ir.actions.client">
            <field name="name">Inventory Dashboard</field>
            <field name="tag">inventory_dashboard</field>
        </record>

        <!-- Dashboard Menu -->
        <menuitem id="menu_inventory_dashboard" 
                  name="Dashboard" 
                  parent="stock.menu_stock_root" 
                  action="action_inventory_dashboard" 
                  sequence="0"/>

        <!-- Expiry Alert Server Action -->
        <record id="action_server_expiry_alerts" model="ir.actions.server">
            <field name="name">Generate Expiry Alerts</field>
            <field name="model_id" ref="stock.model_stock_production_lot"/>
            <field name="state">code</field>
            <field name="code">
model._cron_generate_expiry_alerts()
            </field>
        </record>

        <!-- Reorder Check Server Action -->
        <record id="action_server_reorder_check" model="ir.actions.server">
            <field name="name">Check Reorder Points</field>
            <field name="model_id" ref="stock.model_stock_warehouse_orderpoint"/>
            <field name="state">code</field>
            <field name="code">
model._cron_check_reorder_points()
            </field>
        </record>
    </data>
</odoo>
```

---

## 5. WORKFLOW IMPLEMENTATIONS

### 5.1 Repacking Workflow Implementation

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# File: workflows/repacking_workflow.py
# Description: Repacking order workflow implementation
# Author: Unisoft Solutions
# Version: 1.0
################################################################################

from odoo import models, api, fields
from odoo.exceptions import UserError, ValidationError
import logging

_logger = logging.getLogger(__name__)


class RepackingWorkflow(models.AbstractModel):
    """
    Repacking Order Workflow Implementation
    
    State Transitions:
        draft → pending_approval → approved → in_progress → done
                   ↓                  ↓         ↓
              rejected            cancelled  cancelled
    """
    
    _name = 'sd.repacking.workflow'
    _description = 'Repacking Workflow Handler'
    
    # State Transition Rules
    TRANSITIONS = {
        'draft': ['pending_approval', 'cancelled'],
        'pending_approval': ['approved', 'rejected', 'cancelled'],
        'approved': ['in_progress', 'cancelled'],
        'in_progress': ['done', 'cancelled'],
        'done': [],
        'cancelled': []
    }
    
    # Required Permissions per Transition
    PERMISSIONS = {
        'draft_to_pending_approval': 'sd_inventory_customizations.group_repacking_user',
        'pending_approval_to_approved': 'sd_inventory_customizations.group_repacking_approval',
        'pending_approval_to_rejected': 'sd_inventory_customizations.group_repacking_approval',
        'approved_to_in_progress': 'sd_inventory_customizations.group_repacking_user',
        'in_progress_to_done': 'sd_inventory_customizations.group_repacking_user',
        'any_to_cancelled': 'sd_inventory_customizations.group_repacking_manager'
    }
    
    @api.model
    def validate_transition(self, record, new_state):
        """Validate state transition"""
        current_state = record.state
        
        # Check if transition is allowed
        allowed_states = self.TRANSITIONS.get(current_state, [])
        if new_state not in allowed_states:
            raise ValidationError(_(
                'Cannot transition from %(current)s to %(new)s. '
                'Allowed transitions: %(allowed)s'
            ) % {
                'current': current_state,
                'new': new_state,
                'allowed': ', '.join(allowed_states)
            })
        
        # Check permissions
        transition_key = f"{current_state}_to_{new_state}"
        required_group = self.PERMISSIONS.get(transition_key) or \
                        self.PERMISSIONS.get(f'any_to_{new_state}')
        
        if required_group:
            if not self.env.user.has_group(required_group):
                raise ValidationError(_(
                    'You do not have permission to perform this transition. '
                    'Required: %s'
                ) % required_group)
        
        return True
    
    @api.model
    def execute_transition(self, record, new_state, **kwargs):
        """Execute state transition with all associated actions"""
        self.validate_transition(record, new_state)
        
        # Pre-transition actions
        self._pre_transition_actions(record, new_state, **kwargs)
        
        # Perform transition
        record.write({'state': new_state})
        
        # Post-transition actions
        self._post_transition_actions(record, new_state, **kwargs)
        
        _logger.info('Repacking %s: %s → %s by %s', 
                    record.name, record.state, new_state, self.env.user.name)
        
        return True
    
    def _pre_transition_actions(self, record, new_state, **kwargs):
        """Actions to perform before state transition"""
        if new_state == 'pending_approval':
            # Validate lot availability
            available_qty = record.source_lot_id.product_qty
            if available_qty < record.source_quantity:
                raise ValidationError(_(
                    'Insufficient quantity in source lot. '
                    'Available: %s, Required: %s'
                ) % (available_qty, record.source_quantity))
        
        elif new_state == 'in_progress':
            # Reserve the source quantity
            record.source_lot_id._reserve_for_repacking(record.source_quantity)
    
    def _post_transition_actions(self, record, new_state, **kwargs):
        """Actions to perform after state transition"""
        if new_state == 'approved':
            # Notify requester
            record._notify_approval()
            
        elif new_state == 'rejected':
            # Notify requester with reason
            reason = kwargs.get('reason', '')
            record._notify_rejection(reason)
            
        elif new_state == 'done':
            # Create stock moves
            record._create_stock_moves()
            # Update lot records
            record._update_lot_records()
            # Generate completion notification
            record._notify_completion()
            
        elif new_state == 'cancelled':
            # Release any reservations
            if record.state == 'in_progress':
                record.source_lot_id._release_reservation()
            # Notify cancellation
            record._notify_cancellation()


class StockProductionLot(models.Model):
    """Extend lot with reservation methods"""
    
    _inherit = 'stock.production.lot'
    
    reserved_for_repacking = fields.Float(
        string='Reserved for Repacking',
        default=0.0,
        help='Quantity reserved for pending repacking orders'
    )
    
    available_qty = fields.Float(
        string='Available Quantity',
        compute='_compute_available_qty',
        help='Quantity available for allocation (on hand - reserved)'
    )
    
    @api.depends('product_qty', 'reserved_for_repacking')
    def _compute_available_qty(self):
        for lot in self:
            lot.available_qty = lot.product_qty - lot.reserved_for_repacking
    
    def _reserve_for_repacking(self, quantity):
        """Reserve quantity for repacking"""
        self.ensure_one()
        if self.available_qty < quantity:
            raise ValidationError(_(
                'Cannot reserve %s. Available: %s'
            ) % (quantity, self.available_qty))
        
        self.reserved_for_repacking += quantity
        self.message_post(
            body=_('Reserved %s units for repacking') % quantity
        )
    
    def _release_reservation(self):
        """Release all reservations"""
        self.ensure_one()
        if self.reserved_for_repacking > 0:
            self.message_post(
                body=_('Released reservation of %s units') % self.reserved_for_repacking
            )
            self.reserved_for_repacking = 0
```

### 5.2 Warehouse Transfer Workflow Implementation

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: Inventory Customizations
# File: workflows/transfer_workflow.py
# Description: Inter-warehouse transfer workflow
# Author: Unisoft Solutions
# Version: 1.0
################################################################################

from odoo import models, api, fields
from odoo.exceptions import UserError, ValidationError
import logging

_logger = logging.getLogger(__name__)


class TransferWorkflow(models.AbstractModel):
    """
    Warehouse Transfer Workflow Implementation
    
    State Transitions:
        draft → requested → approved → dispatched → in_transit → received
                   ↓            ↓          ↓            ↓
              rejected      cancelled   cancelled    cancelled
    """
    
    _name = 'sd.transfer.workflow'
    _description = 'Warehouse Transfer Workflow Handler'
    
    TRANSITIONS = {
        'draft': ['requested', 'cancelled'],
        'requested': ['approved', 'rejected', 'cancelled'],
        'approved': ['dispatched', 'cancelled'],
        'dispatched': ['in_transit', 'received', 'cancelled'],
        'in_transit': ['received', 'cancelled'],
        'received': [],
        'cancelled': []
    }
    
    @api.model
    def validate_transition(self, record, new_state):
        """Validate state transition"""
        current_state = record.state
        
        allowed_states = self.TRANSITIONS.get(current_state, [])
        if new_state not in allowed_states:
            raise ValidationError(_(
                'Invalid transition from %(current)s to %(new)s'
            ) % {'current': current_state, 'new': new_state})
        
        return True
    
    @api.model
    def execute_transition(self, record, new_state, **kwargs):
        """Execute state transition"""
        self.validate_transition(record, new_state)
        
        # Pre-transition validation
        self._validate_pre_conditions(record, new_state, **kwargs)
        
        # Update state
        record.write({'state': new_state})
        
        # Post-transition actions
        self._execute_post_actions(record, new_state, **kwargs)
        
        return True
    
    def _validate_pre_conditions(self, record, new_state, **kwargs):
        """Validate pre-conditions for transition"""
        if new_state == 'requested':
            # Validate lines exist
            if not record.line_ids:
                raise ValidationError(_('Transfer must have at least one line.'))
            
            # Validate quantities
            for line in record.line_ids:
                if line.quantity <= 0:
                    raise ValidationError(_(
                        'Quantity must be positive for product %s'
                    ) % line.product_id.name)
        
        elif new_state == 'approved':
            # Check user is manager of source warehouse
            user_employee = self.env['hr.employee'].search([
                ('user_id', '=', self.env.user.id)
            ], limit=1)
            
            if user_employee != record.source_warehouse_id.warehouse_manager_id:
                # Allow if user has transfer approval group
                if not self.env.user.has_group(
                    'sd_inventory_customizations.group_transfer_approval'
                ):
                    raise ValidationError(_(
                        'Only source warehouse manager can approve transfers.'
                    ))
        
        elif new_state == 'dispatched':
            # Validate stock availability
            for line in record.line_ids:
                available = line.product_id.with_context(
                    location=record.source_location_id.id
                ).qty_available
                if available < line.quantity:
                    raise ValidationError(_(
                        'Insufficient stock for %s. Available: %s, Required: %s'
                    ) % (line.product_id.name, available, line.quantity))
        
        elif new_state == 'received':
            # Validate user is from destination warehouse
            pass  # Allow any warehouse user to receive
    
    def _execute_post_actions(self, record, new_state, **kwargs):
        """Execute post-transition actions"""
        if new_state == 'requested':
            record._notify_request()
            
        elif new_state == 'approved':
            record._notify_approval()
            
        elif new_state == 'rejected':
            record._notify_rejection(kwargs.get('reason', ''))
            
        elif new_state == 'dispatched':
            record._create_dispatch_picking()
            record._notify_dispatch()
            
        elif new_state == 'in_transit':
            record._notify_in_transit()
            
        elif new_state == 'received':
            record._create_receipt_picking()
            record._notify_receipt()
            
        elif new_state == 'cancelled':
            record._notify_cancellation()
```

