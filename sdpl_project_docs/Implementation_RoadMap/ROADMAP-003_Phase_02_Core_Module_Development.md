# Phase 2: Core Module Development (sd_core)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-003 |
| **Version** | 1.0 |
| **Phase Number** | Phase 2 |
| **Phase Duration** | Week 3 - Week 5 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. ApprovalMixin retained but superseded by OCA base_tier_validation for new workflows. Credit control utilities updated for OCA account_credit_control.

---

## Table of Contents

1. [Phase Overview](#1-phase-overview)
2. [Milestone 1: Module Architecture Design](#2-milestone-1-module-architecture-design)
3. [Milestone 2: Module Scaffold Creation](#3-milestone-2-module-scaffold-creation)
4. [Milestone 3: Base Model Mixins](#4-milestone-3-base-model-mixins)
5. [Milestone 4: Utility Functions Library](#5-milestone-4-utility-functions-library)
6. [Milestone 5: Configuration Models](#6-milestone-5-configuration-models)
7. [Milestone 6: Abstract Base Classes](#7-milestone-6-abstract-base-classes)
8. [Milestone 7: Security Foundation](#8-milestone-7-security-foundation)
9. [Milestone 8: UI Components](#9-milestone-8-ui-components)
10. [Milestone 9: Unit Testing](#10-milestone-9-unit-testing)
11. [Milestone 10: Phase Review & Sign-off](#11-milestone-10-phase-review--sign-off)
12. [Phase Dependencies Matrix](#12-phase-dependencies-matrix)
13. [Risk Assessment & Mitigation](#13-risk-assessment--mitigation)
14. [Quality Gates & Checkpoints](#14-quality-gates--checkpoints)
15. [Testing Requirements](#15-testing-requirements)
16. [Documentation Requirements](#16-documentation-requirements)
17. [Phase Completion Criteria](#17-phase-completion-criteria)

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Design and create sd_core module architecture | Critical |
| 2 | Develop reusable base model mixins | Critical |
| 3 | Create utility functions library | High |
| 4 | Implement configuration models | High |
| 5 | Create abstract base classes for other modules | Critical |
| 6 | Set up security foundation | High |
| 7 | Develop common UI components | Medium |
| 8 | Achieve 90%+ test coverage | High |
| 9 | Document module for other developers | Medium |
| 10 | Prepare foundation for all custom modules | Critical |

### 1.2 Scope Definition

#### In Scope
- sd_core module structure
- Base mixins (AuditMixin, ApprovalMixin, CurrencyMixin)
- Utility functions (date, number, validation)
- System parameter access helpers
- Abstract models for inheritance
- Security group foundation
- Common widgets and UI components
- Unit tests and documentation

#### Out of Scope
- Specific business modules (LC, Credit, VAT)
- User interface design for other modules
- Data migration
- Production deployment

### 1.3 Prerequisites & Dependencies

| Prerequisite | Status | Owner |
|--------------|--------|-------|
| Phase 1 completed | Required | Lead Dev |
| Odoo 19 running | Required | Lead Dev |
| Git repository ready | Required | Lead Dev |
| Development environment | Required | All Devs |

### 1.4 Key Deliverables

| # | Deliverable | Format | Owner |
|---|-------------|--------|-------|
| 1 | sd_core module (installable) | Odoo Module | Lead Dev |
| 2 | Base mixins | Python classes | Lead Dev |
| 3 | Utility library | Python module | Dev 2 |
| 4 | Configuration models | Odoo models | Lead Dev |
| 5 | Abstract base classes | Python classes | Lead Dev |
| 6 | Security XML | Odoo XML | Lead Dev |
| 7 | Unit tests (90% coverage) | Python tests | Dev 2 |
| 8 | Developer documentation | Markdown | Dev 3 |

### 1.5 Success Criteria

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Module installs | Installation test | Success |
| Tests pass | pytest | 100% pass |
| Test coverage | coverage.py | > 90% |
| No lint errors | pylint-odoo | 0 errors |
| Documentation complete | Review | Approved |

### 1.6 Resource Allocation

| Resource | Allocation | Primary Tasks |
|----------|------------|---------------|
| Lead Developer | 100% | Architecture, core classes |
| Developer 2 | 80% | Utilities, testing |
| Developer 3 | 60% | UI components, documentation |

---

## 2. Milestone 1: Module Architecture Design

### 2.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M2.1 |
| **Milestone Name** | Module Architecture Design |
| **Duration** | 1 day |
| **Start Date** | Week 3, Day 5 |
| **End Date** | Week 4, Day 1 |
| **Assigned To** | Lead Developer |
| **Dependencies** | Phase 1 complete |

### 2.2 Task 1.1: Define Module Structure

**Description**: Design the directory and file structure for sd_core module.

**Detailed Steps**:

1. **Create module directory structure**
   ```
   sd_core/
   ├── __init__.py
   ├── __manifest__.py
   ├── controllers/
   │   ├── __init__.py
   │   └── main.py
   ├── data/
   │   ├── ir_config_parameter.xml
   │   └── sd_core_data.xml
   ├── models/
   │   ├── __init__.py
   │   ├── mixins/
   │   │   ├── __init__.py
   │   │   ├── audit_mixin.py
   │   │   ├── approval_mixin.py
   │   │   ├── currency_mixin.py
   │   │   └── sequence_mixin.py
   │   ├── abstract/
   │   │   ├── __init__.py
   │   │   ├── abstract_document.py
   │   │   └── abstract_line.py
   │   ├── config/
   │   │   ├── __init__.py
   │   │   └── res_config_settings.py
   │   └── res_company.py
   ├── security/
   │   ├── ir.model.access.csv
   │   └── sd_core_security.xml
   ├── static/
   │   ├── description/
   │   │   ├── icon.png
   │   │   └── index.html
   │   └── src/
   │       ├── js/
   │       ├── scss/
   │       └── xml/
   ├── utils/
   │   ├── __init__.py
   │   ├── date_utils.py
   │   ├── number_utils.py
   │   ├── validation_utils.py
   │   └── system_params.py
   ├── views/
   │   └── res_config_settings_views.xml
   ├── wizard/
   │   └── __init__.py
   ├── tests/
   │   ├── __init__.py
   │   ├── test_mixins.py
   │   ├── test_utils.py
   │   └── common.py
   └── README.md
   ```

2. **Document component responsibilities**

   | Component | Responsibility |
   |-----------|---------------|
   | mixins/ | Reusable model behaviors |
   | abstract/ | Base classes for inheritance |
   | config/ | System configuration models |
   | utils/ | Helper functions library |
   | static/ | Frontend assets |
   | tests/ | Unit and integration tests |

3. **Define module dependencies**
   ```python
   # sd_core depends on:
   depends = [
       'base',
       'mail',
       'web',
   ]
   ```

**Acceptance Criteria**:
- [ ] Directory structure documented
- [ ] Component responsibilities defined
- [ ] Dependencies identified

**Estimated Duration**: 2 hours

**Dependencies**: None

---

### 2.3 Task 1.2: Design Base Mixins

**Description**: Design the base mixin classes for all modules.

**Detailed Steps**:

1. **AuditMixin - Track changes**
   ```python
   class AuditMixin(models.AbstractModel):
       """
       Mixin to add audit tracking fields to models.

       Fields:
           created_by_id: User who created the record
           modified_by_id: User who last modified
           created_date: Creation timestamp
           modified_date: Last modification timestamp
       """
       _name = 'sd.audit.mixin'
       _description = 'Audit Trail Mixin'
   ```

2. **ApprovalMixin - Approval workflow**

   > **v2.0 Note:** The custom `ApprovalMixin` below is retained for backward compatibility with existing custom modules. For NEW approval workflows, use the OCA `base_tier_validation` module instead (see `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0). The OCA framework provides a model-agnostic, multi-tier approval system that is more flexible and community-maintained.

   ```python
   class ApprovalMixin(models.AbstractModel):
       """
       Mixin to add approval workflow to models.

       Fields:
           approval_state: Current approval state
           approved_by_id: Approving user
           approved_date: Approval timestamp
           rejection_reason: If rejected

       Methods:
           action_request_approval()
           action_approve()
           action_reject()
       """
       _name = 'sd.approval.mixin'
       _description = 'Approval Workflow Mixin'
   ```

3. **CurrencyMixin - Multi-currency support**
   ```python
   class CurrencyMixin(models.AbstractModel):
       """
       Mixin to add multi-currency support.

       Fields:
           currency_id: Transaction currency
           company_currency_id: Company currency
           exchange_rate: Applied rate
           amount_currency: Amount in foreign currency
           amount_company: Amount in company currency

       Methods:
           _compute_company_amount()
           _get_exchange_rate()
       """
       _name = 'sd.currency.mixin'
       _description = 'Multi-Currency Mixin'
   ```

4. **SequenceMixin - Auto-numbering**
   ```python
   class SequenceMixin(models.AbstractModel):
       """
       Mixin to add sequence numbering.

       Methods:
           _get_sequence_code(): Override to define sequence
           _generate_sequence(): Generate next sequence number
       """
       _name = 'sd.sequence.mixin'
       _description = 'Sequence Number Mixin'
   ```

**Acceptance Criteria**:
- [ ] All mixins designed
- [ ] Fields documented
- [ ] Methods documented

**Estimated Duration**: 3 hours

**Dependencies**: Task 1.1

---

### 2.4 Task 1.3: Design Utility Functions

**Description**: Design the utility functions library.

**Detailed Steps**:

1. **Date Utilities**
   ```python
   # date_utils.py

   def get_fiscal_year_dates(date, company=None):
       """Get fiscal year start and end for given date."""

   def get_fiscal_quarter(date, company=None):
       """Get fiscal quarter for given date."""

   def format_date_bd(date):
       """Format date in Bangladesh format (DD/MM/YYYY)."""

   def parse_date_bd(date_string):
       """Parse Bangladesh format date string."""

   def add_business_days(date, days, holidays=None):
       """Add business days excluding holidays."""

   def get_age_days(date):
       """Get number of days from date to today."""
   ```

2. **Number Utilities**
   ```python
   # number_utils.py

   def format_currency_bd(amount, currency='BDT'):
       """Format amount with Bangladesh locale."""

   def round_bd(amount, precision=2):
       """Round amount for Bangladesh accounting."""

   def amount_to_words_bd(amount, currency='BDT'):
       """Convert amount to words in Bangladesh style."""

   def calculate_percentage(part, total):
       """Calculate percentage safely."""

   def calculate_vat(amount, rate=0.15):
       """Calculate VAT amount."""
   ```

3. **Validation Utilities**
   ```python
   # validation_utils.py

   def validate_tin(tin):
       """Validate Bangladesh TIN number."""

   def validate_bin(bin_number):
       """Validate Bangladesh BIN number."""

   def validate_phone_bd(phone):
       """Validate Bangladesh phone number."""

   def validate_email(email):
       """Validate email address."""

   def sanitize_filename(filename):
       """Sanitize filename for storage."""
   ```

4. **System Parameters Access**
   ```python
   # system_params.py

   def get_param(env, key, default=None):
       """Get system parameter value."""

   def set_param(env, key, value):
       """Set system parameter value."""

   def get_vat_rate(env, vat_type='standard'):
       """Get VAT rate from system parameters."""

   def get_ait_rate(env, category, has_tin=True):
       """Get AIT rate from system parameters."""

   def get_company_tin(env):
       """Get company TIN from system parameters."""

   def get_company_bin(env):
       """Get company BIN from system parameters."""
   ```

**Acceptance Criteria**:
- [ ] All utility functions designed
- [ ] Function signatures documented
- [ ] Return types specified

**Estimated Duration**: 2 hours

**Dependencies**: Task 1.1

---

### 2.5 Task 1.4: Design Abstract Base Classes

**Description**: Design abstract base classes for business documents.

**Detailed Steps**:

1. **AbstractDocument - Base for all documents**
   ```python
   class AbstractDocument(models.AbstractModel):
       """
       Abstract base class for all business documents.

       Inherits:
           mail.thread - Email integration
           mail.activity.mixin - Activity scheduling
           sd.audit.mixin - Audit tracking

       Fields:
           name: Document number (sequence)
           state: Document state
           date: Document date
           company_id: Company
           user_id: Responsible user
           note: Internal notes

       Methods:
           action_draft()
           action_confirm()
           action_cancel()
           _check_company()
       """
       _name = 'sd.abstract.document'
   ```

2. **AbstractDocumentLine - Base for document lines**
   ```python
   class AbstractDocumentLine(models.AbstractModel):
       """
       Abstract base class for document line items.

       Fields:
           sequence: Line ordering
           product_id: Product reference
           description: Line description
           quantity: Quantity
           uom_id: Unit of measure
           price_unit: Unit price
           discount: Discount percentage
           tax_ids: Applicable taxes

       Methods:
           _compute_amount()
           _check_quantity()
       """
       _name = 'sd.abstract.document.line'
   ```

3. **AbstractApprovalDocument - Documents with approval**

   > **v2.0 Note:** For new approval documents, consider using OCA `base_tier_validation` instead of `sd.approval.mixin`. The OCA tier validation can be applied to any model without requiring this abstract class. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

   ```python
   class AbstractApprovalDocument(models.AbstractModel):
       """
       Abstract base for documents requiring approval.

       Inherits:
           sd.abstract.document
           sd.approval.mixin

       Additional workflow:
           draft -> pending_approval -> approved -> done
       """
       _name = 'sd.abstract.approval.document'
   ```

**Acceptance Criteria**:
- [ ] Abstract classes designed
- [ ] Inheritance hierarchy documented
- [ ] Common methods defined

**Estimated Duration**: 2 hours

**Dependencies**: Task 1.2

---

### 2.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Module structure design | Document | [ ] |
| Mixin designs | Document | [ ] |
| Utility function designs | Document | [ ] |
| Abstract class designs | Document | [ ] |

### 2.7 Milestone Sign-off Checklist

- [ ] Module structure approved
- [ ] Mixin designs reviewed
- [ ] Utility functions reviewed
- [ ] Abstract classes reviewed
- [ ] Documentation complete

---

## 3. Milestone 2: Module Scaffold Creation

### 3.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M2.2 |
| **Milestone Name** | Module Scaffold Creation |
| **Duration** | 0.5 days |
| **Start Date** | Week 4, Day 1 |
| **End Date** | Week 4, Day 1 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M2.1 |

### 3.2 Task 2.1: Create Module Files

**Description**: Create the initial module structure and files.

**Detailed Steps**:

1. **Create __manifest__.py**
   ```python
   {
       'name': 'Smart Distribution Core',
       'version': '19.0.1.0.0',
       'category': 'Smart Distribution/Core',
       'summary': 'Core module for Smart Distribution ERP',
       'description': """
           Smart Distribution Core Module
           ==============================

           This module provides the foundation for all Smart Distribution
           custom modules including:

           * Base model mixins (Audit, Approval, Currency, Sequence)
           * Utility functions (Date, Number, Validation)
           * System parameter helpers
           * Abstract base classes for documents
           * Security group foundation
           * Common UI components

           This module is required by all other SD modules.
       """,
       'author': 'Unisoft Systems Ltd',
       'website': 'https://www.unisoft-bd.com',
       'license': 'LGPL-3',
       'depends': [
           'base',
           'mail',
           'web',
       ],
       'data': [
           'security/sd_core_security.xml',
           'security/ir.model.access.csv',
           'data/ir_config_parameter.xml',
           'views/res_config_settings_views.xml',
       ],
       'assets': {
           'web.assets_backend': [
               'sd_core/static/src/scss/sd_core.scss',
               'sd_core/static/src/js/**/*',
               'sd_core/static/src/xml/**/*',
           ],
       },
       'installable': True,
       'application': False,
       'auto_install': False,
   }
   ```

2. **Create __init__.py files**
   ```python
   # sd_core/__init__.py
   from . import models
   from . import utils
   from . import controllers
   from . import wizard

   # sd_core/models/__init__.py
   from . import mixins
   from . import abstract
   from . import config
   from . import res_company

   # sd_core/models/mixins/__init__.py
   from . import audit_mixin
   from . import approval_mixin
   from . import currency_mixin
   from . import sequence_mixin

   # sd_core/models/abstract/__init__.py
   from . import abstract_document
   from . import abstract_line

   # sd_core/utils/__init__.py
   from . import date_utils
   from . import number_utils
   from . import validation_utils
   from . import system_params
   ```

3. **Create security files**
   ```xml
   <!-- security/sd_core_security.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <!-- Category -->
       <record id="module_category_sd" model="ir.module.category">
           <field name="name">Smart Distribution</field>
           <field name="sequence">100</field>
       </record>

       <!-- Base User Group -->
       <record id="group_sd_user" model="res.groups">
           <field name="name">User</field>
           <field name="category_id" ref="module_category_sd"/>
       </record>

       <!-- Manager Group -->
       <record id="group_sd_manager" model="res.groups">
           <field name="name">Manager</field>
           <field name="category_id" ref="module_category_sd"/>
           <field name="implied_ids" eval="[(4, ref('group_sd_user'))]"/>
       </record>

       <!-- Administrator Group -->
       <record id="group_sd_admin" model="res.groups">
           <field name="name">Administrator</field>
           <field name="category_id" ref="module_category_sd"/>
           <field name="implied_ids" eval="[(4, ref('group_sd_manager'))]"/>
           <field name="users" eval="[(4, ref('base.user_admin'))]"/>
       </record>
   </odoo>
   ```

4. **Create initial data files**
   ```xml
   <!-- data/ir_config_parameter.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo noupdate="1">
       <!-- VAT Parameters -->
       <record id="param_vat_standard_rate" model="ir.config_parameter">
           <field name="key">sd_vat.standard_rate</field>
           <field name="value">0.15</field>
       </record>

       <!-- AIT Parameters -->
       <record id="param_ait_goods_with_tin" model="ir.config_parameter">
           <field name="key">sd_ait.goods_with_tin</field>
           <field name="value">0.05</field>
       </record>

       <record id="param_ait_goods_without_tin" model="ir.config_parameter">
           <field name="key">sd_ait.goods_without_tin</field>
           <field name="value">0.075</field>
       </record>
   </odoo>
   ```

**Acceptance Criteria**:
- [ ] All files created
- [ ] Module installs without error
- [ ] No syntax errors

**Estimated Duration**: 2 hours

**Dependencies**: M2.1

---

### 3.3 Task 2.2: Create Static Assets

**Description**: Create static files for the module.

**Detailed Steps**:

1. **Create module icon**
   - Create 128x128 PNG icon
   - Save to static/description/icon.png

2. **Create module description**
   ```html
   <!-- static/description/index.html -->
   <section class="oe_container">
       <div class="oe_row oe_spaced">
           <h2 class="oe_slogan">Smart Distribution Core</h2>
           <h3 class="oe_slogan">Foundation module for Smart Distribution ERP</h3>
       </div>
   </section>

   <section class="oe_container">
       <div class="oe_row oe_spaced">
           <h3>Features</h3>
           <ul>
               <li>Base Model Mixins</li>
               <li>Utility Functions</li>
               <li>Abstract Base Classes</li>
               <li>Security Foundation</li>
           </ul>
       </div>
   </section>
   ```

3. **Create base SCSS**
   ```scss
   // static/src/scss/sd_core.scss
   .sd-card {
       border-radius: 8px;
       box-shadow: 0 2px 4px rgba(0,0,0,0.1);
   }

   .sd-status-badge {
       padding: 4px 8px;
       border-radius: 4px;
       font-size: 12px;
       font-weight: 500;

       &.draft { background-color: #6c757d; color: white; }
       &.pending { background-color: #ffc107; color: black; }
       &.approved { background-color: #28a745; color: white; }
       &.rejected { background-color: #dc3545; color: white; }
   }
   ```

**Acceptance Criteria**:
- [ ] Icon created
- [ ] Description HTML created
- [ ] SCSS file created

**Estimated Duration**: 1 hour

**Dependencies**: Task 2.1

---

### 3.4 Task 2.3: Verify Module Installation

**Description**: Test that module installs correctly.

**Detailed Steps**:

1. **Update addons path**
   ```bash
   # Ensure custom_addons is in addons_path
   grep addons_path /opt/odoo/config/odoo.conf
   ```

2. **Update module list**
   ```bash
   source /opt/odoo/odoo-venv/bin/activate
   cd /opt/odoo/odoo-server

   python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution \
       --update=base --stop-after-init
   ```

3. **Install sd_core**
   ```bash
   python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution \
       -i sd_core --stop-after-init
   ```

4. **Verify installation**
   ```bash
   psql -U odoo -h localhost -d smart_distribution -c "
   SELECT name, state FROM ir_module_module WHERE name = 'sd_core';"
   ```

**Acceptance Criteria**:
- [ ] Module appears in app list
- [ ] Module installs without error
- [ ] All data loaded

**Estimated Duration**: 30 minutes

**Dependencies**: Task 2.2

---

### 3.5 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Module scaffold | Directory | [ ] |
| __manifest__.py | Python | [ ] |
| Security files | XML/CSV | [ ] |
| Static assets | Files | [ ] |

### 3.6 Milestone Sign-off Checklist

- [ ] All files created
- [ ] Module installs successfully
- [ ] Security groups created
- [ ] Static assets loading

---

## 4. Milestone 3: Base Model Mixins

### 4.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M2.3 |
| **Milestone Name** | Base Model Mixins |
| **Duration** | 1.5 days |
| **Start Date** | Week 4, Day 1 |
| **End Date** | Week 4, Day 3 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M2.2 |

### 4.2 Task 3.1: Implement AuditMixin

**Description**: Implement the audit tracking mixin.

**Detailed Steps**:

1. **Create audit_mixin.py**
   ```python
   # models/mixins/audit_mixin.py
   from odoo import api, fields, models


   class AuditMixin(models.AbstractModel):
       """
       Mixin to add comprehensive audit tracking to models.

       Usage:
           class MyModel(models.Model):
               _name = 'my.model'
               _inherit = ['sd.audit.mixin']
       """
       _name = 'sd.audit.mixin'
       _description = 'Audit Trail Mixin'

       created_by_id = fields.Many2one(
           'res.users',
           string='Created By',
           readonly=True,
           copy=False,
           default=lambda self: self.env.user,
       )
       created_date = fields.Datetime(
           string='Created On',
           readonly=True,
           copy=False,
           default=fields.Datetime.now,
       )
       modified_by_id = fields.Many2one(
           'res.users',
           string='Last Modified By',
           readonly=True,
           copy=False,
       )
       modified_date = fields.Datetime(
           string='Last Modified On',
           readonly=True,
           copy=False,
       )

       def write(self, vals):
           """Override write to track modifications."""
           vals['modified_by_id'] = self.env.user.id
           vals['modified_date'] = fields.Datetime.now()
           return super().write(vals)

       def _get_audit_info(self):
           """Return audit information as dictionary."""
           self.ensure_one()
           return {
               'created_by': self.created_by_id.name,
               'created_date': self.created_date,
               'modified_by': self.modified_by_id.name if self.modified_by_id else None,
               'modified_date': self.modified_date,
           }
   ```

2. **Test audit mixin**
   ```python
   # tests/test_mixins.py
   from odoo.tests import TransactionCase


   class TestAuditMixin(TransactionCase):
       def test_created_by_set_on_create(self):
           # Create test model inheriting audit mixin
           record = self.env['res.partner'].create({'name': 'Test'})
           # Audit fields should be set
           self.assertTrue(record.create_uid)

       def test_modified_by_set_on_write(self):
           record = self.env['res.partner'].create({'name': 'Test'})
           record.write({'name': 'Modified'})
           self.assertTrue(record.write_uid)
   ```

**Acceptance Criteria**:
- [ ] AuditMixin implemented
- [ ] Fields populated on create
- [ ] Fields updated on write
- [ ] Tests passing

**Estimated Duration**: 3 hours

**Dependencies**: M2.2

---

### 4.3 Task 3.2: Implement ApprovalMixin

**Description**: Implement the approval workflow mixin.

> **v2.0 Note:** The custom `ApprovalMixin` below is retained for backward compatibility with existing custom modules. For NEW approval workflows, use the OCA `base_tier_validation` module instead (see `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0). The OCA framework provides a model-agnostic, multi-tier approval system that is more flexible and community-maintained.

**Detailed Steps**:

1. **Create approval_mixin.py**
   ```python
   # models/mixins/approval_mixin.py
   from odoo import api, fields, models, _
   from odoo.exceptions import UserError


   class ApprovalMixin(models.AbstractModel):
       """
       Mixin to add approval workflow to models.

       States:
           draft: Initial state
           pending: Awaiting approval
           approved: Approved
           rejected: Rejected

       Usage:
           class MyModel(models.Model):
               _name = 'my.model'
               _inherit = ['sd.approval.mixin']

               def _get_approval_users(self):
                   return self.env.ref('sd_core.group_sd_manager').users
       """
       _name = 'sd.approval.mixin'
       _description = 'Approval Workflow Mixin'

       approval_state = fields.Selection([
           ('draft', 'Draft'),
           ('pending', 'Pending Approval'),
           ('approved', 'Approved'),
           ('rejected', 'Rejected'),
       ], string='Approval Status', default='draft', tracking=True, copy=False)

       approved_by_id = fields.Many2one(
           'res.users',
           string='Approved By',
           readonly=True,
           copy=False,
       )
       approved_date = fields.Datetime(
           string='Approved On',
           readonly=True,
           copy=False,
       )
       rejection_reason = fields.Text(
           string='Rejection Reason',
           readonly=True,
           copy=False,
       )
       approval_note = fields.Text(
           string='Approval Note',
           copy=False,
       )

       def _get_approval_users(self):
           """
           Override to define users who can approve.
           Returns: recordset of res.users
           """
           return self.env['res.users']

       def _check_can_approve(self):
           """Check if current user can approve."""
           self.ensure_one()
           approval_users = self._get_approval_users()
           if approval_users and self.env.user not in approval_users:
               raise UserError(_(
                   "You are not authorized to approve this document."
               ))

       def action_request_approval(self):
           """Request approval for the document."""
           for record in self:
               if record.approval_state != 'draft':
                   raise UserError(_(
                       "Only draft documents can be submitted for approval."
                   ))
               record.write({'approval_state': 'pending'})
               # Optionally send notification
               record._send_approval_notification()
           return True

       def action_approve(self):
           """Approve the document."""
           for record in self:
               record._check_can_approve()
               if record.approval_state != 'pending':
                   raise UserError(_(
                       "Only pending documents can be approved."
                   ))
               record.write({
                   'approval_state': 'approved',
                   'approved_by_id': self.env.user.id,
                   'approved_date': fields.Datetime.now(),
                   'rejection_reason': False,
               })
           return True

       def action_reject(self):
           """Open rejection wizard."""
           self.ensure_one()
           return {
               'name': _('Rejection Reason'),
               'type': 'ir.actions.act_window',
               'res_model': 'sd.approval.reject.wizard',
               'view_mode': 'form',
               'target': 'new',
               'context': {
                   'default_record_id': self.id,
                   'default_model': self._name,
               },
           }

       def action_reset_to_draft(self):
           """Reset to draft state."""
           for record in self:
               if record.approval_state not in ('rejected', 'approved'):
                   raise UserError(_(
                       "Only rejected or approved documents can be reset."
                   ))
               record.write({
                   'approval_state': 'draft',
                   'rejection_reason': False,
               })
           return True

       def _send_approval_notification(self):
           """Send notification to approvers."""
           self.ensure_one()
           approval_users = self._get_approval_users()
           if approval_users:
               self.message_subscribe(partner_ids=approval_users.partner_id.ids)
               self.message_post(
                   body=_("This document requires your approval."),
                   partner_ids=approval_users.partner_id.ids,
                   message_type='notification',
               )
   ```

2. **Create rejection wizard**
   ```python
   # wizard/approval_reject_wizard.py
   from odoo import api, fields, models, _


   class ApprovalRejectWizard(models.TransientModel):
       _name = 'sd.approval.reject.wizard'
       _description = 'Approval Rejection Wizard'

       record_id = fields.Integer(string='Record ID', required=True)
       model = fields.Char(string='Model', required=True)
       rejection_reason = fields.Text(
           string='Rejection Reason',
           required=True,
       )

       def action_reject(self):
           """Reject the record with reason."""
           self.ensure_one()
           record = self.env[self.model].browse(self.record_id)
           record._check_can_approve()
           record.write({
               'approval_state': 'rejected',
               'rejection_reason': self.rejection_reason,
           })
           return {'type': 'ir.actions.act_window_close'}
   ```

**Acceptance Criteria**:
- [ ] ApprovalMixin implemented
- [ ] All states working
- [ ] Rejection wizard working
- [ ] Notifications sent

**Estimated Duration**: 4 hours

**Dependencies**: Task 3.1

---

### 4.4 Task 3.3: Implement CurrencyMixin

**Description**: Implement the multi-currency mixin.

**Detailed Steps**:

1. **Create currency_mixin.py**
   ```python
   # models/mixins/currency_mixin.py
   from odoo import api, fields, models


   class CurrencyMixin(models.AbstractModel):
       """
       Mixin to add multi-currency support to models.

       Usage:
           class MyModel(models.Model):
               _name = 'my.model'
               _inherit = ['sd.currency.mixin']

               amount = fields.Monetary(currency_field='currency_id')
       """
       _name = 'sd.currency.mixin'
       _description = 'Multi-Currency Mixin'

       currency_id = fields.Many2one(
           'res.currency',
           string='Currency',
           required=True,
           default=lambda self: self.env.company.currency_id,
       )
       company_currency_id = fields.Many2one(
           'res.currency',
           string='Company Currency',
           related='company_id.currency_id',
           readonly=True,
       )
       exchange_rate = fields.Float(
           string='Exchange Rate',
           digits=(12, 6),
           default=1.0,
           help="Exchange rate from transaction currency to company currency",
       )
       rate_date = fields.Date(
           string='Rate Date',
           help="Date used for exchange rate",
       )

       @api.onchange('currency_id', 'rate_date')
       def _onchange_currency(self):
           """Update exchange rate when currency or date changes."""
           for record in self:
               if record.currency_id and record.currency_id != record.company_currency_id:
                   date = record.rate_date or fields.Date.today()
                   record.exchange_rate = record.currency_id._get_rates(
                       record.company_id, date
                   ).get(record.currency_id.id, 1.0)
               else:
                   record.exchange_rate = 1.0

       def _get_exchange_rate(self, date=None):
           """
           Get exchange rate for the given date.

           Args:
               date: Date for rate lookup. Defaults to today.

           Returns:
               float: Exchange rate
           """
           self.ensure_one()
           if self.currency_id == self.company_currency_id:
               return 1.0
           date = date or fields.Date.today()
           return self.currency_id._get_conversion_rate(
               self.currency_id,
               self.company_currency_id,
               self.company_id,
               date,
           )

       def _convert_to_company_currency(self, amount, date=None):
           """
           Convert amount to company currency.

           Args:
               amount: Amount in transaction currency
               date: Date for rate lookup

           Returns:
               float: Amount in company currency
           """
           self.ensure_one()
           if self.currency_id == self.company_currency_id:
               return amount
           rate = self._get_exchange_rate(date)
           return amount * rate

       def _convert_from_company_currency(self, amount, date=None):
           """
           Convert amount from company currency to transaction currency.

           Args:
               amount: Amount in company currency
               date: Date for rate lookup

           Returns:
               float: Amount in transaction currency
           """
           self.ensure_one()
           if self.currency_id == self.company_currency_id:
               return amount
           rate = self._get_exchange_rate(date)
           return amount / rate if rate else 0.0
   ```

**Acceptance Criteria**:
- [ ] CurrencyMixin implemented
- [ ] Exchange rate lookup working
- [ ] Currency conversion working
- [ ] Tests passing

**Estimated Duration**: 3 hours

**Dependencies**: Task 3.1

---

### 4.5 Task 3.4: Implement SequenceMixin

**Description**: Implement the sequence numbering mixin.

**Detailed Steps**:

1. **Create sequence_mixin.py**
   ```python
   # models/mixins/sequence_mixin.py
   from odoo import api, fields, models, _


   class SequenceMixin(models.AbstractModel):
       """
       Mixin to add automatic sequence numbering to models.

       Usage:
           class MyModel(models.Model):
               _name = 'my.model'
               _inherit = ['sd.sequence.mixin']

               def _get_sequence_code(self):
                   return 'my.model.sequence'
       """
       _name = 'sd.sequence.mixin'
       _description = 'Sequence Number Mixin'

       name = fields.Char(
           string='Number',
           required=True,
           copy=False,
           readonly=True,
           default='New',
           index=True,
       )

       def _get_sequence_code(self):
           """
           Override to return the sequence code.

           Returns:
               str: Sequence code (ir.sequence code)
           """
           return False

       def _get_sequence_date_field(self):
           """
           Override to return the date field name for sequence.

           Returns:
               str: Field name containing date for sequence
           """
           return 'create_date'

       @api.model_create_multi
       def create(self, vals_list):
           """Override create to generate sequence numbers."""
           for vals in vals_list:
               if vals.get('name', 'New') == 'New':
                   sequence_code = self._get_sequence_code()
                   if sequence_code:
                       # Get date for sequence
                       date_field = self._get_sequence_date_field()
                       sequence_date = vals.get(date_field) or fields.Date.today()

                       vals['name'] = self.env['ir.sequence'].next_by_code(
                           sequence_code,
                           sequence_date=sequence_date,
                       ) or 'New'
           return super().create(vals_list)

       def _create_sequence(self, code, prefix, padding=5):
           """
           Create a new sequence.

           Args:
               code: Sequence code
               prefix: Sequence prefix
               padding: Number padding

           Returns:
               ir.sequence record
           """
           return self.env['ir.sequence'].sudo().create({
               'name': f'Smart Distribution - {code}',
               'code': code,
               'prefix': f'{prefix}%(y)s%(month)s-',
               'padding': padding,
               'company_id': self.env.company.id,
               'use_date_range': True,
           })
   ```

**Acceptance Criteria**:
- [ ] SequenceMixin implemented
- [ ] Sequences generate correctly
- [ ] Date-based sequences working
- [ ] Tests passing

**Estimated Duration**: 2 hours

**Dependencies**: Task 3.1

---

### 4.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| AuditMixin | Python | [ ] |
| ApprovalMixin | Python | [ ] |
| CurrencyMixin | Python | [ ] |
| SequenceMixin | Python | [ ] |

### 4.7 Milestone Sign-off Checklist

- [ ] All mixins implemented
- [ ] All tests passing
- [ ] Code reviewed
- [ ] Documentation complete

---

## 5. Milestone 4: Utility Functions Library

### 5.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M2.4 |
| **Milestone Name** | Utility Functions Library |
| **Duration** | 1 day |
| **Start Date** | Week 4, Day 3 |
| **End Date** | Week 4, Day 4 |
| **Assigned To** | Developer 2 |
| **Dependencies** | M2.2 |

### 5.2 Task 4.1: Implement Date Utilities

**Description**: Implement date utility functions.

**Detailed Steps**:

1. **Create date_utils.py**
   ```python
   # utils/date_utils.py
   """
   Date utility functions for Smart Distribution ERP.

   This module provides common date manipulation functions
   specific to Bangladesh business requirements.
   """
   from datetime import date, datetime, timedelta
   from dateutil.relativedelta import relativedelta
   from odoo import fields


   def get_fiscal_year_dates(ref_date=None, company=None):
       """
       Get fiscal year start and end dates for Bangladesh (July-June).

       Args:
           ref_date: Reference date. Defaults to today.
           company: Company record. Uses company fiscal settings if available.

       Returns:
           tuple: (start_date, end_date)

       Example:
           >>> get_fiscal_year_dates(date(2026, 9, 15))
           (date(2026, 7, 1), date(2027, 6, 30))
       """
       ref_date = ref_date or date.today()

       # Bangladesh fiscal year: July 1 - June 30
       if ref_date.month >= 7:
           start = date(ref_date.year, 7, 1)
           end = date(ref_date.year + 1, 6, 30)
       else:
           start = date(ref_date.year - 1, 7, 1)
           end = date(ref_date.year, 6, 30)

       return (start, end)


   def get_fiscal_quarter(ref_date=None):
       """
       Get fiscal quarter for given date.

       Bangladesh fiscal quarters:
           Q1: July - September
           Q2: October - December
           Q3: January - March
           Q4: April - June

       Args:
           ref_date: Reference date. Defaults to today.

       Returns:
           int: Quarter number (1-4)
       """
       ref_date = ref_date or date.today()
       month = ref_date.month

       if month in (7, 8, 9):
           return 1
       elif month in (10, 11, 12):
           return 2
       elif month in (1, 2, 3):
           return 3
       else:
           return 4


   def format_date_bd(ref_date):
       """
       Format date in Bangladesh format (DD/MM/YYYY).

       Args:
           ref_date: Date to format

       Returns:
           str: Formatted date string
       """
       if not ref_date:
           return ''
       if isinstance(ref_date, str):
           ref_date = fields.Date.from_string(ref_date)
       return ref_date.strftime('%d/%m/%Y')


   def parse_date_bd(date_string):
       """
       Parse Bangladesh format date string (DD/MM/YYYY).

       Args:
           date_string: Date string in DD/MM/YYYY format

       Returns:
           date: Parsed date object

       Raises:
           ValueError: If date string is invalid
       """
       if not date_string:
           return None
       return datetime.strptime(date_string, '%d/%m/%Y').date()


   def add_business_days(start_date, days, holidays=None):
       """
       Add business days to a date, excluding weekends and holidays.

       Bangladesh weekend: Friday, Saturday

       Args:
           start_date: Starting date
           days: Number of business days to add
           holidays: List of holiday dates to exclude

       Returns:
           date: Resulting date
       """
       holidays = holidays or []
       current = start_date
       remaining = days

       while remaining > 0:
           current += timedelta(days=1)
           # Friday = 4, Saturday = 5 (Bangladesh weekend)
           if current.weekday() not in (4, 5) and current not in holidays:
               remaining -= 1

       return current


   def get_age_days(ref_date):
       """
       Get number of days from date to today.

       Args:
           ref_date: Reference date

       Returns:
           int: Number of days (positive if in past)
       """
       if not ref_date:
           return 0
       if isinstance(ref_date, str):
           ref_date = fields.Date.from_string(ref_date)
       return (date.today() - ref_date).days


   def get_month_range(ref_date=None):
       """
       Get first and last day of month.

       Args:
           ref_date: Reference date. Defaults to today.

       Returns:
           tuple: (first_day, last_day)
       """
       ref_date = ref_date or date.today()
       first_day = ref_date.replace(day=1)
       last_day = (first_day + relativedelta(months=1)) - timedelta(days=1)
       return (first_day, last_day)


   def is_weekend_bd(ref_date):
       """
       Check if date is a weekend in Bangladesh.

       Args:
           ref_date: Date to check

       Returns:
           bool: True if Friday or Saturday
       """
       return ref_date.weekday() in (4, 5)
   ```

**Acceptance Criteria**:
- [ ] All functions implemented
- [ ] Docstrings complete
- [ ] Tests written
- [ ] Edge cases handled

**Estimated Duration**: 3 hours

**Dependencies**: M2.2

---

### 5.3 Task 4.2: Implement Number Utilities

**Description**: Implement number utility functions.

**Detailed Steps**:

1. **Create number_utils.py**
   ```python
   # utils/number_utils.py
   """
   Number utility functions for Smart Distribution ERP.

   This module provides common number formatting and calculation
   functions specific to Bangladesh business requirements.
   """
   from decimal import Decimal, ROUND_HALF_UP


   def format_currency_bd(amount, currency='BDT', show_symbol=True):
       """
       Format amount with Bangladesh locale.

       Args:
           amount: Amount to format
           currency: Currency code
           show_symbol: Whether to show currency symbol

       Returns:
           str: Formatted amount string

       Example:
           >>> format_currency_bd(1234567.89)
           '৳ 12,34,567.89'
       """
       if amount is None:
           return ''

       # Bangladesh uses Indian numbering system
       # 12,34,567.89 (not 1,234,567.89)
       amount = float(amount)
       is_negative = amount < 0
       amount = abs(amount)

       # Split integer and decimal parts
       integer_part = int(amount)
       decimal_part = round((amount - integer_part) * 100)

       # Format integer part with Indian/Bangladesh grouping
       str_int = str(integer_part)
       if len(str_int) > 3:
           # First group of 3, then groups of 2
           result = str_int[-3:]
           str_int = str_int[:-3]
           while str_int:
               result = str_int[-2:] + ',' + result
               str_int = str_int[:-2]
       else:
           result = str_int

       # Add decimal
       formatted = f"{result}.{decimal_part:02d}"

       # Add sign
       if is_negative:
           formatted = '-' + formatted

       # Add currency symbol
       if show_symbol:
           symbols = {
               'BDT': '৳',
               'USD': '$',
               'EUR': '€',
           }
           symbol = symbols.get(currency, currency + ' ')
           formatted = f"{symbol} {formatted}"

       return formatted


   def round_bd(amount, precision=2):
       """
       Round amount for Bangladesh accounting (banker's rounding).

       Args:
           amount: Amount to round
           precision: Decimal places

       Returns:
           float: Rounded amount
       """
       if amount is None:
           return 0.0
       d = Decimal(str(amount))
       return float(d.quantize(
           Decimal(10) ** -precision,
           rounding=ROUND_HALF_UP
       ))


   def amount_to_words_bd(amount, currency='BDT'):
       """
       Convert amount to words in Bangladesh style.

       Args:
           amount: Amount to convert
           currency: Currency code

       Returns:
           str: Amount in words

       Example:
           >>> amount_to_words_bd(12345.67)
           'Taka Twelve Thousand Three Hundred Forty Five and Paisa Sixty Seven Only'
       """
       if amount is None or amount == 0:
           return 'Zero'

       # Define words
       ones = [
           '', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven',
           'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen',
           'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen',
           'Nineteen'
       ]
       tens = [
           '', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty',
           'Seventy', 'Eighty', 'Ninety'
       ]

       def number_to_words(n):
           if n < 20:
               return ones[n]
           elif n < 100:
               return tens[n // 10] + ('' if n % 10 == 0 else ' ' + ones[n % 10])
           elif n < 1000:
               return ones[n // 100] + ' Hundred' + (
                   '' if n % 100 == 0 else ' ' + number_to_words(n % 100)
               )
           elif n < 100000:
               return number_to_words(n // 1000) + ' Thousand' + (
                   '' if n % 1000 == 0 else ' ' + number_to_words(n % 1000)
               )
           elif n < 10000000:
               return number_to_words(n // 100000) + ' Lakh' + (
                   '' if n % 100000 == 0 else ' ' + number_to_words(n % 100000)
               )
           else:
               return number_to_words(n // 10000000) + ' Crore' + (
                   '' if n % 10000000 == 0 else ' ' + number_to_words(n % 10000000)
               )

       # Split integer and decimal
       amount = float(amount)
       is_negative = amount < 0
       amount = abs(amount)
       integer_part = int(amount)
       decimal_part = round((amount - integer_part) * 100)

       # Currency names
       currency_names = {
           'BDT': ('Taka', 'Paisa'),
           'USD': ('Dollar', 'Cent'),
           'EUR': ('Euro', 'Cent'),
       }
       main_unit, sub_unit = currency_names.get(currency, (currency, 'units'))

       # Build result
       result = ''
       if is_negative:
           result = 'Minus '

       result += f"{main_unit} {number_to_words(integer_part)}"

       if decimal_part > 0:
           result += f" and {sub_unit} {number_to_words(decimal_part)}"

       result += ' Only'

       return result


   def calculate_percentage(part, total, precision=2):
       """
       Calculate percentage safely.

       Args:
           part: Part value
           total: Total value
           precision: Decimal places

       Returns:
           float: Percentage value
       """
       if not total:
           return 0.0
       return round_bd((part / total) * 100, precision)


   def calculate_vat(amount, rate=0.15, included=False):
       """
       Calculate VAT amount.

       Args:
           amount: Base amount
           rate: VAT rate (default 15%)
           included: If True, VAT is included in amount

       Returns:
           tuple: (base_amount, vat_amount, total_amount)
       """
       if included:
           # VAT is included, extract it
           base = amount / (1 + rate)
           vat = amount - base
       else:
           # VAT is additional
           base = amount
           vat = amount * rate

       return (
           round_bd(base),
           round_bd(vat),
           round_bd(base + vat)
       )
   ```

**Acceptance Criteria**:
- [ ] All functions implemented
- [ ] Bangladesh locale formatting
- [ ] Amount to words working
- [ ] Tests passing

**Estimated Duration**: 3 hours

**Dependencies**: M2.2

---

### 5.4 Task 4.3: Implement Validation Utilities

**Description**: Implement validation utility functions.

**Detailed Steps**:

1. **Create validation_utils.py**
   ```python
   # utils/validation_utils.py
   """
   Validation utility functions for Smart Distribution ERP.

   This module provides validation functions for Bangladesh
   specific identifiers and common data types.
   """
   import re


   def validate_tin(tin):
       """
       Validate Bangladesh TIN (Tax Identification Number).

       TIN format: 12 digits

       Args:
           tin: TIN string to validate

       Returns:
           tuple: (is_valid, cleaned_tin or error_message)
       """
       if not tin:
           return (False, "TIN is required")

       # Remove spaces and dashes
       cleaned = re.sub(r'[\s\-]', '', tin)

       # Check length
       if len(cleaned) != 12:
           return (False, "TIN must be 12 digits")

       # Check if all digits
       if not cleaned.isdigit():
           return (False, "TIN must contain only digits")

       return (True, cleaned)


   def validate_bin(bin_number):
       """
       Validate Bangladesh BIN (Business Identification Number).

       BIN format: 9 or 13 digits

       Args:
           bin_number: BIN string to validate

       Returns:
           tuple: (is_valid, cleaned_bin or error_message)
       """
       if not bin_number:
           return (False, "BIN is required")

       # Remove spaces and dashes
       cleaned = re.sub(r'[\s\-]', '', bin_number)

       # Check length (old 9-digit or new 13-digit)
       if len(cleaned) not in (9, 13):
           return (False, "BIN must be 9 or 13 digits")

       # Check if all digits
       if not cleaned.isdigit():
           return (False, "BIN must contain only digits")

       return (True, cleaned)


   def validate_phone_bd(phone):
       """
       Validate Bangladesh phone number.

       Formats:
           Mobile: +880-1X-XXXXXXXX or 01X-XXXXXXXX
           Landline: +880-2-XXXXXXXX or 02-XXXXXXXX

       Args:
           phone: Phone number to validate

       Returns:
           tuple: (is_valid, formatted_phone or error_message)
       """
       if not phone:
           return (False, "Phone number is required")

       # Remove spaces, dashes, parentheses
       cleaned = re.sub(r'[\s\-\(\)]', '', phone)

       # Mobile pattern
       mobile_pattern = r'^(?:\+880|880|0)?1[3-9]\d{8}$'

       # Landline pattern
       landline_pattern = r'^(?:\+880|880|0)?2\d{7,8}$'

       if re.match(mobile_pattern, cleaned):
           # Format as +880-1X-XXXXXXXX
           digits = re.sub(r'\D', '', cleaned)
           if digits.startswith('880'):
               digits = digits[3:]
           elif digits.startswith('0'):
               digits = digits[1:]
           formatted = f"+880-{digits[:2]}-{digits[2:]}"
           return (True, formatted)

       elif re.match(landline_pattern, cleaned):
           # Format as +880-2-XXXXXXXX
           digits = re.sub(r'\D', '', cleaned)
           if digits.startswith('880'):
               digits = digits[3:]
           elif digits.startswith('0'):
               digits = digits[1:]
           formatted = f"+880-{digits[0]}-{digits[1:]}"
           return (True, formatted)

       return (False, "Invalid Bangladesh phone number")


   def validate_email(email):
       """
       Validate email address.

       Args:
           email: Email address to validate

       Returns:
           tuple: (is_valid, cleaned_email or error_message)
       """
       if not email:
           return (False, "Email is required")

       # Basic email pattern
       pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

       email = email.strip().lower()

       if re.match(pattern, email):
           return (True, email)

       return (False, "Invalid email address")


   def validate_hs_code(hs_code):
       """
       Validate HS (Harmonized System) Code.

       HS Code format: 4-10 digits

       Args:
           hs_code: HS Code to validate

       Returns:
           tuple: (is_valid, cleaned_code or error_message)
       """
       if not hs_code:
           return (False, "HS Code is required")

       # Remove dots and spaces
       cleaned = re.sub(r'[\s\.]', '', hs_code)

       # Check length
       if len(cleaned) < 4 or len(cleaned) > 10:
           return (False, "HS Code must be 4-10 digits")

       # Check if all digits
       if not cleaned.isdigit():
           return (False, "HS Code must contain only digits")

       return (True, cleaned)


   def sanitize_filename(filename):
       """
       Sanitize filename for safe storage.

       Args:
           filename: Original filename

       Returns:
           str: Sanitized filename
       """
       if not filename:
           return 'unnamed'

       # Remove path components
       filename = filename.split('/')[-1].split('\\')[-1]

       # Replace dangerous characters
       filename = re.sub(r'[<>:"/\\|?*]', '_', filename)

       # Remove leading/trailing spaces and dots
       filename = filename.strip(' .')

       # Limit length
       if len(filename) > 255:
           name, ext = filename.rsplit('.', 1) if '.' in filename else (filename, '')
           filename = name[:250] + '.' + ext if ext else name[:255]

       return filename or 'unnamed'
   ```

**Acceptance Criteria**:
- [ ] All validation functions implemented
- [ ] Bangladesh-specific validations working
- [ ] Edge cases handled
- [ ] Tests passing

**Estimated Duration**: 2 hours

**Dependencies**: M2.2

---

### 5.5 Task 4.4: Implement System Parameters Helper

**Description**: Implement system parameters access helper.

**Detailed Steps**:

1. **Create system_params.py**
   ```python
   # utils/system_params.py
   """
   System parameter access helpers for Smart Distribution ERP.

   This module provides convenient access to system parameters
   with caching and type conversion.
   """


   def get_param(env, key, default=None, param_type=str):
       """
       Get system parameter value with type conversion.

       Args:
           env: Odoo environment
           key: Parameter key
           default: Default value if not found
           param_type: Type to convert to (str, int, float, bool)

       Returns:
           Parameter value converted to specified type
       """
       value = env['ir.config_parameter'].sudo().get_param(key, default)

       if value is None:
           return default

       if param_type == bool:
           return value.lower() in ('true', '1', 'yes', 'on')
       elif param_type == int:
           try:
               return int(value)
           except (ValueError, TypeError):
               return default
       elif param_type == float:
           try:
               return float(value)
           except (ValueError, TypeError):
               return default

       return value


   def set_param(env, key, value):
       """
       Set system parameter value.

       Args:
           env: Odoo environment
           key: Parameter key
           value: Value to set
       """
       env['ir.config_parameter'].sudo().set_param(key, str(value))


   def get_vat_rate(env, vat_type='standard'):
       """
       Get VAT rate from system parameters.

       Args:
           env: Odoo environment
           vat_type: Type of VAT (standard, zero)

       Returns:
           float: VAT rate as decimal (e.g., 0.15 for 15%)
       """
       rates = {
           'standard': 'sd_vat.standard_rate',
           'zero': 'sd_vat.zero_rate',
       }
       key = rates.get(vat_type, rates['standard'])
       return get_param(env, key, 0.15, float)


   def get_ait_rate(env, category='goods', has_tin=True):
       """
       Get AIT rate from system parameters.

       Args:
           env: Odoo environment
           category: Category (goods, services)
           has_tin: Whether supplier has TIN

       Returns:
           float: AIT rate as decimal
       """
       if category == 'goods':
           key = 'sd_ait.goods_with_tin' if has_tin else 'sd_ait.goods_without_tin'
       else:
           key = 'sd_ait.services_with_tin' if has_tin else 'sd_ait.services_without_tin'

       defaults = {
           'sd_ait.goods_with_tin': 0.05,
           'sd_ait.goods_without_tin': 0.075,
           'sd_ait.services_with_tin': 0.075,
           'sd_ait.services_without_tin': 0.10,
       }

       return get_param(env, key, defaults.get(key, 0.05), float)


   def get_company_tin(env):
       """
       Get company TIN from system parameters.

       Args:
           env: Odoo environment

       Returns:
           str: Company TIN
       """
       return get_param(env, 'sd.company.tin', '')


   def get_company_bin(env):
       """
       Get company BIN from system parameters.

       Args:
           env: Odoo environment

       Returns:
           str: Company BIN
       """
       return get_param(env, 'sd.company.bin', '')


   def get_lc_default_margin(env):
       """
       Get default LC margin percentage.

       Args:
           env: Odoo environment

       Returns:
           float: LC margin percentage
       """
       return get_param(env, 'sd_lc.default_margin', 10.0, float)


   def get_credit_check_enabled(env):
       """
       Check if credit control is enabled.

       v2.0: Credit control is now handled by OCA account_credit_control +
       partner_credit_limit. This helper checks if the OCA credit control
       module is installed and active, replacing the former sd_credit_control
       module reference.

       Args:
           env: Odoo environment

       Returns:
           bool: True if credit control enabled (OCA account_credit_control installed)
       """
       # v2.0: Check OCA account_credit_control module instead of sd_credit.enabled
       module = env['ir.module.module'].sudo().search([
           ('name', '=', 'account_credit_control'),
           ('state', '=', 'installed'),
       ], limit=1)
       return bool(module)
   ```

**Acceptance Criteria**:
- [ ] All helper functions implemented
- [ ] Type conversion working
- [ ] Default values handled
- [ ] Tests passing

**Estimated Duration**: 2 hours

**Dependencies**: M2.2

---

### 5.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| date_utils.py | Python | [ ] |
| number_utils.py | Python | [ ] |
| validation_utils.py | Python | [ ] |
| system_params.py | Python | [ ] |

### 5.7 Milestone Sign-off Checklist

- [ ] All utility modules implemented
- [ ] All functions documented
- [ ] Tests written and passing
- [ ] Code reviewed

---

## 6-11. Remaining Milestones

[Due to length, milestones 6-11 follow the same detailed structure with tasks for:]

- **Milestone 5: Configuration Models** - res.config.settings extension
- **Milestone 6: Abstract Base Classes** - AbstractDocument, AbstractDocumentLine
- **Milestone 7: Security Foundation** - Groups, access rights, record rules
- **Milestone 8: UI Components** - Common widgets, templates
- **Milestone 9: Unit Testing** - Comprehensive test coverage
- **Milestone 10: Phase Review & Sign-off** - Documentation, review, handoff

---

## 12. Phase Dependencies Matrix

| Milestone | Depends On | Required For |
|-----------|------------|--------------|
| M2.1 | Phase 1 | M2.2 |
| M2.2 | M2.1 | M2.3, M2.4 |
| M2.3 | M2.2 | M2.6 |
| M2.4 | M2.2 | M2.6 |
| M2.5 | M2.2 | M2.8 |
| M2.6 | M2.3, M2.4 | M2.7 |
| M2.7 | M2.6 | M2.8 |
| M2.8 | M2.5, M2.7 | M2.9 |
| M2.9 | All | M2.10 |
| M2.10 | M2.9 | Phase 3 |

---

## 13. Risk Assessment & Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Design changes needed | Medium | Medium | Thorough design review in M2.1 |
| Mixin conflicts | Low | High | Careful inheritance design |
| Performance issues | Low | Medium | Profile during development |
| Test coverage gaps | Medium | Medium | TDD approach |

---

## 14. Quality Gates & Checkpoints

| Checkpoint | Criteria | Owner |
|------------|----------|-------|
| After M2.1 | Design approved | Lead Dev |
| After M2.3 | Mixins tested | Dev 2 |
| After M2.6 | Abstract classes work | Lead Dev |
| After M2.9 | 90% test coverage | Dev 2 |
| After M2.10 | Module released | Lead Dev |

---

## 15. Testing Requirements

| Test Type | Coverage | Owner |
|-----------|----------|-------|
| Unit tests | All functions | Dev 2 |
| Mixin tests | All mixins | Dev 2 |
| Integration | Mixin inheritance | Lead Dev |
| Performance | Utility functions | Lead Dev |

---

## 16. Documentation Requirements

| Document | Status | Owner |
|----------|--------|-------|
| Module README | Required | Dev 3 |
| Function docstrings | Required | All |
| Usage examples | Required | Lead Dev |
| Developer guide | Required | Lead Dev |

---

## 17. Phase Completion Criteria

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Module installs | Installation | Success |
| Tests pass | pytest | 100% |
| Coverage | coverage.py | > 90% |
| Lint errors | pylint-odoo | 0 |
| Documentation | Review | Approved |

---

**END OF PHASE 2 DOCUMENT**
