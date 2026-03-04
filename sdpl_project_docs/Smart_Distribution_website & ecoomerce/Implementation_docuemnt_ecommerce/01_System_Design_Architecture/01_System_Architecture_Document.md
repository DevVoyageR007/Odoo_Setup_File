# System Architecture Document (SAD)

## Smart Distribution E-Commerce Website & Multi-Channel Integration Project

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Status:** Draft for Review  
**Project Code:** SD-ECOM-2026  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Introduction](#2-introduction)
3. [Architectural Goals and Constraints](#3-architectural-goals-and-constraints)
4. [Use-Case View](#4-use-case-view)
5. [Logical View](#5-logical-view)
6. [Process View](#6-process-view)
7. [Deployment View](#7-deployment-view)
8. [Implementation View](#8-implementation-view)
9. [Data View](#9-data-view)
10. [Size and Performance](#10-size-and-performance)
11. [Quality](#11-quality)
12. [Appendices](#12-appendices)

---

## 1. Executive Summary

### 1.1 Project Overview

This System Architecture Document defines the comprehensive architectural blueprint for the Smart Distribution E-Commerce Website and Multi-Channel Integration Project. The system implements a modern, headless e-commerce architecture built on Odoo 19 Community Edition with a Next.js frontend, designed specifically for the Bangladesh market.

### 1.2 Business Context

| Aspect | Description |
|--------|-------------|
| **Company** | Smart Distribution (Pvt.) Ltd. |
| **Industry** | FMCG - Import, Distribution & Manufacturing |
| **Current Revenue** | BDT 200M annually (10% from e-commerce) |
| **Target Revenue** | BDT 240M (20% from e-commerce within 12 months) |
| **Product Portfolio** | 190+ SKUs across 6 categories |
| **Channels** | D2C Website, Rokomari, Foodpanda, Othoba, Chaldal |

### 1.3 Architecture Highlights

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      SYSTEM ARCHITECTURE OVERVIEW                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────────┐         REST API          ┌────────────────────┐  │
│  │   Next.js 14+    │◄─────────────────────────►│   Odoo 19 CE       │  │
│  │   (Frontend)     │    JSON-RPC / REST        │   (Backend)        │  │
│  │                  │                           │                    │  │
│  │  • PWA Support   │                           │  • Sales Mgmt      │  │
│  │  • SSR/SSG       │                           │  • Inventory       │  │
│  │  • <3s Load      │                           │  • Accounting      │  │
│  └──────────────────┘                           │  • Custom Modules  │  │
│           │                                     └─────────┬──────────┘  │
│           │                                               │             │
│           ▼                                               ▼             │
│  ┌──────────────────┐                           ┌────────────────────┐  │
│  │  Redis Cache     │                           │  PostgreSQL 15     │  │
│  │  (Session/CQRS)  │                           │  (Primary DB)      │  │
│  └──────────────────┘                           └────────────────────┘  │
│                                                                          │
│  EXTERNAL INTEGRATIONS:                                                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │ Foodpanda│ │ Rokomari │ │  Othoba  │ │  Chaldal │ │  bKash   │       │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                                  │
│  │  Nagad   │ │SSLCommerz│ │  Pathao  │                                  │
│  └──────────┘ └──────────┘ └──────────┘                                  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 1.4 Key Architectural Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Frontend Framework | Next.js 14+ | Superior SEO, mobile performance, PWA support |
| Backend Platform | Odoo 19 CE | Zero license cost, unified ERP+e-commerce |
| Architecture Pattern | Headless (Decoupled) | Flexibility, performance, scalability |
| Database | PostgreSQL 15 | ACID compliance, Odoo native support |
| Caching Layer | Redis 7.x | Session management, inventory cache, message queue |
| Async Processing | Celery + Redis | Reliable task queue for integrations |

---

## 2. Introduction

### 2.1 Purpose

This document provides a comprehensive architectural overview of the Smart Distribution E-Commerce system, using multiple architectural views to depict different aspects of the system. It serves as the primary reference for development, deployment, and maintenance.

### 2.2 Scope

The architecture covers:
- Direct-to-Consumer (D2C) E-Commerce Website
- Multi-Channel Marketplace Integration (4 platforms)
- Payment Gateway Integration (3 providers)
- Delivery Partner Integration (2 couriers)
- Real-Time Inventory Synchronization
- Order Management System
- Customer Relationship Management

### 2.3 Definitions and Acronyms

| Term | Definition |
|------|------------|
| SAD | System Architecture Document |
| D2C | Direct-to-Consumer |
| ERP | Enterprise Resource Planning |
| PWA | Progressive Web App |
| SSR | Server-Side Rendering |
| SSG | Static Site Generation |
| API | Application Programming Interface |
| SKU | Stock Keeping Unit |
| COD | Cash on Delivery |
| FEFO | First-Expiry-First-Out |

### 2.4 References

1. Smart Distribution E-Commerce RFP 2026
2. Smart Distribution E-Commerce BRD 2026
3. Technology Stack Document 2026
4. Odoo 19 CE Documentation
5. Next.js 14 Documentation

---

## 3. Architectural Goals and Constraints

### 3.1 Business Goals

| Goal ID | Goal Description | Priority |
|---------|-----------------|----------|
| BG-001 | Increase e-commerce revenue from 10% to 20% | Critical |
| BG-002 | Reduce order cancellation from 15% to <3% | Critical |
| BG-003 | Achieve 99%+ inventory accuracy across channels | Critical |
| BG-004 | Support 3,000 orders/month (6x growth) | High |
| BG-005 | Mobile-first experience for 80% mobile traffic | Critical |

### 3.2 Technical Goals

| Goal ID | Goal Description | Target |
|---------|-----------------|--------|
| TG-001 | Page load time <3 seconds (mobile) | <3s |
| TG-002 | API response time <2 seconds | <2s |
| TG-003 | System uptime 99.5% | 99.5% |
| TG-004 | Inventory sync every 5-15 minutes | 5-15 min |
| TG-005 | Concurrent user support | 100+ users |

### 3.3 Constraints

| Constraint ID | Constraint | Impact |
|---------------|------------|--------|
| C-001 | Budget: BDT 1.5M - 2.5M | Limits infrastructure choices |
| C-002 | Timeline: 20 weeks | Requires parallel development |
| C-003 | Platform: Must use Odoo 19 CE | Dictates technology stack |
| C-004 | Bangladesh market focus | Requires mobile-first, Bangla support |
| C-005 | Integration with existing ERP | Data model compatibility required |

### 3.4 Architectural Drivers

```
┌────────────────────────────────────────────────────────────────┐
│                  ARCHITECTURAL DRIVERS                          │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐         │
│  │   MOBILE    │    │   REAL-TIME │    │   SCALE     │         │
│  │   FIRST     │    │   SYNC      │    │   READY     │         │
│  │             │    │             │    │             │         │
│  │ • 80% mobile│    │ • 5-15 min  │    │ • 100 to    │         │
│  │ • <3s load  │    │   sync      │    │   500 users │         │
│  │ • PWA ready │    │ • Webhook   │    │ • 3K orders │         │
│  └─────────────┘    └─────────────┘    └─────────────┘         │
│                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐         │
│  │ MULTI-      │    │   SECURITY  │    │   ZERO      │         │
│  │ CHANNEL     │    │             │    │   COST      │         │
│  │             │    │ • PCI DSS   │    │             │         │
│  │ • 4+ platforms    │ • TLS 1.3   │    │ • AGPL-3.0  │         │
│  │ • Unified view    │ • AES-256   │    │ • Open source      │
│  └─────────────┘    └─────────────┘    └─────────────┘         │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

---

## 4. Use-Case View

### 4.1 Primary Use Cases

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         USE CASE DIAGRAM                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│    ┌──────────┐                                                          │
│    │ Customer │                                                          │
│    └────┬─────┘                                                          │
│         │                                                                │
│         ├──► Browse Products ──► Search & Filter ──► View Details       │
│         │                                                                │
│         ├──► Add to Cart ──► Checkout ──► Payment ──► Order Confirm     │
│         │                                                                │
│         ├──► Track Order ──► View History ──► Reorder                   │
│         │                                                                │
│         └──► Write Review ──► Contact Support                           │
│                                                                          │
│    ┌──────────────┐                                                      │
│    │ E-Commerce   │                                                      │
│    │ Manager      │                                                      │
│    └──────┬───────┘                                                      │
│           │                                                              │
│           ├──► Configure Channels ──► Set Sync Frequency                │
│           │                                                              │
│           ├──► Manage Products ──► Map SKUs ──► Set Pricing             │
│           │                                                              │
│           ├──► Monitor Orders ──► Process Exceptions                    │
│           │                                                              │
│           └──► View Analytics ──► Generate Reports                      │
│                                                                          │
│    ┌──────────────┐                                                      │
│    │ System       │                                                      │
│    │ (Automated)  │                                                      │
│    └──────┬───────┘                                                      │
│           │                                                              │
│           ├──► Import Orders (15-min cron)                              │
│           │                                                              │
│           ├──► Sync Inventory (Event-driven)                            │
│           │                                                              │
│           ├──► Process Payments (Webhook)                               │
│           │                                                              │
│           └──► Send Notifications (SMS/Email)                           │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Use Case Specifications

#### UC-001: Place Order (D2C Website)

| Attribute | Description |
|-----------|-------------|
| **Actor** | Customer |
| **Precondition** | Customer has selected products in cart |
| **Postcondition** | Order created, payment initiated (if online) |
| **Main Flow** | 1. Enter delivery address<br>2. Select delivery zone<br>3. Choose payment method<br>4. Confirm order<br>5. Redirect to payment (if applicable) |
| **Extensions** | E1: Payment failed → Retry or COD<br>E2: Stock unavailable → Remove item |

#### UC-002: Import Marketplace Order

| Attribute | Description |
|-----------|-------------|
| **Actor** | System (Automated) |
| **Trigger** | Scheduled poll (15 min) or Webhook |
| **Precondition** | Marketplace API configured and active |
| **Postcondition** | Order imported as Odoo Sale Order |
| **Main Flow** | 1. Fetch new orders from API<br>2. Check for duplicates<br>3. Match/create customer<br>4. Validate stock<br>5. Create sale order<br>6. Send confirmation SMS |
| **Extensions** | E1: Duplicate detected → Skip<br>E2: Stock unavailable → Flag for review |

---

## 5. Logical View

### 5.1 Layered Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    LAYERED ARCHITECTURE                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                      PRESENTATION LAYER                            │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                │  │
│  │  │   D2C Web   │  │  Admin      │  │  Mobile     │                │  │
│  │  │   (Next.js) │  │  Portal     │  │  PWA        │                │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                              ▲                                           │
│                              │ REST API / GraphQL                        │
│                              ▼                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                    APPLICATION LAYER                               │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                │  │
│  │  │  Product    │  │  Order      │  │  Customer   │                │  │
│  │  │  Service    │  │  Service    │  │  Service    │                │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                │  │
│  │  │  Inventory  │  │  Payment    │  │  Notification│               │  │
│  │  │  Service    │  │  Service    │  │  Service     │               │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                              ▲                                           │
│                              │ Internal API / Events                     │
│                              ▼                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                     INTEGRATION LAYER                              │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                │  │
│  │  │ Marketplace │  │  Payment    │  │  Courier    │                │  │
│  │  │ Connectors  │  │  Gateways   │  │  APIs       │                │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                │  │
│  │  ┌─────────────┐  ┌─────────────┐                                  │  │
│  │  │   SMS/Email │  │  Webhook    │                                  │  │
│  │  │   Services  │  │  Handlers   │                                  │  │
│  │  └─────────────┘  └─────────────┘                                  │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                              ▲                                           │
│                              │ ORM / Database Driver                     │
│                              ▼                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                       DATA LAYER                                   │  │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐    │  │
│  │  │  PostgreSQL 15  │  │  Redis 7.x      │  │  File Storage   │    │  │
│  │  │  (Primary DB)   │  │  (Cache/Queue)  │  │  (Images/Docs)  │    │  │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘    │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Core Domain Models

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     CORE DOMAIN MODELS                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌───────────────┐         ┌───────────────┐         ┌───────────────┐  │
│  │    Product    │◄───────►│   Category    │         │    Brand      │  │
│  │───────────────│         │───────────────│         │───────────────│  │
│  │ id: PK        │         │ id: PK        │         │ id: PK        │  │
│  │ name          │         │ name          │         │ name          │  │
│  │ sku           │         │ parent_id: FK │         │ logo          │  │
│  │ price         │         │ level         │         │ description   │  │
│  │ stock_qty     │         │ image         │         └───────────────┘  │
│  │ images[]      │         │ sequence      │                            │
│  └───────┬───────┘         └───────────────┘                            │
│          │                                                               │
│          │ has_many                                                       │
│          ▼                                                               │
│  ┌───────────────┐         ┌───────────────┐         ┌───────────────┐  │
│  │  OrderLine    │◄───────►│     Order     │◄───────►│    Customer   │  │
│  │───────────────│         │───────────────│         │───────────────│  │
│  │ id: PK        │         │ id: PK        │         │ id: PK        │  │
│  │ order_id: FK  │         │ customer_id   │         │ name          │  │
│  │ product_id: FK│         │ channel       │         │ phone (UK)    │  │
│  │ quantity      │         │ status        │         │ email         │  │
│  │ price_unit    │         │ total_amount  │         │ addresses[]   │  │
│  └───────────────┘         │ payment_status│         └───────────────┘  │
│                            └───────────────┘                            │
│                                                                          │
│  ┌───────────────┐         ┌───────────────┐         ┌───────────────┐  │
│  │  Marketplace  │◄───────►│ ProdMapping   │◄───────►│  Inventory    │  │
│  │  Config       │         │───────────────│         │  Sync Log     │  │
│  │───────────────│         │ id: PK        │         │───────────────│  │
│  │ id: PK        │         │ product_id: FK│         │ id: PK        │  │
│  │ name          │         │ marketplace_id│         │ product_id: FK│  │
│  │ api_endpoint  │         │ external_id   │         │ old_qty       │  │
│  │ credentials   │         │ price_markup  │         │ new_qty       │  │
│  │ sync_freq     │         │ active        │         │ synced_at     │  │
│  └───────────────┘         └───────────────┘         └───────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 5.3 Module Structure

```
smart_distribution_ecommerce/
├── sd_ecommerce_website/          # D2C Website Module
│   ├── models/
│   │   ├── product_template.py   # Product extensions
│   │   ├── sale_order.py         # Order extensions
│   │   └── res_partner.py        # Customer extensions
│   ├── controllers/
│   │   ├── main.py               # Product catalog API
│   │   ├── checkout.py           # Checkout API
│   │   └── customer.py           # Customer portal API
│   └── views/
│       ├── product_views.xml
│       └── customer_portal.xml
│
├── sd_marketplace_integration/    # Multi-Channel Module
│   ├── models/
│   │   ├── base_connector.py     # Abstract connector
│   │   ├── rokomari_connector.py
│   │   ├── foodpanda_connector.py
│   │   ├── othoba_connector.py
│   │   └── chaldal_connector.py
│   └── controllers/
│       └── webhook.py            # Webhook receivers
│
├── sd_payment_bd/                 # Payment Module
│   ├── models/
│   │   ├── bkash_payment.py
│   │   ├── nagad_payment.py
│   │   └── sslcommerz_payment.py
│   └── controllers/
│       └── payment_webhook.py
│
├── sd_courier_integration/        # Delivery Module
│   ├── models/
│   │   ├── pathao_courier.py
│   │   └── redx_courier.py
│   └── controllers/
│       └── tracking_webhook.py
│
└── sd_inventory_sync/             # Stock Sync Module
    ├── models/
    │   ├── stock_quant.py        # Stock change events
    │   └── sync_manager.py       # Sync orchestration
    └── tasks/
        └── celery_tasks.py       # Async sync tasks
```

---

## 6. Process View

### 6.1 Order Processing Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    ORDER PROCESSING FLOW                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  D2C ORDER FLOW:                                                         │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐          │
│  │ Customer │───►│ Add to   │───►│ Checkout │───►│ Payment  │          │
│  │ Browses  │    │ Cart     │    │ Details  │    │ Gateway  │          │
│  └──────────┘    └──────────┘    └──────────┘    └────┬─────┘          │
│                                                       │                  │
│                              ┌────────────────────────┘                  │
│                              ▼                                           │
│                       ┌──────────────┐                                   │
│                       │  Order       │                                   │
│                       │  Confirmed   │                                   │
│                       └──────┬───────┘                                   │
│                              │                                          │
│                              ▼                                          │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐          │
│  │ Delivered│◄───│ Out for  │◄───│ Packed   │◄───│ Pick List│          │
│  │          │    │ Delivery │    │ & Ready  │    │ Generated│          │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘          │
│                                                                          │
│  MARKETPLACE ORDER FLOW:                                                 │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐          │
│  │ Platform │───►│ Webhook  │───►│ Order    │───►│ Duplicate│          │
│  │ Order    │    │ Received │    │ Parse    │    │ Check    │          │
│  └──────────┘    └──────────┘    └──────────┘    └────┬─────┘          │
│                                                       │                  │
│                              ┌────────────────────────┘                  │
│                              ▼                                           │
│                       ┌──────────────┐                                   │
│                       │  Create      │                                   │
│                       │  Sale Order  │                                   │
│                       └──────────────┘                                   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Inventory Synchronization Process

```
┌─────────────────────────────────────────────────────────────────────────┐
│              INVENTORY SYNCHRONIZATION PROCESS                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  TRIGGER EVENTS:                                                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │ Sale Order  │  │ Delivery    │  │ Purchase    │  │ Manual      │    │
│  │ Confirmed   │  │ Validated   │  │ Received    │  │ Adjustment  │    │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘    │
│         │                │                │                │           │
│         └────────────────┴────────────────┴────────────────┘           │
│                                   │                                     │
│                                   ▼                                     │
│                    ┌─────────────────────────┐                         │
│                    │  Stock Quantity Change  │                         │
│                    │  Event Triggered        │                         │
│                    └───────────┬─────────────┘                         │
│                                │                                       │
│                                ▼                                       │
│                    ┌─────────────────────────┐                         │
│                    │  Calculate Available    │                         │
│                    │  Stock per Channel      │                         │
│                    │                         │                         │
│                    │  Formula:               │                         │
│                    │  On Hand - Reserved -   │                         │
│                    │  Safety Stock - Buffer  │                         │
│                    └───────────┬─────────────┘                         │
│                                │                                       │
│              ┌─────────────────┼─────────────────┐                     │
│              │                 │                 │                     │
│              ▼                 ▼                 ▼                     │
│        ┌──────────┐    ┌──────────┐    ┌──────────┐                   │
│        │ Foodpanda│    │ Rokomari │    │  Othoba  │                   │
│        │ (5 min)  │    │ (15 min) │    │ (15 min) │                   │
│        └──────────┘    └──────────┘    └──────────┘                   │
│                                                                          │
│  SYNC LOGGING:                                                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                     │
│  │ Sync Start  │──►│ API Call    │──►│ Log Result  │                    │
│  │ Timestamp   │  │ (with retry)│  │ (success/   │                     │
│  └─────────────┘  └─────────────┘  │  failure)   │                     │
│                                     └─────────────┘                     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 7. Deployment View

### 7.1 Production Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     PRODUCTION DEPLOYMENT ARCHITECTURE                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                        CLOUDFLARE CDN                              │  │
│  │  • DDoS Protection  • SSL Termination  • Static Asset Caching      │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│                                    ▼                                     │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                      NGINX LOAD BALANCER                           │  │
│  │  • SSL/TLS 1.3  • Rate Limiting  • Reverse Proxy                   │  │
│  │  • WebSocket Support  • Health Checks                              │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│            ┌───────────────────────┼───────────────────────┐            │
│            │                       │                       │            │
│            ▼                       ▼                       ▼            │
│  ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐   │
│  │   Next.js App   │     │   Next.js App   │     │   Next.js App   │   │
│  │   Server 1      │     │   Server 2      │     │   Server N      │   │
│  │  (Port 3000)    │     │  (Port 3000)    │     │  (Port 3000)    │   │
│  └────────┬────────┘     └────────┬────────┘     └────────┬────────┘   │
│           │                       │                       │            │
│           └───────────────────────┼───────────────────────┘            │
│                                   │                                     │
│                                   ▼                                     │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                    ODOO 19 APPLICATION SERVERS                     │  │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐   │  │
│  │  │  Odoo Worker 1  │  │  Odoo Worker 2  │  │  Odoo Worker 3  │   │  │
│  │  │  (Port 8069)    │  │  (Port 8069)    │  │  (Port 8069)    │   │  │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘   │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│                                    ▼                                     │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                         DATA LAYER                                 │  │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐   │  │
│  │  │  PostgreSQL 15  │  │  Redis 7.x      │  │  Celery Workers │   │  │
│  │  │  Master         │  │  • Sessions     │  │  • Async Tasks  │   │  │
│  │  │  (Port 5432)    │  │  • Cache        │  │  • Scheduled    │   │  │
│  │  └────────┬────────┘  │  • Queue        │  │    Jobs         │   │  │
│  │           │           └─────────────────┘  └─────────────────┘   │  │
│  │           │                                                      │  │
│  │           ▼                                                      │  │
│  │  ┌─────────────────┐                                             │  │
│  │  │  PostgreSQL 15  │                                             │  │
│  │  │  Replica (Read) │                                             │  │
│  │  │  (Port 5432)    │                                             │  │
│  │  └─────────────────┘                                             │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 7.2 Server Specifications

| Component | Specification | Quantity | Purpose |
|-----------|--------------|----------|---------|
| **Application Server** | 8 vCPU, 16GB RAM, 100GB SSD | 2 | Next.js + Odoo |
| **Database Server** | 8 vCPU, 32GB RAM, 500GB SSD | 1 (Master) | PostgreSQL |
| **Cache Server** | 4 vCPU, 8GB RAM, 50GB SSD | 1 | Redis + Celery |
| **Load Balancer** | 2 vCPU, 4GB RAM | 1 | Nginx |

### 7.3 Network Configuration

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      NETWORK ARCHITECTURE                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  INTERNET                                                                │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────┐                                                       │
│  │   CloudFlare │  (DDoS, WAF, CDN)                                      │
│  │   104.XX.XX  │                                                       │
│  └──────────────┘                                                       │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  DMZ (Public Subnet: 10.0.1.0/24)                                │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │   │
│  │  │   Nginx LB   │  │  Next.js 01  │  │  Next.js 02  │           │   │
│  │  │  10.0.1.10   │  │  10.0.1.20   │  │  10.0.1.21   │           │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘           │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  Application Tier (Private Subnet: 10.0.2.0/24)                  │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │   │
│  │  │  Odoo 01     │  │  Odoo 02     │  │  Celery      │           │   │
│  │  │  10.0.2.10   │  │  10.0.2.11   │  │  Workers     │           │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘           │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  Data Tier (Private Subnet: 10.0.3.0/24)                         │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │   │
│  │  │  PostgreSQL  │  │  PostgreSQL  │  │  Redis       │           │   │
│  │  │  Master      │  │  Replica     │  │  10.0.3.30   │           │   │
│  │  │  10.0.3.10   │  │  10.0.3.11   │  │              │           │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘           │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 8. Implementation View

### 8.1 Code Organization

```
/project_root
├── frontend/                          # Next.js Application
│   ├── src/
│   │   ├── app/                       # App Router (Next.js 14)
│   │   │   ├── (shop)/                # Shop route group
│   │   │   │   ├── page.tsx           # Homepage
│   │   │   │   ├── products/
│   │   │   │   ├── categories/
│   │   │   │   └── cart/
│   │   │   ├── api/                   # API Routes
│   │   │   └── checkout/
│   │   ├── components/
│   │   │   ├── ui/                    # Shadcn/ui components
│   │   │   ├── product/               # Product components
│   │   │   ├── cart/                  # Cart components
│   │   │   └── checkout/              # Checkout components
│   │   ├── lib/
│   │   │   ├── api/                   # API clients
│   │   │   ├── auth/                  # Next-Auth config
│   │   │   └── utils/                 # Utilities
│   │   └── types/                     # TypeScript types
│   ├── public/                        # Static assets
│   └── next.config.js
│
├── odoo-addons/                       # Odoo Custom Modules
│   ├── sd_ecommerce_base/             # Base module
│   ├── sd_ecommerce_website/          # D2C website
│   ├── sd_marketplace_integration/    # Multi-channel
│   ├── sd_payment_bd/                 # BD payments
│   ├── sd_courier_integration/        # Couriers
│   └── sd_inventory_sync/             # Stock sync
│
├── infrastructure/                    # DevOps
│   ├── docker/
│   ├── kubernetes/
│   ├── terraform/
│   └── ansible/
│
└── docs/                              # Documentation
    ├── architecture/
    ├── api/
    └── deployment/
```

### 8.2 Technology Stack by Layer

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| **Frontend** | Next.js | 14.2+ | React framework |
| | React | 18.3+ | UI library |
| | TypeScript | 5.4+ | Type safety |
| | TailwindCSS | 3.4+ | Styling |
| | Zustand | 4.5+ | State management |
| **Backend** | Odoo CE | 19.0 | ERP platform |
| | Python | 3.11+ | Programming language |
| | Celery | 5.3+ | Task queue |
| **Data** | PostgreSQL | 15.6 | Primary database |
| | Redis | 7.2 | Cache & queue |
| **Infrastructure** | Docker | 24.x | Containerization |
| | Nginx | 1.24+ | Load balancer |
| | Ubuntu | 24.04 LTS | OS |

---

## 9. Data View

### 9.1 Data Storage Strategy

| Data Type | Storage | Rationale |
|-----------|---------|-----------|
| **Transactional Data** | PostgreSQL | ACID compliance, complex queries |
| **Session Data** | Redis | Fast access, TTL support |
| **Product Cache** | Redis | <100ms reads, cache invalidation |
| **Inventory Cache** | Redis | Real-time sync performance |
| **Task Queue** | Redis | Celery message broker |
| **Product Images** | Object Storage | Scalable, CDN-friendly |
| **Logs** | File System + Loki | Centralized logging |

### 9.2 Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      DATA FLOW ARCHITECTURE                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  WRITE FLOW:                                                             │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐          │
│  │ Client   │───►│ Next.js  │───►│ Odoo API │───►│ PostgreSQL│         │
│  │ Request  │    │ API Route│    │ Controller│   │ (Master)  │         │
│  └──────────┘    └──────────┘    └──────────┘    └────┬─────┘          │
│                                                       │                  │
│                              ┌────────────────────────┘                  │
│                              ▼                                           │
│                       ┌──────────────┐                                   │
│                       │ Event        │                                   │
│                       │ Triggered    │                                   │
│                       └──────┬───────┘                                   │
│                              │                                          │
│              ┌───────────────┼───────────────┐                          │
│              │               │               │                          │
│              ▼               ▼               ▼                          │
│        ┌──────────┐   ┌──────────┐   ┌──────────┐                      │
│        │ Invalidate│   │ Celery   │   │ Webhook  │                      │
│        │ Cache    │   │ Task     │   │ Notify   │                      │
│        │ (Redis)  │   │ Queue    │   │ External │                      │
│        └──────────┘   └──────────┘   └──────────┘                      │
│                                                                          │
│  READ FLOW:                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐          │
│  │ Client   │───►│ Next.js  │───►│ Redis    │───►│ Cache    │          │
│  │ Request  │    │ API Route│    │ Cache?   │    │ Hit      │          │
│  └──────────┘    └──────────┘    └────┬─────┘    └──────────┘          │
│                                       │                                  │
│                              Miss ────┘                                  │
│                              │                                           │
│                              ▼                                           │
│                       ┌──────────────┐                                   │
│                       │ Odoo/PostgreSQL                                  │
│                       │ (Source)       │                                  │
│                       └──────┬───────┘                                   │
│                              │                                          │
│                              ▼                                          │
│                       ┌──────────────┐                                   │
│                       │ Populate     │                                   │
│                       │ Redis Cache  │                                   │
│                       └──────────────┘                                   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 10. Size and Performance

### 10.1 Capacity Planning

| Metric | Initial (Month 1) | 6-Month Target | 12-Month Target |
|--------|-------------------|----------------|-----------------|
| **Products** | 190 SKUs | 250 SKUs | 500 SKUs |
| **Orders/Month** | 500 | 1,500 | 3,000 |
| **Concurrent Users** | 100 | 250 | 500 |
| **API Calls/Day** | 50,000 | 100,000 | 200,000 |
| **Database Size** | 10 GB | 25 GB | 50 GB |
| **Storage (Images)** | 5 GB | 15 GB | 30 GB |

### 10.2 Performance Targets

| Component | Metric | Target | Measurement |
|-----------|--------|--------|-------------|
| **Website** | Page Load (Mobile) | <3s | Lighthouse |
| **Website** | Page Load (Desktop) | <2s | Lighthouse |
| **API** | Response Time (P95) | <2s | APM |
| **API** | Response Time (P50) | <500ms | APM |
| **Database** | Query Time | <100ms | pg_stat_statements |
| **Sync** | Inventory Update | <15min | Sync logs |
| **Sync** | Order Import | <5min | Order logs |
| **Availability** | Uptime | 99.5% | Monitoring |

### 10.3 Scaling Strategy

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     SCALING STRATEGY                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  HORIZONTAL SCALING:                                                     │
│  ┌──────────────┐                                                       │
│  │ Load Balancer│                                                       │
│  └──────┬───────┘                                                       │
│         │                                                               │
│    ┌────┴────┬────────┬────────┬────────┐                              │
│    │         │        │        │        │                              │
│    ▼         ▼        ▼        ▼        ▼                              │
│  ┌────┐   ┌────┐   ┌────┐   ┌────┐   ┌────┐                           │
│  │App1│   │App2│   │App3│   │App4│   │AppN│  ← Add as needed          │
│  └────┘   └────┘   └────┘   └────┘   └────┘                           │
│                                                                          │
│  VERTICAL SCALING:                                                       │
│  ┌──────────────────┐      ┌──────────────────┐                        │
│  │  Initial Config  │ ───► │  Upgraded Config │                        │
│  │  8 vCPU / 16GB   │      │  16 vCPU / 32GB  │                        │
│  └──────────────────┘      └──────────────────┘                        │
│                                                                          │
│  DATABASE SCALING:                                                       │
│  ┌──────────────┐                                                       │
│  │ Write Master │                                                       │
│  └──────┬───────┘                                                       │
│         │                                                               │
│    ┌────┴────┬────────┬────────┐                                       │
│    │         │        │        │                                       │
│    ▼         ▼        ▼        ▼                                       │
│  ┌────┐   ┌────┐   ┌────┐   ┌────┐                                    │
│  │Read│   │Read│   │Read│   │Read│  ← Read replicas for scaling       │
│  │Rep1│   │Rep2│   │Rep3│   │RepN│                                    │
│  └────┘   └────┘   └────┘   └────┘                                    │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 11. Quality

### 11.1 Quality Attributes

| Attribute | Strategy | Implementation |
|-----------|----------|----------------|
| **Availability** | Redundancy | Multi-server deployment, DB replication |
| **Performance** | Caching | Redis at multiple layers |
| **Scalability** | Horizontal scaling | Stateless design, load balancer |
| **Security** | Defense in depth | WAF, encryption, RBAC |
| **Maintainability** | Modular design | Clean architecture, documentation |
| **Testability** | Automated testing | Unit, integration, E2E tests |

### 11.2 Security Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     SECURITY ARCHITECTURE                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  LAYER 1: PERIMETER                                                      │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  • CloudFlare WAF & DDoS Protection                                │  │
│  │  • SSL/TLS 1.3 Encryption                                          │  │
│  │  • Rate Limiting (100 req/min per IP)                              │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│  LAYER 2: APPLICATION                                                    │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  • Input Validation & Sanitization                                 │  │
│  │  • CSRF Protection                                                 │  │
│  │  • XSS Prevention                                                  │  │
│  │  • SQL Injection Prevention (ORM)                                  │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│  LAYER 3: AUTHENTICATION                                                 │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  • OAuth 2.0 / JWT Tokens                                          │  │
│  │  • Password Hashing (PBKDF2)                                       │  │
│  │  • 2FA for Admin Users                                             │  │
│  │  • Session Management (Redis)                                      │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│  LAYER 4: DATA                                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  • AES-256 Encryption at Rest                                      │  │
│  │  • API Key Encryption                                              │  │
│  │  • Database Access Control                                         │  │
│  │  • Encrypted Backups                                               │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 11.3 Monitoring and Observability

| Component | Tool | Metrics |
|-----------|------|---------|
| **Infrastructure** | Prometheus | CPU, Memory, Disk, Network |
| **Application** | APM (Sentry) | Errors, Performance, Traces |
| **Database** | pg_stat_statements | Query performance, Locks |
| **Logs** | Loki / ELK | Centralized log aggregation |
| **Uptime** | UptimeRobot / Pingdom | External availability checks |
| **Dashboards** | Grafana | Custom metrics dashboards |

---

## 12. Appendices

### 12.1 Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial draft |
| 1.0 | Feb 8, 2026 | Technical Team | Complete SAD |

### 12.2 Related Documents

1. Technical Design Document (TDD)
2. API Gateway Design Document
3. Database Design Document
4. Security Architecture Guide
5. Deployment Guide

### 12.3 Glossary

See Section 2.3 for definitions and acronyms.

### 12.4 Reference Architecture Diagrams

All diagrams in this document are created using Mermaid syntax and can be rendered in modern documentation systems.

---

**End of Document**

*Smart Distribution E-Commerce Project - System Architecture Document*  
*Confidential - Internal Use Only*
