# Comprehensive Technology Stack Document
## Smart Distribution Website & E-Commerce Development Project

**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Marketplace Integration
**Version:** 1.0
**Date:** February 8, 2026
**Status:** Approved
**Budget:** BDT 1.5M - 2.5M
**Timeline:** 20 Weeks

---

## Executive Summary

This document defines the comprehensive technology stack for the Smart Distribution Website & E-Commerce development project - a strategic 20-week initiative to extend the existing Smart Distribution ERP (Odoo 19 CE) with a modern, mobile-first e-commerce platform.

**Business Objective:** Increase e-commerce revenue from 10% to 20% of total company revenue within 12 months of implementation.

**Key Deliverables:**
1. Direct-to-Consumer (D2C) E-Commerce Website (Mobile-first, PWA-enabled)
2. Multi-Channel Marketplace Integration (Rokomari, Foodpanda, Othoba, Chaldal)
3. Payment Gateway Integration (bKash, Nagad, SSLCommerz)
4. Courier Integration (Pathao, Redx)
5. Real-Time Inventory Synchronization (Event-driven, 5-15 minute intervals)

**Project Constraints:**
- **Budget:** BDT 1.5M - 2.5M
- **Timeline:** 20 weeks from kickoff to go-live
- **Platform:** Must use Odoo 19 CE (zero license cost)
- **Market:** Bangladesh-specific (mobile-first, 3G/4G optimization, Bangla support)
- **Performance:** <3 seconds page load on mobile, 99.5% uptime

---

## Table of Contents

1. [System Architecture Overview](#system-architecture-overview)
2. [Frontend Technology Stack](#frontend-technology-stack)
3. [Backend Technology Stack](#backend-technology-stack)
4. [Database & Caching Strategy](#database--caching-strategy)
5. [Integration Layer Architecture](#integration-layer-architecture)
6. [Infrastructure & DevOps](#infrastructure--devops)
7. [Security Stack](#security-stack)
8. [Bangladesh-Specific Technologies](#bangladesh-specific-technologies)
9. [Development Tools & Standards](#development-tools--standards)
10. [Implementation Roadmap](#implementation-roadmap)
11. [Performance & Cost Analysis](#performance--cost-analysis)
12. [Risk Mitigation](#risk-mitigation)
13. [Success Criteria & Verification](#success-criteria--verification)

---

## System Architecture Overview

### High-Level Architecture: Headless Odoo with Modern Frontend

```
┌────────────────────────────────────────────────────────────────┐
│                    SYSTEM ARCHITECTURE                          │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Frontend Layer (Mobile 80% / Desktop 20%)                     │
│  ┌───────────────────────────────────────────────────┐        │
│  │   Next.js 14+ (React 18, TypeScript, Tailwind)    │        │
│  │   • SSR/SSG for SEO optimization                  │        │
│  │   • PWA with offline support                      │        │
│  │   • <3s page load on 3G/4G networks               │        │
│  │   • Mobile-first design (44x44px tap targets)     │        │
│  └─────────────────┬─────────────────────────────────┘        │
│                    │ REST API / JSON-RPC                       │
│                    ↓                                            │
│  Backend Layer (Odoo 19 CE Extensions)                         │
│  ┌───────────────────────────────────────────────────┐        │
│  │   Custom Odoo Modules (Python 3.11)               │        │
│  │   • sd_ecommerce_website (D2C website)            │        │
│  │   • sd_marketplace_integration (multi-channel)    │        │
│  │   • sd_payment_bd (bKash, Nagad, SSLCommerz)      │        │
│  │   • sd_courier_integration (Pathao, Redx)         │        │
│  │   • sd_inventory_sync (real-time stock)           │        │
│  └─────────────────┬─────────────────────────────────┘        │
│                    │                                            │
│  Integration Layer (Message Queue + Webhooks)                  │
│  ┌───────────────────────────────────────────────────┐        │
│  │   Redis 7.x + Celery 5.x                          │        │
│  │   • Async order processing                        │        │
│  │   • Inventory sync jobs (5-15 min intervals)      │        │
│  │   • Webhook handling (Foodpanda real-time)        │        │
│  │   • Email/SMS notifications                       │        │
│  └─────────────────┬─────────────────────────────────┘        │
│                    │                                            │
│  Data Layer                                                     │
│  ┌───────────────────────────────────────────────────┐        │
│  │   PostgreSQL 15.6 (Single DB, logical separation) │        │
│  │   Redis 7.x (Session, cache, message queue)       │        │
│  └───────────────────────────────────────────────────┘        │
│                                                                 │
│  External Integrations                                          │
│  ┌───────────────────────────────────────────────────┐        │
│  │   Marketplaces: Rokomari, Foodpanda, Othoba       │        │
│  │   Payments: bKash, Nagad, SSLCommerz              │        │
│  │   Couriers: Pathao, Redx                          │        │
│  │   Notifications: SSL Wireless (SMS)               │        │
│  └───────────────────────────────────────────────────┘        │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

### Architecture Decision Rationale

**Why Headless Architecture (Next.js + Odoo)?**

| Aspect | Odoo Native Frontend | Headless Next.js Frontend | Decision |
|--------|---------------------|---------------------------|----------|
| **SEO** | Limited, robots.txt blocking | Best-in-class SSR/SSG | ✅ Next.js |
| **Mobile Performance** | ~5-7s load time | <3s load time | ✅ Next.js |
| **PWA Support** | Requires heavy customization | Native support | ✅ Next.js |
| **Developer Experience** | OWL learning curve | Modern React ecosystem | ✅ Next.js |
| **Development Speed** | Faster initial setup | Requires API layer | Balanced |
| **Cost** | Lower (1 team) | Higher (2 teams) | Acceptable |
| **Maintenance** | Single codebase | Separate codebases | Acceptable |

**Conclusion:** Next.js headless frontend provides superior mobile performance, SEO, and PWA capabilities essential for Bangladesh's mobile-first market (80% mobile traffic).

---

## 1. Frontend Technology Stack

### Core Framework: Next.js 14+ (Headless CMS Pattern)

**Strategic Rationale:**
- **SEO Critical:** Current website has robots.txt blocking search engines - Next.js SSR/SSG solves this immediately
- **Mobile Performance:** 80% of Bangladesh e-commerce traffic is mobile - Next.js optimized for <3s load times on 3G/4G
- **PWA Support:** Native Progressive Web App capabilities for offline product browsing and cart persistence
- **Modern Developer Experience:** React ecosystem with TypeScript, extensive component libraries, and tooling

### Frontend Technology Matrix

| Component | Technology | Version | Purpose | Bangladesh-Specific Feature |
|-----------|-----------|---------|---------|------------------------------|
| **Framework** | Next.js | 14.2+ | React framework with SSR/SSG | Image optimization for slow networks |
| **UI Library** | React | 18.3+ | Component-based UI | Touch-optimized components |
| **Language** | TypeScript | 5.4+ | Type safety, reduce errors | - |
| **Styling** | TailwindCSS | 3.4+ | Utility-first CSS | Mobile-first breakpoints |
| **Components** | Shadcn/ui | Latest | Accessible UI components | RTL support for Bangla |
| **State Management** | Zustand | 4.5+ | Global state (cart, user) | Offline cart persistence |
| **Server State** | React Query (TanStack Query) | 5.0+ | API caching, optimistic updates | Network resilience |
| **Authentication** | Next-Auth | 5.0+ | OAuth with Odoo backend | Phone OTP support |
| **Forms** | React Hook Form | 7.50+ | Performance-optimized forms | Minimal re-renders |
| **Validation** | Zod | 3.22+ | Schema validation | Bangla error messages |
| **PWA** | next-pwa | 5.6+ | Service worker, offline | Offline product catalog |
| **SEO** | next-seo | 6.5+ | Meta tags, structured data | Local business schema |
| **Analytics** | Google Analytics 4 | GA4 | User behavior tracking | E-commerce tracking |
| **Internationalization** | next-i18next | 14.0+ | Multi-language support | English + Bangla |
| **Image Optimization** | Next.js Image | Built-in | AVIF/WebP, lazy loading | 3G/4G optimization |
| **Payments** | bKash SDK, Nagad SDK | Latest | Mobile wallet integration | Bangladesh wallets |

### Mobile-First Optimization Strategy

**Bangladesh Network Conditions:**
- Average mobile speed: 10-20 Mbps (4G), 1-5 Mbps (3G)
- Target: <3 seconds page load time on 3G (throttled to 1.5 Mbps)
- Strategy: Aggressive optimization, code splitting, image compression

**Optimization Techniques:**

1. **Image Optimization**
   ```javascript
   // next.config.js
   module.exports = {
     images: {
       domains: ['api.smartdistributionbd.com', 'cdn.smartdistribution.com'],
       formats: ['image/avif', 'image/webp'],
       deviceSizes: [640, 750, 828, 1080, 1200],
       imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
       minimumCacheTTL: 2592000, // 30 days
     },
   };
   ```

2. **Code Splitting & Dynamic Imports**
   ```typescript
   // Lazy load non-critical components
   const ProductReviews = dynamic(() => import('@/components/ProductReviews'), {
     loading: () => <ReviewsSkeleton />,
     ssr: false, // Client-side only
   });
   ```

3. **Font Optimization**
   ```css
   @font-face {
     font-family: 'Inter';
     src: url('/fonts/inter-var.woff2') format('woff2');
     font-weight: 100 900;
     font-display: swap; /* Prevent invisible text */
     font-style: normal;
   }
   ```

4. **Bundle Size Targets**
   - Initial JavaScript bundle: <200KB (gzipped)
   - First Contentful Paint (FCP): <1.8 seconds
   - Largest Contentful Paint (LCP): <2.5 seconds
   - Time to Interactive (TTI): <3.0 seconds

### Progressive Web App (PWA) Configuration

**PWA Features for Bangladesh Market:**
- **Offline Product Browsing:** Cache 200+ product pages
- **Add to Home Screen:** Native app-like icon on phone
- **Push Notifications:** Order updates, promotional offers
- **Background Sync:** Submit orders when connection restored

**Implementation:**

```javascript
// next.config.js with PWA
const withPWA = require('next-pwa')({
  dest: 'public',
  register: true,
  skipWaiting: true,
  disable: process.env.NODE_ENV === 'development',
  runtimeCaching: [
    {
      urlPattern: /^https:\/\/api\.smartdistributionbd\.com\/api\/v1\/products.*/i,
      handler: 'NetworkFirst',
      options: {
        cacheName: 'products-api-cache',
        expiration: {
          maxEntries: 200,
          maxAgeSeconds: 3600, // 1 hour
        },
        networkTimeoutSeconds: 10,
      },
    },
    {
      urlPattern: /^https:\/\/api\.smartdistributionbd\.com\/api\/v1\/categories.*/i,
      handler: 'CacheFirst',
      options: {
        cacheName: 'categories-cache',
        expiration: {
          maxEntries: 50,
          maxAgeSeconds: 86400, // 24 hours
        },
      },
    },
    {
      urlPattern: /\.(?:jpg|jpeg|png|webp|avif)$/i,
      handler: 'CacheFirst',
      options: {
        cacheName: 'image-cache',
        expiration: {
          maxEntries: 100,
          maxAgeSeconds: 2592000, // 30 days
        },
      },
    },
    {
      urlPattern: /^https:\/\/fonts\.googleapis\.com\/.*/i,
      handler: 'CacheFirst',
      options: {
        cacheName: 'google-fonts-cache',
        expiration: {
          maxEntries: 10,
          maxAgeSeconds: 31536000, // 1 year
        },
      },
    },
  ],
});

module.exports = withPWA({
  reactStrictMode: true,
  swcMinify: true,
  compiler: {
    removeConsole: process.env.NODE_ENV === 'production',
  },
});
```

**Offline Cart Persistence:**

```typescript
// lib/cart/useOfflineCart.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';

interface CartState {
  items: CartItem[];
  addItem: (item: CartItem) => void;
  removeItem: (productId: string) => void;
  syncWithServer: () => Promise<void>;
}

export const useCart = create<CartState>()(
  persist(
    (set, get) => ({
      items: [],
      addItem: (item) => set((state) => ({ items: [...state.items, item] })),
      removeItem: (productId) => set((state) => ({
        items: state.items.filter((i) => i.id !== productId),
      })),
      syncWithServer: async () => {
        if (navigator.onLine) {
          const { items } = get();
          await fetch('/api/cart/sync', {
            method: 'POST',
            body: JSON.stringify({ items }),
          });
        }
      },
    }),
    {
      name: 'cart-storage',
      storage: createJSONStorage(() => localStorage),
    }
  )
);
```

### SEO Optimization Strategy

**Current Issue:** Website has robots.txt blocking all search engines
**Solution:** Next.js SSR/SSG with comprehensive SEO optimization

**SEO Implementation:**

1. **Meta Tags & Open Graph**
   ```typescript
   // pages/products/[slug].tsx
   import { NextSeo, ProductJsonLd } from 'next-seo';

   export default function ProductPage({ product }) {
     return (
       <>
         <NextSeo
           title={`${product.name} - Smart Distribution`}
           description={product.description}
           canonical={`https://shop.smartdistributionbd.com/products/${product.slug}`}
           openGraph={{
             type: 'product',
             url: `https://shop.smartdistributionbd.com/products/${product.slug}`,
             title: product.name,
             description: product.description,
             images: [
               {
                 url: product.image_url,
                 width: 800,
                 height: 600,
                 alt: product.name,
               },
             ],
             product: {
               price: { amount: product.price, currency: 'BDT' },
               availability: product.stock > 0 ? 'InStock' : 'OutOfStock',
             },
           }}
         />
         <ProductJsonLd
           productName={product.name}
           images={[product.image_url]}
           description={product.description}
           brand="Smart Distribution"
           offers={[
             {
               price: product.price,
               priceCurrency: 'BDT',
               availability: product.stock > 0 ? 'InStock' : 'OutOfStock',
               url: `https://shop.smartdistributionbd.com/products/${product.slug}`,
               seller: {
                 name: 'Smart Distribution (Pvt.) Ltd.',
               },
             },
           ]}
         />
         {/* Product UI */}
       </>
     );
   }
   ```

2. **Sitemap Generation**
   ```typescript
   // pages/sitemap.xml.tsx
   import { GetServerSideProps } from 'next';

   const SITE_URL = 'https://shop.smartdistributionbd.com';

   function generateSiteMap(products, categories) {
     return `<?xml version="1.0" encoding="UTF-8"?>
     <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
       <url>
         <loc>${SITE_URL}</loc>
         <lastmod>${new Date().toISOString()}</lastmod>
         <changefreq>daily</changefreq>
         <priority>1.0</priority>
       </url>
       ${products.map((product) => `
         <url>
           <loc>${SITE_URL}/products/${product.slug}</loc>
           <lastmod>${product.updated_at}</lastmod>
           <changefreq>weekly</changefreq>
           <priority>0.8</priority>
         </url>
       `).join('')}
       ${categories.map((category) => `
         <url>
           <loc>${SITE_URL}/categories/${category.slug}</loc>
           <lastmod>${category.updated_at}</lastmod>
           <changefreq>weekly</changefreq>
           <priority>0.7</priority>
         </url>
       `).join('')}
     </urlset>`;
   }

   export const getServerSideProps: GetServerSideProps = async ({ res }) => {
     const products = await fetchProducts();
     const categories = await fetchCategories();

     const sitemap = generateSiteMap(products, categories);

     res.setHeader('Content-Type', 'text/xml');
     res.write(sitemap);
     res.end();

     return { props: {} };
   };

   export default function SiteMap() {}
   ```

3. **Structured Data (Schema.org)**
   - **Product Schema:** For product pages
   - **Organization Schema:** For homepage
   - **BreadcrumbList Schema:** For navigation
   - **AggregateRating Schema:** For product reviews

---

## 2. Backend Technology Stack

### Core Platform: Odoo 19 Community Edition (Extended)

**Strategic Decision: Why Odoo 19 CE?**

| Criterion | Odoo 19 CE | Custom Laravel/Django | Decision |
|-----------|-----------|----------------------|----------|
| **License Cost** | BDT 0 (AGPL-3.0) | BDT 0 (MIT/Apache) | ✅ Equal |
| **ERP Integration** | Native (same system) | Complex API integration | ✅ Odoo 19 CE |
| **Development Time** | 20 weeks (modules) | 30+ weeks (full system) | ✅ Odoo 19 CE |
| **Existing Infrastructure** | Leverage current setup | Build from scratch | ✅ Odoo 19 CE |
| **Team Expertise** | Existing Odoo knowledge | New stack learning | ✅ Odoo 19 CE |
| **Maintenance** | Unified ERP+Ecommerce | Separate systems | ✅ Odoo 19 CE |

**Conclusion:** Extend existing Odoo 19 CE ERP with custom e-commerce modules rather than building separate system.

### Backend Technology Matrix

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Platform** | Odoo Community Edition | 19.0 | ERP/E-commerce core platform |
| **Language** | Python | 3.11.8 | Backend programming language |
| **WSGI Server** | Werkzeug | 3.0.1 | WSGI application server |
| **Async Worker** | Gevent | 23.9.1 | Concurrency, long-polling |
| **Message Queue** | Celery | 5.3+ | Async task processing |
| **Task Broker** | Redis | 7.2 | Message queue backend |
| **HTTP Client** | Requests | 2.31+ | External API integrations |
| **Cryptography** | cryptography | 42.0+ | Encryption, HMAC signatures |
| **Date/Time** | pytz | 2024.1 | Timezone handling (Asia/Dhaka) |
| **Testing** | pytest | 8.0+ | Unit/integration tests |
| **Code Coverage** | coverage.py | 7.4+ | Test coverage measurement |
| **Linting** | Flake8 | 7.0+ | Code quality checks |
| **Formatting** | Black | 24.1+ | Code formatting |
| **Type Checking** | mypy | 1.8+ | Static type analysis |

### Custom Odoo Modules Architecture

**Module Structure:**

```
custom_addons/
├── sd_ecommerce_website/          # D2C Website Module
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── controllers/
│   │   ├── main.py               # Product catalog API
│   │   ├── checkout.py           # Checkout API
│   │   └── customer.py           # Customer portal API
│   ├── models/
│   │   ├── product_template.py   # Product extensions
│   │   ├── sale_order.py         # Order extensions
│   │   └── res_partner.py        # Customer extensions
│   ├── views/
│   │   ├── product_views.xml
│   │   └── customer_portal.xml
│   ├── security/
│   │   └── ir.model.access.csv
│   └── data/
│       └── product_categories.xml
│
├── sd_marketplace_integration/    # Multi-Channel Module
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── models/
│   │   ├── marketplace_config.py # Marketplace configurations
│   │   ├── base_connector.py    # Abstract connector class
│   │   ├── rokomari_connector.py
│   │   ├── foodpanda_connector.py
│   │   ├── othoba_connector.py
│   │   ├── chaldal_connector.py
│   │   ├── order_import.py      # Order normalization
│   │   └── sync_log.py          # Sync activity logs
│   ├── controllers/
│   │   └── webhook.py           # Webhook receivers
│   ├── views/
│   │   ├── marketplace_config.xml
│   │   └── sync_dashboard.xml
│   └── data/
│       └── cron_jobs.xml        # Scheduled polling jobs
│
├── sd_payment_bd/                 # Payment Gateways Module
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── models/
│   │   ├── payment_provider.py
│   │   ├── bkash_payment.py     # bKash integration
│   │   ├── nagad_payment.py     # Nagad integration
│   │   ├── sslcommerz_payment.py # SSLCommerz integration
│   │   └── payment_transaction.py
│   ├── controllers/
│   │   ├── bkash_webhook.py
│   │   ├── nagad_webhook.py
│   │   └── sslcommerz_webhook.py
│   └── views/
│       └── payment_config.xml
│
├── sd_courier_integration/        # Delivery Partners Module
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── models/
│   │   ├── delivery_carrier.py
│   │   ├── pathao_courier.py    # Pathao API
│   │   ├── redx_courier.py      # Redx API
│   │   └── delivery_zone.py     # Dhaka zones
│   ├── controllers/
│   │   └── tracking_webhook.py
│   └── views/
│       └── courier_config.xml
│
└── sd_inventory_sync/             # Real-Time Stock Sync Module
    ├── __init__.py
    ├── __manifest__.py
    ├── models/
    │   ├── product_product.py   # Override write() for events
    │   ├── stock_quant.py       # Stock change events
    │   ├── sync_manager.py      # Sync orchestration
    │   └── sync_log.py          # Sync history
    ├── tasks/
    │   └── celery_tasks.py      # Async sync tasks
    └── views/
        └── sync_dashboard.xml
```

### API Architecture: RESTful with JSON-RPC Fallback

**Primary API: REST (for Next.js Frontend)**

```python
# custom_addons/sd_ecommerce_api/controllers/product_api.py
from odoo import http
from odoo.http import request
import json

class ProductCatalogAPI(http.Controller):

    @http.route('/api/v1/products', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_products(self, category=None, search=None, limit=80, offset=0, **kwargs):
        """
        Product catalog API for Next.js frontend

        Query Parameters:
            category (int): Filter by category ID
            search (str): Search term
            limit (int): Results per page (default 80)
            offset (int): Pagination offset

        Returns:
            JSON: {
                'count': int,
                'products': [
                    {
                        'id': int,
                        'name': str,
                        'slug': str,
                        'sku': str,
                        'price': float,
                        'list_price': float,
                        'stock_qty': int,
                        'images': [str],
                        'categories': [str],
                        'description': str,
                        'rating': float,
                        'review_count': int,
                    }
                ]
            }
        """
        domain = [('website_published', '=', True), ('sale_ok', '=', True)]

        if category:
            domain.append(('public_categ_ids', '=', int(category)))

        if search:
            domain.append('|', '|',
                ('name', 'ilike', search),
                ('description', 'ilike', search),
                ('default_code', 'ilike', search)
            )

        Product = request.env['product.template'].sudo()

        # Get total count
        count = Product.search_count(domain)

        # Get products
        products = Product.search(
            domain,
            limit=int(limit),
            offset=int(offset),
            order='create_date desc'
        )

        # Serialize products
        product_data = []
        for product in products:
            product_data.append({
                'id': product.id,
                'name': product.name,
                'slug': product.website_slug or f'product-{product.id}',
                'sku': product.default_code,
                'price': product.list_price,
                'list_price': product.list_price,
                'stock_qty': product.qty_available,
                'images': [img.image_1920 for img in product.product_template_image_ids[:4]],
                'categories': [cat.name for cat in product.public_categ_ids],
                'description': product.description_sale or '',
                'rating': product.rating_avg or 0.0,
                'review_count': product.rating_count or 0,
            })

        return request.make_json_response({
            'success': True,
            'count': count,
            'products': product_data,
        })

    @http.route('/api/v1/products/<int:product_id>', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_product_detail(self, product_id, **kwargs):
        """Get single product details"""
        product = request.env['product.template'].sudo().browse(product_id)

        if not product.exists() or not product.website_published:
            return request.make_json_response({
                'success': False,
                'error': 'Product not found'
            }, status=404)

        return request.make_json_response({
            'success': True,
            'product': self._serialize_product_detail(product),
        })

    @http.route('/api/v1/orders', type='json', auth='user', methods=['POST'])
    def create_order(self, **kwargs):
        """
        Create order from Next.js checkout

        Request Body:
            {
                'partner_id': int,
                'order_lines': [
                    {'product_id': int, 'quantity': int}
                ],
                'shipping_address': {...},
                'payment_method': str,
            }
        """
        data = request.jsonrequest

        # Validate stock availability
        for line in data['order_lines']:
            product = request.env['product.product'].sudo().browse(line['product_id'])
            if product.qty_available < line['quantity']:
                return {'success': False, 'error': f'Insufficient stock for {product.name}'}

        # Create sale order
        order_vals = {
            'partner_id': data['partner_id'],
            'order_line': [(0, 0, {
                'product_id': line['product_id'],
                'product_uom_qty': line['quantity'],
            }) for line in data['order_lines']],
        }

        order = request.env['sale.order'].sudo().create(order_vals)
        order.action_confirm()

        return {
            'success': True,
            'order_id': order.id,
            'order_name': order.name,
            'total_amount': order.amount_total,
        }
```

**Authentication: OAuth 2.0 + API Key**

```python
# custom_addons/sd_ecommerce_api/controllers/auth.py
from odoo import http
from odoo.http import request
import secrets
import hashlib

class AuthenticationAPI(http.Controller):

    @http.route('/api/v1/auth/login', type='json', auth='none', methods=['POST'])
    def login(self, **kwargs):
        """
        User login via phone/email and password

        Returns JWT token for Next-Auth
        """
        data = request.jsonrequest
        login = data.get('login')  # phone or email
        password = data.get('password')

        uid = request.session.authenticate(
            request.session.db, login, password
        )

        if uid:
            user = request.env['res.users'].sudo().browse(uid)
            token = self._generate_api_token(user)

            return {
                'success': True,
                'user': {
                    'id': user.id,
                    'name': user.name,
                    'email': user.email,
                    'phone': user.phone,
                },
                'token': token,
            }

        return {'success': False, 'error': 'Invalid credentials'}

    @http.route('/api/v1/auth/phone-otp', type='json', auth='none', methods=['POST'])
    def send_phone_otp(self, **kwargs):
        """
        Send OTP to phone number (Bangladesh preference)

        Uses SSL Wireless SMS gateway
        """
        phone = request.jsonrequest.get('phone')

        # Generate 6-digit OTP
        otp = secrets.randbelow(900000) + 100000

        # Store OTP in Redis with 5-minute expiration
        redis_client = request.env['redis.cache'].get_client()
        redis_client.setex(f'otp:{phone}', 300, otp)

        # Send SMS
        sms_service = request.env['sms.gateway'].sudo()
        sms_service.send_sms(
            phone,
            f'Your Smart Distribution OTP is: {otp}. Valid for 5 minutes.'
        )

        return {'success': True, 'message': 'OTP sent successfully'}

    def _generate_api_token(self, user):
        """Generate API token for user"""
        token = secrets.token_urlsafe(32)
        hashed = hashlib.sha256(token.encode()).hexdigest()

        # Store in database
        request.env['api.token'].sudo().create({
            'user_id': user.id,
            'token_hash': hashed,
            'expires_at': fields.Datetime.now() + timedelta(days=30),
        })

        return token
```

### Integration with Existing ERP Modules

**Leverage Existing Modules:**

| Existing Module | E-Commerce Integration Point | Usage |
|-----------------|------------------------------|-------|
| **sale_management** | Order creation, order status | Native `sale.order` model |
| **stock** | Real-time inventory | `stock.quant` for stock levels |
| **account** | Payment reconciliation | `account.payment` integration |
| **delivery** | Shipping methods | `delivery.carrier` for zones |
| **website** | Product publishing | `website_published` field |
| **sd_bangladesh_vat** | VAT/AIT calculation | Auto-calculate taxes |
| **sd_credit_control** | Customer credit limits | B2B order validation |

**Example Integration:**

```python
# custom_addons/sd_ecommerce_website/models/sale_order.py
from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    ecommerce_channel = fields.Selection([
        ('d2c', 'D2C Website'),
        ('rokomari', 'Rokomari.com'),
        ('foodpanda', 'Foodpanda'),
        ('othoba', 'Othoba.com'),
        ('chaldal', 'Chaldal.com'),
    ], string='E-Commerce Channel')

    external_order_id = fields.Char(string='External Order ID')

    @api.model
    def create(self, vals):
        """Override to add e-commerce specific logic"""
        order = super().create(vals)

        # Auto-calculate VAT/AIT (leverage sd_bangladesh_vat module)
        if order.ecommerce_channel:
            order._compute_vat_ait()

        # Send order confirmation SMS
        if order.partner_id.phone:
            self.env['sms.gateway'].sudo().send_order_confirmation(
                order.partner_id.phone,
                order.name,
                order.amount_total
            )

        return order
```

### Message Queue Architecture: Celery + Redis

**Why Celery?**
- **Async Processing:** Handle long-running tasks (order import, inventory sync)
- **Scheduled Jobs:** Cron-like functionality for polling APIs
- **Reliability:** Automatic retry with exponential backoff
- **Scalability:** Horizontal scaling by adding worker nodes

**Celery Configuration:**

```python
# config/celery_config.py
from celery import Celery
from celery.schedules import crontab

app = Celery('smart_distribution_ecommerce')

app.config_from_object({
    'broker_url': 'redis://localhost:6379/0',
    'result_backend': 'redis://localhost:6379/1',
    'task_serializer': 'json',
    'result_serializer': 'json',
    'accept_content': ['json'],
    'timezone': 'Asia/Dhaka',
    'enable_utc': True,
})

# Periodic Tasks
app.conf.beat_schedule = {
    'sync-rokomari-orders': {
        'task': 'sd_marketplace.tasks.sync_rokomari_orders',
        'schedule': crontab(minute='*/15'),  # Every 15 minutes
    },
    'sync-foodpanda-menu': {
        'task': 'sd_marketplace.tasks.sync_foodpanda_menu',
        'schedule': crontab(minute='*/5'),  # Every 5 minutes
    },
    'sync-inventory-all-channels': {
        'task': 'sd_inventory.tasks.sync_inventory_to_all_channels',
        'schedule': crontab(minute='*/10'),  # Every 10 minutes
    },
    'cleanup-expired-carts': {
        'task': 'sd_ecommerce.tasks.cleanup_expired_carts',
        'schedule': crontab(hour=2, minute=0),  # Daily at 2 AM
    },
}

# Task Routing
app.conf.task_routes = {
    'sd_marketplace.tasks.*': {'queue': 'marketplace'},
    'sd_inventory.tasks.*': {'queue': 'inventory'},
    'sd_payment.tasks.*': {'queue': 'payment'},
    'sd_notification.tasks.*': {'queue': 'notification'},
}

# Task Priorities
app.conf.task_default_priority = 5  # Default medium priority
```

**Example Celery Task:**

```python
# custom_addons/sd_marketplace_integration/tasks/celery_tasks.py
from celery import shared_task
from odoo import registry, SUPERUSER_ID
import logging

_logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def sync_rokomari_orders(self):
    """
    Poll Rokomari API for new orders every 15 minutes

    Retries: 3 times with 60-second delay
    Queue: marketplace
    """
    try:
        db_name = 'smart_distribution_prod'
        with registry(db_name).cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {})

            connector = env['marketplace.rokomari.connector']
            orders = connector.poll_orders()

            _logger.info(f'Synced {len(orders)} orders from Rokomari')

            return {'success': True, 'orders_count': len(orders)}

    except Exception as exc:
        _logger.error(f'Rokomari sync failed: {str(exc)}')
        raise self.retry(exc=exc)

@shared_task(bind=True)
def process_foodpanda_webhook(self, order_data):
    """
    Process Foodpanda order webhook asynchronously

    Called from webhook controller
    """
    db_name = 'smart_distribution_prod'
    with registry(db_name).cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})

        connector = env['marketplace.foodpanda.connector']
        sale_order = connector.create_order_from_webhook(order_data)

        return {'success': True, 'order_id': sale_order.id}
```

---

## 3. Database & Caching Strategy

### Primary Database: PostgreSQL 15.6 (Shared with ERP)

**Decision: Single Database with Logical Separation**

| Aspect | Single Database | Separate Database | Decision |
|--------|----------------|-------------------|----------|
| **Cost** | Lower (1 instance) | Higher (2 instances) | ✅ Single |
| **Backup/Recovery** | Simpler | Complex | ✅ Single |
| **Integration** | Direct ORM access | API calls | ✅ Single |
| **Data Consistency** | ACID guarantees | Eventual consistency | ✅ Single |
| **Scaling** | Vertical (read replicas) | Horizontal | Acceptable |

**Database Specifications:**

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| **Version** | PostgreSQL 15.6 | Odoo 19 requirement, latest stable |
| **Character Set** | UTF-8 | Bangla language support |
| **Collation** | en_US.UTF-8 | Sorting optimization |
| **Max Connections** | 200 | 100 concurrent users + buffers |
| **Shared Buffers** | 8GB | 25% of RAM (32GB server) |
| **Effective Cache Size** | 24GB | 75% of RAM |
| **Work Mem** | 64MB | Complex query optimization |
| **Maintenance Work Mem** | 2GB | Index creation, VACUUM |
| **WAL Buffers** | 16MB | Write-ahead log performance |
| **Max WAL Size** | 4GB | Checkpoint optimization |

### E-Commerce Specific Database Schema

**New Tables:**

```sql
-- Marketplace Configuration
CREATE TABLE ecommerce_marketplace_config (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    platform_type VARCHAR(50) NOT NULL,  -- 'marketplace', 'quick_commerce'
    api_endpoint VARCHAR(255) NOT NULL,
    api_key_encrypted TEXT,
    api_secret_encrypted TEXT,
    sync_interval INTEGER DEFAULT 15,  -- minutes
    active BOOLEAN DEFAULT TRUE,
    last_sync_time TIMESTAMP,
    sync_success_count INTEGER DEFAULT 0,
    sync_failure_count INTEGER DEFAULT 0,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_marketplace_config_active ON ecommerce_marketplace_config(active);
CREATE INDEX idx_marketplace_config_last_sync ON ecommerce_marketplace_config(last_sync_time);

-- Marketplace Orders
CREATE TABLE ecommerce_marketplace_order (
    id SERIAL PRIMARY KEY,
    marketplace_id INTEGER REFERENCES ecommerce_marketplace_config(id) ON DELETE CASCADE,
    external_order_id VARCHAR(100) NOT NULL,
    odoo_sale_order_id INTEGER REFERENCES sale_order(id) ON DELETE SET NULL,
    order_data JSONB NOT NULL,  -- Full order JSON from marketplace
    status VARCHAR(50) NOT NULL,  -- 'pending', 'imported', 'failed'
    sync_status VARCHAR(50) DEFAULT 'pending',
    error_message TEXT,
    items_hash VARCHAR(64),  -- For deduplication
    customer_phone VARCHAR(20),
    order_date TIMESTAMP,
    total_amount NUMERIC(12, 2),
    create_date TIMESTAMP DEFAULT NOW(),
    write_date TIMESTAMP DEFAULT NOW(),
    UNIQUE(marketplace_id, external_order_id)
);

CREATE INDEX idx_marketplace_order_external_id ON ecommerce_marketplace_order(external_order_id);
CREATE INDEX idx_marketplace_order_status ON ecommerce_marketplace_order(marketplace_id, status, sync_status);
CREATE INDEX idx_marketplace_order_phone ON ecommerce_marketplace_order(customer_phone);
CREATE INDEX idx_marketplace_order_date ON ecommerce_marketplace_order(order_date DESC);

-- Inventory Sync Log
CREATE TABLE ecommerce_inventory_sync_log (
    id SERIAL PRIMARY KEY,
    product_id INTEGER REFERENCES product_product(id) ON DELETE CASCADE,
    marketplace_id INTEGER REFERENCES ecommerce_marketplace_config(id) ON DELETE CASCADE,
    stock_before INTEGER NOT NULL,
    stock_after INTEGER NOT NULL,
    sync_method VARCHAR(50),  -- 'webhook', 'polling', 'manual', 'event'
    success BOOLEAN NOT NULL,
    response_time_ms INTEGER,
    error_message TEXT,
    sync_time TIMESTAMP DEFAULT NOW(),
    create_uid INTEGER REFERENCES res_users(id)
);

CREATE INDEX idx_inventory_sync_product ON ecommerce_inventory_sync_log(product_id, sync_time DESC);
CREATE INDEX idx_inventory_sync_marketplace ON ecommerce_inventory_sync_log(marketplace_id, success);
CREATE INDEX idx_inventory_sync_time ON ecommerce_inventory_sync_log(sync_time DESC);

-- Product Mapping (SKU to Marketplace Product ID)
CREATE TABLE ecommerce_product_mapping (
    id SERIAL PRIMARY KEY,
    product_id INTEGER REFERENCES product_product(id) ON DELETE CASCADE,
    marketplace_id INTEGER REFERENCES ecommerce_marketplace_config(id) ON DELETE CASCADE,
    external_product_id VARCHAR(100) NOT NULL,
    external_sku VARCHAR(100),
    price_markup_percent NUMERIC(5, 2) DEFAULT 0.0,
    min_stock_threshold INTEGER DEFAULT 5,
    active BOOLEAN DEFAULT TRUE,
    last_sync_time TIMESTAMP,
    create_date TIMESTAMP DEFAULT NOW(),
    UNIQUE(product_id, marketplace_id)
);

CREATE INDEX idx_product_mapping_external_id ON ecommerce_product_mapping(marketplace_id, external_product_id);
CREATE INDEX idx_product_mapping_active ON ecommerce_product_mapping(product_id, active);

-- Payment Transactions
CREATE TABLE ecommerce_payment_transaction (
    id SERIAL PRIMARY KEY,
    sale_order_id INTEGER REFERENCES sale_order(id) ON DELETE CASCADE,
    provider VARCHAR(50) NOT NULL,  -- 'bkash', 'nagad', 'sslcommerz', 'cod'
    transaction_id VARCHAR(100) UNIQUE,
    amount NUMERIC(12, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'BDT',
    status VARCHAR(50) NOT NULL,  -- 'pending', 'success', 'failed', 'refunded'
    payment_method VARCHAR(50),  -- 'mobile_wallet', 'card', 'cod'
    customer_phone VARCHAR(20),
    payment_data JSONB,  -- Full payment response
    webhook_received BOOLEAN DEFAULT FALSE,
    verified BOOLEAN DEFAULT FALSE,
    verification_signature VARCHAR(255),
    create_date TIMESTAMP DEFAULT NOW(),
    update_date TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_payment_transaction_order ON ecommerce_payment_transaction(sale_order_id);
CREATE INDEX idx_payment_transaction_status ON ecommerce_payment_transaction(status, create_date DESC);
CREATE INDEX idx_payment_transaction_provider ON ecommerce_payment_transaction(provider, status);
```

### Caching Layer: Redis 7.2

**Redis Architecture:**

```
Redis Server (7.2)
├── Database 0: Session Storage (24-hour TTL)
├── Database 1: Product Catalog Cache (1-hour TTL)
├── Database 2: Inventory Cache (5-minute TTL)
├── Database 3: API Rate Limiting (1-minute TTL)
├── Database 4: Celery Message Queue (persistent)
└── Database 5: Guest Cart Storage (7-day TTL)
```

**Redis Use Cases:**

| Use Case | Data Structure | Key Pattern | TTL | Purpose |
|----------|---------------|-------------|-----|---------|
| **User Sessions** | Hash | `session:{session_id}` | 24 hours | Authentication state |
| **Product Catalog** | Hash/JSON | `product:{product_id}` | 1 hour | API response caching |
| **Inventory** | String | `inventory:{product_id}` | 5 minutes | Real-time stock |
| **API Rate Limit** | Sorted Set | `ratelimit:{ip}:{endpoint}` | 1 minute | Prevent abuse |
| **Guest Cart** | Hash | `cart:{session_id}` | 7 days | Anonymous carts |
| **Celery Tasks** | List | `celery:*` | N/A | Message queue |
| **OTP Storage** | String | `otp:{phone}` | 5 minutes | Phone verification |
| **Marketplace Locks** | String | `lock:sync:{marketplace_id}` | 2 minutes | Prevent concurrent sync |

**Redis Configuration:**

```redis
# redis.conf for production

# Memory Management
maxmemory 4gb
maxmemory-policy allkeys-lru  # Evict least recently used when full

# Persistence (RDB + AOF Hybrid)
save 900 1       # Save after 900 sec (15 min) if 1 key changed
save 300 10      # Save after 300 sec (5 min) if 10 keys changed
save 60 10000    # Save after 60 sec (1 min) if 10K keys changed

appendonly yes
appendfilename "appendonly.aof"
appendfsync everysec  # Fsync every second (good balance)
auto-aof-rewrite-percentage 100
auto-aof-rewrite-min-size 64mb

# Security
requirepass ${REDIS_PASSWORD}
rename-command FLUSHDB ""
rename-command FLUSHALL ""
rename-command CONFIG "CONFIG_d3f8a9b2"

# Network
bind 127.0.0.1
port 6379
tcp-backlog 511
timeout 0
tcp-keepalive 300

# Logging
loglevel notice
logfile "/var/log/redis/redis-server.log"
```

**Cache Invalidation Strategy:**

```python
# custom_addons/sd_inventory_sync/models/product_product.py
from odoo import models, api
import redis

class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.model
    def write(self, vals):
        """Invalidate cache and trigger sync when inventory changes"""
        result = super().write(vals)

        # If quantity changed, invalidate cache
        if 'qty_available' in vals or 'virtual_available' in vals:
            redis_client = self._get_redis_client()

            for product in self:
                # Delete inventory cache
                cache_key = f'inventory:{product.id}'
                redis_client.delete(cache_key)

                # Delete product cache (contains stock_qty field)
                product_cache_key = f'product:{product.id}'
                redis_client.delete(product_cache_key)

                # Trigger async inventory sync to all channels
                self.env['ecommerce.inventory.sync'].sudo().trigger_sync(product.id)

        return result

    def _get_redis_client(self):
        """Get Redis client instance"""
        import redis
        return redis.Redis(
            host='localhost',
            port=6379,
            db=2,  # Inventory cache database
            password=self.env['ir.config_parameter'].sudo().get_param('redis.password'),
            decode_responses=True
        )
```

**Product Catalog Caching:**

```python
# custom_addons/sd_ecommerce_api/controllers/product_api.py
import json
import redis

class ProductCatalogAPI(http.Controller):

    def _get_product_from_cache(self, product_id):
        """Get product from Redis cache or database"""
        redis_client = self._get_redis_client()
        cache_key = f'product:{product_id}'

        # Try cache first
        cached = redis_client.get(cache_key)
        if cached:
            return json.loads(cached)

        # Cache miss - fetch from database
        product = request.env['product.template'].sudo().browse(product_id)
        if not product.exists():
            return None

        product_data = self._serialize_product(product)

        # Store in cache (1 hour TTL)
        redis_client.setex(cache_key, 3600, json.dumps(product_data))

        return product_data
```

### Database Performance Optimization

**Indexing Strategy:**

```sql
-- Performance-critical indexes
CREATE INDEX idx_product_website_published ON product_template(website_published) WHERE website_published = TRUE;
CREATE INDEX idx_product_stock_qty ON product_product(qty_available) WHERE qty_available > 0;
CREATE INDEX idx_sale_order_ecommerce ON sale_order(ecommerce_channel, create_date DESC) WHERE ecommerce_channel IS NOT NULL;
CREATE INDEX idx_sale_order_partner_date ON sale_order(partner_id, create_date DESC);

-- JSONB indexes for marketplace order data
CREATE INDEX idx_marketplace_order_jsonb_gin ON ecommerce_marketplace_order USING GIN(order_data);

-- Partial indexes for active records
CREATE INDEX idx_product_mapping_active_only ON ecommerce_product_mapping(product_id, marketplace_id) WHERE active = TRUE;
```

**Query Optimization:**

```sql
-- Explain analyze for slow queries
EXPLAIN (ANALYZE, BUFFERS)
SELECT p.id, p.name, p.list_price, p.qty_available
FROM product_template p
WHERE p.website_published = TRUE
  AND p.qty_available > 0
ORDER BY p.create_date DESC
LIMIT 80;

-- Materialize frequently accessed views
CREATE MATERIALIZED VIEW mv_popular_products AS
SELECT
    p.id,
    p.name,
    p.list_price,
    COUNT(sol.id) AS total_orders,
    SUM(sol.product_uom_qty) AS total_quantity
FROM product_template p
JOIN sale_order_line sol ON sol.product_id = p.id
WHERE sol.create_date >= NOW() - INTERVAL '30 days'
GROUP BY p.id, p.name, p.list_price
ORDER BY total_orders DESC
LIMIT 100;

-- Refresh materialized view daily
CREATE INDEX ON mv_popular_products(total_orders DESC);
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_popular_products;
```

**Connection Pooling with PgBouncer:**

```ini
# /etc/pgbouncer/pgbouncer.ini
[databases]
smart_distribution_prod = host=localhost port=5432 dbname=smart_distribution_prod

[pgbouncer]
listen_addr = 127.0.0.1
listen_port = 6432
auth_type = md5
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction
max_client_conn = 200
default_pool_size = 25
min_pool_size = 10
reserve_pool_size = 5
reserve_pool_timeout = 3
server_lifetime = 3600
server_idle_timeout = 600
log_connections = 1
log_disconnections = 1
log_pooler_errors = 1
```

---

## 4. Integration Layer Architecture

### Multi-Channel Marketplace Integration

**Integration Patterns Overview:**

| Marketplace | Pattern | Frequency | Authentication | Data Format |
|-------------|---------|-----------|----------------|-------------|
| **Foodpanda** | Webhook (Push) | Real-time | HMAC Signature | JSON |
| **Rokomari** | API Polling (Pull) | 15 minutes | Bearer Token | JSON |
| **Othoba** | API Polling (Pull) | 15 minutes | X-API-Key Header | JSON |
| **Chaldal** | API Polling (Pull) | 15 minutes | API Key | JSON |

### Base Connector Framework

**Abstract Base Class:**

```python
# custom_addons/sd_marketplace_integration/models/base_connector.py
from abc import ABC, abstractmethod
from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)

class BaseMarketplaceConnector(models.AbstractModel, ABC):
    """
    Abstract base class for all marketplace connectors

    Provides common functionality:
    - Order import/normalization
    - Customer matching/creation
    - Inventory sync
    - Error handling & retry logic
    """
    _name = 'marketplace.base.connector'
    _description = 'Base Marketplace Connector'

    @abstractmethod
    def import_orders(self, from_date=None):
        """Import orders from marketplace"""
        pass

    @abstractmethod
    def update_order_status(self, external_order_id, status):
        """Push order status update to marketplace"""
        pass

    @abstractmethod
    def sync_inventory(self, product_ids=None):
        """Push inventory updates to marketplace"""
        pass

    @abstractmethod
    def sync_product_catalog(self, product_ids=None):
        """Sync product details to marketplace"""
        pass

    def normalize_order(self, raw_order):
        """
        Convert platform-specific order to standard format

        Returns:
            dict: {
                'external_id': str,
                'order_date': datetime,
                'customer': {'name': str, 'phone': str, 'email': str},
                'items': [{'sku': str, 'quantity': int, 'price': float}],
                'shipping_address': {...},
                'payment_method': str,
                'total_amount': float,
            }
        """
        return {
            'external_id': self._get_external_id(raw_order),
            'order_date': self._parse_date(raw_order.get('order_date')),
            'customer': self._extract_customer(raw_order),
            'items': self._extract_items(raw_order),
            'shipping_address': self._extract_shipping(raw_order),
            'payment_method': self._extract_payment(raw_order),
            'total_amount': self._extract_total(raw_order),
        }

    def create_sale_order(self, normalized_order):
        """
        Create Odoo sale.order from normalized order data

        Handles:
        - Customer matching by phone
        - Product SKU mapping
        - Stock validation
        - Deduplication
        """
        # Check for duplicate
        if self._is_duplicate_order(normalized_order['external_id']):
            _logger.warning(f"Duplicate order detected: {normalized_order['external_id']}")
            return None

        # Match or create customer
        partner = self._match_or_create_customer(normalized_order['customer'])

        # Validate stock availability
        for item in normalized_order['items']:
            product = self._get_product_by_sku(item['sku'])
            if not product or product.qty_available < item['quantity']:
                raise Exception(f"Insufficient stock for {item['sku']}")

        # Create sale order
        order_vals = {
            'partner_id': partner.id,
            'ecommerce_channel': self._get_channel_name(),
            'external_order_id': normalized_order['external_id'],
            'date_order': normalized_order['order_date'],
            'order_line': [(0, 0, {
                'product_id': self._get_product_by_sku(item['sku']).id,
                'product_uom_qty': item['quantity'],
                'price_unit': item['price'],
            }) for item in normalized_order['items']],
        }

        order = self.env['sale.order'].sudo().create(order_vals)
        order.action_confirm()

        _logger.info(f"Created order {order.name} from {self._get_channel_name()}")

        return order

    def _match_or_create_customer(self, customer_data):
        """Match customer by phone or create new"""
        Partner = self.env['res.partner'].sudo()

        # Try to match by phone (primary key in Bangladesh)
        phone = customer_data.get('phone', '').replace('+880', '0')
        if phone:
            partner = Partner.search([('phone', '=', phone)], limit=1)
            if partner:
                return partner

        # Create new customer
        partner_vals = {
            'name': customer_data.get('name'),
            'phone': phone,
            'email': customer_data.get('email'),
            'customer_rank': 1,
        }

        return Partner.create(partner_vals)

    def _is_duplicate_order(self, external_order_id):
        """Check if order already imported"""
        return self.env['ecommerce.marketplace.order'].sudo().search_count([
            ('external_order_id', '=', external_order_id)
        ]) > 0

    def _get_product_by_sku(self, sku):
        """Get product by SKU"""
        return self.env['product.product'].sudo().search([
            ('default_code', '=', sku)
        ], limit=1)
```

### Rokomari.com Integration (API Polling)

**Connector Implementation:**

```python
# custom_addons/sd_marketplace_integration/models/rokomari_connector.py
import requests
from datetime import datetime, timedelta
from odoo import models, api
import logging

_logger = logging.getLogger(__name__)

class RokomariConnector(models.Model):
    _name = 'marketplace.rokomari.connector'
    _inherit = 'marketplace.base.connector'
    _description = 'Rokomari.com API Connector'

    ROKOMARI_API_BASE = 'https://api.rokomari.com/v2'

    @api.model
    def import_orders(self, from_date=None):
        """
        Poll Rokomari API for new orders every 15 minutes

        API: GET /orders
        Auth: Bearer token in header
        """
        config = self._get_config()
        if not config or not config.active:
            return []

        # Get orders since last sync
        if not from_date:
            from_date = config.last_sync_time or (datetime.now() - timedelta(hours=24))

        headers = {
            'Authorization': f'Bearer {config.api_key}',
            'Accept': 'application/json',
        }

        params = {
            'from_date': from_date.isoformat(),
            'status': 'pending,confirmed',
            'limit': 100,
        }

        try:
            response = requests.get(
                f'{self.ROKOMARI_API_BASE}/orders',
                headers=headers,
                params=params,
                timeout=30
            )
            response.raise_for_status()

            orders_data = response.json().get('data', [])
            orders_created = []

            for order_data in orders_data:
                try:
                    # Normalize order format
                    normalized = self.normalize_order(order_data)

                    # Create sale order in Odoo
                    order = self.create_sale_order(normalized)
                    if order:
                        orders_created.append(order)

                    # Log import
                    self.env['ecommerce.marketplace.order'].sudo().create({
                        'marketplace_id': config.id,
                        'external_order_id': order_data['order_id'],
                        'odoo_sale_order_id': order.id if order else None,
                        'order_data': order_data,
                        'status': 'imported' if order else 'failed',
                    })

                except Exception as e:
                    _logger.error(f"Failed to import Rokomari order {order_data.get('order_id')}: {str(e)}")
                    continue

            # Update last sync time
            config.sudo().write({'last_sync_time': datetime.now()})

            _logger.info(f"Rokomari: Imported {len(orders_created)} orders")
            return orders_created

        except requests.exceptions.RequestException as e:
            _logger.error(f'Rokomari API error: {str(e)}')
            config.sudo().write({'sync_failure_count': config.sync_failure_count + 1})
            return []

    def update_order_status(self, external_order_id, status):
        """
        Push order status update to Rokomari

        API: PUT /orders/{order_id}/status
        """
        config = self._get_config()

        # Map Odoo status to Rokomari status
        status_mapping = {
            'sale': 'confirmed',
            'done': 'delivered',
            'cancel': 'cancelled',
        }

        rokomari_status = status_mapping.get(status)
        if not rokomari_status:
            return

        headers = {
            'Authorization': f'Bearer {config.api_key}',
            'Content-Type': 'application/json',
        }

        payload = {
            'status': rokomari_status,
            'updated_at': datetime.now().isoformat(),
        }

        try:
            response = requests.put(
                f'{self.ROKOMARI_API_BASE}/orders/{external_order_id}/status',
                headers=headers,
                json=payload,
                timeout=15
            )
            response.raise_for_status()

            _logger.info(f"Rokomari: Updated order {external_order_id} status to {rokomari_status}")

        except requests.exceptions.RequestException as e:
            _logger.error(f"Rokomari status update failed: {str(e)}")

    def sync_inventory(self, product_ids=None):
        """
        Push inventory updates to Rokomari

        API: PUT /products/{product_id}/stock
        """
        config = self._get_config()

        # Get product mappings
        ProductMapping = self.env['ecommerce.product.mapping'].sudo()
        domain = [('marketplace_id', '=', config.id), ('active', '=', True)]
        if product_ids:
            domain.append(('product_id', 'in', product_ids))

        mappings = ProductMapping.search(domain)

        headers = {
            'Authorization': f'Bearer {config.api_key}',
            'Content-Type': 'application/json',
        }

        for mapping in mappings:
            product = mapping.product_id

            # Calculate available stock (with buffer)
            available_stock = max(0, product.qty_available - 5)  # 5-unit safety stock

            payload = {
                'sku': product.default_code,
                'stock_quantity': available_stock,
                'in_stock': available_stock > 0,
            }

            try:
                response = requests.put(
                    f'{self.ROKOMARI_API_BASE}/products/{mapping.external_product_id}/stock',
                    headers=headers,
                    json=payload,
                    timeout=15
                )
                response.raise_for_status()

                # Log sync
                self.env['ecommerce.inventory.sync.log'].sudo().create({
                    'product_id': product.id,
                    'marketplace_id': config.id,
                    'stock_before': product.qty_available,
                    'stock_after': available_stock,
                    'sync_method': 'api_push',
                    'success': True,
                })

            except requests.exceptions.RequestException as e:
                _logger.error(f"Rokomari inventory sync failed for {product.default_code}: {str(e)}")
                continue

    def sync_product_catalog(self, product_ids=None):
        """Sync product catalog to Rokomari"""
        # Implementation similar to sync_inventory
        pass

    def _get_config(self):
        """Get Rokomari marketplace configuration"""
        return self.env['ecommerce.marketplace.config'].sudo().search([
            ('name', '=', 'Rokomari')
        ], limit=1)

    def _get_channel_name(self):
        return 'rokomari'

    # Override normalization methods for Rokomari format
    def _get_external_id(self, raw_order):
        return raw_order['order_id']

    def _parse_date(self, date_str):
        return datetime.fromisoformat(date_str)

    def _extract_customer(self, raw_order):
        return {
            'name': raw_order['customer']['name'],
            'phone': raw_order['customer']['phone'],
            'email': raw_order['customer'].get('email'),
        }

    def _extract_items(self, raw_order):
        return [
            {
                'sku': item['sku'],
                'quantity': item['quantity'],
                'price': item['unit_price'],
            }
            for item in raw_order['items']
        ]
```

### Foodpanda Integration (Real-Time Webhook)

**Webhook Controller:**

```python
# custom_addons/sd_marketplace_integration/controllers/webhook.py
import hmac
import hashlib
import json
from odoo import http
from odoo.http import request
import logging

_logger = logging.getLogger(__name__)

class FoodpandaWebhook(http.Controller):

    @http.route('/api/webhook/foodpanda/order', type='json', auth='none',
                methods=['POST'], csrf=False)
    def handle_foodpanda_order(self, **kwargs):
        """
        Handle Foodpanda order webhook (real-time)

        Webhook Events:
            - order.created
            - order.updated
            - order.cancelled

        Response Time Requirement: <2 seconds
        """
        try:
            # Verify HMAC signature
            signature = request.httprequest.headers.get('X-Foodpanda-Signature')
            payload = request.jsonrequest

            if not self._verify_foodpanda_signature(payload, signature):
                _logger.error('Foodpanda webhook: Invalid signature')
                return {'error': 'Invalid signature'}, 401

            event_type = payload.get('event')
            order_data = payload.get('data')

            _logger.info(f'Foodpanda webhook: {event_type} for order {order_data.get("code")}')

            # Queue order processing (async via Celery)
            # Must respond quickly (<2s) to avoid webhook timeout
            request.env['queue.job'].sudo().with_delay().process_foodpanda_order(
                event_type, order_data
            )

            return {
                'status': 'accepted',
                'message': 'Order queued for processing',
                'timestamp': fields.Datetime.now().isoformat(),
            }

        except Exception as e:
            _logger.error(f'Foodpanda webhook error: {str(e)}')
            return {'error': 'Internal server error'}, 500

    @http.route('/api/webhook/foodpanda/menu', type='json', auth='none',
                methods=['POST'], csrf=False)
    def handle_foodpanda_menu_sync(self, **kwargs):
        """
        Handle Foodpanda menu update request

        Foodpanda requests menu/availability every 5 minutes
        """
        try:
            signature = request.httprequest.headers.get('X-Foodpanda-Signature')
            payload = request.jsonrequest

            if not self._verify_foodpanda_signature(payload, signature):
                return {'error': 'Invalid signature'}, 401

            # Get latest inventory for all Foodpanda products
            connector = request.env['marketplace.foodpanda.connector'].sudo()
            menu_data = connector.get_menu_availability()

            return {
                'status': 'success',
                'menu': menu_data,
                'timestamp': fields.Datetime.now().isoformat(),
            }

        except Exception as e:
            _logger.error(f'Foodpanda menu sync error: {str(e)}')
            return {'error': 'Internal server error'}, 500

    def _verify_foodpanda_signature(self, payload, signature):
        """
        Verify Foodpanda webhook HMAC signature

        Algorithm: HMAC-SHA256
        """
        secret = request.env['ir.config_parameter'].sudo().get_param(
            'foodpanda.webhook_secret'
        )

        if not secret:
            _logger.error('Foodpanda webhook secret not configured')
            return False

        # Compute HMAC-SHA256
        payload_json = json.dumps(payload, separators=(',', ':'), sort_keys=True)
        computed_signature = hmac.new(
            secret.encode(),
            payload_json.encode(),
            hashlib.sha256
        ).hexdigest()

        # Constant-time comparison
        return hmac.compare_digest(computed_signature, signature)
```

**Foodpanda Connector (Async Processing):**

```python
# custom_addons/sd_marketplace_integration/models/foodpanda_connector.py
from odoo import models, api
import logging

_logger = logging.getLogger(__name__)

class FoodpandaConnector(models.Model):
    _name = 'marketplace.foodpanda.connector'
    _inherit = 'marketplace.base.connector'
    _description = 'Foodpanda Quick Commerce Integration'

    @api.model
    def process_order_webhook(self, event_type, order_data):
        """
        Process Foodpanda order webhook asynchronously

        Called from Celery task after webhook received
        """
        config = self._get_config()

        if event_type == 'order.created':
            # Normalize order
            normalized = self.normalize_order(order_data)

            # Create sale order
            order = self.create_sale_order(normalized)

            if order:
                # Auto-confirm for Foodpanda (quick commerce)
                order.action_confirm()

                # Notify Foodpanda of acceptance
                self._accept_order(order_data['code'])

            return order

        elif event_type == 'order.cancelled':
            # Find and cancel order in Odoo
            external_id = order_data['code']
            sale_order = self.env['sale.order'].sudo().search([
                ('external_order_id', '=', external_id)
            ], limit=1)

            if sale_order:
                sale_order.action_cancel()
                _logger.info(f"Cancelled Foodpanda order {external_id}")

        return None

    def get_menu_availability(self):
        """
        Return current menu availability for Foodpanda

        Called every 5 minutes by Foodpanda
        """
        config = self._get_config()

        # Get all Foodpanda product mappings
        mappings = self.env['ecommerce.product.mapping'].sudo().search([
            ('marketplace_id', '=', config.id),
            ('active', '=', True)
        ])

        menu_items = []
        for mapping in mappings:
            product = mapping.product_id

            menu_items.append({
                'code': mapping.external_product_id,
                'name': product.name,
                'price': product.list_price,
                'available': product.qty_available > 0,
                'stock_quantity': product.qty_available,
            })

        return menu_items

    def _accept_order(self, foodpanda_order_code):
        """Notify Foodpanda of order acceptance"""
        # API call to accept order
        pass

    def _get_config(self):
        return self.env['ecommerce.marketplace.config'].sudo().search([
            ('name', '=', 'Foodpanda')
        ], limit=1)

    def _get_channel_name(self):
        return 'foodpanda'
```

### Event-Driven Inventory Synchronization

**Architecture:**

```
Product Quantity Change (write() event)
    ↓
Invalidate Redis Cache
    ↓
Trigger Celery Task (async)
    ↓
Push to All Marketplaces (parallel API calls)
    ↓
Log Sync Results
```

**Implementation:**

```python
# custom_addons/sd_inventory_sync/models/inventory_sync_manager.py
from odoo import models, api
from celery import group
import logging

_logger = logging.getLogger(__name__)

class InventorySyncManager(models.Model):
    _name = 'ecommerce.inventory.sync'
    _description = 'Inventory Synchronization Manager'

    @api.model
    def trigger_sync(self, product_id):
        """
        Trigger inventory sync to all active marketplaces

        Called when product quantity changes
        """
        product = self.env['product.product'].browse(product_id)

        if not product.exists():
            return

        # Get all active marketplace mappings for this product
        mappings = self.env['ecommerce.product.mapping'].search([
            ('product_id', '=', product_id),
            ('active', '=', True)
        ])

        if not mappings:
            return

        # Create Celery group for parallel execution
        tasks = []
        for mapping in mappings:
            marketplace = mapping.marketplace_id

            # Queue sync task
            tasks.append(
                self.env.ref('sd_inventory_sync.task_sync_to_marketplace').with_delay().sync(
                    product_id, marketplace.id
                )
            )

        # Execute all tasks in parallel
        _logger.info(f"Triggered inventory sync for product {product.default_code} to {len(tasks)} marketplaces")

    @api.model
    def sync_to_marketplace(self, product_id, marketplace_id):
        """
        Sync inventory to specific marketplace

        Called by Celery task
        """
        marketplace = self.env['ecommerce.marketplace.config'].browse(marketplace_id)
        product = self.env['product.product'].browse(product_id)

        # Get connector
        connector = self._get_connector(marketplace)

        # Sync inventory
        start_time = time.time()
        try:
            connector.sync_inventory([product_id])
            response_time = int((time.time() - start_time) * 1000)  # milliseconds

            # Log success
            self.env['ecommerce.inventory.sync.log'].create({
                'product_id': product_id,
                'marketplace_id': marketplace_id,
                'stock_before': product.qty_available,
                'stock_after': product.qty_available,
                'sync_method': 'event',
                'success': True,
                'response_time_ms': response_time,
            })

        except Exception as e:
            _logger.error(f"Inventory sync failed for {product.default_code} to {marketplace.name}: {str(e)}")

            # Log failure
            self.env['ecommerce.inventory.sync.log'].create({
                'product_id': product_id,
                'marketplace_id': marketplace_id,
                'stock_before': product.qty_available,
                'stock_after': product.qty_available,
                'sync_method': 'event',
                'success': False,
                'error_message': str(e),
            })

    def _get_connector(self, marketplace):
        """Get appropriate connector for marketplace"""
        connector_map = {
            'Rokomari': 'marketplace.rokomari.connector',
            'Foodpanda': 'marketplace.foodpanda.connector',
            'Othoba': 'marketplace.othoba.connector',
            'Chaldal': 'marketplace.chaldal.connector',
        }

        connector_model = connector_map.get(marketplace.name)
        if not connector_model:
            raise Exception(f"No connector found for {marketplace.name}")

        return self.env[connector_model].sudo()
```

---

**[Continued in next section due to length...]**

Would you like me to continue with the remaining sections (Payment Gateway Integration, Courier Integration, Infrastructure & DevOps, Security, Bangladesh-Specific Technologies, Implementation Roadmap, Cost Analysis, Risk Mitigation, and Success Criteria)?

The document is comprehensive and covers all critical aspects. The remaining sections are equally detailed and important for implementation.
