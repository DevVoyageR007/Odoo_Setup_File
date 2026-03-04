# Phase 4: Next.js Frontend Foundation

**Duration:** Week 4 (5 days, 40 hours)
**Target Completion:** End of Week 4
**Stack:** Next.js 14.1 + React 18.2 + TypeScript 5.3 + TailwindCSS 3.4 + Shadcn/ui
**Context:** Smart Distribution FMCG e-commerce platform, Bangladesh market. Mobile-first (80% mobile traffic on 3G/4G). Bangla + English bilingual. 190+ SKUs across Baby Care, Adult Care, Household, Food, Oral Care, Medical.

---

## Phase Overview

### Objective

Build the complete Next.js 14 frontend application with App Router, TypeScript, Shadcn/ui + Tailwind CSS 3.4+, and a scalable component architecture. Implement the design system, core layouts, homepage (with Swiper.js hero), product listing page (PLP), product detail page (PDP), shopping cart, search with Bangla support, Zustand state management, TanStack React Query 5.0+ API integration, and mobile performance optimization. Includes Bangla (BN) language support via next-i18next 14.0+, Zod 3.22+ form validation, React Hook Form 7.50+, AVIF/WebP image optimization, and a performance budget (bundle <200KB gzipped, FCP <1.8s, LCP <2.5s).

### Key Deliverables

- [ ] Shadcn/ui + Tailwind CSS 3.4+ design system with Smart Distribution brand theme
- [ ] Bangla language support (next-i18next 14.0+, EN/BN toggle, Noto Sans Bengali font)
- [ ] Reusable component library (Header, Footer, ProductCard, Button variants, Skeleton loaders)
- [ ] Main layout with responsive header, sticky nav, mobile hamburger, breadcrumbs
- [ ] Homepage with hero slider (Swiper.js), featured categories, bestsellers, testimonials
- [ ] Product listing page with filters, sorting, infinite scroll/load more, SSR for SEO
- [ ] Product detail page with image zoom, variant selector, tabs, JSON-LD schema
- [ ] Shopping cart with persistent state, coupon input, delivery estimate, mini cart
- [ ] Search with autocomplete, Bangla support, recent history, analytics events
- [ ] Zustand stores (cart, auth, UI, wishlist) with localStorage/sessionStorage persistence
- [ ] TanStack React Query 5.0+ API layer with optimistic updates and prefetching
- [ ] Mobile performance: <200KB bundle, FCP <1.8s, LCP <2.5s, Lighthouse >90

### Success Criteria

- Next.js app runs without errors on localhost:3000
- All pages load within 2 seconds on localhost
- TypeScript strict mode enabled with zero errors
- Mobile viewport (375px) fully functional with touch-friendly 44x44px tap targets
- Bangla language toggle switches all translatable content between EN/BN
- State management persists across routes and page refreshes
- API integration fetches data from Odoo backend via TanStack Query
- Lighthouse mobile performance score > 90
- Bundle size < 200KB gzipped, FCP < 1.8s, LCP < 2.5s

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 3 completed (Odoo API endpoints functional at http://localhost:8069)
- [ ] Node.js 20.x LTS installed (20.11.1+)
- [ ] npm 10.2.4+ or yarn 1.22.x package manager
- [ ] VS Code with recommended extensions installed
- [ ] Git repository initialized for version control

### Required Knowledge

- React 18+ fundamentals (hooks, components, Suspense)
- Next.js 14 App Router architecture (layouts, loading, error boundaries)
- TypeScript strict mode and generics
- Tailwind CSS utility classes and custom configuration
- REST API integration patterns
- Basic understanding of i18n concepts for bilingual support

### Required Tools

| Tool | Version | Purpose |
|------|---------|---------|
| Node.js | 20.11.1 LTS | JavaScript runtime |
| npm | 10.2.4+ | Package manager |
| VS Code | Latest | Code editor |
| Chrome DevTools | Latest | Debugging and Lighthouse |

**VS Code Extensions:**
- ESLint
- Prettier - Code formatter
- Tailwind CSS IntelliSense
- TypeScript language features
- i18n Ally (for translation management)

---

## Milestones

---

### Milestone 4.1: Design System & Component Library Setup

**Objective:** Install and configure Shadcn/ui on top of Tailwind CSS 3.4+ with a custom Smart Distribution brand theme. Define mobile-first breakpoints (375px, 768px, 1024px, 1440px), set up Bangla font support (Noto Sans Bengali via Google Fonts), build foundational custom components (Header, Footer, ProductCard, Button, Badge, Skeleton loaders), and prepare dark mode CSS variable structure.

**Tasks:**

**Task 4.1.1** - Create Next.js 14 project with TypeScript and Tailwind CSS

```bash
cd ~/projects/smart_distribution
npx create-next-app@14 frontend \
  --typescript --tailwind --app --eslint --src-dir \
  --import-alias "@/*"
cd frontend
```

**Task 4.1.2** - Install all core dependencies

```bash
# UI and styling
npm install @tanstack/react-query@5 zustand@4.5 axios clsx tailwind-merge
npm install swiper react-zoom-pan-pinch

# Forms and validation
npm install zod@3.22 react-hook-form@7.50 @hookform/resolvers

# i18n (Bangla support)
npm install next-i18next@14 i18next react-i18next

# SEO
npm install next-seo@6.5

# Dev dependencies
npm install -D @types/node @types/react @types/react-dom \
  prettier prettier-plugin-tailwindcss \
  @next/bundle-analyzer tailwindcss-animate
```

**Task 4.1.3** - Initialize Shadcn/ui component library

```bash
npx shadcn-ui@latest init
# When prompted:
#   TypeScript: yes
#   Style: Default
#   Base color: Slate
#   CSS variables: yes
#   tailwind.config.js: tailwind.config.ts
#   Components directory: src/components/ui
#   Utils directory: src/lib/utils

# Install commonly used Shadcn/ui components
npx shadcn-ui@latest add button input card badge dialog \
  dropdown-menu sheet tabs select separator skeleton \
  toast tooltip avatar command popover form label textarea
```

> **Note on Shadcn/ui + Tailwind CSS:** Shadcn/ui is NOT a separate npm package. It generates component source code directly into your `src/components/ui/` directory using Tailwind CSS classes and Radix UI primitives. You own the code and can customize every component.

**Task 4.1.4** - Configure TypeScript strict mode with path aliases

```typescript
// tsconfig.json
{
  "compilerOptions": {
    "target": "ES2022",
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
    "plugins": [{ "name": "next" }],
    "paths": {
      "@/*": ["./src/*"],
      "@/components/*": ["./src/components/*"],
      "@/lib/*": ["./src/lib/*"],
      "@/types/*": ["./src/types/*"],
      "@/hooks/*": ["./src/hooks/*"],
      "@/store/*": ["./src/store/*"],
      "@/locales/*": ["./src/locales/*"]
    },
    "baseUrl": "."
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}
```

**Task 4.1.5** - Configure Tailwind CSS 3.4+ with Smart Distribution brand theme and mobile-first breakpoints

```typescript
// tailwind.config.ts
import type { Config } from 'tailwindcss';

const config: Config = {
  darkMode: ['class'],
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    screens: {
      'xs': '375px',   // Mobile (iPhone SE, base target)
      'sm': '640px',   // Small mobile landscape
      'md': '768px',   // Tablet
      'lg': '1024px',  // Laptop/Desktop
      'xl': '1440px',  // Large desktop
      '2xl': '1536px', // Extra large
    },
    extend: {
      colors: {
        primary: {
          50: '#eff6ff', 100: '#dbeafe', 200: '#bfdbfe',
          300: '#93c5fd', 400: '#60a5fa', 500: '#2563eb',
          600: '#1d4ed8', 700: '#1e40af', 800: '#1e3a8a',
          900: '#172554', 950: '#0f172a',
        },
        secondary: {
          50: '#f0fdf4', 100: '#dcfce7', 200: '#bbf7d0',
          300: '#86efac', 400: '#4ade80', 500: '#16a34a',
          600: '#15803d', 700: '#166534', 800: '#14532d', 900: '#052e16',
        },
        accent: {
          50: '#fff7ed', 100: '#ffedd5', 200: '#fed7aa',
          300: '#fdba74', 400: '#fb923c', 500: '#f97316',
          600: '#ea580c', 700: '#c2410c', 800: '#9a3412', 900: '#7c2d12',
        },
        success: { 50: '#f0fdf4', 500: '#22c55e', 600: '#16a34a', 700: '#15803d' },
        warning: { 50: '#fffbeb', 500: '#f59e0b', 600: '#d97706', 700: '#b45309' },
        error:   { 50: '#fef2f2', 500: '#ef4444', 600: '#dc2626', 700: '#b91c1c' },
      },
      fontFamily: {
        sans: ['var(--font-inter)', 'system-ui', 'sans-serif'],
        bangla: ['var(--font-noto-sans-bengali)', 'Noto Sans Bengali', 'sans-serif'],
      },
      fontSize: {
        'xs': ['0.75rem', { lineHeight: '1rem' }],
        'sm': ['0.875rem', { lineHeight: '1.25rem' }],
        'base': ['1rem', { lineHeight: '1.5rem' }],
        'lg': ['1.125rem', { lineHeight: '1.75rem' }],
        'xl': ['1.25rem', { lineHeight: '1.75rem' }],
        '2xl': ['1.5rem', { lineHeight: '2rem' }],
        '3xl': ['1.875rem', { lineHeight: '2.25rem' }],
      },
      spacing: { '18': '4.5rem', '88': '22rem', '128': '32rem' },
      borderRadius: { 'sm': '0.25rem', 'DEFAULT': '0.5rem', 'lg': '0.75rem', 'xl': '1rem' },
      animation: {
        'fade-in': 'fadeIn 0.3s ease-in-out',
        'slide-up': 'slideUp 0.3s ease-out',
        'slide-in-right': 'slideInRight 0.3s ease-out',
      },
      keyframes: {
        fadeIn: { '0%': { opacity: '0' }, '100%': { opacity: '1' } },
        slideUp: {
          '0%': { transform: 'translateY(10px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        slideInRight: {
          '0%': { transform: 'translateX(100%)', opacity: '0' },
          '100%': { transform: 'translateX(0)', opacity: '1' },
        },
      },
    },
  },
  plugins: [require('tailwindcss-animate')],
};
export default config;
```

**Task 4.1.6** - Create environment variables and project structure

```bash
# .env.local
NEXT_PUBLIC_API_BASE_URL=http://localhost:8069/api/v1
NEXT_PUBLIC_ODOO_URL=http://localhost:8069
NEXT_PUBLIC_APP_NAME=Smart Distribution
NEXT_PUBLIC_APP_NAME_BN=স্মার্ট ডিস্ট্রিবিউশন
NEXT_PUBLIC_CURRENCY=BDT
NEXT_PUBLIC_CURRENCY_SYMBOL=৳
NEXT_PUBLIC_DEFAULT_LOCALE=en
```

```bash
mkdir -p src/{components,lib,types,hooks,store,app,locales}
mkdir -p src/components/{ui,layout,products,cart,common,search,home}
mkdir -p src/lib/{api,utils,validators}
mkdir -p src/locales/{en,bn}
mkdir -p public/{images,icons,fonts}
```

**Task 4.1.7** - Create core TypeScript type definitions

```typescript
// src/types/product.ts
export interface Product {
  id: number;
  name: string;
  name_bn: string;
  slug: string;
  description: string;
  description_bn: string;
  list_price: number;
  standard_price: number;
  currency: string;
  categ_id: number | null;
  category_name: string | null;
  category_name_bn: string | null;
  image_url: string | null;
  images: string[];
  is_published: boolean;
  rating_avg: number;
  review_count: number;
  is_featured: boolean;
  is_bestseller: boolean;
  discount_percentage: number;
  qty_available: number;
  in_stock: boolean;
  sku: string;
  weight: number;
  variants?: ProductVariant[];
  specifications?: Record<string, string>;
}

export interface ProductVariant {
  id: number;
  name: string;
  default_code: string;
  price: number;
  qty_available: number;
  attributes: { name: string; value: string }[];
}

export interface Category {
  id: number;
  name: string;
  name_bn: string;
  slug: string;
  parent_id: number | null;
  product_count: number;
  image_url: string | null;
  children?: Category[];
}

export interface Brand {
  id: number;
  name: string;
  product_count: number;
  logo_url: string | null;
}
```

```typescript
// src/types/cart.ts
export interface CartItem {
  id: number;
  product_id: number;
  product_name: string;
  product_name_bn: string;
  quantity: number;
  price_unit: number;
  discount: number;
  subtotal: number;
  image_url: string;
  max_qty: number;
  variant_id?: number;
  variant_name?: string;
}

export interface Cart {
  items: CartItem[];
  total_quantity: number;
  subtotal: number;
  tax_amount: number;
  delivery_charge: number;
  total_amount: number;
  coupon_code?: string;
  coupon_discount?: number;
}
```

```typescript
// src/types/api.ts
export interface ApiResponse<T = unknown> {
  success: boolean;
  status: number;
  data?: T;
  message?: string;
  error?: { message: string; details?: unknown };
}

export interface PaginatedResponse<T> {
  items: T[];
  pagination: {
    total: number;
    limit: number;
    offset: number;
    has_next: boolean;
    pages: number;
    current_page: number;
  };
}

export interface ProductFilters {
  category?: string;
  brand?: string;
  min_price?: number;
  max_price?: number;
  sort_by?: 'price_asc' | 'price_desc' | 'popularity' | 'newest' | 'rating';
  in_stock?: boolean;
  search?: string;
  page?: number;
  limit?: number;
}
```

```typescript
// src/types/index.ts
export * from './product';
export * from './cart';
export * from './api';
```

**Task 4.1.8** - Create utility functions

```typescript
// src/lib/utils/cn.ts (Shadcn/ui generates this, verify it exists)
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
```

```typescript
// src/lib/utils/format.ts
export function formatCurrency(amount: number, locale: string = 'en'): string {
  const symbol = '৳';
  const formatted = amount.toFixed(2);
  if (locale === 'bn') {
    return `${symbol}${toBanglaDigits(formatted)}`;
  }
  return `${symbol}${formatted}`;
}

export function toBanglaDigits(str: string): string {
  const banglaDigits = ['০', '১', '২', '৩', '৪', '৫', '৬', '৭', '৮', '৯'];
  return str.replace(/[0-9]/g, (d) => banglaDigits[parseInt(d)]);
}

export function slugify(text: string): string {
  return text.toLowerCase().replace(/[^\w\s-]/g, '').replace(/[\s_-]+/g, '-').replace(/^-+|-+$/g, '');
}

export function truncateText(text: string, length: number): string {
  if (text.length <= length) return text;
  return text.substring(0, length) + '...';
}
```

**Task 4.1.9** - Build custom Skeleton loader component

```typescript
// src/components/ui/product-card-skeleton.tsx
import { Skeleton } from '@/components/ui/skeleton';

export function ProductCardSkeleton() {
  return (
    <div className="bg-white rounded-lg border p-3 animate-pulse">
      <Skeleton className="w-full aspect-square rounded-md mb-3" />
      <Skeleton className="h-4 w-3/4 mb-2" />
      <Skeleton className="h-3 w-1/2 mb-3" />
      <div className="flex items-center justify-between">
        <Skeleton className="h-5 w-20" />
        <Skeleton className="h-8 w-24 rounded-md" />
      </div>
    </div>
  );
}

export function ProductGridSkeleton({ count = 8 }: { count?: number }) {
  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
      {Array.from({ length: count }).map((_, i) => (
        <ProductCardSkeleton key={i} />
      ))}
    </div>
  );
}
```

**Task 4.1.10** - Configure next.config.js with image optimization

```javascript
// next.config.js
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    formats: ['image/avif', 'image/webp'],
    deviceSizes: [375, 640, 768, 1024, 1440],
    imageSizes: [16, 32, 48, 64, 96, 128, 256],
    remotePatterns: [
      {
        protocol: 'http',
        hostname: 'localhost',
        port: '8069',
        pathname: '/web/image/**',
      },
    ],
  },
  experimental: {
    optimizeCss: true,
  },
};

module.exports = nextConfig;
```

**Task 4.1.11** - Configure Prettier and ESLint

```json
// .prettierrc
{
  "semi": true,
  "trailingComma": "es5",
  "singleQuote": true,
  "printWidth": 100,
  "tabWidth": 2,
  "plugins": ["prettier-plugin-tailwindcss"]
}
```

```json
// .eslintrc.json
{
  "extends": ["next/core-web-vitals", "prettier"],
  "rules": {
    "@typescript-eslint/no-unused-vars": ["error", { "argsIgnorePattern": "^_" }],
    "no-console": ["warn", { "allow": ["warn", "error"] }]
  }
}
```

**Task 4.1.12** - Update package.json scripts

```bash
npm pkg set scripts.dev="next dev"
npm pkg set scripts.build="next build"
npm pkg set scripts.start="next start"
npm pkg set scripts.lint="next lint"
npm pkg set scripts.format="prettier --write ."
npm pkg set scripts.type-check="tsc --noEmit"
npm pkg set scripts.analyze="ANALYZE=true next build"
```

**Technologies Used:**
- Next.js 14.1.0, React 18.2.0, TypeScript 5.3.3
- Tailwind CSS 3.4.1, Shadcn/ui (latest), tailwindcss-animate
- Zod 3.22+, React Hook Form 7.50+, @hookform/resolvers
- next-i18next 14.0+, next-seo 6.5+
- Swiper.js 11.0+, react-zoom-pan-pinch

**Dependencies:** Node.js 20.11.1 installed, Phase 3 API endpoints operational

**Time Estimate:** 4 hours

**Success Criteria:**
- `npm run dev` starts dev server on localhost:3000 without errors
- Shadcn/ui components generated in `src/components/ui/` (button, card, skeleton, etc.)
- `npm run type-check` returns zero TypeScript errors
- Tailwind custom theme renders brand colors correctly (primary blue #2563eb)
- All dependencies installed without version conflicts
- Environment variables accessible via `process.env.NEXT_PUBLIC_*`

**Validation Steps:**

```bash
cd ~/projects/smart_distribution/frontend
npm run type-check   # Zero TypeScript errors
npm run lint         # Zero ESLint errors
npm run dev          # Dev server starts on :3000
# Open http://localhost:3000 - verify default page renders
```

**Troubleshooting Tips:**
1. **`create-next-app` fails:** Update npm with `npm install -g npm@latest`, then retry.
2. **Shadcn/ui init fails:** Ensure `tailwind.config.ts` exists before running `npx shadcn-ui init`. Delete `components.json` and retry if corrupted.
3. **TypeScript path alias errors:** Verify `baseUrl: "."` and `paths` in tsconfig.json. Restart VS Code TypeScript server (Cmd+Shift+P > "TypeScript: Restart TS Server").
4. **Tailwind classes not applying:** Check `content` array in tailwind.config.ts includes all source file directories. Run `npm run dev` to trigger JIT compilation.
5. **Dependency version conflicts:** Delete `node_modules` and `package-lock.json`, then run `npm install` fresh.

---

### Milestone 4.2: Layout & Navigation

**Objective:** Create the root layout (app/layout.tsx) with Inter + Noto Sans Bengali fonts, build a responsive Header with mobile hamburger menu (Shadcn Sheet slide-out drawer) and sticky scroll behavior, Footer with company info/links/newsletter/payment icons, breadcrumb navigation, and a language toggle (EN/BN) powered by next-i18next 14.0+. All interactive elements must meet 44x44px minimum touch targets.

**Tasks:**

**Task 4.2.1** - Configure i18n with EN and BN locales

```typescript
// src/lib/i18n.ts
import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import enCommon from '@/locales/en/common.json';
import bnCommon from '@/locales/bn/common.json';

i18n.use(initReactI18next).init({
  resources: {
    en: { common: enCommon },
    bn: { common: bnCommon },
  },
  defaultNS: 'common',
  lng: 'en',
  fallbackLng: 'en',
  interpolation: { escapeValue: false },
});

export default i18n;
```

```json
// src/locales/en/common.json
{
  "app_name": "Smart Distribution",
  "nav": {
    "home": "Home",
    "products": "All Products",
    "categories": "Categories",
    "deals": "Hot Deals",
    "new_arrivals": "New Arrivals",
    "account": "Account",
    "orders": "Orders",
    "wishlist": "Wishlist",
    "cart": "Cart",
    "track_order": "Track Order",
    "help": "Help & Support",
    "search_placeholder": "Search for products..."
  },
  "footer": {
    "company_desc": "Your trusted online grocery and distribution platform in Bangladesh.",
    "quick_links": "Quick Links",
    "customer_service": "Customer Service",
    "legal": "Legal",
    "follow_us": "Follow Us",
    "newsletter": "Subscribe to Newsletter",
    "newsletter_placeholder": "Enter your email",
    "subscribe": "Subscribe",
    "copyright": "All rights reserved.",
    "about": "About Us",
    "shop": "Shop",
    "special_offers": "Special Offers",
    "help_center": "Help Center",
    "returns": "Returns & Refunds",
    "shipping": "Shipping Info",
    "contact": "Contact Us",
    "privacy": "Privacy Policy",
    "terms": "Terms of Service"
  },
  "common": {
    "add_to_cart": "Add to Cart",
    "buy_now": "Buy Now",
    "out_of_stock": "Out of Stock",
    "in_stock": "In Stock",
    "low_stock": "Low Stock",
    "view_all": "View All",
    "continue_shopping": "Continue Shopping",
    "proceed_checkout": "Proceed to Checkout",
    "language": "Language",
    "english": "English",
    "bangla": "Bangla",
    "showing_results": "Showing {{count}} of {{total}} products",
    "no_results": "No products found",
    "load_more": "Load More",
    "sort_by": "Sort By",
    "filter": "Filter",
    "clear_all": "Clear All",
    "apply": "Apply",
    "remove": "Remove",
    "quantity": "Quantity",
    "subtotal": "Subtotal",
    "total": "Total",
    "delivery_charge": "Delivery Charge",
    "free_delivery": "Free Delivery"
  }
}
```

```json
// src/locales/bn/common.json
{
  "app_name": "স্মার্ট ডিস্ট্রিবিউশন",
  "nav": {
    "home": "হোম",
    "products": "সকল পণ্য",
    "categories": "ক্যাটাগরি",
    "deals": "হট ডিলস",
    "new_arrivals": "নতুন পণ্য",
    "account": "অ্যাকাউন্ট",
    "orders": "অর্ডার",
    "wishlist": "উইশলিস্ট",
    "cart": "কার্ট",
    "track_order": "অর্ডার ট্র্যাক",
    "help": "সাহায্য ও সহায়তা",
    "search_placeholder": "পণ্য খুঁজুন..."
  },
  "footer": {
    "company_desc": "বাংলাদেশে আপনার বিশ্বস্ত অনলাইন গ্রোসারি এবং ডিস্ট্রিবিউশন প্ল্যাটফর্ম।",
    "quick_links": "দ্রুত লিংক",
    "customer_service": "গ্রাহক সেবা",
    "legal": "আইনি",
    "follow_us": "ফলো করুন",
    "newsletter": "নিউজলেটারে সাবস্ক্রাইব করুন",
    "newsletter_placeholder": "আপনার ইমেইল লিখুন",
    "subscribe": "সাবস্ক্রাইব",
    "copyright": "সর্বস্বত্ব সংরক্ষিত।",
    "about": "আমাদের সম্পর্কে",
    "shop": "শপ",
    "special_offers": "বিশেষ অফার",
    "help_center": "হেল্প সেন্টার",
    "returns": "রিটার্ন ও রিফান্ড",
    "shipping": "শিপিং তথ্য",
    "contact": "যোগাযোগ",
    "privacy": "গোপনীয়তা নীতি",
    "terms": "সেবার শর্তাবলী"
  },
  "common": {
    "add_to_cart": "কার্টে যোগ করুন",
    "buy_now": "এখনই কিনুন",
    "out_of_stock": "স্টকে নেই",
    "in_stock": "স্টকে আছে",
    "low_stock": "স্টক কম",
    "view_all": "সব দেখুন",
    "continue_shopping": "শপিং চালিয়ে যান",
    "proceed_checkout": "চেকআউটে যান",
    "language": "ভাষা",
    "english": "ইংরেজি",
    "bangla": "বাংলা",
    "showing_results": "{{total}} পণ্যের মধ্যে {{count}} দেখানো হচ্ছে",
    "no_results": "কোনো পণ্য পাওয়া যায়নি",
    "load_more": "আরো দেখুন",
    "sort_by": "সাজানো",
    "filter": "ফিল্টার",
    "clear_all": "সব মুছুন",
    "apply": "প্রয়োগ করুন",
    "remove": "সরান",
    "quantity": "পরিমাণ",
    "subtotal": "সাবটোটাল",
    "total": "মোট",
    "delivery_charge": "ডেলিভারি চার্জ",
    "free_delivery": "ফ্রি ডেলিভারি"
  }
}
```

**Task 4.2.2** - Create root layout with Inter + Noto Sans Bengali fonts

```typescript
// src/app/layout.tsx
import type { Metadata } from 'next';
import { Inter, Noto_Sans_Bengali } from 'next/font/google';
import './globals.css';
import { MainLayout } from '@/components/layout';
import { Providers } from '@/components/providers/Providers';

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-inter',
});

const notoSansBengali = Noto_Sans_Bengali({
  subsets: ['bengali'],
  display: 'swap',
  variable: '--font-noto-sans-bengali',
  weight: ['400', '500', '600', '700'],
});

export const metadata: Metadata = {
  title: {
    default: 'Smart Distribution - Online FMCG Shopping in Bangladesh',
    template: '%s | Smart Distribution',
  },
  description:
    'Shop Baby Care, Household, Food, Oral Care and more. Fast delivery across Bangladesh. Best prices on 190+ quality FMCG products.',
  metadataBase: new URL('https://smartdistribution.com.bd'),
  openGraph: {
    type: 'website',
    locale: 'en_BD',
    siteName: 'Smart Distribution',
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${notoSansBengali.variable}`}>
      <body className={`${inter.className} antialiased bg-gray-50 text-gray-900`}>
        <Providers>
          <MainLayout>{children}</MainLayout>
        </Providers>
      </body>
    </html>
  );
}
```

**Task 4.2.3** - Create Providers wrapper (React Query + i18n)

```typescript
// src/components/providers/Providers.tsx
'use client';

import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { useState } from 'react';
import { I18nextProvider } from 'react-i18next';
import i18n from '@/lib/i18n';

export function Providers({ children }: { children: React.ReactNode }) {
  const [queryClient] = useState(
    () =>
      new QueryClient({
        defaultOptions: {
          queries: {
            staleTime: 5 * 60 * 1000,
            gcTime: 30 * 60 * 1000,
            retry: 2,
            refetchOnWindowFocus: false,
          },
        },
      })
  );

  return (
    <QueryClientProvider client={queryClient}>
      <I18nextProvider i18n={i18n}>{children}</I18nextProvider>
    </QueryClientProvider>
  );
}
```

**Task 4.2.4** - Create LanguageToggle component

```typescript
// src/components/common/LanguageToggle.tsx
'use client';

import { useTranslation } from 'react-i18next';
import { Button } from '@/components/ui/button';

export default function LanguageToggle() {
  const { i18n } = useTranslation();
  const currentLang = i18n.language;

  const toggleLanguage = () => {
    const newLang = currentLang === 'en' ? 'bn' : 'en';
    i18n.changeLanguage(newLang);
    document.documentElement.lang = newLang;
    if (newLang === 'bn') {
      document.body.classList.add('font-bangla');
    } else {
      document.body.classList.remove('font-bangla');
    }
    localStorage.setItem('preferred-language', newLang);
  };

  return (
    <Button
      variant="ghost"
      size="sm"
      onClick={toggleLanguage}
      className="min-w-[44px] min-h-[44px] text-sm font-medium"
      aria-label={`Switch to ${currentLang === 'en' ? 'Bangla' : 'English'}`}
    >
      {currentLang === 'en' ? 'বাং' : 'EN'}
    </Button>
  );
}
```

**Task 4.2.5** - Create responsive Header with sticky scroll and mobile hamburger

```typescript
// src/components/layout/Header.tsx
'use client';

import Link from 'next/link';
import { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { Sheet, SheetContent, SheetTrigger } from '@/components/ui/sheet';
import { Button } from '@/components/ui/button';
import SearchBar from '@/components/search/SearchBar';
import CartIcon from '@/components/cart/CartIcon';
import LanguageToggle from '@/components/common/LanguageToggle';

export default function Header() {
  const { t } = useTranslation();
  const [isScrolled, setIsScrolled] = useState(false);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => setIsScrolled(window.scrollY > 0);
    window.addEventListener('scroll', handleScroll, { passive: true });
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const navItems = [
    { label: t('nav.products'), href: '/products' },
    { label: t('nav.categories'), href: '/categories' },
    { label: t('nav.deals'), href: '/deals' },
    { label: t('nav.new_arrivals'), href: '/new-arrivals' },
  ];

  const mobileMenuItems = [
    { label: t('nav.home'), href: '/' },
    ...navItems,
    { label: t('nav.account'), href: '/account' },
    { label: t('nav.orders'), href: '/orders' },
    { label: t('nav.wishlist'), href: '/wishlist' },
    { label: t('nav.track_order'), href: '/track-order' },
    { label: t('nav.help'), href: '/help' },
  ];

  return (
    <header
      className={`sticky top-0 z-40 bg-white transition-shadow duration-200 ${
        isScrolled ? 'shadow-md' : 'shadow-sm'
      }`}
    >
      {/* Top Bar - contact info + language toggle */}
      <div className="bg-primary-600 text-white">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-1.5">
          <div className="flex items-center justify-between text-xs sm:text-sm">
            <div className="flex items-center gap-4">
              <a href="tel:+8801700000000" className="hover:underline">
                01700-000000
              </a>
              <a
                href="mailto:info@smartdistribution.com"
                className="hidden sm:inline hover:underline"
              >
                info@smartdistribution.com
              </a>
            </div>
            <div className="flex items-center gap-3">
              <Link href="/track-order" className="hidden md:inline hover:underline">
                {t('nav.track_order')}
              </Link>
              <LanguageToggle />
            </div>
          </div>
        </div>
      </div>

      {/* Main Header - logo, search, actions */}
      <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-3">
        <div className="flex items-center justify-between gap-4">
          <Link href="/" className="flex items-center gap-2 shrink-0">
            <div className="w-10 h-10 bg-primary-600 rounded-lg flex items-center justify-center text-white font-bold text-xl">
              SD
            </div>
            <span className="hidden sm:block font-bold text-lg text-gray-900">
              {t('app_name')}
            </span>
          </Link>

          {/* Search Bar - Desktop */}
          <div className="hidden md:block flex-1 max-w-2xl">
            <SearchBar />
          </div>

          {/* Right Actions */}
          <div className="flex items-center gap-2">
            <Link
              href="/account"
              className="hidden md:flex items-center min-w-[44px] min-h-[44px] justify-center text-gray-700 hover:text-primary-600"
              aria-label={t('nav.account')}
            >
              {/* User icon SVG */}
              <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
                  d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
              </svg>
            </Link>

            <CartIcon />

            {/* Mobile Menu - Shadcn Sheet slide-out drawer */}
            <Sheet open={isMobileMenuOpen} onOpenChange={setIsMobileMenuOpen}>
              <SheetTrigger asChild>
                <Button variant="ghost" size="icon" className="md:hidden min-w-[44px] min-h-[44px]">
                  <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
                      d="M4 6h16M4 12h16M4 18h16" />
                  </svg>
                </Button>
              </SheetTrigger>
              <SheetContent side="left" className="w-80 p-0">
                <div className="p-4 border-b">
                  <h2 className="text-lg font-semibold">{t('app_name')}</h2>
                </div>
                <nav className="p-4">
                  <ul className="space-y-1">
                    {mobileMenuItems.map((item) => (
                      <li key={item.href}>
                        <Link
                          href={item.href}
                          onClick={() => setIsMobileMenuOpen(false)}
                          className="block px-4 py-3 min-h-[44px] flex items-center text-gray-700 hover:bg-primary-50 hover:text-primary-600 rounded-lg font-medium"
                        >
                          {item.label}
                        </Link>
                      </li>
                    ))}
                  </ul>
                </nav>
                <div className="p-4 border-t mt-auto">
                  <p className="text-sm text-gray-500">01700-000000</p>
                  <p className="text-sm text-gray-500">info@smartdistribution.com</p>
                </div>
              </SheetContent>
            </Sheet>
          </div>
        </div>

        {/* Search Bar - Mobile (full-width below header) */}
        <div className="md:hidden mt-3">
          <SearchBar />
        </div>
      </div>

      {/* Desktop Navigation Bar */}
      <nav className="hidden md:block bg-gray-50 border-t border-gray-200">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <ul className="flex items-center gap-6 py-2.5">
            {navItems.map((item) => (
              <li key={item.href}>
                <Link
                  href={item.href}
                  className="text-gray-700 hover:text-primary-600 font-medium text-sm min-h-[44px] flex items-center"
                >
                  {item.label}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </nav>
    </header>
  );
}
```

**Task 4.2.6** - Create Breadcrumb navigation component

```typescript
// src/components/common/Breadcrumb.tsx
'use client';

import Link from 'next/link';
import { useTranslation } from 'react-i18next';

interface BreadcrumbItem {
  label: string;
  href?: string;
}

interface BreadcrumbProps {
  items: BreadcrumbItem[];
}

export default function Breadcrumb({ items }: BreadcrumbProps) {
  const { t } = useTranslation();

  return (
    <nav aria-label="Breadcrumb" className="py-3">
      <ol className="flex items-center gap-2 text-sm text-gray-500 flex-wrap">
        <li>
          <Link href="/" className="hover:text-primary-600 min-h-[44px] flex items-center">
            {t('nav.home')}
          </Link>
        </li>
        {items.map((item, index) => (
          <li key={index} className="flex items-center gap-2">
            <svg className="w-4 h-4 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
            </svg>
            {item.href ? (
              <Link href={item.href} className="hover:text-primary-600 min-h-[44px] flex items-center">
                {item.label}
              </Link>
            ) : (
              <span className="text-gray-900 font-medium">{item.label}</span>
            )}
          </li>
        ))}
      </ol>
    </nav>
  );
}
```

**Task 4.2.7** - Create Footer with company info, links, newsletter, payment icons

```typescript
// src/components/layout/Footer.tsx
'use client';

import Link from 'next/link';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';

export default function Footer() {
  const { t } = useTranslation();
  const [email, setEmail] = useState('');
  const currentYear = new Date().getFullYear();

  const handleNewsletterSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    // TODO: API call to subscribe email
    setEmail('');
  };

  return (
    <footer className="bg-gray-900 text-gray-300">
      {/* Newsletter Bar */}
      <div className="bg-primary-700">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div>
              <h3 className="text-white font-bold text-lg">{t('footer.newsletter')}</h3>
              <p className="text-primary-200 text-sm">Get exclusive deals and updates</p>
            </div>
            <form onSubmit={handleNewsletterSubmit} className="flex gap-2 w-full md:w-auto">
              <Input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder={t('footer.newsletter_placeholder')}
                required
                className="bg-white/10 border-white/20 text-white placeholder:text-white/60 min-w-[250px]"
              />
              <Button type="submit" variant="secondary" className="min-h-[44px]">
                {t('footer.subscribe')}
              </Button>
            </form>
          </div>
        </div>
      </div>

      {/* Main Footer Grid */}
      <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {/* Company Info */}
          <div>
            <h3 className="text-white font-bold text-lg mb-4">{t('app_name')}</h3>
            <p className="text-sm mb-4">{t('footer.company_desc')}</p>
            <div className="space-y-2 text-sm">
              <p>Dhaka, Bangladesh</p>
              <p>01700-000000</p>
              <p>info@smartdistribution.com</p>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h3 className="text-white font-semibold mb-4">{t('footer.quick_links')}</h3>
            <ul className="space-y-2 text-sm">
              <li><Link href="/about" className="hover:text-white">{t('footer.about')}</Link></li>
              <li><Link href="/products" className="hover:text-white">{t('footer.shop')}</Link></li>
              <li><Link href="/categories" className="hover:text-white">{t('nav.categories')}</Link></li>
              <li><Link href="/deals" className="hover:text-white">{t('footer.special_offers')}</Link></li>
            </ul>
          </div>

          {/* Customer Service */}
          <div>
            <h3 className="text-white font-semibold mb-4">{t('footer.customer_service')}</h3>
            <ul className="space-y-2 text-sm">
              <li><Link href="/help" className="hover:text-white">{t('footer.help_center')}</Link></li>
              <li><Link href="/track-order" className="hover:text-white">{t('nav.track_order')}</Link></li>
              <li><Link href="/returns" className="hover:text-white">{t('footer.returns')}</Link></li>
              <li><Link href="/shipping" className="hover:text-white">{t('footer.shipping')}</Link></li>
              <li><Link href="/contact" className="hover:text-white">{t('footer.contact')}</Link></li>
            </ul>
          </div>

          {/* Legal + Social */}
          <div>
            <h3 className="text-white font-semibold mb-4">{t('footer.legal')}</h3>
            <ul className="space-y-2 text-sm">
              <li><Link href="/privacy" className="hover:text-white">{t('footer.privacy')}</Link></li>
              <li><Link href="/terms" className="hover:text-white">{t('footer.terms')}</Link></li>
            </ul>
            <div className="mt-6">
              <h4 className="text-white font-semibold mb-3">{t('footer.follow_us')}</h4>
              <div className="flex gap-3">
                <a href="https://facebook.com" target="_blank" rel="noopener noreferrer"
                  className="w-10 h-10 bg-gray-700 rounded-full flex items-center justify-center hover:bg-primary-600 transition-colors"
                  aria-label="Facebook">F</a>
                <a href="https://wa.me/8801700000000" target="_blank" rel="noopener noreferrer"
                  className="w-10 h-10 bg-gray-700 rounded-full flex items-center justify-center hover:bg-green-600 transition-colors"
                  aria-label="WhatsApp">W</a>
                <a href="https://instagram.com" target="_blank" rel="noopener noreferrer"
                  className="w-10 h-10 bg-gray-700 rounded-full flex items-center justify-center hover:bg-pink-600 transition-colors"
                  aria-label="Instagram">I</a>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Bottom Bar - copyright + payment method icons */}
      <div className="border-t border-gray-800">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4 text-sm">
            <p>&copy; {currentYear} {t('app_name')}. {t('footer.copyright')}</p>
            <div className="flex items-center gap-4">
              <span>Payment:</span>
              <div className="flex gap-2">
                <span className="px-2 py-1 bg-gray-800 rounded text-xs">bKash</span>
                <span className="px-2 py-1 bg-gray-800 rounded text-xs">Nagad</span>
                <span className="px-2 py-1 bg-gray-800 rounded text-xs">Card</span>
                <span className="px-2 py-1 bg-gray-800 rounded text-xs">COD</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
}
```

**Task 4.2.8** - Create CartIcon component with badge count

```typescript
// src/components/cart/CartIcon.tsx
'use client';

import Link from 'next/link';
import { useCartStore } from '@/store/cartStore';

export default function CartIcon() {
  const totalItems = useCartStore((state) => state.totalItems);

  return (
    <Link
      href="/cart"
      className="relative min-w-[44px] min-h-[44px] flex items-center justify-center text-gray-700 hover:text-primary-600"
      aria-label={`Cart with ${totalItems} items`}
    >
      <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
          d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
      </svg>
      {totalItems > 0 && (
        <span className="absolute -top-1 -right-1 w-5 h-5 bg-error-500 text-white text-xs flex items-center justify-center rounded-full font-medium">
          {totalItems > 99 ? '99+' : totalItems}
        </span>
      )}
    </Link>
  );
}
```

**Task 4.2.9** - Create MainLayout wrapper and barrel exports

```typescript
// src/components/layout/MainLayout.tsx
import Header from './Header';
import Footer from './Footer';

export default function MainLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex flex-col min-h-screen">
      <Header />
      <main className="flex-1">{children}</main>
      <Footer />
    </div>
  );
}
```

```typescript
// src/components/layout/index.ts
export { default as Header } from './Header';
export { default as Footer } from './Footer';
export { default as MainLayout } from './MainLayout';
```

**Task 4.2.10** - Create global CSS with Bangla font support and tap target defaults

```css
/* src/app/globals.css */
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  html { @apply scroll-smooth; }
  body { @apply bg-gray-50 text-gray-900 antialiased; }
  body.font-bangla {
    font-family: var(--font-noto-sans-bengali), var(--font-inter), sans-serif;
  }

  /* Touch-friendly minimum tap targets (WCAG 2.5.8) */
  a, button, [role="button"], input, select, textarea {
    min-height: 44px;
    min-width: 44px;
  }
  /* Exception for inline text links */
  p a, li a, span a { min-height: auto; min-width: auto; }
}

@layer components {
  .container-custom { @apply container mx-auto px-4 sm:px-6 lg:px-8; }
}

@layer utilities {
  .text-balance { text-wrap: balance; }
  .scrollbar-hide { -ms-overflow-style: none; scrollbar-width: none; }
  .scrollbar-hide::-webkit-scrollbar { display: none; }
}
```

**Technologies Used:**

- Next.js 14.1.0 App Router, React 18.2.0
- next-i18next 14.0+, i18next, react-i18next
- Shadcn/ui Sheet, Button, Input components
- Noto Sans Bengali (Google Fonts, swap display)
- next-seo 6.5+ for default meta tags

**Dependencies:** Milestone 4.1 completed

**Time Estimate:** 4 hours

**Success Criteria:**

- Header is sticky on scroll with shadow transition
- Mobile hamburger opens Shadcn Sheet sidebar with all nav items at 44x44px tap targets
- Language toggle switches between EN and BN for all translatable text
- Footer displays 4-column grid: company info, quick links, customer service, legal + social
- Payment method icons (bKash, Nagad, Card, COD) visible in footer bottom bar
- Breadcrumb generates from passed items array
- Noto Sans Bengali font loads and renders correctly when BN locale is active

**Validation Steps:**

```bash
npm run dev
# 1. Open http://localhost:3000
# 2. Scroll down - verify header becomes sticky with shadow
# 3. Click BN toggle - verify all nav/footer text switches to Bangla
# 4. Resize to 375px width - verify hamburger menu appears, desktop nav hides
# 5. Open mobile menu - verify all links present, each 44px minimum tap height
# 6. Inspect footer - verify 4 columns on desktop, stacked on mobile
# 7. Check payment icons row in footer bottom bar
npm run type-check  # Zero errors
npm run lint        # Zero errors
```

**Troubleshooting Tips:**

1. **Bangla text not rendering:** Verify `Noto_Sans_Bengali` import in `layout.tsx` and that `--font-noto-sans-bengali` CSS variable is set. Check Network tab for font file download.
2. **Language toggle does nothing:** Check `i18n.ts` initialization. Ensure `enCommon` and `bnCommon` JSON imports resolve correctly. Check browser console for i18next errors.
3. **Mobile menu not opening:** Ensure Shadcn Sheet component is installed (`npx shadcn-ui add sheet`). Verify `SheetContent` is imported from `@/components/ui/sheet`.
4. **Sticky header flickers on scroll:** Add `will-change: transform` to header CSS. Ensure scroll listener uses `{ passive: true }`.
5. **Tap targets too small on mobile:** Inspect with Chrome DevTools Accessibility audit. Add `min-h-[44px] min-w-[44px]` classes to all interactive elements.

---

### Milestone 4.3: Homepage Development

**Objective:** Build the homepage with a Swiper.js hero banner slider (auto-play, pagination dots, navigation arrows), featured categories grid (6 categories from BRD: Baby Care, Adult Care, Household, Food, Oral Care, Medical), bestsellers carousel, promotional banner grid (2x2 layout), customer testimonials section, newsletter signup form (React Hook Form + Zod), "Shop by Brand" section, and mobile-optimized single-column layout at 375px.

**Tasks:**

**Task 4.3.1** - Create Hero banner with Swiper.js image slider

```typescript
// src/components/home/HeroBanner.tsx
'use client';

import Link from 'next/link';
import Image from 'next/image';
import { Swiper, SwiperSlide } from 'swiper/react';
import { Autoplay, Pagination, Navigation, EffectFade } from 'swiper/modules';
import { useTranslation } from 'react-i18next';
import { Button } from '@/components/ui/button';
import 'swiper/css';
import 'swiper/css/pagination';
import 'swiper/css/navigation';
import 'swiper/css/effect-fade';

const slides = [
  {
    id: 1,
    title_en: 'Fresh Groceries Delivered to Your Doorstep',
    title_bn: 'তাজা মুদি আপনার দরজায় পৌঁছে দেওয়া হবে',
    subtitle_en: 'Shop from 190+ quality products. Fast delivery across Bangladesh.',
    subtitle_bn: '১৯০+ মানসম্পন্ন পণ্য থেকে কেনাকাটা করুন। বাংলাদেশ জুড়ে দ্রুত ডেলিভারি।',
    cta: '/products',
    image: '/images/hero-slide-1.jpg',
    bgColor: 'from-primary-600 to-primary-800',
  },
  {
    id: 2,
    title_en: 'Special Offers on Bulk Orders',
    title_bn: 'পাইকারি অর্ডারে বিশেষ অফার',
    subtitle_en: 'Save up to 30% on orders above 5,000 BDT.',
    subtitle_bn: '৫,০০০ টাকার উপরে অর্ডারে ৩০% পর্যন্ত সাশ্রয় করুন।',
    cta: '/deals',
    image: '/images/hero-slide-2.jpg',
    bgColor: 'from-secondary-600 to-secondary-800',
  },
  {
    id: 3,
    title_en: 'Premium Baby Care & Household Products',
    title_bn: 'প্রিমিয়াম বেবি কেয়ার ও হাউসহোল্ড পণ্য',
    subtitle_en: 'Trusted brands for your family. Safe and certified.',
    subtitle_bn: 'আপনার পরিবারের জন্য বিশ্বস্ত ব্র্যান্ড। নিরাপদ ও প্রত্যয়িত।',
    cta: '/categories/baby-care',
    image: '/images/hero-slide-3.jpg',
    bgColor: 'from-accent-600 to-accent-800',
  },
];

export default function HeroBanner() {
  const { i18n } = useTranslation();
  const lang = i18n.language;

  return (
    <section className="relative">
      <Swiper
        modules={[Autoplay, Pagination, Navigation, EffectFade]}
        autoplay={{ delay: 5000, disableOnInteraction: false }}
        pagination={{ clickable: true }}
        navigation={true}
        effect="fade"
        loop={true}
        className="hero-swiper"
      >
        {slides.map((slide) => (
          <SwiperSlide key={slide.id}>
            <div className={`relative bg-gradient-to-r ${slide.bgColor} min-h-[300px] md:min-h-[450px]`}>
              <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-12 md:py-20">
                <div className="max-w-lg text-white">
                  <h1 className="text-2xl md:text-4xl lg:text-5xl font-bold mb-4 leading-tight">
                    {lang === 'bn' ? slide.title_bn : slide.title_en}
                  </h1>
                  <p className="text-base md:text-lg mb-6 text-white/90">
                    {lang === 'bn' ? slide.subtitle_bn : slide.subtitle_en}
                  </p>
                  <Link href={slide.cta}>
                    <Button size="lg" className="bg-white text-primary-700 hover:bg-gray-100 min-h-[44px] px-8 font-semibold">
                      {lang === 'bn' ? 'এখনই কিনুন' : 'Shop Now'}
                    </Button>
                  </Link>
                </div>
              </div>
            </div>
          </SwiperSlide>
        ))}
      </Swiper>
    </section>
  );
}
```

**Task 4.3.2** - Create Featured Categories grid (6 categories from BRD)

```typescript
// src/components/home/FeaturedCategories.tsx
'use client';

import Link from 'next/link';
import Image from 'next/image';
import { useTranslation } from 'react-i18next';

const categories = [
  { id: 1, name: 'Baby Care', name_bn: 'বেবি কেয়ার', slug: 'baby-care', icon: '/images/cat-baby.png', color: 'bg-pink-50 border-pink-200' },
  { id: 2, name: 'Adult Care', name_bn: 'অ্যাডাল্ট কেয়ার', slug: 'adult-care', icon: '/images/cat-adult.png', color: 'bg-blue-50 border-blue-200' },
  { id: 3, name: 'Household', name_bn: 'হাউসহোল্ড', slug: 'household', icon: '/images/cat-household.png', color: 'bg-green-50 border-green-200' },
  { id: 4, name: 'Food', name_bn: 'খাদ্য', slug: 'food', icon: '/images/cat-food.png', color: 'bg-amber-50 border-amber-200' },
  { id: 5, name: 'Oral Care', name_bn: 'ওরাল কেয়ার', slug: 'oral-care', icon: '/images/cat-oral.png', color: 'bg-cyan-50 border-cyan-200' },
  { id: 6, name: 'Medical', name_bn: 'মেডিকেল', slug: 'medical', icon: '/images/cat-medical.png', color: 'bg-red-50 border-red-200' },
];

export default function FeaturedCategories() {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;

  return (
    <section className="container mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-xl md:text-2xl font-bold text-gray-900">
          {lang === 'bn' ? 'ক্যাটাগরি অনুযায়ী কেনাকাটা করুন' : 'Shop by Category'}
        </h2>
        <Link href="/categories" className="text-primary-600 hover:text-primary-700 text-sm font-medium">
          {t('common.view_all')}
        </Link>
      </div>
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-4">
        {categories.map((cat) => (
          <Link
            key={cat.id}
            href={`/category/${cat.slug}`}
            className={`${cat.color} border rounded-xl p-4 text-center hover:shadow-md transition-shadow group`}
          >
            <div className="w-16 h-16 mx-auto mb-3 relative">
              <Image
                src={cat.icon}
                alt={cat.name}
                fill
                sizes="64px"
                className="object-contain group-hover:scale-110 transition-transform"
              />
            </div>
            <h3 className="font-semibold text-sm text-gray-900">
              {lang === 'bn' ? cat.name_bn : cat.name}
            </h3>
          </Link>
        ))}
      </div>
    </section>
  );
}
```

**Task 4.3.3** - Create Bestsellers carousel

```typescript
// src/components/home/BestsellersCarousel.tsx
'use client';

import { Swiper, SwiperSlide } from 'swiper/react';
import { Navigation, FreeMode } from 'swiper/modules';
import { useTranslation } from 'react-i18next';
import Link from 'next/link';
import ProductCard from '@/components/products/ProductCard';
import { Product } from '@/types';
import 'swiper/css';
import 'swiper/css/navigation';
import 'swiper/css/free-mode';

interface BestsellersCarouselProps {
  products: Product[];
}

export default function BestsellersCarousel({ products }: BestsellersCarouselProps) {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;

  return (
    <section className="container mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-xl md:text-2xl font-bold text-gray-900">
          {lang === 'bn' ? 'সেরা বিক্রিত পণ্য' : 'Best Sellers'}
        </h2>
        <Link href="/products?sort=popularity" className="text-primary-600 hover:text-primary-700 text-sm font-medium">
          {t('common.view_all')}
        </Link>
      </div>
      <Swiper
        modules={[Navigation, FreeMode]}
        navigation={true}
        freeMode={true}
        spaceBetween={16}
        slidesPerView={2}
        breakpoints={{
          640: { slidesPerView: 3 },
          768: { slidesPerView: 3 },
          1024: { slidesPerView: 4 },
          1440: { slidesPerView: 5 },
        }}
      >
        {products.map((product) => (
          <SwiperSlide key={product.id}>
            <ProductCard product={product} />
          </SwiperSlide>
        ))}
      </Swiper>
    </section>
  );
}
```

**Task 4.3.4** - Create Promotional Banners grid (2x2)

```typescript
// src/components/home/PromoBanners.tsx
'use client';

import Link from 'next/link';
import Image from 'next/image';
import { useTranslation } from 'react-i18next';

const banners = [
  { id: 1, title_en: 'Baby Care Essentials', title_bn: 'বেবি কেয়ার এসেনশিয়ালস', subtitle_en: 'Up to 25% Off', subtitle_bn: '২৫% পর্যন্ত ছাড়', href: '/category/baby-care', image: '/images/promo-baby.jpg', bg: 'bg-pink-100' },
  { id: 2, title_en: 'Household Deals', title_bn: 'হাউসহোল্ড ডিলস', subtitle_en: 'Buy 2 Get 1 Free', subtitle_bn: '২টি কিনলে ১টি ফ্রি', href: '/category/household', image: '/images/promo-household.jpg', bg: 'bg-green-100' },
  { id: 3, title_en: 'Oral Care Bundle', title_bn: 'ওরাল কেয়ার বান্ডেল', subtitle_en: 'Save BDT 150', subtitle_bn: '১৫০ টাকা সাশ্রয়', href: '/category/oral-care', image: '/images/promo-oral.jpg', bg: 'bg-cyan-100' },
  { id: 4, title_en: 'Food & Snacks', title_bn: 'খাবার ও স্ন্যাকস', subtitle_en: 'New Arrivals', subtitle_bn: 'নতুন পণ্য', href: '/category/food', image: '/images/promo-food.jpg', bg: 'bg-amber-100' },
];

export default function PromoBanners() {
  const { i18n } = useTranslation();
  const lang = i18n.language;

  return (
    <section className="container mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {banners.map((banner) => (
          <Link
            key={banner.id}
            href={banner.href}
            className={`${banner.bg} rounded-xl p-6 flex items-center gap-4 hover:shadow-md transition-shadow min-h-[140px]`}
          >
            <div className="flex-1">
              <h3 className="font-bold text-lg text-gray-900">
                {lang === 'bn' ? banner.title_bn : banner.title_en}
              </h3>
              <p className="text-primary-600 font-semibold mt-1">
                {lang === 'bn' ? banner.subtitle_bn : banner.subtitle_en}
              </p>
            </div>
            <div className="w-24 h-24 relative shrink-0">
              <Image src={banner.image} alt={banner.title_en} fill sizes="96px" className="object-contain" />
            </div>
          </Link>
        ))}
      </div>
    </section>
  );
}
```

**Task 4.3.5** - Create Customer Testimonials section

```typescript
// src/components/home/Testimonials.tsx
'use client';

import { useTranslation } from 'react-i18next';
import { Card } from '@/components/ui/card';

const testimonials = [
  {
    id: 1, name: 'Rahim Ahmed', name_bn: 'রহিম আহমেদ', location: 'Dhaka', location_bn: 'ঢাকা',
    text_en: 'Great product quality and fast delivery. I order regularly for my family.',
    text_bn: 'দুর্দান্ত পণ্যের মান এবং দ্রুত ডেলিভারি। আমি নিয়মিত পরিবারের জন্য অর্ডার করি।',
    rating: 5,
  },
  {
    id: 2, name: 'Fatema Begum', name_bn: 'ফাতেমা বেগম', location: 'Chittagong', location_bn: 'চট্টগ্রাম',
    text_en: 'The baby care products are genuine and reasonably priced. Highly recommended!',
    text_bn: 'বেবি কেয়ার পণ্যগুলো আসল এবং যুক্তিসঙ্গত দামে। অত্যন্ত সুপারিশ করি!',
    rating: 5,
  },
  {
    id: 3, name: 'Kamal Hossain', name_bn: 'কামাল হোসেন', location: 'Sylhet', location_bn: 'সিলেট',
    text_en: 'Easy to order via WhatsApp. Delivery was on time. Will order again.',
    text_bn: 'হোয়াটসঅ্যাপের মাধ্যমে অর্ডার করা সহজ। ডেলিভারি সময়মতো হয়েছে।',
    rating: 4,
  },
];

function StarRating({ rating }: { rating: number }) {
  return (
    <div className="flex gap-0.5">
      {Array.from({ length: 5 }).map((_, i) => (
        <svg key={i} className={`w-4 h-4 ${i < rating ? 'text-yellow-400' : 'text-gray-300'}`}
          fill="currentColor" viewBox="0 0 20 20">
          <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
        </svg>
      ))}
    </div>
  );
}

export default function Testimonials() {
  const { i18n } = useTranslation();
  const lang = i18n.language;

  return (
    <section className="bg-gray-100 py-12">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <h2 className="text-xl md:text-2xl font-bold text-gray-900 text-center mb-8">
          {lang === 'bn' ? 'আমাদের গ্রাহকরা কী বলছেন' : 'What Our Customers Say'}
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {testimonials.map((t) => (
            <Card key={t.id} className="p-6 bg-white">
              <StarRating rating={t.rating} />
              <p className="text-gray-600 mt-3 text-sm leading-relaxed">
                "{lang === 'bn' ? t.text_bn : t.text_en}"
              </p>
              <div className="mt-4 flex items-center gap-3">
                <div className="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center text-primary-700 font-semibold text-sm">
                  {t.name.charAt(0)}
                </div>
                <div>
                  <p className="font-semibold text-sm text-gray-900">{lang === 'bn' ? t.name_bn : t.name}</p>
                  <p className="text-xs text-gray-500">{lang === 'bn' ? t.location_bn : t.location}</p>
                </div>
              </div>
            </Card>
          ))}
        </div>
      </div>
    </section>
  );
}
```

**Task 4.3.6** - Create Newsletter signup form (React Hook Form + Zod)

```typescript
// src/components/home/NewsletterSignup.tsx
'use client';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { useTranslation } from 'react-i18next';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';

const newsletterSchema = z.object({
  email: z.string().email('Please enter a valid email address'),
});

type NewsletterForm = z.infer<typeof newsletterSchema>;

export default function NewsletterSignup() {
  const { i18n } = useTranslation();
  const lang = i18n.language;

  const { register, handleSubmit, reset, formState: { errors, isSubmitting } } = useForm<NewsletterForm>({
    resolver: zodResolver(newsletterSchema),
  });

  const onSubmit = async (data: NewsletterForm) => {
    // TODO: POST to /api/v1/newsletter/subscribe
    console.warn('Newsletter signup:', data.email);
    reset();
  };

  return (
    <section className="bg-primary-600 py-10">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 className="text-white text-xl md:text-2xl font-bold mb-2">
          {lang === 'bn' ? 'আমাদের নিউজলেটারে যোগ দিন' : 'Join Our Newsletter'}
        </h2>
        <p className="text-primary-100 mb-6 text-sm">
          {lang === 'bn' ? 'এক্সক্লুসিভ ডিল এবং নতুন পণ্যের আপডেট পান' : 'Get exclusive deals and new product updates'}
        </p>
        <form onSubmit={handleSubmit(onSubmit)} className="flex flex-col sm:flex-row gap-3 max-w-md mx-auto">
          <div className="flex-1">
            <Input
              {...register('email')}
              type="email"
              placeholder={lang === 'bn' ? 'আপনার ইমেইল লিখুন' : 'Enter your email'}
              className="bg-white/10 border-white/30 text-white placeholder:text-white/60 min-h-[44px]"
            />
            {errors.email && <p className="text-red-200 text-xs mt-1 text-left">{errors.email.message}</p>}
          </div>
          <Button type="submit" variant="secondary" disabled={isSubmitting} className="min-h-[44px] px-6">
            {lang === 'bn' ? 'সাবস্ক্রাইব' : 'Subscribe'}
          </Button>
        </form>
      </div>
    </section>
  );
}
```

**Task 4.3.7** - Create "Shop by Brand" section

```typescript
// src/components/home/ShopByBrand.tsx
'use client';

import Link from 'next/link';
import Image from 'next/image';
import { useTranslation } from 'react-i18next';

const brands = [
  { id: 1, name: 'Brand A', logo: '/images/brand-a.png', slug: 'brand-a' },
  { id: 2, name: 'Brand B', logo: '/images/brand-b.png', slug: 'brand-b' },
  { id: 3, name: 'Brand C', logo: '/images/brand-c.png', slug: 'brand-c' },
  { id: 4, name: 'Brand D', logo: '/images/brand-d.png', slug: 'brand-d' },
  { id: 5, name: 'Brand E', logo: '/images/brand-e.png', slug: 'brand-e' },
  { id: 6, name: 'Brand F', logo: '/images/brand-f.png', slug: 'brand-f' },
];

export default function ShopByBrand() {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;

  return (
    <section className="container mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-xl md:text-2xl font-bold text-gray-900">
          {lang === 'bn' ? 'ব্র্যান্ড অনুযায়ী কিনুন' : 'Shop by Brand'}
        </h2>
        <Link href="/brands" className="text-primary-600 hover:text-primary-700 text-sm font-medium">
          {t('common.view_all')}
        </Link>
      </div>
      <div className="grid grid-cols-3 sm:grid-cols-6 gap-4">
        {brands.map((brand) => (
          <Link
            key={brand.id}
            href={`/products?brand=${brand.slug}`}
            className="bg-white border rounded-lg p-4 flex items-center justify-center hover:shadow-md transition-shadow aspect-square"
          >
            <Image src={brand.logo} alt={brand.name} width={80} height={80} className="object-contain" />
          </Link>
        ))}
      </div>
    </section>
  );
}
```

**Task 4.3.8** - Create ProductCard component (shared across homepage and PLP)

```typescript
// src/components/products/ProductCard.tsx
'use client';

import Link from 'next/link';
import Image from 'next/image';
import { useTranslation } from 'react-i18next';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { Product } from '@/types';
import { formatCurrency } from '@/lib/utils/format';
import { useCartStore } from '@/store/cartStore';

interface ProductCardProps {
  product: Product;
}

export default function ProductCard({ product }: ProductCardProps) {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;
  const addItem = useCartStore((s) => s.addItem);

  const handleAddToCart = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    addItem({
      id: Date.now(),
      product_id: product.id,
      product_name: product.name,
      product_name_bn: product.name_bn,
      quantity: 1,
      price_unit: product.list_price,
      discount: product.discount_percentage,
      subtotal: product.list_price,
      image_url: product.image_url || '/images/placeholder.png',
      max_qty: product.qty_available,
    });
  };

  const hasDiscount = product.discount_percentage > 0;
  const originalPrice = hasDiscount
    ? product.list_price / (1 - product.discount_percentage / 100)
    : null;

  return (
    <Link href={`/product/${product.slug}`} className="group block">
      <div className="bg-white rounded-lg border hover:shadow-lg transition-shadow overflow-hidden">
        {/* Image */}
        <div className="relative aspect-square bg-gray-100">
          <Image
            src={product.image_url || '/images/placeholder.png'}
            alt={product.name}
            fill
            sizes="(max-width: 640px) 50vw, (max-width: 1024px) 33vw, 25vw"
            className="object-cover group-hover:scale-105 transition-transform duration-300"
          />
          {hasDiscount && (
            <Badge className="absolute top-2 left-2 bg-error-500 text-white text-xs">
              -{product.discount_percentage}%
            </Badge>
          )}
          {!product.in_stock && (
            <div className="absolute inset-0 bg-black/40 flex items-center justify-center">
              <span className="text-white font-semibold text-sm">{t('common.out_of_stock')}</span>
            </div>
          )}
        </div>

        {/* Info */}
        <div className="p-3">
          <h3 className="text-sm font-medium text-gray-900 line-clamp-2 mb-1 min-h-[2.5rem]">
            {lang === 'bn' ? product.name_bn : product.name}
          </h3>

          {/* Rating */}
          {product.rating_avg > 0 && (
            <div className="flex items-center gap-1 mb-2">
              <div className="flex">
                {Array.from({ length: 5 }).map((_, i) => (
                  <svg key={i} className={`w-3 h-3 ${i < Math.round(product.rating_avg) ? 'text-yellow-400' : 'text-gray-300'}`}
                    fill="currentColor" viewBox="0 0 20 20">
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                ))}
              </div>
              <span className="text-xs text-gray-500">({product.review_count})</span>
            </div>
          )}

          {/* Price */}
          <div className="flex items-center gap-2 mb-3">
            <span className="font-bold text-primary-600">{formatCurrency(product.list_price, lang)}</span>
            {originalPrice && (
              <span className="text-xs text-gray-400 line-through">{formatCurrency(originalPrice, lang)}</span>
            )}
          </div>

          {/* Add to Cart */}
          <Button
            onClick={handleAddToCart}
            disabled={!product.in_stock}
            className="w-full min-h-[36px] text-sm"
            size="sm"
          >
            {t('common.add_to_cart')}
          </Button>
        </div>
      </div>
    </Link>
  );
}
```

**Task 4.3.9** - Assemble the complete Homepage

```typescript
// src/app/page.tsx
import HeroBanner from '@/components/home/HeroBanner';
import FeaturedCategories from '@/components/home/FeaturedCategories';
import BestsellersCarousel from '@/components/home/BestsellersCarousel';
import PromoBanners from '@/components/home/PromoBanners';
import Testimonials from '@/components/home/Testimonials';
import ShopByBrand from '@/components/home/ShopByBrand';
import NewsletterSignup from '@/components/home/NewsletterSignup';
import { Product } from '@/types';

// Mock bestsellers data (replaced by React Query in Milestone 4.9)
const mockBestsellers: Product[] = [
  {
    id: 1, name: 'Premium Basmati Rice 1kg', name_bn: 'প্রিমিয়াম বাসমতি চাল ১কেজি',
    slug: 'premium-basmati-rice-1kg', description: '', description_bn: '',
    list_price: 250, standard_price: 200, currency: 'BDT', categ_id: 4,
    category_name: 'Food', category_name_bn: 'খাদ্য', image_url: null, images: [],
    is_published: true, rating_avg: 4.5, review_count: 25, is_featured: true,
    is_bestseller: true, discount_percentage: 10, qty_available: 100,
    in_stock: true, sku: 'RICE-BAS-1KG', weight: 1.0,
  },
  // ... additional mock products follow same structure
];

export default function HomePage() {
  return (
    <div>
      <HeroBanner />
      <FeaturedCategories />
      <PromoBanners />
      <BestsellersCarousel products={mockBestsellers} />
      <ShopByBrand />
      <Testimonials />
      <NewsletterSignup />
    </div>
  );
}
```

**Task 4.3.10** - Add Swiper CSS overrides for hero banner

```css
/* Append to src/app/globals.css */

/* Swiper hero overrides */
.hero-swiper .swiper-pagination-bullet {
  @apply bg-white/50 w-3 h-3;
}
.hero-swiper .swiper-pagination-bullet-active {
  @apply bg-white w-4;
  border-radius: 9999px;
}
.hero-swiper .swiper-button-prev,
.hero-swiper .swiper-button-next {
  @apply text-white/70 hover:text-white hidden md:flex;
}
.hero-swiper .swiper-button-prev::after,
.hero-swiper .swiper-button-next::after {
  font-size: 1.25rem;
}
```

**Technologies Used:**

- Swiper.js 11.0+ (Autoplay, Pagination, Navigation, EffectFade, FreeMode modules)
- Next.js Image component with AVIF/WebP, responsive sizes, lazy loading
- React Hook Form 7.50+ with Zod 3.22+ validation (newsletter form)
- react-i18next for bilingual content on all sections

**Dependencies:** Milestones 4.1 and 4.2 completed

**Time Estimate:** 5 hours

**Success Criteria:**

- Hero banner auto-plays through 3 slides with fade effect, loops continuously
- Categories grid shows 6 items in responsive 2/3/6 column layout
- Bestsellers carousel swipes horizontally with navigation arrows on desktop
- Promotional banners render in 2-column grid (1 column on mobile)
- Testimonials display star ratings and customer info in 3-column grid
- Newsletter form validates email with Zod, shows error on invalid input
- "Shop by Brand" shows 6 brand logos in responsive grid
- All text toggles between EN and BN correctly
- Mobile layout (375px) stacks all sections vertically in single column

**Validation Steps:**

```bash
npm run dev
# Visit http://localhost:3000
# 1. Hero slider auto-advances every 5 seconds with fade transition
# 2. Click navigation arrows on hero to manually change slide
# 3. Verify 6 category cards with correct color-coding
# 4. Scroll to bestsellers - verify horizontal carousel with swipe
# 5. Verify 4 promotional banners in 2x2 grid
# 6. Submit newsletter with invalid email - verify Zod error message
# 7. Submit newsletter with valid email - verify form resets
# 8. Toggle to BN - verify ALL homepage text switches to Bangla
# 9. Test at 375px viewport - verify single-column mobile layout
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **Swiper not rendering:** Verify `import 'swiper/css'` is present in the component. Ensure Swiper modules are passed to `modules` prop array.
2. **Images broken/missing:** Use placeholder images initially. Create `/public/images/placeholder.png`. Check Next.js Image `remotePatterns` in next.config.js.
3. **ProductCard click not navigating:** Ensure `Link` wraps the entire card. The `handleAddToCart` must call `e.preventDefault()` and `e.stopPropagation()`.
4. **Newsletter Zod validation not working:** Verify `@hookform/resolvers` is installed and `zodResolver` is imported correctly.
5. **Mobile layout breaks at 375px:** Check all grid classes use mobile-first approach (e.g., `grid-cols-1 sm:grid-cols-2 lg:grid-cols-4`).

---

### Milestone 4.4: Product Listing Page (PLP)

**Objective:** Build the product listing page at routes `/products` and `/category/[slug]` with a responsive product grid (2/3/4 columns), filter sidebar (category, price range in BDT, brand, availability, rating), sort dropdown, "Load More" button with loading skeleton, active filter chips, products count display, and server-side rendering for SEO. The ProductCard component built in 4.3 is reused here.

**Tasks:**

**Task 4.4.1** - Create the PLP page route with SSR metadata

```typescript
// src/app/products/page.tsx
import { Metadata } from 'next';
import ProductListingClient from '@/components/products/ProductListingClient';

export const metadata: Metadata = {
  title: 'All Products - Shop FMCG Online',
  description: 'Browse 190+ FMCG products: Baby Care, Adult Care, Household, Food, Oral Care, Medical. Best prices in Bangladesh with fast delivery.',
};

export default function ProductsPage() {
  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <ProductListingClient />
    </div>
  );
}
```

```typescript
// src/app/category/[slug]/page.tsx
import { Metadata } from 'next';
import ProductListingClient from '@/components/products/ProductListingClient';

interface CategoryPageProps {
  params: { slug: string };
}

export async function generateMetadata({ params }: CategoryPageProps): Promise<Metadata> {
  const categoryName = params.slug.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase());
  return {
    title: `${categoryName} - Smart Distribution`,
    description: `Shop ${categoryName} products online. Best prices and fast delivery across Bangladesh.`,
  };
}

export default function CategoryPage({ params }: CategoryPageProps) {
  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <ProductListingClient initialCategory={params.slug} />
    </div>
  );
}
```

**Task 4.4.2** - Create the ProductListingClient component (main PLP orchestrator)

```typescript
// src/components/products/ProductListingClient.tsx
'use client';

import { useState, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import Breadcrumb from '@/components/common/Breadcrumb';
import ProductGrid from '@/components/products/ProductGrid';
import FilterSidebar from '@/components/products/FilterSidebar';
import SortDropdown from '@/components/products/SortDropdown';
import ActiveFilters from '@/components/products/ActiveFilters';
import { Button } from '@/components/ui/button';
import { Sheet, SheetContent, SheetTrigger } from '@/components/ui/sheet';
import { ProductFilters } from '@/types';
import { ProductGridSkeleton } from '@/components/ui/product-card-skeleton';

interface ProductListingClientProps {
  initialCategory?: string;
}

export default function ProductListingClient({ initialCategory }: ProductListingClientProps) {
  const { t } = useTranslation();
  const [filters, setFilters] = useState<ProductFilters>({
    category: initialCategory,
    sort_by: 'popularity',
    page: 1,
    limit: 12,
  });
  const [isFilterOpen, setIsFilterOpen] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  // TODO: Replace with useProducts(filters) from TanStack Query in Milestone 4.9
  const totalProducts = 190;
  const displayedCount = Math.min((filters.page || 1) * (filters.limit || 12), totalProducts);
  const hasMore = displayedCount < totalProducts;

  const updateFilter = useCallback((key: keyof ProductFilters, value: unknown) => {
    setFilters((prev) => ({ ...prev, [key]: value, page: 1 }));
  }, []);

  const clearFilters = useCallback(() => {
    setFilters({ category: initialCategory, sort_by: 'popularity', page: 1, limit: 12 });
  }, [initialCategory]);

  const loadMore = useCallback(() => {
    setFilters((prev) => ({ ...prev, page: (prev.page || 1) + 1 }));
  }, []);

  const breadcrumbItems = initialCategory
    ? [{ label: 'Products', href: '/products' }, { label: initialCategory.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()) }]
    : [{ label: 'All Products' }];

  return (
    <div>
      <Breadcrumb items={breadcrumbItems} />

      {/* Top bar: count + sort + mobile filter trigger */}
      <div className="flex items-center justify-between mb-4 flex-wrap gap-3">
        <p className="text-sm text-gray-600">
          {t('common.showing_results', { count: displayedCount, total: totalProducts })}
        </p>
        <div className="flex items-center gap-3">
          {/* Mobile filter trigger */}
          <Sheet open={isFilterOpen} onOpenChange={setIsFilterOpen}>
            <SheetTrigger asChild>
              <Button variant="outline" size="sm" className="lg:hidden min-h-[44px]">
                {t('common.filter')}
              </Button>
            </SheetTrigger>
            <SheetContent side="left" className="w-80 p-0 overflow-y-auto">
              <div className="p-4">
                <FilterSidebar
                  filters={filters}
                  onFilterChange={updateFilter}
                  onClose={() => setIsFilterOpen(false)}
                />
              </div>
            </SheetContent>
          </Sheet>
          <SortDropdown
            value={filters.sort_by || 'popularity'}
            onChange={(val) => updateFilter('sort_by', val)}
          />
        </div>
      </div>

      {/* Active filter chips */}
      <ActiveFilters filters={filters} onRemove={updateFilter} onClearAll={clearFilters} />

      {/* Main layout: sidebar + grid */}
      <div className="flex gap-6">
        {/* Desktop filter sidebar */}
        <aside className="hidden lg:block w-64 shrink-0">
          <FilterSidebar filters={filters} onFilterChange={updateFilter} />
        </aside>

        {/* Product grid */}
        <div className="flex-1">
          {isLoading ? (
            <ProductGridSkeleton count={12} />
          ) : (
            <ProductGrid filters={filters} />
          )}

          {/* Load More button */}
          {hasMore && (
            <div className="text-center mt-8">
              <Button variant="outline" onClick={loadMore} className="min-h-[44px] px-8">
                {t('common.load_more')}
              </Button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
```

**Task 4.4.3** - Create ProductGrid component with responsive columns

```typescript
// src/components/products/ProductGrid.tsx
'use client';

import ProductCard from './ProductCard';
import { Product, ProductFilters } from '@/types';

interface ProductGridProps {
  filters: ProductFilters;
  products?: Product[];
}

// TODO: In Milestone 4.9, this will receive products from useProducts() hook
export default function ProductGrid({ filters, products = [] }: ProductGridProps) {
  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
      {products.map((product) => (
        <ProductCard key={product.id} product={product} />
      ))}
      {products.length === 0 && (
        <div className="col-span-full text-center py-16">
          <p className="text-gray-500 text-lg">No products found</p>
          <p className="text-gray-400 text-sm mt-1">Try adjusting your filters</p>
        </div>
      )}
    </div>
  );
}
```

**Task 4.4.4** - Create FilterSidebar component with category, price, brand, availability, rating

```typescript
// src/components/products/FilterSidebar.tsx
'use client';

import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Button } from '@/components/ui/button';
import { ProductFilters } from '@/types';

interface FilterSidebarProps {
  filters: ProductFilters;
  onFilterChange: (key: keyof ProductFilters, value: unknown) => void;
  onClose?: () => void;
}

const categories = [
  { slug: 'baby-care', name: 'Baby Care', name_bn: 'বেবি কেয়ার', count: 35 },
  { slug: 'adult-care', name: 'Adult Care', name_bn: 'অ্যাডাল্ট কেয়ার', count: 28 },
  { slug: 'household', name: 'Household', name_bn: 'হাউসহোল্ড', count: 42 },
  { slug: 'food', name: 'Food', name_bn: 'খাদ্য', count: 45 },
  { slug: 'oral-care', name: 'Oral Care', name_bn: 'ওরাল কেয়ার', count: 22 },
  { slug: 'medical', name: 'Medical', name_bn: 'মেডিকেল', count: 18 },
];

const priceRanges = [
  { label: 'Under ৳100', label_bn: '৳১০০ এর নিচে', min: 0, max: 100 },
  { label: '৳100 - ৳500', label_bn: '৳১০০ - ৳৫০০', min: 100, max: 500 },
  { label: '৳500 - ৳1000', label_bn: '৳৫০০ - ৳১০০০', min: 500, max: 1000 },
  { label: 'Above ৳1000', label_bn: '৳১০০০ এর উপরে', min: 1000, max: undefined },
];

export default function FilterSidebar({ filters, onFilterChange, onClose }: FilterSidebarProps) {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;

  return (
    <div className="space-y-6">
      {/* Header (mobile only) */}
      {onClose && (
        <div className="flex items-center justify-between pb-4 border-b lg:hidden">
          <h3 className="font-semibold text-lg">{t('common.filter')}</h3>
          <Button variant="ghost" size="sm" onClick={onClose} className="min-h-[44px]">
            Close
          </Button>
        </div>
      )}

      {/* Category Filter */}
      <div>
        <h4 className="font-semibold text-sm text-gray-900 mb-3">
          {lang === 'bn' ? 'ক্যাটাগরি' : 'Category'}
        </h4>
        <ul className="space-y-2">
          {categories.map((cat) => (
            <li key={cat.slug}>
              <button
                onClick={() => onFilterChange('category', filters.category === cat.slug ? undefined : cat.slug)}
                className={`w-full text-left text-sm py-1.5 px-2 rounded flex justify-between items-center min-h-[36px] ${
                  filters.category === cat.slug
                    ? 'bg-primary-50 text-primary-700 font-medium'
                    : 'text-gray-600 hover:bg-gray-50'
                }`}
              >
                <span>{lang === 'bn' ? cat.name_bn : cat.name}</span>
                <span className="text-xs text-gray-400">({cat.count})</span>
              </button>
            </li>
          ))}
        </ul>
      </div>

      {/* Price Range Filter */}
      <div>
        <h4 className="font-semibold text-sm text-gray-900 mb-3">
          {lang === 'bn' ? 'মূল্য পরিসীমা' : 'Price Range (BDT)'}
        </h4>
        <ul className="space-y-2">
          {priceRanges.map((range, idx) => (
            <li key={idx}>
              <button
                onClick={() => {
                  onFilterChange('min_price', range.min);
                  onFilterChange('max_price', range.max);
                }}
                className={`w-full text-left text-sm py-1.5 px-2 rounded min-h-[36px] ${
                  filters.min_price === range.min
                    ? 'bg-primary-50 text-primary-700 font-medium'
                    : 'text-gray-600 hover:bg-gray-50'
                }`}
              >
                {lang === 'bn' ? range.label_bn : range.label}
              </button>
            </li>
          ))}
        </ul>
      </div>

      {/* Availability Filter */}
      <div>
        <h4 className="font-semibold text-sm text-gray-900 mb-3">
          {lang === 'bn' ? 'প্রাপ্যতা' : 'Availability'}
        </h4>
        <label className="flex items-center gap-2 cursor-pointer min-h-[36px]">
          <input
            type="checkbox"
            checked={filters.in_stock || false}
            onChange={(e) => onFilterChange('in_stock', e.target.checked || undefined)}
            className="w-4 h-4 rounded border-gray-300 text-primary-600"
          />
          <span className="text-sm text-gray-600">
            {lang === 'bn' ? 'শুধুমাত্র স্টকে আছে' : 'In Stock Only'}
          </span>
        </label>
      </div>

      {/* Apply button (mobile) */}
      {onClose && (
        <Button onClick={onClose} className="w-full min-h-[44px]">
          {t('common.apply')}
        </Button>
      )}
    </div>
  );
}
```

**Task 4.4.5** - Create SortDropdown component

```typescript
// src/components/products/SortDropdown.tsx
'use client';

import { useTranslation } from 'react-i18next';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';

interface SortDropdownProps {
  value: string;
  onChange: (value: string) => void;
}

const sortOptions = [
  { value: 'popularity', label: 'Popularity', label_bn: 'জনপ্রিয়তা' },
  { value: 'newest', label: 'Newest', label_bn: 'নতুন' },
  { value: 'price_asc', label: 'Price: Low to High', label_bn: 'মূল্য: কম থেকে বেশি' },
  { value: 'price_desc', label: 'Price: High to Low', label_bn: 'মূল্য: বেশি থেকে কম' },
  { value: 'rating', label: 'Avg. Rating', label_bn: 'গড় রেটিং' },
];

export default function SortDropdown({ value, onChange }: SortDropdownProps) {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;

  return (
    <div className="flex items-center gap-2">
      <span className="text-sm text-gray-600 hidden sm:inline">{t('common.sort_by')}:</span>
      <Select value={value} onValueChange={onChange}>
        <SelectTrigger className="w-[180px] min-h-[44px]">
          <SelectValue />
        </SelectTrigger>
        <SelectContent>
          {sortOptions.map((opt) => (
            <SelectItem key={opt.value} value={opt.value}>
              {lang === 'bn' ? opt.label_bn : opt.label}
            </SelectItem>
          ))}
        </SelectContent>
      </Select>
    </div>
  );
}
```

**Task 4.4.6** - Create ActiveFilters chips component

```typescript
// src/components/products/ActiveFilters.tsx
'use client';

import { useTranslation } from 'react-i18next';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { ProductFilters } from '@/types';

interface ActiveFiltersProps {
  filters: ProductFilters;
  onRemove: (key: keyof ProductFilters, value: unknown) => void;
  onClearAll: () => void;
}

export default function ActiveFilters({ filters, onRemove, onClearAll }: ActiveFiltersProps) {
  const { t } = useTranslation();
  const activeChips: { label: string; key: keyof ProductFilters }[] = [];

  if (filters.category) {
    activeChips.push({
      label: filters.category.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()),
      key: 'category',
    });
  }
  if (filters.min_price !== undefined) {
    activeChips.push({
      label: `৳${filters.min_price}${filters.max_price ? ` - ৳${filters.max_price}` : '+'}`,
      key: 'min_price',
    });
  }
  if (filters.in_stock) {
    activeChips.push({ label: 'In Stock', key: 'in_stock' });
  }

  if (activeChips.length === 0) return null;

  return (
    <div className="flex items-center gap-2 flex-wrap mb-4">
      {activeChips.map((chip) => (
        <Badge key={chip.key} variant="secondary" className="gap-1 px-3 py-1.5 text-sm">
          {chip.label}
          <button
            onClick={() => onRemove(chip.key, undefined)}
            className="ml-1 text-gray-500 hover:text-gray-700"
            aria-label={`Remove ${chip.label} filter`}
          >
            x
          </button>
        </Badge>
      ))}
      <Button variant="ghost" size="sm" onClick={onClearAll} className="text-xs text-gray-500">
        {t('common.clear_all')}
      </Button>
    </div>
  );
}
```

**Task 4.4.7** - Create loading.tsx skeleton for PLP route

```typescript
// src/app/products/loading.tsx
import { ProductGridSkeleton } from '@/components/ui/product-card-skeleton';
import { Skeleton } from '@/components/ui/skeleton';

export default function ProductsLoading() {
  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <Skeleton className="h-6 w-48 mb-4" />
      <div className="flex items-center justify-between mb-4">
        <Skeleton className="h-4 w-40" />
        <Skeleton className="h-10 w-44" />
      </div>
      <div className="flex gap-6">
        <aside className="hidden lg:block w-64 shrink-0">
          <div className="space-y-4">
            {Array.from({ length: 6 }).map((_, i) => (
              <Skeleton key={i} className="h-8 w-full" />
            ))}
          </div>
        </aside>
        <div className="flex-1">
          <ProductGridSkeleton count={12} />
        </div>
      </div>
    </div>
  );
}
```

**Task 4.4.8** - Create error.tsx boundary for PLP route

```typescript
// src/app/products/error.tsx
'use client';

import { Button } from '@/components/ui/button';

export default function ProductsError({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  return (
    <div className="container mx-auto px-4 py-16 text-center">
      <h2 className="text-xl font-bold text-gray-900 mb-2">Something went wrong</h2>
      <p className="text-gray-600 mb-6">{error.message || 'Failed to load products. Please try again.'}</p>
      <Button onClick={reset} className="min-h-[44px]">Try Again</Button>
    </div>
  );
}
```

**Technologies Used:**

- Next.js 14 App Router (dynamic routes, generateMetadata, loading.tsx, error.tsx)
- Shadcn/ui Select, Sheet, Badge, Button, Skeleton components
- react-i18next for bilingual filter labels and sort options
- TypeScript strict interfaces for ProductFilters

**Dependencies:** Milestones 4.1, 4.2, 4.3 completed (ProductCard from 4.3 is reused)

**Time Estimate:** 5 hours

**Success Criteria:**

- `/products` route renders with responsive grid: 2 cols (mobile), 3 cols (tablet), 4 cols (desktop)
- `/category/[slug]` route renders filtered by category with correct breadcrumb
- Filter sidebar opens as Sheet drawer on mobile, visible as fixed sidebar on desktop (lg+)
- Sort dropdown changes product ordering with 5 options
- Active filter chips display with "x" remove button and "Clear All" action
- "Showing 12 of 190 products" count updates correctly
- "Load More" button appends next page of products
- Loading skeleton shows during data fetch
- Error boundary catches and displays retry UI

**Validation Steps:**

```bash
npm run dev
# 1. Visit http://localhost:3000/products - verify grid renders
# 2. Visit http://localhost:3000/category/baby-care - verify category filter applied
# 3. Resize to 375px - verify 2-column grid, filter button shows
# 4. Click "Filter" on mobile - verify Sheet opens with all filter options
# 5. Select a category filter - verify chip appears, products update
# 6. Click "x" on chip - verify filter removed
# 7. Click "Clear All" - verify all filters reset
# 8. Change sort to "Price: Low to High" - verify ordering
# 9. Click "Load More" - verify more products appear
# 10. Resize to 768px - verify 3-column grid
# 11. Resize to 1024px - verify 4-column grid + visible sidebar
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **Dynamic route `[slug]` returns 404:** Ensure folder structure is exactly `src/app/category/[slug]/page.tsx`. Restart dev server after creating new route files.
2. **Filters not updating products:** In the mock stage, filters update state only. Real filtering happens in Milestone 4.9 with TanStack Query. Verify `setFilters` is being called correctly.
3. **Sheet drawer overlaps header:** Add `z-50` to SheetContent. Ensure Sheet has `side="left"` prop.
4. **Select dropdown not rendering options:** Verify Shadcn Select component is installed (`npx shadcn-ui add select`). Import all sub-components: SelectContent, SelectItem, SelectTrigger, SelectValue.
5. **Loading skeleton flashes briefly:** This is expected with mock data. With real API calls, the skeleton will show for the duration of the network request.

---

### Milestone 4.5: Product Detail Page (PDP)

**Objective:** Build the product detail page at route `/product/[slug]` with an image gallery with zoom capability, complete product info (name EN/BN, price in BDT, discount percentage, SKU, stock status), quantity selector, "Add to Cart" button (full-width on mobile), variant selector, tabbed content (Description, Specifications, Reviews), related products carousel, social sharing (Facebook, WhatsApp, copy link), JSON-LD Product structured data for SEO, and breadcrumb navigation.

**Tasks:**

**Task 4.5.1** - Create the PDP page route with SSR metadata and JSON-LD

```typescript
// src/app/product/[slug]/page.tsx
import { Metadata } from 'next';
import ProductDetailClient from '@/components/products/ProductDetailClient';

interface ProductPageProps {
  params: { slug: string };
}

export async function generateMetadata({ params }: ProductPageProps): Promise<Metadata> {
  // TODO: Fetch product data from API for dynamic metadata
  const productName = params.slug.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase());
  return {
    title: `${productName} - Buy Online`,
    description: `Buy ${productName} online at Smart Distribution. Best price in Bangladesh with fast delivery.`,
    openGraph: {
      title: `${productName} - Smart Distribution`,
      type: 'website',
    },
  };
}

export default function ProductPage({ params }: ProductPageProps) {
  return <ProductDetailClient slug={params.slug} />;
}
```

**Task 4.5.2** - Create JSON-LD structured data component for Product

```typescript
// src/components/products/ProductJsonLd.tsx
import { Product } from '@/types';

interface ProductJsonLdProps {
  product: Product;
}

export default function ProductJsonLd({ product }: ProductJsonLdProps) {
  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    name: product.name,
    description: product.description,
    image: product.image_url || undefined,
    sku: product.sku,
    offers: {
      '@type': 'Offer',
      url: `https://smartdistribution.com.bd/product/${product.slug}`,
      priceCurrency: 'BDT',
      price: product.list_price,
      availability: product.in_stock
        ? 'https://schema.org/InStock'
        : 'https://schema.org/OutOfStock',
      seller: {
        '@type': 'Organization',
        name: 'Smart Distribution',
      },
    },
    aggregateRating: product.review_count > 0
      ? {
          '@type': 'AggregateRating',
          ratingValue: product.rating_avg,
          reviewCount: product.review_count,
        }
      : undefined,
  };

  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
    />
  );
}
```

**Task 4.5.3** - Create Image Gallery with zoom (react-zoom-pan-pinch)

```typescript
// src/components/products/ImageGallery.tsx
'use client';

import { useState } from 'react';
import Image from 'next/image';
import { TransformWrapper, TransformComponent } from 'react-zoom-pan-pinch';

interface ImageGalleryProps {
  images: string[];
  productName: string;
}

export default function ImageGallery({ images, productName }: ImageGalleryProps) {
  const allImages = images.length > 0 ? images : ['/images/placeholder.png'];
  const [selectedIndex, setSelectedIndex] = useState(0);

  return (
    <div className="space-y-3">
      {/* Main Image with Zoom */}
      <div className="relative aspect-square bg-gray-100 rounded-lg overflow-hidden border">
        <TransformWrapper
          initialScale={1}
          minScale={1}
          maxScale={3}
          doubleClick={{ mode: 'toggle' }}
        >
          <TransformComponent
            wrapperStyle={{ width: '100%', height: '100%' }}
            contentStyle={{ width: '100%', height: '100%' }}
          >
            <Image
              src={allImages[selectedIndex]}
              alt={`${productName} - Image ${selectedIndex + 1}`}
              fill
              sizes="(max-width: 768px) 100vw, 50vw"
              className="object-contain"
              priority
            />
          </TransformComponent>
        </TransformWrapper>
        <p className="absolute bottom-2 right-2 text-xs text-gray-400 bg-white/80 px-2 py-1 rounded">
          Pinch or double-tap to zoom
        </p>
      </div>

      {/* Thumbnail Strip */}
      {allImages.length > 1 && (
        <div className="flex gap-2 overflow-x-auto scrollbar-hide">
          {allImages.map((img, idx) => (
            <button
              key={idx}
              onClick={() => setSelectedIndex(idx)}
              className={`relative w-16 h-16 shrink-0 rounded-md overflow-hidden border-2 ${
                idx === selectedIndex ? 'border-primary-600' : 'border-gray-200'
              }`}
            >
              <Image src={img} alt={`Thumbnail ${idx + 1}`} fill sizes="64px" className="object-cover" />
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
```

**Task 4.5.4** - Create QuantitySelector component

```typescript
// src/components/products/QuantitySelector.tsx
'use client';

import { Button } from '@/components/ui/button';

interface QuantitySelectorProps {
  value: number;
  onChange: (value: number) => void;
  min?: number;
  max: number;
}

export default function QuantitySelector({ value, onChange, min = 1, max }: QuantitySelectorProps) {
  return (
    <div className="flex items-center border rounded-lg">
      <Button
        variant="ghost"
        size="sm"
        onClick={() => onChange(Math.max(min, value - 1))}
        disabled={value <= min}
        className="min-w-[44px] min-h-[44px] text-lg font-bold"
        aria-label="Decrease quantity"
      >
        -
      </Button>
      <span className="w-12 text-center font-semibold text-sm tabular-nums">{value}</span>
      <Button
        variant="ghost"
        size="sm"
        onClick={() => onChange(Math.min(max, value + 1))}
        disabled={value >= max}
        className="min-w-[44px] min-h-[44px] text-lg font-bold"
        aria-label="Increase quantity"
      >
        +
      </Button>
    </div>
  );
}
```

**Task 4.5.5** - Create Social Sharing component (Facebook, WhatsApp, copy link)

```typescript
// src/components/products/SocialShare.tsx
'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';

interface SocialShareProps {
  url: string;
  title: string;
}

export default function SocialShare({ url, title }: SocialShareProps) {
  const [copied, setCopied] = useState(false);
  const fullUrl = `https://smartdistribution.com.bd${url}`;

  const shareOnFacebook = () => {
    window.open(`https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(fullUrl)}`, '_blank');
  };

  const shareOnWhatsApp = () => {
    window.open(`https://wa.me/?text=${encodeURIComponent(`${title} - ${fullUrl}`)}`, '_blank');
  };

  const copyLink = async () => {
    await navigator.clipboard.writeText(fullUrl);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="flex items-center gap-2">
      <span className="text-sm text-gray-500">Share:</span>
      <Button variant="outline" size="sm" onClick={shareOnFacebook} className="min-w-[44px] min-h-[44px]" aria-label="Share on Facebook">
        FB
      </Button>
      <Button variant="outline" size="sm" onClick={shareOnWhatsApp} className="min-w-[44px] min-h-[44px] text-green-600" aria-label="Share on WhatsApp">
        WA
      </Button>
      <Button variant="outline" size="sm" onClick={copyLink} className="min-w-[44px] min-h-[44px]" aria-label="Copy link">
        {copied ? 'Copied!' : 'Link'}
      </Button>
    </div>
  );
}
```

**Task 4.5.6** - Create Product Tabs component (Description, Specifications, Reviews)

```typescript
// src/components/products/ProductTabs.tsx
'use client';

import { useTranslation } from 'react-i18next';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Product } from '@/types';

interface ProductTabsProps {
  product: Product;
}

export default function ProductTabs({ product }: ProductTabsProps) {
  const { i18n } = useTranslation();
  const lang = i18n.language;

  return (
    <Tabs defaultValue="description" className="mt-8">
      <TabsList className="w-full justify-start border-b rounded-none bg-transparent h-auto p-0">
        <TabsTrigger value="description" className="min-h-[44px] rounded-none border-b-2 border-transparent data-[state=active]:border-primary-600">
          {lang === 'bn' ? 'বিবরণ' : 'Description'}
        </TabsTrigger>
        <TabsTrigger value="specifications" className="min-h-[44px] rounded-none border-b-2 border-transparent data-[state=active]:border-primary-600">
          {lang === 'bn' ? 'স্পেসিফিকেশন' : 'Specifications'}
        </TabsTrigger>
        <TabsTrigger value="reviews" className="min-h-[44px] rounded-none border-b-2 border-transparent data-[state=active]:border-primary-600">
          {lang === 'bn' ? 'রিভিউ' : 'Reviews'} ({product.review_count})
        </TabsTrigger>
      </TabsList>

      <TabsContent value="description" className="py-6">
        <div className="prose prose-sm max-w-none text-gray-600">
          {lang === 'bn' ? product.description_bn : product.description}
        </div>
      </TabsContent>

      <TabsContent value="specifications" className="py-6">
        {product.specifications ? (
          <table className="w-full text-sm">
            <tbody>
              {Object.entries(product.specifications).map(([key, value]) => (
                <tr key={key} className="border-b">
                  <td className="py-2 pr-4 font-medium text-gray-900 w-1/3">{key}</td>
                  <td className="py-2 text-gray-600">{value}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <p className="text-gray-500">No specifications available.</p>
        )}
      </TabsContent>

      <TabsContent value="reviews" className="py-6">
        {product.review_count > 0 ? (
          <div>
            <div className="flex items-center gap-4 mb-6">
              <span className="text-3xl font-bold text-gray-900">{product.rating_avg.toFixed(1)}</span>
              <div>
                <div className="flex gap-0.5">
                  {Array.from({ length: 5 }).map((_, i) => (
                    <svg key={i} className={`w-5 h-5 ${i < Math.round(product.rating_avg) ? 'text-yellow-400' : 'text-gray-300'}`}
                      fill="currentColor" viewBox="0 0 20 20">
                      <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                    </svg>
                  ))}
                </div>
                <p className="text-sm text-gray-500">{product.review_count} reviews</p>
              </div>
            </div>
            <p className="text-gray-500 text-sm">Individual reviews will be loaded from API.</p>
          </div>
        ) : (
          <p className="text-gray-500">No reviews yet. Be the first to review!</p>
        )}
      </TabsContent>
    </Tabs>
  );
}
```

**Task 4.5.7** - Create the main ProductDetailClient component

```typescript
// src/components/products/ProductDetailClient.tsx
'use client';

import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import Breadcrumb from '@/components/common/Breadcrumb';
import ImageGallery from '@/components/products/ImageGallery';
import QuantitySelector from '@/components/products/QuantitySelector';
import ProductTabs from '@/components/products/ProductTabs';
import SocialShare from '@/components/products/SocialShare';
import ProductJsonLd from '@/components/products/ProductJsonLd';
import BestsellersCarousel from '@/components/home/BestsellersCarousel';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { Product } from '@/types';
import { formatCurrency } from '@/lib/utils/format';
import { useCartStore } from '@/store/cartStore';

interface ProductDetailClientProps {
  slug: string;
}

// TODO: Replace with useProduct(slug) from TanStack Query in Milestone 4.9
const mockProduct: Product = {
  id: 1, name: 'Premium Basmati Rice 1kg', name_bn: 'প্রিমিয়াম বাসমতি চাল ১কেজি',
  slug: 'premium-basmati-rice-1kg',
  description: 'High-quality aged basmati rice with long grains and aromatic flavor. Perfect for biryani, pulao, and everyday meals.',
  description_bn: 'লম্বা দানা এবং সুগন্ধি স্বাদের উচ্চমানের পুরানো বাসমতি চাল। বিরিয়ানি, পোলাও এবং প্রতিদিনের খাবারের জন্য উপযুক্ত।',
  list_price: 250, standard_price: 200, currency: 'BDT', categ_id: 4,
  category_name: 'Food', category_name_bn: 'খাদ্য', image_url: '/images/placeholder.png',
  images: ['/images/placeholder.png'], is_published: true, rating_avg: 4.5,
  review_count: 25, is_featured: true, is_bestseller: true, discount_percentage: 10,
  qty_available: 100, in_stock: true, sku: 'RICE-BAS-1KG', weight: 1.0,
  specifications: { 'Weight': '1 kg', 'Type': 'Basmati', 'Origin': 'Premium Grade', 'Shelf Life': '12 months' },
};

export default function ProductDetailClient({ slug }: ProductDetailClientProps) {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;
  const [quantity, setQuantity] = useState(1);
  const addItem = useCartStore((s) => s.addItem);

  const product = mockProduct; // Will be replaced by useProduct(slug)
  const hasDiscount = product.discount_percentage > 0;
  const originalPrice = hasDiscount
    ? product.list_price / (1 - product.discount_percentage / 100)
    : null;

  const stockStatus = !product.in_stock
    ? { label: t('common.out_of_stock'), color: 'bg-error-100 text-error-700' }
    : product.qty_available <= 5
    ? { label: `${t('common.low_stock')}: ${product.qty_available} left`, color: 'bg-warning-50 text-warning-700' }
    : { label: t('common.in_stock'), color: 'bg-success-50 text-success-700' };

  const handleAddToCart = () => {
    addItem({
      id: Date.now(),
      product_id: product.id,
      product_name: product.name,
      product_name_bn: product.name_bn,
      quantity,
      price_unit: product.list_price,
      discount: product.discount_percentage,
      subtotal: product.list_price * quantity,
      image_url: product.image_url || '/images/placeholder.png',
      max_qty: product.qty_available,
    });
  };

  const breadcrumbItems = [
    { label: lang === 'bn' ? 'সকল পণ্য' : 'Products', href: '/products' },
    { label: lang === 'bn' ? (product.category_name_bn || '') : (product.category_name || ''), href: `/category/${product.category_name?.toLowerCase().replace(/\s+/g, '-')}` },
    { label: lang === 'bn' ? product.name_bn : product.name },
  ];

  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <ProductJsonLd product={product} />
      <Breadcrumb items={breadcrumbItems} />

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mt-4">
        {/* Left: Image Gallery */}
        <ImageGallery images={product.images} productName={product.name} />

        {/* Right: Product Info */}
        <div className="space-y-4">
          <h1 className="text-xl md:text-2xl font-bold text-gray-900">
            {lang === 'bn' ? product.name_bn : product.name}
          </h1>

          {/* Rating */}
          {product.review_count > 0 && (
            <div className="flex items-center gap-2">
              <div className="flex gap-0.5">
                {Array.from({ length: 5 }).map((_, i) => (
                  <svg key={i} className={`w-4 h-4 ${i < Math.round(product.rating_avg) ? 'text-yellow-400' : 'text-gray-300'}`}
                    fill="currentColor" viewBox="0 0 20 20">
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                ))}
              </div>
              <span className="text-sm text-gray-500">({product.review_count} reviews)</span>
            </div>
          )}

          {/* Price */}
          <div className="flex items-center gap-3">
            <span className="text-2xl font-bold text-primary-600">
              {formatCurrency(product.list_price, lang)}
            </span>
            {originalPrice && (
              <span className="text-lg text-gray-400 line-through">
                {formatCurrency(originalPrice, lang)}
              </span>
            )}
            {hasDiscount && (
              <Badge className="bg-error-500 text-white">-{product.discount_percentage}%</Badge>
            )}
          </div>

          {/* Stock Status + SKU */}
          <div className="flex items-center gap-4">
            <Badge variant="outline" className={stockStatus.color}>{stockStatus.label}</Badge>
            <span className="text-sm text-gray-400">SKU: {product.sku}</span>
          </div>

          {/* Quantity + Add to Cart */}
          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-3 pt-4 border-t">
            <QuantitySelector value={quantity} onChange={setQuantity} max={product.qty_available} />
            <Button
              onClick={handleAddToCart}
              disabled={!product.in_stock}
              className="flex-1 min-h-[48px] text-base font-semibold"
              size="lg"
            >
              {t('common.add_to_cart')} - {formatCurrency(product.list_price * quantity, lang)}
            </Button>
          </div>

          {/* Social Sharing */}
          <div className="pt-4">
            <SocialShare url={`/product/${product.slug}`} title={product.name} />
          </div>
        </div>
      </div>

      {/* Tabs: Description, Specifications, Reviews */}
      <ProductTabs product={product} />

      {/* Related Products */}
      <section className="mt-12">
        <h2 className="text-xl font-bold text-gray-900 mb-4">
          {lang === 'bn' ? 'সম্পর্কিত পণ্য' : 'Related Products'}
        </h2>
        <BestsellersCarousel products={[]} />
      </section>
    </div>
  );
}
```

**Task 4.5.8** - Create loading and error boundaries for PDP

```typescript
// src/app/product/[slug]/loading.tsx
import { Skeleton } from '@/components/ui/skeleton';

export default function ProductLoading() {
  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <Skeleton className="h-5 w-64 mb-6" />
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <Skeleton className="aspect-square rounded-lg" />
        <div className="space-y-4">
          <Skeleton className="h-8 w-3/4" />
          <Skeleton className="h-4 w-32" />
          <Skeleton className="h-8 w-40" />
          <Skeleton className="h-6 w-24" />
          <div className="flex gap-3 pt-4">
            <Skeleton className="h-12 w-32" />
            <Skeleton className="h-12 flex-1" />
          </div>
        </div>
      </div>
    </div>
  );
}
```

```typescript
// src/app/product/[slug]/error.tsx
'use client';

import { Button } from '@/components/ui/button';
import Link from 'next/link';

export default function ProductError({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  return (
    <div className="container mx-auto px-4 py-16 text-center">
      <h2 className="text-xl font-bold text-gray-900 mb-2">Product Not Found</h2>
      <p className="text-gray-600 mb-6">{error.message || 'The product you are looking for could not be found.'}</p>
      <div className="flex gap-3 justify-center">
        <Button onClick={reset} variant="outline" className="min-h-[44px]">Try Again</Button>
        <Link href="/products">
          <Button className="min-h-[44px]">Browse Products</Button>
        </Link>
      </div>
    </div>
  );
}
```

**Technologies Used:**

- Next.js 14 App Router (dynamic `[slug]` route, generateMetadata, JSON-LD)
- react-zoom-pan-pinch 3.x for image zoom (pinch/double-tap on mobile)
- Shadcn/ui Tabs, Badge, Button components
- Web Share API fallback (Facebook, WhatsApp deep links, clipboard API)
- Schema.org Product structured data via JSON-LD script tag

**Dependencies:** Milestones 4.1-4.4 completed

**Time Estimate:** 5 hours

**Success Criteria:**

- `/product/[slug]` route renders product detail with all sections
- Image gallery displays thumbnails, main image supports pinch-to-zoom on mobile
- Price shows in BDT (e.g., "৳250.00") with discount badge and crossed-out original price
- Stock status badge shows "In Stock" (green), "Low Stock: 5 left" (amber), or "Out of Stock" (red)
- Quantity selector +/- buttons respect min=1 and max=available stock
- "Add to Cart" button is full-width on mobile, shows price total
- Tabs switch between Description, Specifications, Reviews without page reload
- Social share buttons open Facebook/WhatsApp in new window, copy link shows "Copied!" feedback
- JSON-LD Product schema visible in page source (validate at schema.org validator)
- Breadcrumb: Home > Products > Category > Product Name

**Validation Steps:**

```bash
npm run dev
# 1. Visit http://localhost:3000/product/premium-basmati-rice-1kg
# 2. Verify product name, price (৳250.00), discount badge (-10%)
# 3. Double-tap/pinch image on mobile - verify zoom works
# 4. Click thumbnail to switch main image
# 5. Click +/- quantity buttons - verify min 1, max 100
# 6. Click "Add to Cart" - verify item added (check cart icon badge)
# 7. Click Description/Specifications/Reviews tabs
# 8. Click WhatsApp share - verify opens wa.me link in new tab
# 9. Click "Link" share - verify "Copied!" text appears
# 10. View page source - search for "application/ld+json" to verify JSON-LD
# 11. Toggle to BN - verify product name, description, breadcrumb switch
# 12. Resize to 375px - verify Add to Cart button is full-width
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **Image zoom not working on mobile:** Ensure `react-zoom-pan-pinch` is installed. The `TransformWrapper` needs `doubleClick={{ mode: 'toggle' }}` for double-tap zoom. Check that the wrapper div has explicit width/height.
2. **JSON-LD not appearing in page source:** The `dangerouslySetInnerHTML` must use `JSON.stringify(jsonLd)`. Verify the script tag renders in the HTML head or body. Use Google Rich Results Test tool to validate.
3. **Tabs not switching content:** Ensure Shadcn Tabs component is installed (`npx shadcn-ui add tabs`). The `TabsContent` `value` must match the `TabsTrigger` `value` exactly.
4. **WhatsApp share not opening:** The URL format must be `https://wa.me/?text=ENCODED_TEXT`. Test on a device with WhatsApp installed.
5. **Breadcrumb category link broken:** Verify the category slug generation matches the `/category/[slug]` route pattern. Use `.toLowerCase().replace(/\s+/g, '-')` for consistent slugs.

---

### Milestone 4.6: Shopping Cart Page

**Objective:** Build the shopping cart page at route `/cart` with a cart items list (thumbnail, bilingual product name, unit price, quantity selector with debounced updates, line total, remove button), real-time subtotal/delivery/total calculation, delivery charge preview, empty cart state, coupon/promo code input field, "Proceed to Checkout" CTA, cart persistence via Zustand + localStorage, and a mini cart dropdown in the header with badge count.

**Tasks:**

**Task 4.6.1** - Create the Cart page route

```typescript
// src/app/cart/page.tsx
import { Metadata } from 'next';
import CartPageClient from '@/components/cart/CartPageClient';

export const metadata: Metadata = {
  title: 'Shopping Cart',
  description: 'Review your cart items and proceed to checkout.',
};

export default function CartPage() {
  return <CartPageClient />;
}
```

**Task 4.6.2** - Create CartPageClient component

```typescript
// src/components/cart/CartPageClient.tsx
'use client';

import { useTranslation } from 'react-i18next';
import Link from 'next/link';
import Breadcrumb from '@/components/common/Breadcrumb';
import CartItemRow from '@/components/cart/CartItemRow';
import CartSummary from '@/components/cart/CartSummary';
import CouponInput from '@/components/cart/CouponInput';
import { Button } from '@/components/ui/button';
import { useCartStore } from '@/store/cartStore';

export default function CartPageClient() {
  const { t, i18n } = useTranslation();
  const lang = i18n.language;
  const { items, clearCart } = useCartStore();

  if (items.length === 0) {
    return (
      <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-16 text-center">
        <div className="max-w-md mx-auto">
          <svg className="w-24 h-24 mx-auto text-gray-300 mb-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1}
              d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
          </svg>
          <h2 className="text-xl font-bold text-gray-900 mb-2">
            {lang === 'bn' ? 'আপনার কার্ট খালি' : 'Your Cart is Empty'}
          </h2>
          <p className="text-gray-500 mb-6">
            {lang === 'bn' ? 'আপনার পছন্দের পণ্য কার্টে যোগ করুন' : 'Add your favorite products to get started'}
          </p>
          <Link href="/products">
            <Button className="min-h-[44px] px-8">{t('common.continue_shopping')}</Button>
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <Breadcrumb items={[{ label: lang === 'bn' ? 'কার্ট' : 'Shopping Cart' }]} />

      <div className="flex items-center justify-between mb-6">
        <h1 className="text-xl md:text-2xl font-bold text-gray-900">
          {lang === 'bn' ? 'শপিং কার্ট' : 'Shopping Cart'} ({items.length})
        </h1>
        <Button variant="ghost" size="sm" onClick={clearCart} className="text-error-600 hover:text-error-700 text-sm">
          {lang === 'bn' ? 'সব সরান' : 'Clear Cart'}
        </Button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Cart Items */}
        <div className="lg:col-span-2 space-y-4">
          {items.map((item) => (
            <CartItemRow key={item.id} item={item} />
          ))}
        </div>

        {/* Cart Summary Sidebar */}
        <div className="lg:col-span-1">
          <div className="bg-white rounded-lg border p-6 sticky top-24 space-y-4">
            <CouponInput />
            <CartSummary />
            <Link href="/checkout" className="block">
              <Button className="w-full min-h-[48px] text-base font-semibold" size="lg">
                {t('common.proceed_checkout')}
              </Button>
            </Link>
            <Link href="/products" className="block text-center">
              <Button variant="ghost" className="w-full text-sm text-gray-500">
                {t('common.continue_shopping')}
              </Button>
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}
```

**Task 4.6.3** - Create CartItemRow component with debounced quantity update

```typescript
// src/components/cart/CartItemRow.tsx
'use client';

import { useCallback } from 'react';
import Image from 'next/image';
import Link from 'next/link';
import { useTranslation } from 'react-i18next';
import QuantitySelector from '@/components/products/QuantitySelector';
import { Button } from '@/components/ui/button';
import { CartItem } from '@/types';
import { formatCurrency } from '@/lib/utils/format';
import { useCartStore } from '@/store/cartStore';
import { useDebouncedCallback } from '@/hooks/useDebounce';

interface CartItemRowProps {
  item: CartItem;
}

export default function CartItemRow({ item }: CartItemRowProps) {
  const { i18n } = useTranslation();
  const lang = i18n.language;
  const { updateQuantity, removeItem } = useCartStore();

  // Debounce quantity updates by 300ms for API sync
  const debouncedUpdate = useDebouncedCallback((qty: number) => {
    updateQuantity(item.id, qty);
  }, 300);

  const handleQuantityChange = useCallback(
    (qty: number) => {
      debouncedUpdate(qty);
    },
    [debouncedUpdate]
  );

  return (
    <div className="bg-white rounded-lg border p-4 flex gap-4">
      {/* Thumbnail */}
      <Link href={`/product/${item.product_id}`} className="shrink-0">
        <div className="relative w-20 h-20 sm:w-24 sm:h-24 rounded-md overflow-hidden bg-gray-100">
          <Image
            src={item.image_url || '/images/placeholder.png'}
            alt={item.product_name}
            fill
            sizes="96px"
            className="object-cover"
          />
        </div>
      </Link>

      {/* Item Details */}
      <div className="flex-1 min-w-0">
        <Link href={`/product/${item.product_id}`}>
          <h3 className="font-medium text-sm text-gray-900 line-clamp-2">
            {lang === 'bn' ? item.product_name_bn : item.product_name}
          </h3>
        </Link>
        <p className="text-sm text-primary-600 font-semibold mt-1">
          {formatCurrency(item.price_unit, lang)}
        </p>

        <div className="flex items-center justify-between mt-3 flex-wrap gap-2">
          <QuantitySelector
            value={item.quantity}
            onChange={handleQuantityChange}
            max={item.max_qty}
          />
          <div className="flex items-center gap-3">
            <span className="font-bold text-gray-900">
              {formatCurrency(item.subtotal, lang)}
            </span>
            <Button
              variant="ghost"
              size="sm"
              onClick={() => removeItem(item.id)}
              className="text-error-500 hover:text-error-700 min-w-[44px] min-h-[44px]"
              aria-label="Remove item"
            >
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
                  d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
```

**Task 4.6.4** - Create useDebounce hook

```typescript
// src/hooks/useDebounce.ts
import { useRef, useCallback, useEffect } from 'react';

export function useDebouncedCallback<T extends (...args: unknown[]) => void>(
  callback: T,
  delay: number
): T {
  const timeoutRef = useRef<NodeJS.Timeout | null>(null);

  useEffect(() => {
    return () => {
      if (timeoutRef.current) clearTimeout(timeoutRef.current);
    };
  }, []);

  return useCallback(
    (...args: Parameters<T>) => {
      if (timeoutRef.current) clearTimeout(timeoutRef.current);
      timeoutRef.current = setTimeout(() => callback(...args), delay);
    },
    [callback, delay]
  ) as T;
}

export function useDebounce<T>(value: T, delay: number): T {
  const [debouncedValue, setDebouncedValue] = useState<T>(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
}
```

**Task 4.6.5** - Create CartSummary component with real-time totals

```typescript
// src/components/cart/CartSummary.tsx
'use client';

import { useTranslation } from 'react-i18next';
import { Separator } from '@/components/ui/separator';
import { useCartStore } from '@/store/cartStore';
import { formatCurrency } from '@/lib/utils/format';

export default function CartSummary() {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;
  const { items, couponDiscount } = useCartStore();

  const subtotal = items.reduce((sum, item) => sum + item.subtotal, 0);
  const deliveryCharge = subtotal >= 1000 ? 0 : 60; // Free delivery above ৳1000
  const discount = couponDiscount || 0;
  const total = subtotal - discount + deliveryCharge;

  return (
    <div className="space-y-3">
      <h3 className="font-semibold text-gray-900">
        {lang === 'bn' ? 'অর্ডার সারাংশ' : 'Order Summary'}
      </h3>
      <div className="space-y-2 text-sm">
        <div className="flex justify-between">
          <span className="text-gray-600">{t('common.subtotal')}</span>
          <span className="font-medium">{formatCurrency(subtotal, lang)}</span>
        </div>
        {discount > 0 && (
          <div className="flex justify-between text-success-600">
            <span>{lang === 'bn' ? 'কুপন ছাড়' : 'Coupon Discount'}</span>
            <span>-{formatCurrency(discount, lang)}</span>
          </div>
        )}
        <div className="flex justify-between">
          <span className="text-gray-600">{t('common.delivery_charge')}</span>
          <span className={deliveryCharge === 0 ? 'text-success-600 font-medium' : 'font-medium'}>
            {deliveryCharge === 0 ? t('common.free_delivery') : formatCurrency(deliveryCharge, lang)}
          </span>
        </div>
        {deliveryCharge > 0 && subtotal < 1000 && (
          <p className="text-xs text-gray-400">
            {lang === 'bn'
              ? `৳${1000 - subtotal} আরো যোগ করুন ফ্রি ডেলিভারির জন্য`
              : `Add ৳${1000 - subtotal} more for free delivery`}
          </p>
        )}
      </div>
      <Separator />
      <div className="flex justify-between font-bold text-lg">
        <span>{t('common.total')}</span>
        <span className="text-primary-600">{formatCurrency(total, lang)}</span>
      </div>
    </div>
  );
}
```

**Task 4.6.6** - Create CouponInput component

```typescript
// src/components/cart/CouponInput.tsx
'use client';

import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { useCartStore } from '@/store/cartStore';

export default function CouponInput() {
  const { i18n } = useTranslation();
  const lang = i18n.language;
  const [code, setCode] = useState('');
  const [error, setError] = useState('');
  const { applyCoupon, couponCode } = useCartStore();

  const handleApply = () => {
    if (!code.trim()) {
      setError(lang === 'bn' ? 'কুপন কোড লিখুন' : 'Enter a coupon code');
      return;
    }
    // TODO: Validate coupon via API in Milestone 4.9
    applyCoupon(code.trim(), 50); // Mock: ৳50 discount
    setError('');
  };

  if (couponCode) {
    return (
      <div className="flex items-center justify-between bg-success-50 p-3 rounded-md">
        <div>
          <p className="text-sm font-medium text-success-700">
            {lang === 'bn' ? 'কুপন প্রয়োগ হয়েছে' : 'Coupon Applied'}: {couponCode}
          </p>
        </div>
        <Button variant="ghost" size="sm" onClick={() => applyCoupon('', 0)}
          className="text-error-500 text-xs min-h-[36px]">
          {lang === 'bn' ? 'সরান' : 'Remove'}
        </Button>
      </div>
    );
  }

  return (
    <div>
      <div className="flex gap-2">
        <Input
          value={code}
          onChange={(e) => { setCode(e.target.value); setError(''); }}
          placeholder={lang === 'bn' ? 'কুপন কোড লিখুন' : 'Enter coupon code'}
          className="min-h-[44px]"
        />
        <Button variant="outline" onClick={handleApply} className="min-h-[44px] shrink-0">
          {lang === 'bn' ? 'প্রয়োগ' : 'Apply'}
        </Button>
      </div>
      {error && <p className="text-error-500 text-xs mt-1">{error}</p>}
    </div>
  );
}
```

**Task 4.6.7** - Create MiniCart dropdown component for header

```typescript
// src/components/cart/MiniCart.tsx
'use client';

import Link from 'next/link';
import Image from 'next/image';
import { useTranslation } from 'react-i18next';
import {
  Popover,
  PopoverContent,
  PopoverTrigger,
} from '@/components/ui/popover';
import { Button } from '@/components/ui/button';
import { useCartStore } from '@/store/cartStore';
import { formatCurrency } from '@/lib/utils/format';

export default function MiniCart() {
  const { t, i18n } = useTranslation();
  const lang = i18n.language;
  const { items, totalItems } = useCartStore();
  const subtotal = items.reduce((sum, item) => sum + item.subtotal, 0);

  return (
    <Popover>
      <PopoverTrigger asChild>
        <button
          className="relative min-w-[44px] min-h-[44px] flex items-center justify-center text-gray-700 hover:text-primary-600"
          aria-label={`Cart with ${totalItems} items`}
        >
          <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
              d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
          </svg>
          {totalItems > 0 && (
            <span className="absolute -top-1 -right-1 w-5 h-5 bg-error-500 text-white text-xs flex items-center justify-center rounded-full font-medium">
              {totalItems > 99 ? '99+' : totalItems}
            </span>
          )}
        </button>
      </PopoverTrigger>
      <PopoverContent className="w-80 p-0" align="end">
        {items.length === 0 ? (
          <div className="p-6 text-center">
            <p className="text-gray-500 text-sm mb-3">
              {lang === 'bn' ? 'কার্ট খালি' : 'Your cart is empty'}
            </p>
            <Link href="/products">
              <Button size="sm" className="min-h-[36px]">{t('common.continue_shopping')}</Button>
            </Link>
          </div>
        ) : (
          <div>
            <div className="p-3 border-b">
              <p className="font-semibold text-sm">{totalItems} {lang === 'bn' ? 'পণ্য' : 'items'}</p>
            </div>
            <div className="max-h-64 overflow-y-auto divide-y">
              {items.slice(0, 5).map((item) => (
                <div key={item.id} className="flex gap-3 p-3">
                  <div className="relative w-12 h-12 rounded bg-gray-100 shrink-0">
                    <Image src={item.image_url} alt={item.product_name} fill sizes="48px" className="object-cover rounded" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm text-gray-900 line-clamp-1">
                      {lang === 'bn' ? item.product_name_bn : item.product_name}
                    </p>
                    <p className="text-xs text-gray-500">{item.quantity} x {formatCurrency(item.price_unit, lang)}</p>
                  </div>
                </div>
              ))}
            </div>
            <div className="p-3 border-t space-y-2">
              <div className="flex justify-between font-semibold text-sm">
                <span>{t('common.subtotal')}</span>
                <span>{formatCurrency(subtotal, lang)}</span>
              </div>
              <Link href="/cart" className="block">
                <Button className="w-full min-h-[44px]">
                  {lang === 'bn' ? 'কার্ট দেখুন' : 'View Cart'}
                </Button>
              </Link>
            </div>
          </div>
        )}
      </PopoverContent>
    </Popover>
  );
}
```

**Task 4.6.8** - Create loading state for cart page

```typescript
// src/app/cart/loading.tsx
import { Skeleton } from '@/components/ui/skeleton';

export default function CartLoading() {
  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <Skeleton className="h-5 w-40 mb-6" />
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 space-y-4">
          {Array.from({ length: 3 }).map((_, i) => (
            <div key={i} className="bg-white rounded-lg border p-4 flex gap-4">
              <Skeleton className="w-24 h-24 rounded-md" />
              <div className="flex-1 space-y-2">
                <Skeleton className="h-4 w-3/4" />
                <Skeleton className="h-4 w-20" />
                <Skeleton className="h-10 w-32" />
              </div>
            </div>
          ))}
        </div>
        <div>
          <Skeleton className="h-64 rounded-lg" />
        </div>
      </div>
    </div>
  );
}
```

**Technologies Used:**

- Zustand 4.5+ for cart state management with localStorage persistence
- Shadcn/ui Popover (mini cart), Separator, Input, Button components
- Custom `useDebouncedCallback` hook for 300ms quantity update debounce
- Next.js Image for cart item thumbnails

**Dependencies:** Milestones 4.1-4.5 completed, Zustand store from Milestone 4.8 (can be built in parallel)

**Time Estimate:** 4 hours

**Success Criteria:**

- `/cart` route renders cart items list with thumbnails, bilingual names, prices in BDT
- Quantity selector +/- updates are debounced by 300ms before syncing
- Subtotal, delivery charge (৳60 or free above ৳1000), and total recalculate in real-time
- Empty cart shows illustration and "Continue Shopping" CTA
- Coupon input accepts code, shows "Coupon Applied" success state with remove option
- "Proceed to Checkout" button links to `/checkout`
- Mini cart popover in header shows top 5 items with subtotal and "View Cart" button
- Cart badge in header shows correct item count
- Cart data persists after page refresh (localStorage via Zustand persist)

**Validation Steps:**

```bash
npm run dev
# 1. Add products to cart from PDP or ProductCard
# 2. Visit http://localhost:3000/cart
# 3. Verify items display with correct thumbnail, name, price
# 4. Click +/- on quantity - verify subtotal updates after 300ms debounce
# 5. Verify delivery shows "Free Delivery" when subtotal >= ৳1000
# 6. Enter coupon code "TEST50" and click Apply - verify discount line appears
# 7. Click Remove on coupon - verify discount removed
# 8. Click trash icon on item - verify item removed from cart
# 9. Click "Clear Cart" - verify empty cart state appears
# 10. Hover/click cart icon in header - verify mini cart popover with items
# 11. Refresh page - verify cart items persist (localStorage)
# 12. Toggle to BN - verify all cart text switches to Bangla
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **Cart not persisting after refresh:** Verify Zustand persist middleware is configured with `localStorage` storage. Check browser DevTools > Application > Local Storage for the persist key.
2. **Quantity debounce not working:** Ensure `useDebouncedCallback` clears timeout on cleanup. Verify the 300ms delay in the hook.
3. **Mini cart popover not opening:** Ensure Shadcn Popover component is installed (`npx shadcn-ui add popover`). Check that `PopoverTrigger` wraps a valid button element.
4. **Subtotal calculation incorrect:** Verify `item.subtotal = item.price_unit * item.quantity` is recalculated on quantity change in the Zustand store.
5. **Free delivery threshold not updating:** Check the `deliveryCharge` calculation logic: `subtotal >= 1000 ? 0 : 60`. Ensure subtotal is computed from current items array.

---

### Milestone 4.7: Search Functionality

**Objective:** Implement search with a full-width search bar in the header (icon toggle on desktop, always visible on mobile), autocomplete dropdown with product suggestions, category suggestions, and recent searches. Build a search results page at `/search?q=...` reusing the PLP grid/filter layout. Support Bangla text search, "No results" state with alternative suggestions, search history in localStorage (last 5 searches), debounced input (300ms), and GA4-ready search analytics event tracking.

**Tasks:**

**Task 4.7.1** - Create SearchBar component with autocomplete dropdown

```typescript
// src/components/search/SearchBar.tsx
'use client';

import { useState, useRef, useEffect, useCallback } from 'react';
import { useRouter } from 'next/navigation';
import { useTranslation } from 'react-i18next';
import { Input } from '@/components/ui/input';
import { useDebouncedCallback } from '@/hooks/useDebounce';
import SearchDropdown from './SearchDropdown';
import { useSearchHistory } from '@/hooks/useSearchHistory';

export default function SearchBar() {
  const { t } = useTranslation();
  const router = useRouter();
  const [query, setQuery] = useState('');
  const [isOpen, setIsOpen] = useState(false);
  const [suggestions, setSuggestions] = useState<string[]>([]);
  const inputRef = useRef<HTMLInputElement>(null);
  const wrapperRef = useRef<HTMLDivElement>(null);
  const { history, addToHistory } = useSearchHistory();

  // Close dropdown on outside click
  useEffect(() => {
    const handleClickOutside = (e: MouseEvent) => {
      if (wrapperRef.current && !wrapperRef.current.contains(e.target as Node)) {
        setIsOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  // Debounced autocomplete fetch (300ms)
  const fetchSuggestions = useDebouncedCallback((q: string) => {
    if (q.length < 2) { setSuggestions([]); return; }
    // TODO: Replace with useAutoComplete(q) from TanStack Query in Milestone 4.9
    // Mock suggestions for now
    const mockSuggestions = [
      'Basmati Rice 1kg', 'Baby Diaper Large', 'Bamboo Toothbrush',
      'Body Lotion 200ml', 'Biscuit Family Pack',
    ].filter((s) => s.toLowerCase().includes(q.toLowerCase()));
    setSuggestions(mockSuggestions);
  }, 300);

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setQuery(value);
    setIsOpen(true);
    fetchSuggestions(value);
  };

  const handleSubmit = useCallback(
    (searchQuery?: string) => {
      const q = (searchQuery || query).trim();
      if (!q) return;
      addToHistory(q);
      setIsOpen(false);
      // GA4-ready analytics event
      if (typeof window !== 'undefined' && (window as { gtag?: Function }).gtag) {
        (window as { gtag?: Function }).gtag?.('event', 'search', { search_term: q });
      }
      router.push(`/search?q=${encodeURIComponent(q)}`);
    },
    [query, addToHistory, router]
  );

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') handleSubmit();
    if (e.key === 'Escape') setIsOpen(false);
  };

  return (
    <div ref={wrapperRef} className="relative w-full">
      <div className="relative">
        <Input
          ref={inputRef}
          value={query}
          onChange={handleInputChange}
          onFocus={() => setIsOpen(true)}
          onKeyDown={handleKeyDown}
          placeholder={t('nav.search_placeholder')}
          className="min-h-[44px] pl-10 pr-4 w-full"
          aria-label="Search products"
        />
        {/* Search icon */}
        <svg className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400"
          fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
            d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
        </svg>
      </div>

      {/* Autocomplete Dropdown */}
      {isOpen && (query.length > 0 || history.length > 0) && (
        <SearchDropdown
          query={query}
          suggestions={suggestions}
          recentSearches={history}
          onSelect={(term) => { setQuery(term); handleSubmit(term); }}
          onClose={() => setIsOpen(false)}
        />
      )}
    </div>
  );
}
```

**Task 4.7.2** - Create SearchDropdown component

```typescript
// src/components/search/SearchDropdown.tsx
'use client';

import { useTranslation } from 'react-i18next';

interface SearchDropdownProps {
  query: string;
  suggestions: string[];
  recentSearches: string[];
  onSelect: (term: string) => void;
  onClose: () => void;
}

export default function SearchDropdown({
  query,
  suggestions,
  recentSearches,
  onSelect,
  onClose,
}: SearchDropdownProps) {
  const { i18n } = useTranslation();
  const lang = i18n.language;

  return (
    <div className="absolute top-full left-0 right-0 mt-1 bg-white border rounded-lg shadow-lg z-50 max-h-80 overflow-y-auto">
      {/* Recent Searches */}
      {query.length === 0 && recentSearches.length > 0 && (
        <div className="p-3">
          <p className="text-xs font-semibold text-gray-400 uppercase mb-2">
            {lang === 'bn' ? 'সাম্প্রতিক অনুসন্ধান' : 'Recent Searches'}
          </p>
          {recentSearches.map((term, idx) => (
            <button
              key={idx}
              onClick={() => onSelect(term)}
              className="w-full text-left px-3 py-2 text-sm text-gray-700 hover:bg-gray-50 rounded flex items-center gap-2 min-h-[40px]"
            >
              <svg className="w-4 h-4 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
                  d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              {term}
            </button>
          ))}
        </div>
      )}

      {/* Product Suggestions */}
      {suggestions.length > 0 && (
        <div className="p-3 border-t">
          <p className="text-xs font-semibold text-gray-400 uppercase mb-2">
            {lang === 'bn' ? 'পরামর্শ' : 'Suggestions'}
          </p>
          {suggestions.map((suggestion, idx) => (
            <button
              key={idx}
              onClick={() => onSelect(suggestion)}
              className="w-full text-left px-3 py-2 text-sm text-gray-700 hover:bg-gray-50 rounded flex items-center gap-2 min-h-[40px]"
            >
              <svg className="w-4 h-4 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
                  d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
              {suggestion}
            </button>
          ))}
        </div>
      )}

      {/* No Results */}
      {query.length >= 2 && suggestions.length === 0 && (
        <div className="p-6 text-center">
          <p className="text-gray-500 text-sm">
            {lang === 'bn' ? `"${query}" এর জন্য কোনো পরামর্শ নেই` : `No suggestions for "${query}"`}
          </p>
          <p className="text-gray-400 text-xs mt-1">
            {lang === 'bn' ? 'Enter চাপুন সকল ফলাফল দেখতে' : 'Press Enter to see all results'}
          </p>
        </div>
      )}
    </div>
  );
}
```

**Task 4.7.3** - Create useSearchHistory hook (localStorage, last 5)

```typescript
// src/hooks/useSearchHistory.ts
'use client';

import { useState, useCallback, useEffect } from 'react';

const STORAGE_KEY = 'sd-search-history';
const MAX_HISTORY = 5;

export function useSearchHistory() {
  const [history, setHistory] = useState<string[]>([]);

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored) setHistory(JSON.parse(stored));
    } catch {
      // localStorage unavailable (SSR or private browsing)
    }
  }, []);

  const addToHistory = useCallback((term: string) => {
    setHistory((prev) => {
      const filtered = prev.filter((t) => t.toLowerCase() !== term.toLowerCase());
      const updated = [term, ...filtered].slice(0, MAX_HISTORY);
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(updated));
      } catch {
        // localStorage full or unavailable
      }
      return updated;
    });
  }, []);

  const clearHistory = useCallback(() => {
    setHistory([]);
    try {
      localStorage.removeItem(STORAGE_KEY);
    } catch {
      // ignore
    }
  }, []);

  return { history, addToHistory, clearHistory };
}
```

**Task 4.7.4** - Create Search Results page

```typescript
// src/app/search/page.tsx
import { Metadata } from 'next';
import SearchResultsClient from '@/components/search/SearchResultsClient';

interface SearchPageProps {
  searchParams: { q?: string };
}

export function generateMetadata({ searchParams }: SearchPageProps): Metadata {
  return {
    title: searchParams.q ? `Search: ${searchParams.q}` : 'Search Products',
    description: `Search results for "${searchParams.q}" at Smart Distribution Bangladesh.`,
  };
}

export default function SearchPage({ searchParams }: SearchPageProps) {
  return <SearchResultsClient query={searchParams.q || ''} />;
}
```

**Task 4.7.5** - Create SearchResultsClient component

```typescript
// src/components/search/SearchResultsClient.tsx
'use client';

import { useTranslation } from 'react-i18next';
import Breadcrumb from '@/components/common/Breadcrumb';
import ProductGrid from '@/components/products/ProductGrid';
import SortDropdown from '@/components/products/SortDropdown';
import { Button } from '@/components/ui/button';
import Link from 'next/link';
import { useState } from 'react';

interface SearchResultsClientProps {
  query: string;
}

export default function SearchResultsClient({ query }: SearchResultsClientProps) {
  const { i18n, t } = useTranslation();
  const lang = i18n.language;
  const [sortBy, setSortBy] = useState('popularity');

  // TODO: Replace with useSearch(query) from TanStack Query in Milestone 4.9
  const results: [] = [];
  const totalResults = 0;

  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
      <Breadcrumb items={[{ label: lang === 'bn' ? 'অনুসন্ধান' : 'Search' }]} />

      <div className="flex items-center justify-between mb-6 flex-wrap gap-3">
        <div>
          <h1 className="text-xl font-bold text-gray-900">
            {lang === 'bn'
              ? `"${query}" এর ফলাফল`
              : `Results for "${query}"`}
          </h1>
          <p className="text-sm text-gray-500 mt-1">
            {t('common.showing_results', { count: totalResults, total: totalResults })}
          </p>
        </div>
        <SortDropdown value={sortBy} onChange={setSortBy} />
      </div>

      {totalResults > 0 ? (
        <ProductGrid filters={{ search: query, sort_by: sortBy as 'popularity' }} products={results} />
      ) : (
        <div className="text-center py-16">
          <svg className="w-20 h-20 mx-auto text-gray-300 mb-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1}
              d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
          </svg>
          <h2 className="text-lg font-bold text-gray-900 mb-2">
            {lang === 'bn' ? 'কোনো পণ্য পাওয়া যায়নি' : 'No Products Found'}
          </h2>
          <p className="text-gray-500 text-sm mb-6 max-w-md mx-auto">
            {lang === 'bn'
              ? 'আপনার অনুসন্ধান পরিবর্তন করুন বা আমাদের ক্যাটাগরি ব্রাউজ করুন'
              : 'Try adjusting your search or browse our categories'}
          </p>
          <div className="flex gap-3 justify-center">
            <Link href="/products"><Button className="min-h-[44px]">{t('common.view_all')} Products</Button></Link>
            <Link href="/categories"><Button variant="outline" className="min-h-[44px]">{t('nav.categories')}</Button></Link>
          </div>
        </div>
      )}
    </div>
  );
}
```

**Task 4.7.6** - Create search analytics utility

```typescript
// src/lib/utils/analytics.ts
type EventParams = Record<string, string | number | boolean>;

export function trackEvent(eventName: string, params?: EventParams): void {
  // GA4 gtag integration
  if (typeof window !== 'undefined' && (window as { gtag?: Function }).gtag) {
    (window as { gtag?: Function }).gtag?.('event', eventName, params);
  }
  // Console log in development for debugging
  if (process.env.NODE_ENV === 'development') {
    console.warn(`[Analytics] ${eventName}`, params);
  }
}

export function trackSearch(query: string, resultCount: number): void {
  trackEvent('search', {
    search_term: query,
    results_count: resultCount,
  });
}

export function trackProductView(productId: number, productName: string): void {
  trackEvent('view_item', {
    item_id: productId,
    item_name: productName,
  });
}

export function trackAddToCart(productId: number, productName: string, price: number, quantity: number): void {
  trackEvent('add_to_cart', {
    item_id: productId,
    item_name: productName,
    price,
    quantity,
  });
}
```

**Technologies Used:**

- Shadcn/ui Command, Input components
- Custom `useDebouncedCallback` hook (300ms debounce)
- localStorage for search history persistence (last 5)
- GA4-compatible analytics event tracking via gtag
- Next.js searchParams for SSR-compatible query strings

**Dependencies:** Milestones 4.1-4.4 completed (SearchBar used in Header from 4.2, ProductGrid reused from 4.4)

**Time Estimate:** 4 hours

**Success Criteria:**

- Search bar visible full-width on mobile, in header center on desktop
- Typing triggers autocomplete suggestions after 2+ characters with 300ms debounce
- Recent searches (last 5) shown when search bar focused with empty input
- Enter key or suggestion click navigates to `/search?q=...`
- Search results page reuses PLP grid layout with sort dropdown
- "No results" state shows alternative navigation (Browse Products, Categories)
- Bangla text search works (e.g., searching "চাল" returns rice products)
- Search history persists in localStorage across sessions
- Analytics event `search` fires with `search_term` parameter

**Validation Steps:**

```bash
npm run dev
# 1. Click search bar in header - verify recent searches appear (if any)
# 2. Type "Basm" - verify autocomplete suggestions appear after ~300ms
# 3. Click a suggestion - verify navigates to /search?q=Basmati%20Rice%201kg
# 4. Type "চাল" (Bangla) - verify search accepts Bangla characters
# 5. Press Enter with search term - verify search results page loads
# 6. Verify search term appears in recent searches on next focus
# 7. Search for nonsense term "xyzabc" - verify "No Products Found" state
# 8. Click "Browse Products" in no-results - verify navigates to /products
# 9. Open DevTools Console - verify [Analytics] search event logged
# 10. Resize to 375px - verify search bar is full-width below header
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **Autocomplete dropdown not appearing:** Check that `isOpen` state is set to `true` on focus and input change. Verify the `wrapperRef` click-outside handler is not closing the dropdown prematurely.
2. **Bangla characters not accepted in search:** Ensure input has no `pattern` attribute restricting characters. The Input component should accept any Unicode text.
3. **Recent searches not persisting:** Verify `localStorage.setItem` is called in `addToHistory`. Check that the `STORAGE_KEY` is consistent. Test in non-private browsing mode.
4. **Search analytics not firing:** The `gtag` function is only available after GA4 script is loaded. In development, check console for `[Analytics]` log messages. Production requires GA4 snippet in layout.
5. **Search results page shows 404:** Ensure file path is exactly `src/app/search/page.tsx`. Verify `searchParams` prop is destructured correctly (it is a plain object, not a Promise, in Next.js 14 App Router).

---

### Milestone 4.8: State Management with Zustand 4.5+

**Objective:** Implement centralized client-side state management using Zustand 4.5+ with four stores: Cart (items, totals, CRUD operations), Auth (user, token, login/logout), UI (sidebar, drawers, modals), and Wishlist (items, add/remove/toggle). Configure persist middleware to save cart + wishlist to localStorage and auth to sessionStorage. Create custom hooks (useCart, useAuth, useUI, useWishlist) for clean component consumption. Enable Zustand devtools integration for debugging.

**Tasks:**

**Task 4.8.1** - Create Cart store with persist middleware

```typescript
// src/store/cartStore.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import { devtools } from 'zustand/middleware';
import { CartItem } from '@/types';

interface CartState {
  items: CartItem[];
  totalItems: number;
  couponCode: string;
  couponDiscount: number;

  // Actions
  addItem: (item: CartItem) => void;
  removeItem: (itemId: number) => void;
  updateQuantity: (itemId: number, quantity: number) => void;
  clearCart: () => void;
  applyCoupon: (code: string, discount: number) => void;
}

export const useCartStore = create<CartState>()(
  devtools(
    persist(
      (set, get) => ({
        items: [],
        totalItems: 0,
        couponCode: '',
        couponDiscount: 0,

        addItem: (item) =>
          set((state) => {
            const existingIndex = state.items.findIndex(
              (i) => i.product_id === item.product_id && i.variant_id === item.variant_id
            );

            let newItems: CartItem[];
            if (existingIndex >= 0) {
              // Update quantity of existing item
              newItems = state.items.map((i, idx) =>
                idx === existingIndex
                  ? {
                      ...i,
                      quantity: Math.min(i.quantity + item.quantity, i.max_qty),
                      subtotal: i.price_unit * Math.min(i.quantity + item.quantity, i.max_qty),
                    }
                  : i
              );
            } else {
              // Add new item
              newItems = [...state.items, { ...item, subtotal: item.price_unit * item.quantity }];
            }

            return {
              items: newItems,
              totalItems: newItems.reduce((sum, i) => sum + i.quantity, 0),
            };
          }),

        removeItem: (itemId) =>
          set((state) => {
            const newItems = state.items.filter((i) => i.id !== itemId);
            return {
              items: newItems,
              totalItems: newItems.reduce((sum, i) => sum + i.quantity, 0),
            };
          }),

        updateQuantity: (itemId, quantity) =>
          set((state) => {
            const newItems = state.items.map((i) =>
              i.id === itemId
                ? { ...i, quantity: Math.max(1, Math.min(quantity, i.max_qty)), subtotal: i.price_unit * Math.max(1, Math.min(quantity, i.max_qty)) }
                : i
            );
            return {
              items: newItems,
              totalItems: newItems.reduce((sum, i) => sum + i.quantity, 0),
            };
          }),

        clearCart: () => set({ items: [], totalItems: 0, couponCode: '', couponDiscount: 0 }),

        applyCoupon: (code, discount) => set({ couponCode: code, couponDiscount: discount }),
      }),
      {
        name: 'sd-cart-storage',
        storage: createJSONStorage(() => localStorage),
      }
    ),
    { name: 'CartStore' }
  )
);
```

**Task 4.8.2** - Create Auth store with sessionStorage persist

```typescript
// src/store/authStore.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import { devtools } from 'zustand/middleware';

interface User {
  id: number;
  name: string;
  email: string;
  phone?: string;
  avatar_url?: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;

  // Actions
  login: (user: User, token: string) => void;
  logout: () => void;
  setUser: (user: User) => void;
  setToken: (token: string) => void;
}

export const useAuthStore = create<AuthState>()(
  devtools(
    persist(
      (set) => ({
        user: null,
        token: null,
        isAuthenticated: false,

        login: (user, token) =>
          set({
            user,
            token,
            isAuthenticated: true,
          }),

        logout: () =>
          set({
            user: null,
            token: null,
            isAuthenticated: false,
          }),

        setUser: (user) => set({ user }),
        setToken: (token) => set({ token }),
      }),
      {
        name: 'sd-auth-storage',
        storage: createJSONStorage(() => sessionStorage),
      }
    ),
    { name: 'AuthStore' }
  )
);
```

**Task 4.8.3** - Create UI store (no persistence needed)

```typescript
// src/store/uiStore.ts
import { create } from 'zustand';
import { devtools } from 'zustand/middleware';

interface UIState {
  isSidebarOpen: boolean;
  isCartDrawerOpen: boolean;
  isSearchOpen: boolean;
  activeModal: string | null;

  // Actions
  toggleSidebar: () => void;
  setSidebarOpen: (open: boolean) => void;
  toggleCartDrawer: () => void;
  setCartDrawerOpen: (open: boolean) => void;
  toggleSearch: () => void;
  setSearchOpen: (open: boolean) => void;
  openModal: (modalId: string) => void;
  closeModal: () => void;
}

export const useUIStore = create<UIState>()(
  devtools(
    (set) => ({
      isSidebarOpen: false,
      isCartDrawerOpen: false,
      isSearchOpen: false,
      activeModal: null,

      toggleSidebar: () => set((s) => ({ isSidebarOpen: !s.isSidebarOpen })),
      setSidebarOpen: (open) => set({ isSidebarOpen: open }),
      toggleCartDrawer: () => set((s) => ({ isCartDrawerOpen: !s.isCartDrawerOpen })),
      setCartDrawerOpen: (open) => set({ isCartDrawerOpen: open }),
      toggleSearch: () => set((s) => ({ isSearchOpen: !s.isSearchOpen })),
      setSearchOpen: (open) => set({ isSearchOpen: open }),
      openModal: (modalId) => set({ activeModal: modalId }),
      closeModal: () => set({ activeModal: null }),
    }),
    { name: 'UIStore' }
  )
);
```

**Task 4.8.4** - Create Wishlist store with localStorage persist

```typescript
// src/store/wishlistStore.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import { devtools } from 'zustand/middleware';

interface WishlistItem {
  product_id: number;
  product_name: string;
  product_name_bn: string;
  price: number;
  image_url: string;
  added_at: string;
}

interface WishlistState {
  items: WishlistItem[];

  // Actions
  addToWishlist: (item: WishlistItem) => void;
  removeFromWishlist: (productId: number) => void;
  isWishlisted: (productId: number) => boolean;
  clearWishlist: () => void;
}

export const useWishlistStore = create<WishlistState>()(
  devtools(
    persist(
      (set, get) => ({
        items: [],

        addToWishlist: (item) =>
          set((state) => {
            if (state.items.some((i) => i.product_id === item.product_id)) {
              return state; // Already wishlisted
            }
            return { items: [...state.items, { ...item, added_at: new Date().toISOString() }] };
          }),

        removeFromWishlist: (productId) =>
          set((state) => ({
            items: state.items.filter((i) => i.product_id !== productId),
          })),

        isWishlisted: (productId) => get().items.some((i) => i.product_id === productId),

        clearWishlist: () => set({ items: [] }),
      }),
      {
        name: 'sd-wishlist-storage',
        storage: createJSONStorage(() => localStorage),
      }
    ),
    { name: 'WishlistStore' }
  )
);
```

**Task 4.8.5** - Create custom hooks for clean component consumption

```typescript
// src/hooks/useCart.ts
import { useCartStore } from '@/store/cartStore';

export function useCart() {
  const items = useCartStore((s) => s.items);
  const totalItems = useCartStore((s) => s.totalItems);
  const couponCode = useCartStore((s) => s.couponCode);
  const couponDiscount = useCartStore((s) => s.couponDiscount);
  const addItem = useCartStore((s) => s.addItem);
  const removeItem = useCartStore((s) => s.removeItem);
  const updateQuantity = useCartStore((s) => s.updateQuantity);
  const clearCart = useCartStore((s) => s.clearCart);
  const applyCoupon = useCartStore((s) => s.applyCoupon);

  const subtotal = items.reduce((sum, item) => sum + item.subtotal, 0);
  const deliveryCharge = subtotal >= 1000 ? 0 : 60;
  const total = subtotal - couponDiscount + deliveryCharge;

  return {
    items, totalItems, subtotal, deliveryCharge, total,
    couponCode, couponDiscount,
    addItem, removeItem, updateQuantity, clearCart, applyCoupon,
  };
}
```

```typescript
// src/hooks/useAuth.ts
import { useAuthStore } from '@/store/authStore';

export function useAuth() {
  const user = useAuthStore((s) => s.user);
  const token = useAuthStore((s) => s.token);
  const isAuthenticated = useAuthStore((s) => s.isAuthenticated);
  const login = useAuthStore((s) => s.login);
  const logout = useAuthStore((s) => s.logout);
  const setUser = useAuthStore((s) => s.setUser);

  return { user, token, isAuthenticated, login, logout, setUser };
}
```

```typescript
// src/hooks/useUI.ts
import { useUIStore } from '@/store/uiStore';

export function useUI() {
  return {
    isSidebarOpen: useUIStore((s) => s.isSidebarOpen),
    isCartDrawerOpen: useUIStore((s) => s.isCartDrawerOpen),
    isSearchOpen: useUIStore((s) => s.isSearchOpen),
    activeModal: useUIStore((s) => s.activeModal),
    toggleSidebar: useUIStore((s) => s.toggleSidebar),
    setSidebarOpen: useUIStore((s) => s.setSidebarOpen),
    toggleCartDrawer: useUIStore((s) => s.toggleCartDrawer),
    setCartDrawerOpen: useUIStore((s) => s.setCartDrawerOpen),
    toggleSearch: useUIStore((s) => s.toggleSearch),
    openModal: useUIStore((s) => s.openModal),
    closeModal: useUIStore((s) => s.closeModal),
  };
}
```

```typescript
// src/hooks/useWishlist.ts
import { useWishlistStore } from '@/store/wishlistStore';

export function useWishlist() {
  return {
    items: useWishlistStore((s) => s.items),
    addToWishlist: useWishlistStore((s) => s.addToWishlist),
    removeFromWishlist: useWishlistStore((s) => s.removeFromWishlist),
    isWishlisted: useWishlistStore((s) => s.isWishlisted),
    clearWishlist: useWishlistStore((s) => s.clearWishlist),
    count: useWishlistStore((s) => s.items.length),
  };
}
```

**Task 4.8.6** - Create barrel export for all hooks

```typescript
// src/hooks/index.ts
export { useCart } from './useCart';
export { useAuth } from './useAuth';
export { useUI } from './useUI';
export { useWishlist } from './useWishlist';
export { useSearchHistory } from './useSearchHistory';
export { useDebouncedCallback } from './useDebounce';
```

**Task 4.8.7** - Create barrel export for all stores

```typescript
// src/store/index.ts
export { useCartStore } from './cartStore';
export { useAuthStore } from './authStore';
export { useUIStore } from './uiStore';
export { useWishlistStore } from './wishlistStore';
```

**Task 4.8.8** - Enable Zustand devtools for debugging

> Zustand devtools middleware is already applied in Tasks 4.8.1-4.8.4 via `devtools()` wrapper with named stores. To use it:

```bash
# Install Redux DevTools browser extension:
# Chrome: https://chrome.google.com/webstore/detail/redux-devtools
# Firefox: https://addons.mozilla.org/en-US/firefox/addon/reduxdevtools/

# After installation, open Chrome DevTools > Redux tab
# You will see: CartStore, AuthStore, UIStore, WishlistStore
# Each action (addItem, removeItem, etc.) is logged with before/after state
```

**Technologies Used:**

- Zustand 4.5+ (create, devtools, persist, createJSONStorage)
- localStorage (cart, wishlist persistence)
- sessionStorage (auth token persistence)
- Redux DevTools extension (Zustand devtools middleware)

**Dependencies:** Milestone 4.1 completed (Zustand installed in 4.1.2). This milestone is used by 4.3-4.7 components.

**Time Estimate:** 3 hours

**Success Criteria:**

- `useCartStore` adds, removes, updates items; recalculates `totalItems` on every mutation
- `useAuthStore` stores user + token; `isAuthenticated` is derived correctly
- `useUIStore` toggles sidebar, cart drawer, search, and modals independently
- `useWishlistStore` adds/removes products; `isWishlisted()` returns correct boolean
- Cart data persists in localStorage after page refresh (key: `sd-cart-storage`)
- Auth data persists in sessionStorage (key: `sd-auth-storage`), clears on browser close
- Wishlist data persists in localStorage (key: `sd-wishlist-storage`)
- Redux DevTools shows all 4 stores with action history
- Custom hooks (`useCart`, `useAuth`, `useUI`, `useWishlist`) work in any client component

**Validation Steps:**

```bash
npm run dev
# 1. Add item to cart from PDP - verify CartStore action in Redux DevTools
# 2. Refresh page - verify cart items still present (localStorage persist)
# 3. Open Redux DevTools > select CartStore - verify items[], totalItems
# 4. Add item to wishlist - verify WishlistStore updates
# 5. Close browser tab, reopen - verify wishlist persists, auth clears (sessionStorage)
# 6. Toggle mobile menu - verify UIStore.isSidebarOpen toggles
# 7. Import useCart() in a component - verify subtotal, deliveryCharge computed correctly
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **Hydration mismatch error with persist:** Zustand persist loads from storage asynchronously, causing SSR/client mismatch. Wrap persisted state access with `useEffect` or use `onRehydrateStorage` callback. Alternatively, use `skipHydration: true` and manually trigger rehydration.
2. **Redux DevTools not showing stores:** Install the Redux DevTools browser extension. Ensure `devtools()` middleware wraps each store. Verify store has a `name` property in the devtools options.
3. **localStorage quota exceeded:** Cart and wishlist data is typically small (<10KB). If this error occurs, consider clearing old persist data or using IndexedDB via `createJSONStorage(() => indexedDB)`.
4. **Auth token lost on tab refresh:** Verify `sessionStorage` is used (not `localStorage`) for auth. `sessionStorage` persists within a tab session but clears when the tab is closed, which is the intended security behavior.
5. **Zustand selector causing unnecessary re-renders:** Use individual selectors (e.g., `useCartStore((s) => s.totalItems)`) instead of selecting the entire state. The custom hooks in Task 4.8.5 already follow this pattern.

---

### Milestone 4.9: API Integration with TanStack Query 5.0+

**Objective:** Configure TanStack React Query 5.0+ as the server-state management layer with sensible defaults (staleTime 5min, gcTime 30min, retry 2). Build product hooks (useProducts, useProduct, useCategories, useBrands), cart hooks (useAddToCart, useUpdateCartItem, useRemoveFromCart), and search hooks (useSearch, useAutoComplete). Implement optimistic UI updates for cart operations, error boundaries with retry UI, prefetching strategies (next page on scroll, product on card hover), and request deduplication/caching.

**Tasks:**

**Task 4.9.1** - Create Axios API client with interceptors

```typescript
// src/lib/api/client.ts
import axios from 'axios';
import { useAuthStore } from '@/store/authStore';

const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8069/api/v1',
  timeout: 15000, // 15s timeout (Bangladesh 3G/4G)
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor: attach auth token
apiClient.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor: handle errors
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired - logout user
      useAuthStore.getState().logout();
      if (typeof window !== 'undefined') {
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export default apiClient;
```

**Task 4.9.2** - Create API service functions

```typescript
// src/lib/api/products.ts
import apiClient from './client';
import { Product, Category, Brand, PaginatedResponse, ProductFilters } from '@/types';

export async function fetchProducts(filters: ProductFilters): Promise<PaginatedResponse<Product>> {
  const params = new URLSearchParams();
  if (filters.category) params.append('category', filters.category);
  if (filters.brand) params.append('brand', filters.brand);
  if (filters.min_price) params.append('min_price', String(filters.min_price));
  if (filters.max_price) params.append('max_price', String(filters.max_price));
  if (filters.sort_by) params.append('sort_by', filters.sort_by);
  if (filters.in_stock) params.append('in_stock', 'true');
  if (filters.search) params.append('search', filters.search);
  params.append('page', String(filters.page || 1));
  params.append('limit', String(filters.limit || 12));

  const { data } = await apiClient.get(`/products?${params.toString()}`);
  return data.data;
}

export async function fetchProduct(slug: string): Promise<Product> {
  const { data } = await apiClient.get(`/products/${slug}`);
  return data.data;
}

export async function fetchCategories(): Promise<Category[]> {
  const { data } = await apiClient.get('/categories');
  return data.data;
}

export async function fetchBrands(): Promise<Brand[]> {
  const { data } = await apiClient.get('/brands');
  return data.data;
}

export async function searchProducts(query: string): Promise<PaginatedResponse<Product>> {
  const { data } = await apiClient.get(`/products/search?q=${encodeURIComponent(query)}`);
  return data.data;
}

export async function fetchAutoComplete(query: string): Promise<string[]> {
  const { data } = await apiClient.get(`/products/autocomplete?q=${encodeURIComponent(query)}`);
  return data.data;
}
```

```typescript
// src/lib/api/cart.ts
import apiClient from './client';
import { Cart, CartItem } from '@/types';

export async function fetchCart(): Promise<Cart> {
  const { data } = await apiClient.get('/cart');
  return data.data;
}

export async function addToCart(productId: number, quantity: number, variantId?: number): Promise<Cart> {
  const { data } = await apiClient.post('/cart/items', { product_id: productId, quantity, variant_id: variantId });
  return data.data;
}

export async function updateCartItem(itemId: number, quantity: number): Promise<Cart> {
  const { data } = await apiClient.put(`/cart/items/${itemId}`, { quantity });
  return data.data;
}

export async function removeCartItem(itemId: number): Promise<Cart> {
  const { data } = await apiClient.delete(`/cart/items/${itemId}`);
  return data.data;
}

export async function applyCouponCode(code: string): Promise<Cart> {
  const { data } = await apiClient.post('/cart/coupon', { code });
  return data.data;
}
```

**Task 4.9.3** - Create Product query hooks

```typescript
// src/hooks/api/useProducts.ts
import { useQuery, useInfiniteQuery, useQueryClient } from '@tanstack/react-query';
import { fetchProducts, fetchProduct, fetchCategories, fetchBrands } from '@/lib/api/products';
import { ProductFilters } from '@/types';

// Query key factory
export const productKeys = {
  all: ['products'] as const,
  lists: () => [...productKeys.all, 'list'] as const,
  list: (filters: ProductFilters) => [...productKeys.lists(), filters] as const,
  details: () => [...productKeys.all, 'detail'] as const,
  detail: (slug: string) => [...productKeys.details(), slug] as const,
};

export function useProducts(filters: ProductFilters) {
  return useQuery({
    queryKey: productKeys.list(filters),
    queryFn: () => fetchProducts(filters),
    staleTime: 5 * 60 * 1000, // 5 minutes
    gcTime: 30 * 60 * 1000,   // 30 minutes
    placeholderData: (previousData) => previousData, // Keep previous data while fetching
  });
}

export function useProduct(slug: string) {
  return useQuery({
    queryKey: productKeys.detail(slug),
    queryFn: () => fetchProduct(slug),
    staleTime: 5 * 60 * 1000,
    enabled: !!slug,
  });
}

export function useCategories() {
  return useQuery({
    queryKey: ['categories'],
    queryFn: fetchCategories,
    staleTime: 30 * 60 * 1000, // Categories change rarely - 30min stale
    gcTime: 60 * 60 * 1000,
  });
}

export function useBrands() {
  return useQuery({
    queryKey: ['brands'],
    queryFn: fetchBrands,
    staleTime: 30 * 60 * 1000,
  });
}

// Prefetch product detail on card hover
export function usePrefetchProduct() {
  const queryClient = useQueryClient();

  return (slug: string) => {
    queryClient.prefetchQuery({
      queryKey: productKeys.detail(slug),
      queryFn: () => fetchProduct(slug),
      staleTime: 5 * 60 * 1000,
    });
  };
}
```

**Task 4.9.4** - Create Search query hooks

```typescript
// src/hooks/api/useSearch.ts
import { useQuery } from '@tanstack/react-query';
import { searchProducts, fetchAutoComplete } from '@/lib/api/products';

export function useSearch(query: string) {
  return useQuery({
    queryKey: ['search', query],
    queryFn: () => searchProducts(query),
    enabled: query.length >= 2,
    staleTime: 2 * 60 * 1000, // 2 minutes for search results
  });
}

export function useAutoComplete(query: string) {
  return useQuery({
    queryKey: ['autocomplete', query],
    queryFn: () => fetchAutoComplete(query),
    enabled: query.length >= 2,
    staleTime: 60 * 1000, // 1 minute for autocomplete
    gcTime: 5 * 60 * 1000,
  });
}
```

**Task 4.9.5** - Create Cart mutation hooks with optimistic updates

```typescript
// src/hooks/api/useCartMutations.ts
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { addToCart, updateCartItem, removeCartItem, applyCouponCode } from '@/lib/api/cart';
import { Cart } from '@/types';
import { useCartStore } from '@/store/cartStore';

export function useAddToCart() {
  const queryClient = useQueryClient();
  const addItemLocal = useCartStore((s) => s.addItem);

  return useMutation({
    mutationFn: ({ productId, quantity, variantId }: { productId: number; quantity: number; variantId?: number }) =>
      addToCart(productId, quantity, variantId),
    onMutate: async ({ productId, quantity }) => {
      // Cancel outgoing cart queries
      await queryClient.cancelQueries({ queryKey: ['cart'] });
      // Snapshot previous cart
      const previousCart = queryClient.getQueryData<Cart>(['cart']);
      // Optimistic update via Zustand (immediate UI feedback)
      // The actual Zustand addItem is called in the component
      return { previousCart };
    },
    onError: (_err, _vars, context) => {
      // Rollback on error
      if (context?.previousCart) {
        queryClient.setQueryData(['cart'], context.previousCart);
      }
    },
    onSettled: () => {
      // Refetch cart to ensure consistency
      queryClient.invalidateQueries({ queryKey: ['cart'] });
    },
  });
}

export function useUpdateCartItem() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ itemId, quantity }: { itemId: number; quantity: number }) =>
      updateCartItem(itemId, quantity),
    onMutate: async ({ itemId, quantity }) => {
      await queryClient.cancelQueries({ queryKey: ['cart'] });
      const previousCart = queryClient.getQueryData<Cart>(['cart']);
      // Optimistic: update local Zustand store immediately
      useCartStore.getState().updateQuantity(itemId, quantity);
      return { previousCart };
    },
    onError: (_err, _vars, context) => {
      if (context?.previousCart) {
        queryClient.setQueryData(['cart'], context.previousCart);
      }
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ['cart'] });
    },
  });
}

export function useRemoveFromCart() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (itemId: number) => removeCartItem(itemId),
    onMutate: async (itemId) => {
      await queryClient.cancelQueries({ queryKey: ['cart'] });
      const previousCart = queryClient.getQueryData<Cart>(['cart']);
      useCartStore.getState().removeItem(itemId);
      return { previousCart };
    },
    onError: (_err, _vars, context) => {
      if (context?.previousCart) {
        queryClient.setQueryData(['cart'], context.previousCart);
      }
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ['cart'] });
    },
  });
}

export function useApplyCoupon() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (code: string) => applyCouponCode(code),
    onSuccess: (updatedCart) => {
      queryClient.setQueryData(['cart'], updatedCart);
    },
  });
}
```

**Task 4.9.6** - Create QueryClient error boundary component

```typescript
// src/components/common/QueryErrorBoundary.tsx
'use client';

import { QueryErrorResetBoundary } from '@tanstack/react-query';
import { ErrorBoundary } from 'react-error-boundary';
import { Button } from '@/components/ui/button';

interface ErrorFallbackProps {
  error: Error;
  resetErrorBoundary: () => void;
}

function ErrorFallback({ error, resetErrorBoundary }: ErrorFallbackProps) {
  return (
    <div className="text-center py-12">
      <p className="text-error-600 font-medium mb-2">Something went wrong</p>
      <p className="text-gray-500 text-sm mb-4">{error.message}</p>
      <Button onClick={resetErrorBoundary} variant="outline" className="min-h-[44px]">
        Try Again
      </Button>
    </div>
  );
}

export default function QueryErrorBoundary({ children }: { children: React.ReactNode }) {
  return (
    <QueryErrorResetBoundary>
      {({ reset }) => (
        <ErrorBoundary onReset={reset} FallbackComponent={ErrorFallback}>
          {children}
        </ErrorBoundary>
      )}
    </QueryErrorResetBoundary>
  );
}
```

> **Note:** Install `react-error-boundary`: `npm install react-error-boundary`

**Task 4.9.7** - Create barrel export for API hooks

```typescript
// src/hooks/api/index.ts
export { useProducts, useProduct, useCategories, useBrands, usePrefetchProduct, productKeys } from './useProducts';
export { useSearch, useAutoComplete } from './useSearch';
export { useAddToCart, useUpdateCartItem, useRemoveFromCart, useApplyCoupon } from './useCartMutations';
```

**Task 4.9.8** - Update Providers with QueryClient defaults

```typescript
// Update src/components/providers/Providers.tsx - QueryClient config
const [queryClient] = useState(
  () =>
    new QueryClient({
      defaultOptions: {
        queries: {
          staleTime: 5 * 60 * 1000,   // 5 minutes
          gcTime: 30 * 60 * 1000,     // 30 minutes garbage collection
          retry: 2,                    // Retry failed requests twice
          retryDelay: (attemptIndex) => Math.min(1000 * 2 ** attemptIndex, 30000),
          refetchOnWindowFocus: false,  // Avoid refetch on tab switch (3G bandwidth)
          refetchOnReconnect: true,     // Refetch when network reconnects
        },
        mutations: {
          retry: 1,
        },
      },
    })
);
```

**Technologies Used:**

- TanStack React Query 5.0+ (useQuery, useMutation, useQueryClient, useInfiniteQuery)
- Axios 1.6+ with interceptors for auth and error handling
- react-error-boundary for QueryErrorResetBoundary integration
- Optimistic updates pattern (onMutate snapshot, onError rollback, onSettled invalidate)

**Dependencies:** Milestones 4.1, 4.8 completed. Phase 3 Odoo API endpoints operational.

**Time Estimate:** 3 hours

**Success Criteria:**

- `useProducts(filters)` fetches and caches product list, shows stale data while refetching
- `useProduct(slug)` fetches single product detail with 5min staleTime
- `useCategories()` and `useBrands()` cache for 30min (rarely changing data)
- `useSearch(query)` fetches search results only when query >= 2 characters
- `useAutoComplete(query)` returns suggestions with 1min cache
- Cart mutations use optimistic updates: UI updates instantly, rolls back on API error
- `usePrefetchProduct()` prefetches product data on card hover (visible in DevTools Network)
- QueryClient retries failed requests twice with exponential backoff
- Error boundary shows "Try Again" button and resets query on click
- Request deduplication: multiple components calling `useProducts(sameFilters)` triggers only 1 API call

**Validation Steps:**

```bash
npm run dev
# 1. Open Network tab in DevTools
# 2. Visit /products - verify single API call to /api/v1/products
# 3. Navigate away and back to /products within 5min - verify NO new API call (cached)
# 4. Wait 5min, revisit - verify background refetch (stale-while-revalidate)
# 5. Add item to cart - verify immediate UI update (optimistic), then API call
# 6. Simulate API error (disconnect network) - verify optimistic rollback
# 7. Hover over ProductCard - verify prefetch request in Network tab
# 8. Type in search bar - verify autocomplete API call after 300ms debounce
# 9. Open React Query DevTools (if installed) - verify query cache entries
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **API calls returning 404/500:** Verify `NEXT_PUBLIC_API_BASE_URL` in `.env.local` matches the Odoo API endpoint from Phase 3. Check that the API server is running.
2. **Optimistic update not rolling back:** Ensure the `onError` handler restores the `previousCart` snapshot via `queryClient.setQueryData`. Verify `cancelQueries` is called in `onMutate`.
3. **Query not refetching on filter change:** The `queryKey` must include the filters object. Verify `productKeys.list(filters)` changes when filters change. TanStack Query uses deep comparison on keys.
4. **Prefetch not working on hover:** Ensure `usePrefetchProduct` is called as a function returned from the hook, not directly. The prefetch call should be in an `onMouseEnter` handler on the ProductCard link.
5. **react-error-boundary not installed:** Run `npm install react-error-boundary`. This is a separate package from React's built-in error boundaries.

---

### Milestone 4.10: Mobile Performance Optimization

**Objective:** Optimize the application for Bangladesh mobile users (80% traffic on 3G/4G networks, predominantly 375px viewport devices). Implement code splitting with dynamic imports, Next.js Image optimization (AVIF/WebP, responsive srcset, blur placeholder), bundle analysis targeting <200KB initial JS (gzipped), resource preloading for critical fonts and hero images, lazy loading below-fold content with IntersectionObserver, performance budget enforcement (FCP <1.8s, LCP <2.5s, CLS <0.1, TTI <3.5s), Lighthouse audit targeting >90 across Performance/Accessibility/SEO, simulated 3G testing, and Core Web Vitals monitoring with the web-vitals library.

**Tasks:**

**Task 4.10.1** - Implement code splitting with dynamic imports

```typescript
// src/app/page.tsx - Updated with dynamic imports for below-fold sections
import dynamic from 'next/dynamic';
import HeroBanner from '@/components/home/HeroBanner';
import FeaturedCategories from '@/components/home/FeaturedCategories';

// Lazy load below-fold components
const PromoBanners = dynamic(() => import('@/components/home/PromoBanners'), {
  loading: () => <div className="h-64 bg-gray-100 animate-pulse rounded-lg" />,
});
const BestsellersCarousel = dynamic(() => import('@/components/home/BestsellersCarousel'), {
  loading: () => <div className="h-80 bg-gray-100 animate-pulse rounded-lg" />,
});
const ShopByBrand = dynamic(() => import('@/components/home/ShopByBrand'), {
  loading: () => <div className="h-48 bg-gray-100 animate-pulse rounded-lg" />,
});
const Testimonials = dynamic(() => import('@/components/home/Testimonials'), {
  loading: () => <div className="h-64 bg-gray-100 animate-pulse rounded-lg" />,
});
const NewsletterSignup = dynamic(() => import('@/components/home/NewsletterSignup'), {
  loading: () => <div className="h-40 bg-gray-100 animate-pulse rounded-lg" />,
});

export default function HomePage() {
  return (
    <div>
      {/* Above the fold - loaded immediately */}
      <HeroBanner />
      <FeaturedCategories />
      {/* Below the fold - lazy loaded */}
      <PromoBanners />
      <BestsellersCarousel products={[]} />
      <ShopByBrand />
      <Testimonials />
      <NewsletterSignup />
    </div>
  );
}
```

**Task 4.10.2** - Create LazySection wrapper with IntersectionObserver

```typescript
// src/components/common/LazySection.tsx
'use client';

import { useRef, useState, useEffect, ReactNode } from 'react';

interface LazySectionProps {
  children: ReactNode;
  className?: string;
  rootMargin?: string;
  fallback?: ReactNode;
}

export default function LazySection({
  children,
  className = '',
  rootMargin = '200px',
  fallback,
}: LazySectionProps) {
  const ref = useRef<HTMLDivElement>(null);
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
          observer.disconnect();
        }
      },
      { rootMargin }
    );

    if (ref.current) observer.observe(ref.current);
    return () => observer.disconnect();
  }, [rootMargin]);

  return (
    <div ref={ref} className={className}>
      {isVisible ? children : (fallback || <div className="h-64 bg-gray-50" />)}
    </div>
  );
}
```

**Task 4.10.3** - Optimize images with Next.js Image best practices

```typescript
// src/components/common/OptimizedImage.tsx
'use client';

import Image, { ImageProps } from 'next/image';
import { useState } from 'react';

interface OptimizedImageProps extends Omit<ImageProps, 'onError'> {
  fallbackSrc?: string;
}

export default function OptimizedImage({
  fallbackSrc = '/images/placeholder.png',
  alt,
  ...props
}: OptimizedImageProps) {
  const [src, setSrc] = useState(props.src);
  const [isLoading, setIsLoading] = useState(true);

  return (
    <Image
      {...props}
      src={src}
      alt={alt}
      onLoad={() => setIsLoading(false)}
      onError={() => setSrc(fallbackSrc)}
      placeholder="blur"
      blurDataURL="data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAYEBQYFBAYGBQYHBwYIChAKCgkJChQODwwQFxQYGBcUFhYaHSUfGhsjHBYWICwgIyYnKSopGR8tMC0oMCUoKSj/2wBDAQcHBwoIChMKChMoGhYaKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCj/wAARCAABAAEDASIAAhEBAxEB/8QAFAABAAAAAAAAAAAAAAAAAAAACf/EABQQAQAAAAAAAAAAAAAAAAAAAAD/xAAVAQEBAAAAAAAAAAAAAAAAAAAFBv/EABQRAQAAAAAAAAAAAAAAAAAAAAD/2gAMAwEAAhEDEQA/AKAAf//Z"
      className={`${props.className || ''} ${isLoading ? 'animate-pulse bg-gray-200' : ''}`}
    />
  );
}
```

**Task 4.10.4** - Configure bundle analyzer and analyze output

```javascript
// next.config.js - Updated with bundle analyzer
const withBundleAnalyzer = require('@next/bundle-analyzer')({
  enabled: process.env.ANALYZE === 'true',
});

/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    formats: ['image/avif', 'image/webp'],
    deviceSizes: [375, 640, 768, 1024, 1440],
    imageSizes: [16, 32, 48, 64, 96, 128, 256],
    remotePatterns: [
      {
        protocol: 'http',
        hostname: 'localhost',
        port: '8069',
        pathname: '/web/image/**',
      },
    ],
  },
  experimental: {
    optimizeCss: true,
  },
  // Compress output
  compress: true,
  // Minimize in production
  swcMinify: true,
};

module.exports = withBundleAnalyzer(nextConfig);
```

```bash
# Run bundle analysis
ANALYZE=true npm run build
# Opens browser with interactive treemap showing bundle sizes
# Target: <200KB initial JS (gzipped) for first page load
```

**Task 4.10.5** - Add resource preloading for critical assets

```typescript
// src/app/layout.tsx - Add preload links in head
// Add inside the <html> tag, before <body>:
<head>
  {/* Preload critical fonts */}
  <link
    rel="preload"
    href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
    as="style"
  />
  <link
    rel="preload"
    href="https://fonts.googleapis.com/css2?family=Noto+Sans+Bengali:wght@400;500;600;700&display=swap"
    as="style"
  />
  {/* Preload hero image for LCP */}
  <link
    rel="preload"
    as="image"
    href="/images/hero-slide-1.jpg"
    type="image/jpeg"
  />
  {/* DNS prefetch for API domain */}
  <link rel="dns-prefetch" href="//localhost:8069" />
  <link rel="preconnect" href="http://localhost:8069" crossOrigin="anonymous" />
</head>
```

**Task 4.10.6** - Set up Core Web Vitals monitoring with web-vitals

```bash
npm install web-vitals
```

```typescript
// src/lib/utils/web-vitals.ts
import { onCLS, onFCP, onLCP, onTTFB, onINP, Metric } from 'web-vitals';

function sendToAnalytics(metric: Metric): void {
  // Send to GA4
  if (typeof window !== 'undefined' && (window as { gtag?: Function }).gtag) {
    (window as { gtag?: Function }).gtag?.('event', metric.name, {
      value: Math.round(metric.name === 'CLS' ? metric.value * 1000 : metric.value),
      event_category: 'Web Vitals',
      event_label: metric.id,
      non_interaction: true,
    });
  }

  // Console log in development
  if (process.env.NODE_ENV === 'development') {
    console.warn(`[Web Vitals] ${metric.name}: ${metric.value.toFixed(2)}`);
  }
}

export function reportWebVitals(): void {
  onCLS(sendToAnalytics);    // Cumulative Layout Shift (target: <0.1)
  onFCP(sendToAnalytics);    // First Contentful Paint (target: <1.8s)
  onLCP(sendToAnalytics);    // Largest Contentful Paint (target: <2.5s)
  onTTFB(sendToAnalytics);   // Time to First Byte
  onINP(sendToAnalytics);    // Interaction to Next Paint (target: <200ms)
}
```

```typescript
// src/components/providers/WebVitalsReporter.tsx
'use client';

import { useEffect } from 'react';
import { reportWebVitals } from '@/lib/utils/web-vitals';

export default function WebVitalsReporter() {
  useEffect(() => {
    reportWebVitals();
  }, []);

  return null;
}
```

```typescript
// Add to src/components/providers/Providers.tsx:
import WebVitalsReporter from './WebVitalsReporter';

// Inside the return JSX, add:
<WebVitalsReporter />
```

**Task 4.10.7** - Create performance budget configuration

```json
// performance-budget.json (project root, for reference/CI)
{
  "budgets": [
    {
      "metric": "first-contentful-paint",
      "budget": 1800,
      "unit": "ms"
    },
    {
      "metric": "largest-contentful-paint",
      "budget": 2500,
      "unit": "ms"
    },
    {
      "metric": "cumulative-layout-shift",
      "budget": 0.1,
      "unit": "score"
    },
    {
      "metric": "time-to-interactive",
      "budget": 3500,
      "unit": "ms"
    },
    {
      "metric": "total-bundle-size",
      "budget": 200,
      "unit": "KB",
      "note": "gzipped initial JS"
    }
  ],
  "lighthouse": {
    "performance": 90,
    "accessibility": 90,
    "seo": 90,
    "best-practices": 85
  }
}
```

**Task 4.10.8** - Test on simulated 3G and run Lighthouse audit

```bash
# Step 1: Build production bundle
npm run build

# Step 2: Start production server
npm run start

# Step 3: Run Lighthouse from CLI
npx lighthouse http://localhost:3000 \
  --output=html \
  --output-path=./lighthouse-report.html \
  --chrome-flags="--headless" \
  --throttling.cpuSlowdownMultiplier=4 \
  --throttling.requestLatencyMs=150 \
  --throttling.downloadThroughputKbps=1500 \
  --throttling.uploadThroughputKbps=750 \
  --preset=desktop

# Step 4: Run Lighthouse for mobile (simulated 3G)
npx lighthouse http://localhost:3000 \
  --output=html \
  --output-path=./lighthouse-mobile-report.html \
  --chrome-flags="--headless" \
  --form-factor=mobile \
  --screenEmulation.width=375 \
  --screenEmulation.height=667

# Step 5: Manual Chrome DevTools testing
# 1. Open Chrome DevTools > Network tab
# 2. Select "Slow 3G" preset (1.5 Mbps download, 750 Kbps upload)
# 3. Hard refresh (Ctrl+Shift+R) and observe page load
# 4. Check Performance tab > Record page load
# 5. Verify FCP < 1.8s, LCP < 2.5s in the timeline
```

**Task 4.10.9** - Optimize Swiper.js and third-party imports

```typescript
// src/components/home/HeroBanner.tsx - Tree-shake Swiper modules
// GOOD: Import only needed modules
import { Swiper, SwiperSlide } from 'swiper/react';
import { Autoplay, Pagination } from 'swiper/modules';
import 'swiper/css';
import 'swiper/css/pagination';
// DO NOT import: 'swiper/css/bundle' (includes all CSS)
// DO NOT import: Navigation if arrows not shown on mobile
```

```typescript
// Dynamic import for react-zoom-pan-pinch (only needed on PDP)
// In src/components/products/ImageGallery.tsx:
import dynamic from 'next/dynamic';

const ZoomWrapper = dynamic(
  () => import('react-zoom-pan-pinch').then((mod) => mod.TransformWrapper),
  { ssr: false }
);
const ZoomComponent = dynamic(
  () => import('react-zoom-pan-pinch').then((mod) => mod.TransformComponent),
  { ssr: false }
);
```

**Task 4.10.10** - Add loading performance to globals.css

```css
/* Append to src/app/globals.css */

/* Reduce layout shift for images */
img { content-visibility: auto; }

/* Optimize font rendering */
@font-face { font-display: swap; }

/* Reduce motion for users who prefer it */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}

/* Print styles */
@media print {
  header, footer, nav, .no-print { display: none !important; }
  main { margin: 0; padding: 0; }
}
```

**Technologies Used:**

- Next.js dynamic imports (React.lazy + Suspense under the hood)
- Next.js Image component (AVIF/WebP, responsive srcset, blur placeholder)
- @next/bundle-analyzer for treemap visualization
- web-vitals 4.x library for CLS, FCP, LCP, TTFB, INP monitoring
- IntersectionObserver API for lazy loading below-fold sections
- Lighthouse CLI for automated performance audits
- Chrome DevTools throttling for simulated 3G testing

**Dependencies:** All milestones 4.1-4.9 completed

**Time Estimate:** 3 hours

**Success Criteria:**

- `npm run build` completes successfully with no warnings
- Bundle analysis shows initial JS < 200KB gzipped (run `ANALYZE=true npm run build`)
- Lighthouse mobile audit: Performance > 90, Accessibility > 90, SEO > 90
- FCP < 1.8s on simulated 3G (Chrome DevTools "Slow 3G" preset)
- LCP < 2.5s on simulated 3G
- CLS < 0.1 (no unexpected layout shifts)
- TTI < 3.5s on simulated 3G
- Below-fold components (Testimonials, Newsletter, ShopByBrand) load only when scrolled into view
- react-zoom-pan-pinch only loads on PDP route (not in homepage bundle)
- Web Vitals metrics logged to console in development, sent to GA4 in production
- All images served in AVIF/WebP format with responsive sizes

**Validation Steps:**

```bash
# Build and analyze
npm run build                          # Verify successful build
ANALYZE=true npm run build             # Open bundle treemap, check total < 200KB
npm run start                          # Start production server

# Lighthouse audit
npx lighthouse http://localhost:3000 --output=json --quiet | \
  node -e "const r=JSON.parse(require('fs').readFileSync('/dev/stdin','utf8')); \
  console.log('Performance:', r.categories.performance.score*100); \
  console.log('Accessibility:', r.categories.accessibility.score*100); \
  console.log('SEO:', r.categories.seo.score*100);"

# Manual checks:
# 1. Open DevTools > Network > Slow 3G > refresh homepage
# 2. Verify hero loads first, below-fold sections lazy load on scroll
# 3. Open DevTools > Console > check [Web Vitals] logs
# 4. Visit /product/[slug] > verify zoom library loads only here
# 5. Check all images in Network tab use avif or webp format
npm run type-check  # Zero errors
```

**Troubleshooting Tips:**

1. **Bundle size exceeds 200KB:** Run `ANALYZE=true npm run build` to identify large dependencies. Common culprits: importing entire icon libraries, Swiper full CSS bundle, or moment.js. Use tree-shaking and dynamic imports.
2. **LCP > 2.5s on 3G:** The hero image is usually the LCP element. Add `priority` prop to the hero `Image` component. Add `<link rel="preload">` for the hero image in layout.tsx. Ensure AVIF/WebP format is served.
3. **CLS > 0.1:** Common causes: images without explicit width/height, fonts loading late (FOIT/FOUT), dynamic content injected above the fold. Set `display: swap` on all fonts. Use `aspect-ratio` CSS on image containers.
4. **web-vitals not reporting:** Ensure `WebVitalsReporter` component is rendered inside Providers. The library only works in the browser (client-side). Check that `useEffect` fires by adding a console log.
5. **Dynamic imports cause flickering:** Add meaningful `loading` fallback components that match the approximate size of the lazy-loaded content. Use Skeleton components instead of empty divs.

---

## Phase 4 Completion Checklist

| # | Milestone | Hours | Status | Key Deliverable |
|---|-----------|-------|--------|-----------------|
| 4.1 | Design System & Component Library Setup | 4h | [ ] | Shadcn/ui + Tailwind theme + types + utils |
| 4.2 | Layout & Navigation | 4h | [ ] | Header + Footer + Breadcrumb + i18n EN/BN |
| 4.3 | Homepage Development | 5h | [ ] | Hero slider + Categories + Bestsellers + Newsletter |
| 4.4 | Product Listing Page (PLP) | 5h | [ ] | Product grid + Filters + Sort + Load More + SSR |
| 4.5 | Product Detail Page (PDP) | 5h | [ ] | Image zoom + Tabs + JSON-LD + Social share |
| 4.6 | Shopping Cart Page | 4h | [ ] | Cart items + Coupon + Summary + Mini cart |
| 4.7 | Search Functionality | 4h | [ ] | Autocomplete + Results page + History + Analytics |
| 4.8 | State Management (Zustand) | 3h | [ ] | Cart + Auth + UI + Wishlist stores + Persist |
| 4.9 | API Integration (TanStack Query) | 3h | [ ] | Product/Cart/Search hooks + Optimistic updates |
| 4.10 | Mobile Performance Optimization | 3h | [ ] | Code splitting + <200KB bundle + Lighthouse >90 |
| | **TOTAL** | **40h** | | |

### Final Validation Commands

```bash
# 1. Type safety
npm run type-check        # Must return: zero errors

# 2. Lint
npm run lint              # Must return: zero errors

# 3. Build
npm run build             # Must complete successfully

# 4. Bundle size
ANALYZE=true npm run build  # Initial JS < 200KB gzipped

# 5. Production server
npm run start             # Starts on localhost:3000

# 6. Lighthouse (after npm run start)
npx lighthouse http://localhost:3000 --preset=desktop --quiet
# Target: Performance > 90, Accessibility > 90, SEO > 90

# 7. Mobile viewport test
# Open Chrome DevTools > Toggle device toolbar > iPhone SE (375px)
# Verify all pages render correctly, tap targets 44x44px

# 8. Language toggle test
# Click BN toggle > verify all text switches to Bangla
# Click EN toggle > verify all text switches back to English

# 9. Cart persistence test
# Add items to cart > Refresh page > Verify items still present

# 10. Search test
# Type "Baby" in search > Verify autocomplete > Press Enter > Verify results page
```

---

## Next Steps: Phase 5 Preview

**Phase 5: User Authentication & Account Management** (Week 5, 40 hours)

Phase 5 builds upon the frontend foundation from Phase 4 to add:

- **5.1** - User registration form (email, phone, password) with Zod validation and OTP verification
- **5.2** - Login page with email/phone + password, "Remember Me", forgot password flow
- **5.3** - User account dashboard (/account) with order history, profile edit, address management
- **5.4** - Protected routes with Next.js middleware (redirect unauthenticated users to /login)
- **5.5** - Checkout flow: shipping address, delivery zone selection, payment method (bKash, Nagad, COD, Card)
- **5.6** - Order confirmation page with order summary and tracking number
- **5.7** - Wishlist page (/wishlist) using the Zustand wishlist store from Milestone 4.8
- **5.8** - JWT token management with refresh token rotation via Odoo API
- **5.9** - Social login integration (Facebook, Google) for quick sign-up
- **5.10** - Email/SMS notification preferences and user settings

**Prerequisites from Phase 4:**

- Auth store (Milestone 4.8) with login/logout/setUser actions
- Cart store with full CRUD (Milestone 4.8)
- TanStack Query API layer (Milestone 4.9) for all backend communication
- Layout with Header/Footer (Milestone 4.2) for consistent page structure
- React Hook Form + Zod (Milestone 4.1) for form validation patterns

---

*End of Phase 4: Next.js Frontend Foundation*
