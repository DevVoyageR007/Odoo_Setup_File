# Frontend Architecture Document

## Smart Distribution E-Commerce Platform

**Document ID:** FED-ARCH-001  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Architecture Team  
**Status:** Draft  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 5, 2026 | Architecture Team | Initial structure | Pending |
| 1.0 | Feb 8, 2026 | Architecture Team | Complete architecture | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Architecture Overview](#2-architecture-overview)
3. [Technology Stack](#3-technology-stack)
4. [Application Architecture](#4-application-architecture)
5. [Component Architecture](#5-component-architecture)
6. [Data Flow Architecture](#6-data-flow-architecture)
7. [State Management](#7-state-management)
8. [Performance Architecture](#8-performance-architecture)
9. [Security Architecture](#9-security-architecture)
10. [Deployment Architecture](#10-deployment-architecture)
11. [Appendices](#11-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines the frontend architecture for the Smart Distribution E-Commerce Platform, built with Next.js 14+, React 18, TypeScript, and TailwindCSS. The architecture supports a mobile-first, PWA-enabled e-commerce experience optimized for Bangladesh's market conditions.

### 1.2 Architecture Goals

| Goal | Target | Measurement |
|------|--------|-------------|
| Performance | <3s LCP on 3G | Lighthouse score ≥90 |
| Reliability | 99.9% uptime | Uptime monitoring |
| Scalability | 10,000 concurrent users | Load testing |
| Maintainability | <2h feature delivery | Cycle time metrics |
| SEO | 95% crawlability | Search Console |

### 1.3 Key Architectural Decisions

| Decision | Rationale | Trade-off |
|----------|-----------|-----------|
| Next.js 14+ App Router | Server Components, streaming, layouts | Learning curve for team |
| TypeScript Strict Mode | Type safety, IDE support | Initial development slower |
| Headless Architecture | Decoupled from Odoo backend | API complexity |
| PWA with offline support | Bangladesh network conditions | Service worker maintenance |
| Zustand + React Query | Optimal state separation | Two state libraries |

---

## 2. Architecture Overview

### 2.1 High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │                    Next.js 14+ Application                       │    │
│  │                                                                  │    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │    │
│  │  │   Browser   │  │    PWA      │  │   Service Worker        │  │    │
│  │  │   (SSR)     │  │   (Cached)  │  │   (Background Sync)     │  │    │
│  │  └─────────────┘  └─────────────┘  └─────────────────────────┘  │    │
│  │                                                                  │    │
│  │  ┌───────────────────────────────────────────────────────────┐  │    │
│  │  │              React Component Tree                          │  │    │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │  │    │
│  │  │  │   App    │  │  Layout  │  │   Page   │  │ Component│  │  │    │
│  │  │  │  Router  │  │   Root   │  │  Server  │  │  Client  │  │  │    │
│  │  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │  │    │
│  │  └───────────────────────────────────────────────────────────┘  │    │
│  │                                                                  │    │
│  │  ┌───────────────────────────────────────────────────────────┐  │    │
│  │  │                    State Management                        │  │    │
│  │  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐   │  │    │
│  │  │  │   Zustand   │  │ React Query │  │   Context API   │   │  │    │
│  │  │  │ (UI State)  │  │ (Server)    │  │   (Theming)     │   │  │    │
│  │  │  └─────────────┘  └─────────────┘  └─────────────────┘   │  │    │
│  │  └───────────────────────────────────────────────────────────┘  │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                          │
├─────────────────────────────────────────────────────────────────────────┤
│                     API GATEWAY LAYER                                    │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │
│  │  GraphQL     │  │   REST API   │  │  WebSocket   │  │   Webhook   │  │
│  │  (Apollo)    │  │  (Odoo RPC)  │  │  (Realtime)  │  │  (Events)   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  └─────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                     BACKEND LAYER (Odoo 19 CE)                          │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────────┐  │
│  │ E-Commerce API  │  │  Inventory API  │  │   Order Management API  │  │
│  └─────────────────┘  └─────────────────┘  └─────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Architecture Principles

1. **Mobile-First Design**: All components designed for mobile, enhanced for desktop
2. **Progressive Enhancement**: Core functionality works without JavaScript
3. **Performance Budget**: Bundle size < 200KB initial, < 500KB total
4. **Accessibility First**: WCAG 2.1 AA compliance mandatory
5. **Type Safety**: 100% TypeScript coverage with strict mode

---

## 3. Technology Stack

### 3.1 Core Technologies

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| Framework | Next.js | 14.2+ | React framework with App Router |
| UI Library | React | 18.3+ | Component library |
| Language | TypeScript | 5.4+ | Type safety |
| Styling | TailwindCSS | 3.4+ | Utility-first CSS |
| Components | shadcn/ui | Latest | Accessible UI components |

### 3.2 State Management

| Library | Purpose | Use Case |
|---------|---------|----------|
| Zustand | Global client state | Cart, user preferences, UI state |
| React Query | Server state | API data, caching, synchronization |
| Context API | Theme, locale | Cross-cutting concerns |

### 3.3 Supporting Libraries

```typescript
// Core dependencies
{
  "dependencies": {
    "next": "^14.2.0",
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "typescript": "^5.4.0",
    
    // State Management
    "zustand": "^4.5.0",
    "@tanstack/react-query": "^5.0.0",
    
    // UI Components
    "@radix-ui/react-*": "latest",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.2.0",
    
    // Forms & Validation
    "react-hook-form": "^7.50.0",
    "zod": "^3.22.0",
    "@hookform/resolvers": "^3.3.0",
    
    // PWA
    "next-pwa": "^5.6.0",
    "workbox-*": "^7.0.0",
    
    // Internationalization
    "next-i18next": "^15.0.0",
    "i18next": "^23.0.0",
    
    // Analytics
    "@vercel/analytics": "^1.0.0"
  }
}
```

---

## 4. Application Architecture

### 4.1 App Router Structure

```
app/
├── (shop)/                          # Shop route group
│   ├── layout.tsx                   # Shop layout
│   ├── page.tsx                     # Homepage
│   ├── products/
│   │   ├── page.tsx                 # Product listing
│   │   ├── [slug]/
│   │   │   └── page.tsx             # Product detail
│   │   └── loading.tsx              # Loading UI
│   ├── categories/
│   │   └── [slug]/
│   │       └── page.tsx             # Category page
│   ├── cart/
│   │   └── page.tsx                 # Shopping cart
│   ├── checkout/
│   │   ├── page.tsx                 # Checkout
│   │   └── success/
│   │       └── page.tsx             # Order confirmation
│   └── search/
│       └── page.tsx                 # Search results
│
├── (account)/                       # Account route group
│   ├── layout.tsx                   # Account layout
│   ├── page.tsx                     # Dashboard
│   ├── orders/
│   │   ├── page.tsx                 # Order history
│   │   └── [id]/
│   │       └── page.tsx             # Order detail
│   ├── addresses/
│   │   └── page.tsx                 # Manage addresses
│   └── profile/
│       └── page.tsx                 # Profile settings
│
├── api/                             # API routes
│   ├── auth/
│   │   └── [...nextauth]/
│   │       └── route.ts
│   ├── products/
│   │   └── route.ts
│   └── orders/
│       └── route.ts
│
├── layout.tsx                       # Root layout
├── loading.tsx                      # Global loading
├── error.tsx                        # Global error
├── not-found.tsx                    # 404 page
└── globals.css                      # Global styles
```

### 4.2 Rendering Strategy

| Route Pattern | Strategy | Rationale |
|--------------|----------|-----------|
| `/` (Home) | ISR | Static with revalidation for dynamic content |
| `/products` | SSR | SEO-critical, dynamic filtering |
| `/products/[slug]` | ISR | Product details with stale-while-revalidate |
| `/cart` | CSR | User-specific, no SEO need |
| `/checkout` | CSR | Sensitive, user-specific |
| `/account/*` | CSR | Authentication required |
| `/api/*` | Edge/Node | API endpoints |

### 4.3 Server vs Client Components

```typescript
// Server Component (default)
// app/products/page.tsx
import { ProductGrid } from '@/components/product-grid';
import { getProducts } from '@/lib/api/products';

export default async function ProductsPage() {
  const products = await getProducts();
  
  return (
    <main>
      <h1>Our Products</h1>
      <ProductGrid products={products} />
    </main>
  );
}

// Client Component
// components/product-grid.tsx
'use client';

import { useState } from 'react';
import { ProductCard } from './product-card';

export function ProductGrid({ products }: { products: Product[] }) {
  const [filter, setFilter] = useState('');
  
  return (
    <div>
      <FilterBar onFilterChange={setFilter} />
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {products.map(product => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>
    </div>
  );
}
```

---

## 5. Component Architecture

### 5.1 Component Hierarchy

```
App (Root Layout)
├── Providers (Context, QueryClient)
│   └── ThemeProvider
│   └── AuthProvider
│   └── CartProvider
│
├── Layout Components
│   ├── Header
│   │   ├── Navigation
│   │   ├── SearchBar
│   │   ├── CartIcon
│   │   └── UserMenu
│   ├── Main Content
│   │   └── Page-Specific Layout
│   └── Footer
│       ├── Links
│       ├── Newsletter
│       └── Social
│
└── Page Components
    ├── Server Components (data fetching)
    └── Client Components (interactivity)
        ├── UI Components (shadcn/ui)
        ├── Feature Components
        └── Shared Components
```

### 5.2 Component Categories

| Category | Location | Examples | Pattern |
|----------|----------|----------|---------|
| Server Components | `app/**/page.tsx` | ProductPage, CategoryPage | Async data fetching |
| Client Components | `components/*` | CartProvider, SearchModal | 'use client' directive |
| UI Components | `components/ui/*` | Button, Input, Dialog | shadcn/ui base |
| Feature Components | `features/*/components` | ProductCard, CartItem | Domain-specific |
| Shared Components | `components/shared/*` | Loading, ErrorBoundary | Reusable utilities |

### 5.3 Component Composition Pattern

```typescript
// Composable component structure
// components/product-card.tsx
import { Card, CardHeader, CardContent, CardFooter } from '@/components/ui/card';

interface ProductCardProps {
  product: Product;
  children?: React.ReactNode;
}

export function ProductCard({ product, children }: ProductCardProps) {
  return (
    <Card className="group">
      <CardHeader className="p-0">
        <ProductImage 
          src={product.image} 
          alt={product.name}
          className="aspect-square"
        />
      </CardHeader>
      <CardContent className="p-4">
        <ProductInfo 
          name={product.name}
          price={product.price}
          rating={product.rating}
        />
      </CardContent>
      <CardFooter className="p-4 pt-0">
        {children || <AddToCartButton product={product} />}
      </CardFooter>
    </Card>
  );
}

// Usage with composition
<ProductCard product={product}>
  <CustomActions>
    <AddToCartButton variant="outline" />
    <WishlistButton />
  </CustomActions>
</ProductCard>
```

---

## 6. Data Flow Architecture

### 6.1 Data Flow Patterns

```
┌─────────────────────────────────────────────────────────────────┐
│                    DATA FLOW ARCHITECTURE                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  SERVER STATE (React Query)                                     │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  QueryClient                                            │   │
│  │  ├── products/list (staleTime: 5min)                   │   │
│  │  ├── products/[id] (staleTime: 10min)                  │   │
│  │  ├── cart (staleTime: 0, refetchOnWindowFocus: true)   │   │
│  │  └── user/profile (staleTime: 5min)                    │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          │                                       │
│                          ▼                                       │
│  API LAYER                                                      │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  /lib/api/                                              │   │
│  │  ├── products.ts  → GET /api/products                   │   │
│  │  ├── cart.ts      → POST /api/cart                      │   │
│  │  └── orders.ts    → POST /api/orders                    │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          │                                       │
│                          ▼                                       │
│  BACKEND (Odoo 19 CE)                                           │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Custom Controllers → JSON-RPC → Odoo Models           │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
│  CLIENT STATE (Zustand)                                         │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Store                                                  │   │
│  │  ├── ui.sidebarOpen                                     │   │
│  │  ├── ui.theme                                          │   │
│  │  ├── filters.active                                    │   │
│  │  └── notifications.list                                │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 6.2 React Query Configuration

```typescript
// lib/query-client.ts
import { QueryClient } from '@tanstack/react-query';

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5, // 5 minutes
      gcTime: 1000 * 60 * 30,   // 30 minutes
      retry: 3,
      retryDelay: (attemptIndex) => Math.min(1000 * 2 ** attemptIndex, 30000),
      refetchOnWindowFocus: true,
      refetchOnReconnect: true,
    },
    mutations: {
      retry: 1,
    },
  },
});

// hooks/use-products.ts
import { useQuery } from '@tanstack/react-query';

export function useProducts(filters?: ProductFilters) {
  return useQuery({
    queryKey: ['products', filters],
    queryFn: () => fetchProducts(filters),
    staleTime: 1000 * 60 * 5,
  });
}

export function useProduct(slug: string) {
  return useQuery({
    queryKey: ['product', slug],
    queryFn: () => fetchProduct(slug),
    staleTime: 1000 * 60 * 10,
  });
}
```

### 6.3 Zustand Store Structure

```typescript
// stores/cart-store.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface CartItem {
  productId: string;
  quantity: number;
  variantId?: string;
}

interface CartState {
  items: CartItem[];
  isOpen: boolean;
  
  // Actions
  addItem: (item: CartItem) => void;
  removeItem: (productId: string) => void;
  updateQuantity: (productId: string, quantity: number) => void;
  clearCart: () => void;
  toggleCart: () => void;
  
  // Computed
  totalItems: () => number;
  totalPrice: () => number;
}

export const useCartStore = create<CartState>()(
  persist(
    (set, get) => ({
      items: [],
      isOpen: false,
      
      addItem: (item) => set((state) => ({
        items: [...state.items, item],
      })),
      
      removeItem: (productId) => set((state) => ({
        items: state.items.filter(i => i.productId !== productId),
      })),
      
      updateQuantity: (productId, quantity) => set((state) => ({
        items: state.items.map(i => 
          i.productId === productId ? { ...i, quantity } : i
        ),
      })),
      
      clearCart: () => set({ items: [] }),
      toggleCart: () => set((state) => ({ isOpen: !state.isOpen })),
      
      totalItems: () => get().items.reduce((sum, i) => sum + i.quantity, 0),
      totalPrice: () => get().items.reduce((sum, i) => sum + (i.quantity * i.price), 0),
    }),
    {
      name: 'smart-distribution-cart',
      partialize: (state) => ({ items: state.items }),
    }
  )
);
```

---

## 7. State Management

### 7.1 State Classification

| State Type | Storage | Examples | Management |
|------------|---------|----------|------------|
| Server State | Cache | Products, orders, user data | React Query |
| Global Client | LocalStorage | Cart, user preferences | Zustand + persist |
| Global Client | Memory | UI state, filters | Zustand |
| Local | Component | Form inputs, toggles | useState/useReducer |
| URL | Query params | Search, filters, pagination | nuqs/next/navigation |

### 7.2 State Management Decision Tree

```
Is the state from server?
├── YES → React Query
│   └── Does it need real-time updates?
│       ├── YES → WebSocket + React Query
│       └── NO → Standard React Query
│
└── NO (client-only)
    └── Does it need to persist across sessions?
        ├── YES → Zustand + persist middleware
        └── NO → Zustand (memory only)
            └── Is it local to a component tree?
                ├── YES → useState/useReducer
                └── NO → Zustand (global)
```

---

## 8. Performance Architecture

### 8.1 Performance Budget

| Metric | Budget | Target |
|--------|--------|--------|
| First Contentful Paint (FCP) | < 1.8s | < 1.5s |
| Largest Contentful Paint (LCP) | < 2.5s | < 2.0s |
| Time to Interactive (TTI) | < 3.8s | < 3.0s |
| Cumulative Layout Shift (CLS) | < 0.1 | < 0.05 |
| Total Blocking Time (TBT) | < 200ms | < 150ms |
| First Input Delay (FID) | < 100ms | < 50ms |
| Bundle Size (Initial) | < 200KB | < 150KB |
| Bundle Size (Total) | < 500KB | < 400KB |

### 8.2 Optimization Strategies

```typescript
// 1. Image Optimization
import Image from 'next/image';

<Image
  src="/product-image.jpg"
  alt="Product"
  width={800}
  height={600}
  priority={index < 4} // Priority load for above-fold
  placeholder="blur"
  blurDataURL="data:image/jpeg;base64,..."
/>

// 2. Code Splitting
import dynamic from 'next/dynamic';

const ProductReviews = dynamic(
  () => import('@/components/product-reviews'),
  {
    loading: () => <ReviewsSkeleton />,
    ssr: false,
  }
);

// 3. Route Prefetching
// Automatic in Next.js App Router for visible links

// 4. Streaming
// app/page.tsx
import { Suspense } from 'react';

export default function Page() {
  return (
    <>
      <Hero /> {/* Static, loads immediately */}
      <Suspense fallback={<ProductGridSkeleton />}>
        <ProductGrid /> {/* Streamed when ready */}
      </Suspense>
    </>
  );
}

// 5. Font Optimization
import { Inter } from 'next/font/google';

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-inter',
});
```

### 8.3 Caching Strategy

| Layer | Strategy | TTL | Invalidation |
|-------|----------|-----|--------------|
| CDN (Vercel Edge) | Static assets | 1 year | File hash |
| CDN (ISR) | Page cache | 60s | On-demand revalidate |
| React Query | Server state | 5-10 min | Mutation-based |
| Browser | Service Worker | Varies | Cache-first, network fallback |
| LocalStorage | Cart, preferences | Persistent | User action |

---

## 9. Security Architecture

### 9.1 Security Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                        SECURITY LAYERS                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Layer 1: Application Security                                   │
│  ├── Input validation (Zod schemas)                             │
│  ├── XSS protection (React's automatic escaping)                │
│  ├── CSRF tokens (SameSite cookies)                             │
│  └── Content Security Policy                                    │
│                                                                  │
│  Layer 2: Authentication & Authorization                         │
│  ├── JWT with secure httpOnly cookies                           │
│  ├── Session management                                         │
│  └── Role-based access control                                  │
│                                                                  │
│  Layer 3: API Security                                           │
│  ├── Rate limiting                                              │
│  ├── API key management                                         │
│  └── Request/response sanitization                              │
│                                                                  │
│  Layer 4: Infrastructure Security                                │
│  ├── HTTPS/TLS 1.3                                              │
│  ├── DDoS protection                                            │
│  └── WAF rules                                                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 9.2 Content Security Policy

```typescript
// next.config.js
const cspHeader = `
  default-src 'self';
  script-src 'self' 'unsafe-eval' 'unsafe-inline';
  style-src 'self' 'unsafe-inline';
  img-src 'self' blob: data: https://cdn.smartdistributionbd.com;
  font-src 'self';
  object-src 'none';
  base-uri 'self';
  form-action 'self';
  frame-ancestors 'none';
  upgrade-insecure-requests;
`;

module.exports = {
  async headers() {
    return [
      {
        source: '/:path*',
        headers: [
          {
            key: 'Content-Security-Policy',
            value: cspHeader.replace(/\n/g, ' '),
          },
        ],
      },
    ];
  },
};
```

---

## 10. Deployment Architecture

### 10.1 Deployment Pipeline

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Local     │ →  │     CI      │ →  │   Staging   │ →  │  Production │
│ Development │    │   (GitHub   │    │  (Vercel)   │    │   (Vercel)  │
│             │    │   Actions)  │    │             │    │             │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                          │
                    ┌─────┴─────┐
                    ▼           ▼
              ┌─────────┐  ┌─────────┐
              │  Lint   │  │  Test   │
              │  Check  │  │  Suite  │
              └─────────┘  └─────────┘
```

### 10.2 Environment Configuration

```typescript
// lib/env.ts
import { z } from 'zod';

const envSchema = z.object({
  NODE_ENV: z.enum(['development', 'production', 'test']),
  NEXT_PUBLIC_API_URL: z.string().url(),
  NEXT_PUBLIC_SITE_URL: z.string().url(),
  NEXT_PUBLIC_GA_ID: z.string().optional(),
  // Server-only
  API_SECRET: z.string().min(32),
  JWT_SECRET: z.string().min(32),
  REDIS_URL: z.string().url(),
});

export const env = envSchema.parse(process.env);
```

---

## 11. Appendices

### Appendix A: Directory Structure

```
src/
├── app/                      # Next.js App Router
│   ├── (shop)/              # Route groups
│   ├── (account)/
│   ├── api/                 # API routes
│   ├── layout.tsx
│   ├── page.tsx
│   └── globals.css
│
├── components/               # React components
│   ├── ui/                  # shadcn/ui components
│   ├── shared/              # Shared components
│   ├── layout/              # Layout components
│   └── providers/           # Context providers
│
├── features/                 # Feature-based modules
│   ├── products/
│   ├── cart/
│   ├── checkout/
│   └── auth/
│
├── hooks/                    # Custom React hooks
│   ├── use-cart.ts
│   ├── use-auth.ts
│   └── use-products.ts
│
├── lib/                      # Utilities
│   ├── api/                 # API clients
│   ├── utils/               # Helper functions
│   ├── constants/           # Constants
│   └── types/               # TypeScript types
│
├── stores/                   # Zustand stores
│   ├── cart-store.ts
│   └── ui-store.ts
│
├── styles/                   # Global styles
│   └── tailwind.config.ts
│
├── public/                   # Static assets
│   ├── images/
│   ├── fonts/
│   └── manifest.json
│
└── tests/                    # Test files
    ├── unit/
    ├── integration/
    └── e2e/
```

### Appendix B: Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Components | PascalCase | `ProductCard.tsx` |
| Hooks | camelCase with use prefix | `useCart.ts` |
| Utils | camelCase | `formatPrice.ts` |
| Types/Interfaces | PascalCase | `Product.ts` |
| Constants | UPPER_SNAKE_CASE | `API_BASE_URL` |
| CSS Classes | kebab-case | `product-card` |
| Files/Folders | kebab-case | `product-grid.tsx` |

### Appendix C: References

- [Next.js 14 Documentation](https://nextjs.org/docs)
- [React 18 Documentation](https://react.dev/)
- [TailwindCSS Documentation](https://tailwindcss.com/docs)
- [shadcn/ui Components](https://ui.shadcn.com/)
- [TanStack Query Documentation](https://tanstack.com/query/latest)
- [Zustand Documentation](https://docs.pmnd.rs/zustand)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

---

**Document Owner:** Frontend Architecture Team  
**Review Cycle:** Monthly  
**Next Review:** March 8, 2026
