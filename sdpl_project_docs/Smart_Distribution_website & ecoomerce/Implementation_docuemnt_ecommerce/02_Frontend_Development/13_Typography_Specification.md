# Typography Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-TPS-013  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Design Team  
**Status:** Draft  

---

## Table of Contents

1. [Typography System Overview](#1-typography-system-overview)
2. [Font Families](#2-font-families)
3. [Type Scale](#3-type-scale)
4. [Typography Patterns](#4-typography-patterns)
5. [Responsive Typography](#5-responsive-typography)
6. [Implementation](#6-implementation)

---

## 1. Typography System Overview

### 1.1 Design Goals

- **Readability**: Optimal reading experience across all devices
- **Hierarchy**: Clear visual distinction between content levels
- **Consistency**: Unified typographic language throughout
- **Performance**: Efficient font loading and rendering
- **Accessibility**: WCAG 2.1 compliant contrast and sizing

### 1.2 Typography Architecture

```
Typography System
├── Font Families
│   ├── Primary: Inter (UI, body, headings)
│   └── Monospace: JetBrains Mono (prices, codes)
├── Type Scale
│   ├── Display (48px)
│   ├── Headings (H1-H6)
│   ├── Body (Large, Base, Small)
│   └── UI Elements (Buttons, Captions)
├── Styling
│   ├── Weights (400-700)
│   ├── Line Heights (1.25-1.75)
│   └── Letter Spacing
└── Responsive
    ├── Mobile (base 14px)
    ├── Tablet (base 15px)
    └── Desktop (base 16px)
```

---

## 2. Font Families

### 2.1 Primary Font: Inter

```css
/* Font Stack */
--font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 
             'Helvetica Neue', Arial, 'Noto Sans', sans-serif;

/* Font Loading */
/* Using next/font for optimal loading */
import { Inter } from 'next/font/google';

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-inter',
});
```

**Why Inter:**
- Excellent screen readability
- Comprehensive character set (supports Bangla via fallback)
- Multiple weights (400-700)
- Optimized for UI design
- Open source (OFL license)

### 2.2 Monospace Font: JetBrains Mono

```css
/* Font Stack */
--font-mono: 'JetBrains Mono', 'Fira Code', 'Monaco', 'Consolas', monospace;

/* Use cases: */
/* - Prices and order numbers */
/* - Discount codes */
/* - Timestamps */
```

### 2.3 Fallback Strategy

```css
/* System font stack for optimal performance */
--font-system: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
               'Helvetica Neue', Arial, sans-serif;

/* Bangla support fallback */
--font-bangla: 'Noto Sans Bengali', 'Hind Siliguri', sans-serif;
```

---

## 3. Type Scale

### 3.1 Scale Definition

| Token | Size | Line Height | Letter Spacing | Weight | Usage |
|-------|------|-------------|----------------|--------|-------|
| display | 48px (3rem) | 56px (3.5rem) | -0.02em | 700 | Hero headlines |
| h1 | 40px (2.5rem) | 48px (3rem) | -0.02em | 700 | Page titles |
| h2 | 32px (2rem) | 40px (2.5rem) | -0.01em | 700 | Section headings |
| h3 | 24px (1.5rem) | 32px (2rem) | 0 | 600 | Subsections |
| h4 | 20px (1.25rem) | 28px (1.75rem) | 0 | 600 | Card titles |
| h5 | 18px (1.125rem) | 24px (1.5rem) | 0 | 600 | Small headings |
| h6 | 16px (1rem) | 24px (1.5rem) | 0 | 600 | Labels |
| body-lg | 18px (1.125rem) | 28px (1.75rem) | 0 | 400 | Lead text |
| body | 16px (1rem) | 24px (1.5rem) | 0 | 400 | Primary body |
| body-sm | 14px (0.875rem) | 20px (1.25rem) | 0 | 400 | Secondary text |
| caption | 12px (0.75rem) | 16px (1rem) | 0 | 400 | Metadata |
| overline | 12px (0.75rem) | 16px (1rem) | 0.1em | 500 | Labels, tags |

### 3.2 Tailwind Configuration

```typescript
// tailwind.config.ts
import type { Config } from 'tailwindcss';

const config: Config = {
  theme: {
    extend: {
      fontFamily: {
        sans: ['var(--font-inter)', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
      fontSize: {
        'display': ['3rem', { 
          lineHeight: '3.5rem', 
          letterSpacing: '-0.02em',
          fontWeight: '700'
        }],
        'h1': ['2.5rem', { 
          lineHeight: '3rem', 
          letterSpacing: '-0.02em',
          fontWeight: '700'
        }],
        'h2': ['2rem', { 
          lineHeight: '2.5rem', 
          letterSpacing: '-0.01em',
          fontWeight: '700'
        }],
        'h3': ['1.5rem', { 
          lineHeight: '2rem',
          fontWeight: '600'
        }],
        'h4': ['1.25rem', { 
          lineHeight: '1.75rem',
          fontWeight: '600'
        }],
        'h5': ['1.125rem', { 
          lineHeight: '1.5rem',
          fontWeight: '600'
        }],
        'body-lg': ['1.125rem', { lineHeight: '1.75rem' }],
        'body': ['1rem', { lineHeight: '1.5rem' }],
        'body-sm': ['0.875rem', { lineHeight: '1.25rem' }],
        'caption': ['0.75rem', { lineHeight: '1rem' }],
      },
    },
  },
};

export default config;
```

---

## 4. Typography Patterns

### 4.1 Heading Hierarchy

```typescript
// components/typography/heading.tsx
import { cn } from '@/lib/utils';

interface HeadingProps {
  as?: 'h1' | 'h2' | 'h3' | 'h4' | 'h5' | 'h6';
  size?: 'display' | 'h1' | 'h2' | 'h3' | 'h4' | 'h5' | 'h6';
  children: React.ReactNode;
  className?: string;
}

const sizeClasses = {
  display: 'text-display',
  h1: 'text-h1',
  h2: 'text-h2',
  h3: 'text-h3',
  h4: 'text-h4',
  h5: 'text-h5',
  h6: 'text-h6 font-semibold',
};

export function Heading({
  as: Component = 'h2',
  size = 'h2',
  children,
  className,
}: HeadingProps) {
  return (
    <Component className={cn(sizeClasses[size], className)}>
      {children}
    </Component>
  );
}

// Usage
<Heading as="h1" size="h1">Page Title</Heading>
<Heading as="h2" size="h2">Section Heading</Heading>
```

### 4.2 Text Styles

```typescript
// components/typography/text.tsx
import { cn } from '@/lib/utils';

interface TextProps {
  variant?: 'body-lg' | 'body' | 'body-sm' | 'caption';
  color?: 'primary' | 'secondary' | 'tertiary' | 'muted';
  weight?: 'normal' | 'medium' | 'semibold';
  children: React.ReactNode;
  className?: string;
}

const variantClasses = {
  'body-lg': 'text-body-lg',
  'body': 'text-body',
  'body-sm': 'text-body-sm',
  'caption': 'text-caption',
};

const colorClasses = {
  primary: 'text-neutral-900',
  secondary: 'text-neutral-700',
  tertiary: 'text-neutral-500',
  muted: 'text-neutral-400',
};

const weightClasses = {
  normal: 'font-normal',
  medium: 'font-medium',
  semibold: 'font-semibold',
};

export function Text({
  variant = 'body',
  color = 'primary',
  weight = 'normal',
  children,
  className,
}: TextProps) {
  return (
    <p className={cn(
      variantClasses[variant],
      colorClasses[color],
      weightClasses[weight],
      className
    )}>
      {children}
    </p>
  );
}
```

### 4.3 Price Display

```typescript
// components/typography/price.tsx
import { cn } from '@/lib/utils';

interface PriceProps {
  amount: number;
  currency?: 'BDT' | 'USD';
  originalAmount?: number;
  size?: 'sm' | 'md' | 'lg' | 'xl';
  className?: string;
}

const currencySymbols = {
  BDT: '৳',
  USD: '$',
};

const sizeClasses = {
  sm: 'text-sm',
  md: 'text-base',
  lg: 'text-lg font-semibold',
  xl: 'text-xl font-bold',
};

export function Price({
  amount,
  currency = 'BDT',
  originalAmount,
  size = 'md',
  className,
}: PriceProps) {
  const symbol = currencySymbols[currency];
  
  return (
    <div className={cn('flex items-baseline gap-2', className)}>
      <span className={cn('font-mono', sizeClasses[size])}>
        {symbol}{amount.toLocaleString()}
      </span>
      {originalAmount && (
        <span className="font-mono text-sm text-neutral-400 line-through">
          {symbol}{originalAmount.toLocaleString()}
        </span>
      )}
    </div>
  );
}
```

---

## 5. Responsive Typography

### 5.1 Fluid Type Scale

```css
/* globals.css */
@layer base {
  html {
    /* Fluid type scale using clamp */
    font-size: clamp(14px, 0.5vw + 13px, 16px);
  }
  
  h1 {
    font-size: clamp(2rem, 4vw + 1rem, 2.5rem);
  }
  
  h2 {
    font-size: clamp(1.5rem, 3vw + 0.5rem, 2rem);
  }
  
  h3 {
    font-size: clamp(1.25rem, 2vw + 0.5rem, 1.5rem);
  }
}
```

### 5.2 Breakpoint-Specific Styles

```typescript
// tailwind.config.ts breakpoints
screens: {
  'sm': '640px',   /* Mobile landscape */
  'md': '768px',   /* Tablet */
  'lg': '1024px',  /* Desktop */
  'xl': '1280px',  /* Large desktop */
  '2xl': '1536px', /* Extra large */
}

// Usage in components
<h1 className="text-2xl md:text-3xl lg:text-4xl">
  Responsive Heading
</h1>

<p className="text-sm md:text-base lg:text-lg">
  Responsive body text
</p>
```

---

## 6. Implementation

### 6.1 Global Styles

```css
/* app/globals.css */
@layer base {
  /* Font smoothing */
  html {
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
    text-rendering: optimizeLegibility;
  }
  
  /* Base styles */
  body {
    @apply font-sans text-body text-neutral-900;
  }
  
  /* Heading defaults */
  h1, h2, h3, h4, h5, h6 {
    @apply font-semibold text-neutral-900;
  }
  
  h1 { @apply text-h1; }
  h2 { @apply text-h2; }
  h3 { @apply text-h3; }
  h4 { @apply text-h4; }
  h5 { @apply text-h5; }
  h6 { @apply text-h6; }
  
  /* Link styles */
  a {
    @apply text-primary-600 hover:text-primary-700 transition-colors;
  }
}
```

### 6.2 Font Loading Strategy

```typescript
// app/layout.tsx
import { Inter } from 'next/font/google';
import localFont from 'next/font/local';

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-inter',
});

const jetbrainsMono = localFont({
  src: [
    {
      path: '../public/fonts/JetBrainsMono-Regular.woff2',
      weight: '400',
      style: 'normal',
    },
    {
      path: '../public/fonts/JetBrainsMono-Medium.woff2',
      weight: '500',
      style: 'normal',
    },
  ],
  variable: '--font-mono',
});

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable} ${jetbrainsMono.variable}`}>
      <body className="font-sans">{children}</body>
    </html>
  );
}
```

### 6.3 Utility Classes

```typescript
// lib/typography.ts
export const typography = {
  // Headings
  heading: {
    display: 'text-display font-bold tracking-tight',
    h1: 'text-h1 font-bold tracking-tight',
    h2: 'text-h2 font-bold tracking-tight',
    h3: 'text-h3 font-semibold',
    h4: 'text-h4 font-semibold',
    h5: 'text-h5 font-semibold',
    h6: 'text-h6 font-semibold',
  },
  
  // Body text
  body: {
    large: 'text-body-lg',
    base: 'text-body',
    small: 'text-body-sm',
    caption: 'text-caption',
  },
  
  // Colors
  color: {
    primary: 'text-neutral-900',
    secondary: 'text-neutral-700',
    tertiary: 'text-neutral-500',
    muted: 'text-neutral-400',
    link: 'text-primary-600 hover:text-primary-700',
  },
  
  // Weights
  weight: {
    normal: 'font-normal',
    medium: 'font-medium',
    semibold: 'font-semibold',
    bold: 'font-bold',
  },
};
```

---

## References

- [Inter Font](https://rsms.me/inter/)
- [JetBrains Mono](https://www.jetbrains.com/lp/mono/)
- [Typography Scale](https://type-scale.com/)
- [WCAG Text Spacing](https://www.w3.org/WAI/WCAG21/Understanding/text-spacing.html)
