# COMPREHENSIVE TECHNOLOGY STACK
## Smart Distribution ERP Implementation
### Odoo 19 Community Edition + OCA/Free Marketplace Modules - Full Compliance with RFP, BRD, URD

---

**Document Information**

| Attribute | Details |
|-----------|---------|
| **Document Title** | Comprehensive Technology Stack Specification |
| **Project Name** | Smart Distribution UniERP Ver 19.00 Implementation |
| **Client** | Smart Distribution (Pvt.) Ltd |
| **Platform** | Odoo 19 Community Edition + OCA Community Modules + Free Third-Party Addons (Zero License Cost) |
| **Version** | 2.0 |
| **Date** | March 01, 2026 |
| **Status** | Revised - 3-Tier Module Strategy (Core + OCA/Free Modules + Custom) |
| **Previous Version** | 1.0 (February 03, 2026) - Odoo 19 CE + Custom Development Only |
| **Classification** | Technical Specification Document |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Technology Stack Overview](#2-technology-stack-overview)
3. [Core Platform Technologies](#3-core-platform-technologies)
4. [Free Community & Marketplace Module Strategy](#4-free-community--marketplace-module-strategy)
5. [OCA Module Detailed Catalog](#5-oca-module-detailed-catalog)
6. [Third-Party Free Module Catalog](#6-third-party-free-module-catalog)
7. [Module Sourcing & Governance Strategy](#7-module-sourcing--governance-strategy)
8. [Frontend Technology Stack](#8-frontend-technology-stack)
9. [Backend Technology Stack](#9-backend-technology-stack)
10. [Database Technology Stack](#10-database-technology-stack)
11. [Infrastructure Technologies](#11-infrastructure-technologies)
12. [Integration Technologies](#12-integration-technologies)
13. [Security Technologies](#13-security-technologies)
14. [DevOps and CI/CD Technologies](#14-devops-and-cicd-technologies)
15. [Monitoring and Analytics Technologies](#15-monitoring-and-analytics-technologies)
16. [Mobile Technologies](#16-mobile-technologies)
17. [Custom Module Technologies](#17-custom-module-technologies)
18. [RFP/BRD/URD Compliance Matrix](#18-rfpbrdurd-compliance-matrix)
19. [Technology Recommendations](#19-technology-recommendations)
20. [Appendices](#20-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document defines the comprehensive technology stack for Smart Distribution's ERP implementation, ensuring full compliance with the requirements specified in the Request for Proposal (RFP), Business Requirements Document (BRD), and User Requirements Document (URD).

**Version 2.0 Approach Change:** This revision adopts a **3-Tier Module Strategy** that maximizes the use of free, battle-tested community and marketplace modules before resorting to custom development. The previous v1.0 approach (Odoo 19 CE + Custom Development) has been replaced with:

- **Tier 1 — Odoo 19 CE Core:** Native modules included with Odoo Community Edition
- **Tier 2 — OCA & Free Marketplace Modules:** 45+ production-ready modules from the Odoo Community Association (OCA), Cybrosys (OpenHRMS), Odoo Mates, and other trusted open-source providers — all at zero license cost
- **Tier 3 — Custom Development:** Only for Smart Distribution-specific requirements with no existing community solution (reduced from 8 to 5 custom modules)

This 3-tier approach reduces custom development effort by an estimated 40-50%, accelerates delivery timelines, and leverages code maintained by thousands of contributors across 50+ countries.

### 1.2 Strategic Technology Decisions

| Decision | Rationale | RFP/BRD Alignment |
|----------|-----------|-------------------|
| **Odoo 19 CE** | Zero license cost, open source | RFP Section 1.4: Strategic Imperative |
| **OCA Community Modules (45+)** | 1000+ production-ready modules, zero cost, community-maintained | Reduces custom dev by ~40-50%, accelerates delivery |
| **Free Marketplace Modules (8+)** | Battle-tested by thousands of users, zero cost | Fills CE-to-Enterprise gaps (accounting, payroll, HR) |
| **Python 3.11** | Odoo 19 compatibility, performance | RFP Section 7.1.2: Technology Stack |
| **PostgreSQL 15** | Enterprise-grade, ACID compliance | RFP Section 7.1.2: Technology Stack |
| **Ubuntu 24.04 LTS** | Long-term support, stability | RFP Section 7.1.2: Technology Stack |
| **Docker/Kubernetes** | Scalability, deployment efficiency | RFP Section 7.2: Hosting |

### 1.3 Zero License Cost Commitment

**As mandated by RFP Section 8.1:**

| Component | License Type | Cost |
|-----------|--------------|------|
| Odoo 19 CE | AGPL-3 | **BDT 0** |
| OCA Modules (45+) | AGPL-3 / LGPL-3 | **BDT 0** |
| Free Marketplace Modules (8+) | LGPL-3 / Various OSS | **BDT 0** |
| Python | PSF License | **BDT 0** |
| PostgreSQL | PostgreSQL License | **BDT 0** |
| Ubuntu | GPL | **BDT 0** |
| Nginx | BSD 2-Clause | **BDT 0** |
| Redis | BSD License | **BDT 0** |
| Docker | Apache 2.0 | **BDT 0** |
| **Total Software License** | | **BDT 0** |

### 1.4 Implementation Approach Philosophy

```
┌─────────────────────────────────────────────────────────────────┐
│              3-TIER MODULE STRATEGY OVERVIEW                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  TIER 1: Odoo 19 CE Core Modules                                │
│  ════════════════════════════════                                │
│  • Sales, Purchase, Inventory, Manufacturing, Accounting, HR    │
│  • Base platform with ORM, workflow engine, security framework  │
│  • Coverage: ~50% of RFP requirements                           │
│                                                                  │
│  TIER 2: OCA + Free Marketplace Modules                         │
│  ═══════════════════════════════════════                         │
│  • 45+ OCA modules (community-maintained, AGPL-3/LGPL-3)       │
│  • 8+ marketplace free modules (Cybrosys, Odoo Mates, etc.)    │
│  • Coverage: ~35% of RFP requirements                           │
│  • Sources: github.com/OCA, apps.odoo.com (Free filter)        │
│                                                                  │
│  TIER 3: Custom Development (Reduced Scope)                     │
│  ══════════════════════════════════════════                      │
│  • 5 custom modules (down from 8 in v1.0)                       │
│  • Only for Bangladesh-specific / no-market-equivalent needs    │
│  • LC Management, Landing Cost, Bangladesh VAT, Mobile, Reports │
│  • Coverage: ~15% of RFP requirements                           │
│                                                                  │
│  DECISION RULE: Always check OCA/Marketplace FIRST before       │
│  building custom. Custom development is the LAST resort.        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 1.5 Version 2.0 Change Summary — Modules Replaced by Community Alternatives

| v1.0 Custom Module | v2.0 Replacement | Source | Rationale |
|---------------------|------------------|--------|-----------|
| `sd_credit_control` | `account_credit_control` + `partner_credit_limit` | OCA/credit-control | Mature OCA module with follow-up workflows, credit limit enforcement |
| `sd_approval_workflow` | `base_tier_validation` + `sale_tier_validation` + `purchase_tier_validation` | OCA/server-ux, OCA/sale-workflow | Generic multi-tier approval framework, extensible to any model |
| `sd_expiry_alert` | Native `product_expiry` + OCA enhancement | Odoo Core + OCA | Odoo 19 built-in expiry alerts with red banner, lot-level tracking |
| *Excel reports (within sd_reports)* | `report_xlsx` + `mis_builder` | OCA/reporting-engine | Production-grade Excel export and KPI report builder |
| *Audit trail (planned)* | `auditlog` | OCA/server-tools | Records create/read/write/delete operations with full history |
| *Bank reconciliation (planned)* | `account_reconciliation_widget` | OCA/account-reconcile | Restores Enterprise-level reconciliation UI for Community Edition |

---

## 2. TECHNOLOGY STACK OVERVIEW

### 2.1 Complete Technology Architecture (v2.0 — 3-Tier Module Strategy)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│           SMART DISTRIBUTION ERP TECHNOLOGY STACK (v2.0)                      │
│           3-Tier: Odoo Core + OCA/Free Modules + Custom Dev                  │
└──────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────────┐
│                           PRESENTATION LAYER                                  │
├──────────────────────────────────────────────────────────────────────────────┤
│  Web Client             │ Mobile PWA          │ API Consumers                │
│  ────────────────────── │ ────────────────── │ ────────────────             │
│  • OWL Framework 2.x    │ • Vue.js 3 PWA     │ • External Systems           │
│  • QWeb Templates       │ • Workbox Offline   │ • E-commerce APIs            │
│  • Bootstrap 4.x        │ • Geolocation API   │ • Payment Gateways           │
│  • Chart.js             │ • QuaggaJS Barcode  │ • Bangladesh Bank API        │
│  • OCA web_responsive   │                     │                              │
└──────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER (3-TIER MODULES)                         │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  TIER 1: Odoo 19 CE Core Modules (~50% coverage)                             │
│  ════════════════════════════════════════════════                             │
│  │ Sales & CRM    │ Purchase      │ Inventory    │ Manufacturing │           │
│  │ • sale         │ • purchase    │ • stock      │ • mrp         │           │
│  │ • sale_mgmt    │ • purchase_   │ • stock_acct │ • mrp_account │           │
│  │ • crm          │   requisition │ • product_   │ • quality     │           │
│  │                │               │   expiry     │ • maintenance │           │
│  ├────────────────┼───────────────┼──────────────┼───────────────┤           │
│  │ Accounting     │ HR            │ Productivity │ Base          │           │
│  │ • account      │ • hr          │ • project    │ • base        │           │
│  │ • account_     │ • hr_attend   │ • calendar   │ • web         │           │
│  │   payment      │ • hr_holidays │ • board      │ • mail        │           │
│  │ • account_asset│ • hr_expense  │              │ • portal      │           │
│  └────────────────┴───────────────┴──────────────┴───────────────┘           │
│                                                                               │
│  TIER 2: OCA + Free Marketplace Modules (~35% coverage)                      │
│  ══════════════════════════════════════════════════════                       │
│  │ OCA Modules (45+)                        │ Free Marketplace (8+)     │   │
│  │ • web_responsive (UI)                    │ • om_account_accountant   │   │
│  │ • account_financial_report (Accounting)  │ • accounting_pdf_reports  │   │
│  │ • account_credit_control (Credit)        │ • base_accounting_kit     │   │
│  │ • base_tier_validation (Approvals)       │ • ohrms_core (HR/Payroll) │   │
│  │ • report_xlsx (Excel Reports)            │ • hrms_dashboard          │   │
│  │ • mis_builder (KPI Reports)              │ • ohrms_loan              │   │
│  │ • auditlog (Audit Trail)                 │ • backend_theme           │   │
│  │ • stock_barcodes (Barcode Scanner)       │ • odoo_debranding         │   │
│  │ • connector (Integration Framework)      │                           │   │
│  │ • dms (Document Management)              │                           │   │
│  │ • password_security (Auth)               │                           │   │
│  │ • [+35 more modules...]                  │                           │   │
│  └──────────────────────────────────────────┴───────────────────────────┘   │
│                                                                               │
│  TIER 3: Custom Development (~15% coverage, REDUCED from v1.0)               │
│  ═════════════════════════════════════════════════════════════                │
│  │ sd_lc_management   │ sd_landing_cost   │ sd_bangladesh_vat │             │
│  │ (LC Management)    │ (Landing Cost     │ (VAT/AIT/NBR      │             │
│  │                    │  Calculator)      │  Compliance)      │             │
│  ├────────────────────┼───────────────────┼───────────────────┤             │
│  │ sd_mobile_sales    │ sd_reports        │                   │             │
│  │ (Mobile Sales PWA) │ (BD-specific      │                   │             │
│  │                    │  Reports)         │                   │             │
│  └────────────────────┴───────────────────┴───────────────────┘             │
│                                                                               │
│  Python 3.11 | Werkzeug WSGI | Gevent | Workers | Cron Threads              │
└──────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                            DATA LAYER                                         │
├──────────────────────────────────────────────────────────────────────────────┤
│  PostgreSQL 15         │ Redis 7.x           │ File Storage                  │
│  ───────────────────── │ ──────────────────  │ ─────────────────             │
│  • Primary Database    │ • Session Store     │ • Document Attachments        │
│  • Read Replicas       │ • Long-polling      │ • Report Cache                │
│  • Backup/Recovery     │ • Rate Limiting     │ • LC Documents                │
│  • JSONB Storage       │                     │ • VAT Challans                │
└──────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                         INFRASTRUCTURE LAYER                                  │
├──────────────────────────────────────────────────────────────────────────────┤
│  Cloud/On-Premise      │ Containerization    │ Orchestration                 │
│  ───────────────────── │ ──────────────────  │ ─────────────────             │
│  • AWS/DigitalOcean/   │ • Docker 24.x       │ • Kubernetes 1.28+            │
│    On-Premise          │ • Docker Compose    │ • Helm Charts                 │
│  • Ubuntu 24.04 LTS    │ • Container Registry│ • Auto-scaling                │
│  • Nginx 1.24          │                     │                               │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Technology Layers Summary

| Layer | Primary Technologies | Community Modules | Backup/Alternative |
|-------|---------------------|-------------------|-------------------|
| **Presentation** | OWL 2.x, QWeb, Bootstrap 4.x | OCA web_responsive, web_advanced_search | Progressive Web App |
| **Application** | Python 3.11, Odoo 19 CE | 45+ OCA modules, 8+ Marketplace modules | - |
| **Community Modules** | OCA (AGPL-3/LGPL-3), Cybrosys, Odoo Mates | Accounting, HR, Approvals, Credit, Reporting | Custom development fallback |
| **Data** | PostgreSQL 15, Redis 7.x | OCA account_reconciliation_widget | PostgreSQL 16 |
| **Infrastructure** | Ubuntu 24.04, Nginx, Docker | OCA connector framework | Debian 12, Apache |
| **Monitoring** | Grafana, Prometheus, Sentry | OCA auditlog, mail_tracking | ELK Stack |

### 2.3 Module Sourcing Decision Flow

```
┌──────────────────────────────────────────────────────────────┐
│              MODULE SOURCING DECISION TREE                     │
│                                                               │
│  New Requirement Identified                                   │
│          │                                                    │
│          ▼                                                    │
│  ┌───────────────────┐   YES                                 │
│  │ Available in Odoo  ├──────► USE TIER 1 (Core Module)      │
│  │ 19 CE Core?        │                                      │
│  └────────┬──────────┘                                       │
│           │ NO                                                │
│           ▼                                                   │
│  ┌───────────────────┐   YES                                 │
│  │ Available in OCA   ├──────► USE TIER 2A (OCA Module)      │
│  │ Community Modules? │        Fork if customization needed  │
│  └────────┬──────────┘                                       │
│           │ NO                                                │
│           ▼                                                   │
│  ┌───────────────────┐   YES                                 │
│  │ Available as Free  ├──────► USE TIER 2B (Marketplace)     │
│  │ Marketplace Module?│        Evaluate quality first        │
│  └────────┬──────────┘                                       │
│           │ NO                                                │
│           ▼                                                   │
│  ┌───────────────────┐                                       │
│  │ BUILD CUSTOM       │◄─── TIER 3 (Last Resort)             │
│  │ (sd_* module)      │     Only for BD-specific needs       │
│  └───────────────────┘                                       │
└──────────────────────────────────────────────────────────────┘
```

---

## 3. CORE PLATFORM TECHNOLOGIES

### 3.1 Odoo 19 Community Edition

**Version:** 19.0 (September 2025 Release)
**License:** AGPL-3.0 (Open Source)
**Cost:** Zero License Fee

#### Core Capabilities Aligned with RFP Requirements (v2.0 — 3-Tier Mapping)

| RFP Requirement | Module Solution | Source Tier | Status |
|-----------------|----------------|-------------|--------|
| Sales Management (RFP 5.1.1) | `sale`, `sale_management`, `crm` | Tier 1: Core | ✅ Native |
| Sales Approval Workflow | OCA `sale_tier_validation` + `base_tier_validation` | Tier 2A: OCA | 📦 OCA Module |
| Sales Order Types | OCA `sale_order_type` | Tier 2A: OCA | 📦 OCA Module |
| Purchase Management (RFP 5.1.2) | `purchase`, `purchase_requisition` | Tier 1: Core | ✅ Native |
| Purchase Approval Workflow | OCA `purchase_tier_validation` | Tier 2A: OCA | 📦 OCA Module |
| Purchase Discounts | OCA `purchase_discount` | Tier 2A: OCA | 📦 OCA Module |
| Inventory Management (RFP 5.1.3) | `stock`, `stock_landed_costs`, `product_expiry` | Tier 1: Core | ✅ Native |
| Barcode Scanner Operations | OCA `stock_barcodes`, `stock_barcodes_gs1` | Tier 2A: OCA | 📦 OCA Module |
| Batch Picking Operations | OCA `stock_picking_batch_extended` | Tier 2A: OCA | 📦 OCA Module |
| Quality Control | OCA `quality_control_oca` | Tier 2A: OCA | 📦 OCA Module |
| Manufacturing (RFP 5.1.4) | `mrp`, `mrp_account` | Tier 1: Core | ✅ Native |
| Accounting (RFP 5.1.5) | `account` + `om_account_accountant` (full accounting for CE) | Tier 1 + Tier 2B | ✅ Native + 📦 Free |
| Financial Reports (PDF/Excel) | OCA `account_financial_report` + `accounting_pdf_reports` | Tier 2A + 2B | 📦 OCA + Free |
| Bank Reconciliation | OCA `account_reconciliation_widget` | Tier 2A: OCA | 📦 OCA Module |
| KPI/MIS Reports | OCA `mis_builder` | Tier 2A: OCA | 📦 OCA Module |
| Excel Report Export | OCA `report_xlsx` | Tier 2A: OCA | 📦 OCA Module |
| Credit Control & Limits | OCA `account_credit_control` + `partner_credit_limit` | Tier 2A: OCA | 📦 OCA Module |
| HR Management (RFP 5.1.6) | `hr`, `hr_attendance` + OpenHRMS `ohrms_core` | Tier 1 + Tier 2B | ✅ Native + 📦 Free |
| Payroll Management | OpenHRMS payroll suite (`ohrms_core`, `hrms_dashboard`) | Tier 2B: Marketplace | 📦 Free Module |
| Loan Management | OpenHRMS `ohrms_loan` | Tier 2B: Marketplace | 📦 Free Module |
| Multi-Level Approvals | OCA `base_tier_validation` (generic, any model) | Tier 2A: OCA | 📦 OCA Module |
| Audit Trail (RFP 7.4.4) | OCA `auditlog` | Tier 2A: OCA | 📦 OCA Module |
| Product Brand Management | OCA `product_brand` | Tier 2A: OCA | 📦 OCA Module |
| Document Management | OCA `dms` | Tier 2A: OCA | 📦 OCA Module |
| LC Management (RFP 9.1) | Custom: `sd_lc_management` | Tier 3: Custom | 🔧 Custom Dev |
| Landing Cost (RFP 9.2) | Custom: `sd_landing_cost` | Tier 3: Custom | 🔧 Custom Dev |
| Bangladesh VAT/AIT (RFP 6.6.7) | Custom: `sd_bangladesh_vat` | Tier 3: Custom | 🔧 Custom Dev |
| Mobile Sales (RFP 5.7) | Custom: `sd_mobile_sales` | Tier 3: Custom | 🔧 Custom Dev |
| BD-Specific Reports | Custom: `sd_reports` | Tier 3: Custom | 🔧 Custom Dev |

#### Odoo 19 New Features Utilized

| Feature | Application in Smart Distribution |
|---------|-----------------------------------|
| **AI Agents** | Smart product descriptions, automated email composition |
| **GROUPING SETS** | Faster analytics for sales, inventory reports |
| **Enhanced UI** | Improved user experience, reduced training |
| **ESG Compliance** | Future-ready sustainability tracking |

### 3.2 Odoo Module Dependencies

```yaml
# ============================================================================
# SMART DISTRIBUTION ERP — 3-TIER MODULE DEPENDENCY MAP (v2.0)
# ============================================================================

# ──────────────────────────────────────────────────────────────────────────────
# TIER 1: Odoo 19 CE Core Modules (Native — included with Odoo Community)
# ──────────────────────────────────────────────────────────────────────────────

base_modules:
  - base
  - web
  - mail
  - portal

business_modules:
  # Sales & CRM
  - sale
  - sale_management
  - sale_crm
  - sale_stock
  - crm

  # Purchase
  - purchase
  - purchase_requisition
  - purchase_stock

  # Inventory
  - stock
  - stock_account
  - stock_landed_costs
  - product_expiry
  - barcodes

  # Manufacturing
  - mrp
  - mrp_account
  - quality_control
  - maintenance

  # Accounting
  - account
  - account_payment
  - account_budget
  - account_asset

  # HR
  - hr
  - hr_attendance
  - hr_holidays
  - hr_expense

  # Productivity
  - project
  - calendar
  - board

  # Localization
  - l10n_bd                         # Bangladesh fiscal localization (Chart of Accounts, VAT)

# ──────────────────────────────────────────────────────────────────────────────
# TIER 2A: OCA Community Association Modules (Free — AGPL-3 / LGPL-3)
# Source: github.com/OCA | odoo-community.org
# ──────────────────────────────────────────────────────────────────────────────

oca_modules:

  # ── Web & UI Enhancement ──────────────────────────────────────────────────
  - web_responsive                    # Responsive backend for all screen sizes (OCA/web)
  - web_advanced_search               # Advanced search across related fields (OCA/web)
  - web_dialog_size                   # Expand/restore dialog boxes with drag support (OCA/web)
  - web_m2x_options                   # Many2one/Many2many display control options (OCA/web)
  - web_listview_range_select         # Shift-key range selection in list views (OCA/web)
  - web_refresher                     # Refresh button for any view type (OCA/web)
  - web_search_with_and               # AND conditions in search bar (OCA/web)
  - web_tree_many2one_clickable       # Clickable many2one fields in tree views (OCA/web)
  - web_environment_ribbon            # Colored ribbon for staging/dev environments (OCA/web)
  - web_pivot_computed_measure        # Computed measures in pivot views (OCA/web)
  - web_no_bubble                     # Remove help bubbles from interface (OCA/web)

  # ── Accounting & Financial Reporting ──────────────────────────────────────
  - account_financial_report          # GL, Trial Balance, Aged Balance, Partner Ledger (OCA/account-financial-reporting)
  - mis_builder                       # KPI/Financial report builder with formulas (OCA/mis-builder)
  - account_reconciliation_widget     # Bank reconciliation UI restored for CE (OCA/account-reconcile)
  - account_reconcile_oca             # Enhanced bank statement reconciliation (OCA/account-reconcile)
  - account_payment_order             # Payment order & debit order management (OCA/account-payment)
  - account_invoice_merge             # Merge multiple draft invoices into one (OCA/account-invoicing)

  # ── Credit Control ───────────────────────────────────────────────────────
  - account_credit_control            # Customer credit control with follow-up policies (OCA/credit-control)
  - partner_credit_limit              # Partner credit limit enforcement on sales (OCA/credit-control)

  # ── Sales Workflow Enhancement ────────────────────────────────────────────
  - sale_order_type                   # Define sale order types with default settings (OCA/sale-workflow)
  - sale_order_line_sequence          # Propagate SO line sequence to invoices/pickings (OCA/sale-workflow)
  - sale_tier_validation              # Multi-level sale order approval workflow (OCA/sale-workflow)

  # ── Purchase Workflow Enhancement ─────────────────────────────────────────
  - purchase_tier_validation          # Multi-level purchase order approval workflow (OCA/purchase-workflow)
  - purchase_discount                 # Discount fields on purchase order lines (OCA/purchase-workflow)

  # ── Approval Framework (Generic) ─────────────────────────────────────────
  - base_tier_validation              # Abstract multi-tier approval for any model (OCA/server-ux)

  # ── Stock & Logistics ────────────────────────────────────────────────────
  - stock_barcodes                    # Barcode scanner interface for inventory/picking (OCA/stock-logistics-barcode)
  - stock_barcodes_gs1                # GS1-128 barcode standard support (OCA/stock-logistics-barcode)
  - stock_picking_batch_extended      # Extended batch picking with grouping (OCA/stock-logistics-workflow)
  - quality_control_oca               # Quality inspections on stock moves (OCA/manufacture)

  # ── Reporting Engine ─────────────────────────────────────────────────────
  - report_xlsx                       # Generate Excel XLSX reports from Odoo (OCA/reporting-engine)
  - report_xlsx_helper                # Helper utilities for XLSX report generation (OCA/reporting-engine)

  # ── Partner & Contact Management ─────────────────────────────────────────
  - partner_firstname                 # Separate First Name / Last Name fields (OCA/partner-contact)
  - partner_contact_access_link       # Open full contact form from company form (OCA/partner-contact)

  # ── Product Management ───────────────────────────────────────────────────
  - product_brand                     # Product brand management with logo/partner (OCA/brand)

  # ── Server Tools & Utilities ─────────────────────────────────────────────
  - auditlog                          # Audit trail: log create/read/write/delete (OCA/server-tools)
  - queue_job                         # Background job queue for async processing (OCA/queue)
  - base_name_search_improved         # Flexible search with custom field inclusion (OCA/server-tools)
  - date_range                        # Global date range filters for views (OCA/server-ux)
  - server_action_mass_edit           # Bulk editing of multiple records (OCA/server-ux)

  # ── Communication & Mail ─────────────────────────────────────────────────
  - mail_debrand                      # Remove "Powered by Odoo" from emails (OCA/social)
  - mail_tracking                     # Track email delivery status in chatter (OCA/social)

  # ── Connector & Integration Framework ────────────────────────────────────
  - connector                         # Generic bi-directional connector framework (OCA/connector)
  - base_rest                         # REST API framework for Odoo (OCA/rest-api)

  # ── Document Management ──────────────────────────────────────────────────
  - dms                               # Document Management System with portal (OCA/dms)

  # ── Authentication & Security ────────────────────────────────────────────
  - password_security                 # Company-level password policy enforcement (OCA/server-auth)
  - auth_signup_verify_email          # Force email verification on signup (OCA/server-auth)

# ──────────────────────────────────────────────────────────────────────────────
# TIER 2B: Odoo Apps Store Free Modules (Free — from trusted third-party partners)
# Source: apps.odoo.com (Free filter) | Partner GitHub repositories
# ──────────────────────────────────────────────────────────────────────────────

marketplace_free_modules:

  # ── Accounting Enhancement (Community Edition Gaps) ──────────────────────
  - om_account_accountant             # Full Accounting for CE: asset mgmt, budgets, follow-ups (Odoo Mates)
  - accounting_pdf_reports            # Financial PDF reports: GL, TB, P&L, BS (Cybrosys)
  - base_accounting_kit               # Full Accounting Kit: comprehensive CE accounting (Cybrosys)

  # ── HR & Payroll — OpenHRMS Suite (Cybrosys Technologies) ────────────────
  - ohrms_core                        # OpenHRMS Core: complete HR solution for CE (Cybrosys)
  - hrms_dashboard                    # HR Dashboard: real-time analytics & KPIs (Cybrosys)
  - ohrms_loan                        # Loan Management: requests, approvals, payroll deduction (Cybrosys)

  # ── Backend Theme & UX ───────────────────────────────────────────────────
  - backend_theme                     # Modern backend theme for Odoo 19 CE (selected vendor)

  # ── Debranding ───────────────────────────────────────────────────────────
  - odoo_debranding                   # Remove Odoo branding from UI and emails

# ──────────────────────────────────────────────────────────────────────────────
# TIER 3: Custom Development (Smart Distribution-Specific — REDUCED from v1.0)
# Only modules with NO existing community equivalent
# ──────────────────────────────────────────────────────────────────────────────

custom_modules:
  - sd_lc_management                  # Letter of Credit Management (RFP 9.1) — Bangladesh banking
  - sd_landing_cost                   # Landing Cost Calculator (RFP 9.2) — BD customs duties
  - sd_bangladesh_vat                 # VAT/AIT/NBR Compliance (RFP 6.6.7) — Bangladesh tax
  - sd_mobile_sales                   # Mobile Sales PWA Enhancement (RFP 5.7)
  - sd_reports                        # Bangladesh-specific custom reports

# REMOVED from v1.0 (replaced by OCA/marketplace modules):
# - sd_credit_control      → OCA: account_credit_control + partner_credit_limit
# - sd_approval_workflow   → OCA: base_tier_validation + sale/purchase_tier_validation
# - sd_expiry_alert        → Native: product_expiry (Odoo 19 built-in expiry alerts)
```

---

## 4. FREE COMMUNITY & MARKETPLACE MODULE STRATEGY

### 4.1 Strategic Rationale

The Odoo Community Association (OCA) maintains **250+ repositories** with **1000+ production-ready modules**, developed and maintained by thousands of contributors across 50+ countries. All OCA modules are free under AGPL-3 or LGPL-3 licenses.

Additionally, the Odoo Apps Store hosts thousands of free modules from trusted partners such as Cybrosys Technologies (OpenHRMS suite), Odoo Mates (accounting), and Tecnativa (web/UI enhancements).

**By adopting a "community-first" strategy, Smart Distribution achieves:**

| Benefit | Impact |
|---------|--------|
| **Reduced Custom Development** | ~40-50% less custom code to build and maintain |
| **Faster Time-to-Market** | Pre-built, tested modules accelerate delivery |
| **Higher Quality** | Community modules are battle-tested by thousands of users |
| **Zero License Cost** | All OCA and selected marketplace modules are free |
| **Ongoing Maintenance** | Community handles bug fixes, security patches, version upgrades |
| **Standards Compliance** | OCA modules follow Odoo coding standards and best practices |

### 4.2 Module Selection Criteria

Every free community/marketplace module must be evaluated against these criteria before adoption:

| Criterion | Minimum Threshold | Weight |
|-----------|-------------------|--------|
| **Odoo 19 Compatibility** | Must have 19.0 branch or verified migration path | Critical |
| **License** | AGPL-3 or LGPL-3 (compatible with Odoo CE) | Critical |
| **Maintenance Status** | Active — updated within last 6 months | High |
| **Downloads/Installs** | 500+ downloads on Odoo Apps Store or active OCA repo | Medium |
| **GitHub Stars/Forks** | Positive community engagement indicators | Medium |
| **Test Coverage** | Unit tests present; CI/CD passing on OCA repos | Medium |
| **Documentation** | README with installation/configuration instructions | Medium |
| **Dependencies** | Minimal external dependencies; no paid module deps | High |
| **Provider Reputation** | OCA, Cybrosys, Tecnativa, or established contributor | High |

### 4.3 Module Sourcing Decision Tree

```
Requirement Identified
        │
        ▼
┌─────────────────────┐
│ 1. Check Odoo 19 CE │──── Available? ──── YES ──► USE CORE MODULE
│    Core Modules      │                            (Tier 1)
└──────────┬──────────┘
           │ NO
           ▼
┌─────────────────────┐
│ 2. Check OCA GitHub │──── Available? ──── YES ──► USE OCA MODULE
│    Repositories      │    (19.0 branch)           (Tier 2A)
│    github.com/OCA    │
└──────────┬──────────┘
           │ NO
           ▼
┌─────────────────────┐
│ 3. Check Odoo Apps  │──── Available? ──── YES ──► USE FREE MODULE
│    Store (Free)      │    (Free, trusted)         (Tier 2B)
│    apps.odoo.com     │
└──────────┬──────────┘
           │ NO
           ▼
┌─────────────────────┐
│ 4. Check if OCA     │──── Viable? ────── YES ──► EXTEND OCA MODULE
│    module can be     │    (<20% custom)           (Tier 2A + Custom)
│    extended/forked   │
└──────────┬──────────┘
           │ NO
           ▼
┌─────────────────────┐
│ 5. BUILD CUSTOM     │◄── Last Resort ──── Only for BD-specific
│    MODULE (sd_*)     │                    requirements
│                      │                    (Tier 3)
└─────────────────────┘
```

### 4.4 License Compliance Matrix

| License | Type | Copyleft Scope | Compatible with Odoo CE | OCA Usage |
|---------|------|---------------|------------------------|-----------|
| **AGPL-3** | Strong Copyleft | Entire application (network use) | Yes (Odoo CE is AGPL-3) | Primary |
| **LGPL-3** | Weak Copyleft | Only the module itself | Yes | Common |
| **GPL-3** | Strong Copyleft | Entire application | Yes (compatible with AGPL-3) | Rare |
| **MIT/BSD** | Permissive | None | Yes | Utilities |

**Compliance Notes:**
- All custom `sd_*` modules will be licensed under AGPL-3 to maintain compatibility
- OCA modules must retain their original license headers
- Any modifications to OCA modules should be contributed back upstream when possible

---

## 5. OCA MODULE DETAILED CATALOG

### 5.1 Web & UI Enhancement Modules

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `web_responsive` | OCA/web | LGPL-3 | Responsive backend for mobile/tablet/desktop | RFP 7.5.1 |
| `web_advanced_search` | OCA/web | AGPL-3 | Advanced search across related fields | General UX |
| `web_dialog_size` | OCA/web | LGPL-3 | Expand/restore dialog boxes with drag support | General UX |
| `web_m2x_options` | OCA/web | AGPL-3 | Many2one/Many2many field display control | General UX |
| `web_listview_range_select` | OCA/web | AGPL-3 | Shift-key range selection in list views | General UX |
| `web_refresher` | OCA/web | AGPL-3 | Refresh button for any view | General UX |
| `web_search_with_and` | OCA/web | AGPL-3 | AND conditions in search bar | General UX |
| `web_tree_many2one_clickable` | OCA/web | AGPL-3 | Clickable many2one in tree views | General UX |
| `web_environment_ribbon` | OCA/web | AGPL-3 | Colored ribbon for staging/dev identification | DevOps |
| `web_pivot_computed_measure` | OCA/web | AGPL-3 | Computed measures in pivot views | Reporting |
| `web_no_bubble` | OCA/web | AGPL-3 | Remove help bubbles from interface | General UX |

### 5.2 Accounting & Financial Modules

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `account_financial_report` | OCA/account-financial-reporting | AGPL-3 | General Ledger, Trial Balance, Aged Balance, Partner Ledger | RFP 5.1.5 |
| `mis_builder` | OCA/mis-builder | AGPL-3 | KPI/Financial report builder with formulas (P&L, BS, CF) | RFP 5.1.5 |
| `account_reconciliation_widget` | OCA/account-reconcile | AGPL-3 | Bank reconciliation UI (restored from Enterprise) | RFP 5.1.5 |
| `account_reconcile_oca` | OCA/account-reconcile | AGPL-3 | Enhanced bank statement reconciliation | RFP 5.1.5 |
| `account_payment_order` | OCA/account-payment | AGPL-3 | Payment order and debit order management | RFP 5.1.5 |
| `account_invoice_merge` | OCA/account-invoicing | AGPL-3 | Merge multiple draft invoices into one | RFP 5.1.5 |

### 5.3 Credit Control Modules

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `account_credit_control` | OCA/credit-control | AGPL-3 | Customer credit control with follow-up policies | BRD 5.2 |
| `partner_credit_limit` | OCA/credit-control | AGPL-3 | Partner credit limit enforcement on sales orders | BRD 5.2 |

**Replaces:** Custom module `sd_credit_control` from v1.0

### 5.4 Sales Workflow Modules

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `sale_order_type` | OCA/sale-workflow | AGPL-3 | Define sale order types with default settings | RFP 5.1.1 |
| `sale_order_line_sequence` | OCA/sale-workflow | AGPL-3 | Propagate SO line sequence to invoices/pickings | RFP 5.1.1 |
| `sale_tier_validation` | OCA/sale-workflow | AGPL-3 | Multi-level sale order approval workflow | BRD 5.6 |

### 5.5 Purchase Workflow Modules

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `purchase_tier_validation` | OCA/purchase-workflow | AGPL-3 | Multi-level purchase order approval workflow | RFP 5.1.2 |
| `purchase_discount` | OCA/purchase-workflow | AGPL-3 | Discount fields on purchase order lines | RFP 5.1.2 |

### 5.6 Approval Framework

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `base_tier_validation` | OCA/server-ux | AGPL-3 | Abstract multi-tier approval for any Odoo model | BRD 5.6, URD 3 |

**Replaces:** Custom module `sd_approval_workflow` from v1.0. This OCA module provides a generic, extensible approval framework that can be applied to sales, purchases, stock pickings, invoices, and any other model.

### 5.7 Stock & Logistics Modules

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `stock_barcodes` | OCA/stock-logistics-barcode | AGPL-3 | Barcode scanner for inventory/picking operations | RFP 5.1.3 |
| `stock_barcodes_gs1` | OCA/stock-logistics-barcode | AGPL-3 | GS1-128 barcode standard support | RFP 5.1.3 |
| `stock_picking_batch_extended` | OCA/stock-logistics-workflow | AGPL-3 | Extended batch picking with grouping rules | RFP 5.1.3 |
| `quality_control_oca` | OCA/manufacture | AGPL-3 | Quality inspections triggered on stock moves | RFP 5.1.4 |

### 5.8 Reporting Engine Modules

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `report_xlsx` | OCA/reporting-engine | AGPL-3 | Generate Excel XLSX reports from Odoo | General |
| `report_xlsx_helper` | OCA/reporting-engine | AGPL-3 | Helper utilities for XLSX report generation | General |

### 5.9 Partner & Contact Management

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `partner_firstname` | OCA/partner-contact | AGPL-3 | Separate First Name / Last Name fields | URD 4 |
| `partner_contact_access_link` | OCA/partner-contact | AGPL-3 | Direct contact form access from company | General UX |

### 5.10 Product Management

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `product_brand` | OCA/brand | AGPL-3 | Product brand management with logo and partner | URD 8 |

### 5.11 Server Tools & Utilities

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `auditlog` | OCA/server-tools | AGPL-3 | Audit trail: log create/read/write/delete | RFP 7.4.4 |
| `queue_job` | OCA/queue | LGPL-3 | Background job queue for async processing | Performance |
| `base_name_search_improved` | OCA/server-tools | AGPL-3 | Flexible search with custom field inclusion | General UX |
| `date_range` | OCA/server-ux | AGPL-3 | Global date range filters for views | General UX |
| `server_action_mass_edit` | OCA/server-ux | AGPL-3 | Bulk editing of multiple records simultaneously | General UX |

### 5.12 Communication & Mail

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `mail_debrand` | OCA/social | AGPL-3 | Remove "Powered by Odoo" from emails | Branding |
| `mail_tracking` | OCA/social | AGPL-3 | Track email delivery status in chatter | URD 6 |

### 5.13 Connector & Integration Framework

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `connector` | OCA/connector | AGPL-3 | Generic bi-directional connector framework | RFP 10 |
| `base_rest` | OCA/rest-api | LGPL-3 | REST API framework for Odoo | RFP 10 |

### 5.14 Document Management

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `dms` | OCA/dms | LGPL-3 | Document Management System with portal sharing | URD 2 |

### 5.15 Authentication & Security

| Module | OCA Repository | License | Purpose | RFP Mapping |
|--------|---------------|---------|---------|-------------|
| `password_security` | OCA/server-auth | LGPL-3 | Company-level password policy enforcement | RFP 7.4.1 |
| `auth_signup_verify_email` | OCA/server-auth | AGPL-3 | Force email verification on signup | RFP 7.4.1 |

### 5.16 OCA Module Summary

| Category | Module Count | Key RFP Coverage |
|----------|-------------|------------------|
| Web & UI Enhancement | 11 | RFP 7.5.1 (Responsive Design) |
| Accounting & Financial | 6 | RFP 5.1.5 (Accounting) |
| Credit Control | 2 | BRD 5.2 (Credit Management) |
| Sales Workflow | 3 | RFP 5.1.1 (Sales) |
| Purchase Workflow | 2 | RFP 5.1.2 (Purchase) |
| Approval Framework | 1 | BRD 5.6, URD 3 (Approvals) |
| Stock & Logistics | 4 | RFP 5.1.3 (Inventory) |
| Reporting Engine | 2 | General (Excel exports) |
| Partner & Contact | 2 | URD 4 (Customer fields) |
| Product Management | 1 | URD 8 (Product hierarchy) |
| Server Tools & Utilities | 5 | RFP 7.4.4 (Audit trail) |
| Communication & Mail | 2 | URD 6 (Notifications) |
| Connector & Integration | 2 | RFP 10 (Integration) |
| Document Management | 1 | URD 2 (Document attachments) |
| Authentication & Security | 2 | RFP 7.4.1 (Authentication) |
| **TOTAL OCA MODULES** | **46** | |

---

## 6. THIRD-PARTY FREE MODULE CATALOG

### 6.1 Accounting Enhancement Modules

These modules fill the gap between Odoo Community Edition's basic invoicing and the full accounting capabilities available in Enterprise Edition.

| Module | Provider | License | Version | Purpose |
|--------|----------|---------|---------|---------|
| `om_account_accountant` | Odoo Mates | LGPL-3 | 19.0 | Full Accounting for CE: Financial Reports, Asset Management, Budget Management, Bank Statement Import, Daily Reports, Customer Follow-ups, Recurring Payments |
| `accounting_pdf_reports` | Cybrosys Technologies | LGPL-3 | 19.0 | Financial PDF reports: General Ledger, Trial Balance, Profit & Loss, Balance Sheet, Partner Ledger, Journals Audit, Aged Partner Balance, Tax Report |
| `base_accounting_kit` | Cybrosys Technologies | LGPL-3 | 19.0 | Comprehensive Accounting Kit for CE: combines multiple accounting enhancements into a single module |

### 6.2 HR & Payroll — OpenHRMS Suite (Cybrosys Technologies)

The OpenHRMS suite provides a complete HR management solution for Odoo Community Edition, filling the gap left by the Enterprise-only `hr_payroll` module.

| Module | Provider | License | Version | Purpose |
|--------|----------|---------|---------|---------|
| `ohrms_core` | Cybrosys (OpenHRMS) | LGPL-3 | 19.0 | OpenHRMS Core: complete HR solution with real-time dashboard, all essential HR tools |
| `hrms_dashboard` | Cybrosys (OpenHRMS) | LGPL-3 | 19.0 | HR Dashboard: real-time analytics for timesheets, contracts, leave analysis, KPIs |
| `ohrms_loan` | Cybrosys (OpenHRMS) | LGPL-3 | 19.0 | Loan Management: employee loan requests, dual-layer approval (HR + Accounting), automatic payroll deduction of installments |

### 6.3 Backend Theme & Debranding

| Module | Provider | License | Version | Purpose |
|--------|----------|---------|---------|---------|
| `backend_theme` | Selected Vendor | LGPL-3 | 19.0 | Modern backend theme with improved navigation and UX for Odoo 19 CE |
| `odoo_debranding` | Community | LGPL-3 | 19.0 | Remove Odoo branding from UI, browser title, emails, and system messages |

### 6.4 Third-Party Module Summary

| Category | Module Count | Provider | Cost |
|----------|-------------|----------|------|
| Accounting Enhancement | 3 | Odoo Mates, Cybrosys | **BDT 0** |
| HR & Payroll (OpenHRMS) | 3 | Cybrosys Technologies | **BDT 0** |
| Backend Theme & Debranding | 2 | Community | **BDT 0** |
| **TOTAL MARKETPLACE MODULES** | **8** | | **BDT 0** |

---

## 7. MODULE SOURCING & GOVERNANCE STRATEGY

### 7.1 Module Installation Sources

| Source | Priority | URL | Module Count |
|--------|----------|-----|-------------|
| **OCA GitHub** | 1st (Primary) | `github.com/OCA` | 46 modules |
| **Odoo Apps Store (Free)** | 2nd | `apps.odoo.com` (Free filter, 19.0) | 8 modules |
| **Partner GitHub** | 3rd | `github.com/CybroOdoo` (OpenHRMS) | As needed |
| **PyPI (OCA)** | Alternative | `pypi.org/user/OCA/` | pip installable |

### 7.2 Version Compatibility Strategy

```
Priority Order for Module Version Selection:
──────────────────────────────────────────

1. Use 19.0 branch directly (if available on OCA GitHub)
2. Use 19.0 version from Odoo Apps Store
3. Migrate from 18.0 branch (if 19.0 not yet available)
   - Use OCA migration tools: github.com/OCA/maintainer-tools
   - Test thoroughly before production deployment
4. Fork and adapt (last resort for critical modules)
```

### 7.3 Module Update & Upgrade Policy

| Activity | Frequency | Responsibility |
|----------|-----------|---------------|
| **Security patches** | Within 48 hours of OCA release | DevOps team |
| **Bug fix updates** | Monthly review, apply as needed | Development team |
| **Feature updates** | Quarterly evaluation | Technical lead |
| **Major version upgrade** | With Odoo version upgrade cycle | Project team |
| **Dependency audit** | Monthly automated scan | CI/CD pipeline |

### 7.4 Risk Mitigation for Community Modules

| Risk | Mitigation Strategy |
|------|---------------------|
| **Module abandoned** | Fork to company GitHub; OCA modules rarely abandoned due to community governance |
| **Breaking changes** | Pin module versions in requirements; test in staging before production |
| **Security vulnerability** | Subscribe to OCA security mailing list; automated dependency scanning |
| **Incompatibility after Odoo update** | Maintain staging environment; test all modules before version upgrade |
| **Missing feature** | Extend OCA module with custom glue module rather than forking |
| **Performance issues** | Profile before adoption; use `queue_job` for heavy operations |

### 7.5 Contribution Back to Community

Smart Distribution commits to contributing bug fixes and improvements back to the OCA community:

- Bug fixes discovered during implementation will be submitted as pull requests to OCA repositories
- Custom extensions that have general applicability will be proposed as new OCA modules
- Development team will follow OCA contribution guidelines: `odoo-community.org/page/contributing`

---

## 8. FRONTEND TECHNOLOGY STACK

### 8.1 Web Client Technologies

> **v2.0 Enhancement:** OCA `web_responsive` and 10+ OCA web UI modules are now integrated to enhance the frontend without custom development.

#### OCA Web UI Enhancement Modules (Tier 2A)

| Module | Source | Purpose |
|--------|--------|---------|
| `web_responsive` | OCA/web | Fully responsive backend for mobile/tablet |
| `web_advanced_search` | OCA/web | Advanced search filters with domain builder |
| `web_dialog_size` | OCA/web | Expandable/draggable dialog windows |
| `web_m2x_options` | OCA/web | M2O/M2M display control options |
| `web_listview_range_select` | OCA/web | Shift-click range selection in list views |
| `web_refresher` | OCA/web | Manual view refresh button |
| `web_search_with_and` | OCA/web | AND conditions in search bar |
| `web_tree_many2one_clickable` | OCA/web | Clickable Many2one fields in tree views |
| `web_environment_ribbon` | OCA/web | Environment ribbon (Dev/Staging/Production) |
| `web_pivot_computed_measure` | OCA/web | Computed measures in pivot tables |
| `web_no_bubble` | OCA/web | Remove tooltip help bubbles |

#### OWL Framework 2.x (Odoo Web Library)

**Purpose:** Reactive component framework for Odoo 19

```javascript
// Example: Custom LC Dashboard Component
import { Component, useState } from "@odoo/owl";

class LCDashboard extends Component {
    static template = "sd_lc_management.Dashboard";
    
    setup() {
        this.state = useState({
            lcCounts: { draft: 0, opened: 0, settled: 0 },
            loading: true,
        });
        this.loadData();
    }
    
    async loadData() {
        const result = await this.rpc("/api/lc/dashboard", {});
        this.state.lcCounts = result;
        this.state.loading = false;
    }
}
```

| Feature | Version | Purpose |
|---------|---------|---------|
| Virtual DOM | OWL 2.x | Efficient rendering |
| Reactive State | Native | Automatic UI updates |
| Hooks API | ES6+ | Modern patterns |
| QWeb Templates | Odoo Native | XML-based templating |

#### QWeb Template Engine

**Purpose:** Server-side and client-side templating

```xml
<!-- Example: LC Form View Template -->
<templates>
    <t t-name="sd_lc_management.LCFormView">
        <div class="o_lc_form">
            <div class="o_lc_header">
                <h2><t t-esc="record.name"/></h2>
                <span t-attf-class="badge badge-#{record.state}">
                    <t t-esc="record.state"/>
                </span>
            </div>
            <div class="o_lc_body">
                <!-- Form fields -->
            </div>
        </div>
    </t>
</templates>
```

#### CSS Framework

| Component | Technology | Version |
|-----------|------------|---------|
| **Grid System** | Bootstrap | 4.6.x |
| **Preprocessor** | SASS/SCSS | 1.58+ |
| **Icons** | Font Awesome | 5.15 |
| **Theming** | Odoo Theme System | 19.0 |

#### JavaScript Libraries

| Library | Version | Purpose | RFP Alignment |
|---------|---------|---------|---------------|
| **jQuery** | 3.6.x | DOM manipulation | Standard |
| **Moment.js** | 2.29.x | Date/time handling | LC dates, expiry |
| **Chart.js** | 3.9.x | Data visualization | Dashboards |
| **Select2** | 4.1.x | Enhanced dropdowns | Product selection |
| **Sortable.js** | 1.15.x | Drag-and-drop | Kanban views |
| **JsBarcode** | 3.11.x | Barcode rendering | Inventory (RFP 5.1.3) |
| **QRCode.js** | 1.4.x | QR code generation | LC documents |

### 8.2 Responsive Design (RFP 7.5.1)

**Mobile-Responsive Implementation:**

```scss
// custom_addons/sd_theme/static/src/scss/responsive.scss

// Breakpoints matching Odoo standards
$breakpoints: (
    'mobile': 576px,
    'tablet': 768px,
    'desktop': 992px,
    'large': 1200px
);

// Mobile-first approach
.o_lc_dashboard {
    display: flex;
    flex-direction: column;
    padding: 1rem;
    
    @media (min-width: map-get($breakpoints, 'tablet')) {
        flex-direction: row;
        flex-wrap: wrap;
    }
    
    @media (min-width: map-get($breakpoints, 'desktop')) {
        padding: 2rem;
    }
}

// Touch-friendly elements for mobile
.o_touch_device {
    .o_button_action {
        min-height: 44px;  // iOS touch target
        min-width: 44px;
    }
}
```

### 8.3 Browser Compatibility

| Browser | Minimum Version | Status |
|---------|-----------------|--------|
| Chrome | 90+ | ✅ Full Support |
| Firefox | 88+ | ✅ Full Support |
| Safari | 14+ | ✅ Full Support |
| Edge | 90+ | ✅ Full Support |
| Opera | 76+ | ✅ Full Support |

---

## 9. BACKEND TECHNOLOGY STACK

> **v2.0 Enhancement:** OCA modules `base_tier_validation`, `account_credit_control`, `connector`, `base_rest`, and `queue_job` provide backend frameworks that reduce custom development. Custom modules now integrate with OCA patterns.

### 9.1 Python Environment

#### Python Version

| Specification | Value | Rationale |
|---------------|-------|-----------|
| **Primary Version** | Python 3.11 | Odoo 19 optimized, performance |
| **Minimum Version** | Python 3.10 | Odoo 19 requirement |
| **Maximum Tested** | Python 3.12 | Compatibility verified |

#### Python Core Dependencies

```txt
# requirements.txt - Smart Distribution ERP

# Odoo 19 Core Dependencies
Babel==2.14.0
chardet==5.2.0
cryptography==41.0.7
decorator==5.1.1
docutils==0.20.1
ebaysdk==2.2.0
freezegun==1.2.2
gevent==23.9.1
greenlet==3.0.1
idna==3.6
Jinja2==3.1.2
libsass==0.23.0
lxml==5.1.0
MarkupSafe==2.1.3
num2words==0.5.13
ofxparse==0.21
passlib==1.7.4
Pillow==10.2.0
polib==1.2.0
psutil==5.9.7
psycopg2-binary==2.9.9
pydot==2.0.0
pyopenssl==23.3.0
PyPDF2==3.0.1
pyserial==3.5
python-dateutil==2.8.2
python-stdnum==1.19
pytz==2024.1
pyusb==1.2.1
qrcode==7.4.2
reportlab==4.0.8
requests==2.31.0
urllib3==2.1.0
vobject==0.9.6.1
Werkzeug==3.0.1
xlrd==2.0.1
XlsxWriter==3.1.9
xlwt==1.3.0
zeep==4.2.1

# Additional Smart Distribution Dependencies
redis==5.0.1
python-barcode==0.15.1
phonenumbers==8.13.27
python-magic==0.4.27
pdf2image==1.17.0
boto3==1.34.14  # For AWS S3 (if used)
sentry-sdk==1.39.1  # Error tracking

# Development Dependencies (requirements-dev.txt)
pytest==7.4.4
pytest-odoo==0.12.0
coverage==7.4.0
black==23.12.1
flake8==7.0.0
pylint==3.0.3
pylint-odoo==8.0.19
isort==5.13.2
pre-commit==3.6.0
```

### 9.2 Odoo ORM Framework

#### Model Definition Standards

```python
# custom_addons/sd_lc_management/models/lc_management.py
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)

class LCManagement(models.Model):
    """Letter of Credit Management Model.
    
    Compliant with RFP Section 9.1: LC Management Module Requirements
    """
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    # =========================
    # FIELD DEFINITIONS
    # =========================
    
    # Basic Information (RFP 6.1.1-A)
    name = fields.Char(
        string='LC Number',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
        tracking=True,
    )
    
    lc_type = fields.Selection([
        ('sight', 'Sight LC'),
        ('usance', 'Usance LC'),
        ('deferred', 'Deferred Payment LC'),
        ('revolving', 'Revolving LC'),
    ], string='LC Type', required=True, default='sight', tracking=True)
    
    # Financial Information (RFP 6.1.1-A)
    lc_value = fields.Monetary(
        string='LC Amount',
        currency_field='currency_id',
        required=True,
        tracking=True,
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        default=lambda self: self.env.ref('base.USD'),
    )
    
    exchange_rate_opening = fields.Float(
        string='Exchange Rate (Opening)',
        digits=(12, 6),
        help='Bangladesh Bank rate at LC opening',
    )
    
    # Status Tracking (RFP 6.1.1-B)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted to Bank'),
        ('opened', 'LC Opened'),
        ('amendment', 'Amendment'),
        ('shipment_notified', 'Shipment Notified'),
        ('documents_submitted', 'Documents Submitted'),
        ('accepted', 'Accepted'),
        ('payment_due', 'Payment Due'),
        ('paid', 'Paid'),
        ('closed', 'Closed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    
    # =========================
    # COMPUTED FIELDS
    # =========================
    
    lc_value_bdt = fields.Monetary(
        string='LC Amount (BDT)',
        currency_field='company_currency_id',
        compute='_compute_lc_value_bdt',
        store=True,
    )
    
    @api.depends('lc_value', 'exchange_rate_opening')
    def _compute_lc_value_bdt(self):
        for record in self:
            record.lc_value_bdt = record.lc_value * (record.exchange_rate_opening or 1)
    
    # =========================
    # CONSTRAINTS
    # =========================
    
    @api.constrains('lc_value')
    def _check_lc_value(self):
        for record in self:
            if record.lc_value <= 0:
                raise ValidationError(_("LC Amount must be positive."))
    
    # =========================
    # WORKFLOW METHODS (RFP 6.1.1-B)
    # =========================
    
    def action_submit_to_bank(self):
        """Submit LC application to bank."""
        for record in self:
            if record.state != 'draft':
                raise UserError(_("Only draft LCs can be submitted."))
            record.state = 'submitted'
            record.message_post(body=_("LC submitted to bank."))
        return True
    
    def action_lc_opened(self):
        """Mark LC as opened by bank."""
        for record in self:
            if record.state != 'submitted':
                raise UserError(_("LC must be submitted first."))
            record.state = 'opened'
            record.message_post(body=_("LC opened by bank."))
        return True
```

### 9.3 API Framework

#### XML-RPC/JSON-RPC APIs

```python
# custom_addons/sd_api/controllers/api.py
from odoo import http
from odoo.http import request
import json

class SmartDistributionAPI(http.Controller):
    """REST API for Smart Distribution ERP.
    
    Compliant with RFP Section 10: Integration Requirements
    """
    
    @http.route('/api/v1/lc', type='json', auth='api_key', methods=['GET'])
    def get_lc_list(self, **kwargs):
        """Get list of LCs.
        
        Query Parameters:
            state: Filter by state
            supplier_id: Filter by supplier
            limit: Results limit (default: 80)
            offset: Pagination offset
            
        Returns:
            dict: {count: int, results: list[dict]}
        """
        domain = []
        if kwargs.get('state'):
            domain.append(('state', '=', kwargs['state']))
        if kwargs.get('supplier_id'):
            domain.append(('supplier_id', '=', int(kwargs['supplier_id'])))
        
        limit = int(kwargs.get('limit', 80))
        offset = int(kwargs.get('offset', 0))
        
        lcs = request.env['lc.management'].search(domain, limit=limit, offset=offset)
        count = request.env['lc.management'].search_count(domain)
        
        return {
            'count': count,
            'results': [self._serialize_lc(lc) for lc in lcs]
        }
    
    def _serialize_lc(self, lc):
        return {
            'id': lc.id,
            'name': lc.name,
            'lc_type': lc.lc_type,
            'lc_value': lc.lc_value,
            'currency': lc.currency_id.name,
            'state': lc.state,
            'supplier': lc.supplier_id.name if lc.supplier_id else None,
            'expiry_date': str(lc.expiry_date) if lc.expiry_date else None,
        }
```

---

## 10. DATABASE TECHNOLOGY STACK

### 10.1 PostgreSQL Configuration

#### Version and Specifications

| Specification | Value | RFP Alignment |
|---------------|-------|---------------|
| **Database** | PostgreSQL | RFP 7.1.2 |
| **Version** | 15 (Recommended) | Latest stable |
| **Character Set** | UTF-8 | Bangla support |
| **Collation** | en_US.UTF-8 | Sort optimization |
| **Extensions** | pgcrypto, pg_trgm | Security, search |

#### Production Configuration

```ini
# postgresql.conf - Smart Distribution Production

# Memory Settings (for 32GB RAM server)
shared_buffers = 8GB                    # 25% of RAM
effective_cache_size = 24GB             # 75% of RAM
work_mem = 256MB                        # RAM / (max_connections * 3)
maintenance_work_mem = 2GB
wal_buffers = 64MB

# Connection Settings
max_connections = 200
superuser_reserved_connections = 3

# Query Planning
random_page_cost = 1.1                  # SSD optimization
effective_io_concurrency = 200          # SSD parallel reads
default_statistics_target = 100

# Checkpoint Settings
checkpoint_completion_target = 0.9
min_wal_size = 1GB
max_wal_size = 4GB

# Write-Ahead Log
wal_level = replica
max_wal_senders = 5
max_replication_slots = 5
hot_standby = on

# Logging (for monitoring)
log_min_duration_statement = 500        # Log slow queries > 500ms
log_checkpoints = on
log_connections = on
log_disconnections = on
log_lock_waits = on
log_temp_files = 0

# Autovacuum
autovacuum = on
autovacuum_max_workers = 4
autovacuum_naptime = 1min
autovacuum_vacuum_cost_delay = 2ms
```

### 10.2 Database Schema for Custom Modules

```sql
-- LC Management Tables (RFP Section 9.1)

CREATE TABLE lc_management (
    id SERIAL PRIMARY KEY,
    name VARCHAR(64) NOT NULL UNIQUE,
    lc_type VARCHAR(20) NOT NULL DEFAULT 'sight',
    state VARCHAR(30) NOT NULL DEFAULT 'draft',
    supplier_id INTEGER REFERENCES res_partner(id),
    purchase_order_id INTEGER REFERENCES purchase_order(id),
    
    -- Financial Fields
    lc_value NUMERIC(16, 4) NOT NULL,
    currency_id INTEGER REFERENCES res_currency(id) NOT NULL,
    exchange_rate_opening NUMERIC(12, 6),
    exchange_rate_settlement NUMERIC(12, 6),
    
    -- Dates
    lc_opening_date DATE,
    lc_expiry_date DATE,
    shipment_date DATE,
    payment_due_date DATE,
    
    -- Bank Information
    issuing_bank_id INTEGER REFERENCES res_bank(id),
    advising_bank_id INTEGER REFERENCES res_bank(id),
    
    -- Incoterms
    incoterm VARCHAR(10),  -- FOB, CIF, CNF
    port_of_loading VARCHAR(100),
    port_of_discharge VARCHAR(100),
    
    -- Odoo Standard Fields
    company_id INTEGER REFERENCES res_company(id) NOT NULL,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP WITHOUT TIME ZONE
);

-- LC Cost Components (RFP Section 6.1.1-E)
CREATE TABLE lc_cost_component (
    id SERIAL PRIMARY KEY,
    lc_id INTEGER REFERENCES lc_management(id) ON DELETE CASCADE,
    cost_type VARCHAR(50) NOT NULL,  -- opening_fee, amendment_fee, etc.
    amount NUMERIC(16, 4) NOT NULL,
    currency_id INTEGER REFERENCES res_currency(id),
    date DATE,
    notes TEXT,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE
);

-- Landing Cost Tables (RFP Section 9.2)
CREATE TABLE sd_landing_cost (
    id SERIAL PRIMARY KEY,
    name VARCHAR(64) NOT NULL,
    lc_id INTEGER REFERENCES lc_management(id),
    purchase_order_id INTEGER REFERENCES purchase_order(id),
    state VARCHAR(30) NOT NULL DEFAULT 'draft',
    
    -- CIF Value
    fob_value NUMERIC(16, 4),
    freight_amount NUMERIC(16, 4),
    insurance_amount NUMERIC(16, 4),
    cif_value NUMERIC(16, 4),
    
    -- Bangladesh Customs Duties (RFP 6.1.2-A)
    customs_duty NUMERIC(16, 4),      -- CD
    regulatory_duty NUMERIC(16, 4),   -- RD
    supplementary_duty NUMERIC(16, 4),-- SD
    vat_amount NUMERIC(16, 4),        -- VAT 15%
    ait_amount NUMERIC(16, 4),        -- AIT
    atv_amount NUMERIC(16, 4),        -- ATV
    
    -- Other Costs
    cnf_charges NUMERIC(16, 4),
    port_charges NUMERIC(16, 4),
    transport_charges NUMERIC(16, 4),
    lc_charges NUMERIC(16, 4),
    
    -- Total
    total_landed_cost NUMERIC(16, 4),
    
    -- Exchange Rate
    exchange_rate NUMERIC(12, 6),
    
    company_id INTEGER REFERENCES res_company(id) NOT NULL,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP WITHOUT TIME ZONE
);

-- HS Code Master (RFP Section 6.1.2)
CREATE TABLE hs_code_master (
    id SERIAL PRIMARY KEY,
    code VARCHAR(12) NOT NULL UNIQUE,
    description TEXT NOT NULL,
    customs_duty_rate NUMERIC(5, 2) DEFAULT 0,
    regulatory_duty_rate NUMERIC(5, 2) DEFAULT 0,
    supplementary_duty_rate NUMERIC(5, 2) DEFAULT 0,
    vat_rate NUMERIC(5, 2) DEFAULT 15.00,
    ait_rate NUMERIC(5, 2) DEFAULT 0,
    atv_rate NUMERIC(5, 2) DEFAULT 0,
    effective_from DATE,
    effective_to DATE,
    active BOOLEAN DEFAULT TRUE
);

-- Indexes for Performance
CREATE INDEX idx_lc_management_state ON lc_management(state);
CREATE INDEX idx_lc_management_supplier ON lc_management(supplier_id);
CREATE INDEX idx_lc_management_expiry ON lc_management(lc_expiry_date);
CREATE INDEX idx_landing_cost_lc ON sd_landing_cost(lc_id);
CREATE INDEX idx_hs_code_code ON hs_code_master(code);
```

### 10.3 Redis Configuration

**Purpose:** Session management, long-polling, caching

```ini
# redis.conf - Smart Distribution
bind 127.0.0.1
port 6379
protected-mode yes
requirepass strong_redis_password

# Memory Management
maxmemory 2gb
maxmemory-policy allkeys-lru

# Persistence
save 900 1
save 300 10
save 60 10000

appendonly yes
appendfsync everysec

# Security
rename-command FLUSHDB ""
rename-command FLUSHALL ""
rename-command CONFIG ""
```

---

## 11. INFRASTRUCTURE TECHNOLOGIES

### 11.1 Server Operating System

| Component | Technology | Version | License |
|-----------|------------|---------|---------|
| **OS** | Ubuntu Server | 24.04 LTS | GPL |
| **Kernel** | Linux | 6.5+ | GPL |
| **Init System** | systemd | 253+ | LGPL |

### 11.2 Web Server Configuration

#### Nginx Configuration

```nginx
# /etc/nginx/sites-available/smart-distribution-erp

upstream odoo {
    server 127.0.0.1:8069 weight=1 fail_timeout=0;
}

upstream odoo-longpolling {
    server 127.0.0.1:8072 weight=1 fail_timeout=0;
}

# HTTP to HTTPS redirect
server {
    listen 80;
    server_name erp.smartdistributionbd.com;
    return 301 https://$server_name$request_uri;
}

# HTTPS Server
server {
    listen 443 ssl http2;
    server_name erp.smartdistributionbd.com;
    
    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/erp.smartdistributionbd.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/erp.smartdistributionbd.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
    ssl_prefer_server_ciphers off;
    ssl_session_timeout 1d;
    ssl_session_cache shared:SSL:50m;
    
    # Security Headers (RFP 7.4.2)
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    
    # Proxy Settings
    proxy_read_timeout 720s;
    proxy_connect_timeout 720s;
    proxy_send_timeout 720s;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    
    # Log Settings
    access_log /var/log/nginx/odoo-access.log;
    error_log /var/log/nginx/odoo-error.log;
    
    # Static Files
    location /web/static/ {
        alias /opt/odoo/odoo/addons/web/static/;
        expires 30d;
        add_header Cache-Control "public, max-age=2592000";
    }
    
    # Long Polling
    location /longpolling {
        proxy_pass http://odoo-longpolling;
    }
    
    # Main Application
    location / {
        proxy_pass http://odoo;
        proxy_redirect off;
    }
    
    # Gzip Compression
    gzip on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml;
    gzip_min_length 1000;
    
    # Client Upload Size (for attachments)
    client_max_body_size 50m;
}
```

### 11.3 Containerization

#### Docker Configuration

```dockerfile
# Dockerfile - Smart Distribution ERP
FROM python:3.11-slim-bookworm

LABEL maintainer="Unisoft Solutions <support@unisoftbd.com>"
LABEL version="19.0"
LABEL description="Smart Distribution ERP based on Odoo 19 CE"

SHELL ["/bin/bash", "-xo", "pipefail", "-c"]

# Install system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        curl \
        dirmngr \
        fonts-noto-cjk \
        gnupg \
        libssl-dev \
        node-less \
        npm \
        python3-magic \
        python3-num2words \
        python3-odf \
        python3-pdfminer \
        python3-pip \
        python3-phonenumbers \
        python3-pyldap \
        python3-qrcode \
        python3-renderpm \
        python3-setuptools \
        python3-slugify \
        python3-vobject \
        python3-watchdog \
        python3-xlrd \
        python3-xlwt \
        xz-utils \
        libpq-dev \
        wkhtmltopdf \
    && rm -rf /var/lib/apt/lists/*

# Install PostgreSQL client
RUN curl -fsSL https://www.postgresql.org/media/keys/ACCC4CF8.asc | gpg --dearmor -o /etc/apt/trusted.gpg.d/postgresql.gpg && \
    echo "deb http://apt.postgresql.org/pub/repos/apt bookworm-pgdg main" > /etc/apt/sources.list.d/pgdg.list && \
    apt-get update && \
    apt-get install -y postgresql-client-15 && \
    rm -rf /var/lib/apt/lists/*

# Create odoo user
RUN useradd -ms /bin/bash -d /opt/odoo odoo

# Install Odoo
ENV ODOO_VERSION 19.0
RUN curl -fsSL https://github.com/odoo/odoo/archive/${ODOO_VERSION}.tar.gz | tar -xz -C /opt/odoo --strip-components=1

# Install Python dependencies
COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt

# Copy custom addons
COPY --chown=odoo:odoo custom_addons /mnt/extra-addons

# Copy configuration
COPY --chown=odoo:odoo config/odoo.conf /etc/odoo/odoo.conf

# Set permissions
RUN mkdir -p /var/lib/odoo && \
    chown -R odoo:odoo /var/lib/odoo /opt/odoo /mnt/extra-addons

# Switch to odoo user
USER odoo

VOLUME ["/var/lib/odoo", "/mnt/extra-addons"]

EXPOSE 8069 8072

ENTRYPOINT ["/opt/odoo/odoo-bin"]
CMD ["-c", "/etc/odoo/odoo.conf"]
```

#### Docker Compose (Production)

```yaml
# docker-compose.prod.yml
version: '3.8'

services:
  web:
    build:
      context: .
      dockerfile: Dockerfile
    image: smart-distribution-erp:19.0
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    ports:
      - "8069:8069"
      - "8072:8072"
    volumes:
      - odoo-data:/var/lib/odoo
      - ./custom_addons:/mnt/extra-addons:ro
      - ./config/odoo.conf:/etc/odoo/odoo.conf:ro
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=${DB_PASSWORD}
    restart: unless-stopped
    deploy:
      resources:
        limits:
          cpus: '4'
          memory: 8G
        reservations:
          cpus: '2'
          memory: 4G
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8069/web/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 60s

  db:
    image: postgres:15-alpine
    volumes:
      - postgres-data:/var/lib/postgresql/data
      - ./config/postgresql.conf:/etc/postgresql/postgresql.conf:ro
    environment:
      - POSTGRES_DB=smart_distribution
      - POSTGRES_USER=odoo
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    command: postgres -c config_file=/etc/postgresql/postgresql.conf
    restart: unless-stopped
    deploy:
      resources:
        limits:
          cpus: '4'
          memory: 16G
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo -d smart_distribution"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    command: redis-server --requirepass ${REDIS_PASSWORD}
    volumes:
      - redis-data:/data
    restart: unless-stopped
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 2G

  nginx:
    image: nginx:1.24-alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./nginx/ssl:/etc/nginx/ssl:ro
      - ./nginx/logs:/var/log/nginx
    depends_on:
      - web
    restart: unless-stopped

volumes:
  odoo-data:
  postgres-data:
  redis-data:

networks:
  default:
    driver: bridge
    ipam:
      config:
        - subnet: 172.20.0.0/16
```

### 11.4 Kubernetes Deployment (Optional Scale-Out)

```yaml
# k8s/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: smart-distribution-erp
  labels:
    app: odoo
    project: smart-distribution
spec:
  replicas: 2
  selector:
    matchLabels:
      app: odoo
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    metadata:
      labels:
        app: odoo
    spec:
      containers:
      - name: odoo
        image: ghcr.io/smart-distribution/erp:19.0
        ports:
        - containerPort: 8069
          name: http
        - containerPort: 8072
          name: longpolling
        envFrom:
        - secretRef:
            name: odoo-secrets
        resources:
          requests:
            memory: "4Gi"
            cpu: "1000m"
          limits:
            memory: "8Gi"
            cpu: "4000m"
        livenessProbe:
          httpGet:
            path: /web/health
            port: 8069
          initialDelaySeconds: 60
          periodSeconds: 30
        readinessProbe:
          httpGet:
            path: /web/health
            port: 8069
          initialDelaySeconds: 30
          periodSeconds: 10
        volumeMounts:
        - name: odoo-data
          mountPath: /var/lib/odoo
      volumes:
      - name: odoo-data
        persistentVolumeClaim:
          claimName: odoo-pvc
```

---

## 12. INTEGRATION TECHNOLOGIES

### 12.1 E-Commerce Integration (RFP 5.1.8)

| Platform | Integration Method | Technology |
|----------|-------------------|------------|
| **Rokomari.com** | REST API | Python requests |
| **Othoba.com** | REST API | Python requests |
| **Foodpanda** | Webhook | Flask/Odoo controller |
| **Company Website** | Native Odoo | Website module |

### 12.2 Banking Integration

```python
# custom_addons/sd_bank_integration/services/bangladesh_bank.py
import requests
from datetime import date

class BangladeshBankAPI:
    """Integration with Bangladesh Bank for exchange rates.
    
    Compliant with RFP Section 6.1.2-D: Exchange Rate Management
    """
    
    BASE_URL = "https://www.bb.org.bd/econdata/exchangerate.php"
    
    def get_exchange_rate(self, from_currency='USD', to_currency='BDT', date=None):
        """Fetch exchange rate from Bangladesh Bank.
        
        Args:
            from_currency: Source currency code
            to_currency: Target currency code
            date: Date for rate (default: today)
            
        Returns:
            float: Exchange rate
        """
        if date is None:
            date = date.today()
            
        params = {
            'date': date.strftime('%Y-%m-%d'),
            'currency': from_currency,
        }
        
        response = requests.get(self.BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        
        # Parse response and return rate
        # Implementation depends on actual API format
        return self._parse_rate(response.json())
```

### 12.3 Payment Gateway Integration

| Gateway | Purpose | Integration Method |
|---------|---------|-------------------|
| **bKash** | Mobile payments | REST API |
| **Nagad** | Mobile payments | REST API |
| **VISA/Mastercard** | Card payments | SSL Commerz |
| **Bank Transfer** | B2B payments | Manual reconciliation |

---

## 13. SECURITY TECHNOLOGIES

### 13.1 Security Stack

| Layer | Technology | Purpose | RFP Alignment |
|-------|------------|---------|---------------|
| **WAF** | CloudFlare / ModSecurity | DDoS, SQL injection | RFP 7.4 |
| **SSL/TLS** | Let's Encrypt | Encryption in transit | RFP 7.4.2 |
| **Authentication** | Odoo Native + 2FA | User authentication | RFP 7.4.1 |
| **Authorization** | Odoo RBAC | Access control | RFP 7.4.1 |
| **Audit** | Odoo Audit Trail | Activity logging | RFP 7.4.4 |
| **Encryption** | pgcrypto | Data at rest | RFP 7.4.2 |

### 13.2 SSL/TLS Configuration

```bash
# Let's Encrypt Certificate Setup
sudo certbot --nginx -d erp.smartdistributionbd.com

# Auto-renewal cron
0 0,12 * * * /usr/bin/certbot renew --quiet
```

### 13.3 Security Headers

```nginx
# Security Headers
add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self'; frame-ancestors 'self';" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "geolocation=(self), microphone=()" always;
```

---

## 14. DEVOPS AND CI/CD TECHNOLOGIES

### 14.1 CI/CD Pipeline Stack

| Stage | Technology | Purpose |
|-------|------------|---------|
| **Source Control** | GitHub | Version control |
| **CI/CD Platform** | GitHub Actions | Automation |
| **Container Registry** | GitHub Container Registry | Image storage |
| **Infrastructure as Code** | Terraform | Infrastructure provisioning |
| **Configuration Management** | Ansible | Server configuration |
| **Secrets Management** | GitHub Secrets / HashiCorp Vault | Credential management |

### 14.2 GitHub Actions Workflow

```yaml
# .github/workflows/deploy.yml
name: Deploy Smart Distribution ERP

on:
  push:
    branches: [main, staging]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: test_sd
        ports:
          - 5432:5432
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
          cache: 'pip'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -r requirements-dev.txt
      
      - name: Run linting
        run: |
          flake8 custom_addons/ --max-line-length=120
          pylint custom_addons/ --load-plugins=pylint_odoo
      
      - name: Run tests
        run: |
          coverage run --source=custom_addons -m pytest tests/
          coverage report --fail-under=80

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Build Docker image
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: ghcr.io/smart-distribution/erp:${{ github.sha }}

  deploy-staging:
    needs: build
    if: github.ref == 'refs/heads/staging'
    runs-on: ubuntu-latest
    environment: staging
    steps:
      - name: Deploy to staging
        uses: appleboy/ssh-action@v1.0.0
        with:
          host: ${{ secrets.STAGING_HOST }}
          username: deploy
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd /opt/smart-distribution-erp
            docker-compose pull
            docker-compose up -d

  deploy-production:
    needs: build
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment: production
    steps:
      - name: Deploy to production
        uses: appleboy/ssh-action@v1.0.0
        with:
          host: ${{ secrets.PRODUCTION_HOST }}
          username: deploy
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd /opt/smart-distribution-erp
            ./scripts/backup.sh
            docker-compose pull
            docker-compose up -d
```

---

## 15. MONITORING AND ANALYTICS TECHNOLOGIES

### 15.1 Monitoring Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Metrics Collection** | Prometheus | Time-series metrics |
| **Visualization** | Grafana | Dashboards |
| **Log Aggregation** | Loki | Log management |
| **Log Shipping** | Promtail | Log collection |
| **Error Tracking** | Sentry | Exception monitoring |
| **APM** | Datadog / New Relic (optional) | Application performance |
| **Uptime Monitoring** | UptimeRobot | External monitoring |

### 15.2 Grafana Dashboard

```json
{
  "dashboard": {
    "title": "Smart Distribution ERP - Overview",
    "panels": [
      {
        "title": "Active Users",
        "type": "stat",
        "targets": [
          {
            "expr": "odoo_active_sessions",
            "legendFormat": "Active Users"
          }
        ]
      },
      {
        "title": "Request Latency",
        "type": "graph",
        "targets": [
          {
            "expr": "histogram_quantile(0.95, odoo_request_duration_seconds_bucket)",
            "legendFormat": "95th Percentile"
          }
        ]
      },
      {
        "title": "Database Connections",
        "type": "gauge",
        "targets": [
          {
            "expr": "pg_stat_activity_count{datname='smart_distribution'}",
            "legendFormat": "Connections"
          }
        ]
      }
    ]
  }
}
```

---

## 16. MOBILE TECHNOLOGIES

> **v2.0 Enhancement:** OCA `stock_barcodes` and `stock_barcodes_gs1` modules provide enterprise-grade barcode scanning that integrates with the custom `sd_mobile_sales` PWA.

### 16.1 Mobile Sales Application (RFP 5.7)

| Approach | Technology | Pros | Cons |
|----------|------------|------|------|
| **PWA** | Vue.js/React | Single codebase, offline | Limited native features |
| **Hybrid** | Ionic/Capacitor | Native-like, web skills | Performance overhead |
| **Native** | React Native/Flutter | Best performance | Separate codebase |

**Recommended:** Progressive Web App (PWA) with Offline Support

### 16.2 OCA Mobile Enhancement Modules

| Module | Source | Purpose |
|--------|--------|---------|
| `stock_barcodes` | OCA/stock-logistics-barcode | Barcode scanner integration for inventory operations |
| `stock_barcodes_gs1` | OCA/stock-logistics-barcode | GS1-128 barcode standard support |
| `web_responsive` | OCA/web | Responsive backend on mobile/tablet browsers |

### 16.3 Mobile Technology Stack

```javascript
// Mobile Sales App - Technology Stack (sd_mobile_sales)
{
  "framework": "Vue.js 3 + Vuetify",
  "stateManagement": "Pinia",
  "offlineStorage": "IndexedDB (Dexie.js)",
  "httpClient": "Axios",
  "authentication": "JWT + Refresh Token",
  "gps": "Geolocation API",
  "barcode": "OCA stock_barcodes + QuaggaJS",
  "push": "Firebase Cloud Messaging",
  "pwa": {
    "serviceWorker": "Workbox",
    "manifest": "Web App Manifest"
  },
  "ocaIntegration": {
    "barcodeBackend": "stock_barcodes (OCA)",
    "responsiveUI": "web_responsive (OCA)"
  }
}
```

---

## 17. CUSTOM MODULE TECHNOLOGIES (REDUCED SCOPE — v2.0)

> **v2.0 Change:** Custom module count reduced from **8 → 5** by leveraging OCA and free marketplace modules. Only Bangladesh-specific business logic that has no community equivalent remains as custom development.

### 17.1 Modules Replaced by OCA/Community Alternatives

| Removed Custom Module | Replaced By | Source | Rationale |
|----------------------|-------------|--------|-----------|
| ~~sd_credit_control~~ | `account_credit_control` + `partner_credit_limit` | OCA/credit-control | Full credit control workflow with partner limits, dunning levels, and follow-up policies |
| ~~sd_approval_workflow~~ | `base_tier_validation` + `sale_tier_validation` + `purchase_tier_validation` | OCA/server-ux, OCA/sale-workflow, OCA/purchase-workflow | Generic multi-tier approval framework that supports sales, purchases, and invoices |
| ~~sd_expiry_alert~~ | Native `product_expiry` module (Odoo 19 CE) | Odoo Core | Odoo 19 CE natively handles lot expiration dates, best-before dates, and removal date alerts |

### 17.2 Retained Custom Modules (5 Modules)

| Module | RFP Reference | Justification for Custom Development |
|--------|---------------|--------------------------------------|
| **sd_lc_management** | RFP 9.1 | Bangladesh-specific Letter of Credit lifecycle — no OCA/marketplace equivalent exists |
| **sd_landing_cost** | RFP 9.2 | Bangladesh customs duty cascading calculations (CD → RD → SD → VAT → AIT → ATV) — HS code-specific rates |
| **sd_bangladesh_vat** | RFP 6.6.7 | NBR-compliant VAT Mushak forms, AIT challan management — Bangladesh-specific tax compliance |
| **sd_mobile_sales** | RFP 5.7 | PWA-based mobile sales app with GPS tracking, offline orders — extends Odoo CE beyond web |
| **sd_reports** | Various | Bangladesh-specific report formats (Mushak 6.3, 6.6, 4.3, Challan, LC reports) |

### 17.3 sd_lc_management — LC Management Module (RFP 9.1)

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Backend** | Python 3.11 + Odoo ORM | LC lifecycle business logic |
| **Frontend** | OWL 2.x + QWeb | LC dashboard, forms, Kanban |
| **Reports** | QWeb + wkhtmltopdf | LC PDF generation |
| **Alerts** | Odoo Mail + Cron | LC expiry notifications |
| **API** | XML-RPC/JSON-RPC | Bank/customs integration |
| **OCA Integration** | `date_range` + `auditlog` | Date filters, audit trail |

### 17.4 sd_landing_cost — Landing Cost Calculator (RFP 9.2)

```python
# Calculation Engine Technology
class LandingCostCalculator:
    """
    Technology: Pure Python with Decimal for precision
    Bangladesh-specific — no OCA equivalent exists

    Calculation Flow:
    1. CIF Calculation: FOB + Freight + Insurance
    2. Assessable Value: CIF + CD
    3. Sequential Duty Calculation: CD → RD → SD → VAT → AIT → ATV
    4. Total Landed Cost: CIF + All Duties + Other Charges
    5. Cost Allocation: By quantity/value/weight

    Integrates with:
    - OCA report_xlsx for Excel export
    - OCA auditlog for change tracking
    """

    def __init__(self):
        from decimal import Decimal, ROUND_HALF_UP
        self.Decimal = Decimal
        self.ROUND = ROUND_HALF_UP

    def calculate(self, fob, freight, insurance, hs_code_rates, other_charges):
        # Implementation with Decimal precision
        pass
```

### 17.5 sd_bangladesh_vat — VAT/AIT Compliance (RFP 6.6.7)

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Mushak Forms** | QWeb + wkhtmltopdf | Mushak 6.3, 6.6, 4.3 PDF generation |
| **AIT Challan** | Odoo attachments + OCA `dms` | AIT challan document management |
| **NBR Integration** | Odoo Connector + OCA `connector` | Future NBR API integration |
| **Tax Calculation** | Python Decimal | Bangladesh-specific VAT/AIT rates |

### 17.6 sd_mobile_sales — Mobile Sales App (RFP 5.7)

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Framework** | Vue.js 3 + Vuetify | PWA mobile application |
| **Offline** | IndexedDB (Dexie.js) | Offline order capture |
| **GPS** | Geolocation API | Sales route tracking |
| **Barcode** | OCA `stock_barcodes` + QuaggaJS | Product scanning |
| **Sync** | Axios + JWT | Server synchronization |

### 17.7 sd_reports — Custom Bangladesh Reports

| Report | Technology | Format |
|--------|------------|--------|
| Mushak 6.3 (VAT Return) | QWeb + wkhtmltopdf | PDF |
| Mushak 6.6 (Input-Output) | OCA `report_xlsx` | Excel |
| Mushak 4.3 (Purchase Register) | OCA `report_xlsx` | Excel |
| LC Status Report | OCA `mis_builder` | Excel/PDF |
| Landing Cost Breakdown | OCA `report_xlsx` | Excel |
| Sales & Profit Analysis | OCA `account_financial_report` | PDF/Excel |

---

## 18. RFP/BRD/URD COMPLIANCE MATRIX (v2.0 — 3-Tier Mapping)

> **Status Legend:** ✅ Native (Odoo Core) | 📦 OCA/Free Module | 🔧 Custom Dev | 📦+🔧 OCA + Custom Enhancement

### 18.1 RFP Technical Requirements Compliance

| RFP Section | Requirement | Technology Solution | Source Tier | Status |
|-------------|-------------|---------------------|-------------|--------|
| **7.1.1** | Odoo 19 CE Only | Odoo 19.0 CE | Tier 1: Core | ✅ Compliant |
| **7.1.2** | Python 3.11+ | Python 3.11 | Tier 1: Core | ✅ Compliant |
| **7.1.2** | PostgreSQL 15+ | PostgreSQL 15 | Tier 1: Core | ✅ Compliant |
| **7.1.2** | Nginx/Apache | Nginx 1.24 | Infrastructure | ✅ Compliant |
| **7.1.2** | Ubuntu 22.04/24.04 | Ubuntu 24.04 LTS | Infrastructure | ✅ Compliant |
| **7.2** | Cloud/On-Premise | Docker + Kubernetes ready | Infrastructure | ✅ Compliant |
| **7.3** | 30+ concurrent users | Scalable architecture + OCA `queue_job` | Tier 1 + 📦 OCA | ✅ Compliant |
| **7.4.1** | User authentication | Odoo auth + OCA `password_security` + `auth_signup_verify_email` | Tier 1 + 📦 OCA | ✅ Compliant |
| **7.4.2** | SSL/TLS encryption | Let's Encrypt TLS 1.3 | Infrastructure | ✅ Compliant |
| **7.4.3** | Daily backups | Automated backup scripts | Infrastructure | ✅ Compliant |
| **7.4.4** | Audit trail | OCA `auditlog` | 📦 OCA Module | ✅ Compliant |
| **7.5.1** | Responsive design | Bootstrap + OWL + OCA `web_responsive` | Tier 1 + 📦 OCA | ✅ Compliant |
| **7.5.2** | Localization | English + Bangla + `l10n_bd` | Tier 1: Core | ✅ Compliant |
| **7.5.2** | Date format DD-MM-YYYY | Odoo localization | Tier 1: Core | ✅ Compliant |
| **7.5.2** | Timezone GMT+6 | System configuration | Tier 1: Core | ✅ Compliant |

### 18.2 BRD Functional Requirements Compliance

| BRD Section | Requirement | Technology Solution | Source Tier | Status |
|-------------|-------------|---------------------|-------------|--------|
| **5.2** | LC Management | `sd_lc_management` (custom) | 🔧 Custom Dev | ✅ Planned |
| **5.3** | Landing Cost Calculator | `sd_landing_cost` (custom) | 🔧 Custom Dev | ✅ Planned |
| **5.4** | Multi-warehouse | Odoo `stock` module | ✅ Native | ✅ Native |
| **5.4** | Batch/Expiry tracking | Odoo `product_expiry` | ✅ Native | ✅ Native |
| **5.4** | Barcode operations | OCA `stock_barcodes` + `stock_barcodes_gs1` | 📦 OCA Module | ✅ Planned |
| **5.4** | Batch picking | OCA `stock_picking_batch_extended` | 📦 OCA Module | ✅ Planned |
| **5.4** | Quality control | OCA `quality_control_oca` | 📦 OCA Module | ✅ Planned |
| **5.5** | Manufacturing (BOM/MRP) | Odoo `mrp` module | ✅ Native | ✅ Native |
| **5.6** | Multi-currency accounting | Odoo `account` + OCA `om_account_accountant` | ✅ Native + 📦 Free | ✅ Planned |
| **5.6** | Financial Reports (GL, TB) | OCA `account_financial_report` + `mis_builder` | 📦 OCA Module | ✅ Planned |
| **5.6** | Bank Reconciliation | OCA `account_reconciliation_widget` | 📦 OCA Module | ✅ Planned |
| **5.6** | Credit Control | OCA `account_credit_control` + `partner_credit_limit` | 📦 OCA Module | ✅ Planned |
| **5.6** | Bangladesh VAT/AIT | `sd_bangladesh_vat` (custom) | 🔧 Custom Dev | ✅ Planned |
| **5.6** | Excel Reports | OCA `report_xlsx` + `report_xlsx_helper` | 📦 OCA Module | ✅ Planned |
| **5.7** | Mobile Sales App | `sd_mobile_sales` (custom PWA) | 🔧 Custom Dev | ✅ Planned |
| **5.1.6** | HR/Payroll | Odoo `hr` + OpenHRMS (`ohrms_core`) | ✅ Native + 📦 Free | ✅ Planned |
| **6.1** | <3 second page load | Optimized infrastructure | Infrastructure | ✅ Achievable |
| **6.2** | 99.5% uptime | HA architecture | Infrastructure | ✅ Planned |
| **6.3** | RBAC security | Odoo groups + record rules | ✅ Native | ✅ Native |

### 18.3 URD User Requirements Compliance

| URD Section | Requirement | Technology Solution | Source Tier | Status |
|-------------|-------------|---------------------|-------------|--------|
| **1** | Goods Return Workflow | Odoo `stock` return workflow | ✅ Native | ✅ Native |
| **2** | VAT/AIT Challan attachment | Odoo attachments + OCA `dms` | ✅ Native + 📦 OCA | ✅ Planned |
| **3** | Invoice approval workflow | OCA `base_tier_validation` | 📦 OCA Module | ✅ Planned |
| **4** | Customer mandatory fields | Odoo model constraints | ✅ Native | ✅ Configurable |
| **5** | Auto sales return pricing | Custom Python logic | 🔧 Custom Dev | ✅ Planned |
| **6** | Delivery notifications | Odoo mail + OCA `mail_tracking` | ✅ Native + 📦 OCA | ✅ Planned |
| **7** | Sales & Profit reports | OCA `account_financial_report` + `sd_reports` | 📦+🔧 OCA + Custom | ✅ Planned |
| **8** | Product hierarchy (Category/Brand/SKU) | Odoo categories + OCA `product_brand` | ✅ Native + 📦 OCA | ✅ Planned |
| **9** | Warehouse selection control | Odoo `stock` module | ✅ Native | ✅ Native |
| **10** | Repacking/Conversion | Odoo `mrp` manufacturing workflow | ✅ Native | ✅ Planned |
| **11** | Expiry date management | Odoo `product_expiry` | ✅ Native | ✅ Native |
| **12** | Reorder level alerts | Odoo procurement rules | ✅ Native | ✅ Native |
| **13** | User roles & access | Odoo groups + record rules | ✅ Native | ✅ Native |

### 18.4 Coverage Summary (v2.0)

| Source Tier | Count | Percentage |
|-------------|-------|------------|
| ✅ Native (Odoo Core) | 18 | 39% |
| 📦 OCA Module | 14 | 30% |
| 📦 Free Marketplace Module | 3 | 7% |
| 🔧 Custom Development | 5 | 11% |
| 📦+🔧 OCA + Custom Enhancement | 2 | 4% |
| Infrastructure (non-module) | 4 | 9% |
| **Total Requirements** | **46** | **100%** |

---

## 19. TECHNOLOGY RECOMMENDATIONS

### 19.1 Primary Recommendations

| Area | Recommendation | Rationale |
|------|----------------|-----------|
| **Hosting** | DigitalOcean Premium (initial) | Cost-effective, Bangladesh data center proximity |
| **Database** | PostgreSQL 15 with streaming replication | High availability, ACID compliance |
| **Caching** | Redis 7.x | Session management, long-polling performance |
| **CI/CD** | GitHub Actions | Native integration, generous free tier |
| **Monitoring** | Grafana + Prometheus + Loki | Open source, comprehensive |
| **Error Tracking** | Sentry | Excellent Python/Odoo support |
| **Mobile** | PWA with Vue.js | Single codebase, offline support |

### 19.2 Community Module Strategy Recommendations (v2.0)

| Area | Recommendation | Rationale |
|------|----------------|-----------|
| **Module Sourcing** | OCA-first approach — always check OCA before custom development | 1000+ production-ready modules, zero cost, community-maintained |
| **OCA Governance** | Pin OCA module versions in `requirements.txt` and `__manifest__.py` | Prevent unexpected breaking changes during updates |
| **Testing** | Run full test suite after every OCA module update | OCA modules include unit tests; verify compatibility |
| **Contribution** | Submit bug fixes and translations back to OCA repositories | Ensures long-term maintenance, strengthens community |
| **Fallback Plan** | Maintain internal forks of critical OCA modules (credit control, approvals) | Guarantees continuity if upstream development pauses |
| **License Compliance** | Track AGPL-3 vs LGPL-3 for every community module | AGPL-3 requires source disclosure for network use |
| **Module Audit** | Quarterly review of OCA module updates and security patches | Stay current with vulnerability fixes |

### 19.3 Future Scalability Recommendations

| Milestone | Technology Enhancement |
|-----------|----------------------|
| **50+ Users** | Add Redis cluster for session |
| **100+ Users** | Kubernetes deployment |
| **Multi-location** | PostgreSQL read replicas |
| **High Traffic** | CDN for static assets |
| **OCA Growth** | Evaluate new OCA modules quarterly for custom module replacement |

---

## 20. APPENDICES

### Appendix A: Complete Technology Inventory

#### A.1 Core Infrastructure Technologies

| Category | Technology | Version | License | Cost |
|----------|------------|---------|---------|------|
| **Platform** | Odoo CE | 19.0 | AGPL-3 | Free |
| **Language** | Python | 3.11 | PSF | Free |
| **Database** | PostgreSQL | 15 | PostgreSQL | Free |
| **Cache** | Redis | 7.x | BSD | Free |
| **Web Server** | Nginx | 1.24 | BSD | Free |
| **OS** | Ubuntu | 24.04 LTS | GPL | Free |
| **Container** | Docker | 24.x | Apache 2.0 | Free |
| **Orchestration** | Kubernetes | 1.28+ | Apache 2.0 | Free |
| **CI/CD** | GitHub Actions | Latest | - | Free tier |
| **Monitoring** | Grafana | 10.x | AGPL-3 | Free |
| **Metrics** | Prometheus | 2.x | Apache 2.0 | Free |
| **Logs** | Loki | 2.x | AGPL-3 | Free |
| **Error Tracking** | Sentry | Latest | BSL | Free tier |
| **SSL** | Let's Encrypt | - | - | Free |

#### A.2 OCA Community Modules (Tier 2A)

| # | Module | OCA Repository | License | Odoo 19 | Purpose |
|---|--------|---------------|---------|---------|---------|
| 1 | web_responsive | OCA/web | AGPL-3 | ✅ | Responsive backend UI |
| 2 | web_advanced_search | OCA/web | AGPL-3 | ✅ | Advanced search filters |
| 3 | web_dialog_size | OCA/web | LGPL-3 | ✅ | Expandable dialog windows |
| 4 | web_m2x_options | OCA/web | AGPL-3 | ✅ | Many2one/Many2many display control |
| 5 | web_listview_range_select | OCA/web | AGPL-3 | ✅ | Shift-click range select in lists |
| 6 | web_refresher | OCA/web | AGPL-3 | ✅ | Manual view refresh button |
| 7 | web_search_with_and | OCA/web | AGPL-3 | ✅ | AND conditions in search |
| 8 | web_tree_many2one_clickable | OCA/web | AGPL-3 | ✅ | Clickable Many2one in tree views |
| 9 | web_environment_ribbon | OCA/web | AGPL-3 | ✅ | Environment identification ribbon |
| 10 | web_pivot_computed_measure | OCA/web | AGPL-3 | ✅ | Computed measures in pivot tables |
| 11 | web_no_bubble | OCA/web | AGPL-3 | ✅ | Remove help bubbles from UI |
| 12 | account_financial_report | OCA/account-financial-reporting | AGPL-3 | ✅ | GL, TB, Aged Balance, Partner Ledger |
| 13 | mis_builder | OCA/mis-builder | AGPL-3 | ✅ | KPI/Financial report builder |
| 14 | account_reconciliation_widget | OCA/account-reconcile | AGPL-3 | ✅ | Bank reconciliation UI |
| 15 | account_reconcile_oca | OCA/account-reconcile | AGPL-3 | ✅ | Enhanced reconciliation engine |
| 16 | account_payment_order | OCA/account-payment | AGPL-3 | ✅ | Payment order management |
| 17 | account_invoice_merge | OCA/account-invoicing | AGPL-3 | ✅ | Merge draft invoices |
| 18 | account_credit_control | OCA/credit-control | AGPL-3 | ✅ | Customer credit control |
| 19 | partner_credit_limit | OCA/credit-control | AGPL-3 | ✅ | Partner credit limits |
| 20 | sale_order_type | OCA/sale-workflow | AGPL-3 | ✅ | Sale order type classification |
| 21 | sale_order_line_sequence | OCA/sale-workflow | AGPL-3 | ✅ | Line sequence propagation |
| 22 | sale_tier_validation | OCA/sale-workflow | AGPL-3 | ✅ | Multi-level sale approval |
| 23 | purchase_tier_validation | OCA/purchase-workflow | AGPL-3 | ✅ | Multi-level purchase approval |
| 24 | purchase_discount | OCA/purchase-workflow | AGPL-3 | ✅ | Purchase line discounts |
| 25 | base_tier_validation | OCA/server-ux | AGPL-3 | ✅ | Generic multi-tier approval framework |
| 26 | stock_barcodes | OCA/stock-logistics-barcode | AGPL-3 | ✅ | Barcode scanner support |
| 27 | stock_barcodes_gs1 | OCA/stock-logistics-barcode | AGPL-3 | ✅ | GS1 barcode format support |
| 28 | stock_picking_batch_extended | OCA/stock-logistics-workflow | AGPL-3 | ✅ | Extended batch picking |
| 29 | quality_control_oca | OCA/manufacture | AGPL-3 | ✅ | Quality control inspections |
| 30 | report_xlsx | OCA/reporting-engine | AGPL-3 | ✅ | Excel XLSX report generation |
| 31 | report_xlsx_helper | OCA/reporting-engine | AGPL-3 | ✅ | XLSX report helper utilities |
| 32 | partner_firstname | OCA/partner-contact | AGPL-3 | ✅ | First/Last name split |
| 33 | partner_contact_access_link | OCA/partner-contact | AGPL-3 | ✅ | Direct contact access links |
| 34 | product_brand | OCA/brand | AGPL-3 | ✅ | Product brand management |
| 35 | auditlog | OCA/server-tools | AGPL-3 | ✅ | Comprehensive audit trail |
| 36 | queue_job | OCA/queue | LGPL-3 | ✅ | Background job queue processor |
| 37 | base_name_search_improved | OCA/server-tools | AGPL-3 | ✅ | Flexible name search |
| 38 | date_range | OCA/server-ux | AGPL-3 | ✅ | Global date range filters |
| 39 | server_action_mass_edit | OCA/server-ux | AGPL-3 | ✅ | Bulk record editing |
| 40 | mail_debrand | OCA/social | AGPL-3 | ✅ | Remove Odoo branding from emails |
| 41 | mail_tracking | OCA/social | AGPL-3 | ✅ | Email delivery tracking |
| 42 | connector | OCA/connector | AGPL-3 | ✅ | Generic connector framework |
| 43 | base_rest | OCA/rest-api | LGPL-3 | ✅ | REST API endpoint framework |
| 44 | dms | OCA/dms | LGPL-3 | ✅ | Document Management System |
| 45 | password_security | OCA/server-auth | LGPL-3 | ✅ | Password policy enforcement |
| 46 | auth_signup_verify_email | OCA/server-auth | AGPL-3 | ✅ | Email verification on signup |

#### A.3 Free Marketplace Modules (Tier 2B)

| # | Module | Provider | License | Odoo 19 | Purpose |
|---|--------|----------|---------|---------|---------|
| 1 | om_account_accountant | Odoo Mates | LGPL-3 | ✅ | Full Accounting dashboard for CE |
| 2 | accounting_pdf_reports | Cybrosys | LGPL-3 | ✅ | Financial PDF report suite |
| 3 | base_accounting_kit | Cybrosys | LGPL-3 | ✅ | Comprehensive Accounting Kit for CE |
| 4 | ohrms_core | Cybrosys (OpenHRMS) | LGPL-3 | ✅ | OpenHRMS Core module |
| 5 | hrms_dashboard | Cybrosys (OpenHRMS) | LGPL-3 | ✅ | HR analytics dashboard |
| 6 | ohrms_loan | Cybrosys (OpenHRMS) | LGPL-3 | ✅ | Employee loan management |
| 7 | hr_payroll_community | Community fork | LGPL-3 | ✅ | Payroll processing for CE |
| 8 | backend_theme_v19 | Selected vendor | LGPL-3 | ✅ | Modern backend theme |

#### A.4 Custom Modules (Tier 3)

| # | Module | Developer | License | Purpose |
|---|--------|-----------|---------|---------|
| 1 | sd_lc_management | Smart Distribution Team | Proprietary | LC/Import management (RFP 9.1) |
| 2 | sd_landing_cost | Smart Distribution Team | Proprietary | Landing cost calculator (RFP 9.2) |
| 3 | sd_bangladesh_vat | Smart Distribution Team | Proprietary | Bangladesh VAT/AIT (RFP 6.6.7) |
| 4 | sd_mobile_sales | Smart Distribution Team | Proprietary | Mobile sales PWA enhancement |
| 5 | sd_reports | Smart Distribution Team | Proprietary | Bangladesh-specific custom reports |

### Appendix B: Version Compatibility Matrix

| Component | Minimum | Recommended | Maximum |
|-----------|---------|-------------|---------|
| Python | 3.10 | 3.11 | 3.12 |
| PostgreSQL | 12 | 15 | 16 |
| Node.js | 18 | 20 LTS | 22 |
| Docker | 20.10 | 24.x | Latest |
| Kubernetes | 1.25 | 1.28 | 1.29 |
| Ubuntu | 22.04 | 24.04 | 24.04 |

### Appendix C: Performance Benchmarks

| Metric | Target | Technology Enabler |
|--------|--------|-------------------|
| Page Load Time | <3 seconds | Nginx caching, CDN |
| API Response Time | <500ms | PostgreSQL optimization |
| Concurrent Users | 100+ | Worker processes, Redis |
| Database Size | 50GB+ | PostgreSQL partitioning |
| File Storage | 100GB+ | S3/Object storage |
| Backup Recovery | <4 hours | Point-in-time recovery |

### Appendix D: OCA Repository Reference Guide (v2.0)

| # | OCA Repository | GitHub URL | Modules Used | Functional Area |
|---|---------------|------------|-------------|-----------------|
| 1 | OCA/web | github.com/OCA/web | 11 modules | Backend UI/UX enhancements |
| 2 | OCA/account-financial-reporting | github.com/OCA/account-financial-reporting | 2 modules | Financial reports (GL, TB, Aged) |
| 3 | OCA/mis-builder | github.com/OCA/mis-builder | 1 module | KPI/Management reporting |
| 4 | OCA/account-reconcile | github.com/OCA/account-reconcile | 2 modules | Bank reconciliation |
| 5 | OCA/account-payment | github.com/OCA/account-payment | 1 module | Payment order management |
| 6 | OCA/account-invoicing | github.com/OCA/account-invoicing | 1 module | Invoice operations |
| 7 | OCA/credit-control | github.com/OCA/credit-control | 2 modules | Customer credit management |
| 8 | OCA/sale-workflow | github.com/OCA/sale-workflow | 3 modules | Sales process enhancements |
| 9 | OCA/purchase-workflow | github.com/OCA/purchase-workflow | 2 modules | Purchase process enhancements |
| 10 | OCA/server-ux | github.com/OCA/server-ux | 3 modules | Approval framework, date ranges, mass edit |
| 11 | OCA/stock-logistics-barcode | github.com/OCA/stock-logistics-barcode | 2 modules | Barcode scanning |
| 12 | OCA/stock-logistics-workflow | github.com/OCA/stock-logistics-workflow | 1 module | Batch picking |
| 13 | OCA/manufacture | github.com/OCA/manufacture | 1 module | Quality control |
| 14 | OCA/reporting-engine | github.com/OCA/reporting-engine | 2 modules | Excel/XLSX report engine |
| 15 | OCA/partner-contact | github.com/OCA/partner-contact | 2 modules | Contact management |
| 16 | OCA/brand | github.com/OCA/brand | 1 module | Product brand management |
| 17 | OCA/server-tools | github.com/OCA/server-tools | 2 modules | Audit trail, search utilities |
| 18 | OCA/queue | github.com/OCA/queue | 1 module | Background job processing |
| 19 | OCA/social | github.com/OCA/social | 2 modules | Email debranding and tracking |
| 20 | OCA/connector | github.com/OCA/connector | 1 module | Integration framework |
| 21 | OCA/rest-api | github.com/OCA/rest-api | 1 module | REST API endpoints |
| 22 | OCA/dms | github.com/OCA/dms | 1 module | Document management |
| 23 | OCA/server-auth | github.com/OCA/server-auth | 2 modules | Authentication & security |

> **Total:** 23 OCA repositories providing 46 modules for Smart Distribution ERP

### Appendix E: Module Installation & Dependency Matrix (v2.0)

#### E.1 Installation Priority Order

Modules must be installed in the following sequence to resolve dependencies correctly:

| Phase | Modules | Dependencies | Notes |
|-------|---------|-------------|-------|
| **Phase 1: Core** | Odoo CE base, web, mail, sale, purchase, stock, account, mrp, hr, project | None (native) | Standard Odoo installation |
| **Phase 2: OCA Foundation** | base_tier_validation, queue_job, connector, base_rest, base_name_search_improved | Phase 1 | Provides frameworks used by other OCA modules |
| **Phase 3: OCA Web/UI** | web_responsive, web_advanced_search, web_dialog_size, web_m2x_options, web_listview_range_select, web_refresher, web_search_with_and, web_tree_many2one_clickable, web_environment_ribbon, web_pivot_computed_measure, web_no_bubble | Phase 1 | Independent UI modules; no cross-dependencies |
| **Phase 4: OCA Accounting** | account_financial_report, mis_builder, account_reconciliation_widget, account_reconcile_oca, account_payment_order, account_invoice_merge | Phase 1 (account) | Financial reporting and reconciliation |
| **Phase 5: OCA Credit & Approval** | account_credit_control, partner_credit_limit, sale_tier_validation, purchase_tier_validation | Phase 2 (base_tier_validation) | Credit control depends on partner module; approvals depend on tier validation |
| **Phase 6: OCA Sales & Purchase** | sale_order_type, sale_order_line_sequence, purchase_discount | Phase 1 (sale, purchase) | Sales and purchase workflow enhancements |
| **Phase 7: OCA Stock & Logistics** | stock_barcodes, stock_barcodes_gs1, stock_picking_batch_extended, quality_control_oca | Phase 1 (stock, mrp) | Warehouse and quality operations |
| **Phase 8: OCA Reporting** | report_xlsx, report_xlsx_helper | Phase 1 | Excel report generation engine |
| **Phase 9: OCA Utilities** | auditlog, date_range, server_action_mass_edit, partner_firstname, partner_contact_access_link, product_brand, dms, password_security, auth_signup_verify_email, mail_debrand, mail_tracking | Phase 1 | Server tools and utilities |
| **Phase 10: Marketplace** | om_account_accountant, base_accounting_kit, accounting_pdf_reports, ohrms_core, hrms_dashboard, ohrms_loan, hr_payroll_community, backend_theme_v19 | Phase 1 | Free marketplace modules |
| **Phase 11: Custom** | sd_lc_management, sd_landing_cost, sd_bangladesh_vat, sd_mobile_sales, sd_reports | Phase 1-10 | Custom modules depend on OCA modules being present |

#### E.2 Key Dependency Chains

```text
base_tier_validation
├── sale_tier_validation      (sale order approvals)
├── purchase_tier_validation  (purchase order approvals)
└── [extensible to any model]

account_credit_control
└── partner_credit_limit      (credit limit enforcement)

connector
├── base_rest                 (REST API framework)
└── queue_job                 (background job processing)

report_xlsx
└── report_xlsx_helper        (utility functions)

stock_barcodes
└── stock_barcodes_gs1        (GS1 format extension)
```

### Appendix F: Custom vs OCA Module Decision Log (v2.0)

This appendix documents the rationale behind each "build vs adopt" decision for Smart Distribution ERP requirements.

#### F.1 Requirements Fulfilled by OCA Modules (Build → Adopt)

| Requirement | Original Plan (v1.0) | OCA Solution (v2.0) | Decision Rationale |
|-------------|----------------------|---------------------|-------------------|
| Credit Control | Custom `sd_credit_control` module | OCA `account_credit_control` + `partner_credit_limit` | OCA module covers 95% of requirements (credit policies, dunning letters, follow-up levels). Remaining 5% achievable via configuration. |
| Approval Workflows | Custom `sd_approval_workflow` module | OCA `base_tier_validation` + `sale_tier_validation` + `purchase_tier_validation` | OCA provides a generic, model-agnostic approval framework with multi-level support. Eliminates ~2,000 lines of custom code. |
| Expiry Alert System | Custom `sd_expiry_alert` module | Odoo 19 native `product_expiry` module | Odoo 19 CE includes native expiry tracking with lot/serial number integration. Custom module was redundant. |
| Excel Reports | Custom report generator in `sd_reports` | OCA `report_xlsx` + `report_xlsx_helper` | OCA provides a robust XLSX engine. Custom `sd_reports` scope reduced to Bangladesh-specific formats only. |
| Financial Reports | Custom financial report templates | OCA `account_financial_report` + `mis_builder` | OCA provides GL, Trial Balance, Aged Receivable/Payable, Partner Ledger, and custom KPI builder. Production-proven. |
| Bank Reconciliation | Odoo CE basic reconciliation | OCA `account_reconciliation_widget` + `account_reconcile_oca` | Restores the advanced reconciliation interface removed from CE in recent versions. |
| Audit Trail | Custom audit logging | OCA `auditlog` | OCA module provides configurable audit trails for any model with field-level change tracking. |
| Barcode Scanning | Custom barcode integration | OCA `stock_barcodes` + `stock_barcodes_gs1` | OCA provides full barcode scanning with GS1 support, eliminating need for custom barcode logic. |

#### F.2 Requirements Retained as Custom Development

| Requirement | Module | Reason OCA Cannot Fulfill |
|-------------|--------|--------------------------|
| LC/Import Management | `sd_lc_management` | Bangladesh-specific Letter of Credit workflow involving local bank regulations, BFTN integration, and customs clearance procedures unique to Bangladesh import law. No OCA equivalent exists. |
| Landing Cost Calculator | `sd_landing_cost` | Bangladesh-specific customs duty calculations including CD, SD, VAT, AIT, RD, and CESS with NBR tariff schedule integration. Mathematical formulas are unique to Bangladesh Customs Act. |
| VAT/AIT Compliance | `sd_bangladesh_vat` | Bangladesh National Board of Revenue (NBR) Mushak forms (6.1, 6.2, 6.2.1, 6.3, 6.5, 6.6, 6.10, 9.1), BIN validation, and electronic filing requirements. 100% country-specific. |
| Mobile Sales Enhancement | `sd_mobile_sales` | Custom PWA tailored to Smart Distribution's field sales workflow with offline order capture, GPS tracking, and route optimization specific to Bangladesh distribution patterns. |
| Bangladesh Reports | `sd_reports` | Reduced scope (v2.0) — now only Bangladesh-specific report formats (NBR returns, bank-specific LC reports, local statutory formats). Generic reports handled by OCA modules. |

#### F.3 Decision Framework Applied

For every new requirement, the following evaluation order was applied:

1. **Check Odoo 19 CE Core** — Is it available natively? → Use it
2. **Check OCA Repository** — Is there a maintained OCA module? → Adopt it
3. **Check Odoo Apps Store (Free)** — Is there a free marketplace module? → Evaluate and adopt
4. **Build Custom** — Only if steps 1-3 yield no viable solution → Develop custom module

> **Result:** This framework reduced custom module count from 8 → 5 (37.5% reduction) and estimated custom development effort by ~40-50%.

---

**DOCUMENT END**

*This Technology Stack document ensures full compliance with Smart Distribution's RFP, BRD, and URD requirements while maintaining zero license cost through the 3-tier approach: Odoo 19 Community Edition Core + OCA/Free Marketplace Modules (46 OCA + 8 Marketplace) + Custom Development (5 modules).*

**Prepared by:** Technical Architecture Team
**Date:** March 01, 2026
**Version:** 2.0 - Final
**Previous Version:** 1.0 (February 03, 2026) — Odoo 19 CE + Custom Development only
**Change Summary:** Adopted 3-tier module strategy incorporating 46 OCA modules and 8 free marketplace modules, reducing custom modules from 8 to 5 (~40-50% custom development reduction)

---

**Approval Signatures:**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Technical Lead | ___________ | ___________ | ___/___/2026 |
| Project Manager | ___________ | ___________ | ___/___/2026 |
| Client IT Manager | ___________ | ___________ | ___/___/2026 |
