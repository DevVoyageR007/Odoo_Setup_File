# UNIERP VER 19.00
## Custom Module Development Solution
### LC Management & Landing Cost Management for Smart Distribution

---

**Client:** Smart Distribution (Pvt.) Ltd  
**Modules:** Letter of Credit (LC) Management & Landing Cost Calculator  
**Development Approach:** Custom Python modules for Odoo 19 CE  
**Document Type:** Technical Specification & Development Plan  
**Version:** 1.0  
**Date:** January 1, 2026

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Module Overview](#module-overview)
3. [LC Management Module](#lc-management-module)
4. [Landing Cost Calculator Module](#landing-cost-calculator-module)
5. [Technical Architecture](#technical-architecture)
6. [Database Schema](#database-schema)
7. [User Interface Design](#user-interface-design)
8. [Workflows & Business Logic](#workflows--business-logic)
9. [Integration Points](#integration-points)
10. [Reports & Analytics](#reports--analytics)
11. [Development Plan](#development-plan)
12. [Testing Strategy](#testing-strategy)
13. [Deployment & Support](#deployment--support)

---

## 1. Executive Summary

### Purpose

This document defines the technical specifications for two critical custom modules for Smart Distribution's UniERP implementation:

1. **LC Management Module** - Complete Letter of Credit lifecycle automation
2. **Landing Cost Calculator Module** - Accurate landed cost calculation per Bangladesh customs regulations

These modules are essential for Smart Distribution's import operations, representing **~70% of their revenue** and requiring specialized functionality not available in standard Odoo 19 CE.

> **v2.0 Context:** LC Management and Landing Cost Calculator are **2 of 5 custom modules** in the v2.0 3-tier architecture strategy (Odoo 19 CE core + OCA community modules + custom extensions). The other custom modules are `sd_bangladesh_vat`, `sd_mobile_sales`, and `sd_reports_dashboard`. Credit control, approval workflows, and expiry tracking are handled by OCA community modules rather than custom code. See Technology Stack v2.0 for the complete module mapping.

### Business Justification

**Current State:**
- Manual LC tracking in Excel (7-day processing time)
- Manual landed cost calculation (70% accuracy, frequent errors)
- No systematic document management
- No alerts for LC expiry or payment due dates
- Pricing decisions based on inaccurate cost data

**Target State with Custom Modules:**
- **60% faster LC processing** (7 days → 3 days)
- **95%+ landed cost accuracy** (vs 70% manual)
- Automated document management with alerts
- Real-time visibility into LC status and costs
- Data-driven pricing decisions

**Annual Impact:**
- **BDT 2.5M savings** in LC management (labor, penalties, better pricing)
- **BDT 1.5M savings** in improved pricing accuracy
- **Total:** BDT 4M/year

### Development Approach

**Technology Stack:**
- **Platform:** Odoo 19 Community Edition
- **Language:** Python 3.10+
- **Database:** PostgreSQL 15+
- **Frontend:** Owl (Odoo's JavaScript framework), QWeb templates
- **Development Environment:** Linux, VSCode, local development server

**Development Timeline:**
- **LC Management Module:** 8 weeks
- **Landing Cost Calculator Module:** 6 weeks
- **Integration & Testing:** 2 weeks
- **Total:** 16 weeks (~4 months)

**Team:**
- 1 solo full-stack developer
- Agile methodology with 2-week sprints
- Continuous testing and iteration

---

## 2. Module Overview

### 2.1 LC Management Module

**Purpose:** Automate the complete Letter of Credit lifecycle for import operations

**Scope:**
- LC application creation
- Bank submission workflow
- LC opening and amendment tracking
- Document management (commercial invoice, packing list, B/L, etc.)
- Shipment tracking
- Payment and acceptance management
- LC costing (bank charges, commission, interest)
- Alerts and notifications
- Reporting and analytics

**Integration:**
- Purchase module (LC linked to PO)
- Landing Cost module (LC costs feed into landed cost)
- Inventory module (goods receipt from LC)
- Accounting module (journal entries for LC costs and payments)

---

### 2.2 Landing Cost Calculator Module

**Purpose:** Calculate accurate landed cost per Bangladesh customs duty structure

**Scope:**
- Automated duty calculation (CD, RD, SD, VAT, AIT, ATV)
- HS code database with duty rates
- Sequential duty calculation (cascading duties)
- Exchange rate integration (Bangladesh Bank)
- Cost allocation to products (by quantity, value, or weight)
- Accounting integration (journal entries)
- Reporting and analytics

**Integration:**
- LC Management module (LC costs input)
- Purchase module (landed cost allocated to PO lines)
- Inventory module (product cost updated)
- Accounting module (duty and tax journal entries)

---

## 3. LC Management Module

### 3.1 Functional Requirements

#### 3.1.1 LC Types Support

**Supported LC Types:**
1. **Sight LC** - Payment on sight (immediate payment when documents are presented)
2. **Usance LC** - Deferred payment (60/90/120 days after sight)
3. **At Sight LC** - Payment on presentation of documents
4. **Deferred Payment LC** - Payment at a future date
5. **Revolving LC** - Automatically renews
6. **Back-to-Back LC** - LC opened against another LC

**LC Terms:**
- FOB (Free On Board)
- CIF (Cost, Insurance, Freight)
- CNF (Cost and Freight)

#### 3.1.2 LC Workflow States

**LC Lifecycle States:**
```
1. Draft                 → LC being prepared
2. Application Prepared  → Ready for bank submission
3. Submitted to Bank     → Sent to bank
4. LC Opened             → Bank confirms LC opening
5. Amendment             → LC terms amended
6. Shipment Notified     → Supplier ships goods
7. Documents Submitted   → Documents submitted to bank
8. Accepted              → For usance LC
9. Payment Due           → Payment date approaching
10. Paid                 → LC payment completed
11. Closed               → LC closed
12. Cancelled            → LC cancelled
```

#### 3.1.3 Core Features

**A. LC Application Creation:**

**Form Fields:**
- LC Number (auto-generated or manual)
- LC Type (sight, usance, etc.)
- Supplier (from supplier master)
- Purchase Order (link to PO)
- Bank (beneficiary bank and issuing bank)
- LC Value (USD, EUR, BDT, etc.)
- Incoterm (FOB, CIF, CNF)
- Currency
- Exchange Rate (from Bangladesh Bank)
- Shipment Date
- Expiry Date
- Payment Terms (sight, 60 days, 90 days, 120 days)
- Port of Loading
- Port of Discharge
- Product Details (from PO)
- HS Codes (for customs)
- Required Documents (checklist)

**Approval Workflow:**
```
Purchase Manager → Finance Director → Managing Director
```

**B. Document Management:**

**Document Types:**
1. Commercial Invoice
2. Packing List
3. Bill of Lading (B/L)
4. Certificate of Origin
5. Insurance Certificate
6. Inspection Certificate
7. LC Application Form
8. LC Opening Confirmation
9. Amendment Letters
10. Payment Receipts

**Document Features:**
- Upload scanned documents (PDF, JPG, PNG)
- Document versioning
- Digital signatures (optional)
- Access control (who can view/edit)
- Audit trail (who uploaded, when)

**C. LC Tracking Dashboard:**

**Dashboard Widgets:**
- Total LCs by status (pie chart)
- LCs expiring in next 30/60/90 days (list)
- Payment due in next 30 days (list)
- Overdue LCs (alert)
- LC value by supplier (bar chart)
- LC value by bank (bar chart)
- Monthly LC trend (line chart)

**D. Alerts & Notifications:**

**Alert Types:**
1. **Expiry Alerts:**
   - 90 days before expiry
   - 60 days before expiry
   - 30 days before expiry
   - 7 days before expiry

2. **Payment Alerts:**
   - 30 days before payment due
   - 7 days before payment due
   - Payment overdue

3. **Shipment Alerts:**
   - Shipment delayed (if shipment date passed)

4. **Document Alerts:**
   - Missing documents (checklist not complete)

**Notification Channels:**
- In-app notifications (bell icon)
- Email notifications
- SMS notifications (optional)

**E. LC Costing:**

**Cost Components:**
1. **Bank Charges:**
   - LC opening fee
   - Amendment fee
   - Negotiation fee
   - Acceptance fee (for usance LC)
   - Retirement fee

2. **Interest:**
   - For usance LC (e.g., 6% p.a. for 90 days)

3. **Commission:**
   - Bank commission (e.g., 0.25% of LC value)

4. **Other Charges:**
   - SWIFT charges
   - Courier charges
   - Stamp duty

**Total LC Cost Calculation:**
```python
lc_cost = (
    lc_opening_fee +
    amendment_fee +
    negotiation_fee +
    acceptance_fee +
    retirement_fee +
    interest +
    commission +
    swift_charges +
    courier_charges +
    stamp_duty
)
```

**F. LC Amendment:**

**Amendment Scenarios:**
- Increase LC value
- Extend expiry date
- Change shipment date
- Change product details
- Change payment terms

**Amendment Workflow:**
- Create amendment request
- Approval (same as LC creation)
- Submit to bank
- Bank confirmation
- Update LC terms

#### 3.1.4 User Roles & Permissions

**Roles:**
1. **LC Officer** - Create and manage LCs
2. **Purchase Manager** - Approve LCs
3. **Finance Director** - Final approval for high-value LCs
4. **Managing Director** - Approve all LCs >USD 50,000
5. **Accountant** - View only (for payment tracking)

**Permissions:**
- Create LC: LC Officer, Purchase Manager
- Edit LC: LC Officer (only in Draft state)
- Approve LC: Purchase Manager, Finance Director, MD
- Submit to Bank: LC Officer (after approval)
- Update Status: LC Officer
- Upload Documents: LC Officer
- View All LCs: All roles
- Delete LC: None (archive only)

---

### 3.2 Technical Implementation

#### 3.2.1 Module Structure

```
lc_management/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── lc.py                    # Main LC model
│   ├── lc_document.py           # Document management
│   ├── lc_amendment.py          # LC amendments
│   ├── lc_costing.py            # LC cost components
│   └── lc_config.py             # Configuration (banks, document types)
├── views/
│   ├── lc_views.xml             # List, form, kanban views
│   ├── lc_dashboard.xml         # Dashboard
│   ├── lc_menu.xml              # Menu items
│   └── lc_templates.xml         # Report templates
├── security/
│   ├── ir.model.access.csv      # Access rights
│   └── lc_security.xml          # Record rules
├── data/
│   ├── lc_sequence.xml          # LC number sequence
│   ├── lc_stages.xml            # LC stages/states
│   └── lc_document_types.xml    # Document types
├── reports/
│   ├── lc_report.py             # Report logic
│   └── lc_report_templates.xml  # Report layouts
├── wizards/
│   ├── lc_amendment_wizard.py   # Amendment wizard
│   └── lc_close_wizard.py       # LC closure wizard
└── static/
    ├── description/
    │   └── icon.png
    └── src/
        ├── css/
        └── js/
```

#### 3.2.2 Core Models

**A. LC Model (`lc.py`):**

```python
from odoo import models, fields, api

class LC(models.Model):
    _name = 'lc.management'
    _description = 'Letter of Credit'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    # Basic Info
    name = fields.Char('LC Number', required=True, copy=False, readonly=True, default='New')
    lc_type = fields.Selection([
        ('sight', 'Sight LC'),
        ('usance', 'Usance LC'),
        ('at_sight', 'At Sight LC'),
        ('deferred', 'Deferred Payment LC'),
        ('revolving', 'Revolving LC'),
        ('back_to_back', 'Back-to-Back LC')
    ], string='LC Type', required=True, default='sight')
    
    # Supplier & Bank
    partner_id = fields.Many2one('res.partner', string='Supplier', required=True)
    purchase_order_id = fields.Many2one('purchase.order', string='Purchase Order')
    issuing_bank_id = fields.Many2one('res.bank', string='Issuing Bank', required=True)
    beneficiary_bank_id = fields.Many2one('res.bank', string='Beneficiary Bank')
    
    # LC Terms
    lc_value = fields.Monetary('LC Value', required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True)
    exchange_rate = fields.Float('Exchange Rate', digits=(12, 6))
    lc_value_bdt = fields.Monetary('LC Value (BDT)', compute='_compute_lc_value_bdt', store=True, currency_field='company_currency_id')
    company_currency_id = fields.Many2one('res.currency', related='company_id.currency_id', string='Company Currency', readonly=True)
    
    incoterm = fields.Selection([
        ('fob', 'FOB - Free On Board'),
        ('cif', 'CIF - Cost Insurance Freight'),
        ('cnf', 'CNF - Cost and Freight')
    ], string='Incoterm', required=True, default='fob')
    
    # Dates
    application_date = fields.Date('Application Date', default=fields.Date.today)
    opening_date = fields.Date('Opening Date')
    shipment_date = fields.Date('Latest Shipment Date', required=True)
    expiry_date = fields.Date('Expiry Date', required=True)
    payment_terms = fields.Selection([
        ('sight', 'At Sight'),
        ('30_days', '30 Days'),
        ('60_days', '60 Days'),
        ('90_days', '90 Days'),
        ('120_days', '120 Days')
    ], string='Payment Terms', required=True, default='sight')
    payment_date = fields.Date('Payment Date', compute='_compute_payment_date', store=True)
    
    # Ports
    port_of_loading = fields.Char('Port of Loading')
    port_of_discharge = fields.Char('Port of Discharge')
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('application_prepared', 'Application Prepared'),
        ('submitted', 'Submitted to Bank'),
        ('opened', 'LC Opened'),
        ('amendment', 'Amendment'),
        ('shipment_notified', 'Shipment Notified'),
        ('documents_submitted', 'Documents Submitted'),
        ('accepted', 'Accepted'),
        ('payment_due', 'Payment Due'),
        ('paid', 'Paid'),
        ('closed', 'Closed'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', tracking=True)
    
    # Documents
    document_ids = fields.One2many('lc.document', 'lc_id', string='Documents')
    
    # Costing
    lc_cost_ids = fields.One2many('lc.costing', 'lc_id', string='LC Costs')
    total_lc_cost = fields.Monetary('Total LC Cost', compute='_compute_total_lc_cost', store=True, currency_field='company_currency_id')
    
    # Amendments
    amendment_ids = fields.One2many('lc.amendment', 'lc_id', string='Amendments')
    amendment_count = fields.Integer('Amendment Count', compute='_compute_amendment_count')
    
    # Alerts
    days_to_expiry = fields.Integer('Days to Expiry', compute='_compute_days_to_expiry')
    days_to_payment = fields.Integer('Days to Payment', compute='_compute_days_to_payment')
    is_expiry_alert = fields.Boolean('Expiry Alert', compute='_compute_alerts')
    is_payment_alert = fields.Boolean('Payment Alert', compute='_compute_alerts')
    
    # Other
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    notes = fields.Text('Notes')
    
    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('lc.management') or 'New'
        return super(LC, self).create(vals)
    
    @api.depends('lc_value', 'exchange_rate')
    def _compute_lc_value_bdt(self):
        for rec in self:
            rec.lc_value_bdt = rec.lc_value * rec.exchange_rate
    
    @api.depends('opening_date', 'payment_terms')
    def _compute_payment_date(self):
        from datetime import timedelta
        for rec in self:
            if rec.opening_date and rec.payment_terms != 'sight':
                days = int(rec.payment_terms.split('_')[0])
                rec.payment_date = rec.opening_date + timedelta(days=days)
            else:
                rec.payment_date = rec.opening_date
    
    @api.depends('expiry_date')
    def _compute_days_to_expiry(self):
        from datetime import date
        for rec in self:
            if rec.expiry_date:
                delta = rec.expiry_date - date.today()
                rec.days_to_expiry = delta.days
            else:
                rec.days_to_expiry = 0
    
    @api.depends('payment_date')
    def _compute_days_to_payment(self):
        from datetime import date
        for rec in self:
            if rec.payment_date:
                delta = rec.payment_date - date.today()
                rec.days_to_payment = delta.days
            else:
                rec.days_to_payment = 0
    
    @api.depends('days_to_expiry', 'days_to_payment')
    def _compute_alerts(self):
        for rec in self:
            rec.is_expiry_alert = 0 < rec.days_to_expiry <= 90
            rec.is_payment_alert = 0 < rec.days_to_payment <= 30
    
    @api.depends('lc_cost_ids.amount')
    def _compute_total_lc_cost(self):
        for rec in self:
            rec.total_lc_cost = sum(rec.lc_cost_ids.mapped('amount'))
    
    @api.depends('amendment_ids')
    def _compute_amendment_count(self):
        for rec in self:
            rec.amendment_count = len(rec.amendment_ids)
    
    def action_submit_to_bank(self):
        self.write({'state': 'submitted'})
        # Send email notification to bank
    
    def action_lc_opened(self):
        self.write({'state': 'opened'})
        # Send email notification to purchase team
    
    def action_shipment_notified(self):
        self.write({'state': 'shipment_notified'})
    
    def action_documents_submitted(self):
        self.write({'state': 'documents_submitted'})
    
    def action_accept(self):
        self.write({'state': 'accepted'})
    
    def action_pay(self):
        self.write({'state': 'paid'})
        # Create accounting entry
    
    def action_close(self):
        self.write({'state': 'closed'})
    
    def action_cancel(self):
        self.write({'state': 'cancelled'})
```

**B. LC Document Model (`lc_document.py`):**

```python
class LCDocument(models.Model):
    _name = 'lc.document'
    _description = 'LC Document'
    _order = 'document_date desc'
    
    lc_id = fields.Many2one('lc.management', string='LC', required=True, ondelete='cascade')
    document_type_id = fields.Many2one('lc.document.type', string='Document Type', required=True)
    name = fields.Char('Document Name', required=True)
    document_file = fields.Binary('File', required=True)
    document_filename = fields.Char('Filename')
    document_date = fields.Date('Document Date', default=fields.Date.today)
    notes = fields.Text('Notes')
```

**C. LC Costing Model (`lc_costing.py`):**

```python
class LCCosting(models.Model):
    _name = 'lc.costing'
    _description = 'LC Cost Component'
    
    lc_id = fields.Many2one('lc.management', string='LC', required=True, ondelete='cascade')
    cost_type = fields.Selection([
        ('opening_fee', 'LC Opening Fee'),
        ('amendment_fee', 'Amendment Fee'),
        ('negotiation_fee', 'Negotiation Fee'),
        ('acceptance_fee', 'Acceptance Fee'),
        ('retirement_fee', 'Retirement Fee'),
        ('interest', 'Interest'),
        ('commission', 'Commission'),
        ('swift', 'SWIFT Charges'),
        ('courier', 'Courier Charges'),
        ('stamp_duty', 'Stamp Duty'),
        ('other', 'Other')
    ], string='Cost Type', required=True)
    description = fields.Char('Description')
    amount = fields.Monetary('Amount', required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', related='lc_id.company_currency_id', string='Currency', readonly=True)
    date = fields.Date('Date', default=fields.Date.today)
```

#### 3.2.3 Views & UI

**LC Form View (lc_views.xml):**

```xml
<odoo>
    <record id="view_lc_form" model="ir.ui.view">
        <field name="name">lc.management.form</field>
        <field name="model">lc.management</field>
        <field name="arch" type="xml">
            <form string="Letter of Credit">
                <header>
                    <button name="action_submit_to_bank" string="Submit to Bank" type="object" states="application_prepared" class="btn-primary"/>
                    <button name="action_lc_opened" string="LC Opened" type="object" states="submitted" class="btn-primary"/>
                    <button name="action_shipment_notified" string="Shipment Notified" type="object" states="opened" class="btn-primary"/>
                    <button name="action_documents_submitted" string="Documents Submitted" type="object" states="shipment_notified" class="btn-primary"/>
                    <button name="action_accept" string="Accept" type="object" states="documents_submitted" class="btn-primary"/>
                    <button name="action_pay" string="Mark as Paid" type="object" states="payment_due" class="btn-primary"/>
                    <button name="action_close" string="Close LC" type="object" states="paid" class="btn-primary"/>
                    <button name="action_cancel" string="Cancel" type="object" states="draft,application_prepared" class="btn-secondary"/>
                    <field name="state" widget="statusbar" statusbar_visible="draft,application_prepared,submitted,opened,shipment_notified,documents_submitted,paid,closed"/>
                </header>
                <sheet>
                    <div class="oe_button_box" name="button_box">
                        <button name="action_view_amendments" type="object" class="oe_stat_button" icon="fa-edit">
                            <field name="amendment_count" widget="statbutton" string="Amendments"/>
                        </button>
                    </div>
                    
                    <!-- Alert Ribbon -->
                    <div class="alert alert-warning" attrs="{'invisible': [('is_expiry_alert', '=', False)]}" role="alert">
                        <strong>Expiry Alert!</strong> LC expiring in <field name="days_to_expiry"/> days.
                    </div>
                    <div class="alert alert-danger" attrs="{'invisible': [('is_payment_alert', '=', False)]}" role="alert">
                        <strong>Payment Due!</strong> Payment due in <field name="days_to_payment"/> days.
                    </div>
                    
                    <group>
                        <group string="LC Information">
                            <field name="name" readonly="1"/>
                            <field name="lc_type"/>
                            <field name="partner_id"/>
                            <field name="purchase_order_id"/>
                        </group>
                        <group string="Bank Information">
                            <field name="issuing_bank_id"/>
                            <field name="beneficiary_bank_id"/>
                        </group>
                    </group>
                    
                    <group>
                        <group string="LC Value">
                            <field name="lc_value"/>
                            <field name="currency_id"/>
                            <field name="exchange_rate"/>
                            <field name="lc_value_bdt"/>
                        </group>
                        <group string="Terms">
                            <field name="incoterm"/>
                            <field name="payment_terms"/>
                        </group>
                    </group>
                    
                    <group>
                        <group string="Important Dates">
                            <field name="application_date"/>
                            <field name="opening_date"/>
                            <field name="shipment_date"/>
                            <field name="expiry_date"/>
                            <field name="payment_date"/>
                        </group>
                        <group string="Ports">
                            <field name="port_of_loading"/>
                            <field name="port_of_discharge"/>
                        </group>
                    </group>
                    
                    <notebook>
                        <page string="Documents" name="documents">
                            <field name="document_ids">
                                <tree editable="bottom">
                                    <field name="document_type_id"/>
                                    <field name="name"/>
                                    <field name="document_file" filename="document_filename"/>
                                    <field name="document_filename" invisible="1"/>
                                    <field name="document_date"/>
                                    <field name="notes"/>
                                </tree>
                            </field>
                        </page>
                        
                        <page string="LC Costs" name="costs">
                            <field name="lc_cost_ids">
                                <tree editable="bottom">
                                    <field name="cost_type"/>
                                    <field name="description"/>
                                    <field name="amount"/>
                                    <field name="date"/>
                                </tree>
                            </field>
                            <group class="oe_subtotal_footer oe_right">
                                <field name="total_lc_cost" widget="monetary"/>
                            </group>
                        </page>
                        
                        <page string="Notes" name="notes">
                            <field name="notes" placeholder="Additional notes..."/>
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
</odoo>
```

---

## 4. Landing Cost Calculator Module

### 4.1 Functional Requirements

#### 4.1.1 Bangladesh Customs Duty Structure

**Duty Calculation Sequence:**

```
1. CIF Value = FOB + Freight + Insurance
2. Customs Duty (CD) = CIF × CD Rate (based on HS Code)
3. Regulatory Duty (RD) = CIF × RD Rate
4. Supplementary Duty (SD) = (CIF + CD + RD) × SD Rate
5. Assessable Value = CIF + CD + RD + SD
6. VAT = Assessable Value × 15%
7. Advance Income Tax (AIT) = Assessable Value × 5%
8. Advance Trade VAT (ATV) = Assessable Value × 4%
9. Other Costs = Bank Charges + C&F + Port + Transport
10. Total Landed Cost = CIF + CD + RD + SD + VAT + AIT + ATV + Other Costs
```

**CRITICAL:** Duties are calculated **sequentially**, not on CIF alone.

#### 4.1.2 Core Features

**A. HS Code Database:**

**HS Code Model:**
- HS Code (e.g., 3304.99.00 for baby wet wipes)
- Product Category
- Description
- CD Rate (%)
- RD Rate (%)
- SD Rate (%)
- VAT Rate (%) - Default 15%
- AIT Rate (%) - Default 5%
- ATV Rate (%) - Default 4%

**Pre-loaded HS Codes:**
- Baby care products (diapers, wet wipes, etc.)
- Adult care products (adult diapers, etc.)
- Household products (air fresheners, detergents, etc.)
- Food & beverage products

**User Can Add/Edit:**
- Add new HS codes
- Update duty rates (when government changes rates)

**B. Exchange Rate Integration:**

**Bangladesh Bank Integration:**
- Fetch daily exchange rates from Bangladesh Bank website
- Support major currencies (USD, EUR, GBP, JPY, etc.)
- Automatic daily update (scheduled action)
- Manual update option
- Historical rate tracking

**C. Landing Cost Calculation:**

**Input Fields:**
1. **LC Information:**
   - LC (link to LC Management module)
   - Supplier
   - LC Value
   - Currency
   - Exchange Rate

2. **Shipment Details:**
   - FOB Value (if incoterm is FOB)
   - CIF Value (if incoterm is CIF/CNF)
   - Freight Charges (if FOB)
   - Insurance (if FOB/CNF)
   - Product Lines (from PO)

3. **Customs Duties:**
   - HS Code (per product line)
   - Customs Duty (CD) Rate
   - Regulatory Duty (RD) Rate
   - Supplementary Duty (SD) Rate
   - VAT Rate
   - AIT Rate
   - ATV Rate

4. **Other Costs:**
   - LC Costs (from LC Management module)
   - C&F Agent Charges
   - Port Charges
   - Transport to Warehouse
   - Other Expenses

**Calculation Logic:**

```python
def calculate_landed_cost(self):
    # Step 1: Calculate CIF (if FOB)
    if self.incoterm == 'fob':
        cif_value = self.fob_value + self.freight + self.insurance
    else:
        cif_value = self.cif_value
    
    # Convert to BDT
    cif_bdt = cif_value * self.exchange_rate
    
    # Step 2: Calculate Customs Duty (CD)
    cd = cif_bdt * (self.cd_rate / 100)
    
    # Step 3: Calculate Regulatory Duty (RD)
    rd = cif_bdt * (self.rd_rate / 100)
    
    # Step 4: Calculate Supplementary Duty (SD)
    assessable_for_sd = cif_bdt + cd + rd
    sd = assessable_for_sd * (self.sd_rate / 100)
    
    # Step 5: Calculate Assessable Value
    assessable_value = cif_bdt + cd + rd + sd
    
    # Step 6: Calculate VAT
    vat = assessable_value * (self.vat_rate / 100)
    
    # Step 7: Calculate AIT
    ait = assessable_value * (self.ait_rate / 100)
    
    # Step 8: Calculate ATV
    atv = assessable_value * (self.atv_rate / 100)
    
    # Step 9: Total Duties and Taxes
    total_duties = cd + rd + sd + vat + ait + atv
    
    # Step 10: Other Costs
    other_costs = (
        self.lc_cost +
        self.cf_charges +
        self.port_charges +
        self.transport_charges +
        self.other_charges
    )
    
    # Step 11: Total Landed Cost
    total_landed_cost = cif_bdt + total_duties + other_costs
    
    return {
        'cif_bdt': cif_bdt,
        'cd': cd,
        'rd': rd,
        'sd': sd,
        'assessable_value': assessable_value,
        'vat': vat,
        'ait': ait,
        'atv': atv,
        'total_duties': total_duties,
        'other_costs': other_costs,
        'total_landed_cost': total_landed_cost
    }
```

**D. Cost Allocation:**

**Allocation Methods:**
1. **By Quantity:** Equal cost per unit
2. **By Value:** Proportional to product value
3. **By Weight:** Proportional to product weight

**Example (By Quantity):**
```
Total Landed Cost: BDT 1,746,091
Total Quantity: 5,000 units

Cost per Unit = BDT 1,746,091 / 5,000 = BDT 349.22

Product A (3,000 units): BDT 349.22 × 3,000 = BDT 1,047,660
Product B (2,000 units): BDT 349.22 × 2,000 = BDT 698,440
```

**E. Accounting Integration:**

**Journal Entries:**
```
Debit: Inventory (Product A)       BDT 1,047,660
Debit: Inventory (Product B)       BDT 698,440
Credit: Customs Duty Payable       BDT 174,900
Credit: Regulatory Duty Payable    BDT 34,980
Credit: VAT Payable                BDT 206,382
Credit: AIT Payable                BDT 68,794
Credit: ATV Payable                BDT 55,035
Credit: Bank (for other costs)     BDT 40,000
Credit: Accounts Payable (Supplier) BDT 1,166,000
```

---

### 4.2 Technical Implementation

#### 4.2.1 Module Structure

```
landing_cost/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── landing_cost.py          # Main landing cost model
│   ├── hs_code.py               # HS code database
│   ├── exchange_rate.py         # Exchange rate integration
│   └── landing_cost_line.py     # Product lines
├── views/
│   ├── landing_cost_views.xml
│   ├── hs_code_views.xml
│   ├── exchange_rate_views.xml
│   └── landing_cost_menu.xml
├── security/
│   ├── ir.model.access.csv
│   └── landing_cost_security.xml
├── data/
│   ├── hs_code_data.xml         # Pre-loaded HS codes
│   └── landing_cost_sequence.xml
├── reports/
│   ├── landing_cost_report.py
│   └── landing_cost_report_templates.xml
├── wizards/
│   └── landing_cost_allocation_wizard.py
└── static/
    └── description/
        └── icon.png
```

#### 4.2.2 Core Models

**A. Landing Cost Model (`landing_cost.py`):**

```python
class LandingCost(models.Model):
    _name = 'landing.cost'
    _description = 'Landing Cost Calculator'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    # Basic Info
    name = fields.Char('Reference', required=True, copy=False, readonly=True, default='New')
    lc_id = fields.Many2one('lc.management', string='LC', required=True)
    partner_id = fields.Many2one('res.partner', related='lc_id.partner_id', string='Supplier', store=True, readonly=True)
    purchase_order_id = fields.Many2one('purchase.order', related='lc_id.purchase_order_id', string='Purchase Order', store=True, readonly=True)
    
    # Incoterm & Values
    incoterm = fields.Selection(related='lc_id.incoterm', string='Incoterm', store=True, readonly=True)
    currency_id = fields.Many2one('res.currency', related='lc_id.currency_id', string='Currency', store=True, readonly=True)
    exchange_rate = fields.Float('Exchange Rate', digits=(12, 6), required=True)
    company_currency_id = fields.Many2one('res.currency', related='company_id.currency_id', string='Company Currency', readonly=True)
    
    fob_value = fields.Monetary('FOB Value', currency_field='currency_id', help="Free On Board value")
    freight = fields.Monetary('Freight', currency_field='currency_id')
    insurance = fields.Monetary('Insurance', currency_field='currency_id')
    cif_value = fields.Monetary('CIF Value', compute='_compute_cif_value', store=True, currency_field='currency_id')
    cif_value_bdt = fields.Monetary('CIF Value (BDT)', compute='_compute_cif_value_bdt', store=True, currency_field='company_currency_id')
    
    # Product Lines
    line_ids = fields.One2many('landing.cost.line', 'landing_cost_id', string='Product Lines')
    
    # Customs Duties (Weighted Average from Lines)
    cd_rate = fields.Float('Customs Duty Rate (%)', compute='_compute_duty_rates', store=True)
    rd_rate = fields.Float('Regulatory Duty Rate (%)', compute='_compute_duty_rates', store=True)
    sd_rate = fields.Float('Supplementary Duty Rate (%)', compute='_compute_duty_rates', store=True)
    vat_rate = fields.Float('VAT Rate (%)', default=15.0)
    ait_rate = fields.Float('AIT Rate (%)', default=5.0)
    atv_rate = fields.Float('ATV Rate (%)', default=4.0)
    
    # Calculated Duties
    cd_amount = fields.Monetary('Customs Duty (CD)', compute='_compute_duties', store=True, currency_field='company_currency_id')
    rd_amount = fields.Monetary('Regulatory Duty (RD)', compute='_compute_duties', store=True, currency_field='company_currency_id')
    sd_amount = fields.Monetary('Supplementary Duty (SD)', compute='_compute_duties', store=True, currency_field='company_currency_id')
    assessable_value = fields.Monetary('Assessable Value', compute='_compute_duties', store=True, currency_field='company_currency_id')
    vat_amount = fields.Monetary('VAT', compute='_compute_duties', store=True, currency_field='company_currency_id')
    ait_amount = fields.Monetary('AIT', compute='_compute_duties', store=True, currency_field='company_currency_id')
    atv_amount = fields.Monetary('ATV', compute='_compute_duties', store=True, currency_field='company_currency_id')
    total_duties = fields.Monetary('Total Duties & Taxes', compute='_compute_duties', store=True, currency_field='company_currency_id')
    
    # Other Costs
    lc_cost = fields.Monetary('LC Cost', related='lc_id.total_lc_cost', string='LC Costs', store=True, currency_field='company_currency_id')
    cf_charges = fields.Monetary('C&F Agent Charges', currency_field='company_currency_id')
    port_charges = fields.Monetary('Port Charges', currency_field='company_currency_id')
    transport_charges = fields.Monetary('Transport to Warehouse', currency_field='company_currency_id')
    other_charges = fields.Monetary('Other Charges', currency_field='company_currency_id')
    total_other_costs = fields.Monetary('Total Other Costs', compute='_compute_total_other_costs', store=True, currency_field='company_currency_id')
    
    # Total Landed Cost
    total_landed_cost = fields.Monetary('Total Landed Cost', compute='_compute_total_landed_cost', store=True, currency_field='company_currency_id')
    landed_cost_per_unit = fields.Monetary('Landed Cost per Unit', compute='_compute_landed_cost_per_unit', store=True, currency_field='company_currency_id')
    
    # Allocation
    allocation_method = fields.Selection([
        ('quantity', 'By Quantity'),
        ('value', 'By Value'),
        ('weight', 'By Weight')
    ], string='Allocation Method', default='quantity')
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('calculated', 'Calculated'),
        ('allocated', 'Allocated'),
        ('posted', 'Posted')
    ], string='Status', default='draft', tracking=True)
    
    # Other
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    date = fields.Date('Date', default=fields.Date.today)
    notes = fields.Text('Notes')
    
    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('landing.cost') or 'New'
        return super(LandingCost, self).create(vals)
    
    @api.depends('incoterm', 'fob_value', 'freight', 'insurance', 'cif_value')
    def _compute_cif_value(self):
        for rec in self:
            if rec.incoterm == 'fob':
                rec.cif_value = rec.fob_value + rec.freight + rec.insurance
            else:
                rec.cif_value = rec.cif_value
    
    @api.depends('cif_value', 'exchange_rate')
    def _compute_cif_value_bdt(self):
        for rec in self:
            rec.cif_value_bdt = rec.cif_value * rec.exchange_rate
    
    @api.depends('line_ids.cd_rate', 'line_ids.rd_rate', 'line_ids.sd_rate', 'line_ids.value')
    def _compute_duty_rates(self):
        for rec in self:
            total_value = sum(rec.line_ids.mapped('value'))
            if total_value > 0:
                rec.cd_rate = sum(line.cd_rate * line.value for line in rec.line_ids) / total_value
                rec.rd_rate = sum(line.rd_rate * line.value for line in rec.line_ids) / total_value
                rec.sd_rate = sum(line.sd_rate * line.value for line in rec.line_ids) / total_value
            else:
                rec.cd_rate = rec.rd_rate = rec.sd_rate = 0.0
    
    @api.depends('cif_value_bdt', 'cd_rate', 'rd_rate', 'sd_rate', 'vat_rate', 'ait_rate', 'atv_rate')
    def _compute_duties(self):
        for rec in self:
            # Step 1: Customs Duty (CD) on CIF
            rec.cd_amount = rec.cif_value_bdt * (rec.cd_rate / 100)
            
            # Step 2: Regulatory Duty (RD) on CIF
            rec.rd_amount = rec.cif_value_bdt * (rec.rd_rate / 100)
            
            # Step 3: Supplementary Duty (SD) on (CIF + CD + RD)
            assessable_for_sd = rec.cif_value_bdt + rec.cd_amount + rec.rd_amount
            rec.sd_amount = assessable_for_sd * (rec.sd_rate / 100)
            
            # Step 4: Assessable Value = CIF + CD + RD + SD
            rec.assessable_value = rec.cif_value_bdt + rec.cd_amount + rec.rd_amount + rec.sd_amount
            
            # Step 5: VAT on Assessable Value
            rec.vat_amount = rec.assessable_value * (rec.vat_rate / 100)
            
            # Step 6: AIT on Assessable Value
            rec.ait_amount = rec.assessable_value * (rec.ait_rate / 100)
            
            # Step 7: ATV on Assessable Value
            rec.atv_amount = rec.assessable_value * (rec.atv_rate / 100)
            
            # Step 8: Total Duties
            rec.total_duties = rec.cd_amount + rec.rd_amount + rec.sd_amount + rec.vat_amount + rec.ait_amount + rec.atv_amount
    
    @api.depends('lc_cost', 'cf_charges', 'port_charges', 'transport_charges', 'other_charges')
    def _compute_total_other_costs(self):
        for rec in self:
            rec.total_other_costs = rec.lc_cost + rec.cf_charges + rec.port_charges + rec.transport_charges + rec.other_charges
    
    @api.depends('cif_value_bdt', 'total_duties', 'total_other_costs')
    def _compute_total_landed_cost(self):
        for rec in self:
            rec.total_landed_cost = rec.cif_value_bdt + rec.total_duties + rec.total_other_costs
    
    @api.depends('total_landed_cost', 'line_ids.quantity')
    def _compute_landed_cost_per_unit(self):
        for rec in self:
            total_qty = sum(rec.line_ids.mapped('quantity'))
            if total_qty > 0:
                rec.landed_cost_per_unit = rec.total_landed_cost / total_qty
            else:
                rec.landed_cost_per_unit = 0.0
    
    def action_calculate(self):
        self.write({'state': 'calculated'})
    
    def action_allocate(self):
        # Allocate landed cost to product lines based on allocation method
        total_cost = self.total_landed_cost
        
        if self.allocation_method == 'quantity':
            total_qty = sum(self.line_ids.mapped('quantity'))
            for line in self.line_ids:
                line.allocated_cost = (line.quantity / total_qty) * total_cost if total_qty > 0 else 0
        elif self.allocation_method == 'value':
            total_value = sum(self.line_ids.mapped('value'))
            for line in self.line_ids:
                line.allocated_cost = (line.value / total_value) * total_cost if total_value > 0 else 0
        elif self.allocation_method == 'weight':
            total_weight = sum(self.line_ids.mapped('weight'))
            for line in self.line_ids:
                line.allocated_cost = (line.weight / total_weight) * total_cost if total_weight > 0 else 0
        
        self.write({'state': 'allocated'})
    
    def action_post(self):
        # Update product cost in inventory
        for line in self.line_ids:
            line.product_id.standard_price = line.unit_cost_with_landing
        
        # Create accounting entries
        self._create_accounting_entries()
        
        self.write({'state': 'posted'})
    
    def _create_accounting_entries(self):
        # Create journal entries for duties and taxes
        pass  # Implementation details
```

**B. HS Code Model (`hs_code.py`):**

```python
class HSCode(models.Model):
    _name = 'hs.code'
    _description = 'HS Code Database'
    _order = 'code'
    
    code = fields.Char('HS Code', required=True, index=True)
    name = fields.Char('Description', required=True)
    category_id = fields.Many2one('product.category', string='Product Category')
    cd_rate = fields.Float('Customs Duty (%)', required=True, default=0.0)
    rd_rate = fields.Float('Regulatory Duty (%)', required=True, default=0.0)
    sd_rate = fields.Float('Supplementary Duty (%)', required=True, default=0.0)
    vat_rate = fields.Float('VAT (%)', required=True, default=15.0)
    ait_rate = fields.Float('AIT (%)', required=True, default=5.0)
    atv_rate = fields.Float('ATV (%)', required=True, default=4.0)
    active = fields.Boolean('Active', default=True)
    notes = fields.Text('Notes')
```

---

## 5. Technical Architecture

### 5.1 System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                            │
│  Web Browser (Odoo UI) + Mobile Browser (Responsive)            │
└─────────────────────────────────────────────────────────────────┘
                                 │
┌─────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                             │
│  ┌────────────────┐  ┌────────────────────────────────────────┐ │
│  │ LC Management  │  │ Landing Cost Calculator                │ │
│  │ Module         │  │ Module                                 │ │
│  └────────────────┘  └────────────────────────────────────────┘ │
│             │                      │                             │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Core Odoo Modules (Purchase, Inventory, Accounting)    │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                                 │
┌─────────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                          │
│  - Sequential Duty Calculation                                   │
│  - Cost Allocation Algorithms                                    │
│  - Approval Workflows                                            │
│  - Alert Triggers                                                │
│  - Accounting Entry Generation                                   │
└─────────────────────────────────────────────────────────────────┘
                                 │
┌─────────────────────────────────────────────────────────────────┐
│                    DATA ACCESS LAYER                             │
│  Odoo ORM (Object-Relational Mapping)                           │
└─────────────────────────────────────────────────────────────────┘
                                 │
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE LAYER                                │
│  PostgreSQL 15+ (Single Database for All Modules)               │
└─────────────────────────────────────────────────────────────────┘
                                 │
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL INTEGRATIONS                         │
│  - Bangladesh Bank (Exchange Rates)                             │
│  - Email Server (SMTP for notifications)                        │
│  - SMS Gateway (for alerts)                                     │
└─────────────────────────────────────────────────────────────────┘
```

---

## 6. Database Schema

### 6.1 LC Management Tables

**lc_management:**
- id (PK)
- name (LC Number)
- lc_type
- partner_id (FK to res_partner)
- purchase_order_id (FK to purchase_order)
- issuing_bank_id (FK to res_bank)
- beneficiary_bank_id (FK to res_bank)
- lc_value
- currency_id (FK to res_currency)
- exchange_rate
- lc_value_bdt
- incoterm
- application_date
- opening_date
- shipment_date
- expiry_date
- payment_terms
- payment_date
- port_of_loading
- port_of_discharge
- state
- total_lc_cost
- company_id (FK to res_company)
- notes
- create_date
- write_date

**lc_document:**
- id (PK)
- lc_id (FK to lc_management)
- document_type_id (FK to lc_document_type)
- name
- document_file (Binary)
- document_filename
- document_date
- notes

**lc_costing:**
- id (PK)
- lc_id (FK to lc_management)
- cost_type
- description
- amount
- date

**lc_amendment:**
- id (PK)
- lc_id (FK to lc_management)
- amendment_date
- amendment_type
- old_value
- new_value
- reason
- state

### 6.2 Landing Cost Tables

**landing_cost:**
- id (PK)
- name (Reference)
- lc_id (FK to lc_management)
- partner_id (FK to res_partner)
- purchase_order_id (FK to purchase_order)
- incoterm
- currency_id (FK to res_currency)
- exchange_rate
- fob_value
- freight
- insurance
- cif_value
- cif_value_bdt
- cd_rate, rd_rate, sd_rate, vat_rate, ait_rate, atv_rate
- cd_amount, rd_amount, sd_amount, vat_amount, ait_amount, atv_amount
- assessable_value
- total_duties
- lc_cost, cf_charges, port_charges, transport_charges, other_charges
- total_other_costs
- total_landed_cost
- landed_cost_per_unit
- allocation_method
- state
- company_id (FK to res_company)
- date
- notes

**landing_cost_line:**
- id (PK)
- landing_cost_id (FK to landing_cost)
- product_id (FK to product_product)
- hs_code_id (FK to hs_code)
- quantity
- uom_id (FK to uom_uom)
- weight
- unit_price
- value
- cd_rate, rd_rate, sd_rate
- allocated_cost
- unit_cost_with_landing

**hs_code:**
- id (PK)
- code (HS Code)
- name (Description)
- category_id (FK to product_category)
- cd_rate, rd_rate, sd_rate, vat_rate, ait_rate, atv_rate
- active
- notes

---

## 7. User Interface Design

### 7.1 LC Management Dashboard

**Key Widgets:**
1. **LC Status Pie Chart** - Distribution of LCs by state
2. **Expiry Alert List** - LCs expiring in next 30/60/90 days
3. **Payment Due List** - LCs with payment due in next 30 days
4. **LC Value by Supplier (Bar Chart)**
5. **Monthly LC Trend (Line Chart)**

### 7.2 Landing Cost Calculator UI

**Step-by-Step Wizard:**
1. **Step 1:** Select LC
2. **Step 2:** Enter shipment details (FOB/CIF, freight, insurance)
3. **Step 3:** Add product lines with HS codes
4. **Step 4:** Review calculated duties
5. **Step 5:** Enter other costs (C&F, port, transport)
6. **Step 6:** Review total landed cost
7. **Step 7:** Allocate to products
8. **Step 8:** Post to accounting

---

## 8. Workflows & Business Logic

### 8.1 LC Workflow

```
Draft
  ↓ (Prepare Application)
Application Prepared
  ↓ (Submit to Bank)
Submitted to Bank
  ↓ (Bank Confirms Opening)
LC Opened
  ↓ (Supplier Ships)
Shipment Notified
  ↓ (Submit Documents)
Documents Submitted
  ↓ (For Usance LC: Accept)
Accepted
  ↓ (Payment Date Approaches)
Payment Due
  ↓ (Make Payment)
Paid
  ↓ (Close LC)
Closed
```

### 8.2 Landing Cost Workflow

```
Draft
  ↓ (Enter Shipment Details)
Draft (with CIF calculated)
  ↓ (Calculate Duties)
Calculated
  ↓ (Allocate to Products)
Allocated
  ↓ (Post to Accounting)
Posted
```

---

## 9. Integration Points

### 9.1 LC Management Integrations

**With Purchase Module:**
- Create LC from Purchase Order
- Link PO to LC
- Update PO status when LC opened

**With Landing Cost Module:**
- Pass LC costs to Landing Cost
- Link LC to Landing Cost record

**With Inventory Module:**
- Receive goods from LC
- Link GRN to LC

**With Accounting Module:**
- Create journal entries for LC costs
- Track LC payments

### 9.2 Landing Cost Integrations

**With LC Management:**
- Fetch LC costs
- Link to LC record

**With Purchase Module:**
- Allocate landed cost to PO lines
- Update product cost

**With Inventory Module:**
- Update product standard price
- Affect stock valuation

**With Accounting Module:**
- Create journal entries for duties and taxes
- Post landed cost to inventory account

---

## 10. Reports & Analytics

### 10.1 LC Management Reports

1. **LC Summary Report:**
   - List of all LCs with key details
   - Filter by date, supplier, bank, status
   - Export to PDF/Excel

2. **LC Aging Report:**
   - LCs by expiry date
   - Grouped by 0-30, 31-60, 61-90, 90+ days

3. **LC Cost Analysis:**
   - LC costs by type (opening fee, interest, etc.)
   - Comparison across LCs
   - Trends over time

4. **Bank-wise LC Report:**
   - LCs by bank
   - Total LC value per bank
   - Average LC processing time per bank

### 10.2 Landing Cost Reports

1. **Landed Cost Summary:**
   - Total landed cost per LC
   - Breakdown by component (CIF, duties, other costs)
   - Export to PDF/Excel

2. **Duty Analysis:**
   - Duties paid (CD, RD, SD, VAT, AIT, ATV)
   - Trends over time
   - Duty rate changes impact

3. **Product-wise Landed Cost:**
   - Landed cost per product
   - Unit cost with landing cost
   - Margin analysis

4. **Landed Cost vs Budget:**
   - Actual vs estimated landed cost
   - Variance analysis

---

## 11. Development Plan

### 11.1 Sprint Breakdown (16 Weeks Total)

**Sprint 1-2: LC Management Foundation (2 weeks)**
- Setup module structure
- Create models (LC, LC Document, LC Costing)
- Basic CRUD operations
- Sequence for LC numbers

**Sprint 3-4: LC Workflow & Views (2 weeks)**
- State management (draft → closed)
- Form, list, kanban views
- Document upload functionality
- LC cost calculation

**Sprint 5-6: LC Alerts & Dashboard (2 weeks)**
- Alert logic (expiry, payment due)
- Email/SMS notifications
- Dashboard with charts
- Reports (LC summary, aging)

**Sprint 7-8: LC Amendment & Advanced Features (2 weeks)**
- Amendment workflow
- Approval workflow
- Integration with Purchase module
- Testing and refinement

**Sprint 9-10: Landing Cost Foundation (2 weeks)**
- Setup module structure
- Create models (Landing Cost, Landing Cost Line, HS Code)
- HS code database (pre-load data)
- Exchange rate integration (Bangladesh Bank)

**Sprint 11-12: Landing Cost Calculation (2 weeks)**
- Sequential duty calculation logic
- CIF calculation
- Assessable value calculation
- Total landed cost calculation
- Form and list views

**Sprint 13-14: Landing Cost Allocation & Accounting (2 weeks)**
- Cost allocation (by quantity, value, weight)
- Update product cost
- Accounting entry generation
- Integration with Inventory and Accounting modules

**Sprint 15-16: Integration, Testing & Deployment (2 weeks)**
- Integration testing (LC + Landing Cost + Purchase + Inventory + Accounting)
- User acceptance testing (UAT)
- Bug fixes
- Documentation (user manual)
- Deployment to production

---

## 12. Testing Strategy

### 12.1 Unit Testing

**Test Coverage:**
- LC creation and state transitions
- LC cost calculation
- Alert triggers (expiry, payment due)
- Landing cost calculation (sequential duties)
- Cost allocation algorithms
- Accounting entry generation

**Tools:**
- Python unittest
- Odoo test framework

**Target:** 90%+ code coverage

### 12.2 Integration Testing

**Test Scenarios:**
1. **LC to Landing Cost Flow:**
   - Create LC
   - Open LC
   - Calculate landing cost
   - Allocate to products
   - Post to accounting
   - Verify product cost updated

2. **LC to Inventory Flow:**
   - Create LC
   - Receive goods from LC
   - Verify inventory updated with landed cost

3. **Landing Cost Accuracy:**
   - Test sequential duty calculation
   - Compare with manual calculation
   - Verify 95%+ accuracy

**Tools:**
- Selenium (for UI testing)
- Odoo integration test framework

### 12.3 User Acceptance Testing (UAT)

**Test Cases:**
1. **LC Officer:**
   - Create LC
   - Upload documents
   - Track LC status
   - Generate reports

2. **Finance Team:**
   - Review LC costs
   - Calculate landing cost
   - Verify accounting entries
   - Generate financial reports

3. **Purchase Team:**
   - Link LC to PO
   - Track shipment
   - Verify landed cost allocated to PO

**Acceptance Criteria:**
- 95%+ user satisfaction
- <5 critical bugs
- All workflows functional

---

## 13. Deployment & Support

### 13.1 Deployment Plan

**Pre-Deployment:**
1. **Data Migration:**
   - Migrate existing LC data from Excel
   - Migrate HS code database
   - Migrate historical exchange rates

2. **Training:**
   - LC Officer training (2 days)
   - Finance team training (1 day)
   - Purchase team training (1 day)

**Deployment:**
1. **Install Modules:**
   - Install LC Management module
   - Install Landing Cost Calculator module
   - Configure settings

2. **Initial Setup:**
   - Create LC sequences
   - Upload HS code database
   - Configure banks
   - Set up document types

3. **Go-Live:**
   - Parallel run (2 weeks)
   - Monitor and support
   - Issue resolution

**Post-Deployment:**
1. **Hyper-Care Support (4 weeks):**
   - Dedicated support team
   - Response within 2 hours for critical issues
   - Daily check-ins with users

2. **Stabilization (4 weeks):**
   - Monitor system performance
   - Collect user feedback
   - Implement minor enhancements

### 13.2 Support Plan

**Tier 1: User Support**
- Help desk for user queries
- Training refreshers
- User documentation

**Tier 2: Technical Support**
- Bug fixes
- Performance optimization
- Module updates

**Tier 3: Enhancement Support**
- New features based on user feedback
- Integration with new systems
- Custom reports

**Support SLA:**
- Critical issues: 4 hours response, 24 hours resolution
- High issues: 8 hours response, 3 days resolution
- Medium issues: 1 day response, 1 week resolution
- Low issues: 2 days response, 2 weeks resolution

---

## Conclusion

The **LC Management** and **Landing Cost Calculator** custom modules are critical for Smart Distribution's import operations, representing **~70% of their revenue**. These modules will:

✅ **Automate LC Processing** - 60% faster (7 days → 3 days)  
✅ **Ensure Accurate Landed Costs** - 95%+ accuracy (vs 70% manual)  
✅ **Provide Real-Time Visibility** - Dashboard, alerts, reports  
✅ **Integrate Seamlessly** - With Purchase, Inventory, Accounting  
✅ **Save Costs** - BDT 4M/year (labor, penalties, better pricing)  

**Development:**
- **Timeline:** 16 weeks (4 months)
- **Approach:** Agile, solo developer
- **Technology:** Python, Odoo 19 CE, PostgreSQL
- **Quality:** 90%+ test coverage, UAT before deployment

**Investment:** BDT 1.2M (custom development)  
**Annual Benefit:** BDT 4M  
**ROI:** 333% in Year 1

These custom modules, combined with the core UniERP Ver 19.00 platform, will transform Smart Distribution's import operations and drive significant business value.

---

*Document Version 1.0 | January 1, 2026*  
*© 2026 Unisoft Solutions. All rights reserved.*
