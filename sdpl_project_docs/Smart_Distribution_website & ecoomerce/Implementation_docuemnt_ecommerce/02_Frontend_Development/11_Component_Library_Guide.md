# Component Library Guide

## Smart Distribution E-Commerce Platform

**Document ID:** FED-CLG-011  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Overview](#1-overview)
2. [shadcn/ui Components](#2-shadcnui-components)
3. [Custom Components](#3-custom-components)
4. [Component Usage Guidelines](#4-component-usage-guidelines)
5. [Component Development](#5-component-development)

---

## 1. Overview

This document provides comprehensive guidance on using and extending the component library for the Smart Distribution E-Commerce platform.

### 1.1 Component Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Base | shadcn/ui | Accessible, unstyled primitives |
| Theme | Tailwind CSS | Custom styling and theming |
| Custom | Internal Library | Domain-specific components |
| Icons | Lucide React | Consistent iconography |

### 1.2 Installation

```bash
# Initialize shadcn/ui
npx shadcn-ui@latest init

# Add components
npx shadcn-ui@latest add button card input select
npx shadcn-ui@latest add dialog dropdown-menu tabs
npx shadcn-ui@latest add badge avatar separator
n```

---

## 2. shadcn/ui Components

### 2.1 Available Components

```
UI Components (from shadcn/ui)
├── Accordion
├── Alert
├── AlertDialog
├── AspectRatio
├── Avatar
├── Badge
├── Breadcrumb
├── Button
├── Calendar
├── Card
├── Carousel
├── Checkbox
├── Collapsible
├── Combobox
├── Command
├── ContextMenu
├── Dialog
├── DropdownMenu
├── Form
├── HoverCard
├── Input
├── InputOTP
├── Label
├── Menubar
├── NavigationMenu
├── Pagination
├── Popover
├── Progress
├── RadioGroup
├── Resizable
├── ScrollArea
├── Select
├── Separator
├── Sheet
├── Skeleton
├── Slider
├── Sonner (Toast)
├── Switch
├── Table
├── Tabs
├── Textarea
├── Toast
├── Toggle
├── ToggleGroup
├── Tooltip
└── Drawer
```

### 2.2 Button Variants

```typescript
import { Button } from '@/components/ui/button';

// Primary (default)
<Button>Default Button</Button>

// Variants
<Button variant="default">Primary</Button>
<Button variant="secondary">Secondary</Button>
<Button variant="outline">Outline</Button>
<Button variant="ghost">Ghost</Button>
<Button variant="destructive">Destructive</Button>
<Button variant="link">Link</Button>

// Sizes
<Button size="sm">Small</Button>
<Button size="default">Default</Button>
<Button size="lg">Large</Button>
<Button size="icon"><Icon /></Button>

// States
<Button disabled>Disabled</Button>
<Button loading>Loading</Button>
```

### 2.3 Form Components

```typescript
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Textarea } from '@/components/ui/textarea';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Checkbox } from '@/components/ui/checkbox';
import { RadioGroup, RadioGroupItem } from '@/components/ui/radio-group';

// Input with Label
<div className="grid w-full max-w-sm items-center gap-1.5">
  <Label htmlFor="email">Email</Label>
  <Input type="email" id="email" placeholder="Email" />
</div>

// Select Dropdown
<Select>
  <SelectTrigger className="w-[180px]">
    <SelectValue placeholder="Select a city" />
  </SelectTrigger>
  <SelectContent>
    <SelectItem value="dhaka">Dhaka</SelectItem>
    <SelectItem value="chittagong">Chittagong</SelectItem>
    <SelectItem value="sylhet">Sylhet</SelectItem>
  </SelectContent>
</Select>

// Checkbox
<div className="flex items-center space-x-2">
  <Checkbox id="terms" />
  <Label htmlFor="terms">Accept terms and conditions</Label>
</div>

// Radio Group
<RadioGroup defaultValue="option-one">
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="option-one" id="option-one" />
    <Label htmlFor="option-one">Option One</Label>
  </div>
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="option-two" id="option-two" />
    <Label htmlFor="option-two">Option Two</Label>
  </div>
</RadioGroup>
```

### 2.4 Feedback Components

```typescript
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/alert';
import { Badge } from '@/components/ui/badge';
import { Skeleton } from '@/components/ui/skeleton';
import { toast } from 'sonner';

// Alert
<Alert>
  <AlertTitle>Heads up!</AlertTitle>
  <AlertDescription>
    You can add components to your app using the CLI.
  </AlertDescription>
</Alert>

<Alert variant="destructive">
  <AlertTitle>Error</AlertTitle>
  <AlertDescription>
    Your session has expired. Please log in again.
  </AlertDescription>
</Alert>

// Badge
<Badge>Default</Badge>
<Badge variant="secondary">Secondary</Badge>
<Badge variant="outline">Outline</Badge>
<Badge variant="destructive">Destructive</Badge>

// Skeleton Loading
<div className="space-y-2">
  <Skeleton className="h-4 w-[250px]" />
  <Skeleton className="h-4 w-[200px]" />
</div>

// Toast
<button onClick={() => toast('Event has been created')}>
  Show Toast
</button>

<button onClick={() => toast.success('Item added to cart')}>
  Success Toast
</button>

<button onClick={() => toast.error('Something went wrong')}>
  Error Toast
</button>
```

### 2.5 Overlay Components

```typescript
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '@/components/ui/dialog';
import {
  Sheet,
  SheetContent,
  SheetDescription,
  SheetHeader,
  SheetTitle,
  SheetTrigger,
} from '@/components/ui/sheet';

// Dialog
<Dialog>
  <DialogTrigger>Open Dialog</DialogTrigger>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Are you sure?</DialogTitle>
      <DialogDescription>
        This action cannot be undone.
      </DialogDescription>
    </DialogHeader>
  </DialogContent>
</Dialog>

// Sheet (Side Panel)
<Sheet>
  <SheetTrigger>Open Sheet</SheetTrigger>
  <SheetContent>
    <SheetHeader>
      <SheetTitle>Edit Profile</SheetTitle>
      <SheetDescription>
        Make changes to your profile here.
      </SheetDescription>
    </SheetHeader>
  </SheetContent>
</Sheet>
```

---

## 3. Custom Components

### 3.1 E-Commerce Components

```typescript
// components/products/product-card.tsx
import { Card, CardContent, CardFooter, CardHeader } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import Image from 'next/image';
import Link from 'next/link';
import { formatPrice } from '@/lib/utils';

interface ProductCardProps {
  product: {
    id: string;
    name: string;
    slug: string;
    brand: string;
    price: number;
    originalPrice?: number;
    image: string;
    rating: number;
    reviewCount: number;
    isNew?: boolean;
    discount?: number;
  };
}

export function ProductCard({ product }: ProductCardProps) {
  return (
    <Card className="group overflow-hidden">
      <CardHeader className="p-0 relative">
        <Link href={`/products/${product.slug}`}>
          <div className="aspect-square relative overflow-hidden bg-neutral-100">
            <Image
              src={product.image}
              alt={product.name}
              fill
              className="object-cover transition-transform group-hover:scale-105"
              sizes="(max-width: 768px) 50vw, 25vw"
            />
          </div>
        </Link>
        
        {product.isNew && (
          <Badge className="absolute top-2 left-2">New</Badge>
        )}
        
        {product.discount && (
          <Badge variant="destructive" className="absolute top-2 right-2">
            -{product.discount}%
          </Badge>
        )}
      </CardHeader>
      
      <CardContent className="p-4">
        <p className="text-sm text-neutral-500">{product.brand}</p>
        <Link href={`/products/${product.slug}`}>
          <h3 className="font-medium text-neutral-900 line-clamp-2 mt-1 group-hover:text-primary">
            {product.name}
          </h3>
        </Link>
        
        <div className="flex items-center mt-1">
          <StarRating rating={product.rating} size="sm" />
          <span className="text-xs text-neutral-500 ml-1">
            ({product.reviewCount})
          </span>
        </div>
        
        <div className="flex items-baseline gap-2 mt-2">
          <span className="text-lg font-bold text-neutral-900">
            {formatPrice(product.price)}
          </span>
          {product.originalPrice && (
            <span className="text-sm text-neutral-400 line-through">
              {formatPrice(product.originalPrice)}
            </span>
          )}
        </div>
      </CardContent>
      
      <CardFooter className="p-4 pt-0">
        <Button className="w-full" size="sm">
          Add to Cart
        </Button>
      </CardFooter>
    </Card>
  );
}
```

```typescript
// components/cart/cart-sheet.tsx
'use client';

import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from '@/components/ui/sheet';
import { Button } from '@/components/ui/button';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Separator } from '@/components/ui/separator';
import { ShoppingCart } from 'lucide-react';
import { useCartStore } from '@/stores/cart-store';
import Link from 'next/link';

export function CartSheet() {
  const { items, totalItems, totalPrice, isOpen, toggleCart, removeItem } = useCartStore();

  return (
    <Sheet open={isOpen} onOpenChange={toggleCart}>
      <SheetTrigger asChild>
        <Button variant="ghost" size="icon" className="relative">
          <ShoppingCart className="h-5 w-5" />
          {totalItems() > 0 && (
            <span className="absolute -top-1 -right-1 bg-primary text-primary-foreground text-xs rounded-full h-5 w-5 flex items-center justify-center">
              {totalItems()}
            </span>
          )}
        </Button>
      </SheetTrigger>
      
      <SheetContent className="w-full sm:max-w-lg">
        <SheetHeader>
          <SheetTitle>Shopping Cart ({totalItems()})</SheetTitle>
        </SheetHeader>
        
        {items.length === 0 ? (
          <div className="flex flex-col items-center justify-center h-[60vh]">
            <ShoppingCart className="h-12 w-12 text-neutral-300" />
            <p className="mt-4 text-neutral-500">Your cart is empty</p>
            <Button className="mt-4" onClick={toggleCart} asChild>
              <Link href="/products">Continue Shopping</Link>
            </Button>
          </div>
        ) : (
          <>
            <ScrollArea className="flex-1 h-[60vh] my-4">
              <div className="space-y-4">
                {items.map((item) => (
                  <CartItem 
                    key={item.id} 
                    item={item} 
                    onRemove={() => removeItem(item.productId)}
                  />
                ))}
              </div>
            </ScrollArea>
            
            <div className="space-y-4">
              <Separator />
              
              <div className="flex justify-between text-base font-medium">
                <span>Subtotal</span>
                <span>{formatPrice(totalPrice())}</span>
              </div>
              
              <p className="text-sm text-neutral-500">
                Shipping and taxes calculated at checkout.
              </p>
              
              <Button className="w-full" size="lg" asChild>
                <Link href="/checkout" onClick={toggleCart}>
                  Checkout
                </Link>
              </Button>
              
              <Button variant="outline" className="w-full" onClick={toggleCart}>
                Continue Shopping
              </Button>
            </div>
          </>
        )}
      </SheetContent>
    </Sheet>
  );
}
```

### 3.2 Rating Component

```typescript
// components/ui/star-rating.tsx
import { Star } from 'lucide-react';
import { cn } from '@/lib/utils';

interface StarRatingProps {
  rating: number;
  maxRating?: number;
  size?: 'sm' | 'md' | 'lg';
  className?: string;
}

const sizeClasses = {
  sm: 'h-3 w-3',
  md: 'h-4 w-4',
  lg: 'h-5 w-5',
};

export function StarRating({ 
  rating, 
  maxRating = 5, 
  size = 'md',
  className 
}: StarRatingProps) {
  return (
    <div className={cn('flex items-center gap-0.5', className)}>
      {Array.from({ length: maxRating }).map((_, index) => {
        const filled = index < Math.floor(rating);
        const partial = index === Math.floor(rating) && rating % 1 !== 0;
        
        return (
          <div key={index} className="relative">
            <Star 
              className={cn(
                sizeClasses[size],
                'text-neutral-200',
                filled && 'fill-yellow-400 text-yellow-400'
              )}
            />
            {partial && (
              <div 
                className="absolute inset-0 overflow-hidden" 
                style={{ width: `${(rating % 1) * 100}%` }}
              >
                <Star className={cn(sizeClasses[size], 'fill-yellow-400 text-yellow-400')} />
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}
```

---

## 4. Component Usage Guidelines

### 4.1 Do's and Don'ts

#### Buttons

| ✅ Do | ❌ Don't |
|-------|----------|
| Use primary for main actions | Use multiple primary buttons |
| Use destructive for delete | Use ghost for primary CTAs |
| Include loading state | Leave button without text |
| Use icon-only for familiar actions | Use icon-only for rare actions |

#### Forms

| ✅ Do | ❌ Don't |
|-------|----------|
| Show validation on blur | Validate only on submit |
| Use clear labels | Use placeholder as label |
| Group related fields | Create very long forms |
| Show password requirements | Hide validation rules |

#### Feedback

| ✅ Do | ❌ Don't |
|-------|----------|
| Use toast for non-blocking info | Use alert for everything |
| Provide clear error messages | Show technical errors |
| Use skeleton for loading | Show spinner on full page |
| Auto-dismiss success toasts | Require manual close |

### 4.2 Accessibility Guidelines

```typescript
// Always provide labels
<label htmlFor="email">Email Address</label>
<input id="email" type="email" />

// Use proper ARIA
<button aria-label="Close dialog" onClick={onClose}>
  <XIcon />
</button>

// Ensure keyboard navigation
<button onKeyDown={(e) => e.key === 'Enter' && handleClick()}>

// Maintain focus management
const modalRef = useRef<HTMLDivElement>(null);
useEffect(() => {
  modalRef.current?.focus();
}, []);
```

---

## 5. Component Development

### 5.1 Creating New Components

```typescript
// Step 1: Create component file
// components/ui/my-component.tsx

import * as React from 'react';
import { cn } from '@/lib/utils';

// Define props interface
export interface MyComponentProps {
  variant?: 'default' | 'primary' | 'secondary';
  size?: 'sm' | 'md' | 'lg';
  children: React.ReactNode;
  className?: string;
}

// Create component with forwardRef
const MyComponent = React.forwardRef<HTMLDivElement, MyComponentProps>(
  ({ variant = 'default', size = 'md', children, className, ...props }, ref) => {
    return (
      <div
        ref={ref}
        className={cn(
          'base-classes',
          variant === 'primary' && 'primary-classes',
          size === 'lg' && 'large-classes',
          className
        )}
        {...props}
      >
        {children}
      </div>
    );
  }
);
MyComponent.displayName = 'MyComponent';

export { MyComponent };

// Step 2: Export from index
// components/ui/index.ts
export { MyComponent } from './my-component';

// Step 3: Use in application
import { MyComponent } from '@/components/ui/my-component';
```

### 5.2 Component Testing

```typescript
// __tests__/components/ui/button.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { Button } from '@/components/ui/button';

describe('Button', () => {
  it('renders correctly', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByRole('button', { name: /click me/i })).toBeInTheDocument();
  });

  it('handles click events', () => {
    const handleClick = jest.fn();
    render(<Button onClick={handleClick}>Click me</Button>);
    fireEvent.click(screen.getByRole('button'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });

  it('is disabled when loading', () => {
    render(<Button loading>Loading</Button>);
    expect(screen.getByRole('button')).toBeDisabled();
  });
});
```

---

## References

- [shadcn/ui Documentation](https://ui.shadcn.com/)
- [Radix UI Primitives](https://www.radix-ui.com/)
- [Tailwind CSS Components](https://tailwindui.com/)
