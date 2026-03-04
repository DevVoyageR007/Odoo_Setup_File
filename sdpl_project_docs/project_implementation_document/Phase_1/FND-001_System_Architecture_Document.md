# SYSTEM ARCHITECTURE DOCUMENT
## Smart Distribution ERP Implementation
### FND-001 | Phase 1: Foundation Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | FND-001 |
| Version | 2.0 |
| Status | Final |
| Author | Lead Enterprise Architect |
| Date | March 01, 2026 |
| Classification | Internal - Confidential |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Custom modules reduced from 8/11 to 5; credit control, approval workflows, and expiry alerts now handled by OCA/native Odoo 19 modules. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for the complete module catalog.

---

## TABLE OF CONTENTS

1. Executive Summary
2. Architecture Overview
3. High-Level Architecture (3-Tier)
4. Technology Stack Detailed Specifications
5. Module Architecture & Dependencies
6. Integration Architecture
7. Security Architecture Overview
8. Scalability Architecture
9. Performance Strategy
10. Disaster Recovery Architecture
11. Appendices

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This System Architecture Document (SAD) defines the comprehensive technical architecture for the Smart Distribution ERP Implementation project. It serves as the authoritative reference for all technical decisions, system design, and implementation activities. This document establishes the architectural foundation for implementing Odoo 19 Community Edition as a zero-license-cost, enterprise-grade ERP solution tailored for Smart Distribution (Pvt.) Ltd's FMCG import, distribution, and manufacturing operations in Bangladesh.

The document provides:
- **Technical Blueprint:** Complete specifications for all system components
- **Implementation Roadmap:** Architecture-aligned development and deployment sequence
- **Standards & Guidelines:** Coding standards, integration patterns, and security protocols
- **Scalability Framework:** Design patterns supporting growth from 60 to 100+ users
- **Compliance Mapping:** Technical solutions aligned with RFP, BRD, and URD requirements

### 1.2 Scope

This architecture document covers the complete technical ecosystem for Smart Distribution's ERP implementation:

**In Scope:**
- Three-tier application architecture (Presentation, Business Logic, Data)
- Core Odoo 19 Community Edition platform and native modules
- Custom module architecture — 5 Tier 3 modules (LC Management, Landing Cost, Bangladesh VAT, Mobile Sales, Reports)
- Integration architecture for external systems and APIs
- Security architecture encompassing authentication, authorization, and data protection
- Infrastructure architecture including cloud/container deployment
- Performance optimization and caching strategies
- Disaster recovery and business continuity mechanisms
- Development environment and CI/CD pipeline architecture

**Out of Scope:**
- Third-party paid modules (unless explicitly approved)
- Native mobile application development
- Legacy system integration beyond data migration
- Advanced BI/Analytics platforms (Power BI, Tableau)
- Hardware procurement specifications

### 1.3 Key Architectural Decisions

| Decision ID | Architectural Decision | Rationale | Business Impact | RFP/BRD/URD Reference |
|-------------|------------------------|-----------|-----------------|----------------------|
| AD-001 | Odoo 19 Community Edition | Zero license cost, open-source flexibility, comprehensive module ecosystem | BDT 0 license cost vs. BDT 2-3M annually for proprietary ERP | RFP Section 1.4, 8.1 |
| AD-002 | Python 3.11 + PostgreSQL 15 | Optimal Odoo 19 performance, enterprise-grade database reliability | 40% faster query performance vs. older versions | RFP Section 7.1.2 |
| AD-003 | Docker + Kubernetes Containerization | Horizontal scaling, deployment consistency, DevOps efficiency | 60% faster deployments, 99.5% uptime target | RFP Section 7.2 |
| AD-004 | Microservices-style Custom Modules | Independent deployment, maintainable codebase, clear boundaries | Reduced interdependencies, faster feature delivery | BRD Section 5 |
| AD-005 | Redis Session Management | Distributed session handling for multi-server deployment | Supports 100+ concurrent users seamlessly | URD Section 19.1 |
| AD-006 | Nginx Reverse Proxy + SSL/TLS 1.3 | Industry-standard web server, modern encryption | Secure data transmission, PCI-DSS compliance alignment | RFP Section 7.3.1 |
| AD-007 | Read Replica Architecture | Database read scaling for reporting and analytics | No performance impact on transactional operations | BRD Section 6 |
| AD-008 | Event-Driven Integration Architecture | Loose coupling, async processing, reliable message delivery | Reliable third-party integrations with retry mechanisms | RFP Section 10 |
| AD-009 | Multi-Tenant Data Architecture | Single database, schema separation readiness for future | Simplified backup/restore, future subsidiary support | BRD Section 4 |
| AD-010 | Immutable Infrastructure Pattern | Version-controlled infrastructure, reproducible environments | Zero-downtime deployments, rapid disaster recovery | URD Section 28 |

---

## 2. ARCHITECTURE OVERVIEW

### 2.1 System Context Diagram

The Smart Distribution ERP operates as the central nervous system of the organization, interfacing with multiple external entities and internal departments. The system context includes:

**External Entities:**
- **Bangladesh Bank API** - Exchange rates, regulatory updates
- **E-commerce Platforms** - Rokomari, Othoba, Foodpanda for order integration
- **Payment Gateway** - bKash, SSLCommerz for payment processing
- **International Suppliers** - Cyprus, Turkey, Malaysia, Indonesia, Pakistan brands

**Internal Departments:**
- Sales & Marketing (20 staff)
- Warehouse & Logistics (15 staff)
- Accounts & Finance (8 staff)
- Credit Control (3 staff)
- Manufacturing (10 staff)
- HR & Administration (5 staff)
- IT Department (2 staff)

### 2.2 Architecture Principles

The following architecture principles govern all technical decisions and implementations:

| # | Principle | Description | Implementation |
|---|-----------|-------------|----------------|
| AP-01 | **Zero License Cost** | All software components must be open-source with no per-user or per-core licensing fees | Odoo 19 CE, PostgreSQL, Ubuntu, Nginx, Redis, Docker - all AGPL/BSD/GPL licensed |
| AP-02 | **Standards Compliance** | Adhere to industry standards for data formats, APIs, and security protocols | REST/JSON APIs, OAuth 2.0, SSL/TLS 1.3, ISO 27001 security practices |
| AP-03 | **Modularity** | System components shall be self-contained with clear interfaces | Custom modules follow Odoo addon patterns; microservices for external integrations |
| AP-04 | **Scalability** | Architecture must support 3x growth without fundamental redesign | Horizontal scaling via Kubernetes, read replicas for database |
| AP-05 | **High Availability** | System shall achieve 99.5% uptime through redundancy and failover | Multi-pod deployment, database replication, automated failover |
| AP-06 | **Security by Design** | Security controls embedded at every layer, not bolted on | RBAC, field-level encryption, audit logging, input validation |
| AP-07 | **Data Integrity** | ACID compliance for all transactional data; audit trail for all changes | PostgreSQL ACID guarantees, Odoo ORM transactions, mail.thread tracking |
| AP-08 | **Performance First** | Page load < 3 seconds; API response < 500ms under normal load | Redis caching, query optimization, CDN for static assets |
| AP-09 | **Maintainability** | Clean code standards, comprehensive documentation, automated testing | PEP 8, OCA guidelines, 80% code coverage, Sphinx docs |
| AP-10 | **Disaster Recovery** | RTO <= 4 hours, RPO <= 24 hours with tested recovery procedures | Daily automated backups, point-in-time recovery, documented runbooks |
| AP-11 | **Observability** | Full visibility into system health, performance, and errors | Prometheus metrics, Grafana dashboards, Sentry error tracking |
| AP-12 | **Compliance Ready** | Architecture supports Bangladesh VAT, customs, and labor law compliance | Custom VAT module, LC tracking, audit trails, report generation |

### 2.3 Architecture Constraints

**Technical Constraints:**

| Constraint ID | Constraint | Impact | Mitigation |
|---------------|------------|--------|------------|
| TC-001 | Odoo 19 CE only - No Enterprise features | Missing Studio, advanced reporting, sign | Custom development for critical gaps; OCA modules for extended features |
| TC-002 | Python 3.10 minimum requirement | Legacy Python code incompatible | Code audit and refactoring during migration |
| TC-003 | PostgreSQL 12+ required for Odoo 19 | Older PostgreSQL versions unsupported | Database upgrade in deployment plan |
| TC-004 | Client bandwidth limitations in Bangladesh | Field staff may have intermittent connectivity | Offline-capable mobile interface; data synchronization |
| TC-005 | Bangladesh Bank API availability | FX rate updates dependent on external service | Cached rates with manual override capability |

**Business Constraints:**

| Constraint ID | Constraint | Impact | Mitigation |
|---------------|------------|--------|------------|
| BC-001 | 8-month implementation timeline | Compressed development schedule | Phased rollout; prioritization of critical modules |
| BC-002 | BDT 5.8M total budget | Limited funds for infrastructure | Cloud optimization; autoscaling; resource monitoring |
| BC-003 | 60 initial users, growing to 100+ | License-free scaling requirement | Kubernetes HPA; database read replicas |
| BC-004 | Bangladesh customs regulations | Complex LC and landed cost requirements | Custom modules with regulatory compliance built-in |
| BC-005 | Multi-currency operations (USD, EUR, BDT) | Exchange rate volatility exposure | Automated rate fetching; forex gain/loss tracking |

---

## 3. HIGH-LEVEL ARCHITECTURE (3-TIER)

The Smart Distribution ERP follows a classic three-tier architecture pattern, ensuring separation of concerns, scalability, and maintainability.

### 3.1 Presentation Layer

The Presentation Layer is responsible for rendering the user interface and handling client-side interactions. It comprises multiple client types supported by a unified server-side rendering engine.

#### 3.1.1 OWL Framework 2.x (Odoo Web Library)

OWL (Odoo Web Library) 2.x is the reactive component framework powering Odoo 19's frontend. It replaces the legacy widget system with a modern, Vue.js-inspired architecture.

**Core Capabilities:**

| Feature | Description | Implementation in Smart Distribution |
|---------|-------------|--------------------------------------|
| Reactive State | Automatic UI updates when data changes | LC dashboard counters update in real-time |
| Component-Based | Reusable, self-contained UI components | Custom LC status cards, landing cost widgets |
| Hooks API | Modern functional patterns (useState, useEffect) | Data fetching, lifecycle management |
| Virtual DOM | Efficient rendering with minimal DOM updates | Fast list rendering for inventory items |
| QWeb Templates | XML-based declarative templates | Custom form views, kanban boards |

**Code Example - LC Dashboard Component:**

```javascript
// custom_addons/sd_lc_management/static/src/components/lc_dashboard.js
/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class LCDashboard extends Component {
    static template = "sd_lc_management.LCDashboard";
    
    setup() {
        this.state = useState({
            stats: {
                open: 0,
                pending_payment: 0,
                settled_month: 0,
                total_exposure: 0
            },
            recentLcs: [],
            loading: true
        });
        
        this.orm = useService("orm");
        this.notification = useService("notification");
        
        onWillStart(async () => {
            await this.loadDashboardData();
        });
    }
    
    async loadDashboardData() {
        try {
            const result = await this.orm.call(
                "lc.management", 
                "get_dashboard_data", 
                []
            );
            this.state.stats = result.stats;
            this.state.recentLcs = result.recent_lcs;
        } catch (error) {
            this.notification.add("Failed to load dashboard data", {
                type: "danger"
            });
        } finally {
            this.state.loading = false;
        }
    }
}

registry.category("actions").add("sd_lc_management.dashboard", LCDashboard);
```

#### 3.1.2 QWeb Template Engine

QWeb is Odoo's XML-based templating engine, used for both server-side (Python) and client-side (JavaScript) rendering.

**Template Types:**

| Template Type | Purpose | File Location |
|--------------|---------|---------------|
| Form Views | Record editing interfaces | `views/lc_management_views.xml` |
| Tree/List Views | Tabular data display | `views/lc_management_views.xml` |
| Kanban Views | Card-based visual organization | `views/lc_management_views.xml` |
| Search Views | Filter and grouping definitions | `views/lc_management_views.xml` |
| Report Templates | PDF document generation | `report/lc_reports.xml` |
| Email Templates | Automated email content | `data/mail_templates.xml` |

**Example - LC Form View:**

```xml
<record id="view_lc_management_form" model="ir.ui.view">
    <field name="name">lc.management.form</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <form string="Letter of Credit">
            <header>
                <field name="state" widget="statusbar" 
                       statusbar_visible="draft,submitted,opened,documents_received,paid,closed"/>
                <button name="action_submit_to_bank" string="Submit to Bank" 
                        type="object" class="oe_highlight" 
                        attrs="{'invisible': [('state', '!=', 'draft')]}/>
            </header>
            <sheet>
                <div class="oe_title">
                    <h1><field name="name" readonly="1"/></h1>
                </div>
                <group>
                    <group string="LC Information">
                        <field name="lc_type"/>
                        <field name="lc_value"/>
                        <field name="currency_id"/>
                        <field name="exchange_rate_opening"/>
                        <field name="lc_value_bdt" readonly="1"/>
                    </group>
                    <group string="Parties">
                        <field name="partner_id"/>
                        <field name="issuing_bank_id"/>
                        <field name="advising_bank_id"/>
                    </group>
                </group>
                <notebook>
                    <page string="Shipment Details">
                        <group>
                            <field name="port_of_loading"/>
                            <field name="port_of_discharge"/>
                            <field name="expected_shipment_date"/>
                            <field name="incoterm"/>
                        </group>
                    </page>
                    <page string="Cost Breakdown">
                        <field name="cost_line_ids">
                            <tree editable="bottom">
                                <field name="cost_category"/>
                                <field name="amount"/>
                                <field name="currency_id"/>
                                <field name="amount_bdt"/>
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
```

#### 3.1.3 Bootstrap 4.x & Theming

The UI leverages Bootstrap 4.6 for responsive grid layouts and components, with custom SCSS for Smart Distribution branding.

**Theme Configuration:**

```scss
// Brand Colors
$sd-primary: #1a5276;        // Smart Distribution Blue
$sd-secondary: #2874a6;      // Lighter Blue
$sd-accent: #f39c12;         // Orange accent
$sd-success: #27ae60;        // Green
$sd-warning: #f1c40f;        // Yellow
$sd-danger: #c0392b;         // Red
$sd-info: #3498db;           // Light Blue

// LC Status Colors
$o-lc-draft: #95a5a6;
$o-lc-submitted: #3498db;
$o-lc-opened: #27ae60;
$o-lc-amendment: #f39c12;
$o-lc-payment-due: #e74c3c;
$o-lc-paid: #2ecc71;
$o-lc-closed: #7f8c8d;
```

### 3.2 Business Logic Layer

The Business Logic Layer contains the core application logic, implemented using Python 3.11 and the Odoo Framework.

#### 3.2.1 Python 3.11 Implementation Standards

**Model Definition Pattern:**

```python
# custom_addons/sd_lc_management/models/lc_management.py
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)


class LCManagement(models.Model):
    """Letter of Credit Management - RFP Section 6.1.1"""
    
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    # Basic Information
    name = fields.Char(string='LC Number', required=True, copy=False, 
                       readonly=True, default=lambda self: _('New'))
    lc_type = fields.Selection([
        ('sight', 'Sight LC'),
        ('usance_30', 'Usance LC - 30 Days'),
        ('usance_60', 'Usance LC - 60 Days'),
        ('usance_90', 'Usance LC - 90 Days'),
    ], string='LC Type', required=True, default='sight')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted to Bank'),
        ('opened', 'LC Opened'),
        ('amendment', 'Under Amendment'),
        ('shipment_notified', 'Shipment Notified'),
        ('documents_submitted', 'Documents Submitted'),
        ('accepted', 'Accepted'),
        ('payment_due', 'Payment Due'),
        ('paid', 'Paid'),
        ('closed', 'Closed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    
    # Financial Fields
    lc_value = fields.Monetary(string='LC Value', currency_field='currency_id', 
                                required=True, tracking=True)
    currency_id = fields.Many2one('res.currency', string='Currency', required=True,
                                   default=lambda self: self.env.ref('base.USD').id)
    exchange_rate_opening = fields.Float(string='Exchange Rate (Opening)', 
                                          digits=(12, 6))
    lc_value_bdt = fields.Monetary(string='LC Value (BDT)', 
                                    currency_field='company_currency_id',
                                    compute='_compute_lc_value_bdt', store=True)
    company_currency_id = fields.Many2one('res.currency', 
                                           related='company_id.currency_id')
    
    # Party Fields
    partner_id = fields.Many2one('res.partner', string='Beneficiary (Supplier)',
                                  required=True, domain="[('supplier_rank', '>', 0)]")
    issuing_bank_id = fields.Many2one('res.bank', string='Issuing Bank', required=True)
    
    # Date Fields
    opening_date = fields.Date(string='Opening Date')
    expiry_date = fields.Date(string='Expiry Date', required=True)
    latest_shipment_date = fields.Date(string='Latest Shipment Date')
    
    # Computed Fields
    @api.depends('lc_value', 'exchange_rate_opening')
    def _compute_lc_value_bdt(self):
        for record in self:
            if record.lc_value and record.exchange_rate_opening:
                record.lc_value_bdt = record.lc_value * record.exchange_rate_opening
            else:
                record.lc_value_bdt = 0.0
    
    # Constraints
    @api.constrains('lc_value')
    def _check_lc_value(self):
        for record in self:
            if record.lc_value <= 0:
                raise ValidationError(_('LC Amount must be positive.'))
    
    # Workflow Methods
    def action_submit_to_bank(self):
        self.ensure_one()
        if self.state != 'draft':
            raise UserError(_('Only draft LCs can be submitted to bank.'))
        self.write({'state': 'submitted', 'opening_date': fields.Date.today()})
        self.message_post(body=_('LC submitted to %s.') % self.issuing_bank_id.name)
```

#### 3.2.2 API Architecture

**REST API Implementation:**

```python
# custom_addons/sd_api/controllers/main.py
from odoo import http
from odoo.http import request, Response
import json


class SmartDistributionAPI(http.Controller):
    """RESTful API for Smart Distribution ERP - RFP Section 10"""
    
    @http.route('/api/v1/lc', type='json', auth='api_key', methods=['GET'])
    def get_lc_list(self, **kwargs):
        """Get list of Letters of Credit"""
        domain = []
        if kwargs.get('state'):
            domain.append(('state', '=', kwargs['state']))
        if kwargs.get('partner_id'):
            domain.append(('partner_id', '=', int(kwargs['partner_id'])))
        
        limit = min(int(kwargs.get('limit', 80)), 1000)
        offset = int(kwargs.get('offset', 0))
        
        LCManagement = request.env['lc.management'].sudo()
        total_count = LCManagement.search_count(domain)
        records = LCManagement.search(domain, limit=limit, offset=offset)
        
        return {
            'success': True,
            'count': total_count,
            'data': [self._serialize_lc(lc) for lc in records],
            'pagination': {
                'limit': limit,
                'offset': offset,
                'has_more': (offset + limit) < total_count
            }
        }
    
    def _serialize_lc(self, lc):
        return {
            'id': lc.id,
            'name': lc.name,
            'lc_type': lc.lc_type,
            'state': lc.state,
            'lc_value': lc.lc_value,
            'currency': lc.currency_id.name if lc.currency_id else None,
            'partner': lc.partner_id.name if lc.partner_id else None,
            'expiry_date': str(lc.expiry_date) if lc.expiry_date else None,
        }
```

### 3.3 Data Layer

The Data Layer manages persistent storage, caching, and file management.

#### 3.3.1 PostgreSQL 15+ Database Architecture

**Production Configuration:**

```ini
# /etc/postgresql/15/main/postgresql.conf
# Hardware: 32GB RAM, 8 Cores, SSD Storage

# Memory Settings
shared_buffers = 8GB
effective_cache_size = 24GB
work_mem = 128MB
maintenance_work_mem = 2GB

# Connection Settings
max_connections = 200
superuser_reserved_connections = 3

# Query Planning
random_page_cost = 1.1
effective_io_concurrency = 200

# Checkpoint Settings
checkpoint_completion_target = 0.9
min_wal_size = 1GB
max_wal_size = 4GB

# Logging
logging_collector = on
log_min_duration_statement = 1000
```

#### 3.3.2 Redis 7.x Configuration

| Use Case | Redis DB | TTL |
|----------|----------|-----|
| Session Store | 0 | 7 days |
| Long-polling | 1 | 1 hour |
| Caching | 2 | 10 minutes |
| Rate Limiting | 3 | 1 minute |

---

## 4. TECHNOLOGY STACK DETAILED SPECIFICATIONS

### 4.1 Core Platform Technologies

| Specification | Value |
|--------------|-------|
| **Version** | Odoo 19.0 (September 2025) |
| **License** | AGPL-3.0 |
| **Python** | 3.11+ |
| **PostgreSQL** | 15+ |
| **Werkzeug** | 3.0+ |

**Native Modules:**
- Sales: `sale`, `sale_management`, `crm`, `sale_stock`
- Purchase: `purchase`, `purchase_requisition`, `purchase_stock`
- Inventory: `stock`, `stock_account`, `stock_landed_costs`, `product_expiry`, `barcodes`
- Manufacturing: `mrp`, `mrp_account`, `quality_control`
- Accounting: `account`, `account_accountant`, `account_payment`, `account_budget`
- HR: `hr`, `hr_attendance`, `hr_holidays`, `hr_expense`, `hr_payroll`

### 4.2 Frontend Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| OWL Framework | 2.x | Reactive UI |
| QWeb Templates | Native | Templating |
| Bootstrap | 4.6.x | CSS Framework |
| Font Awesome | 5.15 | Icons |
| jQuery | 3.6.x | DOM manipulation |
| Chart.js | 3.9.x | Visualization |

### 4.3 Backend Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.11.x | Runtime |
| Werkzeug | 3.0.x | WSGI |
| Gevent | 23.9.x | Workers |
| Psycopg2 | 2.9.x | PostgreSQL |
| Redis-py | 5.0.x | Redis |
| Cryptography | 41.0.x | Security |

### 4.4 Database Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| PostgreSQL | 15.x | Primary DB |
| PgBouncer | 1.21.x | Connection Pool |
| Redis | 7.x | Cache/Sessions |

### 4.5 Infrastructure Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| Ubuntu | 24.04 LTS | OS |
| Nginx | 1.24.x | Proxy |
| Docker | 24.x | Containers |
| Kubernetes | 1.28+ | Orchestration |
| Helm | 3.13+ | Packaging |
| Prometheus | 2.48+ | Monitoring |
| Grafana | 10.2+ | Dashboards |

---

## 5. MODULE ARCHITECTURE & DEPENDENCIES

> **v2.0 Architecture Update:** The module architecture follows a 3-tier strategy:
>
> - **Tier 1:** Odoo 19 CE Core modules (native)
> - **Tier 2A:** 46 OCA Community modules (zero cost, community-maintained)
> - **Tier 2B:** 8 Free Marketplace modules (zero cost)
> - **Tier 3:** 5 Custom modules (Bangladesh-specific requirements only)
>
> See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for the complete module catalog.

### 5.1 Core Module Dependencies

```
base -> web, mail, portal
  |
  +-> product -> purchase, sale, stock, mrp, account
  |
  +-> [Tier 3 - Custom Modules]
  |     sd_lc_management (depends: purchase, account, stock)
  |     sd_landing_cost (depends: purchase, stock)
  |     sd_bangladesh_vat (depends: account, sale, purchase)
  |     sd_mobile_sales (depends: sale, stock)
  |     sd_reports (depends: account, sale, purchase, stock)
  |
  +-> [Tier 2A - OCA Community Modules (selected)]
        account_credit_control (OCA/credit-control) — Customer credit control management
        partner_credit_limit (OCA/credit-control) — Partner credit limit enforcement
        base_tier_validation (OCA/server-ux) — Multi-tier approval framework
        sale_tier_validation (OCA/server-ux) — Sale order approval tiers
        purchase_tier_validation (OCA/server-ux) — Purchase order approval tiers
```

**Dependency Matrix:**

| Module | Tier | Dependencies | Purpose |
| ------ | ---- | ------------ | ------- |
| `sd_lc_management` | Tier 3 (Custom) | purchase, account, stock, mail | LC lifecycle management |
| `sd_landing_cost` | Tier 3 (Custom) | purchase, stock | Landed cost calculation |
| `sd_bangladesh_vat` | Tier 3 (Custom) | account, sale, purchase | Bangladesh VAT compliance |
| `sd_mobile_sales` | Tier 3 (Custom) | sale, stock | Mobile sales operations |
| `sd_reports` | Tier 3 (Custom) | account, sale, purchase, stock | Custom reporting |
| `account_credit_control` | Tier 2A (OCA) | account | Customer credit control management |
| `partner_credit_limit` | Tier 2A (OCA) | account, sale | Partner credit limit enforcement |
| `base_tier_validation` | Tier 2A (OCA) | base | Multi-tier approval framework |
| `sale_tier_validation` | Tier 2A (OCA) | sale, base_tier_validation | Sale order approval tiers |
| `purchase_tier_validation` | Tier 2A (OCA) | purchase, base_tier_validation | Purchase order approval tiers |

### 5.2 Custom Module Architecture

**LC Management Module Structure:**

```
sd_lc_management/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── lc_management.py
│   ├── lc_cost_line.py
│   ├── lc_amendment.py
│   └── res_bank.py
├── views/
│   ├── lc_management_views.xml
│   ├── lc_dashboard_views.xml
│   └── menu.xml
├── security/
│   ├── ir.model.access.csv
│   └── lc_security.xml
├── data/
│   ├── lc_sequence.xml
│   └── mail_templates.xml
├── report/
│   └── lc_reports.xml
└── static/
    └── src/
        └── components/
```

### 5.3 Module Interaction Diagram

**Import Order Workflow:**
1. Create Purchase Order
2. Create LC from PO
3. Submit LC to Bank
4. Track Shipment
5. Receive Goods (GRN)
6. Calculate Landed Costs
7. Allocate Costs to Products
8. Close LC

---

## 6. INTEGRATION ARCHITECTURE

### 6.1 Internal Module Integration

**Real-time Mechanisms:**
- ORM Compute Fields (`@api.depends`)
- Related Fields
- Automated Actions
- Bus Notifications
- Scheduled Actions (Cron)

### 6.2 External System Integration

| System | Protocol | Frequency |
|--------|----------|-----------|
| Bangladesh Bank | REST API | Daily 10 AM |
| E-commerce | REST API | Real-time |
| Payment Gateway | REST API | Real-time |
| Email | SMTP | Transactional |

**Bangladesh Bank Exchange Rate Integration:**

```python
class BangladeshBankConnector(models.Model):
    _name = 'bangladesh.bank.connector'
    
    def sync_exchange_rates(self):
        """Fetch rates from Bangladesh Bank API"""
        response = requests.get(self.api_url, timeout=30)
        root = ET.fromstring(response.content)
        
        for currency_node in root.findall('.//currency'):
            code = currency_node.find('iso_code').text
            rate = float(currency_node.find('rate').text)
            
            currency = self.env['res.currency'].search([
                ('name', '=', code)
            ], limit=1)
            
            if currency:
                self.env['res.currency.rate'].create({
                    'currency_id': currency.id,
                    'name': fields.Date.today(),
                    'rate': 1.0 / rate,
                    'company_id': self.env.company.id
                })
```

### 6.3 API Architecture

| Principle | Implementation |
|-----------|----------------|
| Versioning | `/api/v1/` path |
| Authentication | API Key + OAuth 2.0 |
| Rate Limiting | 100 req/min |
| Pagination | Limit/Offset |
| Error Format | JSON with code/message |

---

## 7. SECURITY ARCHITECTURE OVERVIEW

### 7.1 Authentication Architecture

**Methods:**
| Method | Use Case |
|--------|----------|
| Username/Password | Web login |
| API Key | External integrations |
| Session Cookie | Web client |
| 2FA (TOTP) | Admin users |

**Password Policy:**
- Minimum 8 characters
- Uppercase, lowercase, numeric, special required
- 90-day expiration
- 5-password history

### 7.2 Authorization Architecture

**RBAC Implementation:**

```csv
# ir.model.access.csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_lc_manager,lc.manager,model_lc_management,group_lc_manager,1,1,1,1
access_lc_finance,lc.finance,model_lc_management,group_account_manager,1,0,0,0
access_lc_procurement,lc.procurement,model_lc_management,group_procurement_user,1,1,1,0
```

### 7.3 Data Protection Architecture

| Layer | Encryption |
|-------|------------|
| Transport | TLS 1.3 |
| Database | AES-256 |
| Backups | AES-256 |
| API Keys | bcrypt |

---

## 8. SCALABILITY ARCHITECTURE

### 8.1 Horizontal Scaling

**Kubernetes HPA:**
- Min replicas: 2
- Max replicas: 10
- CPU threshold: 70%
- Memory threshold: 80%

### 8.2 Vertical Scaling

| Phase | Users | CPU | RAM |
|-------|-------|-----|-----|
| Phase 1 | 60 | 4 cores | 16 GB |
| Phase 2 | 100 | 8 cores | 32 GB |
| Phase 3 | 150+ | 16 cores | 64 GB |

### 8.3 Database Scaling

- Read replicas for reporting
- Connection pooling (PgBouncer)
- Query optimization with indexes

---

## 9. PERFORMANCE STRATEGY

### 9.1 Caching Strategy

| Type | Technology | TTL |
|------|------------|-----|
| ORM Cache | Odoo native | 5 min |
| Query Cache | Redis | 10 min |
| Session | Redis | 7 days |
| Static Assets | Nginx | 1 year |

### 9.2 Query Optimization

**Indexing:**
```sql
CREATE INDEX idx_lc_state ON lc_management(state);
CREATE INDEX idx_lc_partner ON lc_management(partner_id);
CREATE INDEX idx_lc_dates ON lc_management(opening_date, expiry_date);
```

### 9.3 Frontend Optimization

- Asset bundling
- Lazy loading
- CDN for static files

---

## 10. DISASTER RECOVERY ARCHITECTURE

### 10.1 Backup Strategy

| Type | Frequency | Retention |
|------|-----------|-----------|
| Database Full | Daily 2 AM | 30 days |
| Incremental | Every 6 hours | 7 days |
| File Store | Daily 3 AM | 30 days |
| WAL Archive | Continuous | 7 days |

### 10.2 Failover Mechanisms

- Patroni for PostgreSQL failover
- Kubernetes pod rescheduling
- Health checks and auto-recovery

### 10.3 RTO/RPO Targets

| Metric | Target |
|--------|--------|
| RTO | <= 4 hours |
| RPO | <= 24 hours |
| MTTR | <= 2 hours |

---

## 11. APPENDICES

### Appendix A: Technology Compliance Matrix

| Requirement | Technology | Verification |
|-------------|------------|--------------|
| Python 3.11+ | Python 3.11.7 | python --version |
| PostgreSQL 15+ | PostgreSQL 15.5 | SELECT version() |
| Ubuntu 24.04 | Ubuntu 24.04 LTS | lsb_release -a |
| Nginx 1.24 | Nginx 1.24.0 | nginx -v |
| Docker 24.x | Docker 24.0.7 | docker --version |
| Kubernetes 1.28+ | Kubernetes 1.28.3 | kubectl version |
| Redis 7.x | Redis 7.2.3 | redis-server --version |
| Zero License | All OSS | License audit |
| SSL/TLS 1.3 | Nginx config | SSL Labs test |
| Response <3s | Caching | Lighthouse |
| 100+ Users | HPA | Load test |

### Appendix B: Architecture Diagrams

**Deployment Architecture:**
```
Internet -> CloudFlare/WAF -> Nginx LB -> Odoo Pods (2-10) -> PostgreSQL/Redis
```

**Network Architecture:**
```
VPC 10.0.0.0/16
  - Public Subnet: Nginx, VPN Gateway
  - Private Subnet: Odoo, PostgreSQL, Redis
```

### Appendix C: Glossary

| Term | Definition |
|------|------------|
| **ACID** | Atomicity, Consistency, Isolation, Durability |
| **BoM** | Bill of Materials |
| **CRUD** | Create, Read, Update, Delete |
| **FEFO** | First Expiry First Out |
| **HPA** | Horizontal Pod Autoscaler |
| **HS Code** | Harmonized System Code |
| **LC** | Letter of Credit |
| **OWL** | Odoo Web Library |
| **RBAC** | Role-Based Access Control |
| **RPO** | Recovery Point Objective |
| **RTO** | Recovery Time Objective |

---

**Document Approval:**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Lead Enterprise Architect | | | |
| Technical Lead | | | |
| Project Manager | | | |
| Managing Director | | | |

---

*End of Document - FND-001 System Architecture Document*
