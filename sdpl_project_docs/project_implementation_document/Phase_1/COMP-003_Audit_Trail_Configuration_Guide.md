# AUDIT TRAIL CONFIGURATION GUIDE
## Smart Distribution ERP Implementation
### COMP-003 | Phase 1: Compliance & Regulatory Documentation

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | COMP-003 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | High |
| Classification | Internal Use |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Regulatory Requirements](#2-regulatory-requirements)
3. [Audit Trail Architecture](#3-audit-trail-architecture)
4. [Odoo 19 Audit Trail Configuration](#4-odoo-19-audit-trail-configuration)
5. [Critical Transactions Tracking](#5-critical-transactions-tracking)
6. [Data Model Field Tracking](#6-data-model-field-tracking)
7. [Audit Log Table Structure](#7-audit-log-table-structure)
8. [User Activity Tracking](#8-user-activity-tracking)
9. [Document Change Tracking](#9-document-change-tracking)
10. [Financial Transaction Audit](#10-financial-transaction-audit)
11. [Security and Access Control](#11-security-and-access-control)
12. [Retention Policy Configuration](#12-retention-policy-configuration)
13. [Audit Reports and Queries](#13-audit-reports-and-queries)
14. [Testing and Validation](#14-testing-and-validation)
15. [Appendices](#15-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Document Purpose

This document provides comprehensive technical guidance for configuring and maintaining audit trails in the Smart Distribution ERP system (Odoo 19 Community Edition). It ensures compliance with Bangladesh VAT Act Section 35 (7-year record retention), Income Tax Ordinance requirements, and internal audit policies.

### 1.2 Audit Trail Objectives

| Objective | Description | Success Metric |
|-----------|-------------|----------------|
| Regulatory Compliance | Meet 7-year retention requirement | 100% compliant |
| Transaction Integrity | Track all financial changes | Zero untracked changes |
| User Accountability | Record who did what, when | Complete audit trail |
| Tamper Prevention | Prevent unauthorized modifications | Immutable records |
| Audit Readiness | Support NBR and internal audits | < 1 hour data retrieval |

### 1.3 Scope of Coverage

| Area | Coverage | Priority |
|------|----------|----------|
| Financial Transactions | All invoice, payment, journal entries | Critical |
| Master Data Changes | Customer, vendor, product modifications | Critical |
| Inventory Movements | All stock moves, adjustments | High |
| User Access | Login/logout, permission changes | High |
| System Configuration | Settings, workflow changes | Medium |
| Report Generation | Audit report access | Medium |

### 1.4 Technology Stack Context

| Component | Version | Audit Capability |
|-----------|---------|------------------|
| Odoo | 19.0 Community Edition | Mail thread, field tracking |
| PostgreSQL | 15+ | Database-level logging |
| Python | 3.11+ | Custom audit logging |
| Operating System | Ubuntu 22.04 LTS | System-level audit |

---

## 2. REGULATORY REQUIREMENTS

### 2.1 Bangladesh VAT Act 2012 - Section 35

**Record Keeping Requirements:**

| Requirement | Specification | Implementation |
|-------------|---------------|----------------|
| Retention Period | 7 years minimum | Database retention policy |
| Record Format | Books of accounts, documents | Digital + physical archive |
| Accessibility | Available for inspection | Query-ready database |
| Completeness | All taxable transactions | Transaction-level audit |
| Integrity | Tamper-proof records | Hash verification |

**Section 35 Specific Mandates:**
- All records relating to taxable supplies
- All records relating to imports
- All records relating to purchases with input VAT
- All Mushak forms and challans
- All debit/credit notes

### 2.2 Income Tax Ordinance 1984

**Record Keeping Requirements:**

| Requirement | Specification | Implementation |
|-------------|---------------|----------------|
| Retention Period | 6 years minimum | Included in 7-year policy |
| AIT Records | All deductions and deposits | AIT transaction audit |
| TIN Documentation | Source verification | TIN validation log |
| Financial Statements | Complete audit trail | GL-level audit |

### 2.3 Bangladesh Customs Act 1969

**Import Record Requirements:**

| Requirement | Specification | Implementation |
|-------------|---------------|----------------|
| Import Documents | B/E, LC, commercial docs | Document attachment audit |
| Customs Payments | Duty and VAT records | Payment transaction audit |
| Retention Period | 5 years minimum | Included in 7-year policy |

### 2.4 Internal Audit Requirements

| Requirement | Business Justification | Implementation |
|-------------|------------------------|----------------|
| SOX-like Controls | Financial integrity | Approval workflow audit |
| Segregation of Duties | Fraud prevention | Access control audit |
| Management Oversight | Decision accountability | Approval chain tracking |
| Exception Monitoring | Risk management | Alert-based audit |

---

## 3. AUDIT TRAIL ARCHITECTURE

### 3.1 Multi-Layer Audit Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        AUDIT TRAIL ARCHITECTURE                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    LAYER 1: APPLICATION LAYER                    │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌────────────┐ │   │
│  │  │ Field       │ │ Document    │ │ Workflow    │ │ User       │ │   │
│  │  │ Tracking    │ │ Chatter     │ │ Audit       │ │ Activity   │ │   │
│  │  │ (tracking=  │ │ (mail.      │ │ (state      │ │ (ir.http   │ │   │
│  │  │ True)       │ │ thread)     │ │ changes)    │ │ logging)   │ │   │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    LAYER 2: CUSTOM AUDIT MODULE                  │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌────────────┐ │   │
│  │  │ Extended    │ │ Financial   │ │ Compliance  │ │ Security   │ │   │
│  │  │ Audit Log   │ │ Transaction │ │ Audit       │ │ Audit      │ │   │
│  │  │ (custom     │ │ (VAT, AIT)  │ │ (regulatory │ │ (access    │ │   │
│  │  │ model)      │ │             │ │ tracking)   │ │ control)   │ │   │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    LAYER 3: DATABASE LAYER                       │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌────────────┐ │   │
│  │  │ PostgreSQL  │ │ Trigger-    │ │ Audit       │ │ Archive    │ │   │
│  │  │ Log Tables  │ │ Based       │ │ Schema      │ │ Tables     │ │   │
│  │  │ (mail_      │ │ Logging     │ │ (audit_*)   │ │ (7-year    │ │   │
│  │  │ message)    │ │             │ │             │ │ retention) │ │   │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Audit Data Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   USER       │────▶│   ODOO       │────▶│   AUDIT      │────▶│   ARCHIVE    │
│   ACTION     │     │   ORM        │     │   TABLES     │     │   (7 years)  │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
                            │                    │
                            │                    ▼
                            │           ┌──────────────┐
                            │           │   AUDIT      │
                            │           │   REPORTS    │
                            │           └──────────────┘
                            ▼
                    ┌──────────────┐
                    │   MAIL       │
                    │   THREAD     │
                    │   CHATTER    │
                    └──────────────┘
```

### 3.3 Audit Trail Components

| Component | Technology | Data Captured |
|-----------|------------|---------------|
| Odoo Mail Thread | mail.message model | Document changes, notes |
| Field Tracking | tracking=True attribute | Old/new field values |
| Custom Audit Module | Python custom model | Extended logging |
| PostgreSQL Triggers | Database-level | Critical table changes |
| Archive Tables | Partitioned tables | Historical data |

---

## 4. ODOO 19 AUDIT TRAIL CONFIGURATION

### 4.1 Enable Mail Thread Inheritance

All critical models must inherit from `mail.thread` and `mail.activity.mixin` for built-in audit trail:

```python
# models/base_audited_model.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class BaseAuditedModel(models.AbstractModel):
    """
    Abstract base model for all models requiring audit trail.
    Inherit from this model to enable automatic audit logging.
    """
    _name = 'base.audited.model'
    _description = 'Base Audited Model'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Audit metadata fields
    audit_note = fields.Text(
        string='Audit Note',
        tracking=True,
        help='Notes for audit purposes'
    )
    audit_reviewed = fields.Boolean(
        string='Audit Reviewed',
        default=False,
        tracking=True
    )
    audit_reviewed_by = fields.Many2one(
        'res.users',
        string='Reviewed By',
        tracking=True
    )
    audit_reviewed_date = fields.Datetime(
        string='Review Date',
        tracking=True
    )
```

### 4.2 Field Tracking Configuration

Add `tracking=True` to all fields that require audit logging:

```python
# Example: Customer model with tracking
# models/res_partner_audit.py

from odoo import api, fields, models, _


class ResPartnerAudit(models.Model):
    _inherit = 'res.partner'

    # Financial fields - MUST track
    credit_limit = fields.Monetary(
        string='Credit Limit',
        tracking=True,  # Enable audit tracking
        help='Maximum credit allowed'
    )

    # Compliance fields - MUST track
    tin_number = fields.Char(
        string='TIN Number',
        tracking=True,
        size=12
    )
    bin_number = fields.Char(
        string='BIN Number',
        tracking=True,
        size=17
    )

    # Status fields - MUST track
    active = fields.Boolean(
        default=True,
        tracking=True
    )
    customer_rank = fields.Integer(
        tracking=True
    )
    supplier_rank = fields.Integer(
        tracking=True
    )

    # Payment terms - MUST track
    property_payment_term_id = fields.Many2one(
        'account.payment.term',
        tracking=True
    )
    property_supplier_payment_term_id = fields.Many2one(
        'account.payment.term',
        tracking=True
    )
```

### 4.3 Invoice/Account Move Audit Configuration

```python
# models/account_move_audit.py

from odoo import api, fields, models, _


class AccountMoveAudit(models.Model):
    _inherit = 'account.move'

    # All state changes tracked by default in Odoo
    # Additional custom tracking fields

    approval_user_id = fields.Many2one(
        'res.users',
        string='Approved By',
        tracking=True,
        readonly=True
    )
    approval_date = fields.Datetime(
        string='Approval Date',
        tracking=True,
        readonly=True
    )

    # VAT compliance tracking
    mushak_generated = fields.Boolean(
        string='Mushak Generated',
        tracking=True
    )
    mushak_number = fields.Char(
        string='Mushak Number',
        tracking=True
    )

    # AIT tracking
    ait_deducted = fields.Boolean(
        string='AIT Deducted',
        tracking=True
    )
    ait_amount = fields.Monetary(
        string='AIT Amount',
        tracking=True
    )

    @api.model
    def create(self, vals):
        """Override create to log creation"""
        record = super().create(vals)
        record.message_post(
            body=_('Invoice created'),
            message_type='notification'
        )
        return record

    def action_post(self):
        """Override post to log approval"""
        for move in self:
            move.approval_user_id = self.env.user
            move.approval_date = fields.Datetime.now()
            move.message_post(
                body=_('Invoice posted by %s') % self.env.user.name,
                message_type='notification'
            )
        return super().action_post()

    def button_cancel(self):
        """Override cancel to log with reason"""
        for move in self:
            move.message_post(
                body=_('Invoice cancelled by %s') % self.env.user.name,
                message_type='notification'
            )
        return super().button_cancel()
```

### 4.4 Stock Move Audit Configuration

```python
# models/stock_move_audit.py

from odoo import api, fields, models, _


class StockMoveAudit(models.Model):
    _inherit = 'stock.move'

    # Audit fields
    audit_reason = fields.Text(
        string='Movement Reason',
        tracking=True
    )
    audit_reference = fields.Char(
        string='Audit Reference',
        tracking=True
    )

    # Batch/Expiry tracking for compliance
    lot_id = fields.Many2one(
        'stock.lot',
        tracking=True
    )

    @api.model
    def create(self, vals):
        """Log stock move creation"""
        record = super().create(vals)
        if record.picking_id:
            record.picking_id.message_post(
                body=_('Stock move created: %s x %s') % (
                    record.product_id.name,
                    record.product_uom_qty
                ),
                message_type='notification'
            )
        return record

    def _action_done(self, cancel_backorder=False):
        """Log stock move completion"""
        result = super()._action_done(cancel_backorder)
        for move in self:
            if move.picking_id:
                move.picking_id.message_post(
                    body=_('Stock move completed: %s x %s by %s') % (
                        move.product_id.name,
                        move.quantity,
                        self.env.user.name
                    ),
                    message_type='notification'
                )
        return result
```

---

## 5. CRITICAL TRANSACTIONS TRACKING

### 5.1 Transaction Categories for Audit

| Category | Priority | Models Affected | Tracking Level |
|----------|----------|-----------------|----------------|
| Financial Transactions | Critical | account.move, account.payment | Full field tracking |
| Inventory Movements | Critical | stock.move, stock.quant | Full field tracking |
| Master Data Changes | Critical | res.partner, product.template | Full field tracking |
| VAT Transactions | Critical | vat.transaction, mushak.* | Full field tracking |
| Purchase Orders | High | purchase.order | State and amount tracking |
| Sales Orders | High | sale.order | State and amount tracking |
| User Management | High | res.users, res.groups | Full access tracking |
| System Configuration | Medium | ir.config_parameter | Change tracking |

### 5.2 Critical Financial Fields to Track

#### 5.2.1 Invoice/Bill Fields

| Field | Model | Tracking Priority |
|-------|-------|-------------------|
| state | account.move | Critical |
| amount_total | account.move | Critical |
| amount_tax | account.move | Critical |
| amount_untaxed | account.move | Critical |
| invoice_date | account.move | Critical |
| invoice_date_due | account.move | Critical |
| payment_state | account.move | Critical |
| partner_id | account.move | Critical |
| currency_id | account.move | High |
| ref | account.move | High |
| narration | account.move | Medium |

#### 5.2.2 Journal Entry Line Fields

| Field | Model | Tracking Priority |
|-------|-------|-------------------|
| debit | account.move.line | Critical |
| credit | account.move.line | Critical |
| account_id | account.move.line | Critical |
| partner_id | account.move.line | High |
| name | account.move.line | High |
| date_maturity | account.move.line | High |
| tax_ids | account.move.line | Critical |

#### 5.2.3 Payment Fields

| Field | Model | Tracking Priority |
|-------|-------|-------------------|
| state | account.payment | Critical |
| amount | account.payment | Critical |
| payment_type | account.payment | Critical |
| partner_id | account.payment | Critical |
| date | account.payment | Critical |
| ref | account.payment | High |
| journal_id | account.payment | High |
| payment_method_line_id | account.payment | High |

### 5.3 Critical Inventory Fields to Track

| Field | Model | Tracking Priority |
|-------|-------|-------------------|
| quantity | stock.quant | Critical |
| lot_id | stock.quant | Critical |
| location_id | stock.quant | Critical |
| product_id | stock.move | Critical |
| product_uom_qty | stock.move | Critical |
| state | stock.move | Critical |
| origin | stock.move | High |
| reference | stock.picking | Critical |
| state | stock.picking | Critical |

### 5.4 Critical Master Data Fields to Track

#### 5.4.1 Customer/Vendor Fields

| Field | Model | Tracking Priority |
|-------|-------|-------------------|
| name | res.partner | Critical |
| active | res.partner | Critical |
| tin_number | res.partner | Critical |
| bin_number | res.partner | Critical |
| credit_limit | res.partner | Critical |
| property_payment_term_id | res.partner | High |
| bank_ids | res.partner | High |
| email | res.partner | Medium |
| phone | res.partner | Medium |

#### 5.4.2 Product Fields

| Field | Model | Tracking Priority |
|-------|-------|-------------------|
| name | product.template | Critical |
| active | product.template | Critical |
| list_price | product.template | Critical |
| standard_price | product.product | Critical |
| categ_id | product.template | High |
| default_code | product.template | High |
| barcode | product.product | High |
| tracking | product.template | High |

---

## 6. DATA MODEL FIELD TRACKING

### 6.1 Complete Tracking Configuration Matrix

```python
# config/audit_tracking_config.py
"""
Audit Trail Tracking Configuration
Smart Distribution ERP

This file defines all fields that require audit tracking across models.
"""

AUDIT_TRACKING_CONFIG = {
    # ═══════════════════════════════════════════════════════════════
    # FINANCIAL MODELS
    # ═══════════════════════════════════════════════════════════════

    'account.move': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'state',
            'amount_total',
            'amount_tax',
            'amount_untaxed',
            'invoice_date',
            'invoice_date_due',
            'payment_state',
            'partner_id',
            'journal_id',
        ],
        'high_priority_fields': [
            'ref',
            'narration',
            'currency_id',
            'invoice_origin',
            'fiscal_position_id',
        ],
        'retention_years': 7,
    },

    'account.move.line': {
        'inherit_mail_thread': False,  # Parent handles
        'critical_fields': [
            'debit',
            'credit',
            'account_id',
            'partner_id',
            'tax_ids',
            'amount_currency',
        ],
        'retention_years': 7,
    },

    'account.payment': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'state',
            'amount',
            'payment_type',
            'partner_type',
            'partner_id',
            'date',
            'journal_id',
        ],
        'high_priority_fields': [
            'ref',
            'payment_method_line_id',
            'currency_id',
        ],
        'retention_years': 7,
    },

    # ═══════════════════════════════════════════════════════════════
    # INVENTORY MODELS
    # ═══════════════════════════════════════════════════════════════

    'stock.move': {
        'inherit_mail_thread': False,  # Picking handles
        'critical_fields': [
            'state',
            'product_id',
            'product_uom_qty',
            'quantity',
            'location_id',
            'location_dest_id',
            'lot_ids',
        ],
        'retention_years': 7,
    },

    'stock.picking': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'state',
            'partner_id',
            'scheduled_date',
            'date_done',
            'origin',
        ],
        'retention_years': 7,
    },

    'stock.quant': {
        'inherit_mail_thread': False,
        'critical_fields': [
            'quantity',
            'reserved_quantity',
            'lot_id',
            'location_id',
        ],
        'retention_years': 7,
    },

    # ═══════════════════════════════════════════════════════════════
    # MASTER DATA MODELS
    # ═══════════════════════════════════════════════════════════════

    'res.partner': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'name',
            'active',
            'tin_number',
            'bin_number',
            'credit_limit',
            'property_payment_term_id',
            'property_supplier_payment_term_id',
        ],
        'high_priority_fields': [
            'email',
            'phone',
            'street',
            'city',
            'bank_ids',
            'vat',
        ],
        'retention_years': 7,
    },

    'product.template': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'name',
            'active',
            'list_price',
            'categ_id',
            'type',
            'tracking',
        ],
        'high_priority_fields': [
            'default_code',
            'barcode',
            'uom_id',
            'uom_po_id',
            'taxes_id',
            'supplier_taxes_id',
        ],
        'retention_years': 7,
    },

    'product.product': {
        'inherit_mail_thread': False,  # Template handles
        'critical_fields': [
            'active',
            'standard_price',
            'barcode',
        ],
        'retention_years': 7,
    },

    # ═══════════════════════════════════════════════════════════════
    # PURCHASE MODELS
    # ═══════════════════════════════════════════════════════════════

    'purchase.order': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'state',
            'partner_id',
            'amount_total',
            'date_order',
            'date_approve',
        ],
        'high_priority_fields': [
            'currency_id',
            'payment_term_id',
            'fiscal_position_id',
            'origin',
        ],
        'retention_years': 7,
    },

    # ═══════════════════════════════════════════════════════════════
    # SALES MODELS
    # ═══════════════════════════════════════════════════════════════

    'sale.order': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'state',
            'partner_id',
            'amount_total',
            'date_order',
            'commitment_date',
        ],
        'high_priority_fields': [
            'currency_id',
            'payment_term_id',
            'fiscal_position_id',
            'origin',
            'client_order_ref',
        ],
        'retention_years': 7,
    },

    # ═══════════════════════════════════════════════════════════════
    # VAT/COMPLIANCE MODELS
    # ═══════════════════════════════════════════════════════════════

    'vat.transaction': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'state',
            'vat_type',
            'amount',
            'vat_amount',
            'partner_id',
            'invoice_id',
        ],
        'retention_years': 7,
    },

    'ait.transaction': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'state',
            'amount',
            'ait_rate',
            'ait_amount',
            'partner_id',
            'challan_number',
        ],
        'retention_years': 7,
    },

    # ═══════════════════════════════════════════════════════════════
    # USER/SECURITY MODELS
    # ═══════════════════════════════════════════════════════════════

    'res.users': {
        'inherit_mail_thread': True,
        'critical_fields': [
            'active',
            'login',
            'groups_id',
            'company_ids',
        ],
        'retention_years': 7,
    },
}
```

### 6.2 Tracking Implementation Script

```python
# scripts/apply_tracking_config.py
"""
Script to apply tracking configuration to all models
Run after module update or configuration change
"""

from odoo import api, SUPERUSER_ID


def apply_tracking_configuration(cr, registry):
    """
    Apply tracking=True to all configured fields
    Called during module installation/upgrade
    """
    env = api.Environment(cr, SUPERUSER_ID, {})

    # Import configuration
    from .audit_tracking_config import AUDIT_TRACKING_CONFIG

    for model_name, config in AUDIT_TRACKING_CONFIG.items():
        if model_name not in env:
            continue

        model = env[model_name]

        # Apply tracking to critical fields
        critical_fields = config.get('critical_fields', [])
        high_priority_fields = config.get('high_priority_fields', [])

        all_tracked_fields = critical_fields + high_priority_fields

        for field_name in all_tracked_fields:
            if field_name in model._fields:
                field = model._fields[field_name]
                if hasattr(field, 'tracking'):
                    field.tracking = True

    return True
```

---

## 7. AUDIT LOG TABLE STRUCTURE

### 7.1 Extended Audit Log Model

```python
# models/audit_log.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
import hashlib
import json


class AuditLog(models.Model):
    """
    Extended Audit Log for Smart Distribution ERP
    Provides comprehensive audit trail beyond Odoo's mail.message
    """
    _name = 'audit.log'
    _description = 'Audit Log'
    _order = 'create_date desc'
    _rec_name = 'display_name'

    # ═══════════════════════════════════════════════════════════════
    # CORE FIELDS
    # ═══════════════════════════════════════════════════════════════

    display_name = fields.Char(
        string='Display Name',
        compute='_compute_display_name',
        store=True
    )

    # Reference to audited record
    model_name = fields.Char(
        string='Model',
        required=True,
        index=True
    )
    res_id = fields.Integer(
        string='Record ID',
        required=True,
        index=True
    )
    res_name = fields.Char(
        string='Record Name'
    )

    # Action type
    action_type = fields.Selection([
        ('create', 'Create'),
        ('write', 'Update'),
        ('unlink', 'Delete'),
        ('read', 'Read'),  # For sensitive data access
        ('export', 'Export'),
        ('print', 'Print'),
        ('approve', 'Approve'),
        ('reject', 'Reject'),
        ('cancel', 'Cancel'),
        ('login', 'Login'),
        ('logout', 'Logout'),
        ('access_denied', 'Access Denied'),
    ], string='Action Type', required=True, index=True)

    # ═══════════════════════════════════════════════════════════════
    # USER INFORMATION
    # ═══════════════════════════════════════════════════════════════

    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        index=True,
        ondelete='set null'
    )
    user_login = fields.Char(
        string='User Login',
        help='Preserved even if user is deleted'
    )

    # Session information
    ip_address = fields.Char(
        string='IP Address'
    )
    user_agent = fields.Char(
        string='User Agent'
    )
    session_id = fields.Char(
        string='Session ID'
    )

    # ═══════════════════════════════════════════════════════════════
    # CHANGE DETAILS
    # ═══════════════════════════════════════════════════════════════

    field_name = fields.Char(
        string='Field Name'
    )
    old_value = fields.Text(
        string='Old Value'
    )
    new_value = fields.Text(
        string='New Value'
    )

    # Full change record (JSON)
    change_details = fields.Text(
        string='Change Details (JSON)',
        help='Full JSON of all changes'
    )

    # ═══════════════════════════════════════════════════════════════
    # INTEGRITY FIELDS
    # ═══════════════════════════════════════════════════════════════

    record_hash = fields.Char(
        string='Record Hash',
        help='SHA-256 hash for integrity verification'
    )
    previous_hash = fields.Char(
        string='Previous Hash',
        help='Hash of previous audit log (blockchain-style)'
    )

    # ═══════════════════════════════════════════════════════════════
    # COMPLIANCE FIELDS
    # ═══════════════════════════════════════════════════════════════

    compliance_category = fields.Selection([
        ('financial', 'Financial'),
        ('vat', 'VAT'),
        ('ait', 'AIT'),
        ('customs', 'Customs'),
        ('inventory', 'Inventory'),
        ('master_data', 'Master Data'),
        ('security', 'Security'),
        ('general', 'General'),
    ], string='Compliance Category', index=True)

    retention_date = fields.Date(
        string='Retention Until',
        compute='_compute_retention_date',
        store=True,
        help='Date until which this record must be retained'
    )

    is_archived = fields.Boolean(
        string='Archived',
        default=False,
        index=True
    )

    # ═══════════════════════════════════════════════════════════════
    # COMPUTED FIELDS
    # ═══════════════════════════════════════════════════════════════

    @api.depends('model_name', 'res_id', 'action_type', 'create_date')
    def _compute_display_name(self):
        for record in self:
            record.display_name = f"{record.model_name}/{record.res_id} - {record.action_type} - {record.create_date}"

    @api.depends('create_date', 'compliance_category')
    def _compute_retention_date(self):
        from datetime import timedelta
        for record in self:
            if record.create_date:
                # 7 years retention for all compliance categories
                record.retention_date = record.create_date.date() + timedelta(days=7*365)
            else:
                record.retention_date = False

    # ═══════════════════════════════════════════════════════════════
    # METHODS
    # ═══════════════════════════════════════════════════════════════

    @api.model
    def create(self, vals):
        """Override create to add integrity hash"""
        # Get previous record hash for chain
        last_log = self.search([], order='id desc', limit=1)
        vals['previous_hash'] = last_log.record_hash if last_log else '0' * 64

        # Create record first to get ID
        record = super().create(vals)

        # Compute and store hash
        record.record_hash = record._compute_hash()

        # Store user login for preservation
        if record.user_id:
            record.user_login = record.user_id.login

        return record

    def _compute_hash(self):
        """Compute SHA-256 hash of record for integrity"""
        self.ensure_one()
        hash_data = {
            'id': self.id,
            'model_name': self.model_name,
            'res_id': self.res_id,
            'action_type': self.action_type,
            'user_id': self.user_id.id if self.user_id else None,
            'create_date': str(self.create_date) if self.create_date else None,
            'change_details': self.change_details,
            'previous_hash': self.previous_hash,
        }
        hash_string = json.dumps(hash_data, sort_keys=True)
        return hashlib.sha256(hash_string.encode()).hexdigest()

    def verify_integrity(self):
        """Verify the integrity of audit log chain"""
        logs = self.search([], order='id asc')
        previous_hash = '0' * 64

        for log in logs:
            # Verify previous hash chain
            if log.previous_hash != previous_hash:
                return {
                    'valid': False,
                    'error': f'Chain broken at log {log.id}',
                    'log_id': log.id
                }

            # Verify record hash
            computed_hash = log._compute_hash()
            if log.record_hash != computed_hash:
                return {
                    'valid': False,
                    'error': f'Hash mismatch at log {log.id}',
                    'log_id': log.id
                }

            previous_hash = log.record_hash

        return {'valid': True, 'total_logs': len(logs)}

    def unlink(self):
        """Prevent deletion of audit logs"""
        raise models.UserError(_('Audit logs cannot be deleted.'))


class AuditLogLine(models.Model):
    """
    Detailed change tracking for individual field changes
    """
    _name = 'audit.log.line'
    _description = 'Audit Log Line'
    _order = 'audit_log_id, field_name'

    audit_log_id = fields.Many2one(
        'audit.log',
        string='Audit Log',
        required=True,
        ondelete='cascade',
        index=True
    )

    field_name = fields.Char(
        string='Field Name',
        required=True
    )
    field_label = fields.Char(
        string='Field Label'
    )
    field_type = fields.Char(
        string='Field Type'
    )

    old_value = fields.Text(
        string='Old Value'
    )
    old_value_display = fields.Char(
        string='Old Value (Display)'
    )

    new_value = fields.Text(
        string='New Value'
    )
    new_value_display = fields.Char(
        string='New Value (Display)'
    )
```

### 7.2 Database Schema for Audit Tables

```sql
-- audit_log table structure
-- Created automatically by Odoo ORM

-- Additional indexes for performance
CREATE INDEX IF NOT EXISTS audit_log_model_res_idx
    ON audit_log (model_name, res_id);

CREATE INDEX IF NOT EXISTS audit_log_date_idx
    ON audit_log (create_date DESC);

CREATE INDEX IF NOT EXISTS audit_log_user_date_idx
    ON audit_log (user_id, create_date DESC);

CREATE INDEX IF NOT EXISTS audit_log_compliance_idx
    ON audit_log (compliance_category, create_date DESC);

CREATE INDEX IF NOT EXISTS audit_log_retention_idx
    ON audit_log (retention_date)
    WHERE is_archived = FALSE;

-- Partition table by year for large deployments
-- (Optional - for high-volume environments)

-- CREATE TABLE audit_log_y2026 PARTITION OF audit_log
--     FOR VALUES FROM ('2026-01-01') TO ('2027-01-01');

-- Archive table for records older than active period
CREATE TABLE IF NOT EXISTS audit_log_archive (
    LIKE audit_log INCLUDING ALL
);

-- Function to archive old records
CREATE OR REPLACE FUNCTION archive_old_audit_logs()
RETURNS INTEGER AS $$
DECLARE
    archived_count INTEGER;
BEGIN
    -- Move records older than 2 years to archive (keep 7 years total)
    WITH moved AS (
        DELETE FROM audit_log
        WHERE create_date < (CURRENT_DATE - INTERVAL '2 years')
        AND is_archived = FALSE
        RETURNING *
    )
    INSERT INTO audit_log_archive
    SELECT * FROM moved;

    GET DIAGNOSTICS archived_count = ROW_COUNT;
    RETURN archived_count;
END;
$$ LANGUAGE plpgsql;
```

---

## 8. USER ACTIVITY TRACKING

### 8.1 User Session Audit Model

```python
# models/user_session_audit.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.http import request


class UserSessionAudit(models.Model):
    """
    Track user login/logout and session activity
    """
    _name = 'user.session.audit'
    _description = 'User Session Audit'
    _order = 'login_time desc'

    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        index=True
    )
    login = fields.Char(
        string='Login Name',
        required=True
    )

    # Session details
    session_id = fields.Char(
        string='Session ID',
        index=True
    )
    login_time = fields.Datetime(
        string='Login Time',
        required=True,
        default=fields.Datetime.now
    )
    logout_time = fields.Datetime(
        string='Logout Time'
    )
    session_duration = fields.Float(
        string='Session Duration (hours)',
        compute='_compute_duration',
        store=True
    )

    # Connection details
    ip_address = fields.Char(
        string='IP Address'
    )
    user_agent = fields.Text(
        string='User Agent'
    )
    browser = fields.Char(
        string='Browser',
        compute='_compute_browser',
        store=True
    )

    # Session status
    status = fields.Selection([
        ('active', 'Active'),
        ('closed', 'Closed'),
        ('timeout', 'Timeout'),
        ('forced_logout', 'Forced Logout'),
    ], string='Status', default='active', index=True)

    # Activity summary
    action_count = fields.Integer(
        string='Actions Performed',
        compute='_compute_action_count'
    )

    @api.depends('login_time', 'logout_time')
    def _compute_duration(self):
        for record in self:
            if record.login_time and record.logout_time:
                delta = record.logout_time - record.login_time
                record.session_duration = delta.total_seconds() / 3600
            else:
                record.session_duration = 0

    @api.depends('user_agent')
    def _compute_browser(self):
        for record in self:
            if record.user_agent:
                ua = record.user_agent.lower()
                if 'chrome' in ua:
                    record.browser = 'Chrome'
                elif 'firefox' in ua:
                    record.browser = 'Firefox'
                elif 'safari' in ua:
                    record.browser = 'Safari'
                elif 'edge' in ua:
                    record.browser = 'Edge'
                else:
                    record.browser = 'Other'
            else:
                record.browser = 'Unknown'

    def _compute_action_count(self):
        AuditLog = self.env['audit.log']
        for record in self:
            domain = [
                ('user_id', '=', record.user_id.id),
                ('create_date', '>=', record.login_time),
            ]
            if record.logout_time:
                domain.append(('create_date', '<=', record.logout_time))
            record.action_count = AuditLog.search_count(domain)


class ResUsersAudit(models.Model):
    """
    Extend res.users for audit tracking
    """
    _inherit = 'res.users'

    session_audit_ids = fields.One2many(
        'user.session.audit',
        'user_id',
        string='Session History'
    )

    last_login = fields.Datetime(
        string='Last Login',
        compute='_compute_last_login'
    )

    def _compute_last_login(self):
        SessionAudit = self.env['user.session.audit']
        for user in self:
            last_session = SessionAudit.search([
                ('user_id', '=', user.id)
            ], order='login_time desc', limit=1)
            user.last_login = last_session.login_time if last_session else False

    @api.model
    def _login(self, db, login, password, user_agent_env):
        """Override login to create session audit"""
        uid = super()._login(db, login, password, user_agent_env)

        if uid:
            # Create session audit record
            self.env['user.session.audit'].sudo().create({
                'user_id': uid,
                'login': login,
                'session_id': request.session.sid if request else None,
                'ip_address': request.httprequest.remote_addr if request else None,
                'user_agent': request.httprequest.user_agent.string if request else None,
                'status': 'active',
            })

            # Create audit log entry
            self.env['audit.log'].sudo().create({
                'model_name': 'res.users',
                'res_id': uid,
                'res_name': login,
                'action_type': 'login',
                'user_id': uid,
                'ip_address': request.httprequest.remote_addr if request else None,
                'compliance_category': 'security',
            })

        return uid
```

### 8.2 Login/Logout Event Handler

```python
# controllers/session_controller.py
# -*- coding: utf-8 -*-

from odoo import http
from odoo.http import request
from odoo.addons.web.controllers.home import Home


class SessionAuditController(Home):
    """
    Controller to track user session events
    """

    @http.route('/web/session/logout', type='http', auth="user")
    def logout(self, redirect='/web'):
        """Override logout to record session end"""
        if request.session.uid:
            # Update session audit
            SessionAudit = request.env['user.session.audit'].sudo()
            active_session = SessionAudit.search([
                ('user_id', '=', request.session.uid),
                ('status', '=', 'active'),
            ], order='login_time desc', limit=1)

            if active_session:
                active_session.write({
                    'logout_time': fields.Datetime.now(),
                    'status': 'closed',
                })

            # Create audit log
            request.env['audit.log'].sudo().create({
                'model_name': 'res.users',
                'res_id': request.session.uid,
                'res_name': request.env.user.login,
                'action_type': 'logout',
                'user_id': request.session.uid,
                'ip_address': request.httprequest.remote_addr,
                'compliance_category': 'security',
            })

        return super().logout(redirect)
```

---

## 9. DOCUMENT CHANGE TRACKING

### 9.1 Document Audit Mixin

```python
# models/document_audit_mixin.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
import json


class DocumentAuditMixin(models.AbstractModel):
    """
    Mixin to add document-level audit tracking to any model
    """
    _name = 'document.audit.mixin'
    _description = 'Document Audit Mixin'

    # Track document lifecycle
    document_created_by = fields.Many2one(
        'res.users',
        string='Created By',
        default=lambda self: self.env.user,
        readonly=True
    )
    document_created_date = fields.Datetime(
        string='Created Date',
        default=fields.Datetime.now,
        readonly=True
    )
    document_modified_by = fields.Many2one(
        'res.users',
        string='Last Modified By',
        readonly=True
    )
    document_modified_date = fields.Datetime(
        string='Last Modified Date',
        readonly=True
    )
    document_version = fields.Integer(
        string='Version',
        default=1,
        readonly=True
    )

    def write(self, vals):
        """Override write to track modifications"""
        # Update modification metadata
        vals['document_modified_by'] = self.env.user.id
        vals['document_modified_date'] = fields.Datetime.now()

        # Increment version
        for record in self:
            vals['document_version'] = record.document_version + 1

        # Log changes to audit log
        for record in self:
            old_values = record.read(list(vals.keys()))[0]
            record._log_changes(old_values, vals)

        return super().write(vals)

    def _log_changes(self, old_values, new_values):
        """Create audit log entries for changes"""
        self.ensure_one()

        AuditLog = self.env['audit.log']

        changes = []
        for field_name, new_value in new_values.items():
            if field_name in ['document_modified_by', 'document_modified_date', 'document_version']:
                continue

            old_value = old_values.get(field_name)
            if old_value != new_value:
                changes.append({
                    'field': field_name,
                    'old': str(old_value),
                    'new': str(new_value)
                })

        if changes:
            AuditLog.create({
                'model_name': self._name,
                'res_id': self.id,
                'res_name': self.display_name if hasattr(self, 'display_name') else str(self.id),
                'action_type': 'write',
                'user_id': self.env.user.id,
                'change_details': json.dumps(changes),
                'compliance_category': self._get_compliance_category(),
            })

    def _get_compliance_category(self):
        """Override in inheriting models to set compliance category"""
        return 'general'
```

### 9.2 Financial Document Audit Extension

```python
# models/account_move_document_audit.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class AccountMoveDocumentAudit(models.Model):
    """
    Extended document audit for financial documents
    """
    _inherit = 'account.move'

    # Approval workflow tracking
    approval_history_ids = fields.One2many(
        'account.move.approval.history',
        'move_id',
        string='Approval History'
    )

    def _get_compliance_category(self):
        """Set compliance category based on move type"""
        if self.move_type in ['out_invoice', 'out_refund']:
            return 'vat'  # Sales VAT
        elif self.move_type in ['in_invoice', 'in_refund']:
            return 'ait'  # Purchase AIT
        return 'financial'

    def action_post(self):
        """Override to create approval history"""
        result = super().action_post()

        for move in self:
            # Create approval history
            self.env['account.move.approval.history'].create({
                'move_id': move.id,
                'action': 'post',
                'user_id': self.env.user.id,
                'date': fields.Datetime.now(),
                'notes': 'Document posted',
            })

        return result

    def button_draft(self):
        """Override to create approval history"""
        for move in self:
            # Create approval history
            self.env['account.move.approval.history'].create({
                'move_id': move.id,
                'action': 'reset_to_draft',
                'user_id': self.env.user.id,
                'date': fields.Datetime.now(),
                'notes': 'Document reset to draft',
            })

        return super().button_draft()


class AccountMoveApprovalHistory(models.Model):
    """
    Track approval workflow for invoices
    """
    _name = 'account.move.approval.history'
    _description = 'Invoice Approval History'
    _order = 'date desc'

    move_id = fields.Many2one(
        'account.move',
        string='Invoice',
        required=True,
        ondelete='cascade'
    )

    action = fields.Selection([
        ('create', 'Created'),
        ('submit', 'Submitted'),
        ('approve', 'Approved'),
        ('reject', 'Rejected'),
        ('post', 'Posted'),
        ('cancel', 'Cancelled'),
        ('reset_to_draft', 'Reset to Draft'),
    ], string='Action', required=True)

    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True
    )
    date = fields.Datetime(
        string='Date',
        required=True
    )
    notes = fields.Text(
        string='Notes'
    )
```

---

## 10. FINANCIAL TRANSACTION AUDIT

### 10.1 GL Transaction Audit

```python
# models/gl_transaction_audit.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class GLTransactionAudit(models.Model):
    """
    Comprehensive audit for General Ledger transactions
    """
    _name = 'gl.transaction.audit'
    _description = 'GL Transaction Audit'
    _order = 'transaction_date desc'

    # Transaction reference
    move_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        required=True,
        ondelete='cascade'
    )
    move_line_id = fields.Many2one(
        'account.move.line',
        string='Journal Item',
        ondelete='cascade'
    )

    # Transaction details
    transaction_date = fields.Date(
        string='Transaction Date',
        required=True
    )
    account_id = fields.Many2one(
        'account.account',
        string='Account',
        required=True
    )
    account_code = fields.Char(
        string='Account Code',
        related='account_id.code',
        store=True
    )

    # Amount details
    debit = fields.Monetary(
        string='Debit',
        currency_field='company_currency_id'
    )
    credit = fields.Monetary(
        string='Credit',
        currency_field='company_currency_id'
    )
    balance = fields.Monetary(
        string='Balance',
        currency_field='company_currency_id'
    )

    # Reference
    partner_id = fields.Many2one(
        'res.partner',
        string='Partner'
    )
    ref = fields.Char(
        string='Reference'
    )

    # Audit metadata
    company_currency_id = fields.Many2one(
        'res.currency',
        related='move_id.company_currency_id'
    )
    created_by = fields.Many2one(
        'res.users',
        string='Created By'
    )
    posted_by = fields.Many2one(
        'res.users',
        string='Posted By'
    )

    # Compliance
    vat_amount = fields.Monetary(
        string='VAT Amount',
        currency_field='company_currency_id'
    )
    ait_amount = fields.Monetary(
        string='AIT Amount',
        currency_field='company_currency_id'
    )


class GLAuditReport(models.TransientModel):
    """
    Wizard to generate GL audit reports
    """
    _name = 'gl.audit.report.wizard'
    _description = 'GL Audit Report Wizard'

    date_from = fields.Date(
        string='From Date',
        required=True
    )
    date_to = fields.Date(
        string='To Date',
        required=True
    )
    account_ids = fields.Many2many(
        'account.account',
        string='Accounts'
    )
    partner_ids = fields.Many2many(
        'res.partner',
        string='Partners'
    )
    user_ids = fields.Many2many(
        'res.users',
        string='Users'
    )
    include_draft = fields.Boolean(
        string='Include Draft Entries',
        default=False
    )

    def generate_report(self):
        """Generate GL audit report"""
        domain = [
            ('date', '>=', self.date_from),
            ('date', '<=', self.date_to),
        ]

        if not self.include_draft:
            domain.append(('parent_state', '=', 'posted'))

        if self.account_ids:
            domain.append(('account_id', 'in', self.account_ids.ids))

        if self.partner_ids:
            domain.append(('partner_id', 'in', self.partner_ids.ids))

        lines = self.env['account.move.line'].search(domain, order='date, id')

        # Return action to display results
        return {
            'name': _('GL Audit Report'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.move.line',
            'view_mode': 'tree,form',
            'domain': [('id', 'in', lines.ids)],
            'context': {
                'search_default_group_by_account': True,
            }
        }
```

### 10.2 VAT/AIT Transaction Audit

```python
# models/tax_transaction_audit.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class VATTransactionAudit(models.Model):
    """
    Audit trail for VAT transactions
    """
    _name = 'vat.transaction.audit'
    _description = 'VAT Transaction Audit'
    _order = 'create_date desc'

    # Reference
    transaction_id = fields.Many2one(
        'vat.transaction',
        string='VAT Transaction'
    )
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice'
    )

    # VAT details
    vat_type = fields.Selection([
        ('output', 'Output VAT'),
        ('input', 'Input VAT'),
    ], string='VAT Type')

    taxable_amount = fields.Monetary(
        string='Taxable Amount',
        currency_field='currency_id'
    )
    vat_amount = fields.Monetary(
        string='VAT Amount',
        currency_field='currency_id'
    )
    vat_rate = fields.Float(
        string='VAT Rate'
    )

    # Partner
    partner_id = fields.Many2one(
        'res.partner',
        string='Partner'
    )
    partner_bin = fields.Char(
        string='Partner BIN'
    )

    # Mushak reference
    mushak_number = fields.Char(
        string='Mushak Number'
    )
    mushak_date = fields.Date(
        string='Mushak Date'
    )

    # Audit
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency'
    )
    created_by = fields.Many2one(
        'res.users',
        string='Created By'
    )

    # Compliance status
    compliance_status = fields.Selection([
        ('pending', 'Pending'),
        ('reported', 'Reported in Mushak 9.1'),
        ('paid', 'VAT Paid'),
        ('audited', 'Audited'),
    ], string='Compliance Status', default='pending')


class AITTransactionAudit(models.Model):
    """
    Audit trail for AIT transactions
    """
    _name = 'ait.transaction.audit'
    _description = 'AIT Transaction Audit'
    _order = 'create_date desc'

    # Reference
    transaction_id = fields.Many2one(
        'ait.transaction',
        string='AIT Transaction'
    )
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice'
    )

    # AIT details
    invoice_amount = fields.Monetary(
        string='Invoice Amount',
        currency_field='currency_id'
    )
    ait_rate = fields.Float(
        string='AIT Rate'
    )
    ait_amount = fields.Monetary(
        string='AIT Amount',
        currency_field='currency_id'
    )

    # Supplier
    partner_id = fields.Many2one(
        'res.partner',
        string='Supplier'
    )
    partner_tin = fields.Char(
        string='Supplier TIN'
    )
    has_tin = fields.Boolean(
        string='Has Valid TIN'
    )

    # Challan
    challan_number = fields.Char(
        string='Challan Number'
    )
    challan_date = fields.Date(
        string='Challan Date'
    )

    # Certificate
    certificate_issued = fields.Boolean(
        string='Certificate Issued'
    )
    certificate_date = fields.Date(
        string='Certificate Date'
    )

    # Audit
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency'
    )
    created_by = fields.Many2one(
        'res.users',
        string='Created By'
    )

    # Compliance status
    compliance_status = fields.Selection([
        ('deducted', 'Deducted'),
        ('deposited', 'Deposited to Treasury'),
        ('certificate_issued', 'Certificate Issued'),
        ('audited', 'Audited'),
    ], string='Compliance Status', default='deducted')
```

---

## 11. SECURITY AND ACCESS CONTROL

### 11.1 Audit Trail Security Model

```xml
<!-- security/audit_security.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Audit Trail Security Groups -->

    <record id="group_audit_user" model="res.groups">
        <field name="name">Audit User</field>
        <field name="category_id" ref="base.module_category_hidden"/>
        <field name="comment">Can view audit logs</field>
    </record>

    <record id="group_audit_manager" model="res.groups">
        <field name="name">Audit Manager</field>
        <field name="category_id" ref="base.module_category_hidden"/>
        <field name="implied_ids" eval="[(4, ref('group_audit_user'))]"/>
        <field name="comment">Can manage audit configuration and reports</field>
    </record>

    <record id="group_audit_admin" model="res.groups">
        <field name="name">Audit Administrator</field>
        <field name="category_id" ref="base.module_category_hidden"/>
        <field name="implied_ids" eval="[(4, ref('group_audit_manager'))]"/>
        <field name="comment">Full audit trail administration</field>
    </record>

    <!-- Record Rules -->

    <!-- Audit logs are read-only for all -->
    <record id="audit_log_rule_read" model="ir.rule">
        <field name="name">Audit Log: Read Only</field>
        <field name="model_id" ref="model_audit_log"/>
        <field name="domain_force">[(1, '=', 1)]</field>
        <field name="perm_read" eval="True"/>
        <field name="perm_write" eval="False"/>
        <field name="perm_create" eval="False"/>
        <field name="perm_unlink" eval="False"/>
    </record>

    <!-- Only system can create audit logs -->
    <record id="audit_log_rule_create" model="ir.rule">
        <field name="name">Audit Log: Create System Only</field>
        <field name="model_id" ref="model_audit_log"/>
        <field name="groups" eval="[(4, ref('base.group_system'))]"/>
        <field name="domain_force">[(1, '=', 1)]</field>
        <field name="perm_read" eval="True"/>
        <field name="perm_write" eval="False"/>
        <field name="perm_create" eval="True"/>
        <field name="perm_unlink" eval="False"/>
    </record>

</odoo>
```

### 11.2 Access Control Matrix

```csv
# security/ir.model.access.csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_audit_log_user,audit.log.user,model_audit_log,group_audit_user,1,0,0,0
access_audit_log_manager,audit.log.manager,model_audit_log,group_audit_manager,1,0,0,0
access_audit_log_admin,audit.log.admin,model_audit_log,group_audit_admin,1,0,0,0
access_audit_log_line_user,audit.log.line.user,model_audit_log_line,group_audit_user,1,0,0,0
access_user_session_audit_user,user.session.audit.user,model_user_session_audit,group_audit_user,1,0,0,0
access_vat_transaction_audit_user,vat.transaction.audit.user,model_vat_transaction_audit,group_audit_user,1,0,0,0
access_ait_transaction_audit_user,ait.transaction.audit.user,model_ait_transaction_audit,group_audit_user,1,0,0,0
```

### 11.3 Tamper Prevention Controls

```python
# models/audit_tamper_prevention.py
# -*- coding: utf-8 -*-

from odoo import api, models, _
from odoo.exceptions import UserError


class AuditTamperPrevention(models.Model):
    """
    Prevent tampering with audit logs
    """
    _inherit = 'audit.log'

    def write(self, vals):
        """Prevent modification of audit logs"""
        raise UserError(_('Audit logs cannot be modified.'))

    def unlink(self):
        """Prevent deletion of audit logs"""
        raise UserError(_('Audit logs cannot be deleted.'))

    @api.model
    def _register_hook(self):
        """Register database trigger to prevent direct SQL tampering"""
        # This would be implemented as a PostgreSQL trigger
        pass


# PostgreSQL trigger to prevent tampering (run separately)
"""
CREATE OR REPLACE FUNCTION prevent_audit_tampering()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'DELETE' THEN
        RAISE EXCEPTION 'Audit logs cannot be deleted';
    ELSIF TG_OP = 'UPDATE' THEN
        RAISE EXCEPTION 'Audit logs cannot be modified';
    END IF;
    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER audit_log_tamper_prevention
    BEFORE UPDATE OR DELETE ON audit_log
    FOR EACH ROW
    EXECUTE FUNCTION prevent_audit_tampering();
"""
```

---

## 12. RETENTION POLICY CONFIGURATION

### 12.1 Retention Policy Model

```python
# models/retention_policy.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from datetime import timedelta


class RetentionPolicy(models.Model):
    """
    Configure data retention policies
    """
    _name = 'retention.policy'
    _description = 'Data Retention Policy'

    name = fields.Char(
        string='Policy Name',
        required=True
    )
    model_id = fields.Many2one(
        'ir.model',
        string='Model',
        required=True
    )
    model_name = fields.Char(
        string='Model Name',
        related='model_id.model'
    )

    retention_years = fields.Integer(
        string='Retention Years',
        required=True,
        default=7,
        help='Number of years to retain records'
    )

    date_field = fields.Char(
        string='Date Field',
        required=True,
        default='create_date',
        help='Field to use for retention calculation'
    )

    archive_enabled = fields.Boolean(
        string='Archive Enabled',
        default=True,
        help='Archive records instead of keeping in main table'
    )

    archive_after_years = fields.Integer(
        string='Archive After Years',
        default=2,
        help='Move to archive after this many years'
    )

    is_active = fields.Boolean(
        string='Active',
        default=True
    )

    # Compliance reference
    regulatory_basis = fields.Char(
        string='Regulatory Basis',
        help='Reference to regulation requiring this retention'
    )

    last_archive_date = fields.Date(
        string='Last Archive Date',
        readonly=True
    )
    last_archive_count = fields.Integer(
        string='Records Archived',
        readonly=True
    )


class RetentionPolicyDefault(models.Model):
    """
    Default retention policies for Smart Distribution
    """
    _name = 'retention.policy.default'
    _description = 'Default Retention Policies'

    @api.model
    def create_default_policies(self):
        """Create default retention policies"""
        policies = [
            {
                'name': 'Financial Transactions (VAT)',
                'model': 'account.move',
                'retention_years': 7,
                'regulatory_basis': 'VAT Act 2012 Section 35',
            },
            {
                'name': 'Audit Logs',
                'model': 'audit.log',
                'retention_years': 7,
                'regulatory_basis': 'VAT Act 2012 Section 35',
            },
            {
                'name': 'User Session Logs',
                'model': 'user.session.audit',
                'retention_years': 7,
                'regulatory_basis': 'Internal Audit Policy',
            },
            {
                'name': 'VAT Transactions',
                'model': 'vat.transaction',
                'retention_years': 7,
                'regulatory_basis': 'VAT Act 2012 Section 35',
            },
            {
                'name': 'AIT Transactions',
                'model': 'ait.transaction',
                'retention_years': 7,
                'regulatory_basis': 'Income Tax Ordinance 1984',
            },
            {
                'name': 'Stock Movements',
                'model': 'stock.move',
                'retention_years': 7,
                'regulatory_basis': 'VAT Act 2012 Section 35',
            },
        ]

        RetentionPolicy = self.env['retention.policy']
        IrModel = self.env['ir.model']

        for policy_data in policies:
            model = IrModel.search([('model', '=', policy_data['model'])], limit=1)
            if model:
                existing = RetentionPolicy.search([('model_id', '=', model.id)])
                if not existing:
                    RetentionPolicy.create({
                        'name': policy_data['name'],
                        'model_id': model.id,
                        'retention_years': policy_data['retention_years'],
                        'regulatory_basis': policy_data['regulatory_basis'],
                    })
```

### 12.2 Archive Scheduled Action

```python
# models/archive_scheduler.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class ArchiveScheduler(models.Model):
    """
    Scheduled archival of old records
    """
    _name = 'archive.scheduler'
    _description = 'Archive Scheduler'

    @api.model
    def run_archive_job(self):
        """
        Scheduled job to archive old records
        Run monthly via ir.cron
        """
        policies = self.env['retention.policy'].search([
            ('is_active', '=', True),
            ('archive_enabled', '=', True),
        ])

        for policy in policies:
            try:
                archived_count = self._archive_records(policy)
                policy.write({
                    'last_archive_date': fields.Date.today(),
                    'last_archive_count': archived_count,
                })
                _logger.info(
                    'Archived %d records for model %s',
                    archived_count,
                    policy.model_name
                )
            except Exception as e:
                _logger.error(
                    'Error archiving records for %s: %s',
                    policy.model_name,
                    str(e)
                )

    def _archive_records(self, policy):
        """Archive records based on policy"""
        Model = self.env[policy.model_name]

        # Calculate archive date
        archive_date = datetime.now() - timedelta(days=policy.archive_after_years * 365)

        # Find records to archive
        domain = [
            (policy.date_field, '<', archive_date),
        ]

        # For models with is_archived field
        if 'is_archived' in Model._fields:
            domain.append(('is_archived', '=', False))

        records = Model.search(domain)

        # Mark as archived (or move to archive table)
        if 'is_archived' in Model._fields:
            records.write({'is_archived': True})

        return len(records)
```

### 12.3 Cron Job Configuration

```xml
<!-- data/archive_cron.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="ir_cron_archive_records" model="ir.cron">
        <field name="name">Archive Old Records</field>
        <field name="model_id" ref="model_archive_scheduler"/>
        <field name="state">code</field>
        <field name="code">model.run_archive_job()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">months</field>
        <field name="numbercall">-1</field>
        <field name="active">True</field>
        <field name="priority">100</field>
    </record>
</odoo>
```

---

## 13. AUDIT REPORTS AND QUERIES

### 13.1 Standard Audit Reports

#### 13.1.1 User Activity Report

```python
# reports/user_activity_report.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class UserActivityReport(models.TransientModel):
    """
    User Activity Audit Report
    """
    _name = 'user.activity.report.wizard'
    _description = 'User Activity Report'

    date_from = fields.Date(
        string='From Date',
        required=True
    )
    date_to = fields.Date(
        string='To Date',
        required=True
    )
    user_ids = fields.Many2many(
        'res.users',
        string='Users'
    )
    action_types = fields.Many2many(
        'audit.action.type',
        string='Action Types'
    )

    def generate_report(self):
        """Generate user activity report"""
        domain = [
            ('create_date', '>=', self.date_from),
            ('create_date', '<=', self.date_to),
        ]

        if self.user_ids:
            domain.append(('user_id', 'in', self.user_ids.ids))

        logs = self.env['audit.log'].search(domain, order='create_date desc')

        return {
            'name': _('User Activity Report'),
            'type': 'ir.actions.act_window',
            'res_model': 'audit.log',
            'view_mode': 'tree,pivot,graph',
            'domain': [('id', 'in', logs.ids)],
            'context': {
                'search_default_group_by_user': True,
                'search_default_group_by_action_type': True,
            }
        }
```

#### 13.1.2 Financial Audit Report

```python
# reports/financial_audit_report.py
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class FinancialAuditReport(models.TransientModel):
    """
    Financial Transaction Audit Report
    """
    _name = 'financial.audit.report.wizard'
    _description = 'Financial Audit Report'

    date_from = fields.Date(
        string='From Date',
        required=True
    )
    date_to = fields.Date(
        string='To Date',
        required=True
    )
    journal_ids = fields.Many2many(
        'account.journal',
        string='Journals'
    )
    amount_min = fields.Float(
        string='Minimum Amount'
    )
    amount_max = fields.Float(
        string='Maximum Amount'
    )
    include_vat = fields.Boolean(
        string='Include VAT Details',
        default=True
    )
    include_ait = fields.Boolean(
        string='Include AIT Details',
        default=True
    )

    def generate_report(self):
        """Generate financial audit report"""
        # Build domain
        domain = [
            ('date', '>=', self.date_from),
            ('date', '<=', self.date_to),
            ('parent_state', '=', 'posted'),
        ]

        if self.journal_ids:
            domain.append(('journal_id', 'in', self.journal_ids.ids))

        if self.amount_min:
            domain.append(('debit', '>=', self.amount_min))

        if self.amount_max:
            domain.append(('debit', '<=', self.amount_max))

        lines = self.env['account.move.line'].search(domain)

        # Generate Excel report
        return {
            'type': 'ir.actions.report',
            'report_name': 'smart_distribution_audit.financial_audit_xlsx',
            'report_type': 'xlsx',
            'data': {
                'lines': lines.ids,
                'date_from': str(self.date_from),
                'date_to': str(self.date_to),
                'include_vat': self.include_vat,
                'include_ait': self.include_ait,
            }
        }
```

### 13.2 Compliance Audit Queries

```sql
-- Common Audit Queries for Smart Distribution ERP

-- 1. User Login Activity (Last 30 days)
SELECT
    u.login,
    u.name as user_name,
    COUNT(*) as login_count,
    MAX(usa.login_time) as last_login,
    STRING_AGG(DISTINCT usa.ip_address, ', ') as ip_addresses
FROM user_session_audit usa
JOIN res_users u ON usa.user_id = u.id
WHERE usa.login_time >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY u.login, u.name
ORDER BY login_count DESC;

-- 2. Document Changes by User (This Month)
SELECT
    u.login,
    u.name as user_name,
    al.model_name,
    al.action_type,
    COUNT(*) as action_count
FROM audit_log al
JOIN res_users u ON al.user_id = u.id
WHERE al.create_date >= DATE_TRUNC('month', CURRENT_DATE)
GROUP BY u.login, u.name, al.model_name, al.action_type
ORDER BY action_count DESC;

-- 3. Financial Transactions Audit
SELECT
    am.name as invoice_number,
    am.invoice_date,
    am.move_type,
    am.amount_total,
    am.state,
    rp.name as partner_name,
    u.login as created_by,
    am.create_date
FROM account_move am
JOIN res_partner rp ON am.partner_id = rp.id
JOIN res_users u ON am.create_uid = u.id
WHERE am.move_type IN ('out_invoice', 'in_invoice')
AND am.invoice_date >= CURRENT_DATE - INTERVAL '30 days'
ORDER BY am.invoice_date DESC;

-- 4. VAT Transactions Summary
SELECT
    DATE_TRUNC('month', vt.create_date) as month,
    vt.vat_type,
    COUNT(*) as transaction_count,
    SUM(vt.taxable_amount) as total_taxable,
    SUM(vt.vat_amount) as total_vat
FROM vat_transaction vt
WHERE vt.create_date >= CURRENT_DATE - INTERVAL '12 months'
GROUP BY DATE_TRUNC('month', vt.create_date), vt.vat_type
ORDER BY month DESC, vat_type;

-- 5. AIT Deductions Summary
SELECT
    DATE_TRUNC('month', at.create_date) as month,
    COUNT(*) as transaction_count,
    SUM(at.invoice_amount) as total_invoice_amount,
    SUM(at.ait_amount) as total_ait_deducted,
    COUNT(CASE WHEN at.certificate_issued THEN 1 END) as certificates_issued
FROM ait_transaction at
WHERE at.create_date >= CURRENT_DATE - INTERVAL '12 months'
GROUP BY DATE_TRUNC('month', at.create_date)
ORDER BY month DESC;

-- 6. Audit Trail Integrity Check
SELECT
    id,
    create_date,
    record_hash,
    previous_hash,
    CASE
        WHEN LAG(record_hash) OVER (ORDER BY id) = previous_hash THEN 'Valid'
        WHEN id = (SELECT MIN(id) FROM audit_log) THEN 'First Record'
        ELSE 'CHAIN BROKEN'
    END as integrity_status
FROM audit_log
ORDER BY id;

-- 7. High-Value Transaction Audit
SELECT
    am.name,
    am.invoice_date,
    am.amount_total,
    rp.name as partner,
    u.login as created_by,
    am.state
FROM account_move am
JOIN res_partner rp ON am.partner_id = rp.id
JOIN res_users u ON am.create_uid = u.id
WHERE am.amount_total > 100000  -- BDT 100,000
AND am.invoice_date >= CURRENT_DATE - INTERVAL '30 days'
ORDER BY am.amount_total DESC;

-- 8. Master Data Changes Audit
SELECT
    al.create_date,
    al.model_name,
    al.res_name,
    al.action_type,
    al.change_details,
    u.login as changed_by
FROM audit_log al
JOIN res_users u ON al.user_id = u.id
WHERE al.model_name IN ('res.partner', 'product.template', 'product.product')
AND al.action_type = 'write'
AND al.create_date >= CURRENT_DATE - INTERVAL '7 days'
ORDER BY al.create_date DESC;

-- 9. Security Events Audit
SELECT
    al.create_date,
    al.action_type,
    al.res_name as user_login,
    al.ip_address,
    u.name as user_name
FROM audit_log al
LEFT JOIN res_users u ON al.user_id = u.id
WHERE al.action_type IN ('login', 'logout', 'access_denied')
AND al.create_date >= CURRENT_DATE - INTERVAL '7 days'
ORDER BY al.create_date DESC;

-- 10. Data Retention Status
SELECT
    model_name,
    COUNT(*) as total_records,
    MIN(create_date) as oldest_record,
    MAX(create_date) as newest_record,
    COUNT(CASE WHEN create_date < CURRENT_DATE - INTERVAL '7 years' THEN 1 END) as beyond_retention
FROM audit_log
GROUP BY model_name
ORDER BY total_records DESC;
```

---

## 14. TESTING AND VALIDATION

### 14.1 Audit Trail Test Cases

| Test ID | Test Case | Expected Result | Priority |
|---------|-----------|-----------------|----------|
| AT-001 | Create invoice and verify audit log | Audit log entry created | Critical |
| AT-002 | Modify invoice and verify field tracking | Old/new values logged | Critical |
| AT-003 | Post invoice and verify state change log | State change logged | Critical |
| AT-004 | Cancel invoice and verify audit | Cancellation logged with reason | Critical |
| AT-005 | Login and verify session audit | Session audit created | High |
| AT-006 | Logout and verify session closure | Session closed, duration calculated | High |
| AT-007 | Modify customer credit limit | Change logged with values | High |
| AT-008 | Stock move and verify inventory audit | Movement logged | High |
| AT-009 | Attempt to delete audit log | Deletion prevented | Critical |
| AT-010 | Attempt to modify audit log | Modification prevented | Critical |
| AT-011 | Verify audit log hash chain | Hash chain valid | High |
| AT-012 | Generate user activity report | Report generated correctly | Medium |
| AT-013 | VAT transaction audit | VAT details logged | High |
| AT-014 | AIT deduction audit | AIT details logged | High |
| AT-015 | Archive old records | Records archived correctly | Medium |

### 14.2 Test Execution Script

```python
# tests/test_audit_trail.py
# -*- coding: utf-8 -*-

from odoo.tests.common import TransactionCase
from odoo.exceptions import UserError
from datetime import datetime, timedelta


class TestAuditTrail(TransactionCase):
    """Test cases for Audit Trail functionality"""

    def setUp(self):
        super().setUp()
        self.AuditLog = self.env['audit.log']
        self.Partner = self.env['res.partner']
        self.AccountMove = self.env['account.move']

    def test_partner_change_audit(self):
        """Test that partner changes are logged"""
        # Create partner
        partner = self.Partner.create({
            'name': 'Test Customer',
            'credit_limit': 100000,
        })

        # Modify partner
        partner.write({'credit_limit': 200000})

        # Verify audit log
        logs = self.AuditLog.search([
            ('model_name', '=', 'res.partner'),
            ('res_id', '=', partner.id),
            ('action_type', '=', 'write'),
        ])

        self.assertTrue(logs, "Audit log should be created for partner change")

    def test_audit_log_immutability(self):
        """Test that audit logs cannot be modified or deleted"""
        # Create an audit log (normally done by system)
        log = self.AuditLog.sudo().create({
            'model_name': 'test.model',
            'res_id': 1,
            'action_type': 'create',
            'user_id': self.env.user.id,
        })

        # Attempt to modify
        with self.assertRaises(UserError):
            log.write({'action_type': 'write'})

        # Attempt to delete
        with self.assertRaises(UserError):
            log.unlink()

    def test_hash_chain_integrity(self):
        """Test audit log hash chain integrity"""
        # Create multiple logs
        for i in range(5):
            self.AuditLog.sudo().create({
                'model_name': 'test.model',
                'res_id': i,
                'action_type': 'create',
                'user_id': self.env.user.id,
            })

        # Verify integrity
        result = self.AuditLog.sudo().verify_integrity()
        self.assertTrue(result['valid'], "Hash chain should be valid")

    def test_invoice_audit_trail(self):
        """Test invoice creation and posting audit"""
        # Create invoice
        invoice = self.AccountMove.create({
            'move_type': 'out_invoice',
            'partner_id': self.Partner.create({'name': 'Test'}).id,
        })

        # Post invoice
        invoice.action_post()

        # Verify audit logs
        create_log = self.AuditLog.search([
            ('model_name', '=', 'account.move'),
            ('res_id', '=', invoice.id),
            ('action_type', '=', 'create'),
        ])
        self.assertTrue(create_log, "Create audit log should exist")

        post_log = self.AuditLog.search([
            ('model_name', '=', 'account.move'),
            ('res_id', '=', invoice.id),
            ('action_type', '=', 'approve'),
        ])
        self.assertTrue(post_log, "Post audit log should exist")
```

### 14.3 Validation Checklist

| # | Validation Item | Method | Frequency | Status |
|---|-----------------|--------|-----------|--------|
| 1 | Audit log creation | Automated test | Per deployment | [ ] |
| 2 | Hash chain integrity | Automated verification | Daily | [ ] |
| 3 | User session tracking | Manual review | Weekly | [ ] |
| 4 | Financial transaction audit | Report review | Monthly | [ ] |
| 5 | VAT/AIT audit completeness | Reconciliation | Monthly | [ ] |
| 6 | Retention policy compliance | Archive check | Quarterly | [ ] |
| 7 | Access control verification | Permission audit | Quarterly | [ ] |
| 8 | Tamper prevention test | Security test | Annual | [ ] |

---

## 15. APPENDICES

### Appendix A: Audit Configuration Checklist

| # | Configuration Item | Setting | Verified | Status |
|---|---------------------|---------|----------|--------|
| 1 | Mail thread enabled on critical models | Yes | [ ] | [ ] |
| 2 | Field tracking on critical fields | Yes | [ ] | [ ] |
| 3 | Audit log model installed | Yes | [ ] | [ ] |
| 4 | User session tracking enabled | Yes | [ ] | [ ] |
| 5 | Security groups configured | Yes | [ ] | [ ] |
| 6 | Retention policies created | Yes | [ ] | [ ] |
| 7 | Archive cron job scheduled | Yes | [ ] | [ ] |
| 8 | Database triggers installed | Yes | [ ] | [ ] |
| 9 | Audit reports configured | Yes | [ ] | [ ] |
| 10 | Hash chain verification scheduled | Yes | [ ] | [ ] |

### Appendix B: Compliance Mapping

| Regulation | Requirement | Implementation | Status |
|------------|-------------|----------------|--------|
| VAT Act Section 35 | 7-year retention | Retention policy | [ ] |
| VAT Act Section 35 | Complete transaction records | Field tracking | [ ] |
| VAT Act Section 35 | Available for inspection | Query reports | [ ] |
| ITO 1984 | AIT deduction records | AIT audit table | [ ] |
| ITO 1984 | TIN verification | TIN validation log | [ ] |
| Customs Act | Import documentation | Document audit | [ ] |

### Appendix C: Audit Log Field Reference

| Field | Type | Description | Index |
|-------|------|-------------|-------|
| id | Integer | Primary key | Yes |
| model_name | Char | Audited model name | Yes |
| res_id | Integer | Audited record ID | Yes |
| res_name | Char | Record display name | No |
| action_type | Selection | Type of action | Yes |
| user_id | Many2one | User who performed action | Yes |
| user_login | Char | Preserved user login | No |
| ip_address | Char | Client IP address | No |
| create_date | Datetime | Action timestamp | Yes |
| change_details | Text | JSON of changes | No |
| record_hash | Char | Integrity hash | No |
| previous_hash | Char | Chain link hash | No |
| compliance_category | Selection | Regulatory category | Yes |
| retention_date | Date | Retention expiry | Yes |
| is_archived | Boolean | Archive status | Yes |

### Appendix D: Performance Optimization

| Optimization | Implementation | Impact |
|--------------|----------------|--------|
| Indexed columns | Create indexes on frequently queried columns | Query speed |
| Table partitioning | Partition by year for large datasets | Query speed |
| Archive strategy | Move old records to archive tables | Table size |
| Async logging | Queue audit writes for high-volume | Response time |
| Batch processing | Process multiple logs in batches | Throughput |

### Appendix E: Emergency Procedures

| Scenario | Action | Contact |
|----------|--------|---------|
| Hash chain broken | Run integrity repair script | IT Admin |
| Audit log corruption | Restore from backup | DBA |
| Unauthorized access attempt | Lock account, investigate | Security |
| Storage full | Emergency archive, expand storage | IT Admin |
| Audit report failure | Use SQL queries directly | DBA |

---

## DOCUMENT APPROVAL

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Prepared By | Lead Technical Architect | | February 04, 2026 |
| Reviewed By | Security Officer | | |
| Approved By | IT Director | | |

---

## REVISION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Lead Technical Architect | Initial creation |

---

**END OF DOCUMENT**

*This document is part of the Smart Distribution ERP Implementation project and should be read in conjunction with COMP-001 (Bangladesh Customs Regulations Reference Guide), COMP-002 (VAT Act Compliance Checklist), and FND-006 (Data Migration Strategy).*
