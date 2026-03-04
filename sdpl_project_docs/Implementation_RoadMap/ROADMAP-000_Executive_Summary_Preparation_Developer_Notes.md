# ROADMAP-000: Executive Summary, Preparation & Developer Notes
# Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-000 |
| **Version** | 2.0 |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Classification** | Internal - Development Team |
| **Document Type** | Executive Summary & Preparation Guide |

> **v2.0 Update (March 01, 2026):** Revised to reflect 3-tier module strategy — Odoo 19 CE Core + 46 OCA Community Modules + 8 Free Marketplace Modules + 5 Custom Modules. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for authoritative module list.

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Project Overview](#2-project-overview)
3. [Business Context](#3-business-context)
4. [Technical Architecture Overview](#4-technical-architecture-overview)
5. [Implementation Phases Summary](#5-implementation-phases-summary)
6. [Development Team Structure](#6-development-team-structure)
7. [Development Environment Setup](#7-development-environment-setup)
8. [Project Governance](#8-project-governance)
9. [Risk Management](#9-risk-management)
10. [Quality Standards](#10-quality-standards)
11. [Communication Plan](#11-communication-plan)
12. [Developer Notes & Guidelines](#12-developer-notes--guidelines)
13. [Code Standards & Conventions](#13-code-standards--conventions)
14. [Testing Strategy](#14-testing-strategy)
15. [Documentation Requirements](#15-documentation-requirements)
16. [Deployment Strategy](#16-deployment-strategy)
17. [Critical Success Factors](#17-critical-success-factors)
18. [Appendices](#18-appendices)

---

## 1. Executive Summary

### 1.1 Purpose of This Document

This document serves as the master reference guide for the Smart Distribution ERP Implementation project. It provides:
- Complete project overview and business context
- Comprehensive 17-phase implementation roadmap summary
- Development team setup and responsibilities
- Development environment configuration
- Code standards and best practices
- Quality assurance guidelines
- Critical notes for the development team

### 1.2 Project Summary

| Parameter | Value |
|-----------|-------|
| **Project Name** | Smart Distribution ERP Implementation |
| **Client** | Smart Distribution (Pvt.) Ltd |
| **Implementation Partner** | Unisoft Systems Ltd |
| **ERP Platform** | Odoo 19 Community Edition |
| **Project Duration** | 8 months (32 weeks) |
| **Start Date** | April 1, 2026 |
| **Go-Live Date** | November 30, 2026 |
| **Total Investment** | BDT 5,800,000 |
| **Team Size** | 3 Full-stack Developers |

### 1.3 Key Deliverables

1. **3-Tier Module Strategy** - 5 Custom Modules + 46 OCA Community Modules + 8 Free Marketplace Modules, tailored to Bangladesh FMCG distribution requirements
2. **4 External Integrations** - E-commerce, payment gateway, SMS, exchange rates
3. **Bangladesh Compliance** - VAT Act 2012, AIT deductions, Mushak forms
4. **Multi-warehouse System** - 3 warehouses with FEFO and batch tracking
5. **Letter of Credit Management** - Complete import LC lifecycle
6. **Credit Control System** - Via OCA `account_credit_control` + `partner_credit_limit` modules (zero custom development)
7. **Executive Dashboards** - Real-time KPI monitoring and analytics

### 1.4 Success Metrics

| Metric | Target |
|--------|--------|
| System Uptime | 99.5% |
| Response Time | < 3 seconds |
| Code Coverage | > 80% |
| Bug Density | < 1 per 1000 LOC |
| User Adoption | > 90% |
| Training Completion | 100% |

---

## 2. Project Overview

### 2.1 Project Background

Smart Distribution (Pvt.) Ltd is a growing FMCG distribution company in Bangladesh with operations spanning:
- **Import Business (70%)**: Importing consumer goods through Letters of Credit
- **Manufacturing (20%)**: Local production of select products
- **E-commerce (10%)**: Online retail through web platform

The current operations rely on disconnected spreadsheets and manual processes, leading to:
- Inefficient inventory management
- Manual VAT/AIT calculations
- No real-time visibility into business operations
- Difficulty in credit management
- Compliance challenges with NBR requirements

### 2.2 Project Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Implement comprehensive ERP covering all business operations | Critical |
| 2 | Automate Bangladesh VAT/AIT compliance and Mushak form generation | Critical |
| 3 | Digitize Letter of Credit management from application to closure | Critical |
| 4 | Implement multi-warehouse inventory with FEFO and batch tracking | High |
| 5 | Establish customer credit control via OCA modules with tier-based approval workflows | High |
| 6 | Integrate e-commerce platform for order synchronization | High |
| 7 | Provide real-time executive dashboards and analytics | Medium |
| 8 | Enable mobile access for field operations | Medium |

### 2.3 Project Scope

#### In Scope
- Odoo 19 CE installation and configuration
- 5 custom module development + 46 OCA community modules + 8 free marketplace modules
- 4 external system integrations
- Data migration from existing systems
- User training and documentation
- 3-month post-go-live support

#### Out of Scope
- Hardware procurement (client responsibility)
- Internet connectivity setup
- Third-party software licenses
- Business process reengineering consulting
- Legacy system decommissioning

### 2.4 Project Constraints

| Constraint | Description | Mitigation |
|------------|-------------|------------|
| Timeline | Fixed 8-month deadline | Agile methodology, parallel development |
| Budget | Fixed BDT 5.8M | Prioritize critical features, defer nice-to-haves |
| Resources | 3 developers only | Efficient task allocation, focused sprints |
| Technology | Odoo 19 CE (no Enterprise features) | Custom development for missing features |
| Compliance | Bangladesh tax laws | Close collaboration with client's finance team |

---

## 3. Business Context

### 3.1 Company Profile

| Field | Value |
|-------|-------|
| **Company Name** | Smart Distribution (Pvt.) Ltd |
| **Industry** | FMCG Distribution |
| **Location** | Dhaka, Bangladesh |
| **Established** | [Year] |
| **Employee Count** | 70 (scalable to 100+) |
| **Annual Revenue** | [Confidential] |

### 3.2 Product Portfolio

| Category | Sub-Categories | SKU Count |
|----------|----------------|-----------|
| Baby Care | Diapers, Wipes, Accessories, Feeding | 35+ |
| Adult Care | Adult diapers, Incontinence products | 20+ |
| Household | Cleaning, Detergents, Disposables | 30+ |
| Food & Beverage | Snacks, Beverages, Baby food | 25+ |
| Oral Care | Toothpaste, Toothbrush, Mouthwash | 15+ |
| Medical | Medical supplies, First aid | 10+ |
| **Total** | | **135+** |

### 3.3 Business Operations

#### 3.3.1 Import Operations (70% of Business)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         IMPORT BUSINESS FLOW                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │ Supplier │───▶│ Proforma │───▶│    LC    │───▶│ Shipment │              │
│  │ Selection│    │ Invoice  │    │ Opening  │    │ Tracking │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│        │              │               │               │                      │
│        ▼              ▼               ▼               ▼                      │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │   Port   │───▶│ Customs  │───▶│ Landing  │───▶│   GRN    │              │
│  │ Clearance│    │  Duty    │    │   Cost   │    │ Receipt  │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 3.3.2 Manufacturing Operations (20% of Business)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       MANUFACTURING BUSINESS FLOW                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │   Raw    │───▶│   BOM    │───▶│Production│───▶│  Quality │              │
│  │ Material │    │ Planning │    │  Order   │    │  Check   │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│        │              │               │               │                      │
│        ▼              ▼               ▼               ▼                      │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │  Costing │───▶│ Finished │───▶│Inventory │───▶│  Sales   │              │
│  │          │    │  Goods   │    │  Update  │    │          │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 3.3.3 E-commerce Operations (10% of Business)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        E-COMMERCE BUSINESS FLOW                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │  Online  │───▶│  Order   │───▶│  Order   │───▶│ Delivery │              │
│  │  Order   │    │   Sync   │    │Processing│    │ Dispatch │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│        │              │               │               │                      │
│        ▼              ▼               ▼               ▼                      │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │ Payment  │───▶│ Payment  │───▶│ Invoice  │───▶│ Customer │              │
│  │  Online  │    │   Sync   │    │ Creation │    │ Feedback │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 3.4 Warehouse Infrastructure

| Code | Warehouse Name | Location | Purpose | Capacity |
|------|---------------|----------|---------|----------|
| WH-DM | Dhaka Main | Dhaka | Primary storage, Distribution hub | 10,000 sq ft |
| WH-DS | Dhaka Secondary | Dhaka | Overflow, Buffer stock | 5,000 sq ft |
| WH-CG | Chittagong Port | Chittagong | Port clearance, Regional distribution | 3,000 sq ft |

### 3.5 Customer Segments

| Segment | Count | Credit Terms | Revenue Share |
|---------|-------|--------------|---------------|
| Distributors | 50+ | 30-60 days | 45% |
| Retailers | 200+ | 15-30 days | 35% |
| Institutions | 20+ | 45-60 days | 10% |
| E-commerce (B2C) | N/A | Immediate | 10% |

### 3.6 Compliance Requirements

#### 3.6.1 Bangladesh VAT Act 2012

| Requirement | Description | Module |
|-------------|-------------|--------|
| VAT Registration | BIN registration required | sd_bangladesh_vat_ait |
| Output VAT | 15% on sales | sd_bangladesh_vat_ait |
| Input VAT | 15% credit on purchases | sd_bangladesh_vat_ait |
| Mushak 6.3 | Sales VAT challan | sd_bangladesh_vat_ait |
| Mushak 6.4 | VAT deduction at source | sd_bangladesh_vat_ait |
| Mushak 6.5 | VAT credit note | sd_bangladesh_vat_ait |

#### 3.6.2 Advance Income Tax (AIT)

| Supplier Type | Goods Rate | Services Rate |
|--------------|-----------|---------------|
| With TIN | 5% | 7.5% |
| Without TIN | 7.5% | 10% |

#### 3.6.3 Import Duties

| Duty Type | Rate | Description |
|-----------|------|-------------|
| Customs Duty (CD) | 5-25% | Based on HS Code |
| Regulatory Duty (RD) | 0-15% | Additional regulatory |
| Supplementary Duty (SD) | 0-60% | Luxury items |
| Advance Tax (AT) | 5% | At import |
| Advance Income Tax (AIT) | 5% | At import |
| Import VAT | 15% | Standard rate |

---

## 4. Technical Architecture Overview

### 4.1 System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        PRODUCTION ARCHITECTURE                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐                   │
│  │   Client    │     │   Client    │     │   Client    │                   │
│  │  (Browser)  │     │  (Mobile)   │     │  (API)      │                   │
│  └──────┬──────┘     └──────┬──────┘     └──────┬──────┘                   │
│         │                   │                   │                           │
│         └───────────────────┼───────────────────┘                           │
│                             │                                               │
│                             ▼                                               │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                        NGINX (Reverse Proxy)                         │   │
│  │                     - SSL Termination                                │   │
│  │                     - Load Balancing                                 │   │
│  │                     - Static File Serving                            │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                             │                                               │
│                             ▼                                               │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                     ODOO APPLICATION LAYER                           │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐            │   │
│  │  │  Odoo    │  │  Odoo    │  │  Odoo    │  │  Odoo    │            │   │
│  │  │ Worker 1 │  │ Worker 2 │  │ Worker 3 │  │ Worker 4 │            │   │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘            │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                             │                                               │
│              ┌──────────────┼──────────────┐                               │
│              │              │              │                               │
│              ▼              ▼              ▼                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                     │
│  │  PostgreSQL  │  │    Redis     │  │  File Store  │                     │
│  │   Database   │  │   Cache      │  │  (Attachments)│                    │
│  └──────────────┘  └──────────────┘  └──────────────┘                     │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Technology Stack Details

#### 4.2.1 Core Technologies

| Layer | Technology | Version | Purpose |
|-------|------------|---------|---------|
| Application | Odoo | 19 CE | ERP Framework |
| Backend | Python | 3.11+ | Server-side logic |
| Frontend | OWL Framework | 2.x | Reactive UI components |
| Database | PostgreSQL | 15+ | Primary data store |
| Cache | Redis | 7.x | Session, cache |
| Web Server | Nginx | 1.24+ | Reverse proxy, SSL |
| Container | Docker | 24.x | Containerization |
| Orchestration | Kubernetes | 1.28+ | Container orchestration |

#### 4.2.2 Development Tools

| Tool | Purpose | Configuration |
|------|---------|---------------|
| VSCode | IDE | With Python, Odoo extensions |
| Git | Version control | GitHub repository |
| Docker Compose | Local development | Multi-container setup |
| pgAdmin | Database management | PostgreSQL GUI |
| Postman | API testing | REST API testing |
| Chrome DevTools | Frontend debugging | JavaScript debugging |

### 4.3 Module Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        CUSTOM MODULE DEPENDENCIES                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│                          ┌───────────────┐                                  │
│                          │   sd_core     │                                  │
│                          │  (Foundation) │                                  │
│                          └───────┬───────┘                                  │
│                                  │                                          │
│      ┌──────────────────────────┴──────────────────────────┐              │
│      │                                                     │              │
│      ▼                                                     ▼              │
│ ┌──────────┐                                        ┌──────────────┐       │
│ │sd_lc_    │                                        │sd_bangladesh_│       │
│ │management│                                        │vat_ait       │       │
│ └────┬─────┘                                        └──────────────┘       │
│      │                                                                      │
│      ▼                                                                      │
│ ┌──────────────┐                                                           │
│ │sd_landing_   │                                                           │
│ │cost          │                                                           │
│ └──────────────┘                                                           │
│                                                                              │
│ ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐ │
│ │sd_multi_     │   │sd_ecommerce_ │   │sd_mrp_       │   │sd_hr_        │ │
│ │warehouse     │   │integration   │   │extension     │   │extension     │ │
│ └──────────────┘   └──────────────┘   └──────────────┘   └──────────────┘ │
│                                                                              │
│ ┌──────────────┐   ┌──────────────┐                                        │
│ │sd_reports_   │   │sd_audit_     │                                        │
│ │dashboard     │   │trail         │                                        │
│ └──────────────┘   └──────────────┘                                        │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.4 Database Architecture

#### 4.4.1 Schema Organization

| Schema | Purpose | Tables |
|--------|---------|--------|
| public | Odoo standard tables | All standard Odoo models |
| sd_custom | Custom module tables | Custom models (lc, landing_cost, etc.) |

#### 4.4.2 Key Custom Tables

| Table | Module | Purpose | Est. Records |
|-------|--------|---------|--------------|
| sd_lc_master | sd_lc_management | LC master records | 500/year |
| sd_lc_amendment | sd_lc_management | LC amendments | 200/year |
| sd_landing_cost | sd_landing_cost | Import costing | 500/year |
| sd_mushak_6_3 | sd_bangladesh_vat_ait | VAT challans | 50,000/year |

---

## 5. Implementation Phases Summary

### 5.1 Phase Overview

| Phase | Title | Weeks | Key Deliverables |
|-------|-------|-------|------------------|
| 0 | Project Initialization | 1-2 | Dev environment, Git, team setup |
| 1 | Odoo Installation | 2-3 | Odoo 19 CE installed, configured |
| 2 | Core Module | 3-5 | sd_core with shared utilities |
| 3 | Financial Foundation | 5-6 | COA, fiscal periods, tax setup |
| 4 | Security | 6-7 | 15 security groups, RBAC |
| 5 | Master Data | 7-9 | Products, UOM, warehouses |
| 6 | LC Management | 9-12 | LC lifecycle module |
| 7 | Landing Cost | 12-14 | Import costing module |
| 8 | Credit Control | 14-16 | OCA account_credit_control + partner_credit_limit configuration |
| 9 | VAT/AIT | 16-18 | Tax compliance module |
| 10 | Inventory | 18-20 | Multi-warehouse module |
| 11 | E-commerce | 20-22 | E-commerce integration |
| 12 | Manufacturing | 22-24 | MRP extension |
| 13 | HR | 24-25 | HR extension |
| 14 | Reports | 25-27 | Dashboards, analytics |
| 15 | Integrations | 27-29 | External API integrations |
| 16 | Testing | 29-31 | UAT, performance testing |
| 17 | Go-Live | 31-32 | Deployment, training |

### 5.2 Phase Dependencies

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        PHASE DEPENDENCY DIAGRAM                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Phase 0 ──▶ Phase 1 ──▶ Phase 2 ──┬──▶ Phase 3 ──▶ Phase 9               │
│                           │        │                                        │
│                           │        ├──▶ Phase 4                             │
│                           │        │                                        │
│                           │        └──▶ Phase 5 ──┬──▶ Phase 6 ──▶ Phase 7 │
│                           │                       │                         │
│                           │                       ├──▶ Phase 8              │
│                           │                       │                         │
│                           │                       ├──▶ Phase 10             │
│                           │                       │                         │
│                           │                       └──▶ Phase 12             │
│                           │                                                 │
│                           └──▶ Phase 11 (Can start after Phase 5)          │
│                                                                              │
│  Phase 13 (Can start after Phase 5)                                        │
│                                                                              │
│  Phase 14 ──▶ (After Phases 6-13 complete)                                 │
│                                                                              │
│  Phase 15 ──▶ (After Phases 11, 9 complete)                                │
│                                                                              │
│  Phase 16 ──▶ (After all modules complete)                                 │
│                                                                              │
│  Phase 17 ──▶ (After Phase 16 complete)                                    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.3 Milestone Structure

Each phase contains exactly **10 milestones** with the following typical structure:

| Milestone | Typical Pattern | Duration |
|-----------|-----------------|----------|
| M1 | Planning & Analysis | 10% |
| M2 | Database Schema Design | 10% |
| M3 | Model Development | 15% |
| M4 | Business Logic | 15% |
| M5 | UI/Views Development | 15% |
| M6 | Wizards & Reports | 10% |
| M7 | Security Configuration | 5% |
| M8 | Testing | 10% |
| M9 | Documentation | 5% |
| M10 | Review & Sign-off | 5% |

---

## 6. Development Team Structure

### 6.1 Team Composition

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         DEVELOPMENT TEAM STRUCTURE                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│                          ┌────────────────────┐                             │
│                          │   Project Manager  │                             │
│                          │    (Unisoft PM)    │                             │
│                          └─────────┬──────────┘                             │
│                                    │                                        │
│                          ┌─────────▼──────────┐                             │
│                          │   Lead Developer   │                             │
│                          │   (Team Lead)      │                             │
│                          └─────────┬──────────┘                             │
│                                    │                                        │
│              ┌─────────────────────┼─────────────────────┐                  │
│              │                     │                     │                  │
│    ┌─────────▼─────────┐ ┌────────▼────────┐ ┌─────────▼─────────┐        │
│    │   Developer 2     │ │   Developer 3   │ │   QA Engineer     │        │
│    │  (Backend Focus)  │ │ (Frontend/API)  │ │  (Part-time)      │        │
│    └───────────────────┘ └─────────────────┘ └───────────────────┘        │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Role Responsibilities

#### 6.2.1 Lead Developer

| Responsibility | Details |
|----------------|---------|
| Architecture | Design system architecture, module structure |
| Code Review | Review all pull requests, enforce standards |
| Complex Modules | Develop LC Management, Landing Cost, VAT/AIT |
| Team Coordination | Daily standups, sprint planning, blockers |
| Client Communication | Technical discussions, requirement clarification |
| Documentation | Technical architecture, API documentation |

#### 6.2.2 Developer 2 (Backend Focus)

| Responsibility | Details |
|----------------|---------|
| Module Development | OCA Credit Control config, Inventory, Manufacturing |
| Database Design | Schema design, migrations, optimization |
| Business Logic | Python model methods, constraints |
| Testing | Unit tests, integration tests |
| Documentation | Model documentation, code comments |

#### 6.2.3 Developer 3 (Frontend/Integration Focus)

| Responsibility | Details |
|----------------|---------|
| UI Development | OWL components, views, templates |
| Integrations | E-commerce, Payment, SMS APIs |
| Reports | QWeb reports, dashboard widgets |
| User Experience | Usability, responsiveness |
| Testing | UI testing, API testing |

### 6.3 Task Allocation by Phase

| Phase | Lead Dev | Dev 2 | Dev 3 |
|-------|----------|-------|-------|
| 0-1 | Environment Setup | Database Setup | Tool Configuration |
| 2 | sd_core (Core) | Supporting | Supporting |
| 3 | COA, Fiscal | Tax Configuration | Supporting |
| 4 | Security Groups | Record Rules | UI Permissions |
| 5 | Supporting | Master Data | Product UI |
| 6 | LC Management | Supporting | LC UI/Reports |
| 7 | Landing Cost | Supporting | Cost Reports |
| 8 | Supporting | OCA Credit Control config | Credit UI |
| 9 | VAT/AIT Module | Supporting | Mushak Forms |
| 10 | Supporting | Multi-warehouse | Inventory UI |
| 11 | Supporting | Supporting | E-commerce Integration |
| 12 | Supporting | MRP Extension | Production UI |
| 13 | Supporting | HR Extension | HR UI |
| 14 | Dashboard Design | Report Logic | Dashboard UI |
| 15 | API Architecture | Payment Gateway | SMS Integration |
| 16 | Test Coordination | Backend Testing | UI Testing |
| 17 | Deployment Lead | Data Migration | User Training |

---

## 7. Development Environment Setup

### 7.1 Hardware Requirements

#### 7.1.1 Developer Workstation

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | Intel i5 / AMD Ryzen 5 | Intel i7 / AMD Ryzen 7 |
| RAM | 16 GB | 32 GB |
| Storage | 256 GB SSD | 512 GB NVMe SSD |
| Display | 1920x1080 | 2560x1440 (Dual monitors) |
| Network | 10 Mbps | 50+ Mbps |

### 7.2 Software Requirements

#### 7.2.1 Operating System

```bash
# Recommended: Ubuntu 24.04 LTS (Noble Numbat)
# Alternative: Linux Mint, Fedora

# System update
sudo apt update && sudo apt upgrade -y
```

#### 7.2.2 Core Software Installation

```bash
# Python 3.11
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt install python3.11 python3.11-venv python3.11-dev

# PostgreSQL 15
sudo apt install postgresql-15 postgresql-client-15

# Redis
sudo apt install redis-server

# Git
sudo apt install git

# Node.js (for frontend build tools)
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install nodejs

# Docker
sudo apt install docker.io docker-compose
sudo usermod -aG docker $USER
```

#### 7.2.3 VSCode Extensions

| Extension | Purpose |
|-----------|---------|
| Python | Python language support |
| Pylance | Python IntelliSense |
| Odoo IDE | Odoo-specific features |
| GitLens | Git integration |
| PostgreSQL | Database management |
| Docker | Container management |
| ESLint | JavaScript linting |
| Prettier | Code formatting |
| XML Tools | XML formatting |
| REST Client | API testing |

### 7.3 Development Environment Setup

#### 7.3.1 Directory Structure

```
~/development/
├── smart_distribution/
│   ├── odoo/                    # Odoo source code
│   ├── enterprise/              # (If Enterprise features needed)
│   ├── custom_addons/           # Custom modules
│   │   ├── sd_core/
│   │   ├── sd_lc_management/
│   │   ├── sd_landing_cost/
│   │   ├── sd_bangladesh_vat_ait/
│   │   ├── sd_multi_warehouse/
│   │   ├── sd_ecommerce_integration/
│   │   ├── sd_mrp_extension/
│   │   ├── sd_hr_extension/
│   │   ├── sd_reports_dashboard/
│   │   └── sd_audit_trail/
│   ├── config/                  # Configuration files
│   │   ├── odoo.conf
│   │   ├── docker-compose.yml
│   │   └── nginx.conf
│   ├── data/                    # Development data
│   │   ├── demo/
│   │   └── test/
│   ├── docs/                    # Documentation
│   └── scripts/                 # Utility scripts
│       ├── setup.sh
│       ├── backup.sh
│       └── test.sh
```

#### 7.3.2 Docker Compose Configuration

```yaml
# docker-compose.yml
version: '3.8'

services:
  odoo:
    image: odoo:19.0
    container_name: sd_odoo_dev
    depends_on:
      - postgres
      - redis
    ports:
      - "8069:8069"
      - "8072:8072"  # Longpolling
    volumes:
      - ./custom_addons:/mnt/extra-addons
      - ./config/odoo.conf:/etc/odoo/odoo.conf
      - odoo-data:/var/lib/odoo
    environment:
      - HOST=postgres
      - USER=odoo
      - PASSWORD=odoo_dev_password
    command: --dev=reload,qweb,werkzeug,xml

  postgres:
    image: postgres:15
    container_name: sd_postgres_dev
    environment:
      - POSTGRES_USER=odoo
      - POSTGRES_PASSWORD=odoo_dev_password
      - POSTGRES_DB=postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres-data:/var/lib/postgresql/data

  redis:
    image: redis:7
    container_name: sd_redis_dev
    ports:
      - "6379:6379"
    volumes:
      - redis-data:/data

  pgadmin:
    image: dpage/pgadmin4
    container_name: sd_pgadmin_dev
    environment:
      - PGADMIN_DEFAULT_EMAIL=admin@smartdistribution.com
      - PGADMIN_DEFAULT_PASSWORD=admin
    ports:
      - "5050:80"

volumes:
  odoo-data:
  postgres-data:
  redis-data:
```

#### 7.3.3 Odoo Configuration File

```ini
# odoo.conf (Development)
[options]
; Database
db_host = postgres
db_port = 5432
db_user = odoo
db_password = odoo_dev_password
db_name = sd_dev
db_maxconn = 64

; Server
http_port = 8069
longpolling_port = 8072
workers = 0  ; Development mode
max_cron_threads = 1

; Paths
addons_path = /mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons
data_dir = /var/lib/odoo

; Logging
log_level = debug
log_handler = :DEBUG

; Development
dev_mode = reload,qweb,werkzeug,xml

; Performance (Development)
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 8192
limit_time_cpu = 600
limit_time_real = 1200

; Security
admin_passwd = admin_secure_password
list_db = True
```

### 7.4 Git Configuration

#### 7.4.1 Git Setup

```bash
# Configure Git
git config --global user.name "Developer Name"
git config --global user.email "developer@unisoft.com"
git config --global core.autocrlf input
git config --global init.defaultBranch main

# SSH Key Generation
ssh-keygen -t ed25519 -C "developer@unisoft.com"
cat ~/.ssh/id_ed25519.pub  # Add to GitHub
```

#### 7.4.2 Repository Structure

```
smart-distribution-erp/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   └── deploy.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── .gitignore
├── README.md
├── LICENSE
├── requirements.txt
├── setup.py
├── odoo/                      # Odoo source (submodule or copy)
├── custom_addons/             # Custom modules
│   └── ... (modules)
├── config/
│   ├── odoo.conf.example
│   └── docker-compose.yml
├── scripts/
├── tests/
└── docs/
```

#### 7.4.3 .gitignore

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/

# Odoo
*.pyc
filestore/
sessions/
*.log

# IDE
.idea/
.vscode/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Environment
.env
*.local

# Database
*.sql
*.dump

# Node
node_modules/

# Build
dist/
build/
*.egg-info/
```

### 7.5 Development Workflow

#### 7.5.1 Branch Strategy

```
main                    # Production-ready code
├── develop             # Integration branch
│   ├── feature/SD-001-lc-management
│   ├── feature/SD-002-landing-cost
│   ├── bugfix/SD-010-vat-calculation
│   └── hotfix/SD-020-critical-fix
└── release/v1.0.0      # Release preparation
```

#### 7.5.2 Commit Message Convention

```
<type>(<scope>): <subject>

<body>

<footer>

Types:
- feat: New feature
- fix: Bug fix
- docs: Documentation
- style: Formatting
- refactor: Code restructuring
- test: Adding tests
- chore: Maintenance

Example:
feat(lc-management): Add LC amendment workflow

- Implemented amendment request model
- Configured OCA base_tier_validation for approval workflow
- Created amendment history tracking

Closes #SD-045
```

---

## 8. Project Governance

### 8.1 Governance Structure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         PROJECT GOVERNANCE                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────┐     │
│  │                      STEERING COMMITTEE                             │     │
│  │  - Smart Distribution CEO                                           │     │
│  │  - Smart Distribution CFO                                           │     │
│  │  - Unisoft Project Director                                         │     │
│  │  Meeting: Monthly                                                   │     │
│  └────────────────────────────────────────────────────────────────────┘     │
│                                    │                                        │
│                                    ▼                                        │
│  ┌────────────────────────────────────────────────────────────────────┐     │
│  │                      PROJECT MANAGEMENT                             │     │
│  │  - Smart Distribution Project Sponsor                               │     │
│  │  - Unisoft Project Manager                                          │     │
│  │  Meeting: Weekly                                                    │     │
│  └────────────────────────────────────────────────────────────────────┘     │
│                                    │                                        │
│                                    ▼                                        │
│  ┌────────────────────────────────────────────────────────────────────┐     │
│  │                      TECHNICAL TEAM                                 │     │
│  │  - Lead Developer                                                   │     │
│  │  - Developer 2                                                      │     │
│  │  - Developer 3                                                      │     │
│  │  Meeting: Daily (Standup)                                          │     │
│  └────────────────────────────────────────────────────────────────────┘     │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 8.2 Decision Authority Matrix

| Decision Type | Steering | PM | Lead Dev | Developer |
|--------------|----------|-----|----------|-----------|
| Project scope change | Approve | Recommend | Consult | Inform |
| Budget change | Approve | Recommend | Inform | Inform |
| Timeline change | Approve | Recommend | Consult | Inform |
| Technical architecture | Inform | Approve | Recommend | Consult |
| Module design | Inform | Inform | Approve | Recommend |
| Code standards | Inform | Inform | Approve | Consult |
| Bug prioritization | Inform | Approve | Recommend | Recommend |

### 8.3 Change Control Process

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         CHANGE CONTROL PROCESS                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │  Change  │───▶│  Impact  │───▶│  Review  │───▶│ Approval │              │
│  │  Request │    │ Analysis │    │  Board   │    │          │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│       │               │               │               │                     │
│       ▼               ▼               ▼               ▼                     │
│  Log in GitHub   Estimate effort  Weekly meeting  Update backlog           │
│  Issues          Timeline impact  Prioritize      Schedule sprint          │
│                  Resource needs                                             │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 8.4 Escalation Path

| Issue Level | First Contact | Escalate To | Timeframe |
|-------------|---------------|-------------|-----------|
| Technical blocker | Lead Developer | PM | 4 hours |
| Resource conflict | PM | Steering | 1 day |
| Scope creep | PM | Steering | 2 days |
| Critical bug | Lead Developer | PM + Client | 2 hours |
| Security issue | Lead Developer | PM + Client | 1 hour |

---

## 9. Risk Management

### 9.1 Risk Register

| ID | Risk | Probability | Impact | Mitigation | Owner |
|----|------|-------------|--------|------------|-------|
| R01 | Key developer leaves | Low | High | Knowledge sharing, documentation | PM |
| R02 | Scope creep | Medium | High | Change control, clear requirements | PM |
| R03 | Integration failures | Medium | High | Early testing, mock APIs | Lead Dev |
| R04 | Performance issues | Medium | Medium | Load testing, optimization | Lead Dev |
| R05 | Data migration errors | Medium | High | Validation scripts, trial runs | Dev 2 |
| R06 | User resistance | Medium | Medium | Training, change management | PM |
| R07 | Bangladesh regulation change | Low | High | Monitor NBR, flexible design | Lead Dev |
| R08 | Third-party API changes | Low | Medium | API versioning, adapters | Dev 3 |
| R09 | Hardware failure | Low | High | Backups, cloud hosting | Dev 2 |
| R10 | Security breach | Low | Critical | Security audit, encryption | Lead Dev |

### 9.2 Risk Response Matrix

| Risk Level | Response | Action |
|------------|----------|--------|
| Critical | Avoid | Eliminate risk source |
| High | Mitigate | Reduce probability or impact |
| Medium | Transfer | Insurance, contracts |
| Low | Accept | Monitor only |

### 9.3 Contingency Plans

#### 9.3.1 Key Developer Departure

1. Ensure all code is documented and reviewed
2. Maintain knowledge wiki
3. Cross-train team members
4. Keep contractor contacts ready

#### 9.3.2 Timeline Slippage

1. Identify critical path activities
2. Add overtime if within 10%
3. Reduce scope (defer non-critical features)
4. Request timeline extension if > 20%

#### 9.3.3 Integration Failures

1. Use mock APIs during development
2. Early integration testing
3. Fallback to manual processes
4. Negotiate API support from vendors

---

## 10. Quality Standards

### 10.1 Quality Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Code coverage | > 80% | pytest-cov |
| Bug density | < 1 per 1000 LOC | Bug tracking |
| Code review time | < 24 hours | GitHub metrics |
| Build success rate | > 95% | CI/CD metrics |
| Response time | < 3 seconds | Performance testing |
| Uptime | 99.5% | Monitoring |

### 10.2 Code Quality Standards

#### 10.2.1 Python Standards

```python
# PEP 8 Compliance
# - 4 spaces indentation
# - Max line length: 120 characters
# - Use snake_case for functions and variables
# - Use PascalCase for classes
# - Use UPPER_CASE for constants

# Example Model
class LcMaster(models.Model):
    """
    Letter of Credit Master Record

    This model stores the main LC information including
    opening details, amounts, and related documents.
    """
    _name = 'sd.lc.master'
    _description = 'Letter of Credit Master'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    name = fields.Char(
        string='LC Number',
        required=True,
        readonly=True,
        copy=False,
        default='New',
        tracking=True,
    )

    lc_amount = fields.Monetary(
        string='LC Amount',
        currency_field='currency_id',
        required=True,
        tracking=True,
    )

    @api.model
    def create(self, vals):
        """Override create to generate sequence number."""
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code(
                'sd.lc.master'
            ) or 'New'
        return super().create(vals)

    def action_confirm(self):
        """Confirm LC and send for bank processing."""
        self.ensure_one()
        if not self.lc_amount:
            raise ValidationError(_("LC Amount is required."))
        self.write({'state': 'confirmed'})
        return True
```

#### 10.2.2 XML Standards

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!--
        View: LC Master Form View
        Model: sd.lc.master
        Purpose: Main form for LC data entry and viewing
    -->
    <record id="view_lc_master_form" model="ir.ui.view">
        <field name="name">sd.lc.master.form</field>
        <field name="model">sd.lc.master</field>
        <field name="arch" type="xml">
            <form string="Letter of Credit">
                <header>
                    <button name="action_confirm"
                            string="Confirm"
                            type="object"
                            class="btn-primary"
                            invisible="state != 'draft'"/>
                    <field name="state" widget="statusbar"/>
                </header>
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="name"/>
                        </h1>
                    </div>
                    <group>
                        <group string="LC Information">
                            <field name="lc_amount"/>
                            <field name="currency_id"/>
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
</odoo>
```

### 10.3 Testing Standards

#### 10.3.1 Test Categories

| Category | Coverage | Responsibility |
|----------|----------|----------------|
| Unit Tests | All model methods | Developer |
| Integration Tests | Workflow sequences | Lead Developer |
| UI Tests | Critical user flows | Dev 3 |
| Performance Tests | Response times | Lead Developer |
| Security Tests | Access controls | Lead Developer |
| UAT | Business scenarios | Client + QA |

#### 10.3.2 Test File Structure

```python
# tests/test_lc_management.py

from odoo.tests import TransactionCase, tagged
from odoo.exceptions import ValidationError


@tagged('post_install', '-at_install')
class TestLcManagement(TransactionCase):
    """Test cases for LC Management module."""

    @classmethod
    def setUpClass(cls):
        """Set up test data."""
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Supplier',
            'supplier_rank': 1,
        })
        cls.currency = cls.env.ref('base.USD')

    def test_lc_creation(self):
        """Test LC creation with valid data."""
        lc = self.env['sd.lc.master'].create({
            'partner_id': self.partner.id,
            'lc_amount': 10000.00,
            'currency_id': self.currency.id,
        })
        self.assertEqual(lc.state, 'draft')
        self.assertNotEqual(lc.name, 'New')

    def test_lc_confirm_without_amount(self):
        """Test LC confirmation fails without amount."""
        lc = self.env['sd.lc.master'].create({
            'partner_id': self.partner.id,
            'currency_id': self.currency.id,
        })
        with self.assertRaises(ValidationError):
            lc.action_confirm()

    def test_lc_workflow(self):
        """Test complete LC workflow."""
        lc = self.env['sd.lc.master'].create({
            'partner_id': self.partner.id,
            'lc_amount': 10000.00,
            'currency_id': self.currency.id,
        })

        # Confirm LC
        lc.action_confirm()
        self.assertEqual(lc.state, 'confirmed')

        # Process LC
        lc.action_process()
        self.assertEqual(lc.state, 'processed')
```

### 10.4 Code Review Checklist

- [ ] Code follows PEP 8 style guidelines
- [ ] All methods have docstrings
- [ ] No hardcoded values (use system parameters)
- [ ] Proper error handling with user-friendly messages
- [ ] Security: Access rights properly configured
- [ ] Performance: No N+1 query issues
- [ ] Tests: Unit tests cover new functionality
- [ ] Translations: All strings marked for translation
- [ ] Dependencies: __manifest__.py updated if needed
- [ ] Documentation: README updated if applicable

---

## 11. Communication Plan

### 11.1 Meeting Schedule

| Meeting | Frequency | Participants | Duration | Purpose |
|---------|-----------|--------------|----------|---------|
| Daily Standup | Daily | Dev Team | 15 min | Progress, blockers |
| Sprint Planning | Bi-weekly | Dev Team, PM | 2 hours | Sprint planning |
| Sprint Review | Bi-weekly | All + Client | 1 hour | Demo, feedback |
| Sprint Retro | Bi-weekly | Dev Team, PM | 1 hour | Process improvement |
| Steering | Monthly | Steering Committee | 1 hour | Strategy, decisions |
| Technical Review | Weekly | Dev Team | 1 hour | Architecture, code review |

### 11.2 Communication Channels

| Channel | Purpose | Response Time |
|---------|---------|---------------|
| GitHub Issues | Bug reports, feature requests | 24 hours |
| GitHub PRs | Code review | 24 hours |
| Slack/Teams | Daily communication | 2 hours |
| Email | Formal communication | 24 hours |
| Phone | Urgent matters | Immediate |
| Video Call | Meetings, discussions | Scheduled |

### 11.3 Status Reporting

#### 11.3.1 Daily Status (Standup)

```
Format:
1. What I did yesterday
2. What I'm doing today
3. Any blockers

Example:
"Yesterday: Completed LC amendment model and migration.
Today: Working on LC amendment form view and workflow.
Blockers: Need clarification on amendment approval levels."
```

#### 11.3.2 Weekly Status Report

```markdown
# Weekly Status Report - Week [X]

## Summary
- Sprint: [Sprint Number]
- Period: [Date Range]
- Status: [On Track / At Risk / Behind]

## Completed This Week
- [x] Task 1 description
- [x] Task 2 description

## In Progress
- [ ] Task 3 description (50% complete)
- [ ] Task 4 description (30% complete)

## Planned Next Week
- [ ] Task 5 description
- [ ] Task 6 description

## Blockers/Issues
1. Issue description - Action required

## Risks
1. Risk description - Mitigation plan

## Metrics
- Velocity: [X] story points
- Bug count: [X] open / [X] resolved
```

### 11.4 Documentation Repository

| Document Type | Location | Owner |
|---------------|----------|-------|
| Requirements | GitHub Wiki | PM |
| Technical Specs | GitHub Wiki | Lead Dev |
| API Documentation | GitHub Wiki / Swagger | Dev 3 |
| User Guides | Google Docs | PM |
| Meeting Notes | Google Docs | PM |
| Code Documentation | Inline + README | Developers |

---

## 12. Developer Notes & Guidelines

### 12.1 Critical Development Notes

#### 12.1.1 Odoo 19 Specific Considerations

```python
# NOTE: Odoo 19 Changes from Previous Versions

# 1. OWL 2.x is mandatory for all frontend components
# 2. attrs is deprecated - use invisible/readonly/required attributes directly
# 3. Use the new form view header buttons syntax
# 4. Chatter is now under sheet, not inside it

# DEPRECATED (Odoo 17 and earlier):
<field name="state" attrs="{'invisible': [('field', '=', 'value')]}"/>

# CORRECT (Odoo 19):
<field name="state" invisible="field == 'value'"/>

# 5. Context changes - use env.context not self._context
# 6. New action return format for wizards
```

#### 12.1.2 Bangladesh-Specific Notes

```python
# CRITICAL: Bangladesh Tax Compliance Notes

# 1. VAT is 15% standard rate - NEVER hardcode, use system parameter
VAT_RATE = self.env['ir.config_parameter'].sudo().get_param(
    'sd_vat.standard_rate', default='0.15'
)

# 2. AIT rates depend on TIN availability
# With TIN: 5% (goods), 7.5% (services)
# Without TIN: 7.5% (goods), 10% (services)

# 3. Mushak 6.3 is mandatory for ALL sales invoices
# Must be generated and printed with specific format

# 4. Fiscal year in Bangladesh: July 1 - June 30
# Configure in accounting settings

# 5. Currency: BDT (Bangladesh Taka)
# Exchange rates for imports must be from Bangladesh Bank
```

#### 12.1.3 LC Management Notes

```python
# CRITICAL: LC Management Development Notes

# 1. LC workflow states:
# draft -> applied -> opened -> shipped -> received -> closed

# 2. LC amendments require bank fees and approval
# Track all amendments with history

# 3. LC expiry must trigger alerts 30, 15, 7 days before

# 4. LC margin typically 10-30% - make configurable

# 5. LC documents required:
# - Bill of Lading
# - Commercial Invoice
# - Packing List
# - Certificate of Origin
# - Insurance Certificate

# 6. Bank charges to track:
# - LC opening commission
# - Amendment fees
# - Document handling
# - SWIFT charges
```

### 12.2 Common Pitfalls to Avoid

| Pitfall | Correct Approach |
|---------|------------------|
| Hardcoding values | Use ir.config_parameter |
| N+1 queries | Use prefetch, mapped, filtered |
| Missing sudo() | Always evaluate security implications |
| Ignoring translations | Mark all strings with _() |
| Skipping tests | Write tests before or during development |
| Not using ORM | Prefer ORM methods over raw SQL |
| Large commits | Keep commits small and focused |
| No code review | All code must be reviewed |

### 12.3 Performance Best Practices

```python
# PERFORMANCE BEST PRACTICES

# 1. Avoid N+1 Queries - Use prefetch
# BAD:
for record in records:
    partner_name = record.partner_id.name  # N queries

# GOOD:
records.mapped('partner_id')  # Prefetch
for record in records:
    partner_name = record.partner_id.name  # Cached

# 2. Use search_count instead of len(search())
# BAD:
count = len(self.env['model'].search([('field', '=', value)]))

# GOOD:
count = self.env['model'].search_count([('field', '=', value)])

# 3. Use read() for specific fields
# BAD:
records = self.search([]).mapped('name')

# GOOD:
data = self.search_read([], ['name'])

# 4. Batch operations
# BAD:
for line in lines:
    line.write({'field': value})

# GOOD:
lines.write({'field': value})

# 5. Use filtered_domain instead of filtered for simple conditions
# BAD:
records.filtered(lambda r: r.state == 'draft')

# GOOD:
records.filtered_domain([('state', '=', 'draft')])
```

### 12.4 Security Guidelines

```python
# SECURITY GUIDELINES

# 1. Always check record rules
# Models should inherit from appropriate security groups

# 2. Use sudo() carefully
# BAD:
records = self.env['model'].sudo().search([])

# GOOD:
records = self.env['model'].sudo().search([])  # Only when necessary
# Document WHY sudo() is needed

# 3. Validate user input
# BAD:
domain = [('field', '=', user_input)]

# GOOD:
if not isinstance(user_input, str) or len(user_input) > 100:
    raise ValidationError(_("Invalid input"))
domain = [('field', '=', user_input)]

# 4. Prevent SQL injection
# BAD:
self.env.cr.execute(f"SELECT * FROM table WHERE field = '{value}'")

# GOOD:
self.env.cr.execute("SELECT * FROM table WHERE field = %s", [value])

# 5. Protect sensitive data
# Use fields.Char with password widget for sensitive fields
# Never log sensitive information
```

### 12.5 Debugging Tips

```python
# DEBUGGING TIPS

# 1. Enable developer mode in Odoo
# Settings > Activate Developer Mode

# 2. Use logging
import logging
_logger = logging.getLogger(__name__)

_logger.debug("Debug message: %s", variable)
_logger.info("Info message")
_logger.warning("Warning message")
_logger.error("Error message")

# 3. Use debugger
import pdb; pdb.set_trace()  # Python debugger
# Or use --dev=pdb flag when starting Odoo

# 4. Check SQL queries
import logging
logging.getLogger('odoo.sql_db').setLevel(logging.DEBUG)

# 5. Profile code
from odoo.tools.profiler import profile
@profile
def slow_method(self):
    pass

# 6. Check record rules issues
# Add --log-level=debug to see access denied details
```

---

## 13. Code Standards & Conventions

### 13.1 Module Structure

```
sd_module_name/
├── __init__.py
├── __manifest__.py
├── controllers/
│   ├── __init__.py
│   └── main.py
├── data/
│   ├── module_data.xml
│   └── module_demo.xml
├── models/
│   ├── __init__.py
│   ├── model_one.py
│   └── model_two.py
├── report/
│   ├── __init__.py
│   ├── report_template.xml
│   └── report_parser.py
├── security/
│   ├── ir.model.access.csv
│   └── security_rules.xml
├── static/
│   ├── description/
│   │   ├── icon.png
│   │   └── index.html
│   └── src/
│       ├── js/
│       ├── scss/
│       └── xml/
├── views/
│   ├── model_one_views.xml
│   └── menu_views.xml
├── wizard/
│   ├── __init__.py
│   ├── wizard_model.py
│   └── wizard_views.xml
├── tests/
│   ├── __init__.py
│   └── test_module.py
├── README.md
└── doc/
    └── index.rst
```

### 13.2 Manifest File Template

```python
# __manifest__.py
{
    'name': 'SD Module Name',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Category',
    'summary': 'Brief description of module functionality',
    'description': """
        Smart Distribution - Module Name
        =================================

        Detailed description of the module functionality.

        Features:
        ---------
        * Feature 1
        * Feature 2

        Configuration:
        --------------
        * Configuration step 1
        * Configuration step 2
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'sd_core',
    ],
    'data': [
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'data/module_data.xml',
        'views/model_views.xml',
        'views/menu_views.xml',
        'report/report_templates.xml',
    ],
    'demo': [
        'data/module_demo.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sd_module_name/static/src/js/**/*',
            'sd_module_name/static/src/scss/**/*',
            'sd_module_name/static/src/xml/**/*',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
```

### 13.3 Model Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Module name | sd_module_name | sd_lc_management |
| Model name | sd.module.model | sd.lc.master |
| Field name | snake_case | lc_amount |
| Method name | snake_case | action_confirm |
| Class name | PascalCase | LcMaster |
| Constant | UPPER_CASE | DEFAULT_LC_MARGIN |
| XML ID | module_name.element_type_name | sd_lc_management.view_lc_master_form |

### 13.4 Field Naming Standards

```python
# Field Naming Standards

# IDs
partner_id = fields.Many2one('res.partner', string='Partner')
order_ids = fields.One2many('sale.order', 'parent_id', string='Orders')

# Amounts
lc_amount = fields.Monetary(string='LC Amount')
total_amount = fields.Monetary(string='Total Amount')

# Dates
create_date = fields.Datetime(string='Created On')
lc_date = fields.Date(string='LC Date')
expiry_date = fields.Date(string='Expiry Date')

# Status/State
state = fields.Selection([...], string='Status')
is_active = fields.Boolean(string='Active')
is_approved = fields.Boolean(string='Approved')

# Computed
amount_total = fields.Monetary(compute='_compute_amount_total')
display_name = fields.Char(compute='_compute_display_name')

# Related
partner_name = fields.Char(related='partner_id.name')
```

---

## 14. Testing Strategy

### 14.1 Testing Pyramid

```
                    ┌───────────┐
                    │    UAT    │  (10%)
                    │  Manual   │
                    └─────┬─────┘
                          │
                ┌─────────┴─────────┐
                │   Integration     │  (20%)
                │      Tests        │
                └─────────┬─────────┘
                          │
        ┌─────────────────┴─────────────────┐
        │           Unit Tests              │  (70%)
        │     (Automated, Fast, Isolated)   │
        └───────────────────────────────────┘
```

### 14.2 Test Coverage Requirements

| Module | Min Coverage | Critical Areas |
|--------|--------------|----------------|
| sd_core | 90% | Base utilities, mixins |
| sd_lc_management | 85% | LC workflow, calculations |
| sd_landing_cost | 85% | Cost allocation, duties |
| sd_bangladesh_vat_ait | 90% | Tax calculations, Mushak |
| sd_multi_warehouse | 80% | Stock moves, FEFO |
| sd_ecommerce_integration | 75% | API sync |
| sd_mrp_extension | 75% | BOM, production |
| sd_hr_extension | 70% | Employee, attendance |
| sd_reports_dashboard | 70% | Report generation |
| sd_audit_trail | 80% | Logging, tracking |

### 14.3 Testing Commands

```bash
# Run all tests
python odoo-bin -c odoo.conf -d test_db --test-enable --stop-after-init

# Run specific module tests
python odoo-bin -c odoo.conf -d test_db --test-enable --stop-after-init -i sd_lc_management

# Run with coverage
coverage run odoo-bin -c odoo.conf -d test_db --test-enable --stop-after-init
coverage report --include="custom_addons/*"
coverage html

# Run tagged tests
python odoo-bin -c odoo.conf -d test_db --test-enable --test-tags=sd_lc_management
```

### 14.4 UAT Test Scenarios

| Module | Scenario | Steps | Expected Result |
|--------|----------|-------|-----------------|
| LC | Create LC | 1. New LC 2. Add items 3. Submit | LC created with sequence |
| LC | Amend LC | 1. Open LC 2. Request amendment 3. Approve | Amendment recorded |
| Credit | Check limit | 1. New SO 2. Exceed limit 3. Submit | Block with warning |
| VAT | Generate Mushak | 1. Create invoice 2. Validate 3. Print | Mushak 6.3 generated |
| Inventory | FEFO pick | 1. Create DO 2. Reserve 3. Validate | Oldest batch picked |

---

## 15. Documentation Requirements

### 15.1 Documentation Types

| Type | Audience | Location | Owner |
|------|----------|----------|-------|
| Technical Specs | Developers | GitHub Wiki | Lead Dev |
| API Documentation | Integrators | Swagger/Wiki | Dev 3 |
| User Manual | End Users | PDF/Google Docs | PM |
| Admin Guide | IT Admin | PDF/Google Docs | Lead Dev |
| Training Materials | All Users | PowerPoint/Videos | PM |
| Code Comments | Developers | Inline | All Devs |
| README | Developers | Module root | Module Owner |

### 15.2 Code Documentation Standards

```python
class LcMaster(models.Model):
    """
    Letter of Credit Master Record.

    This model manages the complete lifecycle of a Letter of Credit,
    from initial application through opening, shipment tracking,
    and final closure.

    Workflow States:
        draft: Initial state, LC details being entered
        applied: LC application submitted to bank
        opened: LC opened by bank
        shipped: Goods shipped by supplier
        received: Goods received at port
        closed: LC closed after all payments
        cancelled: LC cancelled

    Key Fields:
        name: Unique LC reference number
        lc_amount: Total LC value in LC currency
        partner_id: Supplier/Beneficiary
        bank_id: Issuing bank

    Business Rules:
        - LC can only be amended in 'opened' state
        - LC amount changes require bank approval
        - Expiry date must be after shipment date

    Example:
        >>> lc = env['sd.lc.master'].create({
        ...     'partner_id': supplier.id,
        ...     'lc_amount': 10000.00,
        ...     'currency_id': usd.id,
        ... })
        >>> lc.action_apply()
        >>> lc.state
        'applied'

    See Also:
        sd.lc.amendment: LC amendment records
        sd.lc.shipment: Shipment tracking
    """
    _name = 'sd.lc.master'
    _description = 'Letter of Credit Master'
```

### 15.3 README Template

```markdown
# SD Module Name

## Overview
Brief description of the module purpose.

## Features
- Feature 1
- Feature 2

## Dependencies
- sd_core
- account
- stock

## Installation
1. Copy module to addons path
2. Update app list
3. Install module

## Configuration
1. Go to Settings > ...
2. Configure parameter X
3. Set up Y

## Usage
### Creating a Record
1. Navigate to Menu > ...
2. Click Create
3. Fill in fields

### Workflow
Describe the workflow here.

## Technical Details
### Models
- `sd.model.name`: Description

### Reports
- `report.module.name`: Description

## Changelog
### 19.0.1.0.0
- Initial release

## Contributors
- Developer Name
```

---

## 16. Deployment Strategy

### 16.1 Environment Progression

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      DEPLOYMENT PIPELINE                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │   DEV    │───▶│   TEST   │───▶│  STAGING │───▶│   PROD   │              │
│  │          │    │          │    │          │    │          │              │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│       │               │               │               │                     │
│       ▼               ▼               ▼               ▼                     │
│   Developer       Automated        UAT with       Production              │
│   Testing         Tests           Real Data      Deployment               │
│                                                                              │
│  Trigger:        Trigger:        Trigger:        Trigger:                  │
│  Commit          PR Merge        Sprint End      Release                   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 16.2 Deployment Checklist

#### 16.2.1 Pre-Deployment

- [ ] All tests passing
- [ ] Code review completed
- [ ] Documentation updated
- [ ] Migration scripts tested
- [ ] Backup taken
- [ ] Rollback plan ready
- [ ] Client notified

#### 16.2.2 Deployment Steps

```bash
# 1. Create backup
pg_dump -h localhost -U odoo sd_production > backup_$(date +%Y%m%d).sql

# 2. Pull latest code
cd /opt/odoo/custom_addons
git pull origin main

# 3. Stop Odoo service
sudo systemctl stop odoo

# 4. Update modules
python3 odoo-bin -c /etc/odoo/odoo.conf -d sd_production -u all --stop-after-init

# 5. Start Odoo service
sudo systemctl start odoo

# 6. Verify deployment
curl -I http://localhost:8069/web/login
```

#### 16.2.3 Post-Deployment

- [ ] Smoke tests passed
- [ ] Key workflows verified
- [ ] Performance checked
- [ ] Users notified
- [ ] Documentation updated

### 16.3 Rollback Procedure

```bash
# If deployment fails:

# 1. Stop Odoo
sudo systemctl stop odoo

# 2. Restore database
psql -h localhost -U odoo -d sd_production < backup_YYYYMMDD.sql

# 3. Revert code
cd /opt/odoo/custom_addons
git checkout previous_release_tag

# 4. Start Odoo
sudo systemctl start odoo

# 5. Verify rollback
curl -I http://localhost:8069/web/login
```

---

## 17. Critical Success Factors

### 17.1 Key Success Criteria

| Factor | Measurement | Target |
|--------|-------------|--------|
| On-time delivery | Phase completion dates | 100% phases on time |
| Budget adherence | Actual vs planned cost | Within 10% |
| Quality | Bug density, test coverage | < 1 bug/KLOC, > 80% coverage |
| User adoption | Active users after go-live | > 90% |
| Performance | Response time, uptime | < 3s, 99.5% |
| Compliance | Audit findings | Zero critical findings |

### 17.2 Critical Path Activities

1. **sd_core Development** - Foundation for all modules
2. **Bangladesh COA Setup** - Required for all financial transactions
3. **Security Configuration** - Required before user testing
4. **LC Management Module** - Largest custom module
5. **VAT/AIT Compliance** - Regulatory requirement
6. **Data Migration** - Critical for go-live
7. **UAT Completion** - Sign-off for go-live

### 17.3 Go-Live Readiness Criteria

| Category | Criteria | Sign-off |
|----------|----------|----------|
| Technical | All modules deployed | Lead Dev |
| Data | Master data migrated | Dev 2 |
| Security | Access controls tested | Lead Dev |
| Integration | All APIs functional | Dev 3 |
| Performance | Load tests passed | Lead Dev |
| Training | All users trained | PM |
| Documentation | User guides available | PM |
| Support | Support team ready | PM |
| Backup | Backup procedures tested | Dev 2 |
| Client | Business sign-off | Client |

---

## 18. Appendices

### Appendix A: Reference Documents

| Document | Location | Purpose |
|----------|----------|---------|
| RFP | project_implementation_document/ | Requirements |
| BRD | project_implementation_document/ | Business requirements |
| URD | project_implementation_document/ | User requirements |
| Tech Stack | project_implementation_document/ | Technical specifications |
| Phase 0-3 Docs | project_implementation_document/Phase_X/ | Implementation guides |
| Module Specs | project_implementation_document/Phase_2/ | Module specifications |

### Appendix B: Glossary

| Term | Definition |
|------|------------|
| AIT | Advance Income Tax |
| BIN | Business Identification Number |
| COA | Chart of Accounts |
| FEFO | First Expiry First Out |
| GRN | Goods Receipt Note |
| LC | Letter of Credit |
| Mushak | VAT form (Bangladesh) |
| NBR | National Board of Revenue |
| ORM | Object-Relational Mapping |
| OWL | Odoo Web Library |
| TIN | Tax Identification Number |
| UAT | User Acceptance Testing |
| VAT | Value Added Tax |

### Appendix C: Contact Information

| Role | Name | Email | Phone |
|------|------|-------|-------|
| Client Project Sponsor | TBD | sponsor@smartdistribution.com | +880-XXX |
| Client Finance Lead | TBD | finance@smartdistribution.com | +880-XXX |
| Unisoft PM | TBD | pm@unisoft-bd.com | +880-XXX |
| Lead Developer | TBD | lead@unisoft-bd.com | +880-XXX |
| Developer 2 | TBD | dev2@unisoft-bd.com | +880-XXX |
| Developer 3 | TBD | dev3@unisoft-bd.com | +880-XXX |

### Appendix D: Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-05 | Unisoft | Initial release |
| 2.0 | 2026-03-01 | Unisoft | Revised for 3-tier module strategy: Odoo 19 CE Core + 46 OCA + 8 Marketplace + 5 Custom. Removed sd_credit_control, sd_approval_workflow, sd_expiry_alert (replaced by OCA/native modules). |

---

## Document Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Client Project Sponsor | | | |
| Unisoft Project Director | | | |
| Lead Developer | | | |

---

*This document is the property of Unisoft Systems Ltd and Smart Distribution (Pvt.) Ltd. Unauthorized distribution is prohibited.*

**END OF DOCUMENT**
