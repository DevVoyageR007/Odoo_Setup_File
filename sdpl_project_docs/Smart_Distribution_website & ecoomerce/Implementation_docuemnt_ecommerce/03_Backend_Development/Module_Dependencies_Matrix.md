# Module Dependencies Matrix

**Document ID:** SD-BE-014  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Dependency Overview](#1-dependency-overview)
2. [Module Dependencies Diagram](#2-module-dependencies-diagram)
3. [Dependency Matrix](#3-dependency-matrix)
4. [Core Odoo Dependencies](#4-core-odoo-dependencies)
5. [Inter-Module Dependencies](#5-inter-module-dependencies)
6. [External Dependencies](#6-external-dependencies)
7. [Dependency Management](#7-dependency-management)
8. [Installation Order](#8-installation-order)

---

## 1. Dependency Overview

### 1.1 Module Inventory

| Module | Code | Purpose | Version |
|--------|------|---------|---------|
| E-Commerce Website | sd_ecommerce_website | D2C website backend | 1.0.0 |
| Marketplace Integration | sd_marketplace_integration | Multi-channel connectors | 1.0.0 |
| Bangladesh Payments | sd_payment_bd | Payment gateways | 1.0.0 |
| Courier Integration | sd_courier_integration | Logistics integration | 1.0.0 |
| Inventory Sync | sd_inventory_sync | Real-time stock sync | 1.0.0 |

---

## 2. Module Dependencies Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        MODULE DEPENDENCY GRAPH                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    CORE ODOO MODULES                             │   │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │   │
│  │  │  Base   │ │  Sale   │ │  Stock  │ │ Website │ │Delivery │   │   │
│  │  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘   │   │
│  │       └───────────┴───────────┴───────────┴───────────┘        │   │
│  └────────────────────────────────┬────────────────────────────────┘   │
│                                   │                                     │
│                                   ▼                                     │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                 CUSTOM E-COMMERCE MODULES                        │   │
│  │                                                                  │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_payment_bd                                            │   │   │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────┐               │   │   │
│  │  │  │  bKash   │  │  Nagad   │  │SSLCommerz│               │   │   │
│  │  │  └──────────┘  └──────────┘  └──────────┘               │   │   │
│  │  └──────────┬───────────────────────────────────────────────┘   │   │
│  │             │                                                   │   │
│  │             ▼                                                   │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_courier_integration                                   │   │   │
│  │  │  ┌──────────┐  ┌──────────┐                             │   │   │
│  │  │  │  Pathao  │  │   Redx   │                             │   │   │
│  │  │  └──────────┘  └──────────┘                             │   │   │
│  │  └──────────┬───────────────────────────────────────────────┘   │   │
│  │             │                                                   │   │
│  │             ▼                                                   │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_inventory_sync                                        │   │   │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────┐               │   │   │
│  │  │  │   D2C    │  │ Rokomari │  │Foodpanda │               │   │   │
│  │  │  └──────────┘  └──────────┘  └──────────┘               │   │   │
│  │  └──────────┬───────────────────────────────────────────────┘   │   │
│  │             │                                                   │   │
│  │             └──────────────┬────────────────────────────────────┘   │
│  │                            │                                        │
│  │                            ▼                                        │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_marketplace_integration                               │   │   │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │   │   │
│  │  │  │ Rokomari │  │Foodpanda │  │  Othoba  │  │  Chaldal │  │   │   │
│  │  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │   │   │
│  │  └──────────┬───────────────────────────────────────────────┘   │   │
│  │             │                                                   │   │
│  │             ▼                                                   │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_ecommerce_website (Main Module)                       │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Dependency Matrix

### 3.1 Dependency Matrix Table

| Module | Depends On | Used By | External Deps |
|--------|-----------|---------|---------------|
| sd_ecommerce_website | sale, stock, website, website_sale, delivery | - | requests, Pillow |
| sd_marketplace_integration | sd_ecommerce_website, sd_payment_bd, sd_courier_integration, sd_inventory_sync | - | requests |
| sd_payment_bd | sd_ecommerce_website | sd_marketplace_integration | requests, cryptography |
| sd_courier_integration | sd_ecommerce_website | sd_marketplace_integration | requests |
| sd_inventory_sync | sd_ecommerce_website, stock | sd_marketplace_integration | - |

---

## 4. Core Odoo Dependencies

### 4.1 Base Dependencies

| Module | Version | Required For |
|--------|---------|--------------|
| base | 19.0 | All modules |
| web | 19.0 | All modules |
| mail | 19.0 | Notifications |
| sms | 19.0 | SMS alerts |

### 4.2 Sales Dependencies

| Module | Version | Required For |
|--------|---------|--------------|
| sale | 19.0 | Orders |
| sale_management | 19.0 | Order management |
| sales_team | 19.0 | Teams |

### 4.3 Inventory Dependencies

| Module | Version | Required For |
|--------|---------|--------------|
| stock | 19.0 | Inventory |
| delivery | 19.0 | Shipping |

### 4.4 Website Dependencies

| Module | Version | Required For |
|--------|---------|--------------|
| website | 19.0 | Website |
| website_sale | 19.0 | E-commerce |

---

## 5. Inter-Module Dependencies

### 5.1 Dependency Flow

```python
# sd_ecommerce_website/__manifest__.py
{
    'depends': [
        'base', 'web', 'sale', 'stock', 'website', 'website_sale', 'delivery'
    ],
}

# sd_payment_bd/__manifest__.py
{
    'depends': [
        'sd_ecommerce_website',
    ],
}

# sd_courier_integration/__manifest__.py
{
    'depends': [
        'sd_ecommerce_website',
        'delivery',
    ],
}

# sd_inventory_sync/__manifest__.py
{
    'depends': [
        'sd_ecommerce_website',
        'stock',
    ],
}

# sd_marketplace_integration/__manifest__.py
{
    'depends': [
        'sd_ecommerce_website',
        'sd_payment_bd',
        'sd_courier_integration',
        'sd_inventory_sync',
    ],
}
```

### 5.2 Service Dependencies

| Service | Required By | Integration |
|---------|-------------|-------------|
| bKash API | sd_payment_bd | REST API |
| Nagad API | sd_payment_bd | REST API |
| SSLCommerz | sd_payment_bd | REST API |
| Pathao API | sd_courier_integration | REST API |
| Redx API | sd_courier_integration | REST API |
| Rokomari API | sd_marketplace_integration | REST API |
| Foodpanda API | sd_marketplace_integration | Webhook |

---

## 6. External Dependencies

### 6.1 Python Packages

```txt
# requirements.txt
requests>=2.31.0
cryptography>=42.0.0
Pillow>=10.0.0
python-slugify>=8.0.0
pyjwt>=2.8.0
redis>=5.0.0
celery>=5.3.0
```

### 6.2 System Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| PostgreSQL | 15.x | Database |
| Redis | 7.x | Cache/Queue |
| Nginx | 1.24+ | Reverse Proxy |

---

## 7. Dependency Management

### 7.1 Version Constraints

```python
# Use compatible release
'requests~=2.31.0'  # >= 2.31.0, < 2.32.0

# Use minimum version
'Pillow>=10.0.0'

# Use exact version for critical deps
'cryptography==42.0.0'
```

### 7.2 Conflict Resolution

| Conflict | Resolution |
|----------|-----------|
| Version mismatch | Use lowest compatible version |
| API changes | Implement adapter pattern |
| Missing dependency | Provide fallback implementation |

---

## 8. Installation Order

### 8.1 Installation Sequence

```bash
# Step 1: Core Odoo modules (already installed)
# base, web, sale, stock, website, website_sale, delivery

# Step 2: Base e-commerce module
./odoo-bin -d <database> -i sd_ecommerce_website --stop-after-init

# Step 3: Payment module
./odoo-bin -d <database> -i sd_payment_bd --stop-after-init

# Step 4: Courier module
./odoo-bin -d <database> -i sd_courier_integration --stop-after-init

# Step 5: Inventory sync module
./odoo-bin -d <database> -i sd_inventory_sync --stop-after-init

# Step 6: Marketplace integration (last)
./odoo-bin -d <database> -i sd_marketplace_integration --stop-after-init

# Or install all at once
./odoo-bin -d <database> -i sd_marketplace_integration --stop-after-init
```

### 8.2 Update Sequence

```bash
# Update all custom modules
./odoo-bin -d <database> -u sd_ecommerce_website,sd_payment_bd,sd_courier_integration,sd_inventory_sync,sd_marketplace_integration --stop-after-init
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Module Dependencies Matrix*
