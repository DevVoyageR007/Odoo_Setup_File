# Color Palette Documentation

## Smart Distribution E-Commerce Platform

**Document ID:** FED-CPD-014  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Design Team  
**Status:** Draft  

---

## Table of Contents

1. [Color System Overview](#1-color-system-overview)
2. [Primary Colors](#2-primary-colors)
3. [Neutral Colors](#3-neutral-colors)
4. [Semantic Colors](#4-semantic-colors)
5. [Color Usage](#5-color-usage)
6. [Accessibility](#6-accessibility)
7. [Dark Mode](#7-dark-mode)

---

## 1. Color System Overview

### 1.1 Design Philosophy

The color system supports:
- **Brand Identity**: Trust, reliability, and freshness
- **Usability**: Clear hierarchy and interactive states
- **Accessibility**: WCAG 2.1 AA compliant contrast ratios
- **Consistency**: Unified experience across all interfaces

### 1.2 Color Architecture

```
Color System
├── Primary
│   ├── Brand Blue (#0066CC)
│   └── Accent Green (#00A651)
├── Neutral
│   ├── Grays (50-900)
│   └── White/Black
├── Semantic
│   ├── Success (Green)
│   ├── Warning (Amber)
│   ├── Error (Red)
│   └── Info (Blue)
└── Extended
    ├── Category Colors
    └── Promotional Colors
```

---

## 2. Primary Colors

### 2.1 Brand Blue

```css
/* Primary Blue Scale */
--blue-50: #E6F2FF;   /* Lightest - backgrounds */
--blue-100: #CCE5FF;  /* Very light - hover states */
--blue-200: #99CBFF;  /* Light - borders */
--blue-300: #66B2FF;  /* Medium light */
--blue-400: #3398FF;  /* Medium */
--blue-500: #0066CC;  /* Primary - buttons, links */
--blue-600: #0052A3;  /* Dark - hover, active */
--blue-700: #003D7A;  /* Darker - text */
--blue-800: #002952;  /* Very dark */
--blue-900: #001429;  /* Darkest */
```

| Shade | Hex | Usage |
|-------|-----|-------|
| 50 | #E6F2FF | Light backgrounds, subtle highlights |
| 100 | #CCE5FF | Hover states, secondary backgrounds |
| 200 | #99CBFF | Borders, dividers |
| 500 | #0066CC | Primary buttons, links, active states |
| 600 | #0052A3 | Button hover, emphasis |
| 700 | #003D7A | Heading text, icons |

### 2.2 Accent Green

```css
/* Accent Green Scale */
--green-50: #E6F7EF;
--green-100: #CCEFDF;
--green-200: #99DFBF;
--green-300: #66CF9F;
--green-400: #33BF7F;
--green-500: #00A651;  /* Success, positive actions */
--green-600: #008541;
--green-700: #006431;
--green-800: #004220;
--green-900: #002110;
```

| Shade | Hex | Usage |
|-------|-----|-------|
| 50 | #E6F7EF | Success backgrounds |
| 100 | #CCEFDF | Success hover states |
| 500 | #00A651 | Success messages, positive indicators |
| 600 | #008541 | Darker success states |

---

## 3. Neutral Colors

### 3.1 Gray Scale

```css
/* Neutral Gray Scale */
--gray-50: #F9FAFB;   /* Page background */
--gray-100: #F3F4F6;  /* Card backgrounds, hover */
--gray-200: #E5E7EB;  /* Borders, dividers */
--gray-300: #D1D5DB;  /* Disabled states */
--gray-400: #9CA3AF;  /* Placeholder text */
--gray-500: #6B7280;  /* Secondary text */
--gray-600: #4B5563;  /* Body text */
--gray-700: #374151;  /* Strong body text */
--gray-800: #1F2937;  /* Headings */
--gray-900: #111827;  /* Primary text */
```

| Shade | Hex | Contrast on White | Usage |
|-------|-----|-------------------|-------|
| 50 | #F9FAFB | 1.03:1 | Page background |
| 100 | #F3F4F6 | 1.07:1 | Card backgrounds |
| 200 | #E5E7EB | 1.22:1 | Borders |
| 300 | #D1D5DB | 1.51:1 | Disabled |
| 400 | #9CA3AF | 2.71:1 | Placeholders |
| 500 | #6B7280 | 4.57:1 | Secondary text |
| 600 | #4B5563 | 6.04:1 | Body text |
| 700 | #374151 | 8.24:1 | Strong text |
| 800 | #1F2937 | 11.4:1 | Headings |
| 900 | #111827 | 15.4:1 | Primary text |

### 3.2 Pure Colors

```css
--white: #FFFFFF;
--black: #000000;
```

---

## 4. Semantic Colors

### 4.1 Success

```css
--success-50: #ECFDF5;
--success-100: #D1FAE5;
--success-500: #10B981;  /* Primary success */
--success-600: #059669;  /* Success hover */
--success-700: #047857;  /* Success text */
```

### 4.2 Warning

```css
--warning-50: #FFFBEB;
--warning-100: #FEF3C7;
--warning-500: #F59E0B;  /* Primary warning */
--warning-600: #D97706;  /* Warning hover */
--warning-700: #B45309;  /* Warning text */
```

### 4.3 Error

```css
--error-50: #FEF2F2;
--error-100: #FEE2E2;
--error-500: #EF4444;  /* Primary error */
--error-600: #DC2626;  /* Error hover */
--error-700: #B91C1C;  /* Error text */
```

### 4.4 Info

```css
--info-50: #EFF6FF;
--info-100: #DBEAFE;
--info-500: #3B82F6;  /* Primary info */
--info-600: #2563EB;  /* Info hover */
--info-700: #1D4ED8;  /* Info text */
```

---

## 5. Color Usage

### 5.1 Component Color Mapping

```css
/* Buttons */
.btn-primary {
  background: var(--blue-500);
  color: var(--white);
}
.btn-primary:hover {
  background: var(--blue-600);
}

.btn-secondary {
  background: var(--white);
  border: 1px solid var(--blue-500);
  color: var(--blue-500);
}
.btn-secondary:hover {
  background: var(--blue-50);
}

/* Forms */
.input {
  border: 1px solid var(--gray-300);
  background: var(--white);
  color: var(--gray-900);
}
.input:focus {
  border-color: var(--blue-500);
  box-shadow: 0 0 0 3px var(--blue-100);
}
.input-error {
  border-color: var(--error-500);
}

/* Cards */
.card {
  background: var(--white);
  border: 1px solid var(--gray-200);
}
.card-hover:hover {
  border-color: var(--blue-200);
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}
```

### 5.2 Text Colors

```css
/* Text Hierarchy */
.text-primary { color: var(--gray-900); }      /* Headings */
.text-secondary { color: var(--gray-700); }    /* Body */
.text-tertiary { color: var(--gray-500); }     /* Captions */
.text-muted { color: var(--gray-400); }        /* Placeholders */
.text-link { color: var(--blue-500); }         /* Links */
.text-link:hover { color: var(--blue-600); }
.text-error { color: var(--error-600); }       /* Errors */
.text-success { color: var(--success-600); }   /* Success */
```

### 5.3 Background Colors

```css
/* Background Hierarchy */
.bg-page { background: var(--gray-50); }
.bg-card { background: var(--white); }
.bg-hover { background: var(--gray-100); }
.bg-primary { background: var(--blue-500); }
.bg-success { background: var(--success-500); }
.bg-error { background: var(--error-500); }
.bg-warning { background: var(--warning-500); }
```

### 5.4 Border Colors

```css
/* Border Hierarchy */
.border-default { border-color: var(--gray-200); }
.border-input { border-color: var(--gray-300); }
.border-focus { border-color: var(--blue-500); }
.border-error { border-color: var(--error-500); }
.border-success { border-color: var(--success-500); }
```

---

## 6. Accessibility

### 6.1 Contrast Requirements

| Element | Minimum Ratio | Target Ratio |
|---------|--------------|--------------|
| Body text | 4.5:1 | 7:1 (AAA) |
| Large text (18px+) | 3:1 | 4.5:1 |
| UI Components | 3:1 | 4.5:1 |
| Disabled elements | No requirement | - |

### 6.2 Contrast Pairings

```
✓ PASS - WCAG AA Compliant
├── White (#FFF) on Gray-700 (#374151) - 8.24:1 ✓
├── White (#FFF) on Blue-600 (#0052A3) - 5.89:1 ✓
├── Gray-900 (#111827) on Gray-50 (#F9FAFB) - 15.4:1 ✓
├── Blue-700 (#003D7A) on Blue-50 (#E6F2FF) - 7.21:1 ✓
└── White (#FFF) on Green-600 (#008541) - 4.62:1 ✓

✗ FAIL - Does Not Meet WCAG AA
├── White (#FFF) on Gray-300 (#D1D5DB) - 1.51:1 ✗
├── Gray-400 (#9CA3AF) on Gray-50 (#F9FAFB) - 2.63:1 ✗
└── Gray-500 (#6B7280) on Gray-100 (#F3F4F6) - 4.27:1 ✗ (borderline)
```

### 6.3 Color Blindness Considerations

```css
/* Never rely on color alone */
.error-state {
  color: var(--error-600);
  border-color: var(--error-500);
}
.error-state::before {
  content: "✗"; /* Icon indicates error */
}

.success-state {
  color: var(--success-600);
  border-color: var(--success-500);
}
.success-state::before {
  content: "✓"; /* Icon indicates success */
}
```

---

## 7. Dark Mode

### 7.1 Dark Mode Palette

```css
/* Dark Mode Colors */
[data-theme="dark"] {
  /* Backgrounds */
  --bg-page: var(--gray-900);
  --bg-card: var(--gray-800);
  --bg-hover: var(--gray-700);
  
  /* Text */
  --text-primary: var(--gray-50);
  --text-secondary: var(--gray-300);
  --text-tertiary: var(--gray-400);
  --text-muted: var(--gray-500);
  
  /* Borders */
  --border-default: var(--gray-700);
  --border-input: var(--gray-600);
  
  /* Primary - slightly lighter for dark mode */
  --primary-500: #3388FF;
  --primary-600: #5CA3FF;
}
```

### 7.2 Dark Mode Implementation

```typescript
// hooks/use-theme.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface ThemeState {
  theme: 'light' | 'dark' | 'system';
  setTheme: (theme: ThemeState['theme']) => void;
}

export const useTheme = create<ThemeState>()(
  persist(
    (set) => ({
      theme: 'system',
      setTheme: (theme) => set({ theme }),
    }),
    { name: 'theme-preference' }
  )
);

// app/layout.tsx
export default function RootLayout({ children }) {
  const { theme } = useTheme();
  
  return (
    <html lang="en" data-theme={theme}>
      <body>{children}</body>
    </html>
  );
}
```

### 7.3 Tailwind Dark Mode Config

```typescript
// tailwind.config.ts
export default {
  darkMode: ['class', '[data-theme="dark"]'],
  theme: {
    extend: {
      colors: {
        background: 'hsl(var(--background))',
        foreground: 'hsl(var(--foreground))',
        // ... other colors
      },
    },
  },
};
```

---

## References

- [Tailwind CSS Colors](https://tailwindcss.com/docs/customizing-colors)
- [WCAG Color Contrast](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html)
- [Color Blindness Simulator](https://www.color-blindness.com/coblis-color-blindness-simulator/)
