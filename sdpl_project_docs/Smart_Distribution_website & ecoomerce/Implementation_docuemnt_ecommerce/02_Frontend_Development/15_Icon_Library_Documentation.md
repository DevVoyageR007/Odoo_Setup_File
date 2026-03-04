# Icon Library Documentation

## Smart Distribution E-Commerce Platform

**Document ID:** FED-ILD-015  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Icon System Overview](#1-icon-system-overview)
2. [Lucide Icons](#2-lucide-icons)
3. [Icon Categories](#3-icon-categories)
4. [Icon Usage](#4-icon-usage)
5. [Custom Icons](#5-custom-icons)
6. [Implementation](#6-implementation)

---

## 1. Icon System Overview

### 1.1 Icon Library Choice

**Primary Library**: Lucide React
- Clean, modern design
- Consistent stroke width
- Tree-shakeable imports
- Active maintenance
- MIT License

### 1.2 Icon Specifications

| Property | Value |
|----------|-------|
| Style | Outlined |
| Stroke Width | 2px |
| Stroke Cap | Round |
| Stroke Join | Round |
| Grid | 24x24px |
| Viewbox | 0 0 24 24 |

---

## 2. Lucide Icons

### 2.1 Installation

```bash
npm install lucide-react
```

### 2.2 Basic Usage

```typescript
import { ShoppingCart, User, Search, Heart } from 'lucide-react';

// Basic icon
<ShoppingCart />

// With size
<ShoppingCart size={24} />

// With custom styling
<ShoppingCart className="h-6 w-6 text-blue-500" />

// With stroke width
<ShoppingCart strokeWidth={1.5} />
```

---

## 3. Icon Categories

### 3.1 Navigation Icons

```typescript
import {
  Home,           // Homepage
  Search,         // Search
  Menu,           // Navigation menu
  ChevronLeft,    // Back
  ChevronRight,   // Forward
  ChevronDown,    // Expand
  ChevronUp,      // Collapse
  ArrowLeft,      // Previous
  ArrowRight,     // Next
  X,              // Close
  User,           // Account
  ShoppingCart,   // Cart
  Heart,          // Wishlist
  Bell,           // Notifications
} from 'lucide-react';
```

### 3.2 E-Commerce Icons

```typescript
import {
  ShoppingBag,    // Shopping
  Package,        // Orders
  Truck,          // Shipping
  CreditCard,     // Payment
  BadgePercent,   // Discount
  Tag,            // Price/Tag
  Star,           // Rating
  StarHalf,       // Half rating
  Filter,         // Filter
  SortAsc,        // Sort ascending
  SortDesc,       // Sort descending
  Grid3X3,        // Grid view
  List,           // List view
  Share2,         // Share
  Gift,           // Gift/Promo
} from 'lucide-react';
```

### 3.3 Action Icons

```typescript
import {
  Plus,           // Add
  Minus,          // Remove
  Trash2,         // Delete
  Edit,           // Edit
  Save,           // Save
  Copy,           // Copy
  Check,          // Success/Check
  XCircle,        // Error/Cancel
  AlertCircle,    // Warning
  Info,           // Information
  HelpCircle,     // Help
  RefreshCw,      // Refresh
  Loader2,        // Loading
  Download,       // Download
  Upload,         // Upload
} from 'lucide-react';
```

### 3.4 Product Category Icons

```typescript
import {
  Baby,           // Baby Care
  Home,           // Household
  Sparkles,       // Cleaning
  Utensils,       // Food & Beverage
  Coffee,         // Beverages
  Pill,           // Health/Pharmacy
  Smile,          // Oral Care
  Shirt,          // Clothing
  Watch,          // Accessories
} from 'lucide-react';
```

### 3.5 Account & Settings Icons

```typescript
import {
  User,           // Profile
  Settings,       // Settings
  MapPin,         // Address
  Phone,          // Contact
  Mail,           // Email
  Lock,           // Security
  LogOut,         // Logout
  FileText,       // Orders/Documents
  Clock,          // History
  Heart,          // Wishlist
  Map,            // Location
} from 'lucide-react';
```

### 3.6 Payment & Delivery Icons

```typescript
import {
  CreditCard,     // Card payment
  Wallet,         // Digital wallet
  Banknote,       // Cash
  Smartphone,     // Mobile payment
  Truck,          // Delivery
  Package,        // Package
  MapPin,         // Location
  CheckCircle2,   // Delivered
  Clock,          // Pending
} from 'lucide-react';
```

### 3.7 Social Icons

```typescript
import {
  Facebook,       // Facebook
  Instagram,      // Instagram
  Twitter,        // Twitter/X
  Youtube,        // YouTube
  Linkedin,       // LinkedIn
  MessageCircle,  // WhatsApp/Chat
  Share2,         // Share
  Send,           // Send
} from 'lucide-react';
```

---

## 4. Icon Usage

### 4.1 Icon Sizes

```typescript
// Standard sizes
const iconSizes = {
  xs: 14,     // Inline with text
  sm: 16,     // Buttons, compact UI
  md: 20,     // Navigation, cards
  lg: 24,     // Primary actions
  xl: 32,     // Feature highlights
  '2xl': 48,  // Empty states
};

// Usage
<ShoppingCart size={iconSizes.md} />
```

### 4.2 Icon with Text

```typescript
// Icon button with text
<Button>
  <ShoppingCart className="mr-2 h-4 w-4" />
  Add to Cart
</Button>

// Icon with label
<div className="flex items-center gap-2">
  <Truck className="h-5 w-5 text-green-500" />
  <span>Free Delivery</span>
</div>
```

### 4.3 Standalone Icon Buttons

```typescript
// Icon-only button with tooltip
<TooltipProvider>
  <Tooltip>
    <TooltipTrigger asChild>
      <Button variant="ghost" size="icon">
        <Heart className="h-5 w-5" />
      </Button>
    </TooltipTrigger>
    <TooltipContent>
      <p>Add to Wishlist</p>
    </TooltipContent>
  </Tooltip>
</TooltipProvider>
```

### 4.4 Icon States

```typescript
// Wishlist icon with state
function WishlistButton({ isWishlisted }: { isWishlisted: boolean }) {
  return (
    <Button variant="ghost" size="icon">
      <Heart 
        className={cn(
          "h-5 w-5 transition-colors",
          isWishlisted ? "fill-red-500 text-red-500" : "text-gray-500"
        )} 
      />
    </Button>
  );
}
```

### 4.5 Loading State

```typescript
// Loading button with spinning icon
<Button disabled>
  <Loader2 className="mr-2 h-4 w-4 animate-spin" />
  Loading...
</Button>
```

---

## 5. Custom Icons

### 5.1 Custom SVG Icons

```typescript
// components/icons/logo.tsx
export function LogoIcon({ className }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 40 40"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      className={className}
    >
      <rect width="40" height="40" rx="8" fill="#0066CC" />
      <path
        d="M12 20C12 15.5817 15.5817 12 20 12V12C24.4183 12 28 15.5817 28 20V28H12V20Z"
        fill="white"
      />
      <circle cx="20" cy="20" r="4" fill="#0066CC" />
    </svg>
  );
}
```

### 5.2 Payment Method Icons

```typescript
// components/icons/payment-methods.tsx
export function BkashIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 48 24" className={className}>
      {/* bKash logo SVG */}
    </svg>
  );
}

export function NagadIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 48 24" className={className}>
      {/* Nagad logo SVG */}
    </svg>
  );
}

export function SSLCommerzIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 48 24" className={className}>
      {/* SSLCommerz logo SVG */}
    </svg>
  );
}
```

### 5.3 Category Icons

```typescript
// components/icons/categories.tsx
export function BabyCareIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className}>
      <circle cx="12" cy="8" r="4" stroke="currentColor" strokeWidth="2" />
      <path d="M8 14C6 14 4 16 4 18V20H20V18C20 16 18 14 16 14" 
            stroke="currentColor" strokeWidth="2" />
    </svg>
  );
}

export function HouseholdIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className}>
      <path d="M3 12L12 3L21 12" stroke="currentColor" strokeWidth="2" />
      <path d="M5 10V20H19V10" stroke="currentColor" strokeWidth="2" />
    </svg>
  );
}
```

---

## 6. Implementation

### 6.1 Icon Component Wrapper

```typescript
// components/ui/icon.tsx
import { LucideIcon } from 'lucide-react';
import { cn } from '@/lib/utils';

interface IconProps {
  icon: LucideIcon;
  size?: 'xs' | 'sm' | 'md' | 'lg' | 'xl';
  className?: string;
}

const sizeMap = {
  xs: 'h-3.5 w-3.5',
  sm: 'h-4 w-4',
  md: 'h-5 w-5',
  lg: 'h-6 w-6',
  xl: 'h-8 w-8',
};

export function Icon({ icon: LucideIcon, size = 'md', className }: IconProps) {
  return (
    <LucideIcon className={cn(sizeMap[size], className)} />
  );
}

// Usage
import { ShoppingCart } from 'lucide-react';
<Icon icon={ShoppingCart} size="lg" className="text-blue-500" />
```

### 6.2 Dynamic Icons

```typescript
// components/ui/dynamic-icon.tsx
import * as Icons from 'lucide-react';
import { LucideIcon } from 'lucide-react';

interface DynamicIconProps {
  name: keyof typeof Icons;
  className?: string;
  size?: number;
}

export function DynamicIcon({ name, className, size = 24 }: DynamicIconProps) {
  const Icon = Icons[name] as LucideIcon;
  
  if (!Icon) {
    console.warn(`Icon "${name}" not found`);
    return null;
  }
  
  return <Icon className={className} size={size} />;
}

// Usage
<DynamicIcon name="ShoppingCart" size={24} />
```

### 6.3 Icon Index Export

```typescript
// components/icons/index.ts
// Re-export Lucide icons
export {
  Home,
  Search,
  ShoppingCart,
  User,
  Heart,
  // ... other icons
} from 'lucide-react';

// Export custom icons
export { LogoIcon } from './logo';
export { BkashIcon, NagadIcon } from './payment-methods';
export { BabyCareIcon, HouseholdIcon } from './categories';
```

---

## References

- [Lucide Icons](https://lucide.dev/)
- [Lucide React](https://lucide.dev/guide/packages/lucide-react)
- [Icon Design Guidelines](https://material.io/design/iconography/system-icons.html)
