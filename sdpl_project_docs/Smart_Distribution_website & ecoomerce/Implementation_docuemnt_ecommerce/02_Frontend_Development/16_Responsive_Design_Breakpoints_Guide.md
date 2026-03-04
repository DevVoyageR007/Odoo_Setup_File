# Responsive Design Breakpoints Guide

## Smart Distribution E-Commerce Platform

**Document ID:** FED-RDB-016  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Breakpoint System](#1-breakpoint-system)
2. [Device Targeting](#2-device-targeting)
3. [Layout Adaptations](#3-layout-adaptations)
4. [Component Behavior](#4-component-behavior)
5. [Implementation](#5-implementation)

---

## 1. Breakpoint System

### 1.1 Breakpoint Definitions

```
┌─────────────────────────────────────────────────────────────────┐
│                     BREAKPOINT SCALE                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Mobile First Approach                                           │
│                                                                  │
│  xs: 0px      ████████████████████████████████████████████████ │
│               ▲ Base styles (mobile first)                       │
│                                                                  │
│  sm: 640px    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│               ▲ Large phones, small tablets                      │
│                                                                  │
│  md: 768px    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│               ▲ Tablets, small laptops                           │
│                                                                  │
│  lg: 1024px   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│               ▲ Laptops, small desktops                          │
│                                                                  │
│  xl: 1280px   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│               ▲ Desktops                                         │
│                                                                  │
│  2xl: 1536px  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│               ▲ Large desktops                                   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Tailwind Configuration

```typescript
// tailwind.config.ts
import type { Config } from 'tailwindcss';

const config: Config = {
  theme: {
    screens: {
      'xs': '475px',
      'sm': '640px',
      'md': '768px',
      'lg': '1024px',
      'xl': '1280px',
      '2xl': '1536px',
    },
  },
};

export default config;
```

### 1.3 Breakpoint Usage

| Breakpoint | Min Width | CSS Usage | Target Devices |
|------------|-----------|-----------|----------------|
| Default | 0px | `class="text-sm"` | Mobile phones (320px-639px) |
| sm | 640px | `sm:text-base` | Large phones, small tablets |
| md | 768px | `md:text-lg` | Tablets (iPad Mini, portrait) |
| lg | 1024px | `lg:text-xl` | Tablets (iPad landscape), laptops |
| xl | 1280px | `xl:text-2xl` | Desktops |
| 2xl | 1536px | `2xl:text-3xl` | Large monitors |

---

## 2. Device Targeting

### 2.1 Device Categories

```
Mobile Devices (80% of traffic)
├── Small phones: 320px - 375px
├── Medium phones: 375px - 414px
└── Large phones: 414px - 639px

Tablet Devices (10% of traffic)
├── Small tablets: 640px - 768px
├── Standard tablets: 768px - 1024px
└── Large tablets: 1024px - 1200px

Desktop Devices (10% of traffic)
├── Small laptops: 1024px - 1280px
├── Standard desktops: 1280px - 1440px
├── Large desktops: 1440px - 1920px
└── Extra large: 1920px+
```

### 2.2 Common Device Reference

| Device | Width | Height | Breakpoint |
|--------|-------|--------|------------|
| iPhone SE | 375px | 667px | Default |
| iPhone 12/13/14 | 390px | 844px | Default |
| iPhone Pro Max | 430px | 932px | Default |
| Samsung S21 | 384px | 854px | Default |
| iPad Mini | 768px | 1024px | md |
| iPad Air/Pro | 820px | 1180px | md |
| iPad Pro 12.9 | 1024px | 1366px | lg |
| MacBook Air | 1280px | 800px | xl |
| MacBook Pro 14 | 1512px | 982px | 2xl |
| Desktop (Full HD) | 1920px | 1080px | 2xl |

---

## 3. Layout Adaptations

### 3.1 Grid System

```typescript
// Responsive grid columns
// Mobile: 2 columns
// Tablet: 3 columns
// Desktop: 4 columns

<div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
  {products.map(product => (
    <ProductCard key={product.id} product={product} />
  ))}
</div>

// Product Detail Page
// Mobile: Stacked
// Tablet+: Side by side
<div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
  <ProductGallery />
  <ProductInfo />
</div>

// Cart Page
// Mobile: Stacked
// Desktop: Two columns
<div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
  <div className="lg:col-span-2">
    <CartItems />
  </div>
  <div>
    <OrderSummary />
  </div>
</div>
```

### 3.2 Container Widths

```typescript
// Container component with responsive max-widths
const containerSizes = {
  sm: 'max-w-xl',      // 640px
  md: 'max-w-3xl',     // 768px
  lg: 'max-w-5xl',     // 1024px
  xl: 'max-w-7xl',     // 1280px
  full: 'max-w-none',  // 100%
};

// Usage
<div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  {/* Content */}
</div>

// Mobile: 16px padding
// Tablet+: 24px padding
// Desktop: 32px padding
```

### 3.3 Navigation Adaptations

```typescript
// Header navigation
// Mobile: Hamburger menu
// Desktop: Full horizontal navigation

export function Header() {
  return (
    <header>
      <div className="flex items-center justify-between">
        <Logo />
        
        {/* Desktop Navigation */}
        <nav className="hidden lg:flex items-center space-x-6">
          <NavLink href="/products">Products</NavLink>
          <NavLink href="/categories">Categories</NavLink>
          <NavLink href="/offers">Offers</NavLink>
        </nav>
        
        {/* Mobile Menu Button */}
        <button className="lg:hidden">
          <Menu className="h-6 w-6" />
        </button>
        
        <div className="flex items-center space-x-4">
          <SearchButton />
          <CartButton />
          <UserMenu />
        </div>
      </div>
      
      {/* Mobile Navigation Drawer */}
      <MobileNav className="lg:hidden" />
    </header>
  );
}
```

---

## 4. Component Behavior

### 4.1 Product Card

```typescript
// Product Card responsive behavior
function ProductCard({ product }: { product: Product }) {
  return (
    <Card className="group">
      {/* Image - consistent aspect ratio */}
      <div className="aspect-square relative">
        <Image
          src={product.image}
          alt={product.name}
          fill
          className="object-cover"
          sizes="(max-width: 640px) 50vw, (max-width: 1024px) 33vw, 25vw"
        />
      </div>
      
      {/* Content - adapts spacing */}
      <CardContent className="p-3 sm:p-4">
        {/* Brand - hide on very small screens */}
        <p className="hidden sm:block text-xs text-gray-500 uppercase">
          {product.brand}
        </p>
        
        {/* Title - truncate on mobile */}
        <h3 className="text-sm sm:text-base font-medium line-clamp-2">
          {product.name}
        </h3>
        
        {/* Rating - smaller on mobile */}
        <div className="flex items-center mt-1">
          <StarRating 
            rating={product.rating} 
            size="sm"
          />
          <span className="text-xs text-gray-500 ml-1 hidden sm:inline">
            ({product.reviewCount})
          </span>
        </div>
        
        {/* Price - always visible */}
        <p className="text-base sm:text-lg font-bold mt-2">
          ৳{product.price}
        </p>
        
        {/* Button - full width on mobile */}
        <Button 
          size="sm" 
          className="w-full mt-3 sm:mt-4"
        >
          <ShoppingCart className="h-4 w-4 sm:mr-2" />
          <span className="hidden sm:inline">Add to Cart</span>
        </Button>
      </CardContent>
    </Card>
  );
}
```

### 4.2 Typography Scale

```typescript
// Responsive typography
// Mobile: Smaller sizes
// Desktop: Larger sizes

function PageTitle({ children }: { children: React.ReactNode }) {
  return (
    <h1 className="text-2xl sm:text-3xl md:text-4xl font-bold">
      {children}
    </h1>
  );
}

function SectionTitle({ children }: { children: React.ReactNode }) {
  return (
    <h2 className="text-xl sm:text-2xl md:text-3xl font-semibold">
      {children}
    </h2>
  );
}

function BodyText({ children }: { children: React.ReactNode }) {
  return (
    <p className="text-sm sm:text-base leading-relaxed">
      {children}
    </p>
  );
}
```

### 4.3 Spacing Scale

```css
/* Responsive spacing using Tailwind */
.section {
  @apply py-8 sm:py-12 md:py-16 lg:py-20;
}

.container {
  @apply px-4 sm:px-6 lg:px-8;
}

.card-grid {
  @apply gap-3 sm:gap-4 lg:gap-6;
}

.stack {
  @apply space-y-3 sm:space-y-4 lg:space-y-6;
}
```

---

## 5. Implementation

### 5.1 Responsive Hooks

```typescript
// hooks/use-media-query.ts
import { useEffect, useState } from 'react';

export function useMediaQuery(query: string): boolean {
  const [matches, setMatches] = useState(false);

  useEffect(() => {
    const media = window.matchMedia(query);
    if (media.matches !== matches) {
      setMatches(media.matches);
    }
    const listener = () => setMatches(media.matches);
    media.addEventListener('change', listener);
    return () => media.removeEventListener('change', listener);
  }, [matches, query]);

  return matches;
}

// Usage
export function useIsMobile() {
  return useMediaQuery('(max-width: 767px)');
}

export function useIsTablet() {
  return useMediaQuery('(min-width: 768px) and (max-width: 1023px)');
}

export function useIsDesktop() {
  return useMediaQuery('(min-width: 1024px)');
}
```

### 5.2 Responsive Images

```typescript
// Next.js Image with responsive sizes
<Image
  src={product.image}
  alt={product.name}
  width={800}
  height={800}
  sizes="(max-width: 640px) 50vw, 
         (max-width: 1024px) 33vw, 
         25vw"
  className="object-cover"
/>

// Sizes explanation:
// - Mobile (<640px): Image takes 50% of viewport
// - Tablet (640-1024px): Image takes 33% of viewport
// - Desktop (>1024px): Image takes 25% of viewport
```

### 5.3 Mobile-First CSS

```css
/* Always write mobile-first styles */

/* Base (mobile) styles */
.product-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 0.75rem;
}

/* Tablet styles */
@media (min-width: 640px) {
  .product-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
  }
}

/* Desktop styles */
@media (min-width: 1024px) {
  .product-grid {
    grid-template-columns: repeat(4, 1fr);
    gap: 1.5rem;
  }
}
```

### 5.4 Testing Checklist

```
Responsive Testing Checklist
├── Mobile (375px)
│   ├── iPhone SE size
│   ├── Touch targets 44x44px
│   ├── Readable font sizes (min 14px)
│   └── No horizontal scroll
├── Tablet (768px)
│   ├── iPad Mini portrait
│   ├── Appropriate column counts
│   └── Touch-friendly spacing
├── Desktop (1440px)
│   ├── Full layout display
│   ├── Hover states work
│   └── Proper max-width containers
└── Large Desktop (1920px)
    ├── Content not too wide
    └── Proper centering
```

---

## References

- [Tailwind Responsive Design](https://tailwindcss.com/docs/responsive-design)
- [MDN Media Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Media_Queries)
- [Responsive Web Design Basics](https://web.dev/responsive-web-design-basics/)
