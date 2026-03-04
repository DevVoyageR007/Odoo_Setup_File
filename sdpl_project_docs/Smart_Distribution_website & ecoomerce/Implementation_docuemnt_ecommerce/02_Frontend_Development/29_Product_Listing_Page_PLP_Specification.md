# Product Listing Page (PLP) Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-PLP-029  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Page Overview](#1-page-overview)
2. [Component Structure](#2-component-structure)
3. [Filter System](#3-filter-system)
4. [Sorting & Pagination](#4-sorting--pagination)

---

## 1. Page Overview

### 1.1 Purpose

Display a filtered, sortable grid of products with faceted navigation.

### 1.2 URLs

```
/products                    # All products
/categories/{slug}           # Category-specific
/search?q={query}           # Search results
```

### 1.3 URL Parameters

```typescript
interface PLPQueryParams {
  category?: string;
  brand?: string[];
  price_min?: number;
  price_max?: number;
  rating?: number;
  sort?: 'popularity' | 'price_asc' | 'price_desc' | 'newest' | 'rating';
  page?: number;
  limit?: number;
}
```

---

## 2. Component Structure

### 2.1 Page Layout

```
PLP
├── Breadcrumb Navigation
├── Page Header
│   ├── Title + Result Count
│   └── Mobile Filter Toggle
├── Main Content
│   ├── Filter Sidebar (Desktop)
│   │   ├── Categories
│   │   ├── Price Range
│   │   ├── Brands
│   │   ├── Ratings
│   │   └── Availability
│   └── Product Grid
│       ├── Sort Dropdown
│       ├── View Toggle (Grid/List)
│       ├── Product Cards
│       └── Pagination
└── Recently Viewed
```

### 2.2 Product Grid

```typescript
// Grid configurations
const gridConfigs = {
  mobile: { columns: 2, gap: '12px' },
  tablet: { columns: 3, gap: '16px' },
  desktop: { columns: 4, gap: '24px' },
};
```

---

## 3. Filter System

### 3.1 Filter Types

```typescript
interface FilterConfig {
  categories: {
    type: 'checkbox';
    options: Category[];
  };
  price: {
    type: 'range';
    min: number;
    max: number;
    step: number;
  };
  brands: {
    type: 'checkbox';
    options: Brand[];
    searchEnabled: true;
  };
  rating: {
    type: 'radio';
    options: [4, 3, 2, 1];
  };
  availability: {
    type: 'checkbox';
    options: ['in_stock', 'out_of_stock'];
  };
}
```

### 3.2 URL State Sync

```typescript
// Filters sync with URL for shareable links
function useProductFilters() {
  const router = useRouter();
  const searchParams = useSearchParams();
  
  const updateFilter = (key: string, value: string) => {
    const params = new URLSearchParams(searchParams);
    params.set(key, value);
    router.push(`?${params.toString()}`);
  };
  
  return { filters: searchParams, updateFilter };
}
```

---

## 4. Sorting & Pagination

### 4.1 Sort Options

```typescript
const sortOptions = [
  { value: 'popularity', label: 'Best Sellers' },
  { value: 'newest', label: 'Newest First' },
  { value: 'price_asc', label: 'Price: Low to High' },
  { value: 'price_desc', label: 'Price: High to Low' },
  { value: 'rating', label: 'Highest Rated' },
];
```

### 4.2 Pagination

```typescript
interface PaginationConfig {
  pageSize: number;        // 24 products per page
  maxVisiblePages: number; // 5 page numbers
  showFirstLast: boolean;  // true
  showPrevNext: boolean;   // true
}
```
