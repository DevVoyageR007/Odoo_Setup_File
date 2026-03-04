# Odoo Custom Modules Architecture

**Document ID:** SD-BE-001  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Architecture Overview](#2-architecture-overview)
3. [Module Structure](#3-module-structure)
4. [Custom Module Specifications](#4-custom-module-specifications)
5. [Integration Architecture](#5-integration-architecture)
6. [Data Flow Patterns](#6-data-flow-patterns)
7. [Security Architecture](#7-security-architecture)
8. [Scalability Considerations](#8-scalability-considerations)
9. [Development Guidelines](#9-development-guidelines)
10. [Appendix](#10-appendix)

---

## 1. Executive Summary

This document defines the architecture for the five custom Odoo 19 CE modules developed for the Smart Distribution E-Commerce platform. These modules extend the core ERP functionality to support direct-to-consumer (D2C) e-commerce operations, multi-channel marketplace integration, Bangladesh-specific payment gateways, courier integrations, and real-time inventory synchronization.

### 1.1 Module Portfolio

| Module | Code | Purpose | Priority |
|--------|------|---------|----------|
| **E-Commerce Website** | `sd_ecommerce_website` | D2C website backend and APIs | Critical |
| **Marketplace Integration** | `sd_marketplace_integration` | Multi-channel connector framework | Critical |
| **Bangladesh Payments** | `sd_payment_bd` | bKash, Nagad, SSLCommerz integration | Critical |
| **Courier Integration** | `sd_courier_integration` | Pathao, Redx logistics APIs | Critical |
| **Inventory Sync** | `sd_inventory_sync` | Real-time stock synchronization | Critical |

### 1.2 Architecture Principles

1. **Modularity**: Each module is self-contained with clear interfaces
2. **Extensibility**: Easy to add new marketplaces, payment methods, or couriers
3. **Resilience**: Graceful degradation when external services fail
4. **Observability**: Comprehensive logging and monitoring hooks
5. **Security**: Defense-in-depth with multiple security layers

---

## 2. Architecture Overview

### 2.1 High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      SMART DISTRIBUTION CUSTOM MODULES                          │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                      PRESENTATION LAYER                                  │   │
│  │  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐       │   │
│  │  │  Next.js Frontend │  │  Odoo Backend    │  │  Mobile PWA      │       │   │
│  │  │  (Headless)       │  │  (Admin UI)      │  │  (Customer)      │       │   │
│  │  └────────┬─────────┘  └────────┬─────────┘  └────────┬─────────┘       │   │
│  └───────────┼───────────────────┼───────────────────┼───────────────────┘   │
│              │                   │                   │                        │
│              └───────────────────┼───────────────────┘                        │
│                                  │                                            │
│                                  ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         API GATEWAY LAYER                                │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │   │
│  │  │  REST API    │  │  JSON-RPC    │  │  GraphQL     │  │  Webhooks    │ │   │
│  │  │  (Public)    │  │  (Internal)  │  │  (Future)    │  │  (External)  │ │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘ │   │
│  └────────────────────────────────┬────────────────────────────────────────┘   │
│                                   │                                            │
│                                   ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                      CUSTOM MODULE LAYER                                 │   │
│  │                                                                          │   │
│  │  ┌──────────────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_ecommerce_website                                            │   │   │
│  │  │  ├── Product Catalog API                                         │   │   │
│  │  │  ├── Shopping Cart Management                                    │   │   │
│  │  │  ├── Checkout & Order Processing                                 │   │   │
│  │  │  ├── Customer Portal                                             │   │   │
│  │  │  └── SEO & Content Management                                    │   │   │
│  │  └──────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                          │   │
│  │  ┌──────────────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_marketplace_integration                                      │   │   │
│  │  │  ├── Rokomari Connector                                          │   │   │
│  │  │  ├── Foodpanda Connector                                         │   │   │
│  │  │  ├── Othoba Connector                                            │   │   │
│  │  │  ├── Chaldal Connector                                           │   │   │
│  │  │  ├── Order Normalization Engine                                  │   │   │
│  │  │  └── Sync Orchestrator                                           │   │   │
│  │  └──────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                          │   │
│  │  ┌──────────────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_payment_bd                                                   │   │   │
│  │  │  ├── bKash Payment Provider                                      │   │   │
│  │  │  ├── Nagad Payment Provider                                      │   │   │
│  │  │  ├── SSLCommerz Gateway                                          │   │   │
│  │  │  ├── COD (Cash on Delivery)                                      │   │   │
│  │  │  └── Payment Reconciliation                                      │   │   │
│  │  └──────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                          │   │
│  │  ┌──────────────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_courier_integration                                          │   │   │
│  │  │  ├── Pathao Courier API                                          │   │   │
│  │  │  ├── Redx Courier API                                            │   │   │
│  │  │  ├── Delivery Zone Management                                    │   │   │
│  │  │  ├── Tracking Integration                                        │   │   │
│  │  │  └── COD Collection Tracking                                     │   │   │
│  │  └──────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                          │   │
│  │  ┌──────────────────────────────────────────────────────────────────┐   │   │
│  │  │  sd_inventory_sync                                               │   │   │
│  │  │  ├── Event-Driven Stock Updates                                  │   │   │
│  │  │  ├── Multi-Channel Sync Engine                                   │   │   │
│  │  │  ├── Reserved Stock Management                                   │   │   │
│  │  │  ├── Safety Stock Buffer                                         │   │   │
│  │  │  └── FEFO (Expiry) Tracking                                      │   │   │
│  │  └──────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                          │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                   │                                            │
│                                   ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                      CORE ODOO MODULES                                   │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐      │   │
│  │  │  Sales   │ │ Inventory│ │Accounting│ │  Website │ │   CRM    │      │   │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘      │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Module Interactions

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    MODULE INTERACTION MATRIX                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  sd_ecommerce_website ◄─────────────────────────────────────────────┐   │
│         │                                                           │   │
│         │ uses                                                      │   │
│         ▼                                                           │   │
│  sd_payment_bd ◄──────────────────┐                                 │   │
│         │                         │                                 │   │
│         │ uses                    │ extends                         │   │
│         ▼                         │                                 │   │
│  sd_courier_integration ◄─────────┼─────────────────────────────────┘   │
│         │                         │                                     │
│         │ uses                    │                                     │
│         ▼                         │                                     │
│  sd_inventory_sync ◄──────────────┘                                     │
│         │                                                               │
│         │ triggers events                                               │
│         ▼                                                               │
│  sd_marketplace_integration ◄─────────────────────────────────────────┐ │
│         │                                                             │ │
│         │ notifies                                                    │ │
│         └─────────────────────────────────────────────────────────────┘ │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Module Structure

### 3.1 Standard Module Directory Structure

Each custom module follows the Odoo 19 standard structure:

```
sd_<module_name>/
├── __init__.py                      # Module initialization
├── __manifest__.py                  # Module metadata and dependencies
│
├── models/                          # Python business logic
│   ├── __init__.py
│   ├── <model_name>.py
│   └── ...
│
├── controllers/                     # HTTP route handlers
│   ├── __init__.py
│   ├── <controller_name>.py
│   └── ...
│
├── views/                           # XML UI definitions
│   ├── <view_name>_views.xml
│   ├── <view_name>_menus.xml
│   └── ...
│
├── security/                        # Access control
│   ├── ir.model.access.csv          # Model access rights
│   └── <module_name>_security.xml   # Record rules
│
├── data/                            # Data files
│   ├── <data_file>.xml
│   └── ...
│
├── demo/                            # Demo data
│   └── <demo_file>.xml
│
├── static/                          # Static web assets
│   ├── description/
│   │   └── icon.png
│   └── src/
│       ├── js/
│       ├── css/
│       └── xml/
│
├── reports/                         # Report templates
│   └── <report_name>_report.xml
│
├── wizard/                          # Wizard models
│   ├── __init__.py
│   └── <wizard_name>.py
│
├── tests/                           # Unit tests
│   ├── __init__.py
│   └── test_<feature>.py
│
└── i18n/                            # Translations
    └── bn.po                        # Bangla translations
```

### 3.2 Module Manifest Structure

```python
# __manifest__.py template
{
    'name': 'Smart Distribution E-Commerce Website',
    'version': '1.0.0',
    'category': 'E-Commerce',
    'summary': 'D2C E-Commerce platform for Smart Distribution',
    'description': """
        Smart Distribution E-Commerce Module
        ======================================
        
        This module provides:
        - Product catalog API for headless frontend
        - Shopping cart and checkout management
        - Customer portal functionality
        - Order tracking and management
        - SEO optimization features
        
        Author: Smart Distribution Technical Team
    """,
    'author': 'Smart Distribution (Pvt.) Ltd.',
    'website': 'https://smartdistributionbd.com',
    'license': 'LGPL-3',
    
    # Dependencies - core Odoo modules
    'depends': [
        'base',
        'web',
        'sale',
        'sale_management',
        'stock',
        'account',
        'website',
        'website_sale',
        'delivery',
    ],
    
    # Custom module dependencies
    'depends_custom': [
        'sd_payment_bd',
        'sd_courier_integration',
    ],
    
    # Data files - loaded on install/update
    'data': [
        # Security
        'security/ir.model.access.csv',
        'security/sd_ecommerce_security.xml',
        
        # Data
        'data/product_categories.xml',
        'data/ecommerce_config.xml',
        'data/cron_jobs.xml',
        'data/email_templates.xml',
        
        # Views
        'views/product_template_views.xml',
        'views/sale_order_views.xml',
        'views/res_partner_views.xml',
        'views/ecommerce_config_views.xml',
        'views/menu_items.xml',
    ],
    
    # Demo data
    'demo': [
        'demo/demo_products.xml',
        'demo/demo_customers.xml',
    ],
    
    # Assets
    'assets': {
        'web.assets_backend': [
            'sd_ecommerce_website/static/src/js/dashboard.js',
            'sd_ecommerce_website/static/src/css/dashboard.css',
        ],
    },
    
    # Installation info
    'installable': True,
    'application': True,
    'auto_install': False,
    
    # Pricing info (for Odoo App Store, if applicable)
    'price': 0,
    'currency': 'BDT',
}
```

---

## 4. Custom Module Specifications

### 4.1 sd_ecommerce_website Module

**Purpose**: Backend support for D2C e-commerce website

#### Core Models

```python
# models/product_template.py
from odoo import models, fields, api

class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    # E-commerce specific fields
    website_slug = fields.Char(
        string='Website URL Slug',
        help='SEO-friendly URL identifier'
    )
    website_featured = fields.Boolean(
        string='Featured on Website',
        default=False
    )
    website_banner = fields.Boolean(
        string='Show in Homepage Banner',
        default=False
    )
    meta_title = fields.Char(string='Meta Title')
    meta_description = fields.Text(string='Meta Description')
    meta_keywords = fields.Char(string='Meta Keywords')
    
    # Inventory for e-commerce
    ecommerce_stock_qty = fields.Float(
        string='E-Commerce Stock',
        compute='_compute_ecommerce_stock',
        store=True
    )
    safety_stock = fields.Float(
        string='Safety Stock Buffer',
        default=10.0,
        help='Minimum stock to reserve for offline sales'
    )
    
    @api.depends('qty_available', 'safety_stock')
    def _compute_ecommerce_stock(self):
        for product in self:
            product.ecommerce_stock_qty = max(
                0, 
                product.qty_available - product.safety_stock
            )


# models/sale_order.py
from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    # E-commerce channel identification
    ecommerce_channel = fields.Selection([
        ('d2c', 'D2C Website'),
        ('rokomari', 'Rokomari.com'),
        ('foodpanda', 'Foodpanda'),
        ('othoba', 'Othoba.com'),
        ('chaldal', 'Chaldal.com'),
        ('other', 'Other'),
    ], string='E-Commerce Channel', default='d2c')
    
    external_order_id = fields.Char(
        string='External Order ID',
        help='Order ID from marketplace platform'
    )
    external_order_url = fields.Char(
        string='External Order URL',
        help='Direct link to order on marketplace'
    )
    
    # Customer information (for guest checkout)
    guest_email = fields.Char(string='Guest Email')
    guest_phone = fields.Char(string='Guest Phone')
    
    # Order tracking
    tracking_number = fields.Char(string='Tracking Number')
    courier_id = fields.Many2one(
        'delivery.carrier',
        string='Courier Service'
    )
    tracking_url = fields.Char(
        string='Tracking URL',
        compute='_compute_tracking_url'
    )
    
    @api.depends('tracking_number', 'courier_id')
    def _compute_tracking_url(self):
        for order in self:
            if order.courier_id and order.tracking_number:
                order.tracking_url = order.courier_id.get_tracking_url(
                    order.tracking_number
                )
            else:
                order.tracking_url = False
```

#### API Controllers

```python
# controllers/product_api.py
from odoo import http
from odoo.http import request
import json

class ProductCatalogAPI(http.Controller):
    """REST API for product catalog - consumed by Next.js frontend"""
    
    @http.route('/api/v1/products', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_products(self, category=None, search=None, page=1, limit=20, **kwargs):
        """
        Get paginated product list with filtering
        
        Query Parameters:
            category (int): Category ID to filter
            search (str): Search term
            page (int): Page number (default: 1)
            limit (int): Items per page (default: 20, max: 100)
        """
        try:
            limit = min(int(limit), 100)
            offset = (int(page) - 1) * limit
            
            domain = [
                ('website_published', '=', True),
                ('sale_ok', '=', True),
                ('ecommerce_stock_qty', '>', 0)
            ]
            
            if category:
                domain.append(('public_categ_ids', '=', int(category)))
            
            if search:
                domain.extend(['|', '|',
                    ('name', 'ilike', search),
                    ('description_sale', 'ilike', search),
                    ('default_code', 'ilike', search)
                ])
            
            Product = request.env['product.template'].sudo()
            total_count = Product.search_count(domain)
            products = Product.search(domain, limit=limit, offset=offset)
            
            return request.make_json_response({
                'success': True,
                'data': {
                    'products': [self._serialize_product(p) for p in products],
                    'pagination': {
                        'page': int(page),
                        'limit': limit,
                        'total': total_count,
                        'total_pages': (total_count + limit - 1) // limit
                    }
                }
            })
            
        except Exception as e:
            return request.make_json_response({
                'success': False,
                'error': str(e)
            }, status=500)
    
    def _serialize_product(self, product):
        """Convert product record to JSON"""
        return {
            'id': product.id,
            'name': product.name,
            'slug': product.website_slug or f'product-{product.id}',
            'sku': product.default_code,
            'price': product.list_price,
            'compare_at_price': product.standard_price,
            'stock_quantity': product.ecommerce_stock_qty,
            'images': [
                f'/web/image/product.template/{product.id}/image_1920'
            ],
            'categories': [
                {'id': c.id, 'name': c.name} 
                for c in product.public_categ_ids
            ],
            'description': product.description_sale or '',
            'meta_title': product.meta_title or product.name,
            'meta_description': product.meta_description or '',
        }
```

### 4.2 sd_marketplace_integration Module

**Purpose**: Connect with third-party marketplaces

#### Connector Architecture

```python
# models/base_connector.py
from odoo import models, fields, api
from abc import abstractmethod

class MarketplaceConnector(models.AbstractModel):
    """Abstract base class for all marketplace connectors"""
    _name = 'marketplace.connector'
    _description = 'Marketplace Connector Base'
    
    name = fields.Char(required=True)
    platform = fields.Selection([
        ('rokomari', 'Rokomari'),
        ('foodpanda', 'Foodpanda'),
        ('othoba', 'Othoba'),
        ('chaldal', 'Chaldal'),
    ], required=True)
    
    # API Configuration
    api_base_url = fields.Char(string='API Base URL', required=True)
    api_key = fields.Char(string='API Key')
    api_secret = fields.Char(string='API Secret')
    webhook_secret = fields.Char(string='Webhook Secret')
    
    # Status
    active = fields.Boolean(default=True)
    last_sync = fields.Datetime(string='Last Sync')
    sync_status = fields.Selection([
        ('success', 'Success'),
        ('warning', 'Warning'),
        ('error', 'Error'),
        ('none', 'No Sync'),
    ], default='none')
    
    @abstractmethod
    def sync_orders(self):
        """Fetch new orders from marketplace"""
        pass
    
    @abstractmethod
    def sync_inventory(self, products=None):
        """Push inventory updates to marketplace"""
        pass
    
    @abstractmethod
    def update_order_status(self, order_id, status):
        """Update order status on marketplace"""
        pass


# models/rokomari_connector.py
class RokomariConnector(models.Model):
    _name = 'marketplace.rokomari.connector'
    _inherit = 'marketplace.connector'
    _description = 'Rokomari Marketplace Connector'
    
    def sync_orders(self):
        """Poll Rokomari API for new orders"""
        import requests
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        # Get orders since last sync
        params = {
            'from_date': self.last_sync.strftime('%Y-%m-%d %H:%M:%S') if self.last_sync else None,
            'status': 'pending'
        }
        
        response = requests.get(
            f'{self.api_base_url}/orders',
            headers=headers,
            params=params,
            timeout=30
        )
        response.raise_for_status()
        
        orders_data = response.json().get('orders', [])
        created_orders = []
        
        for order_data in orders_data:
            # Normalize and create sale order
            sale_order = self._create_sale_order(order_data)
            created_orders.append(sale_order)
        
        self.last_sync = fields.Datetime.now()
        return created_orders
    
    def _create_sale_order(self, order_data):
        """Convert Rokomari order to Odoo sale order"""
        SaleOrder = self.env['sale.order']
        ResPartner = self.env['res.partner']
        
        # Find or create customer by phone
        phone = order_data['customer_phone']
        partner = ResPartner.search([('phone', '=', phone)], limit=1)
        
        if not partner:
            partner = ResPartner.create({
                'name': order_data['customer_name'],
                'phone': phone,
                'email': order_data.get('customer_email'),
                'street': order_data['shipping_address'],
            })
        
        # Create order lines
        order_lines = []
        for item in order_data['items']:
            product = self.env['product.product'].search([
                ('default_code', '=', item['sku'])
            ], limit=1)
            
            if product:
                order_lines.append((0, 0, {
                    'product_id': product.id,
                    'product_uom_qty': item['quantity'],
                    'price_unit': item['unit_price'],
                }))
        
        # Create sale order
        sale_order = SaleOrder.create({
            'partner_id': partner.id,
            'ecommerce_channel': 'rokomari',
            'external_order_id': str(order_data['order_id']),
            'external_order_url': order_data.get('order_url'),
            'order_line': order_lines,
        })
        
        sale_order.action_confirm()
        return sale_order
```

### 4.3 sd_payment_bd Module

**Purpose**: Bangladesh payment gateway integration

```python
# models/payment_provider.py
from odoo import models, fields, api

class PaymentProviderBD(models.Model):
    _inherit = 'payment.provider'
    
    # Bangladesh-specific payment methods
    code = fields.Selection(selection_add=[
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('cod', 'Cash on Delivery'),
    ])
    
    # bKash configuration
    bkash_app_key = fields.Char(string='bKash App Key')
    bkash_app_secret = fields.Char(string='bKash App Secret')
    bkash_base_url = fields.Char(string='bKash Base URL')
    
    # Nagad configuration
    nagad_merchant_id = fields.Char(string='Nagad Merchant ID')
    nagad_merchant_private_key = fields.Text(string='Nagad Private Key')
    
    # SSLCommerz configuration
    sslcommerz_store_id = fields.Char(string='SSLCommerz Store ID')
    sslcommerz_store_password = fields.Char(string='SSLCommerz Store Password')
    sslcommerz_sandbox = fields.Boolean(string='Sandbox Mode', default=True)


# models/bkash_payment.py
class BkashPayment(models.Model):
    _name = 'payment.transaction.bkash'
    _description = 'bKash Payment Transaction'
    
    transaction_id = fields.Char(string='Transaction ID', required=True)
    payment_id = fields.Char(string='bKash Payment ID')
    merchant_invoice_number = fields.Char(string='Invoice Number')
    amount = fields.Monetary(string='Amount', required=True)
    currency_id = fields.Many2one('res.currency', required=True)
    status = fields.Selection([
        ('initiated', 'Initiated'),
        ('pending', 'Pending'),
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ], default='initiated')
    
    # Response data
    customer_msisdn = fields.Char(string='Customer Phone')
    trx_id = fields.Char(string='bKash TRX ID')
    transaction_date = fields.Datetime(string='Transaction Date')
    
    def action_verify_payment(self):
        """Verify payment status with bKash API"""
        import requests
        
        provider = self.env['payment.provider'].search([
            ('code', '=', 'bkash')
        ], limit=1)
        
        # Get access token
        token = self._get_bkash_token(provider)
        
        # Query payment status
        headers = {'Authorization': f'Bearer {token}'}
        response = requests.post(
            f'{provider.bkash_base_url}/payment/status',
            json={'paymentID': self.payment_id},
            headers=headers,
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            self.status = data.get('transactionStatus', 'failed').lower()
            self.trx_id = data.get('trxID')
        
        return self.status
    
    def _get_bkash_token(self, provider):
        """Get bKash access token"""
        import requests
        
        response = requests.post(
            f'{provider.bkash_base_url}/token/grant',
            json={
                'app_key': provider.bkash_app_key,
                'app_secret': provider.bkash_app_secret,
            },
            timeout=30
        )
        response.raise_for_status()
        return response.json().get('id_token')
```

### 4.4 sd_courier_integration Module

**Purpose**: Courier and logistics integration

```python
# models/delivery_carrier.py
from odoo import models, fields, api

class DeliveryCarrierBD(models.Model):
    _inherit = 'delivery.carrier'
    
    delivery_type = fields.Selection(selection_add=[
        ('pathao', 'Pathao Courier'),
        ('redx', 'Redx Courier'),
    ])
    
    # Pathao configuration
    pathao_client_id = fields.Char(string='Pathao Client ID')
    pathao_client_secret = fields.Char(string='Pathao Client Secret')
    pathao_base_url = fields.Char(
        string='Pathao API URL',
        default='https://api.pathao.com'
    )
    
    # Redx configuration
    redx_api_key = fields.Char(string='Redx API Key')
    redx_api_secret = fields.Char(string='Redx API Secret')
    redx_base_url = fields.Char(
        string='Redx API URL',
        default='https://api.redx.com.bd'
    )
    
    def pathao_rate_shipment(self, order):
        """Calculate shipping cost for Pathao"""
        import requests
        
        # Get delivery zone
        zone = self._get_delivery_zone(order.partner_shipping_id)
        
        # Call Pathao pricing API
        token = self._get_pathao_token()
        headers = {'Authorization': f'Bearer {token}'}
        
        payload = {
            'store_id': self.pathao_store_id,
            'recipient_zone': zone,
            'recipient_area': order.partner_shipping_id.area,
            'delivery_type': 48 if zone == 'inside_dhaka' else 72,  # hours
        }
        
        response = requests.post(
            f'{self.pathao_base_url}/aladdin/api/v1/orders/price-plan',
            json=payload,
            headers=headers,
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            return {
                'success': True,
                'price': data['data']['price'],
                'currency': 'BDT',
            }
        
        return {'success': False, 'error': 'Failed to calculate shipping'}
    
    def pathao_send_shipping(self, pickings):
        """Create Pathao delivery order"""
        import requests
        
        for picking in pickings:
            order = picking.sale_id
            
            token = self._get_pathao_token()
            headers = {'Authorization': f'Bearer {token}'}
            
            payload = {
                'store_id': self.pathao_store_id,
                'merchant_order_id': order.name,
                'recipient_name': order.partner_shipping_id.name,
                'recipient_phone': order.partner_shipping_id.phone,
                'recipient_address': order.partner_shipping_id.street,
                'recipient_zone': self._get_delivery_zone(order.partner_shipping_id),
                'recipient_area': order.partner_shipping_id.area,
                'delivery_type': 48,
                'item_type': 2,  # Parcel
                'special_instruction': order.note or '',
                'amount_to_collect': order.amount_total if order.payment_method == 'cod' else 0,
            }
            
            response = requests.post(
                f'{self.pathao_base_url}/aladdin/api/v1/orders',
                json=payload,
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                picking.tracking_number = data['data']['consignment_id']
                picking.tracking_url = data['data']['order_url']
        
        return True
    
    def _get_delivery_zone(self, partner):
        """Determine delivery zone from address"""
        dhaka_keywords = ['dhaka', 'ঢাকা']
        if any(keyword in partner.city.lower() for keyword in dhaka_keywords):
            return 'inside_dhaka'
        return 'outside_dhaka'
```

### 4.5 sd_inventory_sync Module

**Purpose**: Real-time inventory synchronization

```python
# models/product_product.py
from odoo import models, api

class ProductProduct(models.Model):
    _inherit = 'product.product'
    
    def write(self, vals):
        """Override write to trigger inventory sync on stock changes"""
        result = super().write(vals)
        
        # Check if quantity fields are being updated
        qty_fields = ['qty_available', 'virtual_available', 'incoming_qty', 'outgoing_qty']
        if any(field in vals for field in qty_fields):
            self._trigger_inventory_sync()
        
        return result
    
    def _trigger_inventory_sync(self):
        """Queue inventory sync task"""
        for product in self:
            self.env['inventory.sync.queue'].create({
                'product_id': product.id,
                'sync_status': 'pending',
                'priority': 'normal',
            })


# models/sync_manager.py
from odoo import models, fields, api

class InventorySyncManager(models.Model):
    _name = 'inventory.sync.manager'
    _description = 'Inventory Sync Orchestrator'
    
    @api.model
    def sync_to_all_channels(self):
        """Sync inventory to all connected channels"""
        products = self.env['product.product'].search([
            ('website_published', '=', True),
            ('sync_pending', '=', True)
        ])
        
        for product in products:
            self._sync_product_to_channels(product)
    
    def _sync_product_to_channels(self, product):
        """Sync single product to all channels"""
        # Get available quantity
        available_qty = max(0, product.ecommerce_stock_qty)
        
        # Sync to each marketplace
        connectors = self.env['marketplace.connector'].search([
            ('active', '=', True)
        ])
        
        for connector in connectors:
            try:
                connector.sync_inventory([(product.default_code, available_qty)])
                self._log_sync_success(product, connector)
            except Exception as e:
                self._log_sync_error(product, connector, str(e))
    
    def _log_sync_success(self, product, connector):
        """Log successful sync"""
        self.env['inventory.sync.log'].create({
            'product_id': product.id,
            'connector_id': connector.id,
            'status': 'success',
            'quantity_synced': product.ecommerce_stock_qty,
        })
    
    def _log_sync_error(self, product, connector, error_message):
        """Log sync error for retry"""
        self.env['inventory.sync.log'].create({
            'product_id': product.id,
            'connector_id': connector.id,
            'status': 'error',
            'error_message': error_message,
        })
```

---

## 5. Integration Architecture

### 5.1 Inter-Module Communication

```python
# Event-driven communication pattern
from odoo import models, api

class EventBus(models.Model):
    """Simple event bus for inter-module communication"""
    _name = 'event.bus'
    _description = 'Module Event Bus'
    
    @api.model
    def emit(self, event_name, payload):
        """Emit event to all subscribers"""
        subscribers = self.env['event.subscriber'].search([
            ('event_name', '=', event_name),
            ('active', '=', True)
        ])
        
        for subscriber in subscribers:
            self.env[subscriber.model_name].sudo().browse(subscriber.record_id).handle_event(
                event_name, payload
            )


# Example usage in sale order
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def action_confirm(self):
        result = super().action_confirm()
        
        # Emit order confirmed event
        self.env['event.bus'].emit('order.confirmed', {
            'order_id': self.id,
            'order_name': self.name,
            'channel': self.ecommerce_channel,
        })
        
        return result
```

### 5.2 Shared Services

```python
# utils/notification_service.py
class NotificationService:
    """Centralized notification service used by all modules"""
    
    def __init__(self, env):
        self.env = env
    
    def send_sms(self, phone, message):
        """Send SMS via SSL Wireless gateway"""
        sms_gateway = self.env['sms.gateway'].sudo()
        return sms_gateway.send_sms(phone, message)
    
    def send_email(self, template_ref, partner_id, context=None):
        """Send email using Odoo email template"""
        template = self.env.ref(template_ref)
        return template.with_context(context or {}).send_mail(partner_id)
    
    def send_push_notification(self, user_id, title, body, data=None):
        """Send push notification via Firebase Cloud Messaging"""
        # Implementation for FCM
        pass


# utils/cache_manager.py
class CacheManager:
    """Redis-based caching manager"""
    
    def __init__(self, redis_client):
        self.redis = redis_client
    
    def get(self, key, default=None):
        """Get value from cache"""
        value = self.redis.get(key)
        return json.loads(value) if value else default
    
    def set(self, key, value, ttl=300):
        """Set value in cache with TTL"""
        self.redis.setex(key, ttl, json.dumps(value))
    
    def delete(self, key):
        """Delete key from cache"""
        self.redis.delete(key)
    
    def invalidate_product(self, product_id):
        """Invalidate all cache entries for a product"""
        pattern = f'product:{product_id}:*'
        for key in self.redis.scan_iter(pattern):
            self.redis.delete(key)
```

---

## 6. Data Flow Patterns

### 6.1 Order Processing Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    ORDER PROCESSING DATA FLOW                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Customer Order          API Request          Order Created             │
│  ──────────────          ───────────          ─────────────             │
│       │                       │                     │                    │
│       ▼                       ▼                     ▼                    │
│  ┌─────────┐            ┌──────────┐        ┌──────────┐                │
│  │ Next.js │ ────────►  │  Odoo    │ ─────► │  Sale    │                │
│  │ Frontend│            │  API     │        │  Order   │                │
│  └─────────┘            └──────────┘        └────┬─────┘                │
│                                                  │                       │
│  ┌──────────────┐    ┌────────────┐    ┌────────┴────────┐              │
│  │ Notification │◄───│  Payment   │◄───│  Confirm Order  │              │
│  │   Service    │    │  Gateway   │    │                 │              │
│  └──────────────┘    └────────────┘    └────────┬────────┘              │
│                                                 │                        │
│  ┌──────────┐   ┌──────────┐   ┌───────────────┴────────┐               │
│  │ Inventory│◄──│ Courier  │◄──│   Reserve Stock        │               │
│  │   Sync   │   │  Order   │   │   Create Picking       │               │
│  └──────────┘   └──────────┘   └────────────────────────┘               │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Inventory Sync Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    INVENTORY SYNCHRONIZATION FLOW                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Stock Change          Event Triggered          Queue Job               │
│  ───────────           ───────────────          ────────                │
│       │                       │                     │                    │
│       ▼                       ▼                     ▼                    │
│  ┌──────────┐           ┌──────────┐         ┌──────────┐               │
│  │  Stock   │ ────────► │  Event   │ ──────► │  Celery  │               │
│  │  Move    │           │  Bus     │         │  Queue   │               │
│  └──────────┘           └──────────┘         └────┬─────┘               │
│                                                   │                      │
│                           ┌───────────────────────┼──────────┐          │
│                           │                       │          │          │
│                           ▼                       ▼          ▼          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                    SYNC ORCHESTRATOR                              │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐         │  │
│  │  │ Rokomari │  │Foodpanda │  │  Othoba  │  │  Chaldal │         │  │
│  │  │  Sync    │  │  Sync    │  │   Sync   │  │   Sync   │         │  │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘         │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 7. Security Architecture

### 7.1 Authentication & Authorization

```python
# security/api_auth.py
from odoo import http
from odoo.http import request
import jwt
import time

class APIAuthenticator:
    """JWT-based API authentication"""
    
    def __init__(self, secret_key):
        self.secret_key = secret_key
    
    def generate_token(self, user_id, expires_in=3600):
        """Generate JWT token for user"""
        payload = {
            'user_id': user_id,
            'exp': time.time() + expires_in,
            'iat': time.time(),
        }
        return jwt.encode(payload, self.secret_key, algorithm='HS256')
    
    def verify_token(self, token):
        """Verify and decode JWT token"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None


# decorators/auth_required.py
def auth_required(func):
    """Decorator to require authentication for API endpoints"""
    def wrapper(self, *args, **kwargs):
        auth_header = request.httprequest.headers.get('Authorization')
        
        if not auth_header or not auth_header.startswith('Bearer '):
            return request.make_json_response({
                'success': False,
                'error': 'Missing or invalid authorization header'
            }, status=401)
        
        token = auth_header.split(' ')[1]
        authenticator = APIAuthenticator(request.env['ir.config_parameter'].sudo().get_param('jwt.secret'))
        payload = authenticator.verify_token(token)
        
        if not payload:
            return request.make_json_response({
                'success': False,
                'error': 'Invalid or expired token'
            }, status=401)
        
        # Set current user
        request.uid = payload['user_id']
        
        return func(self, *args, **kwargs)
    
    return wrapper
```

### 7.2 Webhook Security

```python
# security/webhook_validator.py
import hmac
import hashlib

class WebhookValidator:
    """Validate incoming webhooks using HMAC signatures"""
    
    @staticmethod
    def validate_bkash_webhook(payload, signature, secret):
        """Validate bKash webhook signature"""
        expected_signature = hmac.new(
            secret.encode(),
            payload.encode(),
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(expected_signature, signature)
    
    @staticmethod
    def validate_sslcommerz_webhook(payload, signature, secret):
        """Validate SSLCommerz webhook signature"""
        expected_signature = hmac.new(
            secret.encode(),
            payload.encode(),
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(expected_signature, signature)
```

---

## 8. Scalability Considerations

### 8.1 Database Optimization

```python
# Database index recommendations
# Add to models/__init__.py or migration scripts

class DatabaseOptimizer:
    """Database optimization utilities"""
    
    @api.model
    def create_indexes(self):
        """Create performance indexes"""
        self.env.cr.execute("""
            -- Product search indexes
            CREATE INDEX IF NOT EXISTS idx_product_template_website_published 
            ON product_template(website_published) WHERE website_published = true;
            
            -- Order indexes
            CREATE INDEX IF NOT EXISTS idx_sale_order_ecommerce_channel 
            ON sale_order(ecommerce_channel) WHERE ecommerce_channel IS NOT NULL;
            
            CREATE INDEX IF NOT EXISTS idx_sale_order_external_order_id 
            ON sale_order(external_order_id) WHERE external_order_id IS NOT NULL;
            
            -- Inventory sync indexes
            CREATE INDEX IF NOT EXISTS idx_inventory_sync_log_status 
            ON inventory_sync_log(sync_status) WHERE sync_status = 'pending';
            
            -- Payment indexes
            CREATE INDEX IF NOT EXISTS idx_payment_transaction_status 
            ON payment_transaction(state) WHERE state IN ('pending', 'authorized');
        """)
```

### 8.2 Caching Strategy

```python
# caching/product_cache.py
class ProductCacheManager:
    """Multi-layer caching for product data"""
    
    CACHE_VERSION = 'v1'
    
    def get_product_cache_key(self, product_id):
        """Generate cache key for product"""
        return f'product:{self.CACHE_VERSION}:{product_id}'
    
    def get_cached_product(self, product_id):
        """Get product from cache or database"""
        cache_key = self.get_product_cache_key(product_id)
        
        # Try Redis cache
        cached = self.redis.get(cache_key)
        if cached:
            return json.loads(cached)
        
        # Fetch from database
        product = self.env['product.template'].sudo().browse(product_id)
        if not product.exists():
            return None
        
        data = self._serialize_product(product)
        
        # Cache for 5 minutes
        self.redis.setex(cache_key, 300, json.dumps(data))
        
        return data
    
    def invalidate_product_cache(self, product_id):
        """Invalidate all cache entries for product"""
        cache_key = self.get_product_cache_key(product_id)
        self.redis.delete(cache_key)
        
        # Also invalidate list caches
        for key in self.redis.scan_iter(f'product:list:*'):
            self.redis.delete(key)
```

---

## 9. Development Guidelines

### 9.1 Module Development Checklist

- [ ] Module manifest with proper metadata
- [ ] Security files (ir.model.access.csv, security rules)
- [ ] Model definitions with proper field types
- [ ] API controllers with error handling
- [ ] Unit tests (≥80% coverage)
- [ ] Demo data for testing
- [ ] Bangla translations (i18n/bn.po)
- [ ] Documentation strings (docstrings)
- [ ] Migration scripts (if needed)

### 9.2 Code Organization Standards

```
# File naming conventions
models/
  ├── __init__.py              # Import all models
  ├── product_template.py      # Product extensions
  ├── sale_order.py            # Order extensions
  ├── res_partner.py           # Customer extensions
  └── <feature>.py             # Feature-specific models

controllers/
  ├── __init__.py
  ├── main.py                  # Main website controllers
  ├── api_<resource>.py        # REST API controllers
  └── webhook_<service>.py     # Webhook handlers

views/
  ├── <model>_views.xml        # Model views
  ├── <model>_menus.xml        # Menu items
  └── <feature>_config.xml     # Configuration views
```

### 9.3 Testing Strategy

```python
# tests/test_sale_order.py
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError

class TestSaleOrder(TransactionCase):
    """Test cases for e-commerce sale orders"""
    
    def setUp(self):
        super().setUp()
        self.SaleOrder = self.env['sale.order']
        self.partner = self.env.ref('base.res_partner_1')
        self.product = self.env.ref('product.product_product_1')
    
    def test_ecommerce_order_creation(self):
        """Test creating an e-commerce order"""
        order = self.SaleOrder.create({
            'partner_id': self.partner.id,
            'ecommerce_channel': 'd2c',
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 2,
            })]
        })
        
        self.assertEqual(order.ecommerce_channel, 'd2c')
        self.assertTrue(order.name.startswith('S'))
    
    def test_external_order_duplicate_detection(self):
        """Test duplicate external order detection"""
        # Create first order
        order1 = self.SaleOrder.create({
            'partner_id': self.partner.id,
            'ecommerce_channel': 'rokomari',
            'external_order_id': 'ROK-12345',
        })
        
        # Try to create duplicate
        with self.assertRaises(ValidationError):
            self.SaleOrder.create({
                'partner_id': self.partner.id,
                'ecommerce_channel': 'rokomari',
                'external_order_id': 'ROK-12345',
            })
```

---

## 10. Appendix

### 10.1 Module Dependencies Graph

```
sd_ecommerce_website
├── sd_payment_bd
├── sd_courier_integration
└── sd_inventory_sync

sd_marketplace_integration
├── sd_payment_bd
├── sd_courier_integration
└── sd_inventory_sync

sd_payment_bd
└── base

sd_courier_integration
└── delivery

sd_inventory_sync
└── stock
```

### 10.2 Environment Configuration

```python
# config/development.py
ODOO_CONFIG = {
    'db_host': 'localhost',
    'db_port': 5432,
    'db_name': 'smart_distribution_dev',
    'db_user': 'odoo',
    'db_password': 'odoo',
    'addons_path': '/opt/odoo/addons,/opt/odoo/custom_addons',
    'admin_passwd': 'admin',
    'limit_time_cpu': 600,
    'limit_time_real': 1200,
}

REDIS_CONFIG = {
    'host': 'localhost',
    'port': 6379,
    'db': 0,
    'decode_responses': True,
}

CELERY_CONFIG = {
    'broker_url': 'redis://localhost:6379/1',
    'result_backend': 'redis://localhost:6379/2',
    'timezone': 'Asia/Dhaka',
}
```

### 10.3 Glossary

| Term | Definition |
|------|------------|
| D2C | Direct-to-Consumer |
| ORM | Object-Relational Mapping |
| API | Application Programming Interface |
| Webhook | HTTP callback for real-time notifications |
| SKU | Stock Keeping Unit |
| FEFO | First-Expired-First-Out |
| COD | Cash on Delivery |
| TTL | Time To Live (cache expiration) |

### 10.4 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Odoo Custom Modules Architecture Document*
