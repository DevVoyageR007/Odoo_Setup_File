# Homepage Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-HPS-028  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Page Overview](#1-page-overview)
2. [Component Structure](#2-component-structure)
3. [Data Requirements](#3-data-requirements)
4. [Interactions](#4-interactions)

---

## 1. Page Overview

### 1.1 Purpose

The homepage serves as the primary entry point for the Smart Distribution e-commerce platform, showcasing featured products, categories, and promotions.

### 1.2 URL

`/`

### 1.3 Meta Information

```
Title: Smart Distribution - Premium FMCG Products in Bangladesh
Description: Your trusted source for premium baby care, household, and food products in Bangladesh.
```

---

## 2. Component Structure

### 2.1 Section Hierarchy

```
Homepage
├── Header
│   ├── Logo
│   ├── Navigation
│   ├── Search
│   ├── Cart Icon
│   └── User Menu
├── Hero Section
│   ├── Carousel (3-5 slides)
│   ├── Promotional messaging
│   └── CTA Button
├── Featured Categories
│   └── Category Cards (4-6 items)
├── New Arrivals
│   └── Product Cards (4-8 items)
├── Promotional Banner
├── Best Sellers
│   └── Product Cards (4-8 items)
├── Trust Indicators
│   ├── Free Delivery
│   ├── Authentic Products
│   └── Easy Returns
└── Footer
```

### 2.2 Hero Carousel

```typescript
interface HeroSlide {
  id: string;
  title: string;
  subtitle: string;
  image: string;
  ctaText: string;
  ctaLink: string;
  backgroundColor?: string;
}

const heroSlides: HeroSlide[] = [
  {
    id: '1',
    title: 'Premium Baby Care Products',
    subtitle: 'Up to 40% off on Nannys Diapers',
    image: '/images/hero/baby-care.jpg',
    ctaText: 'Shop Now',
    ctaLink: '/categories/baby-care',
  },
  // ... more slides
];
```

### 2.3 Featured Categories

```typescript
interface FeaturedCategory {
  id: string;
  name: string;
  slug: string;
  image: string;
  productCount: number;
}

const featuredCategories: FeaturedCategory[] = [
  { id: '1', name: 'Baby Care', slug: 'baby-care', image: '/images/categories/baby.jpg', productCount: 45 },
  { id: '2', name: 'Household', slug: 'household', image: '/images/categories/household.jpg', productCount: 32 },
  { id: '3', name: 'Adult Care', slug: 'adult-care', image: '/images/categories/adult.jpg', productCount: 18 },
  { id: '4', name: 'Food & Beverage', slug: 'food-beverage', image: '/images/categories/food.jpg', productCount: 28 },
];
```

---

## 3. Data Requirements

### 3.1 API Endpoints

| Data | Endpoint | Cache |
|------|----------|-------|
| Hero Slides | GET /api/content/hero | 1 hour |
| Featured Categories | GET /api/categories/featured | 1 hour |
| New Arrivals | GET /api/products/new | 15 min |
| Best Sellers | GET /api/products/bestsellers | 15 min |

### 3.2 Loading Strategy

```typescript
// Server Component for SEO
export default async function HomePage() {
  const [heroSlides, categories, newArrivals, bestSellers] = await Promise.all([
    getHeroSlides(),
    getFeaturedCategories(),
    getNewArrivals(),
    getBestSellers(),
  ]);

  return (
    <>
      <HeroSection slides={heroSlides} />
      <FeaturedCategories categories={categories} />
      <NewArrivals products={newArrivals} />
      <PromotionalBanner />
      <BestSellers products={bestSellers} />
    </>
  );
}
```

---

## 4. Interactions

### 4.1 Hero Carousel

```
Features:
├── Auto-play every 5 seconds
├── Manual navigation (dots/arrows)
├── Swipe on mobile
├── Pause on hover
└── Keyboard navigation (arrows)
```

### 4.2 Product Cards

```
Interactions:
├── Hover: Image zoom, shadow
├── Click: Navigate to product
├── Quick add: Add to cart modal
└── Wishlist: Heart toggle
```
