# Performance Optimization Guide - Frontend

**Document ID:** FE-024  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Performance Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| First Contentful Paint | < 1.5s | Lighthouse |
| Largest Contentful Paint | < 2.5s | Lighthouse |
| Time to Interactive | < 3.5s | Lighthouse |
| Cumulative Layout Shift | < 0.1 | Lighthouse |
| First Input Delay | < 100ms | Lighthouse |
| Speed Index | < 3s | Lighthouse |

---

## 2. Image Optimization

### 2.1 Next.js Image Component

```tsx
import Image from 'next/image';

// ✅ Good - responsive images
<Image
  src={product.image}
  alt={product.name}
  width={400}
  height={400}
  sizes="(max-width: 640px) 50vw, (max-width: 1024px) 33vw, 25vw"
  priority={index < 4} // Priority load above fold
  loading={index < 4 ? 'eager' : 'lazy'}
/>
```

### 2.2 Image Configuration

```javascript
// next.config.js
module.exports = {
  images: {
    formats: ['image/webp', 'image/avif'],
    deviceSizes: [640, 750, 828, 1080, 1200, 1920],
    imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
  },
};
```

---

## 3. Code Splitting

### 3.1 Dynamic Imports

```tsx
import dynamic from 'next/dynamic';

// Lazy load heavy components
const ProductReviews = dynamic(
  () => import('@/components/ProductReviews'),
  {
    loading: () => <ReviewsSkeleton />,
    ssr: false,
  }
);

// Lazy load third-party libraries
const Chart = dynamic(
  () => import('recharts').then(mod => mod.LineChart),
  { ssr: false }
);
```

### 3.2 Route-Based Splitting

```tsx
// Next.js automatically splits by route
// app/products/page.tsx - separate chunk
// app/cart/page.tsx - separate chunk
```

---

## 4. Caching Strategies

### 4.1 React Query Caching

```tsx
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5, // 5 minutes
      cacheTime: 1000 * 60 * 30, // 30 minutes
      refetchOnWindowFocus: false,
    },
  },
});
```

### 4.2 SWR for Real-time Data

```tsx
import useSWR from 'swr';

function useStock(productId: string) {
  return useSWR(
    `/api/products/${productId}/stock`,
    fetcher,
    { refreshInterval: 30000 } // Refresh every 30s
  );
}
```

---

## 5. Bundle Optimization

### 5.1 Tree Shaking

```tsx
// ✅ Good - import specific exports
import { debounce } from 'lodash-es';

// ❌ Bad - imports entire library
import _ from 'lodash';
```

### 5.2 Analyzing Bundle

```bash
# Analyze bundle size
npm run analyze

# Generate bundle report
ANALYZE=true npm run build
```

---

## 6. Network Optimization

### 6.1 Data Fetching

```tsx
// ✅ Good - parallel fetching
const [products, categories] = await Promise.all([
  fetchProducts(),
  fetchCategories(),
]);

// ✅ Good - streaming with Suspense
<Suspense fallback={<Skeleton />}>
  <ProductList />
</Suspense>
```

### 6.2 Prefetching

```tsx
// Prefetch on hover
const router = useRouter();

<Link
  href={`/products/${slug}`}
  onMouseEnter={() => router.prefetch(`/products/${slug}`)}
>
  {name}
</Link>
```

---

## 7. CSS Optimization

### 7.1 Tailwind Purging

```javascript
// tailwind.config.js
module.exports = {
  content: [
    './app/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
  ],
};
```

### 7.2 Critical CSS

```tsx
// Inline critical CSS
<style jsx global>{`
  /* Critical above-fold styles */
`}</style>
```

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial performance guide |
