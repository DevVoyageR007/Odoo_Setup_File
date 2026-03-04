# High-Level System Architecture Diagram

## Smart Distribution E-Commerce Website & Multi-Channel Integration Project

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Status:** Draft for Review  

---

## Table of Contents

1. [Overview](#1-overview)
2. [System Context Diagram](#2-system-context-diagram)
3. [Container Diagram](#3-container-diagram)
4. [Component Relationships](#4-component-relationships)
5. [Technology Mapping](#5-technology-mapping)
6. [Appendices](#6-appendices)

---

## 1. Overview

This document provides high-level architecture diagrams using the C4 Model approach (Context, Container, Component, Code). These diagrams visualize the Smart Distribution E-Commerce system at different levels of abstraction.

---

## 2. System Context Diagram

Shows the system as a black box and its interactions with external entities.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        SYSTEM CONTEXT DIAGRAM                            │
│                         (Level 1 - Context)                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                                                                         │
│    ┌──────────────┐                                              │
│    │              │                                              │
│    │   Customer   │────┐                                         │
│    │  (Bangladesh)    │    │                                         │
│    │              │    │                                         │
│    └──────────────┘    │                                         │
│                        │                                         │
│                        │                                         │
│    ┌──────────────┐    │         ┌─────────────────────────┐      │
│    │              │    │         │                         │      │
│    │  E-Commerce  │◄───┴────────►│   Smart Distribution    │      │
│    │   Manager    │              │   E-Commerce Platform   │      │
│    │              │              │                         │      │
│    └──────────────┘              │   ┌─────────────────┐   │      │
│                                  │   │  D2C Website    │   │      │
│    ┌──────────────┐              │   │  Multi-Channel  │   │      │
│    │              │              │   │  Integration    │   │      │
│    │  Warehouse   │─────────────►│   │  Payment Gateway│   │      │
│    │   Staff      │              │   │  Delivery Mgmt  │   │      │
│    │              │              │   └─────────────────┘   │      │
│    └──────────────┘              │                         │      │
│                                  └─────────────────────────┘      │
│                                             │                          │
│                         ┌───────────────────┼───────────────────┐      │
│                         │                   │                   │      │
│                         ▼                   ▼                   ▼      │
│                  ┌────────────┐    ┌────────────┐    ┌────────────┐   │
│                  │Marketplaces│    │  Payment   │    │  Courier   │   │
│                  │            │    │  Gateways  │    │  Services  │   │
│                  ├────────────┤    ├────────────┤    ├────────────┤   │
│                  │• Rokomari  │    │• bKash     │    │• Pathao    │   │
│                  │• Foodpanda │    │• Nagad     │    │• Redx      │   │
│                  │• Othoba    │    │• SSLComm   │    │            │   │
│                  │• Chaldal   │    │            │    │            │   │
│                  └────────────┘    └────────────┘    └────────────┘   │
│                                                                          │
│  LEGEND:                                                                 │
│  ────────                                                                │
│  [Person]       External person/role                                     │
│  [System]       Software system                                          │
│  ──────►        Relationship/flow                                        │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.1 External Actors

| Actor | Description | Interactions |
|-------|-------------|--------------|
| **Customer** | End consumer in Bangladesh | Browse products, place orders, track deliveries |
| **E-Commerce Manager** | Internal operations manager | Configure channels, manage products, view reports |
| **Warehouse Staff** | Fulfillment team | Process orders, update inventory, manage shipments |

### 2.2 External Systems

| System | Type | Integration Method |
|--------|------|-------------------|
| **Rokomari.com** | Marketplace | REST API Polling |
| **Foodpanda** | Quick Commerce | Webhook + REST |
| **Othoba.com** | Marketplace | REST API Polling |
| **Chaldal.com** | Grocery Marketplace | REST API Polling |
| **bKash** | Payment Gateway | REST API |
| **Nagad** | Payment Gateway | REST API |
| **SSLCommerz** | Payment Aggregator | Hosted Page + Webhook |
| **Pathao** | Courier Service | REST API |
| **Redx** | Courier Service | REST API |

---

## 3. Container Diagram

Shows the high-level technology choices and how responsibilities are distributed.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        CONTAINER DIAGRAM                                 │
│                        (Level 2 - Containers)                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                    Smart Distribution E-Commerce                   │  │
│  │                         [Software System]                          │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│                                    │                                     │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                                                                   │  │
│  │   ┌──────────────┐                                              │  │
│  │   │              │      HTTPS / REST                            │  │
│  │   │   Customer   │◄──────────────────────────────────────────┐  │  │
│  │   │  Web Browser │                                           │  │  │
│  │   │              │                                           │  │  │
│  │   └──────────────┘                                           │  │  │
│  │                                                               │  │  │
│  │          │                                                    │  │  │
│  │          │                                                    │  │  │
│  │          ▼                                                    │  │  │
│  │   ┌────────────────────────────────────────────────────────┐  │  │
│  │   │  [Container: Web Application]                          │  │  │
│  │   │  ┌──────────────────────────────────────────────────┐  │  │  │
│  │   │  │  Next.js 14 Application                        │  │  │  │
│  │   │  │  ─────────────────────────────────────────────   │  │  │  │
│  │   │  │  • React 18 + TypeScript                         │  │  │  │
│  │   │  │  • Server-Side Rendering                         │  │  │  │
│  │   │  │  • Progressive Web App                           │  │  │  │
│  │   │  │  • Mobile-First Design                           │  │  │  │
│  │   │  └──────────────────────────────────────────────────┘  │  │  │
│  │   │  Port: 3000                                          │  │  │
│  │   └────────────────────────────────────────────────────────┘  │  │
│  │                          │                                    │  │  │
│  │                          │ JSON / REST                      │  │  │
│  │                          ▼                                    │  │  │
│  │   ┌────────────────────────────────────────────────────────┐  │  │
│  │   │  [Container: API Gateway / Load Balancer]              │  │  │
│  │   │  ┌──────────────────────────────────────────────────┐  │  │  │
│  │   │  │  Nginx 1.24                                      │  │  │  │
│  │   │  │  ─────────────────────────────────────────────   │  │  │  │
│  │   │  │  • SSL Termination (TLS 1.3)                     │  │  │  │
│  │   │  │  • Reverse Proxy                                 │  │  │  │
│  │   │  │  • Rate Limiting                                 │  │  │  │
│  │   │  │  • Static Asset Serving                          │  │  │  │
│  │   │  └──────────────────────────────────────────────────┘  │  │  │
│  │   │  Port: 80 / 443                                      │  │  │
│  │   └────────────────────────────────────────────────────────┘  │  │
│  │                          │                                    │  │  │
│  │                          │                                    │  │  │
│  │                          ▼                                    │  │  │
│  │   ┌────────────────────────────────────────────────────────┐  │  │
│  │   │  [Container: Backend Application Server]               │  │  │
│  │   │  ┌──────────────────────────────────────────────────┐  │  │  │
│  │   │  │  Odoo 19 Community Edition                       │  │  │  │
│  │   │  │  ─────────────────────────────────────────────   │  │  │  │
│  │   │  │  • Python 3.11                                   │  │  │  │
│  │   │  │  • Custom E-Commerce Modules                     │  │  │  │
│  │   │  │  • REST API Controllers                          │  │  │  │
│  │   │  │  • Business Logic Layer                          │  │  │  │
│  │   │  └──────────────────────────────────────────────────┘  │  │  │
│  │   │  Port: 8069                                          │  │  │
│  │   └────────────────────────────────────────────────────────┘  │  │
│  │            │                    │                    │        │  │
│  │            │                    │                    │        │  │
│  │            ▼                    ▼                    ▼        │  │
│  │   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐   │  │
│  │   │ [Container:  │    │ [Container:  │    │ [Container:  │   │  │
│  │   │  Database]   │    │  Cache &     │    │  Background  │   │  │
│  │   │              │    │  Queue]      │    │  Worker]     │   │  │
│  │   │ PostgreSQL 15│    │              │    │              │   │  │
│  │   │ ──────────── │    │ Redis 7.2    │    │ Celery 5.3   │   │  │
│  │   │ • Products   │    │ ──────────── │    │ ──────────── │   │  │
│  │   │ • Orders     │    │ • Sessions   │    │ • Order Sync │   │  │
│  │   │ • Customers  │    │ • Cache      │    │ • Inventory  │   │  │
│  │   │ • Inventory  │    │ • Task Queue │    │ • Notifications│  │  │
│  │   │ Port: 5432   │    │ Port: 6379   │    │              │   │  │
│  │   └──────────────┘    └──────────────┘    └──────────────┘   │  │
│  │                                                               │  │
│  └───────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  EXTERNAL INTEGRATIONS:                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │  [Rokomari]  │  │ [Foodpanda]  │  │    [bKash]   │  │   [Pathao]   │ │
│  │   REST API   │  │  Webhook +   │  │   REST API   │  │   REST API   │ │
│  │              │  │    REST      │  │              │  │              │ │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘ │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   [Othoba]   │  │   [Chaldal]  │  │    [Nagad]   │  │    [Redx]    │ │
│  │   REST API   │  │   REST API   │  │   REST API   │  │   REST API   │ │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘ │
│  ┌─────────────────────────────────────────────────────────────────────┐ │
│  │                      [SSLCommerz]                                    │ │
│  │                 Hosted Page + IPN Webhook                            │ │
│  └─────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  LEGEND:                                                                 │
│  ════════                                                                │
│  [Person]         External user                                         │
│  [Container: X]   Application/Service container                         │
│  ──────►          Synchronous request                                   │
│  ─ ─ ─►           Asynchronous message                                  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 3.1 Container Descriptions

| Container | Technology | Responsibility |
|-----------|------------|----------------|
| **Web Application** | Next.js 14 | Customer-facing website, PWA, SSR |
| **API Gateway** | Nginx 1.24 | SSL termination, routing, rate limiting |
| **Backend Server** | Odoo 19 CE | Business logic, API endpoints, ERP integration |
| **Database** | PostgreSQL 15 | Persistent data storage |
| **Cache & Queue** | Redis 7.2 | Session storage, caching, message queue |
| **Background Worker** | Celery 5.3 | Async tasks, scheduled jobs |

---

## 4. Component Relationships

### 4.1 Data Flow Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      DATA FLOW ARCHITECTURE                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────┐                                                           │
│  │ Customer │                                                           │
│  └────┬─────┘                                                           │
│       │ Browse Products                                                 │
│       ▼                                                                 │
│  ┌─────────────────────────────────────┐                                 │
│  │ 1. Next.js Web App                  │                                 │
│  │    • Fetch products from API        │                                 │
│  │    • Display with SSR               │                                 │
│  │    • Cache in browser/Redis         │                                 │
│  └──────────┬──────────────────────────┘                                 │
│             │                                                           │
│             ▼                                                           │
│  ┌─────────────────────────────────────┐                                 │
│  │ 2. Odoo API Layer                   │                                 │
│  │    • /api/v1/products endpoint      │                                 │
│  │    • Query optimization             │                                 │
│  │    • Response serialization         │                                 │
│  └──────────┬──────────────────────────┘                                 │
│             │                                                           │
│             ▼                                                           │
│  ┌─────────────────────────────────────┐                                 │
│  │ 3. PostgreSQL Database              │                                 │
│  │    • product_template table         │                                 │
│  │    • Join with stock_quant          │                                 │
│  │    • Indexed queries                │                                 │
│  └─────────────────────────────────────┘                                 │
│                                                                          │
│  ─────────────────────────────────────────────────────────────────────  │
│                                                                          │
│  ┌──────────┐                                                           │
│  │ Marketplace│                                                          │
│  │ (Rokomari) │                                                          │
│  └────┬─────┘                                                           │
│       │ New Order Webhook                                               │
│       ▼                                                                 │
│  ┌─────────────────────────────────────┐                                 │
│  │ 1. Webhook Controller               │                                 │
│  │    • Verify signature               │                                 │
│  │    • Queue for processing           │                                 │
│  └──────────┬──────────────────────────┘                                 │
│             │ Async Task                                                  │
│             ▼                                                           │
│  ┌─────────────────────────────────────┐                                 │
│  │ 2. Celery Worker                    │                                 │
│  │    • Transform order data           │                                 │
│  │    • Check for duplicates           │                                 │
│  │    • Create sale.order              │                                 │
│  └──────────┬──────────────────────────┘                                 │
│             │                                                           │
│             ▼                                                           │
│  ┌─────────────────────────────────────┐                                 │
│  │ 3. Order Processing                 │                                 │
│  │    • Reserve inventory              │                                 │
│  │    • Send confirmation SMS          │                                 │
│  │    • Update marketplace status      │                                 │
│  └─────────────────────────────────────┘                                 │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Technology Mapping

### 5.1 Technology Stack by Layer

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      TECHNOLOGY STACK MAPPING                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  PRESENTATION LAYER                                                      │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  Next.js 14.2         │ React Framework                            │ │
│  │  React 18.3           │ UI Library                                 │ │
│  │  TypeScript 5.4       │ Type Safety                                │ │
│  │  TailwindCSS 3.4      │ Styling                                    │ │
│  │  Zustand 4.5          │ State Management                           │ │
│  │  React Query 5.0      │ Server State                               │ │
│  │  next-pwa 5.6         │ PWA Support                                │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  APPLICATION LAYER                                                       │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  Odoo 19 CE           │ ERP Platform                               │ │
│  │  Python 3.11          │ Programming Language                       │ │
│  │  Werkzeug 3.0         │ WSGI Server                                │ │
│  │  Jinja2 3.1           │ Templating                                 │ │
│  │  QWeb                 │ Odoo Templates                             │ │
│  │  OWL 2.x              │ Odoo Web Library                           │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  INTEGRATION LAYER                                                       │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  Celery 5.3           │ Async Task Queue                           │ │
│  │  Requests 2.31        │ HTTP Client                                │ │
│  │  Cryptography 42.0    │ Encryption                                 │ │
│  │  PyJWT 2.8            │ JWT Handling                               │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  DATA LAYER                                                              │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  PostgreSQL 15.6      │ Primary Database                           │ │
│  │  Redis 7.2            │ Cache & Queue                              │ │
│  │  PgBouncer            │ Connection Pooling                         │ │
│  │  MinIO / S3           │ Object Storage                             │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  INFRASTRUCTURE LAYER                                                    │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  Nginx 1.24           │ Load Balancer / Reverse Proxy              │ │
│  │  Docker 24.x          │ Containerization                           │ │
│  │  Ubuntu 24.04 LTS     │ Operating System                           │ │
│  │  Let's Encrypt        │ SSL Certificates                           │ │
│  │  CloudFlare           │ CDN / DDoS Protection                      │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  MONITORING LAYER                                                        │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  Prometheus           │ Metrics Collection                         │ │
│  │  Grafana              │ Visualization                              │ │
│  │  Loki                 │ Log Aggregation                            │ │
│  │  Sentry               │ Error Tracking                             │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Appendices

### 6.1 Network Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      NETWORK ARCHITECTURE                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  INTERNET                                                                │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  CloudFlare                                                      │   │
│  │  • DNS Management                                                │   │
│  │  • DDoS Protection                                               │   │
│  │  • SSL/TLS                                                       │   │
│  │  • CDN Caching                                                   │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  DMZ (Public Subnet 10.0.1.0/24)                                 │   │
│  │                                                                  │   │
│  │  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │   │
│  │  │   Nginx LB   │    │  Next.js 01  │    │  Next.js 02  │       │   │
│  │  │   10.0.1.10  │    │   10.0.1.20  │    │   10.0.1.21  │       │   │
│  │  └──────────────┘    └──────────────┘    └──────────────┘       │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  Application Tier (Private Subnet 10.0.2.0/24)                   │   │
│  │                                                                  │   │
│  │  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │   │
│  │  │  Odoo App 01 │    │  Odoo App 02 │    │ Celery Worker│       │   │
│  │  │   10.0.2.10  │    │   10.0.2.11  │    │   10.0.2.20  │       │   │
│  │  └──────────────┘    └──────────────┘    └──────────────┘       │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│     │                                                                    │
│     ▼                                                                    │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  Data Tier (Private Subnet 10.0.3.0/24)                          │   │
│  │                                                                  │   │
│  │  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │   │
│  │  │  PostgreSQL  │    │  PostgreSQL  │    │    Redis     │       │   │
│  │  │    Master    │    │    Replica   │    │              │       │   │
│  │  │   10.0.3.10  │    │   10.0.3.11  │    │   10.0.3.30  │       │   │
│  │  └──────────────┘    └──────────────┘    └──────────────┘       │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial diagrams |

---

**End of Document**
