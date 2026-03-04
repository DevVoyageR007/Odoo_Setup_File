# Client-Side Data Flow Documentation

## Smart Distribution E-Commerce Platform

**Document ID:** FED-CDF-006  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Data Flow Overview](#1-data-flow-overview)
2. [Data Fetching Patterns](#2-data-fetching-patterns)
3. [Form Data Flow](#3-form-data-flow)
4. [Cart Data Flow](#4-cart-data-flow)
5. [Authentication Data Flow](#5-authentication-data-flow)
6. [Real-time Data Flow](#6-real-time-data-flow)
7. [Error Handling Flow](#7-error-handling-flow)
8. [Optimistic Updates](#8-optimistic-updates)

---

## 1. Data Flow Overview

### 1.1 Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     DATA FLOW ARCHITECTURE                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐       │
│  │   Client    │────▶│  API Layer  │────▶│    Odoo     │       │
│  │             │◀────│             │◀────│   Backend   │       │
│  └──────┬──────┘     └─────────────┘     └─────────────┘       │
│         │                                                        │
│         ▼                                                        │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    STATE LAYERS                          │   │
│  │                                                          │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │   │
│  │  │   Zustand   │  │ React Query │  │   Context   │      │   │
│  │  │ (Client)    │  │  (Server)   │  │  (Shared)   │      │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘      │   │
│  │                                                          │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Data Flow Patterns

| Pattern | Use Case | Technology |
|---------|----------|------------|
| Server State | API data fetching | React Query |
| Client State | UI state, cart | Zustand |
| Form State | User input handling | React Hook Form |
| URL State | Filters, pagination | nuqs |
| Context | Cross-cutting concerns | Context API |

---

## 2. Data Fetching Patterns

### 2.1 Server Component Data Fetching

```typescript
// app/products/page.tsx (Server Component)
import { Suspense } from 'react';
import { ProductGrid } from '@/components/products/product-grid';
import { ProductFilters } from '@/components/products/product-filters';

// Parallel data fetching
async function getProducts() {
  const res = await fetch(`${process.env.API_URL}/products`, {
    next: { revalidate: 60 }, // ISR
  });
  if (!res.ok) throw new Error('Failed to fetch products');
  return res.json();
}

async function getCategories() {
  const res = await fetch(`${process.env.API_URL}/categories`, {
    next: { revalidate: 3600 },
  });
  if (!res.ok) throw new Error('Failed to fetch categories');
  return res.json();
}

export default async function ProductsPage() {
  // Fetch in parallel
  const [products, categories] = await Promise.all([
    getProducts(),
    getCategories(),
  ]);

  return (
    <div className="container mx-auto py-8">
      <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
        <aside>
          <ProductFilters categories={categories} />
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

### 2.2 Client Component Data Fetching

```typescript
// components/products/product-reviews.tsx (Client Component)
'use client';

import { useQuery } from '@tanstack/react-query';

interface ProductReviewsProps {
  productId: string;
}

export function ProductReviews({ productId }: ProductReviewsProps) {
  const { data: reviews, isLoading, error } = useQuery({
    queryKey: ['products', productId, 'reviews'],
    queryFn: async () => {
      const res = await fetch(`/api/products/${productId}/reviews`);
      if (!res.ok) throw new Error('Failed to fetch reviews');
      return res.json();
    },
    staleTime: 1000 * 60 * 5, // 5 minutes
  });

  if (isLoading) return <ReviewsSkeleton />;
  if (error) return <ErrorMessage error={error} />;
  if (!reviews?.length) return <NoReviews />;

  return (
    <div className="space-y-4">
      {reviews.map((review) => (
        <ReviewCard key={review.id} review={review} />
      ))}
    </div>
  );
}
```

### 2.3 Infinite Loading Pattern

```typescript
// hooks/use-infinite-products.ts
import { useInfiniteQuery } from '@tanstack/react-query';

export function useInfiniteProducts(filters: ProductFilters) {
  return useInfiniteQuery({
    queryKey: ['products', 'infinite', filters],
    queryFn: async ({ pageParam = 1 }) => {
      const res = await fetch(
        `/api/products?page=${pageParam}&${new URLSearchParams(filters)}`
      );
      return res.json();
    },
    getNextPageParam: (lastPage) => {
      if (lastPage.page >= lastPage.totalPages) return undefined;
      return lastPage.page + 1;
    },
    initialPageParam: 1,
  });
}

// components/products/infinite-product-list.tsx
'use client';

import { useInView } from 'react-intersection-observer';
import { useInfiniteProducts } from '@/hooks/use-infinite-products';

export function InfiniteProductList({ filters }: { filters: ProductFilters }) {
  const { ref, inView } = useInView();
  const {
    data,
    fetchNextPage,
    hasNextPage,
    isFetchingNextPage,
  } = useInfiniteProducts(filters);

  // Load more when user scrolls to bottom
  useEffect(() => {
    if (inView && hasNextPage && !isFetchingNextPage) {
      fetchNextPage();
    }
  }, [inView, hasNextPage, isFetchingNextPage, fetchNextPage]);

  const allProducts = data?.pages.flatMap((page) => page.products) || [];

  return (
    <>
      <ProductGrid products={allProducts} />
      
      {/* Intersection observer target */}
      <div ref={ref} className="h-10 flex items-center justify-center">
        {isFetchingNextPage && <LoadingSpinner />}
      </div>
    </>
  );
}
```

---

## 3. Form Data Flow

### 3.1 Form Submission Flow

```typescript
// components/checkout/shipping-form.tsx
'use client';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { useMutation } from '@tanstack/react-query';
import { useRouter } from 'next/navigation';

const shippingSchema = z.object({
  fullName: z.string().min(2, 'Name is required'),
  phone: z.string().regex(/^01[3-9]\d{8}$/, 'Invalid Bangladesh phone number'),
  address: z.string().min(10, 'Address is required'),
  city: z.string().min(1, 'City is required'),
  postalCode: z.string().optional(),
  deliveryInstructions: z.string().optional(),
});

type ShippingFormData = z.infer<typeof shippingSchema>;

export function ShippingForm() {
  const router = useRouter();
  
  const form = useForm<ShippingFormData>({
    resolver: zodResolver(shippingSchema),
    defaultValues: {
      fullName: '',
      phone: '',
      address: '',
      city: '',
    },
  });

  const submitMutation = useMutation({
    mutationFn: async (data: ShippingFormData) => {
      const res = await fetch('/api/checkout/shipping', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      
      if (!res.ok) {
        const error = await res.json();
        throw new Error(error.message || 'Failed to save shipping address');
      }
      
      return res.json();
    },
    onSuccess: () => {
      router.push('/checkout/payment');
    },
    onError: (error) => {
      form.setError('root', { message: error.message });
    },
  });

  const onSubmit = form.handleSubmit((data) => {
    submitMutation.mutate(data);
  });

  return (
    <form onSubmit={onSubmit} className="space-y-4">
      <div>
        <label>Full Name</label>
        <input {...form.register('fullName')} />
        {form.formState.errors.fullName && (
          <span className="text-red-500">
            {form.formState.errors.fullName.message}
          </span>
        )}
      </div>
      
      {/* More fields... */}
      
      <button 
        type="submit" 
        disabled={submitMutation.isPending}
      >
        {submitMutation.isPending ? 'Saving...' : 'Continue to Payment'}
      </button>
      
      {form.formState.errors.root && (
        <div className="text-red-500">
          {form.formState.errors.root.message}
        </div>
      )}
    </form>
  );
}
```

### 3.2 Multi-Step Form Flow

```typescript
// stores/checkout-store.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface CheckoutState {
  step: 'shipping' | 'payment' | 'review';
  shippingData: ShippingData | null;
  paymentData: PaymentData | null;
  
  setStep: (step: CheckoutState['step']) => void;
  setShippingData: (data: ShippingData) => void;
  setPaymentData: (data: PaymentData) => void;
  reset: () => void;
}

export const useCheckoutStore = create<CheckoutState>()(
  persist(
    (set) => ({
      step: 'shipping',
      shippingData: null,
      paymentData: null,
      
      setStep: (step) => set({ step }),
      setShippingData: (data) => set({ shippingData: data, step: 'payment' }),
      setPaymentData: (data) => set({ paymentData: data, step: 'review' }),
      reset: () => set({ step: 'shipping', shippingData: null, paymentData: null }),
    }),
    { name: 'checkout-data' }
  )
);

// components/checkout/checkout-flow.tsx
'use client';

import { useCheckoutStore } from '@/stores/checkout-store';
import { ShippingForm } from './shipping-form';
import { PaymentForm } from './payment-form';
import { OrderReview } from './order-review';

export function CheckoutFlow() {
  const { step } = useCheckoutStore();

  return (
    <div>
      <CheckoutProgress currentStep={step} />
      
      {step === 'shipping' && <ShippingForm />}
      {step === 'payment' && <PaymentForm />}
      {step === 'review' && <OrderReview />}
    </div>
  );
}
```

---

## 4. Cart Data Flow

### 4.1 Cart State Flow

```
User Action
    │
    ├─── Add Item ───────────────────────┐
    │                                      ▼
    │                          ┌─────────────────────┐
    │                          │  Zustand Cart Store │
    │                          │  (localStorage)     │
    │                          └──────────┬──────────┘
    │                                     │
    │                     ┌───────────────┼───────────────┐
    │                     ▼               ▼               ▼
    │              ┌──────────┐   ┌──────────┐   ┌──────────┐
    │              │ UI Update│   │ Persist  │   │ API Sync │
    │              │          │   │ Storage  │   │ (async)  │
    │              └──────────┘   └──────────┘   └────┬─────┘
    │                                                  │
    └──────────────────────────────────────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │  Odoo Backend   │
                                              │  (if logged in) │
                                              └─────────────────┘
```

### 4.2 Cart Implementation

```typescript
// hooks/use-cart-actions.ts
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useCartStore } from '@/stores/cart-store';

export function useAddToCart() {
  const queryClient = useQueryClient();
  const addItem = useCartStore((state) => state.addItem);
  
  return useMutation({
    mutationFn: async (item: CartItemInput) => {
      // Update local state immediately
      addItem(item);
      
      // Sync with server if authenticated
      const res = await fetch('/api/cart/items', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(item),
      });
      
      if (!res.ok) throw new Error('Failed to add item');
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['cart'] });
    },
  });
}

// components/cart/add-to-cart-button.tsx
'use client';

import { useAddToCart } from '@/hooks/use-cart-actions';

export function AddToCartButton({ product }: { product: Product }) {
  const addToCart = useAddToCart();
  
  const handleAdd = () => {
    addToCart.mutate({
      productId: product.id,
      quantity: 1,
      name: product.name,
      price: product.price,
      image: product.image,
    });
  };

  return (
    <button
      onClick={handleAdd}
      disabled={addToCart.isPending}
    >
      {addToCart.isPending ? 'Adding...' : 'Add to Cart'}
    </button>
  );
}
```

---

## 5. Authentication Data Flow

### 5.1 Auth Flow

```
Login Request
      │
      ▼
┌───────────────┐
│  /auth/login  │
│    (page)     │
└───────┬───────┘
        │
        ▼
┌───────────────┐     ┌───────────────┐
│  Login Form   │────▶│  API Request  │
│ (React Hook   │     │  /api/auth    │
│    Form)      │     └───────┬───────┘
└───────────────┘             │
                              ▼
                    ┌─────────────────┐
                    │  Odoo Backend   │
                    │  Authentication │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  JWT Token      │
                    │  + User Data    │
                    └────────┬────────┘
                             │
            ┌────────────────┼────────────────┐
            ▼                ▼                ▼
    ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
    │ HTTP Cookie │  │ AuthContext │  │ Query Cache │
    │ (httpOnly)  │  │  Update     │  │  Refresh    │
    └─────────────┘  └─────────────┘  └─────────────┘
```

### 5.2 Auth Hook

```typescript
// hooks/use-auth.ts
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { useRouter } from 'next/navigation';

export function useAuth() {
  const queryClient = useQueryClient();
  const router = useRouter();

  // Get current session
  const { data: user, isLoading } = useQuery({
    queryKey: ['auth', 'session'],
    queryFn: async () => {
      const res = await fetch('/api/auth/session');
      if (!res.ok) return null;
      return res.json();
    },
    retry: false,
  });

  // Login mutation
  const login = useMutation({
    mutationFn: async (credentials: LoginCredentials) => {
      const res = await fetch('/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(credentials),
      });
      
      if (!res.ok) {
        const error = await res.json();
        throw new Error(error.message);
      }
      
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['auth'] });
      router.push('/account');
    },
  });

  // Logout mutation
  const logout = useMutation({
    mutationFn: async () => {
      await fetch('/api/auth/logout', { method: 'POST' });
    },
    onSuccess: () => {
      queryClient.clear();
      router.push('/');
    },
  });

  return {
    user,
    isLoading,
    isAuthenticated: !!user,
    login,
    logout,
  };
}
```

---

## 6. Real-time Data Flow

### 6.1 WebSocket Integration

```typescript
// hooks/use-real-time-inventory.ts
import { useEffect } from 'react';
import { useQueryClient } from '@tanstack/react-query';

export function useRealTimeInventory(productId: string) {
  const queryClient = useQueryClient();

  useEffect(() => {
    const ws = new WebSocket(`${process.env.NEXT_PUBLIC_WS_URL}/inventory`);
    
    ws.onopen = () => {
      ws.send(JSON.stringify({ type: 'subscribe', productId }));
    };
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      
      if (data.type === 'inventory_update' && data.productId === productId) {
        // Update React Query cache
        queryClient.setQueryData(
          ['products', productId],
          (old: Product | undefined) => {
            if (!old) return old;
            return { ...old, stock: data.stock };
          }
        );
      }
    };
    
    return () => {
      ws.close();
    };
  }, [productId, queryClient]);
}
```

---

## 7. Error Handling Flow

### 7.1 Error Boundary Flow

```typescript
// components/error/error-boundary.tsx
'use client';

import { Component, ErrorInfo, ReactNode } from 'react';

interface Props {
  children: ReactNode;
  fallback?: ReactNode;
  onError?: (error: Error, errorInfo: ErrorInfo) => void;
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
    console.error('Error caught by boundary:', error, errorInfo);
    this.props.onError?.(error, errorInfo);
    
    // Send to error tracking service
    if (typeof window !== 'undefined' && window.Sentry) {
      window.Sentry.captureException(error, {
        extra: errorInfo,
      });
    }
  }

  render() {
    if (this.state.hasError) {
      return (
        this.props.fallback || (
          <ErrorFallback 
            error={this.state.error}
            onReset={() => this.setState({ hasError: false })}
          />
        )
      );
    }

    return this.props.children;
  }
}

// app/error.tsx
'use client';

export default function ErrorPage({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="text-center">
        <h1 className="text-4xl font-bold mb-4">Something went wrong</h1>
        <p className="text-gray-600 mb-6">{error.message}</p>
        <button onClick={reset}>Try Again</button>
      </div>
    </div>
  );
}
```

### 7.2 API Error Handling

```typescript
// lib/api/error-handler.ts
export class APIError extends Error {
  constructor(
    message: string,
    public statusCode: number,
    public code: string
  ) {
    super(message);
    this.name = 'APIError';
  }
}

export async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const error = await response.json().catch(() => ({
      message: 'An unexpected error occurred',
    }));
    
    throw new APIError(
      error.message,
      response.status,
      error.code || 'UNKNOWN_ERROR'
    );
  }

  return response.json();
}

// hooks/use-api.ts
import { useMutation } from '@tanstack/react-query';
import { useToast } from '@/components/ui/use-toast';

export function useAPIMutation<TData, TVariables>(
  mutationFn: (vars: TVariables) => Promise<TData>,
  options?: {
    successMessage?: string;
    errorMessage?: string;
  }
) {
  const { toast } = useToast();
  
  return useMutation({
    mutationFn,
    onSuccess: () => {
      if (options?.successMessage) {
        toast({
          title: 'Success',
          description: options.successMessage,
        });
      }
    },
    onError: (error: APIError) => {
      toast({
        title: 'Error',
        description: options?.errorMessage || error.message,
        variant: 'destructive',
      });
    },
  });
}
```

---

## 8. Optimistic Updates

### 8.1 Optimistic UI Pattern

```typescript
// hooks/use-optimistic-wishlist.ts
import { useMutation, useQueryClient } from '@tanstack/react-query';

export function useOptimisticToggleWishlist() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: async (productId: string) => {
      const res = await fetch('/api/wishlist/toggle', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ productId }),
      });
      return res.json();
    },
    
    // Optimistic update
    onMutate: async (productId) => {
      // Cancel outgoing refetches
      await queryClient.cancelQueries({ queryKey: ['wishlist'] });
      
      // Snapshot previous value
      const previousWishlist = queryClient.getQueryData<string[]>(['wishlist']);
      
      // Optimistically update
      queryClient.setQueryData<string[]>(['wishlist'], (old = []) => {
        if (old.includes(productId)) {
          return old.filter(id => id !== productId);
        }
        return [...old, productId];
      });
      
      return { previousWishlist };
    },
    
    // Rollback on error
    onError: (err, productId, context) => {
      queryClient.setQueryData(['wishlist'], context?.previousWishlist);
    },
    
    // Always refetch after
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ['wishlist'] });
    },
  });
}

// components/products/wishlist-button.tsx
'use client';

import { Heart } from 'lucide-react';
import { useOptimisticToggleWishlist } from '@/hooks/use-optimistic-wishlist';

export function WishlistButton({ productId }: { productId: string }) {
  const toggleWishlist = useOptimisticToggleWishlist();
  const { data: wishlist = [] } = useQuery({
    queryKey: ['wishlist'],
    queryFn: fetchWishlist,
  });
  
  const isWishlisted = wishlist.includes(productId);

  return (
    <button
      onClick={() => toggleWishlist.mutate(productId)}
      disabled={toggleWishlist.isPending}
      className={isWishlisted ? 'text-red-500' : 'text-gray-400'}
    >
      <Heart fill={isWishlisted ? 'currentColor' : 'none'} />
    </button>
  );
}
```

---

## References

- [React Query Data Fetching](https://tanstack.com/query/latest/docs/react/guides/query-functions)
- [React Hook Form](https://react-hook-form.com/)
- [Zustand Documentation](https://docs.pmnd.rs/zustand)
