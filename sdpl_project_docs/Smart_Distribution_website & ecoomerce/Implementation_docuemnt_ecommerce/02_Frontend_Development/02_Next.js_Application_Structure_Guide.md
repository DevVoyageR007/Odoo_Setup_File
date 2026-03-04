# Next.js Application Structure Guide

## Smart Distribution E-Commerce Platform

**Document ID:** FED-NJS-002  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  
**Project:** Smart Distribution D2C E-Commerce Website

---

## Table of Contents

1. [Overview](#1-overview)
2. [Project Structure](#2-project-structure)
3. [App Router Structure](#3-app-router-structure)
4. [File Conventions](#4-file-conventions)
5. [Route Groups](#5-route-groups)
6. [Parallel Routes](#6-parallel-routes)
7. [Intercepting Routes](#7-intercepting-routes)
8. [Server Components](#8-server-components)
9. [Client Components](#9-client-components)
10. [API Routes](#10-api-routes)
11. [Middleware](#11-middleware)
12. [Configuration](#12-configuration)

---

## 1. Overview

This document defines the Next.js 14+ application structure for the Smart Distribution E-Commerce platform, using the App Router pattern with modern React Server Components architecture.

### 1.1 Key Principles

- **Colocation**: Keep related files together
- **Route Groups**: Organize routes without affecting URL structure
- **Server-First**: Default to Server Components for performance
- **Progressive Enhancement**: Client Components for interactivity only

---

## 2. Project Structure

```
my-app/
├── .next/                      # Build output (gitignored)
├── node_modules/               # Dependencies (gitignored)
├── public/                     # Static assets
│   ├── images/
│   │   ├── products/
│   │   ├── categories/
│   │   └── banners/
│   ├── fonts/
│   ├── favicon.ico
│   ├── manifest.json           # PWA manifest
│   └── robots.txt
│
├── src/                        # Source code
│   ├── app/                    # App Router
│   ├── components/             # React components
│   ├── hooks/                  # Custom hooks
│   ├── lib/                    # Utilities
│   ├── stores/                 # Zustand stores
│   ├── styles/                 # Global styles
│   └── types/                  # TypeScript types
│
├── .env.local                  # Environment variables
├── .eslintrc.json              # ESLint config
├── .gitignore
├── next.config.js              # Next.js config
├── package.json
├── tailwind.config.ts          # Tailwind config
├── tsconfig.json               # TypeScript config
└── README.md
```

---

## 3. App Router Structure

### 3.1 Root Layout

```typescript
// src/app/layout.tsx
import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import { Providers } from '@/components/providers';
import './globals.css';

const inter = Inter({ subsets: ['latin'] });

export const metadata: Metadata = {
  title: {
    template: '%s | Smart Distribution',
    default: 'Smart Distribution - Premium FMCG Products',
  },
  description: 'Your trusted source for premium baby care, household, and food products in Bangladesh.',
  metadataBase: new URL('https://smartdistributionbd.com'),
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" dir="ltr">
      <body className={inter.className}>
        <Providers>
          {children}
        </Providers>
      </body>
    </html>
  );
}
```

### 3.2 Global Error Handling

```typescript
// src/app/error.tsx
'use client';

import { useEffect } from 'react';
import { Button } from '@/components/ui/button';

export default function ErrorBoundary({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  useEffect(() => {
    // Log to error tracking service
    console.error('Application error:', error);
  }, [error]);

  return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="text-center space-y-4">
        <h1 className="text-4xl font-bold">Something went wrong</h1>
        <p className="text-gray-600">
          We apologize for the inconvenience. Please try again.
        </p>
        <Button onClick={reset}>Try Again</Button>
      </div>
    </div>
  );
}
```

### 3.3 Not Found Page

```typescript
// src/app/not-found.tsx
import Link from 'next/link';
import { Button } from '@/components/ui/button';

export default function NotFound() {
  return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="text-center space-y-4">
        <h1 className="text-6xl font-bold">404</h1>
        <h2 className="text-2xl">Page Not Found</h2>
        <p className="text-gray-600">
          The page you&apos;re looking for doesn&apos;t exist.
        </p>
        <Button asChild>
          <Link href="/">Return Home</Link>
        </Button>
      </div>
    </div>
  );
}
```

### 3.4 Loading UI

```typescript
// src/app/loading.tsx
import { Skeleton } from '@/components/ui/skeleton';

export default function Loading() {
  return (
    <div className="container mx-auto py-8">
      <Skeleton className="h-12 w-1/3 mb-8" />
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {Array.from({ length: 6 }).map((_, i) => (
          <Skeleton key={i} className="h-64" />
        ))}
      </div>
    </div>
  );
}
```

---

## 4. File Conventions

### 4.1 Special Files

| File | Description |
|------|-------------|
| `layout.tsx` | Shared UI for a segment and its children |
| `page.tsx` | Unique UI of a route, make route publicly accessible |
| `loading.tsx` | Loading UI for a segment and its children |
| `error.tsx` | Error UI for a segment and its children |
| `not-found.tsx` | 404 page for a segment |
| `route.ts` | API endpoint |
| `template.tsx` | Re-rendered layout |
| `default.tsx` | Fallback for parallel routes |

### 4.2 Colocation

```
app/
├── layout.tsx              # Root layout
├── page.tsx                # Home page
├── loading.tsx             # Global loading
├── error.tsx               # Global error
├── globals.css             # Global styles
├── layout/
│   ├── layout.tsx          # Nested layout
│   ├── nav.tsx             # Colocated component
│   └── footer.tsx          # Colocated component
└── blog/
    ├── layout.tsx          # Blog layout
    ├── page.tsx            # Blog index
    ├── [slug]/
    │   ├── page.tsx        # Blog post
    │   └── comments.tsx    # Colocated component
    └── lib/
        └── posts.ts        # Colocated utility
```

---

## 5. Route Groups

### 5.1 Shop Route Group

```
app/
├── (shop)/                         # Shop route group (no URL prefix)
│   ├── layout.tsx                  # Shop-specific layout
│   ├── page.tsx                    # / (Home)
│   ├── products/
│   │   ├── page.tsx                # /products
│   │   └── [slug]/
│   │       └── page.tsx            # /products/[slug]
│   ├── categories/
│   │   └── [slug]/
│   │       └── page.tsx            # /categories/[slug]
│   ├── cart/
│   │   └── page.tsx                # /cart
│   └── checkout/
│       ├── page.tsx                # /checkout
│       └── success/
│           └── page.tsx            # /checkout/success
```

### 5.2 Account Route Group

```
app/
├── (account)/                      # Account route group
│   ├── layout.tsx                  # Account layout with auth guard
│   ├── page.tsx                    # /account (Dashboard)
│   ├── orders/
│   │   ├── page.tsx                # /account/orders
│   │   └── [id]/
│   │       └── page.tsx            # /account/orders/[id]
│   ├── addresses/
│   │   └── page.tsx                # /account/addresses
│   └── profile/
│       └── page.tsx                # /account/profile
```

### 5.3 Route Group Layouts

```typescript
// app/(shop)/layout.tsx
import { Header } from '@/components/layout/header';
import { Footer } from '@/components/layout/footer';

export default function ShopLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <>
      <Header />
      <main className="min-h-screen">{children}</main>
      <Footer />
    </>
  );
}
```

```typescript
// app/(account)/layout.tsx
import { redirect } from 'next/navigation';
import { getSession } from '@/lib/auth/session';
import { AccountSidebar } from '@/components/account/sidebar';

export default async function AccountLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const session = await getSession();
  
  if (!session) {
    redirect('/auth/login');
  }

  return (
    <div className="container mx-auto py-8">
      <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
        <aside className="md:col-span-1">
          <AccountSidebar user={session.user} />
        </aside>
        <main className="md:col-span-3">{children}</main>
      </div>
    </div>
  );
}
```

---

## 6. Parallel Routes

### 6.1 Dashboard with Parallel Routes

```
app/
├── @analytics/                     # Parallel route: analytics
│   └── page.tsx
├── @team/                          # Parallel route: team
│   └── page.tsx
├── layout.tsx                      # Renders children + @analytics + @team
└── page.tsx                        # Default children
```

```typescript
// app/layout.tsx
export default function DashboardLayout({
  children,
  analytics,
  team,
}: {
  children: React.ReactNode;
  analytics: React.ReactNode;
  team: React.ReactNode;
}) {
  return (
    <>
      {children}
      <div className="grid grid-cols-2 gap-4">
        {analytics}
        {team}
      </div>
    </>
  );
}
```

---

## 7. Intercepting Routes

### 7.1 Product Quick View Modal

```
app/
├── products/
│   └── [slug]/
│       └── page.tsx                # Full product page
├── (.)products/                    # Intercepted route (same level)
│   └── [slug]/
│       └── page.tsx                # Modal version
└── (..)products/                   # Intercepted route (one level up)
    └── [slug]/
        └── page.tsx
```

```typescript
// app/(.)products/[slug]/page.tsx
'use client';

import { useRouter } from 'next/navigation';
import { Dialog, DialogContent } from '@/components/ui/dialog';
import { ProductDetail } from '@/components/products/product-detail';

export default function ProductModal({
  params,
}: {
  params: { slug: string };
}) {
  const router = useRouter();

  return (
    <Dialog open onOpenChange={() => router.back()}>
      <DialogContent className="max-w-4xl">
        <ProductDetail slug={params.slug} />
      </DialogContent>
    </Dialog>
  );
}
```

---

## 8. Server Components

### 8.1 Data Fetching Patterns

```typescript
// app/products/page.tsx (Server Component)
import { Suspense } from 'react';
import { ProductGrid } from '@/components/products/product-grid';
import { ProductFilters } from '@/components/products/product-filters';
import { getProducts } from '@/lib/api/products';

export default async function ProductsPage({
  searchParams,
}: {
  searchParams: { category?: string; sort?: string };
}) {
  const products = await getProducts(searchParams);

  return (
    <div className="container mx-auto py-8">
      <h1 className="text-3xl font-bold mb-8">Products</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
        <aside>
          <ProductFilters />
        </aside>
        
        <main className="md:col-span-3">
          <Suspense fallback={<ProductGridSkeleton />}>
            <ProductGrid products={products} />
          </Suspense>
        </main>
      </div>
    </div>
  );
}
```

### 8.2 Streaming with Suspense

```typescript
// app/page.tsx
import { Suspense } from 'react';
import { HeroSection } from '@/components/home/hero-section';
import { FeaturedProducts } from '@/components/home/featured-products';
import { CategoriesSection } from '@/components/home/categories-section';
import { TestimonialsSection } from '@/components/home/testimonials-section';

export default function HomePage() {
  return (
    <>
      {/* Static content - renders immediately */}
      <HeroSection />
      
      {/* Streamed when ready */}
      <Suspense fallback={<ProductsSkeleton />}>
        <FeaturedProducts />
      </Suspense>
      
      <Suspense fallback={<CategoriesSkeleton />}>
        <CategoriesSection />
      </Suspense>
      
      <Suspense fallback={<TestimonialsSkeleton />}>
        <TestimonialsSection />
      </Suspense>
    </>
  );
}
```

### 8.3 Generate Static Params

```typescript
// app/products/[slug]/page.tsx
import { notFound } from 'next/navigation';
import { getProduct, getAllProductSlugs } from '@/lib/api/products';

export async function generateStaticParams() {
  const slugs = await getAllProductSlugs();
  
  return slugs.map((slug) => ({
    slug: slug,
  }));
}

export async function generateMetadata({ params }: { params: { slug: string } }) {
  const product = await getProduct(params.slug);
  
  if (!product) {
    return { title: 'Product Not Found' };
  }
  
  return {
    title: product.name,
    description: product.description,
    openGraph: {
      images: [{ url: product.image }],
    },
  };
}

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

---

## 9. Client Components

### 9.1 Interactive Components

```typescript
// components/cart/cart-button.tsx
'use client';

import { useCartStore } from '@/stores/cart-store';
import { Button } from '@/components/ui/button';
import { ShoppingCart } from 'lucide-react';

export function CartButton() {
  const { items, toggleCart } = useCartStore();
  const itemCount = items.reduce((sum, item) => sum + item.quantity, 0);

  return (
    <Button 
      variant="ghost" 
      size="icon"
      onClick={toggleCart}
      className="relative"
    >
      <ShoppingCart className="h-5 w-5" />
      {itemCount > 0 && (
        <span className="absolute -top-1 -right-1 bg-red-500 text-white text-xs rounded-full h-5 w-5 flex items-center justify-center">
          {itemCount}
        </span>
      )}
    </Button>
  );
}
```

### 9.2 Form Handling

```typescript
// components/auth/login-form.tsx
'use client';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';

const loginSchema = z.object({
  email: z.string().email('Invalid email address'),
  password: z.string().min(8, 'Password must be at least 8 characters'),
});

type LoginFormData = z.infer<typeof loginSchema>;

export function LoginForm() {
  const router = useRouter();
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
    setError,
  } = useForm<LoginFormData>({
    resolver: zodResolver(loginSchema),
  });

  const onSubmit = async (data: LoginFormData) => {
    try {
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        throw new Error('Login failed');
      }

      router.push('/account');
      router.refresh();
    } catch (error) {
      setError('root', {
        message: 'Invalid email or password',
      });
    }
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
      <div>
        <Input
          type="email"
          placeholder="Email"
          {...register('email')}
        />
        {errors.email && (
          <p className="text-sm text-red-500">{errors.email.message}</p>
        )}
      </div>
      
      <div>
        <Input
          type="password"
          placeholder="Password"
          {...register('password')}
        />
        {errors.password && (
          <p className="text-sm text-red-500">{errors.password.message}</p>
        )}
      </div>
      
      {errors.root && (
        <p className="text-sm text-red-500">{errors.root.message}</p>
      )}
      
      <Button type="submit" disabled={isSubmitting} className="w-full">
        {isSubmitting ? 'Logging in...' : 'Login'}
      </Button>
    </form>
  );
}
```

---

## 10. API Routes

### 10.1 Route Handler Structure

```
app/
└── api/
    ├── auth/
    │   ├── login/
    │   │   └── route.ts
    │   ├── register/
    │   │   └── route.ts
    │   └── logout/
    │       └── route.ts
    ├── products/
    │   ├── route.ts              # GET /api/products
    │   └── [id]/
    │       └── route.ts          # GET /api/products/[id]
    ├── cart/
    │   ├── route.ts              # GET, POST /api/cart
    │   └── [itemId]/
    │       └── route.ts          # DELETE, PATCH /api/cart/[itemId]
    └── orders/
        └── route.ts              # GET, POST /api/orders
```

### 10.2 Route Handler Examples

```typescript
// app/api/products/route.ts
import { NextRequest, NextResponse } from 'next/server';
import { getProducts, searchProducts } from '@/lib/api/products';

export async function GET(request: NextRequest) {
  const { searchParams } = new URL(request.url);
  const query = searchParams.get('q');
  const category = searchParams.get('category');
  const page = parseInt(searchParams.get('page') || '1');
  const limit = parseInt(searchParams.get('limit') || '20');

  try {
    let products;
    
    if (query) {
      products = await searchProducts(query, { page, limit });
    } else {
      products = await getProducts({ category, page, limit });
    }

    return NextResponse.json(products);
  } catch (error) {
    return NextResponse.json(
      { error: 'Failed to fetch products' },
      { status: 500 }
    );
  }
}
```

```typescript
// app/api/cart/route.ts
import { NextRequest, NextResponse } from 'next/server';
import { getSession } from '@/lib/auth/session';
import { addToCart, getCart } from '@/lib/api/cart';

export async function GET() {
  const session = await getSession();
  
  if (!session) {
    return NextResponse.json({ items: [] });
  }

  const cart = await getCart(session.user.id);
  return NextResponse.json(cart);
}

export async function POST(request: NextRequest) {
  const session = await getSession();
  
  if (!session) {
    return NextResponse.json(
      { error: 'Unauthorized' },
      { status: 401 }
    );
  }

  try {
    const body = await request.json();
    const cart = await addToCart(session.user.id, body);
    return NextResponse.json(cart);
  } catch (error) {
    return NextResponse.json(
      { error: 'Failed to add item to cart' },
      { status: 500 }
    );
  }
}
```

### 10.3 Middleware for API Routes

```typescript
// middleware.ts
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export function middleware(request: NextRequest) {
  // Add CORS headers for API routes
  if (request.nextUrl.pathname.startsWith('/api/')) {
    const response = NextResponse.next();
    
    response.headers.set('Access-Control-Allow-Origin', '*');
    response.headers.set('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS');
    response.headers.set('Access-Control-Allow-Headers', 'Content-Type, Authorization');
    
    return response;
  }

  return NextResponse.next();
}

export const config = {
  matcher: ['/api/:path*'],
};
```

---

## 11. Middleware

### 11.1 Authentication Middleware

```typescript
// middleware.ts
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';
import { verifyToken } from '@/lib/auth/jwt';

const protectedRoutes = ['/account', '/checkout'];
const authRoutes = ['/auth/login', '/auth/register'];

export async function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;
  const token = request.cookies.get('auth-token')?.value;

  // Check if route requires authentication
  const isProtectedRoute = protectedRoutes.some(route => 
    pathname.startsWith(route)
  );
  
  const isAuthRoute = authRoutes.some(route => 
    pathname.startsWith(route)
  );

  // Verify token
  const isAuthenticated = token ? await verifyToken(token) : false;

  // Redirect logic
  if (isProtectedRoute && !isAuthenticated) {
    const loginUrl = new URL('/auth/login', request.url);
    loginUrl.searchParams.set('redirect', pathname);
    return NextResponse.redirect(loginUrl);
  }

  if (isAuthRoute && isAuthenticated) {
    return NextResponse.redirect(new URL('/account', request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: [
    '/account/:path*',
    '/checkout/:path*',
    '/auth/:path*',
  ],
};
```

---

## 12. Configuration

### 12.1 Next.js Config

```javascript
// next.config.js
/** @type {import('next').NextConfig} */
const nextConfig = {
  // Image optimization
  images: {
    domains: ['api.smartdistributionbd.com', 'cdn.smartdistributionbd.com'],
    formats: ['image/avif', 'image/webp'],
    deviceSizes: [640, 750, 828, 1080, 1200, 1920, 2048, 3840],
    imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
  },

  // Internationalization
  i18n: {
    locales: ['en', 'bn'],
    defaultLocale: 'en',
  },

  // Redirects
  async redirects() {
    return [
      {
        source: '/old-products',
        destination: '/products',
        permanent: true,
      },
    ];
  },

  // Rewrites
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: `${process.env.API_URL}/:path*`,
      },
    ];
  },

  // Headers
  async headers() {
    return [
      {
        source: '/:path*',
        headers: [
          {
            key: 'X-DNS-Prefetch-Control',
            value: 'on',
          },
          {
            key: 'Strict-Transport-Security',
            value: 'max-age=63072000; includeSubDomains; preload',
          },
        ],
      },
    ];
  },

  // PWA
  pwa: {
    dest: 'public',
    register: true,
    skipWaiting: true,
  },

  // Experimental features
  experimental: {
    serverActions: true,
    typedRoutes: true,
  },
};

module.exports = nextConfig;
```

### 12.2 TypeScript Config

```json
// tsconfig.json
{
  "compilerOptions": {
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./src/*"],
      "@/components/*": ["./src/components/*"],
      "@/lib/*": ["./src/lib/*"],
      "@/hooks/*": ["./src/hooks/*"],
      "@/stores/*": ["./src/stores/*"],
      "@/types/*": ["./src/types/*"]
    }
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}
```

---

## References

- [Next.js App Router Documentation](https://nextjs.org/docs/app)
- [Next.js File Conventions](https://nextjs.org/docs/app/api-reference/file-conventions)
- [Next.js Routing](https://nextjs.org/docs/app/building-your-application/routing)
- [React Server Components](https://nextjs.org/docs/app/building-your-application/rendering/server-components)
