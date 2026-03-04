# CSS Styling Guidelines (TailwindCSS)

## Smart Distribution E-Commerce Platform

**Document ID:** FED-CSS-021  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Tailwind Configuration](#1-tailwind-configuration)
2. [Utility Classes Usage](#2-utility-classes-usage)
3. [Custom Components](#3-custom-components)
4. [Responsive Design](#4-responsive-design)
5. [Best Practices](#5-best-practices)

---

## 1. Tailwind Configuration

### 1.1 Extended Theme

```typescript
// tailwind.config.ts
import type { Config } from 'tailwindcss';

const config: Config = {
  darkMode: ['class'],
  content: [
    './src/pages/**/*.{ts,tsx}',
    './src/components/**/*.{ts,tsx}',
    './src/app/**/*.{ts,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        border: 'hsl(var(--border))',
        input: 'hsl(var(--input))',
        ring: 'hsl(var(--ring))',
        background: 'hsl(var(--background))',
        foreground: 'hsl(var(--foreground))',
        primary: {
          DEFAULT: 'hsl(var(--primary))',
          foreground: 'hsl(var(--primary-foreground))',
        },
        secondary: {
          DEFAULT: 'hsl(var(--secondary))',
          foreground: 'hsl(var(--secondary-foreground))',
        },
        destructive: {
          DEFAULT: 'hsl(var(--destructive))',
          foreground: 'hsl(var(--destructive-foreground))',
        },
        muted: {
          DEFAULT: 'hsl(var(--muted))',
          foreground: 'hsl(var(--muted-foreground))',
        },
        accent: {
          DEFAULT: 'hsl(var(--accent))',
          foreground: 'hsl(var(--accent-foreground))',
        },
        popover: {
          DEFAULT: 'hsl(var(--popover))',
          foreground: 'hsl(var(--popover-foreground))',
        },
        card: {
          DEFAULT: 'hsl(var(--card))',
          foreground: 'hsl(var(--card-foreground))',
        },
      },
      borderRadius: {
        lg: 'var(--radius)',
        md: 'calc(var(--radius) - 2px)',
        sm: 'calc(var(--radius) - 4px)',
      },
      fontFamily: {
        sans: ['var(--font-inter)', 'system-ui', 'sans-serif'],
        mono: ['var(--font-mono)', 'monospace'],
      },
      keyframes: {
        'accordion-down': {
          from: { height: '0' },
          to: { height: 'var(--radix-accordion-content-height)' },
        },
        'accordion-up': {
          from: { height: 'var(--radix-accordion-content-height)' },
          to: { height: '0' },
        },
      },
      animation: {
        'accordion-down': 'accordion-down 0.2s ease-out',
        'accordion-up': 'accordion-up 0.2s ease-out',
      },
    },
  },
  plugins: [require('tailwindcss-animate')],
};

export default config;
```

### 1.2 CSS Variables

```css
/* globals.css */
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;
    --card: 0 0% 100%;
    --card-foreground: 222.2 84% 4.9%;
    --popover: 0 0% 100%;
    --popover-foreground: 222.2 84% 4.9%;
    --primary: 221.2 83.2% 53.3%;
    --primary-foreground: 210 40% 98%;
    --secondary: 210 40% 96.1%;
    --secondary-foreground: 222.2 47.4% 11.2%;
    --muted: 210 40% 96.1%;
    --muted-foreground: 215.4 16.3% 46.9%;
    --accent: 210 40% 96.1%;
    --accent-foreground: 222.2 47.4% 11.2%;
    --destructive: 0 84.2% 60.2%;
    --destructive-foreground: 210 40% 98%;
    --border: 214.3 31.8% 91.4%;
    --input: 214.3 31.8% 91.4%;
    --ring: 221.2 83.2% 53.3%;
    --radius: 0.5rem;
  }
}
```

---

## 2. Utility Classes Usage

### 2.1 Common Patterns

```typescript
// Layout
<div className="container mx-auto px-4 sm:px-6 lg:px-8">
<div className="flex items-center justify-between">
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
<div className="space-y-4">

// Spacing
<div className="p-4">
<div className="m-4">
<div className="gap-4">
<div className="space-x-4">

// Typography
<p className="text-sm text-gray-600">
<h1 className="text-2xl font-bold">
<span className="text-primary font-medium">
```

### 2.2 Component Classes

```typescript
// Card
className="rounded-lg border bg-card text-card-foreground shadow-sm"

// Button
className="inline-flex items-center justify-center rounded-md text-sm font-medium 
           ring-offset-background transition-colors 
           focus-visible:outline-none focus-visible:ring-2 
           focus-visible:ring-ring focus-visible:ring-offset-2"

// Input
className="flex h-10 w-full rounded-md border border-input bg-background 
           px-3 py-2 text-sm ring-offset-background 
           placeholder:text-muted-foreground 
           focus-visible:outline-none focus-visible:ring-2 
           focus-visible:ring-ring focus-visible:ring-offset-2"
```

---

## 3. Custom Components

### 3.1 Using cva (class-variance-authority)

```typescript
import { cva, type VariantProps } from 'class-variance-authority';

const buttonVariants = cva(
  'inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors',
  {
    variants: {
      variant: {
        default: 'bg-primary text-primary-foreground hover:bg-primary/90',
        destructive: 'bg-destructive text-destructive-foreground hover:bg-destructive/90',
        outline: 'border border-input bg-background hover:bg-accent hover:text-accent-foreground',
        secondary: 'bg-secondary text-secondary-foreground hover:bg-secondary/80',
        ghost: 'hover:bg-accent hover:text-accent-foreground',
        link: 'text-primary underline-offset-4 hover:underline',
      },
      size: {
        default: 'h-10 px-4 py-2',
        sm: 'h-9 rounded-md px-3',
        lg: 'h-11 rounded-md px-8',
        icon: 'h-10 w-10',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {}

export function Button({ className, variant, size, ...props }: ButtonProps) {
  return (
    <button
      className={cn(buttonVariants({ variant, size, className }))}
      {...props}
    />
  );
}
```

---

## 4. Responsive Design

### 4.1 Mobile-First Approach

```typescript
// Mobile styles first (default)
// Then add responsive prefixes for larger screens

<div className="
  /* Mobile (default) */
  grid grid-cols-2 gap-3 
  
  /* Tablet (sm) */
  sm:grid-cols-3 sm:gap-4
  
  /* Desktop (lg) */
  lg:grid-cols-4 lg:gap-6
">
```

### 4.2 Responsive Typography

```typescript
// Fluid typography using clamp
<h1 className="text-2xl sm:text-3xl md:text-4xl lg:text-5xl">
  Heading
</h1>

// Responsive text
<p className="text-sm md:text-base lg:text-lg">
  Paragraph text
</p>
```

---

## 5. Best Practices

### 5.1 Do's and Don'ts

| ✅ Do | ❌ Don't |
|-------|----------|
| Use `cn()` for conditional classes | Use template literals |
| Group related utilities | Mix unrelated utilities |
| Extract repeated patterns | Copy-paste long class strings |
| Use semantic color names | Use arbitrary values |
| Leverage responsive prefixes | Write custom CSS |

### 5.2 Performance

```
Tailwind Performance Tips
├── Use @layer for custom styles
├── Purge unused styles in production
├── Avoid arbitrary values when possible
├── Use CSS variables for dynamic values
└── Group modifiers efficiently
```
