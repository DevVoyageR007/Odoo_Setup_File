# State Management Strategy Document

## Smart Distribution E-Commerce Platform

**Document ID:** FED-SMS-004  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Architecture Team  
**Status:** Draft  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [State Management Architecture](#2-state-management-architecture)
3. [React Query (Server State)](#3-react-query-server-state)
4. [Zustand (Client State)](#4-zustand-client-state)
5. [Context API (Cross-cutting)](#5-context-api-cross-cutting)
6. [URL State](#6-url-state)
7. [State Synchronization](#7-state-synchronization)
8. [Caching Strategy](#8-caching-strategy)
9. [Offline Support](#9-offline-support)
10. [Best Practices](#10-best-practices)

---

## 1. Executive Summary

### 1.1 State Management Stack

| Library | Purpose | Use Case |
|---------|---------|----------|
| **React Query** | Server state management | API data, caching, synchronization |
| **Zustand** | Global client state | Cart, user preferences, UI state |
| **Context API** | Cross-cutting concerns | Theme, locale, authentication |
| **nuqs** | URL state management | Search, filters, pagination |
| **localStorage** | Persistence | Cart persistence across sessions |

### 1.2 State Classification

```
┌─────────────────────────────────────────────────────────────────┐
│                     STATE TYPES                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  SERVER STATE                    CLIENT STATE                   │
│  ├── Products                     ├── Cart                      │
│  ├── Categories                   ├── User Preferences          │
│  ├── Orders                       ├── UI State (sidebar, modal) │
│  ├── User Profile                 ├── Filters                   │
│  ├── Inventory                    ├── Form State                │
│  └── Reviews                      └── Notifications             │
│                                                                  │
│  URL STATE                       CROSS-CUTTING                  │
│  ├── Search Query                 ├── Theme (light/dark)        │
│  ├── Filter Parameters            ├── Locale (en/bn)            │
│  ├── Pagination                   ├── Authentication State      │
│  └── Sort Order                   └── Feature Flags             │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. State Management Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        APPLICATION                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                   REACT QUERY                            │   │
│  │  (Server State - Remote Data Cache)                     │   │
│  │                                                          │   │
│  │  QueryClient                                            │   │
│  │  ├── products: Product[]                                │   │
│  │  ├── categories: Category[]                             │   │
│  │  ├── cart: Cart                                         │   │
│  │  ├── orders: Order[]                                    │   │
│  │  └── user: User                                         │   │
│  │                                                          │   │
│  │  DevTools: React Query Devtools                         │   │
│  │  Persist: None (fresh data preferred)                   │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          │                                       │
│                          ▼                                       │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    ZUSTAND                               │   │
│  │  (Client State - Local Application State)               │   │
│  │                                                          │   │
│  │  Cart Store                                             │   │
│  │  ├── items: CartItem[]                                  │   │
│  │  ├── isOpen: boolean                                    │   │
│  │  └── actions: addItem, removeItem, updateQuantity       │   │
│  │                                                          │   │
│  │  UI Store                                               │   │
│  │  ├── sidebarOpen: boolean                               │   │
│  │  ├── activeModal: string | null                         │   │
│  │  └── theme: 'light' | 'dark'                            │   │
│  │                                                          │   │
│  │  Persist: localStorage (cart)                           │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          │                                       │
│                          ▼                                       │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                 CONTEXT API                              │   │
│  │  (Cross-cutting Concerns)                               │   │
│  │                                                          │   │
│  │  AuthContext                                            │   │
│  │  ThemeContext                                           │   │
│  │  LocaleContext                                          │   │
│  │  NotificationContext                                    │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 State Flow Diagram

```
User Action
    │
    ▼
┌─────────────────┐
│ Client Component │
│ (Zustand Store)  │
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐  ┌─────────────┐
│ Update │  │  API Call   │
│ Local  │  │ (React Query)│
│ State  │  └──────┬──────┘
└────────┘         │
                   ▼
          ┌────────────────┐
          │  Odoo Backend  │
          │  (JSON-RPC)    │
          └───────┬────────┘
                  │
                  ▼
          ┌────────────────┐
          │  Update Cache  │
          │  (React Query) │
          └───────┬────────┘
                  │
                  ▼
          ┌────────────────┐
          │  Notify UI     │
          │  (Re-render)   │
          └────────────────┘
```

---

## 3. React Query (Server State)

### 3.1 Query Client Configuration

```typescript
// lib/query-client.ts
import { QueryClient, QueryCache, MutationCache } from '@tanstack/react-query';
import { toast } from '@/components/ui/use-toast';

export function makeQueryClient() {
  return new QueryClient({
    queryCache: new QueryCache({
      onError: (error, query) => {
        if (query.meta?.errorMessage) {
          toast({
            title: 'Error',
            description: query.meta.errorMessage as string,
            variant: 'destructive',
          });
        }
      },
    }),
    mutationCache: new MutationCache({
      onError: (error, variables, context, mutation) => {
        if (mutation.meta?.errorMessage) {
          toast({
            title: 'Error',
            description: mutation.meta.errorMessage as string,
            variant: 'destructive',
          });
        }
      },
    }),
    defaultOptions: {
      queries: {
        // Stale time: How long data is considered fresh
        staleTime: 1000 * 60 * 5, // 5 minutes
        
        // GC time: How long inactive data stays in cache
        gcTime: 1000 * 60 * 30, // 30 minutes
        
        // Retry configuration
        retry: 3,
        retryDelay: (attemptIndex) => Math.min(1000 * 2 ** attemptIndex, 30000),
        
        // Refetch behavior
        refetchOnWindowFocus: true,
        refetchOnReconnect: true,
        refetchOnMount: 'always',
        
        // Network mode
        networkMode: 'online',
      },
      mutations: {
        retry: 1,
        networkMode: 'online',
      },
    },
  });
}

// Singleton pattern for SSR safety
let browserQueryClient: QueryClient | undefined;

export function getQueryClient() {
  if (typeof window === 'undefined') {
    // Server: always make a new query client
    return makeQueryClient();
  }
  // Browser: make a new query client if we don't already have one
  if (!browserQueryClient) {
    browserQueryClient = makeQueryClient();
  }
  return browserQueryClient;
}
```

### 3.2 Query Keys Strategy

```typescript
// lib/query-keys.ts
export const queryKeys = {
  // Products
  products: {
    all: ['products'] as const,
    lists: () => [...queryKeys.products.all, 'list'] as const,
    list: (filters: ProductFilters) => 
      [...queryKeys.products.lists(), filters] as const,
    details: () => [...queryKeys.products.all, 'detail'] as const,
    detail: (slug: string) => 
      [...queryKeys.products.details(), slug] as const,
    search: (query: string) => 
      [...queryKeys.products.all, 'search', query] as const,
    related: (slug: string) => 
      [...queryKeys.products.detail(slug), 'related'] as const,
    reviews: (slug: string) => 
      [...queryKeys.products.detail(slug), 'reviews'] as const,
  },
  
  // Categories
  categories: {
    all: ['categories'] as const,
    lists: () => [...queryKeys.categories.all, 'list'] as const,
    tree: () => [...queryKeys.categories.all, 'tree'] as const,
    detail: (slug: string) => 
      [...queryKeys.categories.all, 'detail', slug] as const,
  },
  
  // Cart
  cart: {
    all: ['cart'] as const,
    detail: () => [...queryKeys.cart.all, 'detail'] as const,
    summary: () => [...queryKeys.cart.all, 'summary'] as const,
  },
  
  // Orders
  orders: {
    all: ['orders'] as const,
    lists: () => [...queryKeys.orders.all, 'list'] as const,
    list: (filters: OrderFilters) => 
      [...queryKeys.orders.lists(), filters] as const,
    detail: (id: string) => 
      [...queryKeys.orders.all, 'detail', id] as const,
  },
  
  // User
  user: {
    all: ['user'] as const,
    profile: () => [...queryKeys.user.all, 'profile'] as const,
    addresses: () => [...queryKeys.user.all, 'addresses'] as const,
    wishlist: () => [...queryKeys.user.all, 'wishlist'] as const,
  },
};
```

### 3.3 Custom Query Hooks

```typescript
// hooks/queries/use-products.ts
import { useQuery, useInfiniteQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { queryKeys } from '@/lib/query-keys';
import { fetchProducts, fetchProduct, searchProducts } from '@/lib/api/products';

// Get all products with filters
export function useProducts(filters: ProductFilters = {}) {
  return useQuery({
    queryKey: queryKeys.products.list(filters),
    queryFn: () => fetchProducts(filters),
    staleTime: 1000 * 60 * 5,
  });
}

// Get single product
export function useProduct(slug: string) {
  return useQuery({
    queryKey: queryKeys.products.detail(slug),
    queryFn: () => fetchProduct(slug),
    staleTime: 1000 * 60 * 10,
    enabled: !!slug,
  });
}

// Infinite scroll products
export function useInfiniteProducts(filters: ProductFilters = {}) {
  return useInfiniteQuery({
    queryKey: queryKeys.products.list(filters),
    queryFn: ({ pageParam }) => fetchProducts({ ...filters, page: pageParam }),
    initialPageParam: 1,
    getNextPageParam: (lastPage) => 
      lastPage.hasMore ? lastPage.nextPage : undefined,
    staleTime: 1000 * 60 * 5,
  });
}

// Search products
export function useProductSearch(query: string) {
  return useQuery({
    queryKey: queryKeys.products.search(query),
    queryFn: () => searchProducts(query),
    enabled: query.length > 2,
    staleTime: 1000 * 60 * 2,
  });
}
```

```typescript
// hooks/queries/use-cart.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { queryKeys } from '@/lib/query-keys';
import { fetchCart, addToCart, updateCartItem, removeFromCart } from '@/lib/api/cart';

export function useCart() {
  return useQuery({
    queryKey: queryKeys.cart.detail(),
    queryFn: fetchCart,
    staleTime: 0, // Always fresh
  });
}

export function useAddToCart() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: addToCart,
    onSuccess: () => {
      // Invalidate and refetch cart
      queryClient.invalidateQueries({ queryKey: queryKeys.cart.all });
      
      // Show success toast
      toast({
        title: 'Added to cart',
        description: 'Item has been added to your cart.',
      });
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      });
    },
  });
}

export function useUpdateCartItem() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: updateCartItem,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: queryKeys.cart.all });
    },
  });
}

export function useRemoveFromCart() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: removeFromCart,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: queryKeys.cart.all });
    },
  });
}
```

### 3.4 Optimistic Updates

```typescript
// hooks/mutations/use-toggle-wishlist.ts
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { queryKeys } from '@/lib/query-keys';
import { toggleWishlist } from '@/lib/api/wishlist';

export function useToggleWishlist() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: toggleWishlist,
    
    // Optimistic update
    onMutate: async (productId) => {
      // Cancel outgoing refetches
      await queryClient.cancelQueries({ queryKey: queryKeys.user.wishlist() });
      
      // Snapshot previous value
      const previousWishlist = queryClient.getQueryData(queryKeys.user.wishlist());
      
      // Optimistically update
      queryClient.setQueryData(queryKeys.user.wishlist(), (old: string[]) => {
        if (old.includes(productId)) {
          return old.filter(id => id !== productId);
        }
        return [...old, productId];
      });
      
      // Return context for rollback
      return { previousWishlist };
    },
    
    // Rollback on error
    onError: (err, productId, context) => {
      queryClient.setQueryData(
        queryKeys.user.wishlist(),
        context?.previousWishlist
      );
    },
    
    // Always refetch after error or success
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: queryKeys.user.wishlist() });
    },
  });
}
```

---

## 4. Zustand (Client State)

### 4.1 Cart Store

```typescript
// stores/cart-store.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import { immer } from 'zustand/middleware/immer';

interface CartItem {
  id: string;
  productId: string;
  name: string;
  price: number;
  quantity: number;
  image: string;
  variant?: {
    id: string;
    name: string;
  };
}

interface CartState {
  items: CartItem[];
  isOpen: boolean;
  isLoading: boolean;
  error: string | null;
  
  // Computed
  totalItems: () => number;
  totalPrice: () => number;
  
  // Actions
  addItem: (item: Omit<CartItem, 'id'>) => void;
  removeItem: (productId: string) => void;
  updateQuantity: (productId: string, quantity: number) => void;
  clearCart: () => void;
  toggleCart: () => void;
  openCart: () => void;
  closeCart: () => void;
}

export const useCartStore = create<CartState>()(
  immer(
    persist(
      (set, get) => ({
        items: [],
        isOpen: false,
        isLoading: false,
        error: null,
        
        // Computed
        totalItems: () => {
          return get().items.reduce((sum, item) => sum + item.quantity, 0);
        },
        
        totalPrice: () => {
          return get().items.reduce(
            (sum, item) => sum + item.price * item.quantity, 
            0
          );
        },
        
        // Actions
        addItem: (item) => {
          set((state) => {
            const existingItem = state.items.find(
              i => i.productId === item.productId && 
                   i.variant?.id === item.variant?.id
            );
            
            if (existingItem) {
              existingItem.quantity += item.quantity;
            } else {
              state.items.push({ ...item, id: crypto.randomUUID() });
            }
          });
        },
        
        removeItem: (productId) => {
          set((state) => {
            state.items = state.items.filter(i => i.productId !== productId);
          });
        },
        
        updateQuantity: (productId, quantity) => {
          set((state) => {
            const item = state.items.find(i => i.productId === productId);
            if (item) {
              if (quantity <= 0) {
                state.items = state.items.filter(i => i.productId !== productId);
              } else {
                item.quantity = quantity;
              }
            }
          });
        },
        
        clearCart: () => {
          set((state) => {
            state.items = [];
          });
        },
        
        toggleCart: () => {
          set((state) => {
            state.isOpen = !state.isOpen;
          });
        },
        
        openCart: () => {
          set((state) => {
            state.isOpen = true;
          });
        },
        
        closeCart: () => {
          set((state) => {
            state.isOpen = false;
          });
        },
      }),
      {
        name: 'smart-distribution-cart',
        storage: createJSONStorage(() => localStorage),
        partialize: (state) => ({ items: state.items }),
        // Sync across tabs
        onRehydrateStorage: () => (state) => {
          console.log('Cart rehydrated:', state);
        },
      }
    )
  )
);
```

### 4.2 UI State Store

```typescript
// stores/ui-store.ts
import { create } from 'zustand';
import { immer } from 'zustand/middleware/immer';

interface UIState {
  // Sidebar
  sidebarOpen: boolean;
  sidebarCollapsed: boolean;
  
  // Modals
  activeModal: string | null;
  modalData: Record<string, unknown> | null;
  
  // Toast notifications
  toasts: Array<{
    id: string;
    message: string;
    type: 'success' | 'error' | 'warning' | 'info';
  }>;
  
  // Filters (persisted in session)
  productFilters: {
    category: string | null;
    priceRange: [number, number] | null;
    sortBy: 'price-asc' | 'price-desc' | 'newest' | 'popular';
  };
  
  // Actions
  toggleSidebar: () => void;
  toggleSidebarCollapse: () => void;
  openModal: (modalId: string, data?: Record<string, unknown>) => void;
  closeModal: () => void;
  addToast: (message: string, type: UIState['toasts'][0]['type']) => void;
  removeToast: (id: string) => void;
  setProductFilters: (filters: Partial<UIState['productFilters']>) => void;
}

export const useUIStore = create<UIState>()(
  immer((set, get) => ({
    sidebarOpen: false,
    sidebarCollapsed: false,
    activeModal: null,
    modalData: null,
    toasts: [],
    productFilters: {
      category: null,
      priceRange: null,
      sortBy: 'popular',
    },
    
    toggleSidebar: () => {
      set((state) => {
        state.sidebarOpen = !state.sidebarOpen;
      });
    },
    
    toggleSidebarCollapse: () => {
      set((state) => {
        state.sidebarCollapsed = !state.sidebarCollapsed;
      });
    },
    
    openModal: (modalId, data) => {
      set((state) => {
        state.activeModal = modalId;
        state.modalData = data || null;
      });
    },
    
    closeModal: () => {
      set((state) => {
        state.activeModal = null;
        state.modalData = null;
      });
    },
    
    addToast: (message, type) => {
      const id = crypto.randomUUID();
      set((state) => {
        state.toasts.push({ id, message, type });
      });
      
      // Auto remove after 5 seconds
      setTimeout(() => {
        get().removeToast(id);
      }, 5000);
    },
    
    removeToast: (id) => {
      set((state) => {
        state.toasts = state.toasts.filter(t => t.id !== id);
      });
    },
    
    setProductFilters: (filters) => {
      set((state) => {
        state.productFilters = { ...state.productFilters, ...filters };
      });
    },
  }))
);
```

### 4.3 User Preferences Store

```typescript
// stores/user-preferences-store.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface UserPreferences {
  theme: 'light' | 'dark' | 'system';
  language: 'en' | 'bn';
  currency: 'BDT' | 'USD';
  notifications: {
    email: boolean;
    sms: boolean;
    push: boolean;
  };
  recentlyViewed: string[];
  
  setTheme: (theme: UserPreferences['theme']) => void;
  setLanguage: (language: UserPreferences['language']) => void;
  addRecentlyViewed: (productId: string) => void;
}

export const useUserPreferences = create<UserPreferences>()(
  persist(
    (set) => ({
      theme: 'system',
      language: 'en',
      currency: 'BDT',
      notifications: {
        email: true,
        sms: false,
        push: true,
      },
      recentlyViewed: [],
      
      setTheme: (theme) => set({ theme }),
      setLanguage: (language) => set({ language }),
      
      addRecentlyViewed: (productId) => {
        set((state) => ({
          recentlyViewed: [
            productId,
            ...state.recentlyViewed.filter(id => id !== productId),
          ].slice(0, 10),
        }));
      },
    }),
    {
      name: 'smart-distribution-preferences',
    }
  )
);
```

---

## 5. Context API (Cross-cutting)

### 5.1 Auth Context

```typescript
// contexts/auth-context.tsx
'use client';

import { createContext, useContext, useEffect, useState } from 'react';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import { getSession, logout as logoutApi } from '@/lib/api/auth';
import type { User } from '@/types/user';

interface AuthContextType {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  logout: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | null>(null);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const queryClient = useQueryClient();
  
  const { data: user, isLoading } = useQuery({
    queryKey: ['auth', 'session'],
    queryFn: getSession,
    retry: false,
    staleTime: 1000 * 60 * 5,
  });

  const logout = async () => {
    await logoutApi();
    queryClient.clear();
    window.location.href = '/';
  };

  return (
    <AuthContext.Provider
      value={{
        user: user || null,
        isLoading,
        isAuthenticated: !!user,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
}
```

### 5.2 Theme Context

```typescript
// contexts/theme-context.tsx
'use client';

import { createContext, useContext, useEffect } from 'react';
import { useUserPreferences } from '@/stores/user-preferences-store';

type Theme = 'light' | 'dark' | 'system';

interface ThemeContextType {
  theme: Theme;
  setTheme: (theme: Theme) => void;
  resolvedTheme: 'light' | 'dark';
}

const ThemeContext = createContext<ThemeContextType | null>(null);

export function ThemeProvider({ children }: { children: React.ReactNode }) {
  const { theme, setTheme } = useUserPreferences();
  
  const resolvedTheme = theme === 'system' 
    ? window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'
    : theme;

  useEffect(() => {
    const root = document.documentElement;
    root.classList.remove('light', 'dark');
    root.classList.add(resolvedTheme);
  }, [resolvedTheme]);

  return (
    <ThemeContext.Provider value={{ theme, setTheme, resolvedTheme }}>
      {children}
    </ThemeContext.Provider>
  );
}

export function useTheme() {
  const context = useContext(ThemeContext);
  if (!context) {
    throw new Error('useTheme must be used within ThemeProvider');
  }
  return context;
}
```

---

## 6. URL State

### 6.1 URL State Management with nuqs

```typescript
// hooks/use-product-filters.ts
import { useQueryState, parseAsString, parseAsInteger, parseAsArrayOf } from 'nuqs';

export function useProductFilters() {
  const [category, setCategory] = useQueryState(
    'category',
    parseAsString.withDefault('')
  );
  
  const [minPrice, setMinPrice] = useQueryState(
    'minPrice',
    parseAsInteger.withDefault(0)
  );
  
  const [maxPrice, setMaxPrice] = useQueryState(
    'maxPrice', 
    parseAsInteger.withDefault(100000)
  );
  
  const [sortBy, setSortBy] = useQueryState(
    'sort',
    parseAsString.withDefault('popular')
  );
  
  const [page, setPage] = useQueryState(
    'page',
    parseAsInteger.withDefault(1)
  );
  
  const [brands, setBrands] = useQueryState(
    'brands',
    parseAsArrayOf(parseAsString).withDefault([])
  );

  return {
    filters: {
      category,
      minPrice,
      maxPrice,
      sortBy,
      page,
      brands,
    },
    setCategory,
    setMinPrice,
    setMaxPrice,
    setSortBy,
    setPage,
    setBrands,
    resetFilters: () => {
      setCategory('');
      setMinPrice(0);
      setMaxPrice(100000);
      setSortBy('popular');
      setPage(1);
      setBrands([]);
    },
  };
}
```

---

## 7. State Synchronization

### 7.1 Server-Client Cart Sync

```typescript
// hooks/use-sync-cart.ts
import { useEffect } from 'react';
import { useQuery, useMutation } from '@tanstack/react-query';
import { useCartStore } from '@/stores/cart-store';
import { fetchCart, syncCart } from '@/lib/api/cart';

export function useSyncCart() {
  const { items, addItem } = useCartStore();
  
  // Fetch server cart on mount
  const { data: serverCart } = useQuery({
    queryKey: ['cart', 'server'],
    queryFn: fetchCart,
    enabled: typeof window !== 'undefined',
  });
  
  // Sync mutation
  const syncMutation = useMutation({
    mutationFn: syncCart,
  });
  
  // Merge server cart with local on auth
  useEffect(() => {
    if (serverCart && serverCart.items.length > 0) {
      // Add server items not in local cart
      serverCart.items.forEach(serverItem => {
        const exists = items.some(
          localItem => localItem.productId === serverItem.productId
        );
        if (!exists) {
          addItem(serverItem);
        }
      });
    }
  }, [serverCart]);
  
  // Sync to server when cart changes (debounced)
  useEffect(() => {
    const timeout = setTimeout(() => {
      if (items.length > 0) {
        syncMutation.mutate(items);
      }
    }, 2000);
    
    return () => clearTimeout(timeout);
  }, [items]);
}
```

---

## 8. Caching Strategy

### 8.1 Cache Hierarchy

```
┌─────────────────────────────────────────────────────────────────┐
│                     CACHE HIERARCHY                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  L1: Browser Cache (HTTP)                                       │
│  ├── Static assets (JS, CSS, images)                            │
│  ├── CDN cached API responses                                   │
│  └── TTL: 1 year for assets, varies for API                     │
│                                                                  │
│  L2: Service Worker Cache (PWA)                                 │
│  ├── App shell                                                  │
│  ├── Static pages                                               │
│  └── Strategy: Cache-first, network fallback                    │
│                                                                  │
│  L3: React Query Cache (Memory)                                 │
│  ├── Server state                                               │
│  ├── Stale-while-revalidate                                     │
│  └── TTL: 5-30 minutes based on data type                       │
│                                                                  │
│  L4: Zustand + localStorage                                     │
│  ├── Cart items                                                 │
│  ├── User preferences                                           │
│  └── Persistent across sessions                                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 9. Offline Support

### 9.1 PWA Offline Strategy

```typescript
// public/sw.js (Service Worker)
const CACHE_NAME = 'smart-distribution-v1';
const STATIC_ASSETS = [
  '/',
  '/offline.html',
  '/static/js/main.js',
  '/static/css/main.css',
];

// Install: Cache static assets
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(STATIC_ASSETS);
    })
  );
});

// Fetch: Cache-first strategy for assets, network-first for API
self.addEventListener('fetch', (event) => {
  const { request } = event;
  
  // API calls: Network first, cache fallback
  if (request.url.includes('/api/')) {
    event.respondWith(
      fetch(request)
        .then((response) => {
          const clone = response.clone();
          caches.open(CACHE_NAME).then((cache) => {
            cache.put(request, clone);
          });
          return response;
        })
        .catch(() => caches.match(request))
    );
  }
  
  // Static assets: Cache first
  else {
    event.respondWith(
      caches.match(request).then((response) => {
        return response || fetch(request);
      })
    );
  }
});
```

---

## 10. Best Practices

### 10.1 State Management Rules

1. **Server state goes to React Query**
   - Any data fetched from API
   - Use proper query keys
   - Handle loading/error states

2. **Global UI state goes to Zustand**
   - Cart items
   - Sidebar/modal visibility
   - Filters (temporary)

3. **Cross-cutting concerns use Context**
   - Authentication
   - Theme
   - Locale

4. **Shareable URL state uses nuqs**
   - Search queries
   - Filter parameters
   - Pagination

5. **Component-level state uses useState**
   - Form inputs
   - Local toggles
   - Animation states

### 10.2 Performance Rules

1. **Memoize expensive computations**
2. **Use proper dependency arrays**
3. **Split large stores into smaller ones**
4. **Use selectors to prevent unnecessary re-renders**
5. **Implement proper cleanup in useEffect**

---

## References

- [TanStack Query Documentation](https://tanstack.com/query/latest)
- [Zustand Documentation](https://docs.pmnd.rs/zustand)
- [nuqs Documentation](https://nuqs.47ng.com/)
