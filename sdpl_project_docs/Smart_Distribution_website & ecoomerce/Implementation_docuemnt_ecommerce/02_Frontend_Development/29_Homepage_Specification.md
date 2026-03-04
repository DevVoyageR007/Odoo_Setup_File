# Homepage Specification

**Document ID:** FE-029  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Page Overview

### 1.1 Purpose

The homepage serves as the primary entry point for users, showcasing featured products, categories, and promotional content to drive engagement and conversion.

### 1.2 Page URL

`/` - Root path

### 1.3 Target Audience

- Primary: New visitors exploring the platform
- Secondary: Returning customers seeking deals/new arrivals

---

## 2. Page Sections

### 2.1 Section Order

| Order | Section | Purpose |
|-------|---------|---------|
| 1 | Announcement Bar | Promotions, important info |
| 2 | Header | Navigation, search, cart |
| 3 | Hero Banner | Featured promotion |
| 4 | Category Grid | Browse by category |
| 5 | Featured Products | Highlighted items |
| 6 | Promotional Banner | Special offers |
| 7 | New Arrivals | Recently added products |
| 8 | Trust Badges | Build confidence |
| 9 | Newsletter | Email capture |
| 10 | Footer | Links, info |

### 2.2 Hero Banner

```tsx
interface HeroBannerProps {
  title: string;
  subtitle: string;
  ctaText: string;
  ctaLink: string;
  backgroundImage: string;
  overlayColor?: string;
}
```

**Specifications:**
- Height: 400px desktop, 300px mobile
- Auto-rotate every 5 seconds (if multiple)
- Swipeable on mobile

### 2.3 Featured Products

```tsx
interface FeaturedProductsProps {
  title: string;
  products: Product[];
  limit?: number;
}
```

**Specifications:**
- Display: 4 products desktop, 2 mobile
- Loading: Skeleton placeholders
- Data: Fetched server-side, cached 1 hour

---

## 3. Data Requirements

### 3.1 API Endpoints

| Endpoint | Purpose | Cache |
|----------|---------|-------|
| GET /api/banners | Hero banners | 5 min |
| GET /api/categories | Category list | 1 hour |
| GET /api/products/featured | Featured products | 1 hour |
| GET /api/products/new | New arrivals | 15 min |

### 3.2 Loading States

```tsx
// Sequential loading priority
1. Hero Banner (immediate)
2. Categories (immediate)
3. Featured Products (with skeleton)
4. New Arrivals (lazy loaded)
```

---

## 4. SEO Requirements

```tsx
export const metadata: Metadata = {
  title: 'Smart Distribution - Premium FMCG Products in Bangladesh',
  description: 'Leading FMCG importer and distributor in Bangladesh. Quality products delivered to your doorstep with cash on delivery.',
  keywords: ['FMCG', 'Bangladesh', 'online shopping', 'grocery', 'personal care'],
  openGraph: {
    title: 'Smart Distribution - Premium FMCG Products',
    description: 'Quality products delivered to your doorstep',
    images: ['/og-homepage.jpg'],
  },
};
```

---

## 5. Performance Targets

| Metric | Target |
|--------|--------|
| TTFB | < 600ms |
| LCP | < 2.5s |
| CLS | < 0.1 |

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial homepage spec |
