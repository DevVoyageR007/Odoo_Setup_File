# Product Listing Page (PLP) Specification

**Document ID:** FE-030  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Page Overview

### 1.1 Purpose

Display products within a category with filtering, sorting, and pagination capabilities.

### 1.2 Page URLs

- `/categories/{slug}` - Category page
- `/search?q={query}` - Search results
- `/deals` - Promotional products

---

## 2. Page Layout

### 2.1 Desktop Layout

```
┌─────────────────────────────────────────────────────────────┐
│  Header                                                      │
├─────────────────────────────────────────────────────────────┤
│  Breadcrumb: Home > Categories > Personal Care              │
│  Category Title                              256 Products   │
│  ─────────────────────────────────────────────────────────  │
│  ┌────────┬──────────────────────────────────────────────┐ │
│  │Filters │  Sort: [Featured ▼]    [Grid] [List]          │ │
│  │        │──────────────────────────────────────────────│ │
│  │Price   │                                                │ │
│  │Brand   │  ┌────┐ ┌────┐ ┌────┐ ┌────┐                │ │
│  │Rating  │  │ P1 │ │ P2 │ │ P3 │ │ P4 │                │ │
│  │        │  └────┘ └────┘ └────┘ └────┘                │ │
│  │        │                                                │ │
│  │        │  [1] [2] [3] ... [12]                        │ │
│  └────────┴──────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Mobile Layout

- Filters in bottom sheet/drawer
- Sort in dropdown
- 2-column product grid

---

## 3. Filtering System

### 3.1 Available Filters

| Filter | Type | Options |
|--------|------|---------|
| Price | Range slider | Min - Max |
| Brand | Checkbox list | Dynamic |
| Rating | Checkbox | 4+, 3+, 2+ |
| Availability | Toggle | In stock |
| Discount | Toggle | On sale |

### 3.2 Filter State

```tsx
interface FilterState {
  priceRange: [number, number];
  brands: string[];
  minRating: number | null;
  inStock: boolean;
  onSale: boolean;
}
```

---

## 4. Sorting Options

| Option | Value | Description |
|--------|-------|-------------|
| Featured | featured | Default, algorithm-based |
| Newest | newest | Recently added |
| Price: Low to High | price_asc | Price ascending |
| Price: High to Low | price_desc | Price descending |
| Best Rated | rating | Highest rated |
| Best Selling | popular | Sales volume |

---

## 5. Pagination

### 5.1 Infinite Scroll (Default)

- Load 20 products initially
- Load 20 more on scroll
- Show loading spinner at bottom

### 5.2 Traditional Pagination (Option)

- 24 products per page
- Page numbers + Previous/Next
- Jump to first/last

---

## 6. API Integration

### 6.1 Request

```typescript
GET /api/products?category=personal-care&sort=featured&page=1&limit=20&price_min=100&price_max=1000
```

### 6.2 Response

```typescript
interface ProductsResponse {
  products: Product[];
  total: number;
  hasMore: boolean;
  filters: {
    brands: string[];
    priceRange: { min: number; max: number };
  };
}
```

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial PLP spec |
