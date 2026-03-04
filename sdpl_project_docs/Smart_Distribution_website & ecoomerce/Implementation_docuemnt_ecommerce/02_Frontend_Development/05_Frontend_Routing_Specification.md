# Frontend Routing Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-RTS-005  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Overview](#1-overview)
2. [Route Structure](#2-route-structure)
3. [Route Groups](#3-route-groups)
4. [Dynamic Routes](#4-dynamic-routes)
5. [Route Guards](#5-route-guards)
6. [Navigation Patterns](#6-navigation-patterns)
7. [Deep Linking](#7-deep-linking)
8. [SEO & Metadata](#8-seo--metadata)

---

## 1. Overview

This document specifies the routing architecture for the Smart Distribution E-Commerce platform using Next.js 14+ App Router.

### 1.1 Route Categories

| Category | Base Path | Auth Required | Description |
|----------|-----------|---------------|-------------|
| Public | `/` | No | Homepage, products, categories |
| Product | `/products` | No | Product listing, detail pages |
| Category | `/categories` | No | Category browsing |
| Cart | `/cart` | No | Shopping cart |
| Checkout | `/checkout` | Yes | Order checkout flow |
| Account | `/account` | Yes | User dashboard |
| Auth | `/auth` | No (redirect if auth) | Login, register |
| Static | `/about`, `/contact` | No | Informational pages |

---

## 2. Route Structure

### 2.1 Complete Route Map

```
PUBLIC ROUTES
├── /                           [Homepage]
├── /products                   [Product Listing]
│   └── /[slug]                 [Product Detail]
├── /categories                 [All Categories]
│   └── /[slug]                 [Category Detail]
├── /search                     [Search Results]
├── /cart                       [Shopping Cart]
├── /about                      [About Us]
├── /contact                    [Contact]
├── /faq                        [FAQ]
├── /shipping-policy            [Shipping Policy]
├── /return-policy              [Return Policy]
├── /privacy-policy             [Privacy Policy]
├── /terms                      [Terms of Service]
└── /sitemap.xml                [XML Sitemap]

AUTHENTICATION ROUTES
├── /auth/login                 [Login]
├── /auth/register              [Register]
├── /auth/forgot-password       [Forgot Password]
├── /auth/reset-password        [Reset Password]
└── /auth/verify-email          [Email Verification]

CHECKOUT ROUTES (Auth Required)
├── /checkout                   [Checkout Page]
└── /checkout/success           [Order Confirmation]
    └── /[orderId]              [Order Success Detail]

ACCOUNT ROUTES (Auth Required)
├── /account                    [Dashboard]
├── /account/orders             [Order History]
│   └── /[id]                   [Order Detail]
├── /account/addresses          [Manage Addresses]
│   ├── /new                    [Add Address]
│   └── /[id]/edit              [Edit Address]
├── /account/profile            [Profile Settings]
├── /account/wishlist           [Wishlist]
└── /account/notifications      [Notification Preferences]

API ROUTES
├── /api/auth/*                 [Authentication API]
├── /api/products               [Products API]
├── /api/cart                   [Cart API]
├── /api/orders                 [Orders API]
├── /api/categories             [Categories API]
├── /api/search                 [Search API]
└── /api/webhooks/*             [Webhook Handlers]
```

### 2.2 File Structure

```
app/
├── page.tsx                    # /
├── layout.tsx                  # Root layout
├── loading.tsx                 # Global loading
├── error.tsx                   # Global error
├── not-found.tsx               # 404
├── sitemap.ts                  # Dynamic sitemap
│
├── (public)/                   # Public route group
│   ├── layout.tsx              # Public layout
│   ├── page.tsx                # Homepage
│   ├── products/
│   │   ├── page.tsx            # /products
│   │   └── [slug]/
│   │       └── page.tsx        # /products/[slug]
│   ├── categories/
│   │   ├── page.tsx            # /categories
│   │   └── [slug]/
│   │       └── page.tsx        # /categories/[slug]
│   ├── search/
│   │   └── page.tsx            # /search
│   ├── cart/
│   │   └── page.tsx            # /cart
│   ├── about/
│   │   └── page.tsx            # /about
│   └── contact/
│       └── page.tsx            # /contact
│
├── (checkout)/                 # Checkout route group
│   ├── layout.tsx              # Checkout layout
│   ├── checkout/
│   │   ├── page.tsx            # /checkout
│   │   └── success/
│   │       └── [orderId]/
│   │           └── page.tsx    # /checkout/success/[orderId]
│
├── (account)/                  # Account route group
│   ├── layout.tsx              # Account layout
│   ├── account/
│   │   ├── page.tsx            # /account
│   │   ├── orders/
│   │   │   ├── page.tsx        # /account/orders
│   │   │   └── [id]/
│   │   │       └── page.tsx    # /account/orders/[id]
│   │   ├── addresses/
│   │   │   ├── page.tsx        # /account/addresses
│   │   │   ├── new/
│   │   │   │   └── page.tsx    # /account/addresses/new
│   │   │   └── [id]/
│   │   │       └── edit/
│   │   │           └── page.tsx # /account/addresses/[id]/edit
│   │   ├── profile/
│   │   │   └── page.tsx        # /account/profile
│   │   ├── wishlist/
│   │   │   └── page.tsx        # /account/wishlist
│   │   └── notifications/
│   │       └── page.tsx        # /account/notifications
│
├── auth/
│   ├── login/
│   │   └── page.tsx            # /auth/login
│   ├── register/
│   │   └── page.tsx            # /auth/register
│   ├── forgot-password/
│   │   └── page.tsx            # /auth/forgot-password
│   ├── reset-password/
│   │   └── page.tsx            # /auth/reset-password
│   └── verify-email/
│       └── page.tsx            # /auth/verify-email
│
└── api/                        # API routes
    ├── auth/
    │   └── [...nextauth]/
    │       └── route.ts
    ├── products/
    │   └── route.ts
    └── ...
```

---

## 3. Route Groups

### 3.1 Public Route Group

```typescript
// app/(public)/layout.tsx
import { Header } from '@/components/layout/header';
import { Footer } from '@/components/layout/footer';
import { PromoBanner } from '@/components/layout/promo-banner';

export default function PublicLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <>
      <PromoBanner />
      <Header />
      <main className="min-h-screen">{children}</main>
      <Footer />
    </>
  );
}
```

### 3.2 Checkout Route Group

```typescript
// app/(checkout)/layout.tsx
import { redirect } from 'next/navigation';
import { getSession } from '@/lib/auth/session';
import { CheckoutHeader } from '@/components/checkout/checkout-header';
import { CheckoutProgress } from '@/components/checkout/checkout-progress';

export default async function CheckoutLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const session = await getSession();
  
  if (!session) {
    redirect('/auth/login?redirect=/checkout');
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <CheckoutHeader />
      <div className="container mx-auto py-8">
        <CheckoutProgress />
        {children}
      </div>
    </div>
  );
}
```

### 3.3 Account Route Group

```typescript
// app/(account)/layout.tsx
import { redirect } from 'next/navigation';
import { getSession } from '@/lib/auth/session';
import { AccountSidebar } from '@/components/account/account-sidebar';
import { AccountHeader } from '@/components/account/account-header';

export default async function AccountLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const session = await getSession();
  
  if (!session) {
    redirect('/auth/login?redirect=/account');
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <AccountHeader user={session.user} />
      <div className="container mx-auto py-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          <aside className="md:col-span-1">
            <AccountSidebar />
          </aside>
          <main className="md:col-span-3">
            {children}
          </main>
        </div>
      </div>
    </div>
  );
}
```

---

## 4. Dynamic Routes

### 4.1 Product Detail Route

```typescript
// app/(public)/products/[slug]/page.tsx
import { notFound } from 'next/navigation';
import { Metadata } from 'next';
import { getProduct, getAllProductSlugs } from '@/lib/api/products';
import { ProductDetail } from '@/components/products/product-detail';

// Generate static paths at build time
export async function generateStaticParams() {
  const slugs = await getAllProductSlugs();
  return slugs.map((slug) => ({ slug }));
}

// Generate metadata for SEO
export async function generateMetadata({ 
  params 
}: { 
  params: { slug: string } 
}): Promise<Metadata> {
  const product = await getProduct(params.slug);
  
  if (!product) {
    return { title: 'Product Not Found' };
  }
  
  return {
    title: `${product.name} | Smart Distribution`,
    description: product.description.slice(0, 160),
    openGraph: {
      title: product.name,
      description: product.description,
      images: [{ url: product.image }],
      type: 'product',
    },
    alternates: {
      canonical: `/products/${params.slug}`,
    },
  };
}

// Revalidate every hour
export const revalidate = 3600;

export default async function ProductPage({
  params,
}: {
  params: { slug: string };
}) {
  const product = await getProduct(params.slug);
  
  if (!product) {
    notFound();
  }

  return <ProductDetail product={product} />;
}
```

### 4.2 Category Route

```typescript
// app/(public)/categories/[slug]/page.tsx
import { notFound } from 'next/navigation';
import { Metadata } from 'next';
import { getCategory, getAllCategorySlugs } from '@/lib/api/categories';
import { CategoryView } from '@/components/categories/category-view';

export async function generateStaticParams() {
  const slugs = await getAllCategorySlugs();
  return slugs.map((slug) => ({ slug }));
}

export async function generateMetadata({ 
  params 
}: { 
  params: { slug: string } 
}): Promise<Metadata> {
  const category = await getCategory(params.slug);
  
  if (!category) {
    return { title: 'Category Not Found' };
  }
  
  return {
    title: `${category.name} Products | Smart Distribution`,
    description: `Browse ${category.name} products at Smart Distribution.`,
  };
}

export const revalidate = 3600;

export default async function CategoryPage({
  params,
  searchParams,
}: {
  params: { slug: string };
  searchParams: { 
    page?: string;
    sort?: string;
    price?: string;
  };
}) {
  const category = await getCategory(params.slug);
  
  if (!category) {
    notFound();
  }

  return (
    <CategoryView 
      category={category}
      searchParams={searchParams}
    />
  );
}
```

---

## 5. Route Guards

### 5.1 Middleware Configuration

```typescript
// middleware.ts
import { NextResponse } from 'next/navigation';
import type { NextRequest } from 'next/server';
import { verifyToken } from '@/lib/auth/jwt';

// Route configurations
const protectedRoutes = ['/checkout', '/account'];
const authRoutes = ['/auth/login', '/auth/register', '/auth/forgot-password'];

export async function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;
  const token = request.cookies.get('auth-token')?.value;
  
  // Check if route is protected
  const isProtectedRoute = protectedRoutes.some(route => 
    pathname.startsWith(route)
  );
  
  const isAuthRoute = authRoutes.some(route => 
    pathname.startsWith(route)
  );
  
  // Verify authentication
  const isAuthenticated = token ? await verifyToken(token) : false;
  
  // Redirect unauthenticated users from protected routes
  if (isProtectedRoute && !isAuthenticated) {
    const loginUrl = new URL('/auth/login', request.url);
    loginUrl.searchParams.set('redirect', pathname);
    return NextResponse.redirect(loginUrl);
  }
  
  // Redirect authenticated users from auth routes
  if (isAuthRoute && isAuthenticated) {
    const redirectUrl = request.nextUrl.searchParams.get('redirect') || '/account';
    return NextResponse.redirect(new URL(redirectUrl, request.url));
  }
  
  return NextResponse.next();
}

export const config = {
  matcher: [
    '/checkout/:path*',
    '/account/:path*',
    '/auth/:path*',
  ],
};
```

### 5.2 Client-Side Guard

```typescript
// components/auth/auth-guard.tsx
'use client';

import { useEffect } from 'react';
import { useRouter, usePathname } from 'next/navigation';
import { useAuth } from '@/contexts/auth-context';

export function AuthGuard({ children }: { children: React.ReactNode }) {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();
  const pathname = usePathname();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push(`/auth/login?redirect=${encodeURIComponent(pathname)}`);
    }
  }, [isAuthenticated, isLoading, pathname, router]);

  if (isLoading) {
    return <LoadingScreen />;
  }

  if (!isAuthenticated) {
    return null;
  }

  return <>{children}</>;
}
```

---

## 6. Navigation Patterns

### 6.1 Breadcrumbs

```typescript
// components/layout/breadcrumbs.tsx
'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { ChevronRight, Home } from 'lucide-react';

const routeLabels: Record<string, string> = {
  products: 'Products',
  categories: 'Categories',
  cart: 'Shopping Cart',
  checkout: 'Checkout',
  account: 'My Account',
  orders: 'My Orders',
  addresses: 'Addresses',
  profile: 'Profile',
  wishlist: 'Wishlist',
};

export function Breadcrumbs() {
  const pathname = usePathname();
  const segments = pathname.split('/').filter(Boolean);

  if (pathname === '/') return null;

  return (
    <nav aria-label="Breadcrumb" className="py-4">
      <ol className="flex items-center space-x-2 text-sm">
        <li>
          <Link href="/" className="text-gray-500 hover:text-gray-700">
            <Home className="h-4 w-4" />
          </Link>
        </li>
        {segments.map((segment, index) => {
          const href = '/' + segments.slice(0, index + 1).join('/');
          const isLast = index === segments.length - 1;
          const label = routeLabels[segment] || segment;

          return (
            <li key={href} className="flex items-center">
              <ChevronRight className="h-4 w-4 text-gray-400 mx-2" />
              {isLast ? (
                <span className="text-gray-900 font-medium">{label}</span>
              ) : (
                <Link href={href} className="text-gray-500 hover:text-gray-700">
                  {label}
                </Link>
              )}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}
```

### 6.2 Active Link

```typescript
// components/ui/active-link.tsx
'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { cn } from '@/lib/utils';

interface ActiveLinkProps {
  href: string;
  children: React.ReactNode;
  className?: string;
  activeClassName?: string;
  exact?: boolean;
}

export function ActiveLink({
  href,
  children,
  className,
  activeClassName = 'text-blue-600',
  exact = false,
}: ActiveLinkProps) {
  const pathname = usePathname();
  const isActive = exact 
    ? pathname === href 
    : pathname.startsWith(href);

  return (
    <Link
      href={href}
      className={cn(className, isActive && activeClassName)}
    >
      {children}
    </Link>
  );
}
```

---

## 7. Deep Linking

### 7.1 Product Filters Deep Linking

```typescript
// hooks/use-filtered-products.ts
import { useSearchParams } from 'next/navigation';

export function useFilteredProducts() {
  const searchParams = useSearchParams();
  
  const filters = {
    category: searchParams.get('category') || undefined,
    minPrice: Number(searchParams.get('minPrice')) || undefined,
    maxPrice: Number(searchParams.get('maxPrice')) || undefined,
    sortBy: searchParams.get('sort') || 'popular',
    page: Number(searchParams.get('page')) || 1,
    brands: searchParams.getAll('brand'),
  };

  const updateFilters = (newFilters: Partial<typeof filters>) => {
    const params = new URLSearchParams(searchParams);
    
    Object.entries(newFilters).forEach(([key, value]) => {
      if (value === undefined || value === null) {
        params.delete(key);
      } else if (Array.isArray(value)) {
        params.delete(key);
        value.forEach(v => params.append(key, v));
      } else {
        params.set(key, String(value));
      }
    });
    
    window.history.pushState(null, '', `?${params.toString()}`);
  };

  return { filters, updateFilters };
}
```

### 7.2 Shareable Cart URL

```typescript
// lib/cart/share.ts
export function generateCartShareUrl(items: CartItem[]): string {
  const cartData = items.map(item => ({
    p: item.productId,
    q: item.quantity,
    v: item.variantId,
  }));
  
  const encoded = btoa(JSON.stringify(cartData));
  return `${window.location.origin}/cart?shared=${encoded}`;
}

export function parseSharedCart(url: string): CartItem[] | null {
  try {
    const params = new URL(url).searchParams;
    const shared = params.get('shared');
    
    if (!shared) return null;
    
    const decoded = JSON.parse(atob(shared));
    return decoded.map((item: any) => ({
      productId: item.p,
      quantity: item.q,
      variantId: item.v,
    }));
  } catch {
    return null;
  }
}
```

---

## 8. SEO & Metadata

### 8.1 Dynamic Metadata

```typescript
// lib/metadata.ts
import { Metadata } from 'next';

export const defaultMetadata: Metadata = {
  title: {
    template: '%s | Smart Distribution',
    default: 'Smart Distribution - Premium FMCG Products in Bangladesh',
  },
  description: 'Your trusted source for premium baby care, household, and food products in Bangladesh. Shop Nannys, SmartCare, and more.',
  keywords: ['FMCG', 'baby care', 'household products', 'Bangladesh', 'online shopping'],
  authors: [{ name: 'Smart Distribution' }],
  metadataBase: new URL('https://smartdistributionbd.com'),
  openGraph: {
    type: 'website',
    locale: 'en_BD',
    siteName: 'Smart Distribution',
  },
  twitter: {
    card: 'summary_large_image',
    site: '@smartdistribution',
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
  verification: {
    google: 'your-google-verification-code',
  },
};

export function generateProductMetadata(product: Product): Metadata {
  return {
    title: `${product.name} | Smart Distribution`,
    description: product.metaDescription || product.description.slice(0, 160),
    openGraph: {
      title: product.name,
      description: product.description,
      images: [
        {
          url: product.image,
          width: 800,
          height: 600,
          alt: product.name,
        },
      ],
      type: 'product',
    },
    alternates: {
      canonical: `/products/${product.slug}`,
    },
  };
}
```

---

## References

- [Next.js Routing](https://nextjs.org/docs/app/building-your-application/routing)
- [Next.js Route Groups](https://nextjs.org/docs/app/building-your-application/routing/route-groups)
- [Next.js Dynamic Routes](https://nextjs.org/docs/app/building-your-application/routing/dynamic-routes)
