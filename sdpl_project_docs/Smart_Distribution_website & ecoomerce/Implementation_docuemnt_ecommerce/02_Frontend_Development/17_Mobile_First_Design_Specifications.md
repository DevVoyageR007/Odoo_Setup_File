# Mobile First Design Specifications

## Smart Distribution E-Commerce Platform

**Document ID:** FED-MFS-017  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Mobile First Philosophy](#1-mobile-first-philosophy)
2. [Mobile UX Patterns](#2-mobile-ux-patterns)
3. [Touch Interface Guidelines](#3-touch-interface-guidelines)
4. [Mobile Performance](#4-mobile-performance)
5. [Bangladesh Market Considerations](#5-bangladesh-market-considerations)

---

## 1. Mobile First Philosophy

### 1.1 Why Mobile First

- **80% of Bangladesh e-commerce traffic** is mobile
- **Primary device** for most users
- **3G/4G networks** require optimization
- **Lower-end devices** common in market

### 1.2 Design Approach

```
Mobile First Workflow
├── Start with mobile layout (320px)
├── Core content and functionality first
├── Progressive enhancement for larger screens
└── Optimize for touch and limited bandwidth
```

### 1.3 Key Principles

| Principle | Implementation |
|-----------|----------------|
| Content First | Prioritize essential content |
| Touch Native | Design for fingers, not cursors |
| Performance | Optimize for slower connections |
| Progressive | Add features as screen grows |
| Context Aware | Consider mobile usage patterns |

---

## 2. Mobile UX Patterns

### 2.1 Navigation Patterns

```
Mobile Navigation Structure
├── Fixed Bottom Bar (Tab Navigation)
│   ├── Home
│   ├── Categories
│   ├── Search
│   ├── Cart
│   └── Account
├── Hamburger Menu (Secondary navigation)
└── Contextual Navigation (In-page)
```

```typescript
// Mobile bottom navigation
export function MobileBottomNav() {
  const navItems = [
    { icon: Home, label: 'Home', href: '/' },
    { icon: Grid3X3, label: 'Categories', href: '/categories' },
    { icon: Search, label: 'Search', href: '/search' },
    { icon: ShoppingCart, label: 'Cart', href: '/cart' },
    { icon: User, label: 'Account', href: '/account' },
  ];

  return (
    <nav className="fixed bottom-0 left-0 right-0 bg-white border-t lg:hidden z-50">
      <div className="flex justify-around py-2">
        {navItems.map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className="flex flex-col items-center p-2 min-w-[64px]"
          >
            <item.icon className="h-6 w-6" />
            <span className="text-xs mt-1">{item.label}</span>
          </Link>
        ))}
      </div>
    </nav>
  );
}
```

### 2.2 Search Pattern

```typescript
// Mobile search with full-screen overlay
export function MobileSearch() {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <>
      <button onClick={() => setIsOpen(true)}>
        <Search className="h-6 w-6" />
      </button>
      
      {isOpen && (
        <div className="fixed inset-0 bg-white z-50">
          <div className="flex items-center p-4 border-b">
            <Search className="h-5 w-5 text-gray-400" />
            <input
              autoFocus
              placeholder="Search products..."
              className="flex-1 ml-3 outline-none"
            />
            <button onClick={() => setIsOpen(false)}>
              <X className="h-6 w-6" />
            </button>
          </div>
          <SearchSuggestions />
        </div>
      )}
    </>
  );
}
```

### 2.3 Product Listing Mobile

```typescript
// Mobile-optimized product grid
export function MobileProductGrid({ products }: { products: Product[] }) {
  return (
    <div className="grid grid-cols-2 gap-3">
      {products.map((product) => (
        <ProductCard 
          key={product.id} 
          product={product}
          compact  // Mobile-optimized variant
        />
      ))}
    </div>
  );
}

// Compact product card
function ProductCard({ product, compact }: { product: Product; compact?: boolean }) {
  return (
    <Card className="overflow-hidden">
      <div className="aspect-square relative">
        <Image
          src={product.image}
          alt={product.name}
          fill
          sizes="50vw"  // Mobile: 2 columns = 50vw each
          className="object-cover"
        />
      </div>
      
      <CardContent className="p-3">
        {/* Brand hidden on mobile to save space */}
        {!compact && (
          <p className="text-xs text-gray-500 uppercase">{product.brand}</p>
        )}
        
        {/* Single line title on mobile */}
        <h3 className={cn(
          "font-medium",
          compact ? "text-sm truncate" : "text-base"
        )}>
          {product.name}
        </h3>
        
        <p className="text-base font-bold mt-1">
          ৳{product.price}
        </p>
        
        {/* Icon-only button on mobile */}
        <Button size="sm" className="w-full mt-2">
          <ShoppingCart className="h-4 w-4" />
          <span className="hidden sm:inline ml-2">Add to Cart</span>
        </Button>
      </CardContent>
    </Card>
  );
}
```

### 2.4 Checkout Mobile Flow

```typescript
// Mobile checkout - step by step
export function MobileCheckout() {
  const [step, setStep] = useState<'shipping' | 'payment' | 'review'>('shipping');

  return (
    <div className="pb-20"> {/* Padding for fixed bottom bar */}
      <CheckoutProgress currentStep={step} />
      
      {step === 'shipping' && (
        <ShippingStep onNext={() => setStep('payment')} />
      )}
      {step === 'payment' && (
        <PaymentStep 
          onNext={() => setStep('review')} 
          onBack={() => setStep('shipping')}
        />
      )}
      {step === 'review' && (
        <ReviewStep onBack={() => setStep('payment')} />
      )}
      
      {/* Fixed bottom action bar */}
      <div className="fixed bottom-0 left-0 right-0 bg-white border-t p-4">
        <div className="flex justify-between items-center mb-2">
          <span className="text-gray-600">Total</span>
          <span className="text-xl font-bold">৳2,500</span>
        </div>
        <Button className="w-full">
          {step === 'review' ? 'Place Order' : 'Continue'}
        </Button>
      </div>
    </div>
  );
}
```

---

## 3. Touch Interface Guidelines

### 3.1 Touch Target Sizes

```css
/* Minimum touch targets */
.touch-target {
  min-height: 44px;
  min-width: 44px;
}

/* Button touch targets */
.btn {
  min-height: 44px;
  padding: 12px 24px;
}

/* Navigation items */
.nav-item {
  min-height: 44px;
  padding: 10px 16px;
}

/* Form inputs */
.input {
  min-height: 48px; /* Larger for easier tapping */
  padding: 12px 16px;
  font-size: 16px; /* Prevents zoom on iOS */
}

/* Checkboxes and radios */
.checkbox,
.radio {
  min-height: 44px;
  min-width: 44px;
}
```

### 3.2 Spacing for Touch

```css
/* Mobile touch-friendly spacing */
.mobile-spacing {
  --touch-spacing-xs: 8px;
  --touch-spacing-sm: 12px;
  --touch-spacing-md: 16px;
  --touch-spacing-lg: 24px;
}

/* List items need more spacing on mobile */
.list-item {
  padding: 16px;
  gap: 16px;
}

/* Card spacing */
.card-content {
  padding: 16px;
  gap: 12px;
}
```

### 3.3 Gesture Support

```typescript
// Swipe to delete (Cart items)
export function SwipeableCartItem({ item }: { item: CartItem }) {
  const [offset, setOffset] = useState(0);
  const { removeItem } = useCartStore();

  const handlers = useSwipeable({
    onSwiping: (e) => {
      if (e.dir === 'Left') {
        setOffset(Math.max(e.deltaX, -100));
      }
    },
    onSwipedLeft: () => {
      if (offset < -50) {
        removeItem(item.id);
      } else {
        setOffset(0);
      }
    },
    onSwipedRight: () => setOffset(0),
  });

  return (
    <div {...handlers} style={{ transform: `translateX(${offset}px)` }}>
      <CartItem item={item} />
    </div>
  );
}

// Pull to refresh
export function PullToRefresh({ onRefresh, children }: PullToRefreshProps) {
  const [refreshing, setRefreshing] = useState(false);
  const [pullDistance, setPullDistance] = useState(0);

  const handlers = useSwipeable({
    onSwiping: (e) => {
      if (e.dir === 'Down' && window.scrollY === 0) {
        setPullDistance(Math.min(e.deltaY, 100));
      }
    },
    onSwipedDown: async () => {
      if (pullDistance > 80) {
        setRefreshing(true);
        await onRefresh();
        setRefreshing(false);
      }
      setPullDistance(0);
    },
  });

  return (
    <div {...handlers} style={{ marginTop: pullDistance }}>
      {refreshing && <LoadingSpinner />}
      {children}
    </div>
  );
}
```

---

## 4. Mobile Performance

### 4.1 Image Optimization

```typescript
// Mobile-optimized images
<Image
  src={product.image}
  alt={product.name}
  width={400}
  height={400}
  quality={75}  // Lower quality for mobile
  sizes="(max-width: 640px) 50vw, 25vw"
  placeholder="blur"
  blurDataURL={product.blurDataUrl}
  loading="lazy"
/>
```

### 4.2 Code Splitting

```typescript
// Dynamic imports for mobile
const MobileFilterSheet = dynamic(
  () => import('./mobile-filter-sheet'),
  { ssr: false }
);

const ProductGallery = dynamic(
  () => import('./product-gallery'),
  { 
    loading: () => <ImageSkeleton />,
    ssr: false 
  }
);
```

### 4.3 Performance Budget

```
Mobile Performance Targets
├── First Contentful Paint: < 1.8s
├── Largest Contentful Paint: < 2.5s
├── Time to Interactive: < 3.8s
├── Total Blocking Time: < 200ms
├── Cumulative Layout Shift: < 0.1
├── Bundle Size (Initial): < 150KB
└── Image Size (Total): < 500KB per page
```

---

## 5. Bangladesh Market Considerations

### 5.1 Device Fragmentation

```
Common Devices in Bangladesh
├── Entry-level Android (2-3GB RAM)
├── Mid-range phones (4GB RAM)
├── Older iPhones (iPhone 8, X)
└── Chinese brands (Xiaomi, Realme, Tecno)

Considerations:
├── Limited processing power
├── Limited storage
├── Intermittent connectivity
└── Lower screen resolutions
```

### 5.2 Network Optimization

```typescript
// Network-aware loading
export function useNetworkStatus() {
  const [connection, setConnection] = useState('4g');

  useEffect(() => {
    if ('connection' in navigator) {
      const conn = (navigator as any).connection;
      setConnection(conn.effectiveType);
      
      conn.addEventListener('change', () => {
        setConnection(conn.effectiveType);
      });
    }
  }, []);

  return connection;
}

// Usage - reduce quality on slow connections
export function AdaptiveImage({ src, alt }: { src: string; alt: string }) {
  const connection = useNetworkStatus();
  const quality = connection === '4g' ? 75 : connection === '3g' ? 60 : 40;

  return (
    <Image
      src={src}
      alt={alt}
      quality={quality}
      // ... other props
    />
  );
}
```

### 5.3 Battery Considerations

```css
/* Reduce animations for battery saving */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}

/* Respect battery saver mode */
@media (prefers-reduced-motion: reduce) {
  .carousel {
    scroll-behavior: auto;
  }
}
```

### 5.4 Mobile-First Checklist

```
Mobile Implementation Checklist
├── Layout
│   ├── Touch targets minimum 44x44px
│   ├── Readable font sizes (14px minimum)
│   ├── Adequate spacing between elements
│   └── Single column layout where appropriate
├── Navigation
│   ├── Bottom navigation for primary actions
│   ├── Hamburger menu for secondary items
│   ├── Sticky headers/footers if needed
│   └── Back button always accessible
├── Forms
│   ├── Large input fields (48px height)
  │   ├── Proper input types (tel, email, number)
│   ├── Autocomplete enabled
│   └── Date pickers native where possible
├── Performance
│   ├── Images optimized and lazy loaded
│   ├── Code split by route
│   ├── Critical CSS inlined
│   └── Service worker for caching
└── UX
    ├── Pull to refresh
    ├── Swipe actions
    ├── Infinite scroll
    └── Skeleton screens
```

---

## References

- [Mobile First Design](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Responsive/Mobile_first)
- [Touch Target Guidelines](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html)
- [Web Vitals for Mobile](https://web.dev/vitals/)
