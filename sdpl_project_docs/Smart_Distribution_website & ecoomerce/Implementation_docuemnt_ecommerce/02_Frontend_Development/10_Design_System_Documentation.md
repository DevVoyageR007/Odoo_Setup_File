# Design System Documentation

## Smart Distribution E-Commerce Platform

**Document ID:** FED-DSD-010  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Design System Team  
**Status:** Draft  

---

## Table of Contents

1. [Design System Overview](#1-design-system-overview)
2. [Design Tokens](#2-design-tokens)
3. [Components Library](#3-components-library)
4. [Patterns](#4-patterns)
5. [Layouts](#5-layouts)
6. [Accessibility](#6-accessibility)
7. [Implementation Guide](#7-implementation-guide)

---

## 1. Design System Overview

### 1.1 Purpose

The Smart Distribution Design System provides a unified visual language and component library for building consistent, accessible, and performant user interfaces across the e-commerce platform.

### 1.2 Principles

| Principle | Description |
|-----------|-------------|
| **Consistency** | Unified experience across all touchpoints |
| **Clarity** | Clear visual hierarchy and intuitive interactions |
| **Efficiency** | Reusable patterns that accelerate development |
| **Accessibility** | Inclusive design for all users |
| **Scalability** | System that grows with product needs |

### 1.3 Architecture

```
Design System
├── Foundations
│   ├── Colors
│   ├── Typography
│   ├── Spacing
│   ├── Shadows
│   └── Borders
├── Components
│   ├── Atoms (Buttons, Inputs)
│   ├── Molecules (Cards, Forms)
│   ├── Organisms (Headers, Footers)
│   └── Templates (Page Layouts)
├── Patterns
│   ├── Navigation
│   ├── Forms
│   ├── Feedback
│   └── Data Display
└── Guidelines
    ├── Accessibility
    ├── Responsive
    └── Content
```

---

## 2. Design Tokens

### 2.1 Color Tokens

```css
/* tokens/colors.css */
:root {
  /* Primary Colors */
  --color-primary-50: #E6F2FF;
  --color-primary-100: #CCE5FF;
  --color-primary-200: #99CBFF;
  --color-primary-300: #66B2FF;
  --color-primary-400: #3398FF;
  --color-primary-500: #0066CC;
  --color-primary-600: #0052A3;
  --color-primary-700: #003D7A;
  --color-primary-800: #002952;
  --color-primary-900: #001429;

  /* Accent Colors */
  --color-accent-50: #E6F7EF;
  --color-accent-100: #CCEFDF;
  --color-accent-500: #00A651;
  --color-accent-600: #008541;

  /* Neutral Colors */
  --color-neutral-50: #F9FAFB;
  --color-neutral-100: #F3F4F6;
  --color-neutral-200: #E5E7EB;
  --color-neutral-300: #D1D5DB;
  --color-neutral-400: #9CA3AF;
  --color-neutral-500: #6B7280;
  --color-neutral-600: #4B5563;
  --color-neutral-700: #374151;
  --color-neutral-800: #1F2937;
  --color-neutral-900: #111827;

  /* Semantic Colors */
  --color-success-500: #10B981;
  --color-warning-500: #F59E0B;
  --color-error-500: #EF4444;
  --color-info-500: #3B82F6;

  /* Aliases */
  --color-background: var(--color-neutral-50);
  --color-text-primary: var(--color-neutral-900);
  --color-text-secondary: var(--color-neutral-600);
  --color-text-tertiary: var(--color-neutral-500);
  --color-border: var(--color-neutral-200);
}
```

### 2.2 Typography Tokens

```css
/* tokens/typography.css */
:root {
  /* Font Family */
  --font-family-base: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-family-mono: 'JetBrains Mono', 'Fira Code', monospace;

  /* Font Sizes */
  --font-size-xs: 0.75rem;    /* 12px */
  --font-size-sm: 0.875rem;   /* 14px */
  --font-size-base: 1rem;     /* 16px */
  --font-size-lg: 1.125rem;   /* 18px */
  --font-size-xl: 1.25rem;    /* 20px */
  --font-size-2xl: 1.5rem;    /* 24px */
  --font-size-3xl: 2rem;      /* 32px */
  --font-size-4xl: 2.5rem;    /* 40px */

  /* Font Weights */
  --font-weight-normal: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;

  /* Line Heights */
  --line-height-tight: 1.25;
  --line-height-normal: 1.5;
  --line-height-relaxed: 1.75;

  /* Letter Spacing */
  --letter-spacing-tight: -0.02em;
  --letter-spacing-normal: 0;
  --letter-spacing-wide: 0.05em;
}
```

### 2.3 Spacing Tokens

```css
/* tokens/spacing.css */
:root {
  --space-0: 0;
  --space-1: 0.25rem;   /* 4px */
  --space-2: 0.5rem;    /* 8px */
  --space-3: 0.75rem;   /* 12px */
  --space-4: 1rem;      /* 16px */
  --space-5: 1.25rem;   /* 20px */
  --space-6: 1.5rem;    /* 24px */
  --space-8: 2rem;      /* 32px */
  --space-10: 2.5rem;   /* 40px */
  --space-12: 3rem;     /* 48px */
  --space-16: 4rem;     /* 64px */
  --space-20: 5rem;     /* 80px */
  --space-24: 6rem;     /* 96px */
}
```

### 2.4 Shadow Tokens

```css
/* tokens/shadows.css */
:root {
  --shadow-xs: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  --shadow-sm: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1);
  --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
  --shadow-inner: inset 0 2px 4px 0 rgba(0, 0, 0, 0.05);
}
```

### 2.5 Border Radius Tokens

```css
/* tokens/borders.css */
:root {
  --radius-none: 0;
  --radius-sm: 0.25rem;   /* 4px */
  --radius-md: 0.375rem;  /* 6px */
  --radius-lg: 0.5rem;    /* 8px */
  --radius-xl: 0.75rem;   /* 12px */
  --radius-2xl: 1rem;     /* 16px */
  --radius-full: 9999px;
}
```

### 2.6 Animation Tokens

```css
/* tokens/animations.css */
:root {
  /* Durations */
  --duration-instant: 0ms;
  --duration-fast: 150ms;
  --duration-normal: 250ms;
  --duration-slow: 350ms;
  --duration-slower: 500ms;

  /* Easings */
  --ease-linear: linear;
  --ease-in: cubic-bezier(0.4, 0, 1, 1);
  --ease-out: cubic-bezier(0, 0, 0.2, 1);
  --ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
  --ease-bounce: cubic-bezier(0.34, 1.56, 0.64, 1);

  /* Common Transitions */
  --transition-colors: color var(--duration-fast) var(--ease-in-out),
                       background-color var(--duration-fast) var(--ease-in-out),
                       border-color var(--duration-fast) var(--ease-in-out);
  --transition-transform: transform var(--duration-fast) var(--ease-in-out);
  --transition-opacity: opacity var(--duration-fast) var(--ease-in-out);
  --transition-all: all var(--duration-fast) var(--ease-in-out);
}
```

---

## 3. Components Library

### 3.1 Button Component

```typescript
// components/ui/button.tsx
import * as React from 'react';
import { cva, type VariantProps } from 'class-variance-authority';
import { cn } from '@/lib/utils';

const buttonVariants = cva(
  'inline-flex items-center justify-center whitespace-nowrap rounded-lg text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50',
  {
    variants: {
      variant: {
        primary: 
          'bg-[#0066CC] text-white hover:bg-[#0052A3] active:bg-[#003D7A]',
        secondary: 
          'bg-white text-[#0066CC] border border-[#0066CC] hover:bg-[#E6F2FF]',
        ghost: 
          'hover:bg-neutral-100',
        danger: 
          'bg-red-600 text-white hover:bg-red-700',
        success: 
          'bg-green-600 text-white hover:bg-green-700',
      },
      size: {
        sm: 'h-9 px-3 text-xs',
        md: 'h-11 px-4 text-sm',
        lg: 'h-12 px-6 text-base',
        icon: 'h-10 w-10',
      },
      fullWidth: {
        true: 'w-full',
      },
    },
    defaultVariants: {
      variant: 'primary',
      size: 'md',
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {
  isLoading?: boolean;
}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, fullWidth, isLoading, children, ...props }, ref) => {
    return (
      <button
        className={cn(buttonVariants({ variant, size, fullWidth, className }))}
        ref={ref}
        disabled={props.disabled || isLoading}
        {...props}
      >
        {isLoading && (
          <svg className="mr-2 h-4 w-4 animate-spin" viewBox="0 0 24 24">
            {/* Spinner SVG */}
          </svg>
        )}
        {children}
      </button>
    );
  }
);
Button.displayName = 'Button';

export { Button, buttonVariants };
```

### 3.2 Card Component

```typescript
// components/ui/card.tsx
import * as React from 'react';
import { cn } from '@/lib/utils';

const Card = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn(
      'rounded-xl border border-neutral-200 bg-white shadow-sm',
      className
    )}
    {...props}
  />
));
Card.displayName = 'Card';

const CardHeader = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex flex-col space-y-1.5 p-6', className)}
    {...props}
  />
));
CardHeader.displayName = 'CardHeader';

const CardTitle = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h3
    ref={ref}
    className={cn('font-semibold leading-none tracking-tight', className)}
    {...props}
  />
));
CardTitle.displayName = 'CardTitle';

const CardContent = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div ref={ref} className={cn('p-6 pt-0', className)} {...props} />
));
CardContent.displayName = 'CardContent';

const CardFooter = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex items-center p-6 pt-0', className)}
    {...props}
  />
));
CardFooter.displayName = 'CardFooter';

export { Card, CardHeader, CardTitle, CardContent, CardFooter };
```

### 3.3 Input Component

```typescript
// components/ui/input.tsx
import * as React from 'react';
import { cn } from '@/lib/utils';

export interface InputProps
  extends React.InputHTMLAttributes<HTMLInputElement> {
  error?: string;
  label?: string;
  helperText?: string;
}

const Input = React.forwardRef<HTMLInputElement, InputProps>(
  ({ className, type, error, label, helperText, ...props }, ref) => {
    return (
      <div className="w-full">
        {label && (
          <label className="mb-1.5 block text-sm font-medium text-neutral-700">
            {label}
            {props.required && <span className="text-red-500 ml-0.5">*</span>}
          </label>
        )}
        <input
          type={type}
          className={cn(
            'flex h-12 w-full rounded-lg border border-neutral-300 bg-white px-4 py-2 text-sm transition-colors',
            'placeholder:text-neutral-400',
            'focus:border-[#0066CC] focus:outline-none focus:ring-2 focus:ring-[#0066CC]/20',
            'disabled:cursor-not-allowed disabled:bg-neutral-100 disabled:text-neutral-500',
            error && 'border-red-500 focus:border-red-500 focus:ring-red-500/20',
            className
          )}
          ref={ref}
          {...props}
        />
        {error && (
          <p className="mt-1 text-sm text-red-500">{error}</p>
        )}
        {helperText && !error && (
          <p className="mt-1 text-sm text-neutral-500">{helperText}</p>
        )}
      </div>
    );
  }
);
Input.displayName = 'Input';

export { Input };
```

---

## 4. Patterns

### 4.1 Form Pattern

```typescript
// patterns/form-pattern.tsx
interface FormPatternProps {
  title: string;
  description?: string;
  children: React.ReactNode;
  onSubmit: (data: FormData) => void;
  submitLabel: string;
  cancelLabel?: string;
  onCancel?: () => void;
}

export function FormPattern({
  title,
  description,
  children,
  onSubmit,
  submitLabel,
  cancelLabel,
  onCancel,
}: FormPatternProps) {
  return (
    <Card className="max-w-2xl mx-auto">
      <CardHeader>
        <CardTitle>{title}</CardTitle>
        {description && (
          <p className="text-sm text-neutral-500">{description}</p>
        )}
      </CardHeader>
      <form onSubmit={onSubmit}>
        <CardContent className="space-y-4">
          {children}
        </CardContent>
        <CardFooter className="flex justify-end space-x-3">
          {cancelLabel && (
            <Button type="button" variant="ghost" onClick={onCancel}>
              {cancelLabel}
            </Button>
          )}
          <Button type="submit">{submitLabel}</Button>
        </CardFooter>
      </form>
    </Card>
  );
}
```

### 4.2 Empty State Pattern

```typescript
// patterns/empty-state.tsx
import { LucideIcon } from 'lucide-react';

interface EmptyStateProps {
  icon: LucideIcon;
  title: string;
  description: string;
  action?: {
    label: string;
    onClick: () => void;
  };
}

export function EmptyState({ icon: Icon, title, description, action }: EmptyStateProps) {
  return (
    <div className="flex flex-col items-center justify-center py-16 text-center">
      <div className="rounded-full bg-neutral-100 p-4 mb-4">
        <Icon className="h-8 w-8 text-neutral-400" />
      </div>
      <h3 className="text-lg font-semibold text-neutral-900 mb-1">{title}</h3>
      <p className="text-sm text-neutral-500 max-w-sm mb-6">{description}</p>
      {action && (
        <Button onClick={action.onClick}>{action.label}</Button>
      )}
    </div>
  );
}
```

---

## 5. Layouts

### 5.1 Container Layouts

```typescript
// layouts/container.tsx
import { cn } from '@/lib/utils';

interface ContainerProps {
  children: React.ReactNode;
  className?: string;
  size?: 'sm' | 'md' | 'lg' | 'xl' | 'full';
}

const containerSizes = {
  sm: 'max-w-3xl',
  md: 'max-w-4xl',
  lg: 'max-w-6xl',
  xl: 'max-w-7xl',
  full: 'max-w-none',
};

export function Container({ children, className, size = 'lg' }: ContainerProps) {
  return (
    <div
      className={cn(
        'mx-auto w-full px-4 sm:px-6 lg:px-8',
        containerSizes[size],
        className
      )}
    >
      {children}
    </div>
  );
}
```

### 5.2 Grid Layouts

```typescript
// layouts/grid.tsx
import { cn } from '@/lib/utils';

interface GridProps {
  children: React.ReactNode;
  className?: string;
  cols?: 1 | 2 | 3 | 4 | 5 | 6;
  gap?: 'none' | 'xs' | 'sm' | 'md' | 'lg' | 'xl';
}

const gridCols = {
  1: 'grid-cols-1',
  2: 'grid-cols-2',
  3: 'grid-cols-3',
  4: 'grid-cols-2 md:grid-cols-4',
  5: 'grid-cols-2 md:grid-cols-5',
  6: 'grid-cols-2 md:grid-cols-3 lg:grid-cols-6',
};

const gridGaps = {
  none: 'gap-0',
  xs: 'gap-2',
  sm: 'gap-4',
  md: 'gap-6',
  lg: 'gap-8',
  xl: 'gap-12',
};

export function Grid({ children, className, cols = 4, gap = 'md' }: GridProps) {
  return (
    <div className={cn('grid', gridCols[cols], gridGaps[gap], className)}>
      {children}
    </div>
  );
}
```

### 5.3 Stack Layout

```typescript
// layouts/stack.tsx
import { cn } from '@/lib/utils';

interface StackProps {
  children: React.ReactNode;
  className?: string;
  spacing?: 'none' | 'xs' | 'sm' | 'md' | 'lg' | 'xl';
  align?: 'start' | 'center' | 'end' | 'stretch';
  justify?: 'start' | 'center' | 'end' | 'between' | 'around';
}

const stackSpacing = {
  none: 'space-y-0',
  xs: 'space-y-2',
  sm: 'space-y-4',
  md: 'space-y-6',
  lg: 'space-y-8',
  xl: 'space-y-12',
};

export function Stack({
  children,
  className,
  spacing = 'md',
  align = 'stretch',
  justify = 'start',
}: StackProps) {
  return (
    <div
      className={cn(
        'flex flex-col',
        stackSpacing[spacing],
        align === 'start' && 'items-start',
        align === 'center' && 'items-center',
        align === 'end' && 'items-end',
        align === 'stretch' && 'items-stretch',
        className
      )}
    >
      {children}
    </div>
  );
}
```

---

## 6. Accessibility

### 6.1 Accessibility Standards

| Standard | Requirement | Implementation |
|----------|-------------|----------------|
| WCAG 2.1 AA | Minimum compliance | All components |
| Keyboard Navigation | Full keyboard support | Tab, Enter, Space, Arrow keys |
| Screen Reader | ARIA labels and roles | Descriptive labels |
| Color Contrast | 4.5:1 minimum | All text and UI |
| Focus Indicators | Visible focus states | 2px outline |

### 6.2 ARIA Patterns

```typescript
// accessibility/aria-patterns.tsx

// Accordion Pattern
export function Accordion({ items }: { items: AccordionItem[] }) {
  const [openIndex, setOpenIndex] = useState<number | null>(null);

  return (
    <div className="accordion">
      {items.map((item, index) => (
        <div key={index}>
          <button
            aria-expanded={openIndex === index}
            aria-controls={`accordion-content-${index}`}
            id={`accordion-header-${index}`}
            onClick={() => setOpenIndex(openIndex === index ? null : index)}
          >
            {item.title}
          </button>
          <div
            id={`accordion-content-${index}`}
            role="region"
            aria-labelledby={`accordion-header-${index}`}
            hidden={openIndex !== index}
          >
            {item.content}
          </div>
        </div>
      ))}
    </div>
  );
}

// Modal Pattern
export function Modal({ isOpen, onClose, title, children }: ModalProps) {
  const modalRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (isOpen) {
      modalRef.current?.focus();
      document.body.style.overflow = 'hidden';
    }
    return () => {
      document.body.style.overflow = 'unset';
    };
  }, [isOpen]);

  if (!isOpen) return null;

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby="modal-title"
      ref={modalRef}
      tabIndex={-1}
    >
      <h2 id="modal-title">{title}</h2>
      {children}
    </div>
  );
}
```

---

## 7. Implementation Guide

### 7.1 Component Usage

```typescript
// Example: Product Card Implementation
import { Card, CardHeader, CardContent, CardFooter } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';

export function ProductCard({ product }: { product: Product }) {
  return (
    <Card className="overflow-hidden">
      <CardHeader className="p-0 relative">
        <img 
          src={product.image} 
          alt={product.name}
          className="aspect-square object-cover"
        />
        {product.isNew && (
          <Badge className="absolute top-2 left-2">New</Badge>
        )}
      </CardHeader>
      <CardContent className="p-4">
        <p className="text-sm text-neutral-500">{product.brand}</p>
        <h3 className="font-medium text-neutral-900 truncate">
          {product.name}
        </h3>
        <div className="flex items-center mt-1">
          <StarRating rating={product.rating} />
          <span className="text-sm text-neutral-500 ml-1">
            ({product.reviewCount})
          </span>
        </div>
        <p className="text-lg font-bold text-neutral-900 mt-2">
          ৳{product.price}
        </p>
      </CardContent>
      <CardFooter className="p-4 pt-0">
        <Button fullWidth>Add to Cart</Button>
      </CardFooter>
    </Card>
  );
}
```

### 7.2 CSS Variables Setup

```css
/* globals.css */
@import 'tailwindcss/base';
@import 'tailwindcss/components';
@import 'tailwindcss/utilities';

@import './tokens/colors.css';
@import './tokens/typography.css';
@import './tokens/spacing.css';
@import './tokens/shadows.css';
@import './tokens/borders.css';
@import './tokens/animations.css';

@layer base {
  * {
    @apply border-neutral-200;
  }
  
  body {
    @apply bg-neutral-50 text-neutral-900 font-sans antialiased;
  }
}
```

---

## References

- [Design Tokens W3C](https://www.w3.org/community/design-tokens/)
- [Atomic Design](https://atomicdesign.bradfrost.com/)
- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
