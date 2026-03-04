# BANGLADESH VAT/AIT COMPLIANCE MODULE - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-004 | Phase 2: Module Technical Specifications

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | MOD-004 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 03, 2026 |
| Priority | Critical ⭐⭐⭐⭐⭐ |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Bangladesh Tax Regulatory Framework](#2-bangladesh-tax-regulatory-framework)
3. [Functional Specifications](#3-functional-specifications)
4. [Data Models (Complete Python Code)](#4-data-models-complete-python-code)
5. [VAT Calculation Logic](#5-vat-calculation-logic)
6. [Mushak Forms Implementation](#6-mushak-forms-implementation)
7. [Views and User Interface (XML)](#7-views-and-user-interface-xml)
8. [QWeb Report Templates](#8-qweb-report-templates)
9. [AIT (Advance Income Tax) Module](#9-ait-advance-income-tax-module)
10. [TIN and BIN Management](#10-tin-and-bin-management)
11. [Integration with Accounting](#11-integration-with-accounting)
12. [Security and Access Control](#12-security-and-access-control)
13. [Testing Requirements](#13-testing-requirements)
14. [Performance Considerations](#14-performance-considerations)
15. [Implementation Guidelines](#15-implementation-guidelines)
16. [Appendices](#16-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

The Bangladesh VAT/AIT Compliance Module is a **mission-critical custom module** developed to ensure full compliance with the National Board of Revenue (NBR) Bangladesh tax regulations. This module automates Value Added Tax (VAT) and Advance Income Tax (AIT) calculations, generates statutory Mushak forms, and maintains comprehensive audit trails for tax compliance.

**Current State Challenges:**
- Manual VAT calculations with 10-15% error rates
- Time-consuming Mushak form preparation (2-3 days monthly)
- Difficulty tracking input and output VAT balances
- Manual AIT calculations and challan management
- No systematic TIN/BIN validation
- Missing VAT challan attachments in accounting entries
- Risk of non-compliance penalties from NBR

**Target State Benefits:**
- Automated 15% VAT calculation on all eligible transactions
- One-click generation of Mushak 6.3, 9.1, and 6.2.1 forms
- Real-time VAT liability tracking
- Automated AIT calculation at source
- Integrated challan attachment workflow
- TIN/BIN validation with NBR format compliance
- Zero manual calculation errors

### 1.2 Module Objectives

| Objective ID | Objective Description | Target Metric |
|--------------|----------------------|---------------|
| OBJ-VAT-001 | Automate 15% VAT calculation on all sales/purchases | 100% automation |
| OBJ-VAT-002 | Generate Mushak 6.3 (Tax Invoice) automatically | < 1 second per invoice |
| OBJ-VAT-003 | Generate Mushak 9.1 (VAT Return) monthly | < 5 minutes |
| OBJ-VAT-004 | Generate Mushak 6.2.1 (Purchase Register) | < 2 minutes |
| OBJ-VAT-005 | Track input VAT vs output VAT balance | Real-time |
| OBJ-AIT-001 | Automate AIT calculation on purchases | 100% automation |
| OBJ-AIT-002 | Manage AIT challan attachments | 100% compliance |
| OBJ-TAX-001 | Validate TIN/BIN format compliance | 100% validation |
| OBJ-TAX-002 | Integrate VAT entries with Accounting | Seamless |
| OBJ-TAX-003 | Maintain 7-year audit trail | Full compliance |

### 1.3 Success Criteria

The VAT/AIT Compliance Module will be considered successfully implemented when:

1. **Functional Success:**
   - All sales transactions automatically calculate 15% VAT where applicable
   - Mushak 6.3 generates correctly for all tax invoices
   - Mushak 9.1 consolidates all monthly VAT data accurately
   - Mushak 6.2.1 captures all purchase VAT details
   - AIT calculations are accurate for all applicable purchases
   - VAT challan attachment is enforced for all tax entries

2. **Compliance Success:**
   - 100% compliance with NBR VAT Act 1991 (as amended)
   - 100% compliance with Income Tax Ordinance 1984
   - Zero penalties for VAT/AI T filing errors
   - Complete audit trail for 7 years as per law

3. **Performance Success:**
   - VAT calculation: < 100ms per transaction
   - Mushak report generation: < 10 seconds
   - VAT reconciliation report: < 5 seconds
   - Dashboard loading: < 3 seconds

---

## 2. BANGLADESH TAX REGULATORY FRAMEWORK

### 2.1 VAT Act 1991 (As Amended)

**Key Provisions:**

| Provision | Description | Implementation |
|-----------|-------------|----------------|
| Section 3 | 15% VAT rate on goods/services | Default VAT rate |
| Section 4 | VAT registration threshold | BDT 80 lakhs annual turnover |
| Section 6 | Input tax credit mechanism | Credit allowed for business purchases |
| Section 8 | Zero-rated supplies | Export goods/services |
| Section 9 | Exempt supplies | Essential goods list |
| Section 15 | Tax invoice requirements | Mushak 6.3 format |
| Section 18 | Monthly VAT return | Mushak 9.1 submission |
| Section 35 | Record keeping | 7-year retention |

### 2.2 Income Tax Ordinance 1984 - AIT Provisions

**AIT Applicability:**

| Section | Description | Rate | Implementation |
|---------|-------------|------|----------------|
| Section 49 | AIT on goods supply | 7.5% (if no TIN) or 5% (with TIN) | At source deduction |
| Section 50 | AIT on services | 10% (if no TIN) or 7.5% (with TIN) | At source deduction |
| Section 50A | AIT on imports | 5% | At customs clearance |

### 2.3 Mushak Forms Overview

| Form Code | Form Name | Purpose | Frequency |
|-----------|-----------|---------|-----------|
| Mushak 6.3 | Tax Invoice | Sales invoice with VAT details | Per transaction |
| Mushak 6.2 | Purchase Register | Record of purchases with VAT | Monthly |
| Mushak 6.2.1 | Local Purchase Register | Local purchases with VAT | Monthly |
| Mushak 9.1 | VAT Return | Monthly VAT filing | Monthly |
| Mushak 6.6 | Credit Note | VAT adjustment (sales return) | As needed |
| Mushak 6.7 | Debit Note | VAT adjustment (purchase return) | As needed |

---

## 3. FUNCTIONAL SPECIFICATIONS

### 3.1 VAT Calculation Workflow

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  SALES ORDER    │────▶│  VAT ELIGIBILITY │────▶│  CALCULATE 15%  │
│  CREATED        │     │  CHECK           │     │  VAT AMOUNT     │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                                                          │
                                                          ▼
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  POST TO        │◀────│  GENERATE        │◀────│  ADD TO INVOICE │
│  VAT LEDGERS    │     │  MUSHAK 6.3      │     │  TOTAL          │
└─────────────────┘     └──────────────────┘     └─────────────────┘
```

### 3.2 VAT Eligibility Rules

| Transaction Type | VAT Applicable | Rate | Notes |
|-----------------|----------------|------|-------|
| Local Sales | Yes | 15% | Standard rated |
| Export Sales | No | 0% | Zero-rated |
| Inter-department | No | N/A | Internal transfer |
| Sales Return | Yes (adjustment) | -15% | Credit note |
| Local Purchase | Yes (input VAT) | 15% | Credit available |
| Import Purchase | Yes (input VAT) | 15% | Customs VAT |
| Exempt Goods | No | N/A | Essential items |

### 3.3 State Machine for VAT Entries

| State | Description | Transitions |
|-------|-------------|-------------|
| draft | Entry created, VAT calculated | validate |
| validated | VAT validated, ready for posting | post, cancel |
| posted | Posted to VAT ledgers | reconcile, amend |
| reconciled | Matched with return | close |
| amended | Corrected entry created | validate |
| cancelled | Entry voided | - |

---

## 4. DATA MODELS (COMPLETE PYTHON CODE)

### 4.1 Main Module Structure

```
smart_distribution_vat_ait/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── res_partner.py          # TIN/BIN management
│   ├── product_template.py      # VAT category on products
│   ├── account_move.py          # VAT on invoices
│   ├── account_move_line.py     # VAT line details
│   ├── vat_transaction.py       # VAT transaction tracking
│   ├── ait_transaction.py       # AIT transaction tracking
│   ├── mushak_form_6_3.py       # Tax Invoice
│   ├── mushak_form_9_1.py       # VAT Return
│   ├── mushak_form_6_2_1.py     # Purchase Register
│   ├── vat_challan.py           # VAT challan management
│   ├── ait_challan.py           # AIT challan management
│   └── vat_config.py            # Configuration settings
├── views/
│   ├── res_partner_views.xml
│   ├── product_template_views.xml
│   ├── account_move_views.xml
│   ├── vat_transaction_views.xml
│   ├── ait_transaction_views.xml
│   ├── mushak_form_6_3_views.xml
│   ├── mushak_form_9_1_views.xml
│   ├── mushak_form_6_2_1_views.xml
│   ├── vat_challan_views.xml
│   ├── ait_challan_views.xml
│   └── vat_config_views.xml
├── reports/
│   ├── report_mushak_6_3.xml
│   ├── report_mushak_9_1.xml
│   ├── report_mushak_6_2_1.xml
│   ├── report_vat_challan.xml
│   └── report_ait_challan.xml
├── data/
│   ├── vat_sequences.xml
│   ├── vat_categories.xml
│   └── account_data.xml
└── security/
    ├── ir.model.access.csv
    └── vat_security.xml
```

### 4.2 __manifest__.py

```python
# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution - Bangladesh VAT/AIT Compliance',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Bangladesh VAT/AIT Compliance with Mushak Forms',
    'description': """
Bangladesh VAT/AIT Compliance Module
=====================================

This module provides comprehensive VAT and AIT compliance for Bangladesh:

* 15% VAT automatic calculation on sales and purchases
* Mushak 6.3 (Tax Invoice) generation
* Mushak 9.1 (VAT Return) monthly reporting
* Mushak 6.2.1 (Purchase Register) reporting
* AIT (Advance Income Tax) calculation and tracking
* TIN and BIN management with validation
* VAT challan attachment workflow
* Integration with Accounting module

Compliant with:
- VAT Act 1991 (as amended)
- Income Tax Ordinance 1984
- NBR regulations
    """,
    'author': 'Unisoft Solutions',
    'website': 'https://unisoftsolutions.com',
    'depends': [
        'base',
        'account',
        'account_accountant',
        'product',
        'sale',
        'purchase',
        'stock',
        'contacts',
    ],
    'data': [
        'security/vat_security.xml',
        'security/ir.model.access.csv',
        'data/vat_sequences.xml',
        'data/vat_categories.xml',
        'data/account_data.xml',
        'views/res_partner_views.xml',
        'views/product_template_views.xml',
        'views/account_move_views.xml',
        'views/vat_transaction_views.xml',
        'views/ait_transaction_views.xml',
        'views/mushak_form_6_3_views.xml',
        'views/mushak_form_9_1_views.xml',
        'views/mushak_form_6_2_1_views.xml',
        'views/vat_challan_views.xml',
        'views/ait_challan_views.xml',
        'views/vat_config_views.xml',
        'views/vat_menus.xml',
        'reports/report_mushak_6_3.xml',
        'reports/report_mushak_9_1.xml',
        'reports/report_mushak_6_2_1.xml',
        'reports/report_vat_challan.xml',
        'reports/report_ait_challan.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
    'currency': 'BDT',
}
```

### 4.3 models/__init__.py

```python
# -*- coding: utf-8 -*-

from . import res_partner
from . import product_template
from . import account_move
from . import account_move_line
from . import vat_transaction
from . import ait_transaction
from . import mushak_form_6_3
from . import mushak_form_9_1
from . import mushak_form_6_2_1
from . import vat_challan
from . import ait_challan
from . import vat_config
```

### 4.4 res_partner.py - TIN/BIN Management

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
import re


class ResPartner(models.Model):
    _inherit = 'res.partner'

    # TIN (Taxpayer Identification Number) - 12 digits
    tin_number = fields.Char(
        string='TIN Number',
        size=12,
        help='Taxpayer Identification Number (12 digits)',
        tracking=True
    )
    tin_verified = fields.Boolean(
        string='TIN Verified',
        default=False,
        help='TIN format verified'
    )
    
    # BIN (Business Identification Number) - 13 or 17 digits
    bin_number = fields.Char(
        string='BIN Number',
        size=17,
        help='Business Identification Number (13 or 17 digits)',
        tracking=True
    )
    bin_verified = fields.Boolean(
        string='BIN Verified',
        default=False,
        help='BIN format verified'
    )
    bin_type = fields.Selection([
        ('manufacturer', 'Manufacturer (17 digits)'),
        ('trader', 'Trader/Importer (13 digits)'),
    ], string='BIN Type', compute='_compute_bin_type', store=True)
    
    # VAT Registration Details
    vat_registration_date = fields.Date(
        string='VAT Registration Date',
        help='Date of VAT registration with NBR'
    )
    vat_category = fields.Selection([
        ('regular', 'Regular Trader'),
        ('manufacturer', 'Manufacturer'),
        ('importer', 'Importer'),
        ('exporter', 'Exporter'),
        ('turnover', 'Turnover Tax'),
    ], string='VAT Category', default='regular')
    
    # AIT Related
    is_ait_applicable = fields.Boolean(
        string='AIT Applicable',
        default=True,
        help='Advance Income Tax is applicable on purchases from this vendor'
    )
    ait_rate = fields.Float(
        string='AIT Rate (%)',
        default=5.0,
        help='AIT rate: 5% with TIN, 7.5% without TIN'
    )
    
    # Customs Related
    is_customs_agent = fields.Boolean(
        string='Is Customs Agent',
        default=False
    )
    customs_license_no = fields.Char(
        string='Customs License Number'
    )

    @api.constrains('tin_number')
    def _check_tin_number(self):
        """Validate TIN number format - must be 12 digits"""
        for partner in self:
            if partner.tin_number:
                # Remove any spaces or dashes
                tin = partner.tin_number.replace(' ', '').replace('-', '')
                if not re.match(r'^\d{12}$', tin):
                    raise ValidationError(_(
                        'Invalid TIN Number: %(tin)s. TIN must be exactly 12 digits.',
                        tin=partner.tin_number
                    ))
                partner.tin_number = tin
                partner.tin_verified = True

    @api.constrains('bin_number')
    def _check_bin_number(self):
        """Validate BIN number format - must be 13 or 17 digits"""
        for partner in self:
            if partner.bin_number:
                # Remove any spaces or dashes
                bin_num = partner.bin_number.replace(' ', '').replace('-', '')
                if not re.match(r'^\d{13}(\d{4})?$', bin_num):
                    raise ValidationError(_(
                        'Invalid BIN Number: %(bin)s. BIN must be 13 digits (Trader) or 17 digits (Manufacturer).',
                        bin=partner.bin_number
                    ))
                partner.bin_number = bin_num
                partner.bin_verified = True

    @api.depends('bin_number')
    def _compute_bin_type(self):
        """Determine BIN type based on length"""
        for partner in self:
            if partner.bin_number:
                bin_len = len(partner.bin_number.replace(' ', '').replace('-', ''))
                if bin_len == 17:
                    partner.bin_type = 'manufacturer'
                else:
                    partner.bin_type = 'trader'
            else:
                partner.bin_type = False

    def action_verify_tin_bin(self):
        """Action to verify TIN/BIN numbers"""
        self.ensure_one()
        message = []
        
        if self.tin_number:
            message.append(_('TIN: %s - Verified') % self.tin_number)
        else:
            message.append(_('TIN: Not provided'))
            
        if self.bin_number:
            message.append(_('BIN: %s - Verified (%s)') % (
                self.bin_number, 
                dict(self._fields['bin_type'].selection).get(self.bin_type, '')
            ))
        else:
            message.append(_('BIN: Not provided'))
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('TIN/BIN Verification'),
                'message': '\n'.join(message),
                'type': 'success',
                'sticky': False,
            }
        }

    def get_ait_rate(self):
        """Get applicable AIT rate based on TIN availability"""
        self.ensure_one()
        if self.tin_number and self.tin_verified:
            return 5.0  # 5% with valid TIN
        return 7.5  # 7.5% without TIN
```

### 4.5 product_template.py - VAT Category on Products

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    vat_category = fields.Selection([
        ('standard', 'Standard Rated (15%)'),
        ('zero', 'Zero Rated (0%)'),
        ('exempt', 'Exempt'),
        ('non_vat', 'Non-VAT Goods'),
    ], string='VAT Category', default='standard', required=True,
       help='VAT treatment for this product')
    
    vat_rate = fields.Float(
        string='VAT Rate (%)',
        compute='_compute_vat_rate',
        store=True,
        help='Applicable VAT rate'
    )
    
    hscode = fields.Char(
        string='HS Code',
        size=8,
        help='Harmonized System Code for customs'
    )
    
    is_vat_inclusive = fields.Boolean(
        string='VAT Inclusive Price',
        default=False,
        help='If checked, product price includes VAT'
    )

    @api.depends('vat_category')
    def _compute_vat_rate(self):
        """Compute VAT rate based on category"""
        rates = {
            'standard': 15.0,
            'zero': 0.0,
            'exempt': 0.0,
            'non_vat': 0.0,
        }
        for product in self:
            product.vat_rate = rates.get(product.vat_category, 15.0)

    def get_vat_amount(self, price, quantity=1):
        """Calculate VAT amount for given price and quantity"""
        self.ensure_one()
        if self.vat_category == 'standard':
            return (price * quantity) * (self.vat_rate / 100)
        return 0.0
```

### 4.6 account_move.py - VAT on Invoices

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _, Command
from odoo.exceptions import UserError, ValidationError
from odoo.tools import float_round


class AccountMove(models.Model):
    _inherit = 'account.move'

    # VAT Summary Fields
    vat_amount = fields.Monetary(
        string='VAT Amount',
        currency_field='company_currency_id',
        compute='_compute_vat_amount',
        store=True
    )
    vat_amount_company_currency = fields.Monetary(
        string='VAT (Company Currency)',
        currency_field='company_currency_id',
        compute='_compute_vat_amount',
        store=True
    )
    
    # AIT Fields
    ait_amount = fields.Monetary(
        string='AIT Amount',
        currency_field='company_currency_id',
        compute='_compute_ait_amount',
        store=True
    )
    ait_applicable = fields.Boolean(
        string='AIT Applicable',
        default=False
    )
    
    # Mushak Form References
    mushak_6_3_id = fields.Many2one(
        'mushak.form.6.3',
        string='Mushak 6.3 Reference',
        readonly=True,
        copy=False
    )
    mushak_6_3_number = fields.Char(
        string='Tax Invoice Number',
        related='mushak_6_3_id.form_number',
        readonly=True,
        store=True
    )
    
    # VAT Status
    vat_status = fields.Selection([
        ('draft', 'Draft'),
        ('calculated', 'Calculated'),
        ('posted', 'Posted'),
        ('reconciled', 'Reconciled'),
        ('cancelled', 'Cancelled'),
    ], string='VAT Status', default='draft', tracking=True)
    
    # Challan Attachment
    vat_challan_ids = fields.Many2many(
        'vat.challan',
        'account_move_vat_challan_rel',
        'move_id',
        'challan_id',
        string='VAT Challans'
    )
    ait_challan_ids = fields.Many2many(
        'ait.challan',
        'account_move_ait_challan_rel',
        'move_id',
        'challan_id',
        string='AIT Challans'
    )
    
    # NBR Required Fields
    is_export = fields.Boolean(
        string='Is Export',
        default=False,
        help='Export transaction (zero-rated)'
    )
    destination_country = fields.Many2one(
        'res.country',
        string='Destination Country'
    )

    @api.depends('invoice_line_ids', 'invoice_line_ids.vat_amount')
    def _compute_vat_amount(self):
        """Compute total VAT amount from lines"""
        for move in self:
            vat_total = sum(line.vat_amount for line in move.invoice_line_ids)
            move.vat_amount = vat_total
            move.vat_amount_company_currency = vat_total

    @api.depends('invoice_line_ids', 'invoice_line_ids.ait_amount')
    def _compute_ait_amount(self):
        """Compute total AIT amount from lines"""
        for move in self:
            ait_total = sum(line.ait_amount for line in move.invoice_line_ids)
            move.ait_amount = ait_total

    @api.onchange('partner_id', 'move_type')
    def _onchange_partner_ait(self):
        """Set AIT applicability based on partner"""
        if self.partner_id and self.move_type in ['in_invoice', 'in_refund']:
            self.ait_applicable = self.partner_id.is_ait_applicable

    def action_calculate_vat(self):
        """Calculate VAT for all invoice lines"""
        for move in self:
            if move.state != 'draft':
                raise UserError(_('VAT can only be calculated in draft state.'))
            for line in move.invoice_line_ids:
                line._calculate_vat()
            move.vat_status = 'calculated'

    def action_post(self):
        """Override post to create VAT transactions"""
        res = super(AccountMove, self).action_post()
        for move in self:
            if move.vat_amount > 0 or move.ait_amount > 0:
                move._create_vat_transactions()
                move._create_ait_transactions()
                move.vat_status = 'posted'
        return res

    def _create_vat_transactions(self):
        """Create VAT transaction records for tracking"""
        self.ensure_one()
        VatTransaction = self.env['vat.transaction']
        
        for line in self.invoice_line_ids.filtered(lambda l: l.vat_amount > 0):
            vat_vals = {
                'move_id': self.id,
                'move_line_id': line.id,
                'partner_id': self.partner_id.id,
                'product_id': line.product_id.id,
                'transaction_date': self.invoice_date or fields.Date.today(),
                'transaction_type': 'sale' if self.move_type in ['out_invoice', 'out_refund'] else 'purchase',
                'vat_amount': line.vat_amount,
                'taxable_amount': line.price_subtotal,
                'vat_rate': line.vat_rate,
                'state': 'posted',
            }
            VatTransaction.create(vat_vals)

    def _create_ait_transactions(self):
        """Create AIT transaction records for tracking"""
        self.ensure_one()
        AitTransaction = self.env['ait.transaction']
        
        for line in self.invoice_line_ids.filtered(lambda l: l.ait_amount > 0):
            ait_vals = {
                'move_id': self.id,
                'move_line_id': line.id,
                'partner_id': self.partner_id.id,
                'transaction_date': self.invoice_date or fields.Date.today(),
                'transaction_type': 'purchase',
                'ait_amount': line.ait_amount,
                'base_amount': line.price_subtotal,
                'ait_rate': line.ait_rate,
                'state': 'posted',
            }
            AitTransaction.create(ait_vals)

    def action_generate_mushak_6_3(self):
        """Generate Mushak 6.3 for this invoice"""
        self.ensure_one()
        if self.move_type not in ['out_invoice', 'out_refund']:
            raise UserError(_('Mushak 6.3 is only for sales invoices.'))
        
        if self.mushak_6_3_id:
            raise UserError(_('Mushak 6.3 already generated for this invoice.'))
        
        mushak_vals = {
            'move_id': self.id,
            'partner_id': self.partner_id.id,
            'invoice_date': self.invoice_date,
            'total_taxable_value': self.amount_untaxed,
            'total_vat_amount': self.vat_amount,
            'total_amount': self.amount_total,
            'state': 'draft',
        }
        mushak = self.env['mushak.form.6.3'].create(mushak_vals)
        self.mushak_6_3_id = mushak.id
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mushak.form.6.3',
            'res_id': mushak.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_view_mushak_6_3(self):
        """View associated Mushak 6.3"""
        self.ensure_one()
        if not self.mushak_6_3_id:
            raise UserError(_('No Mushak 6.3 generated for this invoice.'))
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mushak.form.6.3',
            'res_id': self.mushak_6_3_id.id,
            'view_mode': 'form',
            'target': 'current',
        }
```

### 4.7 account_move_line.py - VAT Line Details

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.tools import float_round


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    # VAT Fields
    vat_amount = fields.Monetary(
        string='VAT Amount',
        currency_field='currency_id',
        compute='_compute_vat_line',
        store=True,
        readonly=False
    )
    vat_rate = fields.Float(
        string='VAT Rate (%)',
        default=15.0,
        help='VAT percentage rate'
    )
    vat_category = fields.Selection([
        ('standard', 'Standard (15%)'),
        ('zero', 'Zero Rated'),
        ('exempt', 'Exempt'),
        ('non_vat', 'Non-VAT'),
    ], string='VAT Category', default='standard')
    is_vat_included = fields.Boolean(
        string='VAT Included',
        default=False
    )
    
    # AIT Fields
    ait_amount = fields.Monetary(
        string='AIT Amount',
        currency_field='currency_id',
        compute='_compute_ait_line',
        store=True,
        readonly=False
    )
    ait_rate = fields.Float(
        string='AIT Rate (%)',
        default=0.0,
        help='AIT percentage rate'
    )
    ait_applicable = fields.Boolean(
        string='AIT Applicable',
        default=False
    )
    
    # Mushak Reference
    mushak_line_number = fields.Integer(
        string='Mushak Line No',
        help='Line number in Mushak form'
    )

    @api.depends('product_id', 'price_unit', 'quantity', 'vat_rate', 'is_vat_included')
    def _compute_vat_line(self):
        """Calculate VAT amount for the line"""
        for line in self:
            if line.product_id and line.vat_category == 'standard':
                if line.is_vat_included:
                    # VAT included in price: VAT = (Price * Qty) - (Price * Qty / 1.15)
                    total = line.price_unit * line.quantity
                    line.vat_amount = total - (total / 1.15)
                else:
                    # VAT excluded from price: VAT = (Price * Qty) * 0.15
                    line.vat_amount = (line.price_unit * line.quantity) * (line.vat_rate / 100)
            else:
                line.vat_amount = 0.0
                line.vat_rate = 0.0

    @api.depends('price_unit', 'quantity', 'ait_rate', 'ait_applicable', 'move_id.partner_id')
    def _compute_ait_line(self):
        """Calculate AIT amount for the line"""
        for line in self:
            if line.ait_applicable and line.move_id.move_type in ['in_invoice', 'in_refund']:
                # Get AIT rate from partner if not set
                rate = line.ait_rate
                if not rate and line.move_id.partner_id:
                    rate = line.move_id.partner_id.get_ait_rate()
                line.ait_amount = (line.price_unit * line.quantity) * (rate / 100)
                line.ait_rate = rate
            else:
                line.ait_amount = 0.0
                line.ait_rate = 0.0

    @api.onchange('product_id')
    def _onchange_product_vat(self):
        """Set VAT category from product"""
        if self.product_id:
            product_vat_map = {
                'standard': 'standard',
                'zero': 'zero',
                'exempt': 'exempt',
                'non_vat': 'non_vat',
            }
            self.vat_category = product_vat_map.get(self.product_id.vat_category, 'standard')
            self.vat_rate = self.product_id.vat_rate
            self.is_vat_included = self.product_id.is_vat_inclusive

    def _calculate_vat(self):
        """Trigger VAT calculation"""
        self._compute_vat_line()
        self._compute_ait_line()

    def get_taxable_value(self):
        """Get taxable value for Mushak reporting"""
        self.ensure_one()
        if self.is_vat_included:
            return (self.price_unit * self.quantity) - self.vat_amount
        return self.price_unit * self.quantity
```

### 4.8 vat_transaction.py - VAT Transaction Tracking

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _, Command
from odoo.exceptions import UserError


class VatTransaction(models.Model):
    _name = 'vat.transaction'
    _description = 'VAT Transaction Record'
    _order = 'transaction_date desc, id desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Identification
    name = fields.Char(
        string='Transaction Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New')
    )
    
    # Related Documents
    move_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        required=True,
        ondelete='cascade'
    )
    move_line_id = fields.Many2one(
        'account.move.line',
        string='Journal Item'
    )
    move_name = fields.Char(
        string='Invoice Number',
        related='move_id.name',
        store=True
    )
    
    # Partner and Product
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer/Supplier',
        required=True
    )
    partner_bin = fields.Char(
        string='Partner BIN',
        related='partner_id.bin_number',
        store=True
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product'
    )
    
    # Transaction Details
    transaction_date = fields.Date(
        string='Transaction Date',
        required=True,
        default=fields.Date.context_today
    )
    transaction_type = fields.Selection([
        ('sale', 'Sale'),
        ('purchase', 'Purchase'),
        ('export', 'Export'),
        ('import', 'Import'),
        ('return', 'Return'),
        ('adjustment', 'Adjustment'),
    ], string='Transaction Type', required=True)
    
    # VAT Amounts
    taxable_amount = fields.Monetary(
        string='Taxable Amount',
        currency_field='company_currency_id',
        required=True
    )
    vat_amount = fields.Monetary(
        string='VAT Amount',
        currency_field='company_currency_id',
        required=True
    )
    vat_rate = fields.Float(
        string='VAT Rate (%)',
        default=15.0
    )
    
    # Currency
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Company Currency',
        related='company_id.currency_id',
        store=True
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('posted', 'Posted'),
        ('reconciled', 'Reconciled'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    
    # Mushak Reference
    mushak_form_id = fields.Many2one(
        'mushak.form.9.1',
        string='Mushak 9.1 Reference'
    )
    mushak_line_id = fields.Many2one(
        'mushak.form.6.2.1.line',
        string='Purchase Register Line'
    )
    
    # Input/Output VAT Classification
    vat_nature = fields.Selection([
        ('output', 'Output VAT'),
        ('input', 'Input VAT'),
        ('input_fixed', 'Input VAT (Fixed Assets)'),
    ], string='VAT Nature', compute='_compute_vat_nature', store=True)

    @api.model_create_multi
    def create(self, vals_list):
        """Generate sequence for VAT transaction"""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('vat.transaction') or _('New')
        return super(VatTransaction, self).create(vals_list)

    @api.depends('transaction_type')
    def _compute_vat_nature(self):
        """Determine if input or output VAT"""
        for trans in self:
            if trans.transaction_type in ['sale', 'export']:
                trans.vat_nature = 'output'
            elif trans.transaction_type == 'purchase':
                trans.vat_nature = 'input'
            elif trans.transaction_type == 'import':
                trans.vat_nature = 'input_fixed'
            else:
                trans.vat_nature = 'input'

    def action_post(self):
        """Post the VAT transaction"""
        self.write({'state': 'posted'})

    def action_reconcile(self):
        """Mark as reconciled"""
        self.write({'state': 'reconciled'})

    def action_cancel(self):
        """Cancel the VAT transaction"""
        self.write({'state': 'cancelled'})

    @api.model
    def get_vat_summary(self, date_from, date_to, company_id=None):
        """Get VAT summary for a period"""
        if not company_id:
            company_id = self.env.company.id
        
        domain = [
            ('transaction_date', '>=', date_from),
            ('transaction_date', '<=', date_to),
            ('company_id', '=', company_id),
            ('state', 'in', ['posted', 'reconciled']),
        ]
        
        transactions = self.search(domain)
        
        summary = {
            'output_vat': sum(t.vat_amount for t in transactions if t.vat_nature == 'output'),
            'input_vat': sum(t.vat_amount for t in transactions if t.vat_nature == 'input'),
            'input_vat_fixed': sum(t.vat_amount for t in transactions if t.vat_nature == 'input_fixed'),
            'net_vat': 0.0,
        }
        summary['net_vat'] = summary['output_vat'] - summary['input_vat'] - summary['input_vat_fixed']
        
        return summary
```

### 4.9 ait_transaction.py - AIT Transaction Tracking

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class AitTransaction(models.Model):
    _name = 'ait.transaction'
    _description = 'AIT (Advance Income Tax) Transaction'
    _order = 'transaction_date desc, id desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Identification
    name = fields.Char(
        string='AIT Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New')
    )
    
    # Related Documents
    move_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        required=True,
        ondelete='cascade'
    )
    move_line_id = fields.Many2one(
        'account.move.line',
        string='Journal Item'
    )
    
    # Partner
    partner_id = fields.Many2one(
        'res.partner',
        string='Vendor',
        required=True
    )
    partner_tin = fields.Char(
        string='Vendor TIN',
        related='partner_id.tin_number',
        store=True
    )
    
    # Transaction Details
    transaction_date = fields.Date(
        string='Transaction Date',
        required=True,
        default=fields.Date.context_today
    )
    transaction_type = fields.Selection([
        ('purchase', 'Purchase of Goods'),
        ('service', 'Purchase of Services'),
        ('import', 'Import'),
        ('contract', 'Contract'),
        ('rent', 'Rent'),
    ], string='Transaction Type', required=True, default='purchase')
    
    # AIT Amounts
    base_amount = fields.Monetary(
        string='Base Amount',
        currency_field='company_currency_id',
        required=True,
        help='Amount on which AIT is calculated'
    )
    ait_amount = fields.Monetary(
        string='AIT Amount',
        currency_field='company_currency_id',
        required=True
    )
    ait_rate = fields.Float(
        string='AIT Rate (%)',
        required=True
    )
    
    # Currency
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Company Currency',
        related='company_id.currency_id',
        store=True
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('posted', 'Posted'),
        ('challan_created', 'Challan Created'),
        ('deposited', 'Deposited to Bank'),
        ('certificate_issued', 'Certificate Issued'),
    ], string='Status', default='draft', tracking=True)
    
    # Challan Reference
    ait_challan_id = fields.Many2one(
        'ait.challan',
        string='AIT Challan'
    )
    
    # Certificate
    certificate_number = fields.Char(
        string='AIT Certificate No'
    )
    certificate_date = fields.Date(
        string='Certificate Date'
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Generate sequence for AIT transaction"""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('ait.transaction') or _('New')
        return super(AitTransaction, self).create(vals_list)

    @api.constrains('ait_rate')
    def _check_ait_rate(self):
        """Validate AIT rate is within allowed range"""
        for trans in self:
            if trans.ait_rate < 0 or trans.ait_rate > 20:
                raise UserError(_('AIT rate must be between 0% and 20%.'))

    def action_create_challan(self):
        """Create AIT challan for this transaction"""
        self.ensure_one()
        if self.ait_challan_id:
            raise UserError(_('Challan already created for this transaction.'))
        
        challan_vals = {
            'transaction_id': self.id,
            'partner_id': self.partner_id.id,
            'ait_amount': self.ait_amount,
            'challan_date': fields.Date.today(),
            'state': 'draft',
        }
        challan = self.env['ait.challan'].create(challan_vals)
        self.ait_challan_id = challan.id
        self.state = 'challan_created'
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'ait.challan',
            'res_id': challan.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_issue_certificate(self):
        """Issue AIT certificate to vendor"""
        self.ensure_one()
        if self.state != 'deposited':
            raise UserError(_('AIT must be deposited before issuing certificate.'))
        
        self.certificate_number = self.env['ir.sequence'].next_by_code('ait.certificate') or _('New')
        self.certificate_date = fields.Date.today()
        self.state = 'certificate_issued'

    @api.model
    def get_ait_summary(self, date_from, date_to, company_id=None):
        """Get AIT summary for a period"""
        if not company_id:
            company_id = self.env.company.id
        
        domain = [
            ('transaction_date', '>=', date_from),
            ('transaction_date', '<=', date_to),
            ('company_id', '=', company_id),
            ('state', '!=', 'cancelled'),
        ]
        
        transactions = self.search(domain)
        
        summary = {
            'total_base': sum(t.base_amount for t in transactions),
            'total_ait': sum(t.ait_amount for t in transactions),
            'deposited': sum(t.ait_amount for t in transactions if t.state == 'deposited'),
            'pending': sum(t.ait_amount for t in transactions if t.state != 'deposited'),
        }
        
        return summary
```

### 4.10 mushak_form_6_3.py - Tax Invoice

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools import format_amount
import re


class MushakForm63(models.Model):
    _name = 'mushak.form.6.3'
    _description = 'Mushak Form 6.3 - Tax Invoice'
    _order = 'invoice_date desc, form_number desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Form Identification
    form_number = fields.Char(
        string='Tax Invoice Number',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New')
    )
    
    # Company (Seller) Information
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
        required=True
    )
    company_name = fields.Char(
        string='Seller Name',
        related='company_id.name',
        store=True
    )
    company_address = fields.Char(
        string='Seller Address',
        compute='_compute_company_info',
        store=True
    )
    company_bin = fields.Char(
        string='Seller BIN',
        related='company_id.vat_number',
        store=True
    )
    company_contact = fields.Char(
        string='Seller Contact',
        compute='_compute_company_info',
        store=True
    )
    
    # Customer Information
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        required=True
    )
    customer_name = fields.Char(
        string='Customer Name',
        related='partner_id.name',
        store=True
    )
    customer_address = fields.Char(
        string='Customer Address',
        compute='_compute_customer_info',
        store=True
    )
    customer_bin = fields.Char(
        string='Customer BIN',
        related='partner_id.bin_number',
        store=True
    )
    
    # Invoice Reference
    move_id = fields.Many2one(
        'account.move',
        string='Invoice',
        required=True,
        ondelete='cascade'
    )
    invoice_number = fields.Char(
        string='Invoice Number',
        related='move_id.name',
        store=True
    )
    invoice_date = fields.Date(
        string='Invoice Date',
        required=True
    )
    delivery_date = fields.Date(
        string='Delivery Date',
        help='Actual delivery date of goods'
    )
    
    # Time of Supply
    time_of_supply = fields.Char(
        string='Time of Supply',
        compute='_compute_time_of_supply',
        store=True
    )
    
    # Totals
    total_taxable_value = fields.Monetary(
        string='Total Taxable Value',
        currency_field='company_currency_id',
        required=True
    )
    total_vat_amount = fields.Monetary(
        string='Total VAT Amount',
        currency_field='company_currency_id',
        required=True
    )
    total_sd_amount = fields.Monetary(
        string='Total SD Amount',
        currency_field='company_currency_id',
        default=0.0,
        help='Supplementary Duty (if applicable)'
    )
    total_amount = fields.Monetary(
        string='Total Amount',
        currency_field='company_currency_id',
        required=True
    )
    
    # Amount in Words
    amount_in_words = fields.Char(
        string='Amount in Words',
        compute='_compute_amount_in_words',
        store=True
    )
    
    # Currency
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='company_id.currency_id',
        store=True
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('printed', 'Printed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    
    # Form Type
    form_type = fields.Selection([
        ('original', 'Original'),
        ('duplicate', 'Duplicate'),
        ('triplicate', 'Triplicate'),
    ], string='Form Type', default='original')
    
    # Line Items
    line_ids = fields.One2many(
        'mushak.form.6.3.line',
        'form_id',
        string='Invoice Lines'
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Generate Mushak 6.3 sequence number"""
        for vals in vals_list:
            if vals.get('form_number', _('New')) == _('New'):
                vals['form_number'] = self.env['ir.sequence'].next_by_code('mushak.6.3') or _('New')
        return super(MushakForm63, self).create(vals_list)

    @api.depends('company_id')
    def _compute_company_info(self):
        """Compute company address and contact"""
        for form in self:
            if form.company_id:
                addr_parts = []
                if form.company_id.street:
                    addr_parts.append(form.company_id.street)
                if form.company_id.street2:
                    addr_parts.append(form.company_id.street2)
                if form.company_id.city:
                    addr_parts.append(form.company_id.city)
                if form.company_id.country_id:
                    addr_parts.append(form.company_id.country_id.name)
                form.company_address = ', '.join(addr_parts)
                
                contact_parts = []
                if form.company_id.phone:
                    contact_parts.append(form.company_id.phone)
                if form.company_id.email:
                    contact_parts.append(form.company_id.email)
                form.company_contact = ' | '.join(contact_parts)

    @api.depends('partner_id')
    def _compute_customer_info(self):
        """Compute customer address"""
        for form in self:
            if form.partner_id:
                addr_parts = []
                if form.partner_id.street:
                    addr_parts.append(form.partner_id.street)
                if form.partner_id.street2:
                    addr_parts.append(form.partner_id.street2)
                if form.partner_id.city:
                    addr_parts.append(form.partner_id.city)
                if form.partner_id.country_id:
                    addr_parts.append(form.partner_id.country_id.name)
                form.customer_address = ', '.join(addr_parts)

    @api.depends('invoice_date')
    def _compute_time_of_supply(self):
        """Compute time of supply"""
        for form in self:
            if form.invoice_date:
                form.time_of_supply = form.invoice_date.strftime('%d-%m-%Y')
            else:
                form.time_of_supply = ''

    @api.depends('total_amount')
    def _compute_amount_in_words(self):
        """Convert amount to words (Bangla/English)"""
        for form in self:
            form.amount_in_words = form.company_currency_id.amount_to_text(form.total_amount)

    def action_confirm(self):
        """Confirm the Mushak 6.3 form"""
        self.write({'state': 'confirmed'})

    def action_print(self):
        """Print the Mushak 6.3 form"""
        self.write({'state': 'printed'})
        return self.env.ref('smart_distribution_vat_ait.action_report_mushak_6_3').report_action(self)

    def action_cancel(self):
        """Cancel the Mushak 6.3 form"""
        self.write({'state': 'cancelled'})

    def action_generate_lines(self):
        """Generate lines from invoice"""
        self.ensure_one()
        if not self.move_id:
            raise UserError(_('No invoice linked to this form.'))
        
        # Clear existing lines
        self.line_ids.unlink()
        
        # Create lines from invoice
        line_vals = []
        for idx, line in enumerate(self.move_id.invoice_line_ids, start=1):
            if line.vat_amount > 0 or line.vat_category in ['zero', 'exempt']:
                line_vals.append({
                    'form_id': self.id,
                    'line_number': idx,
                    'product_id': line.product_id.id,
                    'description': line.name,
                    'hs_code': line.product_id.hscode or '',
                    'quantity': line.quantity,
                    'uom_id': line.product_uom_id.id,
                    'unit_price': line.price_unit,
                    'taxable_value': line.price_subtotal,
                    'vat_rate': line.vat_rate,
                    'vat_amount': line.vat_amount,
                    'sd_amount': 0.0,  # SD not applicable for most goods
                    'total_amount': line.price_total,
                })
        
        self.env['mushak.form.6.3.line'].create(line_vals)


class MushakForm63Line(models.Model):
    _name = 'mushak.form.6.3.line'
    _description = 'Mushak Form 6.3 - Line Item'
    _order = 'line_number'

    form_id = fields.Many2one(
        'mushak.form.6.3',
        string='Mushak 6.3',
        required=True,
        ondelete='cascade'
    )
    line_number = fields.Integer(
        string='S/L',
        required=True
    )
    
    # Product Information
    product_id = fields.Many2one(
        'product.product',
        string='Product'
    )
    description = fields.Char(
        string='Description',
        required=True
    )
    hs_code = fields.Char(
        string='HS Code',
        size=8
    )
    
    # Quantity
    quantity = fields.Float(
        string='Quantity',
        required=True,
        default=1.0
    )
    uom_id = fields.Many2one(
        'uom.uom',
        string='Unit'
    )
    
    # Values
    unit_price = fields.Monetary(
        string='Unit Price',
        currency_field='company_currency_id',
        required=True
    )
    taxable_value = fields.Monetary(
        string='Taxable Value',
        currency_field='company_currency_id',
        required=True
    )
    
    # VAT
    vat_rate = fields.Float(
        string='VAT Rate (%)',
        default=15.0
    )
    vat_amount = fields.Monetary(
        string='VAT Amount',
        currency_field='company_currency_id',
        required=True
    )
    
    # Supplementary Duty
    sd_rate = fields.Float(
        string='SD Rate (%)',
        default=0.0
    )
    sd_amount = fields.Monetary(
        string='SD Amount',
        currency_field='company_currency_id',
        default=0.0
    )
    
    # Total
    total_amount = fields.Monetary(
        string='Total Amount',
        currency_field='company_currency_id',
        required=True
    )
    
    # Currency
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='form_id.company_currency_id',
        store=True
    )
```


### 4.11 mushak_form_9_1.py - VAT Return

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError
from odoo.tools import float_round


class MushakForm91(models.Model):
    _name = 'mushak.form.9.1'
    _description = 'Mushak Form 9.1 - VAT Return'
    _order = 'year desc, month desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Form Identification
    name = fields.Char(
        string='Return Reference',
        compute='_compute_name',
        store=True
    )
    form_number = fields.Char(
        string='Form Number',
        copy=False,
        readonly=True
    )
    
    # Period
    month = fields.Selection([
        ('01', 'January'),
        ('02', 'February'),
        ('03', 'March'),
        ('04', 'April'),
        ('05', 'May'),
        ('06', 'June'),
        ('07', 'July'),
        ('08', 'August'),
        ('09', 'September'),
        ('10', 'October'),
        ('11', 'November'),
        ('12', 'December'),
    ], string='Month', required=True)
    year = fields.Integer(
        string='Year',
        required=True,
        default=lambda self: fields.Date.today().year
    )
    date_from = fields.Date(
        string='From Date',
        compute='_compute_date_range',
        store=True
    )
    date_to = fields.Date(
        string='To Date',
        compute='_compute_date_range',
        store=True
    )
    
    # Company Information
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
        required=True
    )
    company_bin = fields.Char(
        string='BIN',
        related='company_id.vat_number',
        store=True
    )
    
    # Part 1: Supplies / Sales (Output VAT)
    # Section A: Net Supplier Value
    zero_rated_supplies = fields.Monetary(
        string='Zero Rated Supplies',
        currency_field='company_currency_id',
        default=0.0
    )
    exempted_supplies = fields.Monetary(
        string='Exempted Supplies',
        currency_field='company_currency_id',
        default=0.0
    )
    standard_rated_supplies = fields.Monetary(
        string='Standard Rated Supplies',
        currency_field='company_currency_id',
        default=0.0
    )
    
    # Section B: Export
    export_value = fields.Monetary(
        string='Export Value',
        currency_field='company_currency_id',
        default=0.0
    )
    
    # Section C: Total Output VAT
    output_vat_zero = fields.Monetary(
        string='Output VAT (Zero Rated)',
        currency_field='company_currency_id',
        default=0.0
    )
    output_vat_standard = fields.Monetary(
        string='Output VAT (Standard)',
        currency_field='company_currency_id',
        compute='_compute_output_vat',
        store=True
    )
    
    # Part 2: Purchase / Input VAT
    # Section A: Zero Rated Purchases
    zero_rated_purchases = fields.Monetary(
        string='Zero Rated Purchases',
        currency_field='company_currency_id',
        default=0.0
    )
    exempted_purchases = fields.Monetary(
        string='Exempted Purchases',
        currency_field='company_currency_id',
        default=0.0
    )
    
    # Section B: Standard Rated Purchases
    standard_rated_purchases_local = fields.Monetary(
        string='Standard Rated Purchases (Local)',
        currency_field='company_currency_id',
        default=0.0
    )
    standard_rated_purchases_import = fields.Monetary(
        string='Standard Rated Purchases (Import)',
        currency_field='company_currency_id',
        default=0.0
    )
    
    # Section C: Total Input VAT
    input_vat_local = fields.Monetary(
        string='Input VAT (Local)',
        currency_field='company_currency_id',
        default=0.0
    )
    input_vat_import = fields.Monetary(
        string='Input VAT (Import)',
        currency_field='company_currency_id',
        default=0.0
    )
    total_input_vat = fields.Monetary(
        string='Total Input VAT',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True
    )
    
    # Part 3: Net VAT Calculation
    net_vat_payable = fields.Monetary(
        string='Net VAT Payable',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True
    )
    vat_carried_forward = fields.Monetary(
        string='VAT Carried Forward',
        currency_field='company_currency_id',
        default=0.0
    )
    
    # Part 4: Adjustment
    vat_adjusted_addition = fields.Monetary(
        string='VAT Adjusted (Addition)',
        currency_field='company_currency_id',
        default=0.0
    )
    vat_adjusted_reduction = fields.Monetary(
        string='VAT Adjusted (Reduction)',
        currency_field='company_currency_id',
        default=0.0
    )
    
    # Part 5: Final VAT Amount
    final_vat_payable = fields.Monetary(
        string='Final VAT Payable',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True
    )
    
    # Currency
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='company_id.currency_id',
        store=True
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('calculated', 'Calculated'),
        ('confirmed', 'Confirmed'),
        ('submitted', 'Submitted to NBR'),
        ('approved', 'Approved'),
    ], string='Status', default='draft', tracking=True)
    
    # Related Transactions
    vat_transaction_ids = fields.One2many(
        'vat.transaction',
        'mushak_form_id',
        string='VAT Transactions'
    )
    transaction_count = fields.Integer(
        string='Transaction Count',
        compute='_compute_transaction_count'
    )

    @api.depends('month', 'year')
    def _compute_name(self):
        """Compute form name from month and year"""
        for form in self:
            month_name = dict(form._fields['month'].selection).get(form.month, '')
            form.name = _('VAT Return - %(month)s %(year)s') % {
                'month': month_name,
                'year': form.year
            }

    @api.depends('month', 'year')
    def _compute_date_range(self):
        """Compute date range from month and year"""
        for form in self:
            if form.month and form.year:
                import calendar
                from datetime import date
                month_int = int(form.month)
                form.date_from = date(form.year, month_int, 1)
                _, last_day = calendar.monthrange(form.year, month_int)
                form.date_to = date(form.year, month_int, last_day)

    @api.depends('standard_rated_supplies')
    def _compute_output_vat(self):
        """Calculate output VAT at 15%"""
        for form in self:
            form.output_vat_standard = form.standard_rated_supplies * 0.15

    @api.depends('input_vat_local', 'input_vat_import', 'output_vat_standard')
    def _compute_totals(self):
        """Compute VAT totals"""
        for form in self:
            # Total input VAT
            form.total_input_vat = form.input_vat_local + form.input_vat_import
            
            # Net VAT payable
            form.net_vat_payable = form.output_vat_standard - form.total_input_vat
            
            # Final VAT payable with adjustments
            form.final_vat_payable = (
                form.net_vat_payable 
                + form.vat_adjusted_addition 
                - form.vat_adjusted_reduction
                - form.vat_carried_forward
            )

    def _compute_transaction_count(self):
        """Count related transactions"""
        for form in self:
            form.transaction_count = len(form.vat_transaction_ids)

    def action_calculate(self):
        """Calculate VAT return from transactions"""
        self.ensure_one()
        
        # Get all VAT transactions for the period
        domain = [
            ('transaction_date', '>=', self.date_from),
            ('transaction_date', '<=', self.date_to),
            ('company_id', '=', self.company_id.id),
            ('state', 'in', ['posted', 'reconciled']),
        ]
        transactions = self.env['vat.transaction'].search(domain)
        
        # Reset values
        self.write({
            'zero_rated_supplies': 0.0,
            'exempted_supplies': 0.0,
            'standard_rated_supplies': 0.0,
            'zero_rated_purchases': 0.0,
            'exempted_purchases': 0.0,
            'standard_rated_purchases_local': 0.0,
            'standard_rated_purchases_import': 0.0,
            'input_vat_local': 0.0,
            'input_vat_import': 0.0,
        })
        
        # Calculate from transactions
        for trans in transactions:
            if trans.transaction_type == 'sale':
                if trans.vat_rate == 0:
                    self.zero_rated_supplies += trans.taxable_amount
                else:
                    self.standard_rated_supplies += trans.taxable_amount
                    
            elif trans.transaction_type == 'purchase':
                self.standard_rated_purchases_local += trans.taxable_amount
                self.input_vat_local += trans.vat_amount
                
            elif trans.transaction_type == 'import':
                self.standard_rated_purchases_import += trans.taxable_amount
                self.input_vat_import += trans.vat_amount
            
            # Link transaction to this return
            trans.mushak_form_id = self.id
        
        self.state = 'calculated'

    def action_confirm(self):
        """Confirm the VAT return"""
        self.write({'state': 'confirmed'})

    def action_submit_nbr(self):
        """Submit to NBR (mark as submitted)"""
        self.write({'state': 'submitted'})

    def action_print(self):
        """Print Mushak 9.1"""
        return self.env.ref('smart_distribution_vat_ait.action_report_mushak_9_1').report_action(self)

    def action_view_transactions(self):
        """View related VAT transactions"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('VAT Transactions'),
            'res_model': 'vat.transaction',
            'view_mode': 'tree,form',
            'domain': [('mushak_form_id', '=', self.id)],
        }
```

### 4.12 mushak_form_6_2_1.py - Purchase Register

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class MushakForm621(models.Model):
    _name = 'mushak.form.6.2.1'
    _description = 'Mushak Form 6.2.1 - Local Purchase Register'
    _order = 'date_from desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Form Identification
    name = fields.Char(
        string='Register Reference',
        compute='_compute_name',
        store=True
    )
    
    # Period
    date_from = fields.Date(
        string='From Date',
        required=True
    )
    date_to = fields.Date(
        string='To Date',
        required=True
    )
    
    # Company Information
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
        required=True
    )
    company_bin = fields.Char(
        string='BIN',
        related='company_id.vat_number',
        store=True
    )
    
    # Register Lines
    line_ids = fields.One2many(
        'mushak.form.6.2.1.line',
        'form_id',
        string='Purchase Lines'
    )
    line_count = fields.Integer(
        string='Number of Entries',
        compute='_compute_line_count'
    )
    
    # Summary Totals
    total_purchase_value = fields.Monetary(
        string='Total Purchase Value',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True
    )
    total_vat_amount = fields.Monetary(
        string='Total VAT Amount',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True
    )
    
    # Currency
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='company_id.currency_id',
        store=True
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('generated', 'Generated'),
        ('confirmed', 'Confirmed'),
        ('submitted', 'Submitted'),
    ], string='Status', default='draft', tracking=True)

    @api.depends('date_from', 'date_to')
    def _compute_name(self):
        """Compute register name"""
        for form in self:
            if form.date_from and form.date_to:
                form.name = _('Purchase Register (%(from)s to %(to)s)') % {
                    'from': form.date_from.strftime('%d/%m/%Y'),
                    'to': form.date_to.strftime('%d/%m/%Y')
                }

    def _compute_line_count(self):
        """Count register lines"""
        for form in self:
            form.line_count = len(form.line_ids)

    @api.depends('line_ids')
    def _compute_totals(self):
        """Compute totals from lines"""
        for form in self:
            form.total_purchase_value = sum(line.purchase_value for line in form.line_ids)
            form.total_vat_amount = sum(line.vat_amount for line in form.line_ids)

    def action_generate(self):
        """Generate purchase register from VAT transactions"""
        self.ensure_one()
        
        # Clear existing lines
        self.line_ids.unlink()
        
        # Get purchase transactions
        domain = [
            ('transaction_date', '>=', self.date_from),
            ('transaction_date', '<=', self.date_to),
            ('company_id', '=', self.company_id.id),
            ('transaction_type', '=', 'purchase'),
            ('state', 'in', ['posted', 'reconciled']),
        ]
        transactions = self.env['vat.transaction'].search(domain)
        
        # Create register lines
        line_vals = []
        for idx, trans in enumerate(transactions, start=1):
            line_vals.append({
                'form_id': self.id,
                'serial_number': idx,
                'transaction_id': trans.id,
                'invoice_date': trans.transaction_date,
                'supplier_id': trans.partner_id.id,
                'supplier_bin': trans.partner_bin,
                'invoice_number': trans.move_name,
                'purchase_value': trans.taxable_amount,
                'vat_amount': trans.vat_amount,
                'total_amount': trans.taxable_amount + trans.vat_amount,
            })
        
        self.env['mushak.form.6.2.1.line'].create(line_vals)
        self.state = 'generated'

    def action_confirm(self):
        """Confirm the register"""
        self.write({'state': 'confirmed'})

    def action_print(self):
        """Print Mushak 6.2.1"""
        return self.env.ref('smart_distribution_vat_ait.action_report_mushak_6_2_1').report_action(self)


class MushakForm621Line(models.Model):
    _name = 'mushak.form.6.2.1.line'
    _description = 'Mushak Form 6.2.1 - Line Item'
    _order = 'serial_number'

    form_id = fields.Many2one(
        'mushak.form.6.2.1',
        string='Purchase Register',
        required=True,
        ondelete='cascade'
    )
    
    # Serial Number
    serial_number = fields.Integer(
        string='S/L',
        required=True
    )
    
    # Reference
    transaction_id = fields.Many2one(
        'vat.transaction',
        string='VAT Transaction'
    )
    
    # Invoice Details
    invoice_date = fields.Date(
        string='Invoice Date',
        required=True
    )
    invoice_number = fields.Char(
        string='Invoice Number'
    )
    
    # Supplier Information
    supplier_id = fields.Many2one(
        'res.partner',
        string='Supplier Name',
        required=True
    )
    supplier_bin = fields.Char(
        string='Supplier BIN'
    )
    
    # Amounts
    purchase_value = fields.Monetary(
        string='Purchase Value',
        currency_field='company_currency_id',
        required=True
    )
    vat_amount = fields.Monetary(
        string='VAT Amount',
        currency_field='company_currency_id',
        required=True
    )
    total_amount = fields.Monetary(
        string='Total Amount',
        currency_field='company_currency_id',
        required=True
    )
    
    # Currency
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='form_id.company_currency_id',
        store=True
    )
```

### 4.13 vat_challan.py - VAT Challan Management

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class VatChallan(models.Model):
    _name = 'vat.challan'
    _description = 'VAT Challan'
    _order = 'challan_date desc, id desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Challan Identification
    name = fields.Char(
        string='Challan Number',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New')
    )
    
    # Challan Details
    challan_date = fields.Date(
        string='Challan Date',
        required=True,
        default=fields.Date.context_today
    )
    challan_type = fields.Selection([
        ('vat', 'VAT Payment'),
        ('sd', 'Supplementary Duty'),
        ('excise', 'Excise Duty'),
        ('other', 'Other Tax'),
    ], string='Challan Type', required=True, default='vat')
    
    # Bank Information
    bank_name = fields.Char(
        string='Bank Name',
        required=True
    )
    bank_branch = fields.Char(
        string='Branch Name',
        required=True
    )
    account_code = fields.Char(
        string='Treasury Account Code',
        required=True,
        default='1-1133-0015-0311'  # Default VAT code
    )
    
    # Payment Details
    amount = fields.Monetary(
        string='Challan Amount',
        currency_field='company_currency_id',
        required=True
    )
    amount_in_words = fields.Char(
        string='Amount in Words',
        compute='_compute_amount_in_words',
        store=True
    )
    payment_mode = fields.Selection([
        ('cash', 'Cash'),
        ('cheque', 'Cheque'),
        ('draft', 'Bank Draft'),
        'online', 'Online Transfer'),
    ], string='Payment Mode', required=True, default='cash')
    cheque_number = fields.Char(
        string='Cheque/DD Number'
    )
    cheque_date = fields.Date(
        string='Cheque/DD Date'
    )
    
    # Period Reference
    period_from = fields.Date(
        string='Period From'
    )
    period_to = fields.Date(
        string='Period To'
    )
    
    # Related Documents
    move_ids = fields.Many2many(
        'account.move',
        'account_move_vat_challan_rel',
        'challan_id',
        'move_id',
        string='Related Invoices'
    )
    mushak_9_1_id = fields.Many2one(
        'mushak.form.9.1',
        string='Related VAT Return'
    )
    
    # Currency
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='company_id.currency_id',
        store=True
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('submitted', 'Submitted to Bank'),
        ('paid', 'Paid'),
        ('verified', 'Verified'),
    ], string='Status', default='draft', tracking=True)
    
    # Attachment
    challan_attachment = fields.Binary(
        string='Challan Copy',
        attachment=True,
        required=True
    )
    challan_filename = fields.Char(
        string='Challan Filename'
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Generate challan sequence number"""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('vat.challan') or _('New')
        return super(VatChallan, self).create(vals_list)

    @api.depends('amount')
    def _compute_amount_in_words(self):
        """Convert amount to words"""
        for challan in self:
            challan.amount_in_words = challan.company_currency_id.amount_to_text(challan.amount)

    @api.constrains('challan_attachment')
    def _check_challan_attachment(self):
        """Ensure challan attachment is provided"""
        for challan in self:
            if not challan.challan_attachment and challan.state != 'draft':
                raise UserError(_('Challan attachment is required.'))

    def action_confirm(self):
        """Confirm the challan"""
        self.write({'state': 'confirmed'})

    def action_submit_bank(self):
        """Mark as submitted to bank"""
        self.write({'state': 'submitted'})

    def action_mark_paid(self):
        """Mark as paid"""
        self.write({'state': 'paid'})

    def action_verify(self):
        """Mark as verified"""
        self.write({'state': 'verified'})

    def action_print(self):
        """Print VAT challan"""
        return self.env.ref('smart_distribution_vat_ait.action_report_vat_challan').report_action(self)

    def action_view_attachment(self):
        """View challan attachment"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': '/web/content/%s/%s' % (self.id, self.challan_filename),
            'target': 'new',
        }
```

### 4.14 ait_challan.py - AIT Challan Management

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class AitChallan(models.Model):
    _name = 'ait.challan'
    _description = 'AIT Challan'
    _order = 'challan_date desc, id desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Challan Identification
    name = fields.Char(
        string='Challan Number',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New')
    )
    
    # Related Transaction
    transaction_id = fields.Many2one(
        'ait.transaction',
        string='AIT Transaction'
    )
    
    # Vendor Information
    partner_id = fields.Many2one(
        'res.partner',
        string='Vendor',
        required=True
    )
    partner_tin = fields.Char(
        string='Vendor TIN',
        related='partner_id.tin_number',
        store=True
    )
    
    # Challan Details
    challan_date = fields.Date(
        string='Challan Date',
        required=True,
        default=fields.Date.context_today
    )
    
    # Bank Information
    bank_name = fields.Char(
        string='Bank Name',
        required=True
    )
    bank_branch = fields.Char(
        string='Branch Name',
        required=True
    )
    account_code = fields.Char(
        string='Treasury Account Code',
        required=True,
        default='1-1131-0001-0311'  # AIT code
    )
    
    # AIT Amounts
    ait_amount = fields.Monetary(
        string='AIT Amount',
        currency_field='company_currency_id',
        required=True
    )
    amount_in_words = fields.Char(
        string='Amount in Words',
        compute='_compute_amount_in_words',
        store=True
    )
    
    # Deduction Details
    base_amount = fields.Monetary(
        string='Base Amount',
        currency_field='company_currency_id',
        help='Amount on which AIT was deducted'
    )
    ait_rate = fields.Float(
        string='AIT Rate (%)',
        default=5.0
    )
    
    # Payment Mode
    payment_mode = fields.Selection([
        ('cash', 'Cash'),
        ('cheque', 'Cheque'),
        ('draft', 'Bank Draft'),
        ('online', 'Online Transfer'),
    ], string='Payment Mode', required=True, default='cash')
    cheque_number = fields.Char(
        string='Cheque/DD Number'
    )
    
    # Currency
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='company_id.currency_id',
        store=True
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('submitted', 'Submitted to Bank'),
        ('paid', 'Paid'),
        ('certificate_issued', 'Certificate Issued'),
    ], string='Status', default='draft', tracking=True)
    
    # Certificate
    certificate_number = fields.Char(
        string='Certificate Number'
    )
    certificate_date = fields.Date(
        string='Certificate Date'
    )
    
    # Attachment
    challan_attachment = fields.Binary(
        string='Challan Copy',
        attachment=True,
        required=True
    )
    challan_filename = fields.Char(
        string='Challan Filename'
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Generate challan sequence number"""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('ait.challan') or _('New')
        return super(AitChallan, self).create(vals_list)

    @api.depends('ait_amount')
    def _compute_amount_in_words(self):
        """Convert amount to words"""
        for challan in self:
            challan.amount_in_words = challan.company_currency_id.amount_to_text(challan.ait_amount)

    def action_confirm(self):
        """Confirm the challan"""
        self.write({'state': 'confirmed'})

    def action_submit_bank(self):
        """Mark as submitted to bank"""
        self.write({'state': 'submitted'})

    def action_mark_paid(self):
        """Mark as paid and update transaction"""
        self.write({'state': 'paid'})
        if self.transaction_id:
            self.transaction_id.state = 'deposited'

    def action_issue_certificate(self):
        """Issue AIT certificate"""
        self.ensure_one()
        if self.state != 'paid':
            raise UserError(_('Challan must be paid before issuing certificate.'))
        
        self.certificate_number = self.env['ir.sequence'].next_by_code('ait.certificate') or _('New')
        self.certificate_date = fields.Date.today()
        self.state = 'certificate_issued'
        
        # Update transaction
        if self.transaction_id:
            self.transaction_id.certificate_number = self.certificate_number
            self.transaction_id.certificate_date = self.certificate_date
            self.transaction_id.state = 'certificate_issued'

    def action_print_challan(self):
        """Print AIT challan"""
        return self.env.ref('smart_distribution_vat_ait.action_report_ait_challan').report_action(self)

    def action_print_certificate(self):
        """Print AIT certificate"""
        return self.env.ref('smart_distribution_vat_ait.action_report_ait_certificate').report_action(self)
```

### 4.15 vat_config.py - Configuration Settings

```python
# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class VatConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    # VAT Configuration
    vat_rate_default = fields.Float(
        string='Default VAT Rate (%)',
        config_parameter='smart_distribution_vat_ait.vat_rate_default',
        default=15.0
    )
    vat_registration_threshold = fields.Monetary(
        string='VAT Registration Threshold',
        config_parameter='smart_distribution_vat_ait.vat_registration_threshold',
        default=8000000.0,  # 80 lakhs BDT
        currency_field='company_currency_id'
    )
    
    # AIT Configuration
    ait_rate_with_tin = fields.Float(
        string='AIT Rate With TIN (%)',
        config_parameter='smart_distribution_vat_ait.ait_rate_with_tin',
        default=5.0
    )
    ait_rate_without_tin = fields.Float(
        string='AIT Rate Without TIN (%)',
        config_parameter='smart_distribution_vat_ait.ait_rate_without_tin',
        default=7.5
    )
    
    # Mushak Form Configuration
    mushak_6_3_sequence = fields.Many2one(
        'ir.sequence',
        string='Mushak 6.3 Sequence',
        config_parameter='smart_distribution_vat_ait.mushak_6_3_sequence'
    )
    mushak_9_1_sequence = fields.Many2one(
        'ir.sequence',
        string='Mushak 9.1 Sequence',
        config_parameter='smart_distribution_vat_ait.mushak_9_1_sequence'
    )
    
    # Challan Configuration
    vat_challan_mandatory = fields.Boolean(
        string='VAT Challan Mandatory',
        config_parameter='smart_distribution_vat_ait.vat_challan_mandatory',
        default=True
    )
    ait_challan_mandatory = fields.Boolean(
        string='AIT Challan Mandatory',
        config_parameter='smart_distribution_vat_ait.ait_challan_mandatory',
        default=True
    )
    
    # Company Currency
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Company Currency',
        related='company_id.currency_id',
        readonly=True
    )
    
    # NBR Settings
    nbr_e_return_enabled = fields.Boolean(
        string='Enable NBR E-Return',
        config_parameter='smart_distribution_vat_ait.nbr_e_return_enabled',
        default=False
    )
    nbr_api_key = fields.Char(
        string='NBR API Key',
        config_parameter='smart_distribution_vat_ait.nbr_api_key'
    )


class ResCompany(models.Model):
    _inherit = 'res.company'

    # VAT/BIN Information
    vat_number = fields.Char(
        string='VAT/BIN Number',
        size=17,
        help='Business Identification Number'
    )
    tin_number = fields.Char(
        string='TIN Number',
        size=12,
        help='Taxpayer Identification Number'
    )
    vat_registration_date = fields.Date(
        string='VAT Registration Date'
    )
    vat_circle = fields.Char(
        string='VAT Circle'
    )
    vat_tax_payer_type = fields.Selection([
        ('regular', 'Regular'),
        ('large', 'Large Taxpayer'),
        ('turnover', 'Turnover Tax'),
    ], string='Tax Payer Type', default='regular')
    
    # Authorized Person
    vat_authorized_person = fields.Char(
        string='Authorized Person Name'
    )
    vat_authorized_designation = fields.Char(
        string='Authorized Person Designation'
    )
```

---

## 5. VAT CALCULATION LOGIC

### 5.1 VAT Calculation Service

```python
# -*- coding: utf-8 -*-

from odoo import api, models, _
from odoo.tools import float_round


class VatCalculationService(models.AbstractModel):
    _name = 'vat.calculation.service'
    _description = 'VAT Calculation Service'

    @api.model
    def calculate_vat(self, price_unit, quantity, vat_rate=15.0, vat_included=False):
        """
        Calculate VAT amount
        
        Args:
            price_unit: Unit price
            quantity: Quantity
            vat_rate: VAT rate percentage (default 15%)
            vat_included: True if price includes VAT
            
        Returns:
            dict with vat_amount, taxable_value, total_amount
        """
        total = price_unit * quantity
        
        if vat_included:
            # VAT included: Extract VAT from total
            taxable_value = total / (1 + (vat_rate / 100))
            vat_amount = total - taxable_value
        else:
            # VAT excluded: Add VAT to total
            taxable_value = total
            vat_amount = total * (vat_rate / 100)
        
        total_amount = taxable_value + vat_amount
        
        return {
            'vat_amount': float_round(vat_amount, precision_digits=2),
            'taxable_value': float_round(taxable_value, precision_digits=2),
            'total_amount': float_round(total_amount, precision_digits=2),
        }

    @api.model
    def calculate_ait(self, base_amount, has_tin=True):
        """
        Calculate AIT amount
        
        Args:
            base_amount: Amount subject to AIT
            has_tin: Whether vendor has valid TIN
            
        Returns:
            dict with ait_amount, ait_rate
        """
        # Get rates from configuration
        config = self.env['ir.config_parameter'].sudo()
        rate_with_tin = float(config.get_param('smart_distribution_vat_ait.ait_rate_with_tin', 5.0))
        rate_without_tin = float(config.get_param('smart_distribution_vat_ait.ait_rate_without_tin', 7.5))
        
        ait_rate = rate_with_tin if has_tin else rate_without_tin
        ait_amount = base_amount * (ait_rate / 100)
        
        return {
            'ait_amount': float_round(ait_amount, precision_digits=2),
            'ait_rate': ait_rate,
        }

    @api.model
    def get_net_vat_position(self, date_from, date_to, company_id=None):
        """
        Calculate net VAT position for a period
        
        Returns:
            dict with output_vat, input_vat, net_vat
        """
        if not company_id:
            company_id = self.env.company.id
        
        VatTransaction = self.env['vat.transaction']
        
        domain = [
            ('transaction_date', '>=', date_from),
            ('transaction_date', '<=', date_to),
            ('company_id', '=', company_id),
            ('state', 'in', ['posted', 'reconciled']),
        ]
        
        transactions = VatTransaction.search(domain)
        
        output_vat = sum(t.vat_amount for t in transactions if t.vat_nature == 'output')
        input_vat = sum(t.vat_amount for t in transactions if t.vat_nature in ['input', 'input_fixed'])
        
        return {
            'output_vat': output_vat,
            'input_vat': input_vat,
            'net_vat': output_vat - input_vat,
        }

    @api.model
    def validate_tin_format(self, tin_number):
        """Validate TIN format (12 digits)"""
        if not tin_number:
            return False
        import re
        return bool(re.match(r'^\d{12}$', tin_number.replace(' ', '').replace('-', '')))

    @api.model
    def validate_bin_format(self, bin_number):
        """Validate BIN format (13 or 17 digits)"""
        if not bin_number:
            return False
        import re
        return bool(re.match(r'^\d{13}(\d{4})?$', bin_number.replace(' ', '').replace('-', '')))
```

### 5.2 VAT Calculation Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    VAT CALCULATION FLOW                         │
└─────────────────────────────────────────────────────────────────┘

1. SALES VAT CALCULATION
   ┌─────────────────┐
   │  Product Price  │
   │  (Unit Price)   │
   └────────┬────────┘
            │
            ▼
   ┌─────────────────┐     ┌─────────────────┐
   │  Check VAT      │────▶│  Exempt/Zero?   │──Yes──▶ VAT = 0
   │  Category       │     └─────────────────┘
   └────────┬────────┘           │
            │ No                 │
            ▼                    │
   ┌─────────────────┐           │
   │  VAT Inclusive? │──Yes──────┘
   └────────┬────────┘
            │
     ┌──────┴──────┐
     │             │
    Yes           No
     │             │
     ▼             ▼
┌─────────┐   ┌─────────┐
│VAT =    │   │VAT =    │
│Price -  │   │Price ×  │
│(Price/  │   │15%      │
│1.15)    │   │         │
└─────────┘   └─────────┘


2. PURCHASE VAT CALCULATION (Input VAT)
   ┌─────────────────┐
   │ Purchase Price  │
   └────────┬────────┘
            │
            ▼
   ┌─────────────────┐
   │ Vendor has BIN? │──No──▶ Input VAT = 0 (No credit)
   └────────┬────────┘
            │ Yes
            ▼
   ┌─────────────────┐
   │ VAT Rate = 15%  │
   └────────┬────────┘
            │
            ▼
   ┌─────────────────┐
   │ Input VAT =     │
   │ Price × 15%     │
   └─────────────────┘


3. AIT CALCULATION
   ┌─────────────────┐
   │ Purchase Amount │
   └────────┬────────┘
            │
            ▼
   ┌─────────────────┐
   │ Vendor has TIN? │
   └────────┬────────┘
            │
     ┌──────┴──────┐
     │             │
    Yes           No
     │             │
     ▼             ▼
┌─────────┐   ┌─────────┐
│AIT Rate │   │AIT Rate │
│= 5%     │   │= 7.5%   │
└────┬────┘   └────┬────┘
     │             │
     └──────┬──────┘
            │
            ▼
   ┌─────────────────┐
   │ AIT = Amount ×  │
   │ Rate            │
   └─────────────────┘
```

---

## 6. MUSHAK FORMS IMPLEMENTATION

### 6.1 Mushak Form 6.3 (Tax Invoice) Structure

```
┌─────────────────────────────────────────────────────────────────┐
│                     GOVERNMENT OF BANGLADESH                    │
│              NATIONAL BOARD OF REVENUE (NBR)                    │
│                                                                 │
│                      TAX INVOICE                                │
│                    [MUSHAK 6.3]                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  BIN of Seller: [17-digit BIN]       Invoice No: [Auto]         │
│  Name: [Company Name]                Date: [Invoice Date]       │
│  Address: [Company Address]          Time of Supply: [Date]     │
│  Contact: [Phone/Email]                                         │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│  Customer Name: [Partner Name]                                  │
│  Customer BIN: [13/17-digit BIN]                                │
│  Customer Address: [Full Address]                               │
├─────────────────────────────────────────────────────────────────┤
│ S/L │ Description │ Unit │ Qty │ Unit Price │ Taxable │ VAT   │
│     │             │      │     │            │ Value   │ Amount│
├─────┼─────────────┼──────┼─────┼────────────┼─────────┼───────┤
│  1  │ [Product 1] │ Pcs  │ 10  │ 1,000.00   │ 10,000  │ 1,500 │
│  2  │ [Product 2] │ Pcs  │  5  │ 2,000.00   │ 10,000  │ 1,500 │
├─────┴─────────────┴──────┴─────┴────────────┼─────────┼───────┤
│                                    TOTAL    │ 20,000  │ 3,000 │
├─────────────────────────────────────────────────────────────────┤
│  In Words: [Amount in Words]                                    │
│                                                                 │
│  Authorized Signature: ________________    Date: __________     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 6.2 Mushak Form 9.1 (VAT Return) Structure

```
┌─────────────────────────────────────────────────────────────────┐
│                     GOVERNMENT OF BANGLADESH                    │
│              NATIONAL BOARD OF REVENUE (NBR)                    │
│                                                                 │
│                      VAT RETURN                                 │
│                    [MUSHAK 9.1]                                 │
│                    Form No: [Auto]                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. BIN: [17-digit]                    2. Month: [Month/Year]   │
│  3. Name of Taxpayer: [Company Name]                            │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│ PART 1: SUPPLIES / SALES                                        │
├─────────────────────────────────────────────────────────────────┤
│ A. Net Supplier Value                                           │
│    (1) Zero Rated Supplies:           [Amount]    [VAT=0]       │
│    (2) Exempted Supplies:             [Amount]    [VAT=0]       │
│    (3) Standard Rated Supplies:       [Amount]    [VAT=15%]     │
│ B. Export:                            [Amount]    [VAT=0]       │
├─────────────────────────────────────────────────────────────────┤
│ C. Total Output VAT:                  [Total Output VAT]        │
├─────────────────────────────────────────────────────────────────┤
│ PART 2: PURCHASE / INPUT VAT                                    │
├─────────────────────────────────────────────────────────────────┤
│ A. Zero Rated/Exempted Purchases    [Amount]                    │
│ B. Standard Rated Purchases (Local) [Amount]  [Input VAT Local] │
│    Standard Rated Purchases (Import)[Amount]  [Input VAT Import]│
│ C. Total Input VAT:                  [Total Input VAT]          │
├─────────────────────────────────────────────────────────────────┤
│ PART 3: NET VAT CALCULATION                                     │
├─────────────────────────────────────────────────────────────────┤
│ Output VAT - Input VAT = Net VAT Payable:  [Net Amount]         │
│ Add: VAT Adjusted (Addition)               [Amount]             │
│ Less: VAT Adjusted (Reduction)             [Amount]             │
│ Less: VAT Carried Forward                  [Amount]             │
│ FINAL VAT PAYABLE:                         [Final Amount]       │
└─────────────────────────────────────────────────────────────────┘
```

### 6.3 Mushak Form 6.2.1 (Purchase Register) Structure

```
┌─────────────────────────────────────────────────────────────────┐
│                     GOVERNMENT OF BANGLADESH                    │
│              NATIONAL BOARD OF REVENUE (NBR)                    │
│                                                                 │
│                   PURCHASE REGISTER                             │
│                   [MUSHAK 6.2.1]                                │
├─────────────────────────────────────────────────────────────────┤
│  BIN of Purchaser: [17-digit BIN]                               │
│  Name: [Company Name]                                           │
│  Period: [From Date] to [To Date]                               │
├─────────────────────────────────────────────────────────────────┤
│ S/L │ Date │ Supplier │ Supplier │ Invoice  │ Purchase │ VAT   │
│     │      │ Name     │ BIN      │ Number   │ Value    │ Amount│
├─────┼──────┼──────────┼──────────┼──────────┼──────────┼───────┤
│  1  │01/02 │ ABC Ltd  │1234567890│ INV/001  │ 50,000   │ 7,500 │
│  2  │05/02 │ XYZ Ltd  │0987654321│ INV/002  │ 30,000   │ 4,500 │
├─────┴──────┴──────────┴──────────┴──────────┼──────────┼───────┤
│                                     TOTAL    │ 80,000   │12,000 │
└─────────────────────────────────────────────────────────────────┘
```



---

## 7. VIEWS AND USER INTERFACE (XML)

### 7.1 res_partner_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Partner Form View - Add VAT/BIN Tab -->
    <record id="view_partner_form_vat_inherit" model="ir.ui.view">
        <field name="name">res.partner.form.vat.inherit</field>
        <field name="model">res.partner</field>
        <field name="inherit_id" ref="base.view_partner_form"/>
        <field name="arch" type="xml">
            <xpath expr="//page[@name='sales_purchases']" position="after">
                <page string="Bangladesh Tax" name="bangladesh_tax">
                    <group>
                        <group string="TIN/BIN Information">
                            <field name="tin_number" 
                                   placeholder="e.g., 123456789012"/>
                            <field name="tin_verified" readonly="1"/>
                            <field name="bin_number" 
                                   placeholder="e.g., 1234567890123"/>
                            <field name="bin_verified" readonly="1"/>
                            <field name="bin_type" readonly="1"/>
                            <button name="action_verify_tin_bin" 
                                    string="Verify TIN/BIN" 
                                    type="object" 
                                    class="btn-primary"
                                    icon="fa-check"/>
                        </group>
                        <group string="VAT Registration">
                            <field name="vat_registration_date"/>
                            <field name="vat_category"/>
                        </group>
                    </group>
                    <group string="AIT Configuration">
                        <field name="is_ait_applicable"/>
                        <field name="ait_rate" 
                               attrs="{'invisible': [('is_ait_applicable', '=', False)]}"/>
                    </group>
                    <group string="Customs Information" 
                           attrs="{'invisible': [('is_company', '=', False)]}">
                        <field name="is_customs_agent"/>
                        <field name="customs_license_no" 
                               attrs="{'invisible': [('is_customs_agent', '=', False)]}"/>
                    </group>
                </page>
            </xpath>
        </field>
    </record>

    <!-- Partner Tree View - Add BIN column -->
    <record id="view_partner_tree_vat_inherit" model="ir.ui.view">
        <field name="name">res.partner.tree.vat.inherit</field>
        <field name="model">res.partner</field>
        <field name="inherit_id" ref="base.view_partner_tree"/>
        <field name="arch" type="xml">
            <field name="vat" position="after">
                <field name="bin_number" optional="show"/>
                <field name="tin_number" optional="hide"/>
            </field>
        </field>
    </record>

    <!-- Partner Search View - Add TIN/BIN filters -->
    <record id="view_partner_search_vat_inherit" model="ir.ui.view">
        <field name="name">res.partner.search.vat.inherit</field>
        <field name="model">res.partner</field>
        <field name="inherit_id" ref="base.view_res_partner_filter"/>
        <field name="arch" type="xml">
            <field name="name" position="after">
                <field name="tin_number" string="TIN"/>
                <field name="bin_number" string="BIN"/>
            </field>
            <filter name="type_company" position="after">
                <separator/>
                <filter name="has_tin" string="Has TIN" domain="[('tin_number', '!=', False)]"/>
                <filter name="has_bin" string="Has BIN" domain="[('bin_number', '!=', False)]"/>
                <filter name="ait_applicable" string="AIT Applicable" domain="[('is_ait_applicable', '=', True)]"/>
            </filter>
        </field>
    </record>
</odoo>
```

### 7.2 product_template_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Product Form View - Add VAT Tab -->
    <record id="view_product_template_form_vat_inherit" model="ir.ui.view">
        <field name="name">product.template.form.vat.inherit</field>
        <field name="model">product.template</field>
        <field name="inherit_id" ref="product.product_template_form_view"/>
        <field name="arch" type="xml">
            <xpath expr="//page[@name='general_information']" position="after">
                <page string="Bangladesh VAT" name="bangladesh_vat">
                    <group>
                        <group>
                            <field name="vat_category" required="1"/>
                            <field name="vat_rate" readonly="1"/>
                            <field name="is_vat_inclusive"/>
                        </group>
                        <group>
                            <field name="hscode" placeholder="e.g., 3304.99"/>
                        </group>
                    </group>
                    <div class="alert alert-info" role="alert">
                        <strong>VAT Category Guide:</strong>
                        <ul>
                            <li><strong>Standard Rated (15%):</strong> Most goods and services</li>
                            <li><strong>Zero Rated (0%):</strong> Export goods, essential services</li>
                            <li><strong>Exempt:</strong> Essential goods (food, medicine)</li>
                            <li><strong>Non-VAT:</strong> Outside VAT scope</li>
                        </ul>
                    </div>
                </page>
            </xpath>
        </field>
    </record>

    <!-- Product Tree View - Add VAT column -->
    <record id="view_product_template_tree_vat_inherit" model="ir.ui.view">
        <field name="name">product.template.tree.vat.inherit</field>
        <field name="model">product.template</field>
        <field name="inherit_id" ref="product.product_template_tree_view"/>
        <field name="arch" type="xml">
            <field name="list_price" position="after">
                <field name="vat_category" optional="show"/>
                <field name="vat_rate" optional="show"/>
            </field>
        </field>
    </record>
</odoo>
```

### 7.3 account_move_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Invoice Form View - VAT Fields -->
    <record id="view_move_form_vat_inherit" model="ir.ui.view">
        <field name="name">account.move.form.vat.inherit</field>
        <field name="model">account.move</field>
        <field name="inherit_id" ref="account.view_move_form"/>
        <field name="arch" type="xml">
            <!-- Add VAT Status badge -->
            <xpath expr="//header" position="inside">
                <field name="vat_status" widget="statusbar" 
                       attrs="{'invisible': [('move_type', 'not in', ['out_invoice', 'out_refund', 'in_invoice', 'in_refund'])]}"/>
            </xpath>

            <!-- Add Calculate VAT button -->
            <xpath expr="//header/button[@name='action_post'][1]" position="before">
                <button name="action_calculate_vat" 
                        string="Calculate VAT" 
                        type="object" 
                        class="oe_highlight"
                        attrs="{'invisible': ['|', ('state', '!=', 'draft'), ('move_type', 'not in', ['out_invoice', 'out_refund', 'in_invoice', 'in_refund'])]}"/>
            </xpath>

            <!-- Add Mushak 6.3 button for sales invoices -->
            <xpath expr="//header/button[@name='action_post'][1]" position="after">
                <button name="action_generate_mushak_6_3" 
                        string="Generate Mushak 6.3" 
                        type="object"
                        attrs="{'invisible': ['|', ('move_type', 'not in', ['out_invoice']), ('mushak_6_3_id', '!=', False)]}"/>
                <button name="action_view_mushak_6_3" 
                        string="View Mushak 6.3" 
                        type="object"
                        class="oe_highlight"
                        attrs="{'invisible': [('mushak_6_3_id', '=', False)]}"/>
            </xpath>

            <!-- Add VAT Summary in Other Info tab -->
            <xpath expr="//page[@id='other_tab']//group[@name='accounting_info_group']" position="after">
                <group string="Bangladesh VAT" 
                       attrs="{'invisible': [('move_type', 'not in', ['out_invoice', 'out_refund', 'in_invoice', 'in_refund'])]}">
                    <field name="vat_amount"/>
                    <field name="ait_amount" attrs="{'invisible': [('move_type', 'not in', ['in_invoice', 'in_refund'])]}"/>
                    <field name="ait_applicable" attrs="{'invisible': [('move_type', 'not in', ['in_invoice', 'in_refund'])]}"/>
                    <field name="mushak_6_3_number" readonly="1"/>
                    <field name="is_export" attrs="{'invisible': [('move_type', 'not in', ['out_invoice', 'out_refund'])]}"/>
                    <field name="destination_country" attrs="{'invisible': [('is_export', '=', False)]}"/>
                </group>
            </xpath>
        </field>
    </record>

    <!-- Invoice Line Tree View - Add VAT columns -->
    <record id="view_move_line_tree_vat_inherit" model="ir.ui.view">
        <field name="name">account.move.line.tree.vat.inherit</field>
        <field name="model">account.move.line</field>
        <field name="inherit_id" ref="account.view_move_line_tree"/>
        <field name="arch" type="xml">
            <field name="price_subtotal" position="after">
                <field name="vat_category" optional="show"/>
                <field name="vat_rate" optional="show"/>
                <field name="vat_amount" optional="show"/>
                <field name="ait_amount" optional="hide"/>
            </field>
        </field>
    </record>

    <!-- Invoice Tree View - Add VAT columns -->
    <record id="view_invoice_tree_vat_inherit" model="ir.ui.view">
        <field name="name">account.invoice.tree.vat.inherit</field>
        <field name="model">account.move</field>
        <field name="inherit_id" ref="account.view_invoice_tree"/>
        <field name="arch" type="xml">
            <field name="amount_total_signed" position="after">
                <field name="vat_amount" optional="show" sum="Total VAT"/>
                <field name="mushak_6_3_number" optional="hide"/>
            </field>
        </field>
    </record>
</odoo>
```

### 7.4 vat_transaction_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- VAT Transaction Tree View -->
    <record id="view_vat_transaction_tree" model="ir.ui.view">
        <field name="name">vat.transaction.tree</field>
        <field name="model">vat.transaction</field>
        <field name="arch" type="xml">
            <tree decoration-info="state=='draft'" 
                  decoration-success="state=='posted'"
                  decoration-muted="state=='cancelled'">
                <field name="name"/>
                <field name="transaction_date"/>
                <field name="move_name"/>
                <field name="partner_id"/>
                <field name="partner_bin"/>
                <field name="transaction_type"/>
                <field name="vat_nature"/>
                <field name="taxable_value" sum="Total"/>
                <field name="vat_amount" sum="Total VAT"/>
                <field name="state" widget="badge" 
                       decoration-info="state=='draft'"
                       decoration-success="state=='posted'"
                       decoration-warning="state=='reconciled'"
                       decoration-danger="state=='cancelled'"/>
            </tree>
        </field>
    </record>

    <!-- VAT Transaction Form View -->
    <record id="view_vat_transaction_form" model="ir.ui.view">
        <field name="name">vat.transaction.form</field>
        <field name="model">vat.transaction</field>
        <field name="arch" type="xml">
            <form string="VAT Transaction">
                <header>
                    <button name="action_post" string="Post" type="object" 
                            class="oe_highlight" states="draft"/>
                    <button name="action_reconcile" string="Reconcile" type="object" 
                            class="oe_highlight" states="posted"/>
                    <button name="action_cancel" string="Cancel" type="object" 
                            states="draft,posted"/>
                    <field name="state" widget="statusbar"/>
                </header>
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="name" readonly="1"/>
                        </h1>
                    </div>
                    <group>
                        <group>
                            <field name="transaction_date"/>
                            <field name="transaction_type"/>
                            <field name="vat_nature"/>
                            <field name="partner_id"/>
                            <field name="partner_bin"/>
                        </group>
                        <group>
                            <field name="move_id"/>
                            <field name="move_name"/>
                            <field name="product_id"/>
                            <field name="mushak_form_id"/>
                        </group>
                    </group>
                    <group string="VAT Amounts">
                        <group>
                            <field name="taxable_value"/>
                            <field name="vat_rate"/>
                        </group>
                        <group>
                            <field name="vat_amount"/>
                        </group>
                    </group>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- VAT Transaction Search View -->
    <record id="view_vat_transaction_search" model="ir.ui.view">
        <field name="name">vat.transaction.search</field>
        <field name="model">vat.transaction</field>
        <field name="arch" type="xml">
            <search>
                <field name="name"/>
                <field name="move_name"/>
                <field name="partner_id"/>
                <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                <filter name="posted" string="Posted" domain="[('state', '=', 'posted')]"/>
                <filter name="reconciled" string="Reconciled" domain="[('state', '=', 'reconciled')]"/>
                <separator/>
                <filter name="sales" string="Sales" domain="[('transaction_type', '=', 'sale')]"/>
                <filter name="purchases" string="Purchases" domain="[('transaction_type', '=', 'purchase')]"/>
                <filter name="exports" string="Exports" domain="[('transaction_type', '=', 'export')]"/>
                <filter name="imports" string="Imports" domain="[('transaction_type', '=', 'import')]"/>
                <separator/>
                <filter name="output_vat" string="Output VAT" domain="[('vat_nature', '=', 'output')]"/>
                <filter name="input_vat" string="Input VAT" domain="[('vat_nature', '=', 'input')]"/>
                <group expand="0" string="Group By">
                    <filter name="group_by_partner" string="Partner" context="{'group_by': 'partner_id'}"/>
                    <filter name="group_by_type" string="Transaction Type" context="{'group_by': 'transaction_type'}"/>
                    <filter name="group_by_nature" string="VAT Nature" context="{'group_by': 'vat_nature'}"/>
                    <filter name="group_by_date" string="Date" context="{'group_by': 'transaction_date:month'}"/>
                </group>
            </search>
        </field>
    </record>

    <!-- VAT Transaction Pivot View -->
    <record id="view_vat_transaction_pivot" model="ir.ui.view">
        <field name="name">vat.transaction.pivot</field>
        <field name="model">vat.transaction</field>
        <field name="arch" type="xml">
            <pivot string="VAT Analysis">
                <field name="transaction_date" type="row" interval="month"/>
                <field name="vat_nature" type="col"/>
                <field name="vat_amount" type="measure"/>
                <field name="taxable_value" type="measure"/>
            </pivot>
        </field>
    </record>

    <!-- VAT Transaction Graph View -->
    <record id="view_vat_transaction_graph" model="ir.ui.view">
        <field name="name">vat.transaction.graph</field>
        <field name="model">vat.transaction</field>
        <field name="arch" type="xml">
            <graph string="VAT Trends" type="line">
                <field name="transaction_date" interval="month"/>
                <field name="vat_amount" type="measure"/>
            </graph>
        </field>
    </record>

    <!-- VAT Transaction Action -->
    <record id="action_vat_transaction" model="ir.actions.act_window">
        <field name="name">VAT Transactions</field>
        <field name="res_model">vat.transaction</field>
        <field name="view_mode">tree,form,pivot,graph</field>
        <field name="search_view_id" ref="view_vat_transaction_search"/>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                No VAT transactions found
            </p>
            <p>
                VAT transactions are automatically created when invoices are posted.
            </p>
        </field>
    </record>
</odoo>
```

### 7.5 mushak_form_6_3_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Mushak 6.3 Tree View -->
    <record id="view_mushak_6_3_tree" model="ir.ui.view">
        <field name="name">mushak.form.6.3.tree</field>
        <field name="model">mushak.form.6.3</field>
        <field name="arch" type="xml">
            <tree decoration-info="state=='draft'" 
                  decoration-success="state=='confirmed'">
                <field name="form_number"/>
                <field name="invoice_number"/>
                <field name="invoice_date"/>
                <field name="partner_id"/>
                <field name="customer_bin"/>
                <field name="total_taxable_value" sum="Total"/>
                <field name="total_vat_amount" sum="Total VAT"/>
                <field name="total_amount" sum="Total"/>
                <field name="state" widget="badge"
                       decoration-info="state=='draft'"
                       decoration-success="state=='confirmed'"
                       decoration-muted="state=='printed'"/>
            </tree>
        </field>
    </record>

    <!-- Mushak 6.3 Form View -->
    <record id="view_mushak_6_3_form" model="ir.ui.view">
        <field name="name">mushak.form.6.3.form</field>
        <field name="model">mushak.form.6.3</field>
        <field name="arch" type="xml">
            <form string="Mushak 6.3 - Tax Invoice">
                <header>
                    <button name="action_confirm" string="Confirm" type="object" 
                            class="oe_highlight" states="draft"/>
                    <button name="action_print" string="Print" type="object" 
                            class="oe_highlight" states="confirmed,printed"/>
                    <button name="action_cancel" string="Cancel" type="object" 
                            states="draft,confirmed"/>
                    <button name="action_generate_lines" string="Generate Lines" 
                            type="object" states="draft"/>
                    <field name="state" widget="statusbar"/>
                </header>
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="form_number" readonly="1"/>
                        </h1>
                    </div>
                    <group>
                        <group string="Seller Information">
                            <field name="company_name" readonly="1"/>
                            <field name="company_bin" readonly="1"/>
                            <field name="company_address" readonly="1"/>
                            <field name="company_contact" readonly="1"/>
                        </group>
                        <group string="Invoice Information">
                            <field name="move_id"/>
                            <field name="invoice_number" readonly="1"/>
                            <field name="invoice_date"/>
                            <field name="delivery_date"/>
                            <field name="time_of_supply"/>
                            <field name="form_type"/>
                        </group>
                    </group>
                    <group string="Customer Information">
                        <group>
                            <field name="partner_id"/>
                            <field name="customer_name" readonly="1"/>
                            <field name="customer_bin"/>
                        </group>
                        <group>
                            <field name="customer_address" readonly="1"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Invoice Lines">
                            <field name="line_ids">
                                <tree editable="bottom">
                                    <field name="line_number"/>
                                    <field name="product_id"/>
                                    <field name="description"/>
                                    <field name="hs_code"/>
                                    <field name="quantity"/>
                                    <field name="uom_id"/>
                                    <field name="unit_price"/>
                                    <field name="taxable_value"/>
                                    <field name="vat_rate"/>
                                    <field name="vat_amount"/>
                                    <field name="sd_amount"/>
                                    <field name="total_amount"/>
                                </tree>
                            </field>
                            <group class="oe_subtotal_footer oe_right">
                                <field name="total_taxable_value" widget="monetary"/>
                                <field name="total_vat_amount" widget="monetary"/>
                                <field name="total_sd_amount" widget="monetary"/>
                                <div class="oe_line"/>
                                <field name="total_amount" widget="monetary" class="oe_subtotal_footer_separator"/>
                            </group>
                            <div class="oe_clear"/>
                            <field name="amount_in_words" class="oe_inline"/>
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

    <!-- Mushak 6.3 Search View -->
    <record id="view_mushak_6_3_search" model="ir.ui.view">
        <field name="name">mushak.form.6.3.search</field>
        <field name="model">mushak.form.6.3</field>
        <field name="arch" type="xml">
            <search>
                <field name="form_number"/>
                <field name="invoice_number"/>
                <field name="partner_id"/>
                <field name="customer_bin"/>
                <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                <filter name="confirmed" string="Confirmed" domain="[('state', '=', 'confirmed')]"/>
                <filter name="printed" string="Printed" domain="[('state', '=', 'printed')]"/>
                <separator/>
                <filter name="this_month" string="This Month" 
                        domain="[('invoice_date', '>=', (context_today()).strftime('%%Y-%%m-01'))]"/>
                <group expand="0" string="Group By">
                    <filter name="group_by_partner" string="Customer" context="{'group_by': 'partner_id'}"/>
                    <filter name="group_by_date" string="Invoice Date" context="{'group_by': 'invoice_date:month'}"/>
                </group>
            </search>
        </field>
    </record>

    <!-- Mushak 6.3 Action -->
    <record id="action_mushak_6_3" model="ir.actions.act_window">
        <field name="name">Mushak 6.3 (Tax Invoice)</field>
        <field name="res_model">mushak.form.6.3</field>
        <field name="view_mode">tree,form</field>
        <field name="search_view_id" ref="view_mushak_6_3_search"/>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                No Tax Invoices found
            </p>
            <p>
                Generate Mushak 6.3 from sales invoices to create statutory tax invoices.
            </p>
        </field>
    </record>
</odoo>
```

### 7.6 mushak_form_9_1_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Mushak 9.1 Tree View -->
    <record id="view_mushak_9_1_tree" model="ir.ui.view">
        <field name="name">mushak.form.9.1.tree</field>
        <field name="model">mushak.form.9.1</field>
        <field name="arch" type="xml">
            <tree decoration-info="state=='draft'" 
                  decoration-success="state=='submitted'">
                <field name="name"/>
                <field name="year"/>
                <field name="month"/>
                <field name="date_from"/>
                <field name="date_to"/>
                <field name="output_vat_standard" sum="Output VAT"/>
                <field name="total_input_vat" sum="Input VAT"/>
                <field name="final_vat_payable" sum="Net VAT"/>
                <field name="transaction_count"/>
                <field name="state" widget="badge"
                       decoration-info="state=='draft'"
                       decoration-warning="state=='calculated'"
                       decoration-success="state=='submitted'"/>
            </tree>
        </field>
    </record>

    <!-- Mushak 9.1 Form View -->
    <record id="view_mushak_9_1_form" model="ir.ui.view">
        <field name="name">mushak.form.9.1.form</field>
        <field name="model">mushak.form.9.1</field>
        <field name="arch" type="xml">
            <form string="Mushak 9.1 - VAT Return">
                <header>
                    <button name="action_calculate" string="Calculate" type="object" 
                            class="oe_highlight" states="draft"/>
                    <button name="action_confirm" string="Confirm" type="object" 
                            class="oe_highlight" states="calculated"/>
                    <button name="action_submit_nbr" string="Submit to NBR" type="object" 
                            class="oe_highlight" states="confirmed"/>
                    <button name="action_print" string="Print" type="object" 
                            states="confirmed,submitted,approved"/>
                    <field name="state" widget="statusbar"/>
                </header>
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="name" readonly="1"/>
                        </h1>
                    </div>
                    <group>
                        <group>
                            <field name="month"/>
                            <field name="year"/>
                            <field name="date_from" readonly="1"/>
                            <field name="date_to" readonly="1"/>
                        </group>
                        <group>
                            <field name="company_id" groups="base.group_multi_company"/>
                            <field name="company_bin" readonly="1"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Part 1: Sales (Output VAT)">
                            <group string="A. Net Supply Value">
                                <field name="zero_rated_supplies"/>
                                <field name="exempted_supplies"/>
                                <field name="standard_rated_supplies"/>
                            </group>
                            <group string="B. Export">
                                <field name="export_value"/>
                            </group>
                            <group string="C. Total Output VAT">
                                <field name="output_vat_zero"/>
                                <field name="output_vat_standard"/>
                            </group>
                        </page>
                        <page string="Part 2: Purchase (Input VAT)">
                            <group string="A. Zero/Exempted Purchases">
                                <field name="zero_rated_purchases"/>
                                <field name="exempted_purchases"/>
                            </group>
                            <group string="B. Standard Rated Purchases">
                                <field name="standard_rated_purchases_local"/>
                                <field name="standard_rated_purchases_import"/>
                            </group>
                            <group string="C. Total Input VAT">
                                <field name="input_vat_local"/>
                                <field name="input_vat_import"/>
                                <field name="total_input_vat"/>
                            </group>
                        </page>
                        <page string="Part 3-5: VAT Calculation">
                            <group>
                                <field name="net_vat_payable"/>
                                <field name="vat_carried_forward"/>
                            </group>
                            <group string="Part 4: Adjustments">
                                <field name="vat_adjusted_addition"/>
                                <field name="vat_adjusted_reduction"/>
                            </group>
                            <group class="oe_subtotal_footer">
                                <field name="final_vat_payable" class="oe_subtotal_footer_separator"/>
                            </group>
                        </page>
                        <page string="Transactions">
                            <field name="vat_transaction_ids" readonly="1">
                                <tree>
                                    <field name="transaction_date"/>
                                    <field name="move_name"/>
                                    <field name="partner_id"/>
                                    <field name="transaction_type"/>
                                    <field name="taxable_value"/>
                                    <field name="vat_amount"/>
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

    <!-- Mushak 9.1 Search View -->
    <record id="view_mushak_9_1_search" model="ir.ui.view">
        <field name="name">mushak.form.9.1.search</field>
        <field name="model">mushak.form.9.1</field>
        <field name="arch" type="xml">
            <search>
                <field name="name"/>
                <field name="year"/>
                <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                <filter name="calculated" string="Calculated" domain="[('state', '=', 'calculated')]"/>
                <filter name="submitted" string="Submitted" domain="[('state', '=', 'submitted')]"/>
                <separator/>
                <filter name="this_year" string="This Year" 
                        domain="[('year', '=', context_today().year)]"/>
                <group expand="0" string="Group By">
                    <filter name="group_by_year" string="Year" context="{'group_by': 'year'}"/>
                    <filter name="group_by_month" string="Month" context="{'group_by': 'month'}"/>
                    <filter name="group_by_state" string="Status" context="{'group_by': 'state'}"/>
                </group>
            </search>
        </field>
    </record>

    <!-- Mushak 9.1 Action -->
    <record id="action_mushak_9_1" model="ir.actions.act_window">
        <field name="name">Mushak 9.1 (VAT Return)</field>
        <field name="res_model">mushak.form.9.1</field>
        <field name="view_mode">tree,form</field>
        <field name="search_view_id" ref="view_mushak_9_1_search"/>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                No VAT Returns found
            </p>
            <p>
                Create monthly VAT returns (Mushak 9.1) to report to NBR.
            </p>
        </field>
    </record>
</odoo>
```

### 7.7 vat_challan_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- VAT Challan Tree View -->
    <record id="view_vat_challan_tree" model="ir.ui.view">
        <field name="name">vat.challan.tree</field>
        <field name="model">vat.challan</field>
        <field name="arch" type="xml">
            <tree decoration-info="state=='draft'" 
                  decoration-success="state=='verified'">
                <field name="name"/>
                <field name="challan_date"/>
                <field name="challan_type"/>
                <field name="bank_name"/>
                <field name="amount" sum="Total"/>
                <field name="payment_mode"/>
                <field name="state" widget="badge"/>
            </tree>
        </field>
    </record>

    <!-- VAT Challan Form View -->
    <record id="view_vat_challan_form" model="ir.ui.view">
        <field name="name">vat.challan.form</field>
        <field name="model">vat.challan</field>
        <field name="arch" type="xml">
            <form string="VAT Challan">
                <header>
                    <button name="action_confirm" string="Confirm" type="object" 
                            class="oe_highlight" states="draft"/>
                    <button name="action_submit_bank" string="Submit to Bank" type="object" 
                            class="oe_highlight" states="confirmed"/>
                    <button name="action_mark_paid" string="Mark Paid" type="object" 
                            class="oe_highlight" states="submitted"/>
                    <button name="action_verify" string="Verify" type="object" 
                            class="oe_highlight" states="paid"/>
                    <field name="state" widget="statusbar"/>
                </header>
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="name" readonly="1"/>
                        </h1>
                    </div>
                    <group>
                        <group>
                            <field name="challan_date"/>
                            <field name="challan_type"/>
                            <field name="period_from"/>
                            <field name="period_to"/>
                        </group>
                        <group>
                            <field name="bank_name"/>
                            <field name="bank_branch"/>
                            <field name="account_code"/>
                            <field name="mushak_9_1_id"/>
                        </group>
                    </group>
                    <group string="Payment Details">
                        <group>
                            <field name="amount"/>
                            <field name="amount_in_words" readonly="1"/>
                        </group>
                        <group>
                            <field name="payment_mode"/>
                            <field name="cheque_number" 
                                   attrs="{'invisible': [('payment_mode', 'in', ['cash', 'online'])], 
                                           'required': [('payment_mode', 'in', ['cheque', 'draft'])]}"/>
                            <field name="cheque_date" 
                                   attrs="{'invisible': [('payment_mode', 'in', ['cash', 'online'])], 
                                           'required': [('payment_mode', 'in', ['cheque', 'draft'])]}"/>
                        </group>
                    </group>
                    <group string="Related Invoices">
                        <field name="move_ids" widget="many2many_tags"/>
                    </group>
                    <group string="Challan Attachment">
                        <field name="challan_attachment" widget="binary" filename="challan_filename"/>
                        <field name="challan_filename" invisible="1"/>
                    </group>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- VAT Challan Action -->
    <record id="action_vat_challan" model="ir.actions.act_window">
        <field name="name">VAT Challans</field>
        <field name="res_model">vat.challan</field>
        <field name="view_mode">tree,form</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                No VAT challans found
            </p>
            <p>
                Create VAT challans for depositing VAT to Bangladesh Bank.
            </p>
        </field>
    </record>
</odoo>
```

### 7.8 ait_transaction_views.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- AIT Transaction Tree View -->
    <record id="view_ait_transaction_tree" model="ir.ui.view">
        <field name="name">ait.transaction.tree</field>
        <field name="model">ait.transaction</field>
        <field name="arch" type="xml">
            <tree decoration-info="state=='draft'" 
                  decoration-success="state=='certificate_issued'">
                <field name="name"/>
                <field name="transaction_date"/>
                <field name="partner_id"/>
                <field name="transaction_type"/>
                <field name="base_amount" sum="Total Base"/>
                <field name="ait_rate"/>
                <field name="ait_amount" sum="Total AIT"/>
                <field name="state" widget="badge"/>
            </tree>
        </field>
    </record>

    <!-- AIT Transaction Form View -->
    <record id="view_ait_transaction_form" model="ir.ui.view">
        <field name="name">ait.transaction.form</field>
        <field name="model">ait.transaction</field>
        <field name="arch" type="xml">
            <form string="AIT Transaction">
                <header>
                    <button name="action_create_challan" string="Create Challan" type="object" 
                            class="oe_highlight" states="posted"/>
                    <button name="action_issue_certificate" string="Issue Certificate" type="object" 
                            class="oe_highlight" states="deposited"/>
                    <field name="state" widget="statusbar"/>
                </header>
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="name" readonly="1"/>
                        </h1>
                    </div>
                    <group>
                        <group>
                            <field name="transaction_date"/>
                            <field name="transaction_type"/>
                            <field name="partner_id"/>
                            <field name="partner_tin"/>
                        </group>
                        <group>
                            <field name="move_id"/>
                            <field name="ait_challan_id"/>
                            <field name="certificate_number"/>
                            <field name="certificate_date"/>
                        </group>
                    </group>
                    <group string="AIT Details">
                        <group>
                            <field name="base_amount"/>
                            <field name="ait_rate"/>
                        </group>
                        <group>
                            <field name="ait_amount"/>
                        </group>
                    </group>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- AIT Transaction Action -->
    <record id="action_ait_transaction" model="ir.actions.act_window">
        <field name="name">AIT Transactions</field>
        <field name="res_model">ait.transaction</field>
        <field name="view_mode">tree,form</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                No AIT transactions found
            </p>
            <p>
                AIT transactions are automatically created when purchase invoices are posted.
            </p>
        </field>
    </record>
</odoo>
```

### 7.9 vat_menus.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Main VAT Menu -->
    <menuitem id="menu_vat_root" 
              name="Bangladesh VAT/AIT" 
              parent="account.menu_finance"
              sequence="50"
              groups="account.group_account_manager,account.group_account_invoice"/>

    <!-- VAT Transactions Menu -->
    <menuitem id="menu_vat_transactions" 
              name="VAT Transactions" 
              parent="menu_vat_root"
              action="action_vat_transaction"
              sequence="10"/>

    <!-- Mushak Forms Menu -->
    <menuitem id="menu_mushak_forms" 
              name="Mushak Forms" 
              parent="menu_vat_root"
              sequence="20"/>

    <menuitem id="menu_mushak_6_3" 
              name="Mushak 6.3 (Tax Invoice)" 
              parent="menu_mushak_forms"
              action="action_mushak_6_3"
              sequence="10"/>

    <menuitem id="menu_mushak_9_1" 
              name="Mushak 9.1 (VAT Return)" 
              parent="menu_mushak_forms"
              action="action_mushak_9_1"
              sequence="20"/>

    <menuitem id="menu_mushak_6_2_1" 
              name="Mushak 6.2.1 (Purchase Register)" 
              parent="menu_mushak_forms"
              action="action_mushak_6_2_1"
              sequence="30"/>

    <!-- Challan Menu -->
    <menuitem id="menu_vat_challans" 
              name="Challans" 
              parent="menu_vat_root"
              sequence="30"/>

    <menuitem id="menu_vat_challan" 
              name="VAT Challans" 
              parent="menu_vat_challans"
              action="action_vat_challan"
              sequence="10"/>

    <menuitem id="menu_ait_challan" 
              name="AIT Challans" 
              parent="menu_vat_challans"
              action="action_ait_challan"
              sequence="20"/>

    <!-- AIT Menu -->
    <menuitem id="menu_ait_transactions" 
              name="AIT Transactions" 
              parent="menu_vat_root"
              action="action_ait_transaction"
              sequence="40"/>

    <!-- Reports Menu -->
    <menuitem id="menu_vat_reports" 
              name="VAT Reports" 
              parent="menu_vat_root"
              sequence="50"/>

    <!-- Configuration Menu -->
    <menuitem id="menu_vat_config" 
              name="Configuration" 
              parent="menu_vat_root"
              sequence="100"/>
</odoo>
```



---

## 8. QWEB REPORT TEMPLATES

### 8.1 report_mushak_6_3.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Mushak 6.3 Paper Format -->
    <record id="paperformat_mushak_6_3" model="report.paperformat">
        <field name="name">Mushak 6.3 Format</field>
        <field name="default" eval="False"/>
        <field name="format">A4</field>
        <field name="page_height">0</field>
        <field name="page_width">0</field>
        <field name="orientation">Portrait</field>
        <field name="margin_top">15</field>
        <field name="margin_bottom">15</field>
        <field name="margin_left">15</field>
        <field name="margin_right">15</field>
        <field name="header_line" eval="False"/>
        <field name="header_spacing">10</field>
        <field name="dpi">90</field>
    </record>

    <!-- Mushak 6.3 Report Action -->
    <record id="action_report_mushak_6_3" model="ir.actions.report">
        <field name="name">Mushak 6.3 (Tax Invoice)</field>
        <field name="model">mushak.form.6.3</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">smart_distribution_vat_ait.report_mushak_6_3_template</field>
        <field name="report_file">smart_distribution_vat_ait.report_mushak_6_3_template</field>
        <field name="print_report_name">'Mushak_6.3_%s' % object.form_number</field>
        <field name="paperformat_id" ref="paperformat_mushak_6_3"/>
        <field name="binding_model_id" ref="model_mushak_form_6_3"/>
        <field name="binding_type">report</field>
    </record>

    <!-- Mushak 6.3 QWeb Template -->
    <template id="report_mushak_6_3_template">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="o">
                <t t-call="web.external_layout">
                    <div class="page">
                        <!-- Header -->
                        <div class="text-center mb-4">
                            <h4 style="margin-bottom: 5px;">GOVERNMENT OF THE PEOPLE'S REPUBLIC OF BANGLADESH</h4>
                            <h5 style="margin-bottom: 5px;">NATIONAL BOARD OF REVENUE (NBR)</h5>
                            <h3 style="margin-bottom: 5px; border: 2px solid black; display: inline-block; padding: 5px 20px;">
                                TAX INVOICE
                            </h3>
                            <h5>[MUSHAK 6.3]</h5>
                        </div>

                        <!-- Seller Information -->
                        <div class="row mb-3" style="border: 1px solid black; padding: 10px;">
                            <div class="col-12">
                                <table class="table table-borderless table-sm">
                                    <tr>
                                        <td style="width: 25%;"><strong>BIN of Seller:</strong></td>
                                        <td style="width: 25%;"><span t-field="o.company_bin"/></td>
                                        <td style="width: 25%;"><strong>Tax Invoice No:</strong></td>
                                        <td style="width: 25%;"><span t-field="o.form_number"/></td>
                                    </tr>
                                    <tr>
                                        <td><strong>Name of Seller:</strong></td>
                                        <td colspan="3"><span t-field="o.company_name"/></td>
                                    </tr>
                                    <tr>
                                        <td><strong>Address:</strong></td>
                                        <td colspan="3"><span t-field="o.company_address"/></td>
                                    </tr>
                                    <tr>
                                        <td><strong>Contact:</strong></td>
                                        <td><span t-field="o.company_contact"/></td>
                                        <td><strong>Invoice Date:</strong></td>
                                        <td><span t-field="o.invoice_date"/></td>
                                    </tr>
                                </table>
                            </div>
                        </div>

                        <!-- Customer Information -->
                        <div class="row mb-3" style="border: 1px solid black; padding: 10px;">
                            <div class="col-12">
                                <table class="table table-borderless table-sm">
                                    <tr>
                                        <td style="width: 25%;"><strong>Customer Name:</strong></td>
                                        <td colspan="3"><span t-field="o.customer_name"/></td>
                                    </tr>
                                    <tr>
                                        <td><strong>Customer BIN:</strong></td>
                                        <td><span t-field="o.customer_bin"/></td>
                                        <td><strong>Time of Supply:</strong></td>
                                        <td><span t-field="o.time_of_supply"/></td>
                                    </tr>
                                    <tr>
                                        <td><strong>Address:</strong></td>
                                        <td colspan="3"><span t-field="o.customer_address"/></td>
                                    </tr>
                                </table>
                            </div>
                        </div>

                        <!-- Line Items -->
                        <table class="table table-bordered table-sm">
                            <thead style="background-color: #f0f0f0;">
                                <tr>
                                    <th style="width: 5%; text-align: center;">S/L</th>
                                    <th style="width: 30%;">Description of Goods/Services</th>
                                    <th style="width: 8%; text-align: center;">HS Code</th>
                                    <th style="width: 8%; text-align: center;">Unit</th>
                                    <th style="width: 8%; text-align: center;">Qty</th>
                                    <th style="width: 12%; text-align: right;">Unit Price</th>
                                    <th style="width: 12%; text-align: right;">Taxable Value</th>
                                    <th style="width: 8%; text-align: right;">VAT Rate</th>
                                    <th style="width: 9%; text-align: right;">VAT Amount</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr t-foreach="o.line_ids" t-as="line">
                                    <td style="text-align: center;"><span t-field="line.line_number"/></td>
                                    <td><span t-field="line.description"/></td>
                                    <td style="text-align: center;"><span t-field="line.hs_code"/></td>
                                    <td style="text-align: center;"><span t-field="line.uom_id.name"/></td>
                                    <td style="text-align: center;"><span t-field="line.quantity"/></td>
                                    <td style="text-align: right;"><span t-field="line.unit_price" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                    <td style="text-align: right;"><span t-field="line.taxable_value" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                    <td style="text-align: right;"><span t-field="line.vat_rate"/>%</td>
                                    <td style="text-align: right;"><span t-field="line.vat_amount" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                </tr>
                            </tbody>
                            <tfoot>
                                <tr style="font-weight: bold; background-color: #f8f8f8;">
                                    <td colspan="6" style="text-align: right;">TOTAL</td>
                                    <td style="text-align: right;"><span t-field="o.total_taxable_value" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                    <td></td>
                                    <td style="text-align: right;"><span t-field="o.total_vat_amount" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                </tr>
                                <tr style="font-weight: bold; background-color: #f0f0f0;">
                                    <td colspan="8" style="text-align: right;">TOTAL AMOUNT (INCLUDING VAT)</td>
                                    <td style="text-align: right;"><span t-field="o.total_amount" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                </tr>
                            </tfoot>
                        </table>

                        <!-- Amount in Words -->
                        <div class="row mt-3">
                            <div class="col-12">
                                <p><strong>In Words:</strong> <span t-field="o.amount_in_words"/></p>
                            </div>
                        </div>

                        <!-- Footer -->
                        <div class="row mt-5" style="margin-top: 50px;">
                            <div class="col-6">
                                <p>_____________________________</p>
                                <p>Authorized Signature</p>
                                <p><span t-field="o.company_id.vat_authorized_person"/></p>
                                <p><span t-field="o.company_id.vat_authorized_designation"/></p>
                            </div>
                            <div class="col-6 text-right">
                                <p>Date: <span t-field="o.invoice_date"/></p>
                                <p>Form Type: <span t-field="o.form_type"/></p>
                            </div>
                        </div>

                        <!-- Footer Note -->
                        <div class="text-center mt-4" style="font-size: 10px; border-top: 1px solid #ccc; padding-top: 10px;">
                            <p>This is a computer-generated Tax Invoice and requires no signature.</p>
                            <p>Generated by Smart Distribution ERP System</p>
                        </div>
                    </div>
                </t>
            </t>
        </t>
    </template>
</odoo>
```

### 8.2 report_mushak_9_1.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Mushak 9.1 Paper Format -->
    <record id="paperformat_mushak_9_1" model="report.paperformat">
        <field name="name">Mushak 9.1 Format</field>
        <field name="default" eval="False"/>
        <field name="format">A4</field>
        <field name="orientation">Portrait</field>
        <field name="margin_top">10</field>
        <field name="margin_bottom">10</field>
        <field name="margin_left">10</field>
        <field name="margin_right">10</field>
        <field name="header_line" eval="False"/>
        <field name="header_spacing">5</field>
        <field name="dpi">90</field>
    </record>

    <!-- Mushak 9.1 Report Action -->
    <record id="action_report_mushak_9_1" model="ir.actions.report">
        <field name="name">Mushak 9.1 (VAT Return)</field>
        <field name="model">mushak.form.9.1</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">smart_distribution_vat_ait.report_mushak_9_1_template</field>
        <field name="report_file">smart_distribution_vat_ait.report_mushak_9_1_template</field>
        <field name="print_report_name">'Mushak_9.1_%s_%s' % (object.month, object.year)</field>
        <field name="paperformat_id" ref="paperformat_mushak_9_1"/>
        <field name="binding_model_id" ref="model_mushak_form_9_1"/>
        <field name="binding_type">report</field>
    </record>

    <!-- Mushak 9.1 QWeb Template -->
    <template id="report_mushak_9_1_template">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="o">
                <t t-call="web.external_layout">
                    <div class="page" style="font-size: 11px;">
                        <!-- Header -->
                        <div class="text-center mb-3">
                            <h5 style="margin-bottom: 5px;">GOVERNMENT OF THE PEOPLE'S REPUBLIC OF BANGLADESH</h5>
                            <h5 style="margin-bottom: 5px;">NATIONAL BOARD OF REVENUE (NBR)</h5>
                            <h4 style="margin-bottom: 5px; border: 2px solid black; display: inline-block; padding: 5px 20px;">
                                VALUE ADDED TAX RETURN
                            </h4>
                            <h5>[MUSHAK 9.1]</h5>
                        </div>

                        <!-- Basic Information -->
                        <table class="table table-bordered table-sm">
                            <tr>
                                <td style="width: 50%;"><strong>1. BIN:</strong> <span t-field="o.company_bin"/></td>
                                <td style="width: 50%;"><strong>2. Tax Period:</strong> <span t-field="o.month"/>/<span t-field="o.year"/></td>
                            </tr>
                            <tr>
                                <td colspan="2"><strong>3. Name of Taxpayer:</strong> <span t-field="o.company_id.name"/></td>
                            </tr>
                            <tr>
                                <td colspan="2"><strong>4. Address:</strong> <span t-field="o.company_id.street"/>, <span t-field="o.company_id.city"/></td>
                            </tr>
                        </table>

                        <!-- Part 1: Supplies/Sales -->
                        <h6 class="mt-3" style="background-color: #e9ecef; padding: 5px;">PART 1: SUPPLIES/SALES (OUTPUT TAX)</h6>
                        <table class="table table-bordered table-sm">
                            <thead style="background-color: #f8f9fa;">
                                <tr>
                                    <th>Nature of Supply</th>
                                    <th style="text-align: right;">Value (Excluding VAT)</th>
                                    <th style="text-align: right;">SD Amount</th>
                                    <th style="text-align: right;">VAT Amount</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td colspan="4"><strong>Table 1: Net Supplier Value</strong></td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">(1) Zero Rated Supplies</td>
                                    <td style="text-align: right;"><span t-field="o.zero_rated_supplies"/></td>
                                    <td style="text-align: right;">-</td>
                                    <td style="text-align: right;">0.00</td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">(2) Exempted Supplies</td>
                                    <td style="text-align: right;"><span t-field="o.exempted_supplies"/></td>
                                    <td style="text-align: right;">-</td>
                                    <td style="text-align: right;">0.00</td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">(3) Standard Rated Supplies</td>
                                    <td style="text-align: right;"><span t-field="o.standard_rated_supplies"/></td>
                                    <td style="text-align: right;">-</td>
                                    <td style="text-align: right;"><span t-field="o.output_vat_standard"/></td>
                                </tr>
                                <tr>
                                    <td colspan="4"><strong>Table 2: Export</strong></td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">Export Value</td>
                                    <td style="text-align: right;"><span t-field="o.export_value"/></td>
                                    <td style="text-align: right;">-</td>
                                    <td style="text-align: right;">0.00</td>
                                </tr>
                            </tbody>
                            <tfoot style="background-color: #f8f9fa; font-weight: bold;">
                                <tr>
                                    <td>Table 3: Total Output Tax Payable</td>
                                    <td colspan="2"></td>
                                    <td style="text-align: right;"><span t-field="o.output_vat_standard"/></td>
                                </tr>
                            </tfoot>
                        </table>

                        <!-- Part 2: Purchase/Input VAT -->
                        <h6 class="mt-3" style="background-color: #e9ecef; padding: 5px;">PART 2: PURCHASE/INPUT TAX</h6>
                        <table class="table table-bordered table-sm">
                            <thead style="background-color: #f8f9fa;">
                                <tr>
                                    <th>Nature of Purchase</th>
                                    <th style="text-align: right;">Value</th>
                                    <th style="text-align: right;">VAT Amount</th>
                                    <th style="text-align: right;">Notes</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td colspan="4"><strong>Table 4: Zero Rated/Exempted Purchases</strong></td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">Zero Rated Purchases</td>
                                    <td style="text-align: right;"><span t-field="o.zero_rated_purchases"/></td>
                                    <td style="text-align: right;">-</td>
                                    <td></td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">Exempted Purchases</td>
                                    <td style="text-align: right;"><span t-field="o.exempted_purchases"/></td>
                                    <td style="text-align: right;">-</td>
                                    <td></td>
                                </tr>
                                <tr>
                                    <td colspan="4"><strong>Table 5: Standard Rated Purchases</strong></td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">Local Purchases</td>
                                    <td style="text-align: right;"><span t-field="o.standard_rated_purchases_local"/></td>
                                    <td style="text-align: right;"><span t-field="o.input_vat_local"/></td>
                                    <td>Input VAT Credit</td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 20px;">Import</td>
                                    <td style="text-align: right;"><span t-field="o.standard_rated_purchases_import"/></td>
                                    <td style="text-align: right;"><span t-field="o.input_vat_import"/></td>
                                    <td>Fixed Asset</td>
                                </tr>
                            </tbody>
                            <tfoot style="background-color: #f8f9fa; font-weight: bold;">
                                <tr>
                                    <td>Table 6: Total Input Tax Credit</td>
                                    <td></td>
                                    <td style="text-align: right;"><span t-field="o.total_input_vat"/></td>
                                    <td></td>
                                </tr>
                            </tfoot>
                        </table>

                        <!-- Part 3-5: Net VAT Calculation -->
                        <h6 class="mt-3" style="background-color: #e9ecef; padding: 5px;">PART 3-5: NET VAT CALCULATION</h6>
                        <table class="table table-bordered table-sm">
                            <tbody>
                                <tr>
                                    <td style="width: 70%;"><strong>Net VAT Payable (Output - Input)</strong></td>
                                    <td style="text-align: right; font-weight: bold;"><span t-field="o.net_vat_payable"/></td>
                                </tr>
                                <tr>
                                    <td>VAT Adjusted (Addition)</td>
                                    <td style="text-align: right;"><span t-field="o.vat_adjusted_addition"/></td>
                                </tr>
                                <tr>
                                    <td>VAT Adjusted (Reduction)</td>
                                    <td style="text-align: right;"><span t-field="o.vat_adjusted_reduction"/></td>
                                </tr>
                                <tr>
                                    <td>VAT Carried Forward</td>
                                    <td style="text-align: right;"><span t-field="o.vat_carried_forward"/></td>
                                </tr>
                                <tr style="background-color: #d4edda; font-weight: bold; font-size: 14px;">
                                    <td>FINAL VAT PAYABLE</td>
                                    <td style="text-align: right;"><span t-field="o.final_vat_payable"/></td>
                                </tr>
                            </tbody>
                        </table>

                        <!-- Declaration -->
                        <div class="mt-4">
                            <h6>DECLARATION</h6>
                            <p style="font-size: 10px;">
                                I hereby declare that the information furnished in this return is true and correct to the best of my knowledge and belief.
                            </p>
                            <div class="row mt-4">
                                <div class="col-6">
                                    <p>Date: ___________________</p>
                                </div>
                                <div class="col-6 text-right">
                                    <p>_____________________________</p>
                                    <p>Authorized Signature &amp; Seal</p>
                                </div>
                            </div>
                        </div>

                        <!-- Footer -->
                        <div class="text-center mt-3" style="font-size: 9px; border-top: 1px solid #ccc; padding-top: 10px;">
                            <p>This is a computer-generated VAT Return and requires authorized signature for submission.</p>
                            <p>Generated by Smart Distribution ERP System | <span t-esc="context_timestamp(datetime.datetime.now()).strftime('%Y-%m-%d %H:%M')"/></p>
                        </div>
                    </div>
                </t>
            </t>
        </t>
    </template>
</odoo>
```

### 8.3 report_mushak_6_2_1.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Mushak 6.2.1 Report Action -->
    <record id="action_report_mushak_6_2_1" model="ir.actions.report">
        <field name="name">Mushak 6.2.1 (Purchase Register)</field>
        <field name="model">mushak.form.6.2.1</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">smart_distribution_vat_ait.report_mushak_6_2_1_template</field>
        <field name="report_file">smart_distribution_vat_ait.report_mushak_6_2_1_template</field>
        <field name="print_report_name">'Mushak_6.2.1_%s' % object.name</field>
        <field name="paperformat_id" ref="base.paperformat_euro"/>
        <field name="binding_model_id" ref="model_mushak_form_6_2_1"/>
        <field name="binding_type">report</field>
    </record>

    <!-- Mushak 6.2.1 QWeb Template -->
    <template id="report_mushak_6_2_1_template">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="o">
                <t t-call="web.external_layout">
                    <div class="page">
                        <!-- Header -->
                        <div class="text-center mb-3">
                            <h5>GOVERNMENT OF THE PEOPLE'S REPUBLIC OF BANGLADESH</h5>
                            <h5>NATIONAL BOARD OF REVENUE (NBR)</h5>
                            <h4 style="border: 2px solid black; display: inline-block; padding: 5px 20px;">
                                PURCHASE REGISTER
                            </h4>
                            <h5>[MUSHAK 6.2.1]</h5>
                        </div>

                        <!-- Company Information -->
                        <div class="row mb-3" style="border: 1px solid black; padding: 10px;">
                            <div class="col-12">
                                <table class="table table-borderless table-sm">
                                    <tr>
                                        <td style="width: 20%;"><strong>BIN:</strong></td>
                                        <td style="width: 30%;"><span t-field="o.company_bin"/></td>
                                        <td style="width: 20%;"><strong>Period:</strong></td>
                                        <td style="width: 30%;"><span t-field="o.date_from"/> to <span t-field="o.date_to"/></td>
                                    </tr>
                                    <tr>
                                        <td><strong>Name:</strong></td>
                                        <td colspan="3"><span t-field="o.company_id.name"/></td>
                                    </tr>
                                </table>
                            </div>
                        </div>

                        <!-- Register Lines -->
                        <table class="table table-bordered table-sm">
                            <thead style="background-color: #f0f0f0;">
                                <tr>
                                    <th style="text-align: center; width: 5%;">S/L</th>
                                    <th style="width: 10%;">Date</th>
                                    <th style="width: 25%;">Supplier Name</th>
                                    <th style="width: 15%;">Supplier BIN</th>
                                    <th style="width: 15%;">Invoice Number</th>
                                    <th style="text-align: right; width: 15%;">Purchase Value</th>
                                    <th style="text-align: right; width: 15%;">VAT Amount</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr t-foreach="o.line_ids" t-as="line">
                                    <td style="text-align: center;"><span t-field="line.serial_number"/></td>
                                    <td><span t-field="line.invoice_date"/></td>
                                    <td><span t-field="line.supplier_id.name"/></td>
                                    <td><span t-field="line.supplier_bin"/></td>
                                    <td><span t-field="line.invoice_number"/></td>
                                    <td style="text-align: right;"><span t-field="line.purchase_value" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                    <td style="text-align: right;"><span t-field="line.vat_amount" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                </tr>
                            </tbody>
                            <tfoot style="background-color: #f8f8f8; font-weight: bold;">
                                <tr>
                                    <td colspan="5" style="text-align: right;">TOTAL</td>
                                    <td style="text-align: right;"><span t-field="o.total_purchase_value" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                    <td style="text-align: right;"><span t-field="o.total_vat_amount" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/></td>
                                </tr>
                            </tfoot>
                        </table>

                        <!-- Summary -->
                        <div class="row mt-4">
                            <div class="col-12">
                                <table class="table table-bordered table-sm" style="width: 50%;">
                                    <tr>
                                        <td>Total Number of Entries:</td>
                                        <td style="text-align: right;"><span t-field="o.line_count"/></td>
                                    </tr>
                                </table>
                            </div>
                        </div>

                        <!-- Footer -->
                        <div class="row mt-5">
                            <div class="col-6">
                                <p>_____________________________</p>
                                <p>Prepared By</p>
                            </div>
                            <div class="col-6 text-right">
                                <p>_____________________________</p>
                                <p>Authorized Signature</p>
                            </div>
                        </div>
                    </div>
                </t>
            </t>
        </t>
    </template>
</odoo>
```

### 8.4 report_vat_challan.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- VAT Challan Report Action -->
    <record id="action_report_vat_challan" model="ir.actions.report">
        <field name="name">VAT Challan</field>
        <field name="model">vat.challan</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">smart_distribution_vat_ait.report_vat_challan_template</field>
        <field name="report_file">smart_distribution_vat_ait.report_vat_challan_template</field>
        <field name="print_report_name">'VAT_Challan_%s' % object.name</field>
        <field name="binding_model_id" ref="model_vat_challan"/>
        <field name="binding_type">report</field>
    </record>

    <!-- VAT Challan QWeb Template -->
    <template id="report_vat_challan_template">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="o">
                <div class="page" style="font-family: 'Times New Roman', serif;">
                    <!-- Treasury Challan Header -->
                    <div class="text-center mb-3">
                        <h6>GOVERNMENT OF THE PEOPLE'S REPUBLIC OF BANGLADESH</h6>
                        <h5 style="border-bottom: 2px solid black; padding-bottom: 10px;">
                            TREASURY CHALLAN
                        </h5>
                    </div>

                    <div class="row mb-2">
                        <div class="col-6"><strong>Challan No:</strong> <span t-field="o.name"/></div>
                        <div class="col-6 text-right"><strong>Date:</strong> <span t-field="o.challan_date"/></div>
                    </div>

                    <table class="table table-bordered">
                        <tr>
                            <td style="width: 30%;"><strong>To be filled by the Depositor</strong></td>
                            <td style="width: 70%;"></td>
                        </tr>
                        <tr>
                            <td>Name of the Deposit Office/Unit:</td>
                            <td><span t-field="o.company_id.name"/></td>
                        </tr>
                        <tr>
                            <td>Address:</td>
                            <td><span t-field="o.company_id.street"/>, <span t-field="o.company_id.city"/></td>
                        </tr>
                        <tr>
                            <td>Account Code:</td>
                            <td><span t-field="o.account_code"/></td>
                        </tr>
                        <tr>
                            <td>Amount:</td>
                            <td style="font-size: 16px; font-weight: bold;">
                                <span t-field="o.amount" t-options="{'widget': 'monetary', 'display_currency': o.company_currency_id}"/>
                            </td>
                        </tr>
                        <tr>
                            <td>In Words:</td>
                            <td><span t-field="o.amount_in_words"/></td>
                        </tr>
                        <tr>
                            <td colspan="2">
                                <strong>Particulars:</strong> VAT Payment for period <span t-field="o.period_from"/> to <span t-field="o.period_to"/>
                            </td>
                        </tr>
                    </table>

                    <div class="row mt-4">
                        <div class="col-6">
                            <p><strong>Payment Mode:</strong> <span t-field="o.payment_mode"/></p>
                            <p t-if="o.cheque_number"><strong>Cheque/DD No:</strong> <span t-field="o.cheque_number"/></p>
                            <p t-if="o.cheque_date"><strong>Cheque/DD Date:</strong> <span t-field="o.cheque_date"/></p>
                        </div>
                    </div>

                    <div class="row mt-5">
                        <div class="col-6">
                            <p>_____________________________</p>
                            <p>Signature of Depositor</p>
                        </div>
                        <div class="col-6 text-right">
                            <p>_____________________________</p>
                            <p>Date</p>
                        </div>
                    </div>

                    <!-- Bank Section -->
                    <div style="border-top: 2px dashed black; margin-top: 30px; padding-top: 20px;">
                        <p><strong>To be filled by the Bank</strong></p>
                        <table class="table table-bordered">
                            <tr>
                                <td style="width: 30%;">Received Payment:</td>
                                <td>☐ Cash &nbsp;&nbsp; ☐ Cheque &nbsp;&nbsp; ☐ Draft</td>
                            </tr>
                            <tr>
                                <td>Bank Name:</td>
                                <td><span t-field="o.bank_name"/>, <span t-field="o.bank_branch"/></td>
                            </tr>
                            <tr>
                                <td>Date:</td>
                                <td>_____________________</td>
                            </tr>
                        </table>
                        <div class="row mt-4">
                            <div class="col-6"></div>
                            <div class="col-6 text-right">
                                <p>_____________________________</p>
                                <p>Authorized Officer of Bank</p>
                            </div>
                        </div>
                    </div>
                </div>
            </t>
        </t>
    </template>
</odoo>
```

---

## 9. AIT (ADVANCE INCOME TAX) MODULE

### 9.1 AIT Calculation Logic

```python
# AIT Calculation Rules for Bangladesh

class AITCalculator:
    """
    Advance Income Tax (AIT) Calculator for Bangladesh
    
    AIT is deducted at source on various payments as per Income Tax Ordinance 1984
    """
    
    # AIT Rates (Section 49 - Goods, Section 50 - Services)
    RATES = {
        'goods': {
            'with_tin': 5.0,      # Section 49(1)(a)
            'without_tin': 7.5,   # Section 49(1)(b)
        },
        'services': {
            'with_tin': 7.5,      # Section 50
            'without_tin': 10.0,
        },
        'import': {
            'default': 5.0,       # Section 50A
        },
        'contract': {
            'with_tin': 7.5,
            'without_tin': 10.0,
        },
        'rent': {
            'with_tin': 5.0,
            'without_tin': 10.0,
        },
    }
    
    @classmethod
    def calculate_ait(cls, base_amount, transaction_type, has_tin=True):
        """
        Calculate AIT amount
        
        Args:
            base_amount: Amount subject to AIT
            transaction_type: Type of transaction (goods, services, import, etc.)
            has_tin: Whether vendor has valid TIN
            
        Returns:
            dict with ait_amount, ait_rate, transaction_type
        """
        rates = cls.RATES.get(transaction_type, cls.RATES['goods'])
        
        if transaction_type == 'import':
            rate = rates['default']
        else:
            rate_key = 'with_tin' if has_tin else 'without_tin'
            rate = rates.get(rate_key, 5.0)
        
        ait_amount = (base_amount * rate) / 100
        
        return {
            'ait_amount': round(ait_amount, 2),
            'ait_rate': rate,
            'transaction_type': transaction_type,
            'base_amount': base_amount,
            'has_tin': has_tin,
        }
```

### 9.2 AIT Certificate Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <record id="action_report_ait_certificate" model="ir.actions.report">
        <field name="name">AIT Certificate</field>
        <field name="model">ait.challan</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">smart_distribution_vat_ait.report_ait_certificate_template</field>
        <field name="report_file">smart_distribution_vat_ait.report_ait_certificate_template</field>
        <field name="print_report_name">'AIT_Certificate_%s' % object.certificate_number</field>
    </record>

    <template id="report_ait_certificate_template">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="o">
                <div class="page">
                    <div class="text-center mb-4">
                        <h5>GOVERNMENT OF THE PEOPLE'S REPUBLIC OF BANGLADESH</h5>
                        <h5>NATIONAL BOARD OF REVENUE (NBR)</h5>
                        <h4 style="border: 2px solid black; display: inline-block; padding: 10px 30px;">
                            CERTIFICATE OF TAX DEDUCTION AT SOURCE
                        </h4>
                        <h6>[As per Section 49/50 of Income Tax Ordinance, 1984]</h6>
                    </div>

                    <div class="row mb-4">
                        <div class="col-12">
                            <table class="table table-bordered">
                                <tr>
                                    <td style="width: 40%;"><strong>Certificate Number:</strong></td>
                                    <td><span t-field="o.certificate_number"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Date of Issue:</strong></td>
                                    <td><span t-field="o.certificate_date"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Deductor's Name:</strong></td>
                                    <td><span t-field="o.company_id.name"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Deductor's TIN:</strong></td>
                                    <td><span t-field="o.company_id.tin_number"/></td>
                                </tr>
                            </table>
                        </div>
                    </div>

                    <div class="mb-4">
                        <p>This is to certify that <strong><span t-field="o.partner_id.name"/></strong> 
                        (TIN: <span t-field="o.partner_tin"/>) has been paid/deducted Advance Income Tax 
                        as per details below:</p>
                    </div>

                    <table class="table table-bordered">
                        <tr>
                            <td style="width: 40%;">Nature of Payment:</td>
                            <td><span t-field="o.transaction_id.transaction_type"/></td>
                        </tr>
                        <tr>
                            <td>Base Amount:</td>
                            <td><span t-field="o.base_amount" t-options="{'widget': 'monetary'}"/></td>
                        </tr>
                        <tr>
                            <td>AIT Rate Applied:</td>
                            <td><span t-field="o.ait_rate"/>%</td>
                        </tr>
                        <tr>
                            <td>Amount of Tax Deducted:</td>
                            <td style="font-weight: bold;"><span t-field="o.ait_amount" t-options="{'widget': 'monetary'}"/></td>
                        </tr>
                        <tr>
                            <td>Challan Number:</td>
                            <td><span t-field="o.name"/></td>
                        </tr>
                        <tr>
                            <td>Date of Deposit:</td>
                            <td><span t-field="o.challan_date"/></td>
                        </tr>
                    </table>

                    <div class="row mt-5">
                        <div class="col-6"></div>
                        <div class="col-6 text-right">
                            <p>_____________________________</p>
                            <p>Authorized Signature</p>
                            <p><span t-field="o.company_id.vat_authorized_designation"/></p>
                        </div>
                    </div>

                    <div class="mt-4" style="font-size: 10px; border-top: 1px solid #ccc; padding-top: 10px;">
                        <p><strong>Note:</strong> This certificate is issued under Section 49/50 of the Income Tax Ordinance, 1984. 
                        The deductee may claim credit for this tax deducted at source while filing income tax return.</p>
                    </div>
                </div>
            </t>
        </t>
    </template>
</odoo>
```

---

## 10. TIN AND BIN MANAGEMENT

### 10.1 TIN/BIN Validation Rules

| Type | Format | Validation Rule | Example |
|------|--------|-----------------|---------|
| TIN | 12 digits | `^\d{12}$` | 123456789012 |
| BIN (Trader) | 13 digits | `^\d{13}$` | 1234567890123 |
| BIN (Manufacturer) | 17 digits | `^\d{17}$` | 12345678901234567 |

### 10.2 TIN/BIN Validation Code

```python
# TIN/BIN Validation Implementation

import re

class BangladeshTaxValidator:
    """Validator for Bangladesh TIN and BIN numbers"""
    
    TIN_PATTERN = re.compile(r'^\d{12}$')
    BIN_PATTERN = re.compile(r'^\d{13}(\d{4})?$')
    
    @classmethod
    def validate_tin(cls, tin_number):
        """
        Validate TIN number format
        
        Args:
            tin_number: TIN to validate
            
        Returns:
            tuple (is_valid: bool, message: str)
        """
        if not tin_number:
            return False, "TIN number is required"
        
        # Clean the input
        clean_tin = tin_number.replace(' ', '').replace('-', '')
        
        if len(clean_tin) != 12:
            return False, f"TIN must be exactly 12 digits (found {len(clean_tin)})"
        
        if not clean_tin.isdigit():
            return False, "TIN must contain only digits"
        
        if not cls.TIN_PATTERN.match(clean_tin):
            return False, "Invalid TIN format"
        
        return True, "Valid TIN"
    
    @classmethod
    def validate_bin(cls, bin_number):
        """
        Validate BIN number format
        
        Args:
            bin_number: BIN to validate
            
        Returns:
            tuple (is_valid: bool, bin_type: str, message: str)
        """
        if not bin_number:
            return False, None, "BIN number is required"
        
        # Clean the input
        clean_bin = bin_number.replace(' ', '').replace('-', '')
        
        if not clean_bin.isdigit():
            return False, None, "BIN must contain only digits"
        
        bin_len = len(clean_bin)
        
        if bin_len == 13:
            return True, 'trader', "Valid BIN (Trader/Importer)"
        elif bin_len == 17:
            return True, 'manufacturer', "Valid BIN (Manufacturer)"
        else:
            return False, None, f"BIN must be 13 or 17 digits (found {bin_len})"
    
    @classmethod
    def format_tin(cls, tin_number):
        """Format TIN for display (XXX-XXX-XXXX)"""
        if not tin_number:
            return ""
        clean_tin = tin_number.replace(' ', '').replace('-', '')
        if len(clean_tin) != 12:
            return tin_number
        return f"{clean_tin[:3]}-{clean_tin[3:6]}-{clean_tin[6:]}"
    
    @classmethod
    def format_bin(cls, bin_number):
        """Format BIN for display"""
        if not bin_number:
            return ""
        clean_bin = bin_number.replace(' ', '').replace('-', '')
        if len(clean_bin) == 13:
            return f"{clean_bin[:4]}-{clean_bin[4:8]}-{clean_bin[8:]}"
        elif len(clean_bin) == 17:
            return f"{clean_bin[:4]}-{clean_bin[4:8]}-{clean_bin[8:12]}-{clean_bin[12:]}"
        return bin_number
```

---

## 11. INTEGRATION WITH ACCOUNTING

### 11.1 Chart of Accounts for VAT/AIT

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- VAT Accounts -->
        <record id="account_vat_output" model="account.account">
            <field name="name">Output VAT Payable</field>
            <field name="code">210110</field>
            <field name="account_type">liability_current</field>
            <field name="reconcile">True</field>
        </record>

        <record id="account_vat_input" model="account.account">
            <field name="name">Input VAT Receivable</field>
            <field name="code">130110</field>
            <field name="account_type">asset_current</field>
            <field name="reconcile">True</field>
        </record>

        <record id="account_vat_input_fixed" model="account.account">
            <field name="name">Input VAT - Fixed Assets</field>
            <field name="code">130120</field>
            <field name="account_type">asset_current</field>
            <field name="reconcile">True</field>
        </record>

        <!-- AIT Accounts -->
        <record id="account_ait_deducted" model="account.account">
            <field name="name">AIT Deducted at Source</field>
            <field name="code">210120</field>
            <field name="account_type">liability_current</field>
            <field name="reconcile">True</field>
        </record>

        <record id="account_ait_receivable" model="account.account">
            <field name="name">AIT Advance Payment</field>
            <field name="code">130130</field>
            <field name="account_type">asset_current</field>
            <field name="reconcile">True</field>
        </record>
    </data>
</odoo>
```

### 11.2 VAT Journal Entries

```python
# Journal Entry Creation for VAT Transactions

class VatJournalEntryService(models.AbstractModel):
    _name = 'vat.journal.entry.service'
    _description = 'VAT Journal Entry Service'

    def create_output_vat_entry(self, move, vat_amount):
        """
        Create journal entry for output VAT (sales)
        
        Dr. Accounts Receivable / Bank
            Cr. Sales Revenue
            Cr. Output VAT Payable
        """
        vat_account = self.env.ref('smart_distribution_vat_ait.account_vat_output')
        
        return {
            'account_id': vat_account.id,
            'name': 'Output VAT 15%',
            'debit': 0.0,
            'credit': vat_amount,
            'tax_line_id': False,
        }

    def create_input_vat_entry(self, move, vat_amount, is_fixed_asset=False):
        """
        Create journal entry for input VAT (purchases)
        
        Dr. Purchase / Asset Account
        Dr. Input VAT Receivable
            Cr. Accounts Payable / Bank
        """
        if is_fixed_asset:
            vat_account = self.env.ref('smart_distribution_vat_ait.account_vat_input_fixed')
        else:
            vat_account = self.env.ref('smart_distribution_vat_ait.account_vat_input')
        
        return {
            'account_id': vat_account.id,
            'name': 'Input VAT 15%',
            'debit': vat_amount,
            'credit': 0.0,
            'tax_line_id': False,
        }

    def create_ait_entry(self, move, ait_amount):
        """
        Create journal entry for AIT deduction
        
        Dr. Purchase / Expense Account
        Dr. AIT Deducted at Source
            Cr. Accounts Payable (net of AIT)
        """
        ait_account = self.env.ref('smart_distribution_vat_ait.account_ait_deducted')
        
        return {
            'account_id': ait_account.id,
            'name': 'AIT Deducted at Source',
            'debit': ait_amount,
            'credit': 0.0,
        }

    def reconcile_vat_entries(self, date_from, date_to):
        """
        Reconcile VAT entries and create payment entry
        
        Dr. Output VAT Payable
            Cr. Input VAT Receivable
            Cr. Bank (Net Payment)
        """
        # Get VAT summary
        summary = self.env['vat.calculation.service'].get_net_vat_position(date_from, date_to)
        
        output_vat = summary['output_vat']
        input_vat = summary['input_vat']
        net_vat = summary['net_vat']
        
        # Create reconciliation entries
        entries = []
        
        if net_vat > 0:
            # VAT payable to NBR
            entries.append({
                'account_id': self.env.ref('smart_distribution_vat_ait.account_vat_output').id,
                'debit': output_vat,
                'credit': 0.0,
            })
            entries.append({
                'account_id': self.env.ref('smart_distribution_vat_ait.account_vat_input').id,
                'debit': 0.0,
                'credit': input_vat,
            })
            entries.append({
                'account_id': self.env['account.account'].search([('code', '=', '110100')], limit=1).id,  # Bank
                'debit': 0.0,
                'credit': net_vat,
            })
        
        return entries
```



---

## 12. SECURITY AND ACCESS CONTROL

### 12.1 ir.model.access.csv

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_vat_transaction_user,VAT Transaction User,model_vat_transaction,account.group_account_invoice,1,0,0,0
access_vat_transaction_manager,VAT Transaction Manager,model_vat_transaction,account.group_account_manager,1,1,1,1
access_ait_transaction_user,AIT Transaction User,model_ait_transaction,account.group_account_invoice,1,0,0,0
access_ait_transaction_manager,AIT Transaction Manager,model_ait_transaction,account.group_account_manager,1,1,1,1
access_mushak_6_3_user,Mushak 6.3 User,model_mushak_form_6_3,account.group_account_invoice,1,1,1,0
access_mushak_6_3_manager,Mushak 6.3 Manager,model_mushak_form_6_3,account.group_account_manager,1,1,1,1
access_mushak_6_3_line_user,Mushak 6.3 Line User,model_mushak_form_6_3_line,account.group_account_invoice,1,1,1,0
access_mushak_6_3_line_manager,Mushak 6.3 Line Manager,model_mushak_form_6_3_line,account.group_account_manager,1,1,1,1
access_mushak_9_1_user,Mushak 9.1 User,model_mushak_form_9_1,account.group_account_invoice,1,0,0,0
access_mushak_9_1_manager,Mushak 9.1 Manager,model_mushak_form_9_1,account.group_account_manager,1,1,1,1
access_mushak_6_2_1_user,Mushak 6.2.1 User,model_mushak_form_6_2_1,account.group_account_invoice,1,0,1,0
access_mushak_6_2_1_manager,Mushak 6.2.1 Manager,model_mushak_form_6_2_1,account.group_account_manager,1,1,1,1
access_mushak_6_2_1_line_user,Mushak 6.2.1 Line User,model_mushak_form_6_2_1_line,account.group_account_invoice,1,1,1,0
access_mushak_6_2_1_line_manager,Mushak 6.2.1 Line Manager,model_mushak_form_6_2_1_line,account.group_account_manager,1,1,1,1
access_vat_challan_user,VAT Challan User,model_vat_challan,account.group_account_invoice,1,1,1,0
access_vat_challan_manager,VAT Challan Manager,model_vat_challan,account.group_account_manager,1,1,1,1
access_ait_challan_user,AIT Challan User,model_ait_challan,account.group_account_invoice,1,1,1,0
access_ait_challan_manager,AIT Challan Manager,model_ait_challan,account.group_account_manager,1,1,1,1
```

### 12.2 vat_security.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- VAT/AIT User Group -->
    <record id="group_vat_user" model="res.groups">
        <field name="name">VAT/AIT User</field>
        <field name="category_id" ref="base.module_category_accounting_accounting"/>
        <field name="implied_ids" eval="[(4, ref('account.group_account_invoice'))]"/>
    </record>

    <!-- VAT/AIT Manager Group -->
    <record id="group_vat_manager" model="res.groups">
        <field name="name">VAT/AIT Manager</field>
        <field name="category_id" ref="base.module_category_accounting_accounting"/>
        <field name="implied_ids" eval="[(4, ref('group_vat_user')), (4, ref('account.group_account_manager'))]"/>
        <field name="users" eval="[(4, ref('base.user_root')), (4, ref('base.user_admin'))]"/>
    </record>

    <!-- Record Rules -->
    <record id="rule_vat_transaction_multi_company" model="ir.rule">
        <field name="name">VAT Transaction Multi-Company</field>
        <field name="model_id" ref="model_vat_transaction"/>
        <field name="domain_force">[('company_id', 'in', company_ids)]</field>
    </record>

    <record id="rule_mushak_6_3_multi_company" model="ir.rule">
        <field name="name">Mushak 6.3 Multi-Company</field>
        <field name="model_id" ref="model_mushak_form_6_3"/>
        <field name="domain_force">[('company_id', 'in', company_ids)]</field>
    </record>

    <record id="rule_mushak_9_1_multi_company" model="ir.rule">
        <field name="name">Mushak 9.1 Multi-Company</field>
        <field name="model_id" ref="model_mushak_form_9_1"/>
        <field name="domain_force">[('company_id', 'in', company_ids)]</field>
    </record>
</odoo>
```

---

## 13. TESTING REQUIREMENTS

### 13.1 Unit Tests

```python
# -*- coding: utf-8 -*-

from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestVatCalculation(TransactionCase):
    """Test VAT calculation logic"""

    def setUp(self):
        super(TestVatCalculation, self).setUp()
        self.partner = self.env['res.partner'].create({
            'name': 'Test Customer',
            'tin_number': '123456789012',
            'bin_number': '1234567890123',
        })
        self.product = self.env['product.product'].create({
            'name': 'Test Product',
            'vat_category': 'standard',
            'list_price': 1000.0,
        })

    def test_vat_calculation_exclusive(self):
        """Test VAT calculation when price is exclusive of VAT"""
        self.product.is_vat_inclusive = False
        result = self.env['vat.calculation.service'].calculate_vat(
            price_unit=1000.0,
            quantity=1,
            vat_rate=15.0,
            vat_included=False
        )
        self.assertEqual(result['taxable_value'], 1000.0)
        self.assertEqual(result['vat_amount'], 150.0)
        self.assertEqual(result['total_amount'], 1150.0)

    def test_vat_calculation_inclusive(self):
        """Test VAT calculation when price is inclusive of VAT"""
        result = self.env['vat.calculation.service'].calculate_vat(
            price_unit=1150.0,
            quantity=1,
            vat_rate=15.0,
            vat_included=True
        )
        self.assertAlmostEqual(result['taxable_value'], 1000.0, places=2)
        self.assertAlmostEqual(result['vat_amount'], 150.0, places=2)
        self.assertEqual(result['total_amount'], 1150.0)

    def test_zero_rated_product(self):
        """Test zero-rated product has no VAT"""
        self.product.vat_category = 'zero'
        result = self.env['vat.calculation.service'].calculate_vat(
            price_unit=1000.0,
            quantity=1,
            vat_rate=0.0,
            vat_included=False
        )
        self.assertEqual(result['vat_amount'], 0.0)


class TestTinBinValidation(TransactionCase):
    """Test TIN/BIN validation"""

    def test_valid_tin(self):
        """Test valid 12-digit TIN"""
        valid, message = self.env['vat.calculation.service'].validate_tin_format('123456789012')
        self.assertTrue(valid)

    def test_invalid_tin_short(self):
        """Test invalid TIN - too short"""
        valid, message = self.env['vat.calculation.service'].validate_tin_format('12345678901')
        self.assertFalse(valid)

    def test_invalid_tin_alpha(self):
        """Test invalid TIN - contains letters"""
        valid, message = self.env['vat.calculation.service'].validate_tin_format('12345678901A')
        self.assertFalse(valid)

    def test_valid_bin_trader(self):
        """Test valid 13-digit BIN (trader)"""
        valid, bin_type, message = self.env['vat.calculation.service'].validate_bin_format('1234567890123')
        self.assertTrue(valid)
        self.assertEqual(bin_type, 'trader')

    def test_valid_bin_manufacturer(self):
        """Test valid 17-digit BIN (manufacturer)"""
        valid, bin_type, message = self.env['vat.calculation.service'].validate_bin_format('12345678901234567')
        self.assertTrue(valid)
        self.assertEqual(bin_type, 'manufacturer')


class TestMushak63(TransactionCase):
    """Test Mushak 6.3 form generation"""

    def setUp(self):
        super(TestMushak63, self).setUp()
        self.partner = self.env['res.partner'].create({
            'name': 'Test Customer',
            'bin_number': '1234567890123',
        })
        self.invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.partner.id,
            'invoice_date': '2026-02-01',
            'invoice_line_ids': [(0, 0, {
                'product_id': self.env['product.product'].create({
                    'name': 'Test Product',
                    'vat_category': 'standard',
                }).id,
                'name': 'Test Line',
                'quantity': 10,
                'price_unit': 1000.0,
                'vat_rate': 15.0,
                'vat_amount': 1500.0,
            })],
        })

    def test_mushak_6_3_creation(self):
        """Test Mushak 6.3 form creation"""
        mushak = self.env['mushak.form.6.3'].create({
            'move_id': self.invoice.id,
            'partner_id': self.partner.id,
            'invoice_date': '2026-02-01',
            'total_taxable_value': 10000.0,
            'total_vat_amount': 1500.0,
            'total_amount': 11500.0,
        })
        self.assertTrue(mushak.form_number)
        self.assertEqual(mushak.state, 'draft')

    def test_mushak_6_3_confirm(self):
        """Test Mushak 6.3 confirmation"""
        mushak = self.env['mushak.form.6.3'].create({
            'move_id': self.invoice.id,
            'partner_id': self.partner.id,
            'invoice_date': '2026-02-01',
            'total_taxable_value': 10000.0,
            'total_vat_amount': 1500.0,
            'total_amount': 11500.0,
        })
        mushak.action_confirm()
        self.assertEqual(mushak.state, 'confirmed')


class TestAitCalculation(TransactionCase):
    """Test AIT calculation"""

    def test_ait_with_tin(self):
        """Test AIT calculation with TIN"""
        result = self.env['vat.calculation.service'].calculate_ait(
            base_amount=100000.0,
            transaction_type='goods',
            has_tin=True
        )
        self.assertEqual(result['ait_rate'], 5.0)
        self.assertEqual(result['ait_amount'], 5000.0)

    def test_ait_without_tin(self):
        """Test AIT calculation without TIN"""
        result = self.env['vat.calculation.service'].calculate_ait(
            base_amount=100000.0,
            transaction_type='goods',
            has_tin=False
        )
        self.assertEqual(result['ait_rate'], 7.5)
        self.assertEqual(result['ait_amount'], 7500.0)

    def test_ait_services_with_tin(self):
        """Test AIT calculation for services with TIN"""
        result = self.env['vat.calculation.service'].calculate_ait(
            base_amount=100000.0,
            transaction_type='services',
            has_tin=True
        )
        self.assertEqual(result['ait_rate'], 7.5)
        self.assertEqual(result['ait_amount'], 7500.0)
```

### 13.2 Test Scenarios

| Test ID | Scenario | Expected Result | Priority |
|---------|----------|-----------------|----------|
| TC-VAT-001 | Calculate 15% VAT on BDT 10,000 | VAT = BDT 1,500 | High |
| TC-VAT-002 | Calculate VAT on export sale | VAT = 0 (Zero-rated) | High |
| TC-VAT-003 | Calculate VAT on exempt product | VAT = 0 | High |
| TC-TIN-001 | Validate 12-digit TIN | Valid | High |
| TC-TIN-002 | Validate 11-digit TIN | Invalid | High |
| TC-BIN-001 | Validate 13-digit BIN | Valid (Trader) | High |
| TC-BIN-002 | Validate 17-digit BIN | Valid (Manufacturer) | High |
| TC-AIT-001 | AIT with TIN on goods | 5% rate | High |
| TC-AIT-002 | AIT without TIN on goods | 7.5% rate | High |
| TC-M63-001 | Generate Mushak 6.3 | Form created with correct data | High |
| TC-M91-001 | Calculate monthly VAT return | Correct output/input VAT | High |

---

## 14. PERFORMANCE CONSIDERATIONS

### 14.1 Database Indexes

```python
# Add indexes for frequently queried fields

class VatTransaction(models.Model):
    _inherit = 'vat.transaction'
    
    _sql_constraints = []
    
    def init(self):
        """Create database indexes for performance"""
        self._cr.execute("""
            CREATE INDEX IF NOT EXISTS idx_vat_transaction_date 
            ON vat_transaction (transaction_date);
            
            CREATE INDEX IF NOT EXISTS idx_vat_transaction_partner 
            ON vat_transaction (partner_id);
            
            CREATE INDEX IF NOT EXISTS idx_vat_transaction_type 
            ON vat_transaction (transaction_type);
            
            CREATE INDEX IF NOT EXISTS idx_vat_transaction_nature 
            ON vat_transaction (vat_nature);
            
            CREATE INDEX IF NOT EXISTS idx_vat_transaction_state 
            ON vat_transaction (state);
            
            CREATE INDEX IF NOT EXISTS idx_vat_transaction_company_date 
            ON vat_transaction (company_id, transaction_date);
        """)


class MushakForm63(models.Model):
    _inherit = 'mushak.form.6.3'
    
    def init(self):
        """Create database indexes"""
        self._cr.execute("""
            CREATE INDEX IF NOT EXISTS idx_mushak_6_3_invoice_date 
            ON mushak_form_6_3 (invoice_date);
            
            CREATE INDEX IF NOT EXISTS idx_mushak_6_3_partner 
            ON mushak_form_6_3 (partner_id);
            
            CREATE INDEX IF NOT EXISTS idx_mushak_6_3_state 
            ON mushak_form_6_3 (state);
        """)
```

### 14.2 Performance Targets

| Operation | Target Response Time | Max Records |
|-----------|---------------------|-------------|
| VAT Calculation | < 100ms | Per line |
| Mushak 6.3 Generation | < 1 second | Per invoice |
| Mushak 9.1 Calculation | < 5 seconds | Monthly data |
| Mushak 6.2.1 Generation | < 3 seconds | Monthly data |
| VAT Transaction List | < 2 seconds | 10,000 records |
| VAT Report Print | < 10 seconds | Any size |

---

## 15. IMPLEMENTATION GUIDELINES

### 15.1 Installation Steps

```bash
# 1. Copy module to Odoo addons directory
cp -r smart_distribution_vat_ait /opt/odoo/addons/

# 2. Update module list
# In Odoo: Apps -> Update Apps List

# 3. Install module
# In Odoo: Apps -> Search "Bangladesh VAT/AIT" -> Install

# 4. Configure company VAT details
# Settings -> Company -> Bangladesh Tax Tab

# 5. Configure sequences
# Settings -> Technical -> Sequences -> Create VAT sequences

# 6. Configure chart of accounts
# Accounting -> Configuration -> Chart of Accounts
```

### 15.2 Configuration Checklist

| # | Configuration Item | Status |
|---|-------------------|--------|
| 1 | Company BIN Number | ☐ |
| 2 | Company TIN Number | ☐ |
| 3 | VAT Registration Date | ☐ |
| 4 | Authorized Person Details | ☐ |
| 5 | Mushak 6.3 Sequence | ☐ |
| 6 | Mushak 9.1 Sequence | ☐ |
| 7 | VAT Challan Sequence | ☐ |
| 8 | AIT Challan Sequence | ☐ |
| 9 | VAT Transaction Sequence | ☐ |
| 10 | AIT Transaction Sequence | ☐ |
| 11 | VAT Accounts Configuration | ☐ |
| 12 | AIT Accounts Configuration | ☐ |

### 15.3 Data Migration

```python
# Migration script for existing data

from odoo import SUPERUSER_ID
from odoo.api import Environment

def migrate_existing_invoices(cr, registry):
    """Migrate existing invoices to create VAT transactions"""
    env = Environment(cr, SUPERUSER_ID, {})
    
    # Get all posted invoices
    invoices = env['account.move'].search([
        ('move_type', 'in', ['out_invoice', 'in_invoice']),
        ('state', '=', 'posted'),
    ])
    
    for invoice in invoices:
        # Calculate VAT for each line
        for line in invoice.invoice_line_ids:
            if line.product_id and line.product_id.vat_category == 'standard':
                vat_amount = line.price_subtotal * 0.15
                
                # Create VAT transaction
                env['vat.transaction'].create({
                    'move_id': invoice.id,
                    'move_line_id': line.id,
                    'partner_id': invoice.partner_id.id,
                    'product_id': line.product_id.id,
                    'transaction_date': invoice.invoice_date,
                    'transaction_type': 'sale' if invoice.move_type == 'out_invoice' else 'purchase',
                    'vat_amount': vat_amount,
                    'taxable_amount': line.price_subtotal,
                    'vat_rate': 15.0,
                    'state': 'posted',
                })
```

### 15.4 User Training

| Topic | Duration | Audience |
|-------|----------|----------|
| VAT Basics and Bangladesh Regulations | 2 hours | All Finance Users |
| Using VAT Calculation in Invoices | 1 hour | Sales/AR Team |
| AIT Deduction on Purchases | 1 hour | Purchase/AP Team |
| Generating Mushak Forms | 1.5 hours | Tax Team |
| VAT Challan Management | 1 hour | Accounts Team |
| VAT Return Filing Process | 2 hours | Tax Managers |
| Troubleshooting Common Issues | 1 hour | Super Users |

---

## 16. APPENDICES

### Appendix A: Bangladesh VAT Act 1991 Summary

| Section | Description | Implementation Status |
|---------|-------------|----------------------|
| Section 3 | 15% VAT Rate | ✅ Implemented |
| Section 4 | Registration Threshold | ✅ Implemented |
| Section 6 | Input Tax Credit | ✅ Implemented |
| Section 8 | Zero Rating | ✅ Implemented |
| Section 9 | Exemptions | ✅ Implemented |
| Section 15 | Tax Invoice | ✅ Mushak 6.3 |
| Section 18 | Monthly Return | ✅ Mushak 9.1 |
| Section 35 | Record Keeping | ✅ 7-year archive |

### Appendix B: Income Tax Ordinance 1984 - AIT Summary

| Section | Description | Rate (With TIN) | Rate (Without TIN) |
|---------|-------------|-----------------|-------------------|
| 49(1)(a) | Goods Supply | 5% | 7.5% |
| 50 | Services | 7.5% | 10% |
| 50A | Import | 5% | 5% |
| 50AA | Contract | 7.5% | 10% |
| 50B | Rent | 5% | 10% |

### Appendix C: Mushak Forms Reference

| Form | Name | Purpose | Frequency | Module Reference |
|------|------|---------|-----------|-----------------|
| 6.3 | Tax Invoice | Sales invoice with VAT | Per transaction | `mushak.form.6.3` |
| 6.2 | Purchase Register | All purchases | Monthly | - |
| 6.2.1 | Local Purchase Register | Local purchases only | Monthly | `mushak.form.6.2.1` |
| 9.1 | VAT Return | Monthly VAT filing | Monthly | `mushak.form.9.1` |
| 6.6 | Credit Note | Sales return adjustment | As needed | Future release |
| 6.7 | Debit Note | Purchase return adjustment | As needed | Future release |

### Appendix D: Error Messages and Resolutions

| Error Code | Message | Cause | Resolution |
|------------|---------|-------|------------|
| VAT-001 | "Invalid TIN format" | TIN not 12 digits | Enter valid 12-digit TIN |
| VAT-002 | "Invalid BIN format" | BIN not 13/17 digits | Enter valid BIN |
| VAT-003 | "VAT Challan required" | Config mandates attachment | Upload challan document |
| VAT-004 | "Mushak 6.3 already exists" | Duplicate generation | Use existing form |
| VAT-005 | "Cannot calculate VAT in posted state" | Wrong invoice state | Reset to draft first |
| VAT-006 | "No transactions for period" | Empty date range | Check date selection |
| AIT-001 | "AIT rate not configured" | Missing config | Set AIT rates in settings |
| AIT-002 | "Certificate already issued" | Duplicate action | Use existing certificate |

### Appendix E: Integration Points

```
┌─────────────────────────────────────────────────────────────────┐
│                    INTEGRATION DIAGRAM                          │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────┐      ┌──────────────────┐      ┌──────────────┐
│   SALES Module   │◀────▶│   VAT/AIT Module │◀────▶│  Accounting  │
│                  │      │                  │      │              │
│ - Sales Orders   │      │ - VAT Calculation│      │ - GL Entries │
│ - Invoices       │      │ - Mushak 6.3     │      │ - VAT Ledger │
│ - Customers      │      │ - TIN/BIN Check  │      │ - Reporting  │
└──────────────────┘      └────────┬─────────┘      └──────────────┘
                                   │
                     ┌─────────────┼─────────────┐
                     │             │             │
                     ▼             ▼             ▼
              ┌──────────┐  ┌──────────┐  ┌──────────┐
              │ PURCHASE │  │  REPORT  │  │  CONFIG  │
              │  Module  │  │  Engine  │  │  Module  │
              └──────────┘  └──────────┘  └──────────┘
```

### Appendix F: File Structure Summary

```
smart_distribution_vat_ait/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── res_partner.py (350 lines)
│   ├── product_template.py (120 lines)
│   ├── account_move.py (280 lines)
│   ├── account_move_line.py (180 lines)
│   ├── vat_transaction.py (220 lines)
│   ├── ait_transaction.py (200 lines)
│   ├── mushak_form_6_3.py (380 lines)
│   ├── mushak_form_9_1.py (320 lines)
│   ├── mushak_form_6_2_1.py (240 lines)
│   ├── vat_challan.py (180 lines)
│   ├── ait_challan.py (200 lines)
│   └── vat_config.py (150 lines)
├── views/
│   ├── res_partner_views.xml
│   ├── product_template_views.xml
│   ├── account_move_views.xml
│   ├── vat_transaction_views.xml
│   ├── ait_transaction_views.xml
│   ├── mushak_form_6_3_views.xml
│   ├── mushak_form_9_1_views.xml
│   ├── mushak_form_6_2_1_views.xml
│   ├── vat_challan_views.xml
│   ├── ait_challan_views.xml
│   ├── vat_config_views.xml
│   └── vat_menus.xml
├── reports/
│   ├── report_mushak_6_3.xml (200 lines)
│   ├── report_mushak_9_1.xml (180 lines)
│   ├── report_mushak_6_2_1.xml (120 lines)
│   ├── report_vat_challan.xml (100 lines)
│   └── report_ait_challan.xml (80 lines)
├── data/
│   ├── vat_sequences.xml
│   ├── vat_categories.xml
│   └── account_data.xml
├── security/
│   ├── ir.model.access.csv
│   └── vat_security.xml
└── tests/
    ├── __init__.py
    └── test_vat_calculation.py

Total Lines of Code: ~4,500 lines Python + ~3,500 lines XML
```

---

**Document End**

---

**Document Control**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Lead Technical Architect | Initial Release |

**Approval Status**

| Role | Name | Date | Status |
|------|------|------|--------|
| Technical Architect | | | Pending |
| Project Manager | | | Pending |
| Client Representative | | | Pending |

---

*This document contains confidential and proprietary information of Smart Distribution (Pvt.) Ltd and Unisoft Solutions. Unauthorized distribution or reproduction is prohibited.*
