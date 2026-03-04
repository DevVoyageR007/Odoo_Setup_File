# React Component Architecture

## Smart Distribution E-Commerce Platform

**Document ID:** FED-RCA-003  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Overview](#1-overview)
2. [Component Design Principles](#2-component-design-principles)
3. [Component Hierarchy](#3-component-hierarchy)
4. [Component Categories](#4-component-categories)
5. [Component Patterns](#5-component-patterns)
6. [Server vs Client Components](#6-server-vs-client-components)
7. [Component Composition](#7-component-composition)
8. [Shared Components](#8-shared-components)
9. [Feature Components](#9-feature-components)
10. [Best Practices](#10-best-practices)

---

## 1. Overview

This document defines the React component architecture for the Smart Distribution E-Commerce platform, built with Next.js 14+ App Router and React 18 Server Components.

### 1.1 Architecture Goals

- **Modularity**: Reusable, composable components
- **Performance**: Minimal re-renders, optimal bundle size
- **Maintainability**: Clear separation of concerns
- **Accessibility**: WCAG 2.1 AA compliance built-in
- **Type Safety**: 100% TypeScript coverage

---

## 2. Component Design Principles

### 2.1 SOLID Principles for Components

| Principle | Application |
|-----------|-------------|
| **S**ingle Responsibility | One component = one purpose |
| **O**pen/Closed | Extend behavior without modifying code |
| **L**iskov Substitution | Child components replace parents seamlessly |
| **I**nterface Segregation | Small, focused props interfaces |
| **D**ependency Inversion | Depend on abstractions (props), not concretions |

### 2.2 Component File Structure

```typescript
// 1. Imports (ordered: external → internal → types)
import { useState } from 'react';
import { cn } from '@/lib/utils';
import type { Product } from '@/types/product';

// 2. Types/Interfaces
interface ProductCardProps {
  product: Product;
  variant?: 'default' | 'compact' | 'featured';
  onAddToCart?: (product: Product) => void;
}

// 3. Component Definition
export function ProductCard({ 
  product, 
  variant = 'default',
  onAddToCart 
}: ProductCardProps) {
  // 4. Hooks
  const [isHovered, setIsHovered] = useState(false);
  
  // 5. Event Handlers
  const handleAddToCart = () => {
    onAddToCart?.(product);
  };

  // 6. Render
  return (
    <div 
      className={cn(
        'product-card',
        variant === 'compact' && 'product-card--compact',
        variant === 'featured' && 'product-card--featured'
      )}
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
    >
      {/* Component JSX */}
    </div>
  );
}

// 7. Sub-components (if closely related)
ProductCard.Image = ProductCardImage;
ProductCard.Content = ProductCardContent;
```

---

## 3. Component Hierarchy

```
App
├── Providers (Context, QueryClient, Theme)
│   └── Layout
│       ├── Header
│       │   ├── Logo
│       │   ├── Navigation
│       │   ├── SearchBar
│       │   ├── CartButton
│       │   └── UserMenu
│       ├── Main
│       │   └── Page Content
│       │       ├── Server Components
│       │       │   ├── Data Fetching
│       │       │   └── Static Content
│       │       └── Client Components
│       │           ├── Interactive Elements
│       │           ├── Forms
│       │           └── Animations
│       └── Footer
│           ├── LinkColumns
│           ├── NewsletterForm
│           └── SocialLinks
```

---

## 4. Component Categories

### 4.1 UI Components (shadcn/ui)

```
components/ui/
├── button.tsx           # Primary, secondary, ghost variants
├── card.tsx             # Container with header, content, footer
├── input.tsx            # Text input with states
├── select.tsx           # Dropdown select
├── dialog.tsx           # Modal dialog
├── dropdown-menu.tsx    # Context menu
├── tabs.tsx             # Tab navigation
├── accordion.tsx        # Collapsible content
├── sheet.tsx            # Side panel
├── skeleton.tsx         # Loading placeholder
├── toast.tsx            # Notification toast
├── tooltip.tsx          # Hover tooltip
├── badge.tsx            # Status indicator
├── avatar.tsx           # User avatar
├── checkbox.tsx         # Boolean input
├── radio-group.tsx      # Single selection
├── slider.tsx           # Range input
├── switch.tsx           # Toggle switch
├── table.tsx            # Data table
├── textarea.tsx         # Multi-line input
├── calendar.tsx         # Date picker
├── popover.tsx          # Floating content
├── scroll-area.tsx      # Custom scrollbar
├── separator.tsx        # Visual divider
├── toggle.tsx           # Pressed state button
├── toggle-group.tsx     # Group of toggles
└── command.tsx          # Command palette
```

### 4.2 Layout Components

```typescript
// components/layout/container.tsx
import { cn } from '@/lib/utils';

interface ContainerProps {
  children: React.ReactNode;
  className?: string;
  size?: 'sm' | 'md' | 'lg' | 'xl' | 'full';
}

export function Container({ 
  children, 
  className,
  size = 'lg' 
}: ContainerProps) {
  return (
    <div className={cn(
      'mx-auto px-4 sm:px-6 lg:px-8',
      size === 'sm' && 'max-w-3xl',
      size === 'md' && 'max-w-4xl',
      size === 'lg' && 'max-w-6xl',
      size === 'xl' && 'max-w-7xl',
      size === 'full' && 'max-w-none',
      className
    )}>
      {children}
    </div>
  );
}
```

```typescript
// components/layout/grid.tsx
import { cn } from '@/lib/utils';

interface GridProps {
  children: React.ReactNode;
  className?: string;
  cols?: 1 | 2 | 3 | 4 | 5 | 6;
  gap?: 'none' | 'sm' | 'md' | 'lg' | 'xl';
}

export function Grid({ 
  children, 
  className,
  cols = 4,
  gap = 'md' 
}: GridProps) {
  return (
    <div className={cn(
      'grid',
      cols === 1 && 'grid-cols-1',
      cols === 2 && 'grid-cols-2',
      cols === 3 && 'grid-cols-3',
      cols === 4 && 'grid-cols-2 md:grid-cols-4',
      cols === 5 && 'grid-cols-2 md:grid-cols-5',
      cols === 6 && 'grid-cols-2 md:grid-cols-3 lg:grid-cols-6',
      gap === 'none' && 'gap-0',
      gap === 'sm' && 'gap-2',
      gap === 'md' && 'gap-4',
      gap === 'lg' && 'gap-6',
      gap === 'xl' && 'gap-8',
      className
    )}>
      {children}
    </div>
  );
}
```

### 4.3 Feature Components

```
features/
├── products/
│   ├── components/
│   │   ├── product-card.tsx
│   │   ├── product-grid.tsx
│   │   ├── product-detail.tsx
│   │   ├── product-gallery.tsx
│   │   ├── product-reviews.tsx
│   │   ├── product-filters.tsx
│   │   ├── product-skeleton.tsx
│   │   └── product-rating.tsx
│   ├── hooks/
│   │   ├── use-products.ts
│   │   ├── use-product.ts
│   │   └── use-product-filters.ts
│   └── types/
│       └── product.ts
│
├── cart/
│   ├── components/
│   │   ├── cart-sheet.tsx
│   │   ├── cart-item.tsx
│   │   ├── cart-summary.tsx
│   │   └── cart-empty.tsx
│   ├── hooks/
│   │   └── use-cart.ts
│   └── stores/
│       └── cart-store.ts
│
├── checkout/
│   ├── components/
│   │   ├── checkout-form.tsx
│   │   ├── shipping-form.tsx
│   │   ├── payment-form.tsx
│   │   ├── order-summary.tsx
│   │   └── checkout-progress.tsx
│   └── hooks/
│       └── use-checkout.ts
│
└── auth/
    ├── components/
    │   ├── login-form.tsx
    │   ├── register-form.tsx
    │   ├── forgot-password-form.tsx
    │   └── auth-guard.tsx
    └── hooks/
        └── use-auth.ts
```

---

## 5. Component Patterns

### 5.1 Compound Component Pattern

```typescript
// components/accordion/accordion.tsx
'use client';

import { createContext, useContext, useState } from 'react';

const AccordionContext = createContext<{
  openItem: string | null;
  setOpenItem: (item: string | null) => void;
} | null>(null);

export function Accordion({ 
  children,
  defaultOpen,
}: { 
  children: React.ReactNode;
  defaultOpen?: string;
}) {
  const [openItem, setOpenItem] = useState<string | null>(defaultOpen || null);
  
  return (
    <AccordionContext.Provider value={{ openItem, setOpenItem }}>
      <div className="accordion">{children}</div>
    </AccordionContext.Provider>
  );
}

Accordion.Item = function AccordionItem({
  id,
  children,
}: {
  id: string;
  children: React.ReactNode;
}) {
  return (
    <div className="accordion-item" data-id={id}>
      {children}
    </div>
  );
};

Accordion.Trigger = function AccordionTrigger({
  itemId,
  children,
}: {
  itemId: string;
  children: React.ReactNode;
}) {
  const context = useContext(AccordionContext);
  if (!context) throw new Error('Must be used within Accordion');
  
  const { openItem, setOpenItem } = context;
  const isOpen = openItem === itemId;
  
  return (
    <button
      className="accordion-trigger"
      onClick={() => setOpenItem(isOpen ? null : itemId)}
      aria-expanded={isOpen}
    >
      {children}
      <span className={`icon ${isOpen ? 'open' : ''}`}>▼</span>
    </button>
  );
};

Accordion.Content = function AccordionContent({
  itemId,
  children,
}: {
  itemId: string;
  children: React.ReactNode;
}) {
  const context = useContext(AccordionContext);
  if (!context) throw new Error('Must be used within Accordion');
  
  const { openItem } = context;
  const isOpen = openItem === itemId;
  
  if (!isOpen) return null;
  
  return <div className="accordion-content">{children}</div>;
};

// Usage
<Accordion defaultOpen="item-1">
  <Accordion.Item id="item-1">
    <Accordion.Trigger itemId="item-1">Section 1</Accordion.Trigger>
    <Accordion.Content itemId="item-1">Content 1</Accordion.Content>
  </Accordion.Item>
  <Accordion.Item id="item-2">
    <Accordion.Trigger itemId="item-2">Section 2</Accordion.Trigger>
    <Accordion.Content itemId="item-2">Content 2</Accordion.Content>
  </Accordion.Item>
</Accordion>
```

### 5.2 Render Props Pattern

```typescript
// components/data-fetcher/data-fetcher.tsx
interface DataFetcherProps<T> {
  url: string;
  children: (data: T, isLoading: boolean, error: Error | null) => React.ReactNode;
}

export function DataFetcher<T>({ url, children }: DataFetcherProps<T>) {
  const [data, setData] = useState<T | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);

  useEffect(() => {
    fetch(url)
      .then(res => res.json())
      .then(setData)
      .catch(setError)
      .finally(() => setIsLoading(false));
  }, [url]);

  return <>{children(data as T, isLoading, error)}</>;
}

// Usage
<DataFetcher<Product[]> url="/api/products">
  {(products, isLoading, error) => {
    if (isLoading) return <Skeleton />;
    if (error) return <ErrorMessage error={error} />;
    return <ProductGrid products={products} />;
  }}
</DataFetcher>
```

### 5.3 Higher-Order Component (HOC) Pattern

```typescript
// lib/hocs/with-auth.tsx
import { redirect } from 'next/navigation';
import { getSession } from '@/lib/auth/session';

export function withAuth<P extends object>(
  Component: React.ComponentType<P>
) {
  return async function AuthenticatedComponent(props: P) {
    const session = await getSession();
    
    if (!session) {
      redirect('/auth/login');
    }
    
    return <Component {...props} user={session.user} />;
  };
}

// Usage
'use client';

import { withAuth } from '@/lib/hocs/with-auth';

function DashboardPage({ user }: { user: User }) {
  return <div>Welcome, {user.name}!</div>;
}

export default withAuth(DashboardPage);
```

### 5.4 Custom Hook Pattern

```typescript
// hooks/use-pagination.ts
import { useState, useCallback } from 'react';

interface UsePaginationOptions {
  totalItems: number;
  itemsPerPage?: number;
  initialPage?: number;
}

interface UsePaginationReturn {
  currentPage: number;
  totalPages: number;
  itemsPerPage: number;
  startIndex: number;
  endIndex: number;
  goToPage: (page: number) => void;
  nextPage: () => void;
  previousPage: () => void;
  canGoNext: boolean;
  canGoPrevious: boolean;
}

export function usePagination({
  totalItems,
  itemsPerPage = 10,
  initialPage = 1,
}: UsePaginationOptions): UsePaginationReturn {
  const [currentPage, setCurrentPage] = useState(initialPage);
  const totalPages = Math.ceil(totalItems / itemsPerPage);
  
  const startIndex = (currentPage - 1) * itemsPerPage;
  const endIndex = Math.min(startIndex + itemsPerPage, totalItems);
  
  const goToPage = useCallback((page: number) => {
    setCurrentPage(Math.max(1, Math.min(page, totalPages)));
  }, [totalPages]);
  
  const nextPage = useCallback(() => {
    goToPage(currentPage + 1);
  }, [currentPage, goToPage]);
  
  const previousPage = useCallback(() => {
    goToPage(currentPage - 1);
  }, [currentPage, goToPage]);
  
  return {
    currentPage,
    totalPages,
    itemsPerPage,
    startIndex,
    endIndex,
    goToPage,
    nextPage,
    previousPage,
    canGoNext: currentPage < totalPages,
    canGoPrevious: currentPage > 1,
  };
}

// Usage
function ProductList() {
  const { 
    currentPage, 
    totalPages,
    startIndex,
    endIndex,
    nextPage,
    previousPage,
    canGoNext,
    canGoPrevious 
  } = usePagination({ totalItems: 100, itemsPerPage: 20 });
  
  return (
    <div>
      <p>Showing {startIndex + 1} - {endIndex} of 100</p>
      <button onClick={previousPage} disabled={!canGoPrevious}>Previous</button>
      <span>Page {currentPage} of {totalPages}</span>
      <button onClick={nextPage} disabled={!canGoNext}>Next</button>
    </div>
  );
}
```

---

## 6. Server vs Client Components

### 6.1 Decision Tree

```
Does the component need to:
├── Access browser APIs?
│   └── YES → Client Component
├── Handle user interactions?
│   └── YES → Client Component
├── Use React hooks (useState, useEffect)?
│   └── YES → Client Component
├── Use lifecycle methods?
│   └── YES → Client Component
├── Subscribe to real-time data?
│   └── YES → Client Component
└── NO to all above → Server Component
```

### 6.2 Server Component Examples

```typescript
// Server Component - No 'use client' directive
// app/products/page.tsx

import { Suspense } from 'react';
import { ProductGrid } from '@/components/products/product-grid';
import { getProducts } from '@/lib/api/products';

// Async Server Component
export default async function ProductsPage() {
  const products = await getProducts();
  
  return (
    <main>
      <h1>Products</h1>
      <Suspense fallback={<ProductGridSkeleton />}>
        <ProductGrid products={products} />
      </Suspense>
    </main>
  );
}
```

### 6.3 Client Component Examples

```typescript
// Client Component - Must use 'use client'
// components/cart/add-to-cart-button.tsx

'use client';

import { useState } from 'react';
import { useCartStore } from '@/stores/cart-store';
import { Button } from '@/components/ui/button';

interface AddToCartButtonProps {
  productId: string;
  variant?: 'default' | 'outline';
}

export function AddToCartButton({ 
  productId,
  variant = 'default'
}: AddToCartButtonProps) {
  const [isAdding, setIsAdding] = useState(false);
  const addItem = useCartStore(state => state.addItem);
  
  const handleClick = async () => {
    setIsAdding(true);
    await addItem(productId);
    setIsAdding(false);
  };
  
  return (
    <Button 
      onClick={handleClick}
      disabled={isAdding}
      variant={variant}
    >
      {isAdding ? 'Adding...' : 'Add to Cart'}
    </Button>
  );
}
```

### 6.4 Interleaving Pattern

```typescript
// Server Component with Client Component children
// app/products/[slug]/page.tsx

import { ProductDetail } from '@/components/products/product-detail';
import { AddToCartButton } from '@/components/cart/add-to-cart-button';
import { getProduct } from '@/lib/api/products';

export default async function ProductPage({ 
  params 
}: { 
  params: { slug: string } 
}) {
  const product = await getProduct(params.slug);
  
  return (
    <ProductDetail product={product}>
      {/* Client Component as child */}
      <AddToCartButton productId={product.id} />
    </ProductDetail>
  );
}
```

---

## 7. Component Composition

### 7.1 Slots Pattern

```typescript
// components/page-layout/page-layout.tsx
interface PageLayoutProps {
  header?: React.ReactNode;
  sidebar?: React.ReactNode;
  children: React.ReactNode;
  footer?: React.ReactNode;
}

export function PageLayout({
  header,
  sidebar,
  children,
  footer,
}: PageLayoutProps) {
  return (
    <div className="page-layout">
      {header && <header className="page-header">{header}</header>}
      
      <div className="page-body">
        {sidebar && <aside className="page-sidebar">{sidebar}</aside>}
        <main className="page-content">{children}</main>
      </div>
      
      {footer && <footer className="page-footer">{footer}</footer>}
    </div>
  );
}

// Usage
<PageLayout
  header={<Header />}
  sidebar={<ProductFilters />}
  footer={<Footer />}
>
  <ProductGrid />
</PageLayout>
```

### 7.2 Polymorphic Components

```typescript
// components/polymorphic/text.tsx
import { cn } from '@/lib/utils';
import { ElementType, ComponentPropsWithoutRef, ReactNode } from 'react';

type TextProps<T extends ElementType = 'span'> = {
  as?: T;
  children: ReactNode;
  size?: 'xs' | 'sm' | 'base' | 'lg' | 'xl';
  weight?: 'normal' | 'medium' | 'semibold' | 'bold';
  color?: 'default' | 'muted' | 'primary' | 'error';
} & Omit<ComponentPropsWithoutRef<T>, 'as' | 'size' | 'weight' | 'color'>;

export function Text<T extends ElementType = 'span'>({
  as,
  children,
  size = 'base',
  weight = 'normal',
  color = 'default',
  className,
  ...props
}: TextProps<T>) {
  const Component = as || 'span';
  
  return (
    <Component
      className={cn(
        'text',
        size === 'xs' && 'text-xs',
        size === 'sm' && 'text-sm',
        size === 'base' && 'text-base',
        size === 'lg' && 'text-lg',
        size === 'xl' && 'text-xl',
        weight === 'normal' && 'font-normal',
        weight === 'medium' && 'font-medium',
        weight === 'semibold' && 'font-semibold',
        weight === 'bold' && 'font-bold',
        color === 'muted' && 'text-gray-500',
        color === 'primary' && 'text-blue-600',
        color === 'error' && 'text-red-600',
        className
      )}
      {...props}
    >
      {children}
    </Component>
  );
}

// Usage
<Text as="h1" size="xl" weight="bold">Heading</Text>
<Text as="p" color="muted">Description</Text>
<Text as="label" size="sm" weight="medium">Label</Text>
```

---

## 8. Shared Components

### 8.1 Loading States

```typescript
// components/shared/skeleton-card.tsx
import { Skeleton } from '@/components/ui/skeleton';

interface SkeletonCardProps {
  count?: number;
}

export function SkeletonCard({ count = 1 }: SkeletonCardProps) {
  return (
    <>
      {Array.from({ length: count }).map((_, i) => (
        <div key={i} className="space-y-3">
          <Skeleton className="h-48 w-full" />
          <Skeleton className="h-4 w-3/4" />
          <Skeleton className="h-4 w-1/2" />
        </div>
      ))}
    </>
  );
}
```

### 8.2 Error Boundaries

```typescript
// components/shared/error-boundary.tsx
'use client';

import { Component, ErrorInfo, ReactNode } from 'react';
import { Button } from '@/components/ui/button';

interface Props {
  children: ReactNode;
  fallback?: ReactNode;
}

interface State {
  hasError: boolean;
  error?: Error;
}

export class ErrorBoundary extends Component<Props, State> {
  constructor(props: Props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('ErrorBoundary caught an error:', error, errorInfo);
    // Send to error tracking service
  }

  render() {
    if (this.state.hasError) {
      if (this.props.fallback) {
        return this.props.fallback;
      }
      
      return (
        <div className="p-4 text-center">
          <h2 className="text-lg font-semibold mb-2">Something went wrong</h2>
          <p className="text-gray-600 mb-4">
            {this.state.error?.message || 'An unexpected error occurred'}
          </p>
          <Button onClick={() => this.setState({ hasError: false })}>
            Try Again
          </Button>
        </div>
      );
    }

    return this.props.children;
  }
}
```

### 8.3 Empty States

```typescript
// components/shared/empty-state.tsx
import { LucideIcon } from 'lucide-react';
import { Button } from '@/components/ui/button';

interface EmptyStateProps {
  icon: LucideIcon;
  title: string;
  description: string;
  action?: {
    label: string;
    onClick: () => void;
  };
}

export function EmptyState({
  icon: Icon,
  title,
  description,
  action,
}: EmptyStateProps) {
  return (
    <div className="text-center py-12">
      <Icon className="mx-auto h-12 w-12 text-gray-400" />
      <h3 className="mt-4 text-lg font-medium">{title}</h3>
      <p className="mt-2 text-gray-500">{description}</p>
      {action && (
        <Button onClick={action.onClick} className="mt-6">
          {action.label}
        </Button>
      )}
    </div>
  );
}

// Usage
<EmptyState
  icon={ShoppingBag}
  title="Your cart is empty"
  description="Add some items to get started"
  action={{ label: 'Browse Products', onClick: () => router.push('/products') }}
/>
```

---

## 9. Feature Components

### 9.1 Product Components

```typescript
// features/products/components/product-card.tsx
import Image from 'next/image';
import Link from 'next/link';
import { Product } from '../types/product';
import { formatPrice } from '@/lib/utils';

interface ProductCardProps {
  product: Product;
}

export function ProductCard({ product }: ProductCardProps) {
  return (
    <Link 
      href={`/products/${product.slug}`}
      className="group block"
    >
      <div className="relative aspect-square overflow-hidden rounded-lg bg-gray-100">
        <Image
          src={product.image}
          alt={product.name}
          fill
          className="object-cover transition-transform group-hover:scale-105"
          sizes="(max-width: 768px) 50vw, 25vw"
        />
        {product.isNew && (
          <span className="absolute top-2 left-2 bg-blue-500 text-white text-xs px-2 py-1 rounded">
            New
          </span>
        )}
      </div>
      
      <div className="mt-3">
        <h3 className="text-sm font-medium text-gray-900 line-clamp-1">
          {product.name}
        </h3>
        <p className="mt-1 text-sm text-gray-500">{product.category}</p>
        <p className="mt-1 text-sm font-medium text-gray-900">
          {formatPrice(product.price)}
        </p>
      </div>
    </Link>
  );
}
```

---

## 10. Best Practices

### 10.1 Component Checklist

- [ ] Single responsibility - does one thing well
- [ ] Props are typed with TypeScript
- [ ] Default props are handled
- [ ] Loading states are considered
- [ ] Error states are handled
- [ ] Accessibility attributes included
- [ ] Responsive design implemented
- [ ] Tested with different data states
- [ ] Documented with JSDoc comments
- [ ] Follows naming conventions

### 10.2 Performance Checklist

- [ ] Memoized with React.memo when needed
- [ ] useMemo for expensive calculations
- [ ] useCallback for event handlers passed to children
- [ ] Code-split with dynamic imports
- [ ] Images optimized with next/image
- [ ] No prop drilling - use context/store
- [ ] Keys provided for list items

### 10.3 Accessibility Checklist

- [ ] Semantic HTML elements
- [ ] ARIA labels where needed
- [ ] Keyboard navigation works
- [ ] Focus management implemented
- [ ] Color contrast sufficient
- [ ] Screen reader tested
- [ ] Reduced motion respected

---

## References

- [React Documentation](https://react.dev/)
- [Next.js Components](https://nextjs.org/docs/app/building-your-application/rendering)
- [Component Patterns](https://reactpatterns.com/)
- [shadcn/ui](https://ui.shadcn.com/)
