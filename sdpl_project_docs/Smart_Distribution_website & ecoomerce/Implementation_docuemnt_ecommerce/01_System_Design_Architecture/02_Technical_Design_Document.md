# Technical Design Document (TDD)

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
3. [System Overview](#3-system-overview)
4. [Detailed Design](#4-detailed-design)
5. [Component Specifications](#5-component-specifications)
6. [Interface Specifications](#6-interface-specifications)
7. [Data Design](#7-data-design)
8. [Security Design](#8-security-design)
9. [Performance Design](#9-performance-design)
10. [Error Handling](#10-error-handling)
11. [Testing Strategy](#11-testing-strategy)
12. [Appendices](#12-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This Technical Design Document provides detailed technical specifications for the Smart Distribution E-Commerce system, describing how the system will be built to satisfy the requirements defined in the Business Requirements Document (BRD).

### 1.2 Scope

This document covers:
- Detailed component designs
- Interface specifications
- Data structures and algorithms
- Security mechanisms
- Performance optimizations
- Error handling strategies

### 1.3 Technical Stack Summary

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    TECHNICAL STACK OVERVIEW                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  FRONTEND LAYER                                                          │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  Next.js 14.2    │ React 18.3     │ TypeScript 5.4 │ Tailwind 3.4 │  │
│  │  Zustand 4.5     │ React Query 5  │ Next-Auth 5    │ Shadcn/ui    │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  BACKEND LAYER                                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  Odoo 19 CE      │ Python 3.11    │ Celery 5.3     │ Redis 7.2    │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  DATA LAYER                                                              │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  PostgreSQL 15.6 │ Redis 7.2      │ PgBouncer      │ Object Store │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  INTEGRATION LAYER                                                       │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  REST APIs       │ Webhooks       │ OAuth 2.0      │ HMAC Auth    │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Introduction

### 2.1 Document Purpose

The TDD serves as the primary reference for developers implementing the system, providing:
- Low-level design decisions
- Coding standards and patterns
- Integration specifications
- Performance requirements

### 2.2 Target Audience

- Development Team
- Technical Architects
- QA Engineers
- DevOps Engineers
- Security Reviewers

### 2.3 Definitions

See System Architecture Document (SAD) for complete glossary.

---

## 3. System Overview

### 3.1 System Context

The Smart Distribution E-Commerce system operates within the following ecosystem:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      SYSTEM CONTEXT DIAGRAM                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                              ┌───────────┐                              │
│                              │  Customer │                              │
│                              └─────┬─────┘                              │
│                                    │                                     │
│                                    ▼                                     │
│  ┌─────────────┐           ┌───────────────┐          ┌─────────────┐   │
│  │  Rokomari   │◄─────────►│               │◄────────►│   Pathao    │   │
│  │   .com      │  API      │  Smart Dist   │   API    │   Courier   │   │
│  └─────────────┘           │  E-Commerce   │          └─────────────┘   │
│                            │    System     │                            │
│  ┌─────────────┐           │               │          ┌─────────────┐   │
│  │  Foodpanda  │◄─────────►│   ┌───────┐   │◄────────►│    Redx     │   │
│  │             │  Webhook  │   │ Odoo  │   │   API    │   Courier   │   │
│  └─────────────┘           │   │  19   │   │          └─────────────┘   │
│                            │   └───┬───┘   │                            │
│  ┌─────────────┐           │       │       │          ┌─────────────┐   │
│  │   Othoba    │◄─────────►│       ▼       │◄────────►│    bKash    │   │
│  │    .com     │  API      │  PostgreSQL   │   API    │   Payment   │   │
│  └─────────────┘           │    + Redis    │          └─────────────┘   │
│                            │               │                            │
│  ┌─────────────┐           │               │          ┌─────────────┐   │
│  │   Chaldal   │◄─────────►│               │◄────────►│    Nagad    │   │
│  │    .com     │  API      │               │   API    │   Payment   │   │
│  └─────────────┘           └───────────────┘          └─────────────┘   │
│                                                                   │     │
│                                                              ┌────┴───┐ │
│                                                              │SSLCom- │ │
│                                                              │ merz   │ │
│                                                              └────────┘ │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 3.2 System Decomposition

The system is decomposed into the following major subsystems:

| Subsystem | Description | Technology |
|-----------|-------------|------------|
| **Frontend** | D2C Website and Admin Portal | Next.js 14, React 18 |
| **API Gateway** | RESTful API interface | Odoo Controllers |
| **Core Services** | Business logic and workflows | Odoo Models |
| **Integration Layer** | External system connectors | Python/Celery |
| **Data Layer** | Persistence and caching | PostgreSQL, Redis |

---

## 4. Detailed Design

### 4.1 Frontend Architecture

#### 4.1.1 Next.js Application Structure

```typescript
// File: frontend/src/app/layout.tsx
// Purpose: Root layout with providers

import { Inter } from 'next/font/google';
import { Providers } from '@/components/providers';
import { Navbar } from '@/components/layout/navbar';
import { Footer } from '@/components/layout/footer';
import './globals.css';

const inter = Inter({ subsets: ['latin'] });

export const metadata = {
  title: 'Smart Distribution - Premium FMCG Products',
  description: 'Bangladesh\'s trusted source for baby care, household, and food products',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <Providers>
          <Navbar />
          <main className="min-h-screen">{children}</main>
          <Footer />
        </Providers>
      </body>
    </html>
  );
}
```

#### 4.1.2 State Management with Zustand

```typescript
// File: frontend/src/lib/stores/cart-store.ts
// Purpose: Shopping cart state management

import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { CartItem, Product } from '@/types';

interface CartState {
  items: CartItem[];
  addItem: (product: Product, quantity: number) => void;
  removeItem: (productId: string) => void;
  updateQuantity: (productId: string, quantity: number) => void;
  clearCart: () => void;
  getTotalItems: () => number;
  getTotalPrice: () => number;
}

export const useCartStore = create<CartState>()(
  persist(
    (set, get) => ({
      items: [],
      
      addItem: (product, quantity) => {
        const { items } = get();
        const existingItem = items.find(item => item.product.id === product.id);
        
        if (existingItem) {
          set({
            items: items.map(item =>
              item.product.id === product.id
                ? { ...item, quantity: item.quantity + quantity }
                : item
            ),
          });
        } else {
          set({ items: [...items, { product, quantity }] });
        }
      },
      
      removeItem: (productId) => {
        set({ items: get().items.filter(item => item.product.id !== productId) });
      },
      
      updateQuantity: (productId, quantity) => {
        if (quantity <= 0) {
          get().removeItem(productId);
          return;
        }
        set({
          items: get().items.map(item =>
            item.product.id === productId ? { ...item, quantity } : item
          ),
        });
      },
      
      clearCart: () => set({ items: [] }),
      
      getTotalItems: () => {
        return get().items.reduce((total, item) => total + item.quantity, 0);
      },
      
      getTotalPrice: () => {
        return get().items.reduce(
          (total, item) => total + item.product.price * item.quantity,
          0
        );
      },
    }),
    {
      name: 'smart-distribution-cart',
    }
  )
);
```

#### 4.1.3 API Client Configuration

```typescript
// File: frontend/src/lib/api/client.ts
// Purpose: Centralized API client with error handling

import axios, { AxiosError, AxiosInstance, AxiosRequestConfig } from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'https://api.smartdistributionbd.com';

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor for auth token
    this.client.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('auth_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          // Redirect to login
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  async get<T>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.get<T>(url, config);
    return response.data;
  }

  async post<T>(url: string, data?: unknown, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.post<T>(url, data, config);
    return response.data;
  }

  async put<T>(url: string, data?: unknown, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.put<T>(url, data, config);
    return response.data;
  }

  async delete<T>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.delete<T>(url, config);
    return response.data;
  }
}

export const apiClient = new ApiClient();
```

### 4.2 Backend Architecture

#### 4.2.1 Odoo Model Design Pattern

```python
# File: odoo-addons/sd_ecommerce_website/models/product_template.py
# Purpose: Product template extensions for e-commerce

from odoo import models, fields, api
from odoo.tools import float_compare


class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    # E-commerce specific fields
    website_published = fields.Boolean(
        string='Published on Website',
        default=False,
        help='If checked, product is visible on D2C website',
        index=True
    )
    
    website_slug = fields.Char(
        string='URL Slug',
        help='SEO-friendly URL slug for product page',
        index=True
    )
    
    website_description = fields.Html(
        string='Website Description',
        help='Rich description for product page',
        sanitize=True
    )
    
    website_short_description = fields.Text(
        string='Short Description',
        help='Brief description for product listings',
        size=500
    )
    
    # SEO fields
    meta_title = fields.Char(string='Meta Title', size=70)
    meta_description = fields.Text(string='Meta Description', size=160)
    meta_keywords = fields.Char(string='Meta Keywords')
    
    # Ratings and reviews
    rating_avg = fields.Float(
        string='Average Rating',
        compute='_compute_rating_stats',
        store=True,
        digits=(2, 1)
    )
    rating_count = fields.Integer(
        string='Review Count',
        compute='_compute_rating_stats',
        store=True
    )
    
    # Multi-channel pricing
    channel_prices = fields.One2many(
        'ecommerce.channel.price',
        'product_tmpl_id',
        string='Channel-Specific Prices'
    )
    
    @api.depends('product_rating_ids.rating')
    def _compute_rating_stats(self):
        """Compute average rating and review count."""
        for product in self:
            reviews = product.product_rating_ids.filtered(lambda r: r.state == 'approved')
            if reviews:
                product.rating_avg = sum(reviews.mapped('rating')) / len(reviews)
                product.rating_count = len(reviews)
            else:
                product.rating_avg = 0.0
                product.rating_count = 0
    
    @api.model
    def get_ecommerce_products(self, domain=None, limit=80, offset=0, order=None):
        """
        Optimized method to fetch products for e-commerce display.
        
        Args:
            domain: Search domain
            limit: Maximum records to return
            offset: Pagination offset
            order: Sort order
            
        Returns:
            List of product dictionaries
        """
        if domain is None:
            domain = []
        
        domain.extend([
            ('website_published', '=', True),
            ('sale_ok', '=', True),
            ('qty_available', '>', 0)
        ])
        
        products = self.search(domain, limit=limit, offset=offset, order=order)
        
        return [{
            'id': p.id,
            'name': p.name,
            'slug': p.website_slug or f'product-{p.id}',
            'sku': p.default_code,
            'price': p.list_price,
            'list_price': p.list_price,
            'image_url': p.get_image_url(),
            'rating': p.rating_avg,
            'review_count': p.rating_count,
            'in_stock': p.qty_available > 0,
            'category': p.categ_id.name if p.categ_id else None,
        } for p in products]
    
    def get_image_url(self):
        """Generate public URL for product image."""
        self.ensure_one()
        if self.image_1920:
            return f'/web/image/product.template/{self.id}/image_1920'
        return '/static/img/placeholder.png'
```

#### 4.2.2 API Controller Pattern

```python
# File: odoo-addons/sd_ecommerce_website/controllers/product_api.py
# Purpose: REST API endpoints for product catalog

from odoo import http
from odoo.http import request
import json
from typing import List, Dict, Any


class ProductAPI(http.Controller):
    """REST API for product catalog operations."""
    
    @http.route('/api/v1/products', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_products(self, **kwargs):
        """
        Get paginated list of published products.
        
        Query Parameters:
            - category (int): Filter by category ID
            - search (str): Search term
            - min_price (float): Minimum price filter
            - max_price (float): Maximum price filter
            - sort (str): Sort field (price_asc, price_desc, newest, popular)
            - limit (int): Items per page (default: 20, max: 100)
            - offset (int): Pagination offset
            
        Returns:
            JSON with products array and pagination metadata
        """
        try:
            # Parse parameters
            domain = self._build_product_domain(kwargs)
            limit = min(int(kwargs.get('limit', 20)), 100)
            offset = int(kwargs.get('offset', 0))
            order = self._build_sort_order(kwargs.get('sort', 'newest'))
            
            # Get products
            Product = request.env['product.template'].sudo()
            total_count = Product.search_count(domain)
            products = Product.search(domain, limit=limit, offset=offset, order=order)
            
            # Serialize response
            response_data = {
                'success': True,
                'data': {
                    'products': [self._serialize_product(p) for p in products],
                    'pagination': {
                        'total': total_count,
                        'limit': limit,
                        'offset': offset,
                        'has_more': (offset + limit) < total_count
                    }
                }
            }
            
            return request.make_json_response(response_data)
            
        except Exception as e:
            return request.make_json_response({
                'success': False,
                'error': str(e)
            }, status=500)
    
    @http.route('/api/v1/products/<string:slug>', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_product_detail(self, slug, **kwargs):
        """
        Get detailed product information by slug.
        
        Args:
            slug: Product URL slug
            
        Returns:
            JSON with complete product details
        """
        try:
            Product = request.env['product.template'].sudo()
            product = Product.search([
                ('website_slug', '=', slug),
                ('website_published', '=', True)
            ], limit=1)
            
            if not product:
                return request.make_json_response({
                    'success': False,
                    'error': 'Product not found'
                }, status=404)
            
            response_data = {
                'success': True,
                'data': self._serialize_product_detail(product)
            }
            
            return request.make_json_response(response_data)
            
        except Exception as e:
            return request.make_json_response({
                'success': False,
                'error': str(e)
            }, status=500)
    
    def _build_product_domain(self, params: Dict[str, Any]) -> List:
        """Build search domain from query parameters."""
        domain = [
            ('website_published', '=', True),
            ('sale_ok', '=', True)
        ]
        
        # Category filter
        if params.get('category'):
            domain.append(('public_categ_ids', 'in', [int(params['category'])]))
        
        # Search term
        if params.get('search'):
            search_term = params['search']
            domain.extend(['|', '|',
                ('name', 'ilike', search_term),
                ('website_short_description', 'ilike', search_term),
                ('default_code', 'ilike', search_term)
            ])
        
        # Price range
        if params.get('min_price'):
            domain.append(('list_price', '>=', float(params['min_price'])))
        if params.get('max_price'):
            domain.append(('list_price', '<=', float(params['max_price'])))
        
        return domain
    
    def _build_sort_order(self, sort: str) -> str:
        """Convert sort parameter to Odoo order string."""
        sort_map = {
            'price_asc': 'list_price ASC',
            'price_desc': 'list_price DESC',
            'newest': 'create_date DESC',
            'popular': 'sales_count DESC',
            'name': 'name ASC'
        }
        return sort_map.get(sort, 'create_date DESC')
    
    def _serialize_product(self, product) -> Dict:
        """Serialize product for listing."""
        return {
            'id': product.id,
            'name': product.name,
            'slug': product.website_slug or f'product-{product.id}',
            'sku': product.default_code,
            'price': product.list_price,
            'list_price': product.list_price,
            'currency': 'BDT',
            'image_url': product.get_image_url(),
            'thumbnail_url': f'/web/image/product.template/{product.id}/image_256',
            'rating': product.rating_avg,
            'review_count': product.rating_count,
            'in_stock': product.qty_available > 0,
            'stock_quantity': int(product.qty_available) if product.qty_available > 0 else 0,
            'category': {
                'id': product.categ_id.id,
                'name': product.categ_id.name
            } if product.categ_id else None,
        }
    
    def _serialize_product_detail(self, product) -> Dict:
        """Serialize product with full details."""
        base = self._serialize_product(product)
        base.update({
            'description': product.website_description or product.description_sale,
            'short_description': product.website_short_description,
            'meta_title': product.meta_title or product.name,
            'meta_description': product.meta_description,
            'images': [
                f'/web/image/product.template/{product.id}/image_1920',
                # Additional images from product_image_ids
            ] + [f'/web/image/product.image/{img.id}/image_1920' 
                 for img in product.product_template_image_ids],
            'specifications': self._get_product_specs(product),
            'related_products': [self._serialize_product(p) 
                                for p in product.alternative_product_ids[:4]],
        })
        return base
    
    def _get_product_specs(self, product) -> List[Dict]:
        """Extract product specifications."""
        specs = []
        if product.weight:
            specs.append({'name': 'Weight', 'value': f'{product.weight} kg'})
        if product.volume:
            specs.append({'name': 'Volume', 'value': f'{product.volume} m³'})
        # Add custom attribute values
        for attr_value in product.attribute_line_ids:
            specs.append({
                'name': attr_value.attribute_id.name,
                'value': ', '.join(v.name for v in attr_value.value_ids)
            })
        return specs
```

### 4.3 Integration Layer Design

#### 4.3.1 Base Connector Pattern

```python
# File: odoo-addons/sd_marketplace_integration/models/base_connector.py
# Purpose: Abstract base class for all marketplace connectors

from abc import ABC, abstractmethod
from odoo import models, fields, api
from odoo.exceptions import UserError
import logging
import hashlib
import json
from typing import Dict, List, Optional
from datetime import datetime

_logger = logging.getLogger(__name__)


class BaseMarketplaceConnector(models.AbstractModel, ABC):
    """
    Abstract base class for all marketplace connectors.
    
    Provides common functionality:
    - Order import/normalization
    - Customer matching/creation
    - Inventory sync
    - Error handling & retry logic
    - API authentication
    """
    
    _name = 'marketplace.base.connector'
    _description = 'Base Marketplace Connector'
    
    # Configuration fields
    name = fields.Char(string='Connector Name', required=True)
    active = fields.Boolean(default=True)
    
    # API Configuration
    api_base_url = fields.Char(string='API Base URL', required=True)
    api_key = fields.Char(string='API Key')
    api_secret = fields.Char(string='API Secret')
    auth_type = fields.Selection([
        ('api_key', 'API Key'),
        ('oauth2', 'OAuth 2.0'),
        ('bearer', 'Bearer Token'),
        ('hmac', 'HMAC Signature')
    ], string='Authentication Type', default='api_key')
    
    # Sync Configuration
    sync_frequency = fields.Integer(
        string='Sync Frequency (minutes)',
        default=15,
        help='How often to poll for new orders'
    )
    last_sync_time = fields.Datetime(string='Last Sync Time')
    sync_enabled = fields.Boolean(string='Sync Enabled', default=True)
    
    # Statistics
    sync_success_count = fields.Integer(default=0)
    sync_failure_count = fields.Integer(default=0)
    
    @abstractmethod
    def import_orders(self, from_date: Optional[datetime] = None) -> List[Dict]:
        """
        Import orders from marketplace.
        
        Args:
            from_date: Only import orders after this date
            
        Returns:
            List of normalized order dictionaries
        """
        pass
    
    @abstractmethod
    def update_order_status(self, external_order_id: str, status: str) -> bool:
        """
        Push order status update to marketplace.
        
        Args:
            external_order_id: Order ID on marketplace
            status: New status to set
            
        Returns:
            True if successful
        """
        pass
    
    @abstractmethod
    def sync_inventory(self, product_ids: Optional[List[int]] = None) -> Dict:
        """
        Push inventory updates to marketplace.
        
        Args:
            product_ids: Specific products to sync (None = all)
            
        Returns:
            Sync result statistics
        """
        pass
    
    def normalize_order(self, raw_order: Dict) -> Dict:
        """
        Convert platform-specific order to standard format.
        
        Args:
            raw_order: Raw order data from marketplace API
            
        Returns:
            Normalized order dictionary
        """
        return {
            'external_id': self._get_external_id(raw_order),
            'external_order_number': self._get_order_number(raw_order),
            'order_date': self._parse_date(self._get_order_date(raw_order)),
            'customer': self._extract_customer(raw_order),
            'items': self._extract_items(raw_order),
            'shipping_address': self._extract_shipping(raw_order),
            'billing_address': self._extract_billing(raw_order),
            'payment_method': self._extract_payment_method(raw_order),
            'payment_status': self._extract_payment_status(raw_order),
            'total_amount': self._extract_total(raw_order),
            'shipping_cost': self._extract_shipping_cost(raw_order),
            'discount_amount': self._extract_discount(raw_order),
            'currency': self._extract_currency(raw_order),
            'notes': self._extract_notes(raw_order),
            'raw_data': raw_order  # Keep original for reference
        }
    
    def create_sale_order(self, normalized_order: Dict) -> models.Model:
        """
        Create Odoo sale.order from normalized order data.
        
        Args:
            normalized_order: Normalized order dictionary
            
        Returns:
            Created sale.order record
            
        Raises:
            UserError: If validation fails
        """
        self.ensure_one()
        
        # Check for duplicate
        if self._is_duplicate_order(normalized_order['external_id']):
            _logger.info(f"Duplicate order skipped: {normalized_order['external_id']}")
            return None
        
        # Match or create customer
        partner = self._match_or_create_customer(normalized_order['customer'])
        
        # Validate stock availability
        insufficient_items = []
        for item in normalized_order['items']:
            product = self._get_product_by_sku(item['sku'])
            if not product:
                insufficient_items.append(f"Product not found: {item['sku']}")
            elif product.qty_available < item['quantity']:
                insufficient_items.append(
                    f"Insufficient stock for {item['sku']} "
                    f"(available: {product.qty_available}, required: {item['quantity']})"
                )
        
        if insufficient_items:
            raise UserError("Stock validation failed:\n" + "\n".join(insufficient_items))
        
        # Create sale order
        order_vals = {
            'partner_id': partner.id,
            'ecommerce_channel': self._get_channel_code(),
            'external_order_id': normalized_order['external_id'],
            'external_order_number': normalized_order['external_order_number'],
            'date_order': normalized_order['order_date'],
            'order_line': [(0, 0, {
                'product_id': self._get_product_by_sku(item['sku']).id,
                'product_uom_qty': item['quantity'],
                'price_unit': item['unit_price'],
                'name': item.get('name', self._get_product_by_sku(item['sku']).name),
            }) for item in normalized_order['items']],
            'note': normalized_order.get('notes', ''),
        }
        
        order = self.env['sale.order'].sudo().create(order_vals)
        
        # Log the import
        self.env['ecommerce.marketplace.order'].sudo().create({
            'marketplace_id': self.id,
            'external_order_id': normalized_order['external_id'],
            'odoo_sale_order_id': order.id,
            'order_data': json.dumps(normalized_order['raw_data']),
            'status': 'imported',
            'import_date': datetime.now(),
        })
        
        _logger.info(f"Created order {order.name} from {self.name}")
        
        # Auto-confirm if configured
        if self.env['ir.config_parameter'].sudo().get_param(
            'ecommerce.auto_confirm_orders', 'true'
        ) == 'true':
            order.action_confirm()
        
        return order
    
    def _match_or_create_customer(self, customer_data: Dict) -> models.Model:
        """
        Match customer by phone or create new.
        
        In Bangladesh, phone number is the primary identifier.
        """
        Partner = self.env['res.partner'].sudo()
        
        # Normalize phone number
        phone = self._normalize_phone(customer_data.get('phone', ''))
        email = customer_data.get('email', '').lower().strip()
        
        # Try phone match first (primary key in BD)
        if phone:
            partner = Partner.search([('phone', '=', phone)], limit=1)
            if not partner:
                partner = Partner.search([('mobile', '=', phone)], limit=1)
            if partner:
                return partner
        
        # Try email match
        if email:
            partner = Partner.search([('email', '=', email)], limit=1)
            if partner:
                # Update phone if not set
                if phone and not partner.phone:
                    partner.phone = phone
                return partner
        
        # Create new customer
        partner_vals = {
            'name': customer_data.get('name', 'Guest Customer'),
            'phone': phone,
            'mobile': phone,
            'email': email,
            'customer_rank': 1,
            'is_company': False,
        }
        
        return Partner.create(partner_vals)
    
    def _normalize_phone(self, phone: str) -> str:
        """Normalize Bangladesh phone number."""
        if not phone:
            return ''
        
        # Remove all non-digit characters
        digits = ''.join(c for c in phone if c.isdigit())
        
        # Handle Bangladesh format
        if digits.startswith('88'):
            digits = digits[2:]
        if digits.startswith('+'):
            digits = digits[1:]
        if digits.startswith('880'):
            digits = digits[3:]
        
        # Ensure it starts with 0
        if not digits.startswith('0') and len(digits) == 10:
            digits = '0' + digits
        
        return digits
    
    def _is_duplicate_order(self, external_order_id: str) -> bool:
        """Check if order already imported."""
        return self.env['ecommerce.marketplace.order'].sudo().search_count([
            ('marketplace_id', '=', self.id),
            ('external_order_id', '=', external_order_id)
        ]) > 0
    
    def _get_product_by_sku(self, sku: str) -> Optional[models.Model]:
        """Get product by SKU."""
        if not sku:
            return None
        return self.env['product.product'].sudo().search([
            ('default_code', '=', sku),
            ('active', '=', True)
        ], limit=1)
    
    # Abstract methods to be implemented by subclasses
    @abstractmethod
    def _get_external_id(self, raw_order: Dict) -> str:
        pass
    
    @abstractmethod
    def _get_order_number(self, raw_order: Dict) -> str:
        pass
    
    @abstractmethod
    def _get_order_date(self, raw_order: Dict) -> str:
        pass
    
    @abstractmethod
    def _extract_customer(self, raw_order: Dict) -> Dict:
        pass
    
    @abstractmethod
    def _extract_items(self, raw_order: Dict) -> List[Dict]:
        pass
    
    @abstractmethod
    def _extract_shipping(self, raw_order: Dict) -> Dict:
        pass
    
    @abstractmethod
    def _extract_billing(self, raw_order: Dict) -> Dict:
        pass
    
    @abstractmethod
    def _extract_payment_method(self, raw_order: Dict) -> str:
        pass
    
    @abstractmethod
    def _extract_payment_status(self, raw_order: Dict) -> str:
        pass
    
    @abstractmethod
    def _extract_total(self, raw_order: Dict) -> float:
        pass
    
    @abstractmethod
    def _extract_shipping_cost(self, raw_order: Dict) -> float:
        pass
    
    @abstractmethod
    def _extract_discount(self, raw_order: Dict) -> float:
        pass
    
    @abstractmethod
    def _extract_currency(self, raw_order: Dict) -> str:
        pass
    
    @abstractmethod
    def _extract_notes(self, raw_order: Dict) -> str:
        pass
    
    @abstractmethod
    def _get_channel_code(self) -> str:
        """Return channel code (e.g., 'rokomari', 'foodpanda')."""
        pass
    
    def _parse_date(self, date_str: str) -> datetime:
        """Parse date string to datetime."""
        if not date_str:
            return datetime.now()
        
        formats = [
            '%Y-%m-%dT%H:%M:%S.%fZ',
            '%Y-%m-%dT%H:%M:%SZ',
            '%Y-%m-%d %H:%M:%S',
            '%Y-%m-%d'
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        
        return datetime.now()
```

---

## 5. Component Specifications

### 5.1 Frontend Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| ProductCard | Display product in grid/list | React, Tailwind |
| ProductGallery | Image gallery with zoom | React, Swiper |
| CartDrawer | Slide-out cart panel | React, Framer Motion |
| CheckoutForm | Multi-step checkout | React Hook Form, Zod |
| SearchBar | Autocomplete search | React, Algolia (optional) |
| FilterSidebar | Product filters | React, URL state |

### 5.2 Backend Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| ProductService | Product CRUD operations | Odoo ORM |
| OrderService | Order processing | Odoo ORM |
| InventoryService | Stock management | Odoo ORM |
| PaymentService | Payment processing | Odoo + API |
| NotificationService | SMS/Email alerts | Celery + APIs |

### 5.3 Integration Components

| Component | Purpose | Protocol |
|-----------|---------|----------|
| RokomariConnector | Rokomari API client | REST API |
| FoodpandaConnector | Foodpanda integration | Webhook + REST |
| OthobaConnector | Othoba API client | REST API |
| ChaldalConnector | Chaldal API client | REST API |
| bKashGateway | bKash payment | REST API |
| PathaoCourier | Pathao delivery | REST API |

---

## 6. Interface Specifications

### 6.1 REST API Endpoints

#### Product Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | /api/v1/products | List products | Public |
| GET | /api/v1/products/{slug} | Product detail | Public |
| GET | /api/v1/categories | List categories | Public |
| GET | /api/v1/categories/{id}/products | Category products | Public |

#### Order Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | /api/v1/orders | Create order | User |
| GET | /api/v1/orders/{id} | Order detail | User |
| GET | /api/v1/orders | List user orders | User |
| PUT | /api/v1/orders/{id}/cancel | Cancel order | User |

#### Customer Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | /api/v1/auth/login | Login | Public |
| POST | /api/v1/auth/register | Register | Public |
| POST | /api/v1/auth/otp | Send OTP | Public |
| GET | /api/v1/customer/profile | Get profile | User |
| PUT | /api/v1/customer/profile | Update profile | User |
| GET | /api/v1/customer/addresses | List addresses | User |
| POST | /api/v1/customer/addresses | Add address | User |

### 6.2 Webhook Endpoints

| Method | Endpoint | Source | Purpose |
|--------|----------|--------|---------|
| POST | /api/webhook/foodpanda/order | Foodpanda | New order notification |
| POST | /api/webhook/foodpanda/menu | Foodpanda | Menu sync request |
| POST | /api/webhook/payment/sslcommerz | SSLCommerz | Payment confirmation |
| POST | /api/webhook/courier/pathao | Pathao | Delivery status update |

---

## 7. Data Design

### 7.1 Data Dictionary

See separate Database Design Document for complete data dictionary.

### 7.2 Key Data Structures

```typescript
// Product Type Definition
interface Product {
  id: string;
  name: string;
  slug: string;
  sku: string;
  price: number;
  listPrice: number;
  currency: string;
  description: string;
  shortDescription: string;
  images: string[];
  thumbnailUrl: string;
  rating: number;
  reviewCount: number;
  inStock: boolean;
  stockQuantity: number;
  category: Category;
  attributes: ProductAttribute[];
  relatedProducts: Product[];
}

interface Category {
  id: string;
  name: string;
  slug: string;
  parentId?: string;
  imageUrl?: string;
}

interface CartItem {
  product: Product;
  quantity: number;
}

interface Order {
  id: string;
  orderNumber: string;
  status: 'pending' | 'confirmed' | 'processing' | 'shipped' | 'delivered' | 'cancelled';
  items: OrderItem[];
  subtotal: number;
  shippingCost: number;
  discount: number;
  total: number;
  currency: string;
  shippingAddress: Address;
  billingAddress: Address;
  paymentMethod: string;
  paymentStatus: 'pending' | 'paid' | 'failed' | 'refunded';
  trackingNumber?: string;
  createdAt: string;
}
```

---

## 8. Security Design

### 8.1 Authentication Flow

```
┌─────────┐     ┌──────────┐     ┌──────────┐     ┌─────────┐
│ Client  │────►│ Next.js  │────►│ Odoo API │────►│  DB/    │
│         │     │   API    │     │          │     │  Redis  │
└─────────┘     └──────────┘     └──────────┘     └─────────┘
     │               │               │               │
     │ 1. Login      │               │               │
     │──────────────►│               │               │
     │               │ 2. Validate   │               │
     │               │──────────────►│               │
     │               │               │ 3. Check      │
     │               │               │──────────────►│
     │               │               │               │
     │               │ 4. JWT Token  │               │
     │◄──────────────│◄──────────────│               │
     │               │               │               │
     │ 5. API Call   │               │               │
     │ + Bearer      │               │               │
     │──────────────►│               │               │
     │               │ 6. Validate   │               │
     │               │ Token         │               │
     │               │ (Redis/DB)    │               │
     │               │               │               │
```

### 8.2 Security Controls

| Layer | Control | Implementation |
|-------|---------|----------------|
| Transport | TLS 1.3 | Nginx configuration |
| Authentication | JWT | Next-Auth + Odoo |
| Authorization | RBAC | Odoo groups |
| Input | Validation | Zod schemas |
| Output | Encoding | React XSS protection |
| Data | Encryption | AES-256 for sensitive fields |

---

## 9. Performance Design

### 9.1 Caching Strategy

| Cache Type | TTL | Storage | Invalidation |
|------------|-----|---------|--------------|
| Product Catalog | 1 hour | Redis | Manual/API |
| Product Detail | 30 min | Redis | On update |
| Inventory | 5 min | Redis | On stock change |
| Session | 24 hours | Redis | On logout |
| Search Results | 15 min | Redis | - |
| Static Assets | 1 year | CDN | Hash in filename |

### 9.2 Database Optimization

- Connection pooling with PgBouncer
- Read replicas for reporting queries
- Proper indexing on query fields
- Query result caching
- Materialized views for analytics

---

## 10. Error Handling

### 10.1 Error Categories

| Category | Examples | Response |
|----------|----------|----------|
| Validation | Invalid input | 400 + error details |
| Authentication | Invalid token | 401 + redirect |
| Authorization | No permission | 403 + message |
| Not Found | Resource missing | 404 + suggestions |
| Server Error | Exception | 500 + log ID |

### 10.2 Error Response Format

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid quantity specified",
    "details": {
      "field": "quantity",
      "value": -1,
      "constraint": "must_be_positive"
    },
    "request_id": "req_123456789"
  }
}
```

---

## 11. Testing Strategy

### 11.1 Testing Levels

| Level | Scope | Tools | Coverage Target |
|-------|-------|-------|-----------------|
| Unit | Functions/components | Jest, pytest | 80% |
| Integration | API endpoints | Supertest, pytest | 70% |
| E2E | User workflows | Playwright | Critical paths |
| Performance | Load/stress | k6, Locust | SLA validation |

### 11.2 Test Environments

| Environment | Purpose | Data |
|-------------|---------|------|
| Local | Development | Mock/Sample |
| Staging | Integration | Anonymized prod |
| Production | Live | Production |

---

## 12. Appendices

### 12.1 Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial TDD |

### 12.2 Related Documents

1. System Architecture Document (SAD)
2. Database Design Document
3. API Gateway Design Document
4. Security Architecture Guide

---

**End of Document**

*Smart Distribution E-Commerce Project - Technical Design Document*
