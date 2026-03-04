# Style Guide & Brand Guidelines

## Smart Distribution E-Commerce Platform

**Document ID:** FED-SBG-012  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Brand & Design Team  
**Status:** Draft  

---

## Table of Contents

1. [Brand Identity](#1-brand-identity)
2. [Color System](#2-color-system)
3. [Typography](#3-typography)
4. [Logo Usage](#4-logo-usage)
5. [Imagery Guidelines](#5-imagery-guidelines)
6. [Voice & Tone](#6-voice--tone)
7. [Application Examples](#7-application-examples)

---

## 1. Brand Identity

### 1.1 Brand Essence

| Element | Description |
|---------|-------------|
| **Mission** | To provide quality FMCG products that enhance everyday life for Bangladeshi families |
| **Vision** | Becoming Bangladesh's most trusted family essential products provider |
| **Values** | Trust, Quality, Accessibility, Family-Centric |
| **Personality** | Reliable, Warm, Professional, Approachable |

### 1.2 Brand Positioning

```
Smart Distribution
├── For: Bangladeshi families seeking quality everyday products
├── Who need: Reliable, safe, and affordable FMCG products
├── We provide: Premium imported and locally manufactured goods
├── Unlike: Unreliable local sellers with questionable quality
├── We offer: Authentic products with guaranteed satisfaction
```

---

## 2. Color System

### 2.1 Primary Brand Colors

```
PRIMARY BLUE (Trust & Reliability)
├── Hex: #0066CC
├── RGB: 0, 102, 204
├── CMYK: 100, 50, 0, 20
├── Usage: Primary buttons, links, key UI elements
└── Variations:
    ├── Lightest: #E6F2FF (backgrounds)
    ├── Lighter: #99CBFF (hover states)
    ├── Light: #3398FF (secondary)
    ├── Base: #0066CC (primary)
    ├── Dark: #0052A3 (pressed)
    └── Darker: #003D7A (text)

ACCENT GREEN (Growth & Freshness)
├── Hex: #00A651
├── RGB: 0, 166, 81
├── CMYK: 100, 0, 100, 35
├── Usage: Success states, CTAs, promotional badges
└── Variations:
    ├── Lightest: #E6F7EF
    ├── Base: #00A651
    └── Dark: #008541
```

### 2.2 Color Usage Guidelines

```css
/* Primary Actions */
.button-primary {
  background: #0066CC;
  color: #FFFFFF;
}

.button-primary:hover {
  background: #0052A3;
}

/* Secondary Actions */
.button-secondary {
  background: transparent;
  border: 1px solid #0066CC;
  color: #0066CC;
}

/* Success/Confirmation */
.success-badge {
  background: #00A651;
  color: #FFFFFF;
}

/* Text Colors */
.text-primary { color: #111827; }    /* Headings */
.text-secondary { color: #4B5563; }  /* Body text */
.text-tertiary { color: #6B7280; }   /* Captions */
.text-link { color: #0066CC; }       /* Links */

/* Background Colors */
.bg-page { background: #F9FAFB; }
.bg-card { background: #FFFFFF; }
.bg-hover { background: #F3F4F6; }
```

---

## 3. Typography

### 3.1 Font Family

```
PRIMARY FONT: Inter
├── Usage: All UI text, headings, body content
├── Weights: 400 (Regular), 500 (Medium), 600 (SemiBold), 700 (Bold)
├── Characteristics: Modern, highly legible, extensive language support
└── Fallback: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif

MONOSPACE FONT: JetBrains Mono
├── Usage: Prices, order numbers, code
├── Weights: 400, 500
└── Fallback: 'Fira Code', 'Monaco', 'Consolas', monospace
```

### 3.2 Type Scale

| Level | Size | Line Height | Weight | Usage |
|-------|------|-------------|--------|-------|
| Display | 48px | 56px | 700 | Hero headlines |
| H1 | 40px | 48px | 700 | Page titles |
| H2 | 32px | 40px | 700 | Section headings |
| H3 | 24px | 32px | 600 | Subsection headings |
| H4 | 20px | 28px | 600 | Card titles |
| H5 | 18px | 24px | 600 | Small headings |
| Body Large | 18px | 28px | 400 | Lead paragraphs |
| Body | 16px | 24px | 400 | Primary body text |
| Body Small | 14px | 20px | 400 | Secondary text |
| Caption | 12px | 16px | 400 | Labels, metadata |
| Overline | 12px | 16px | 500 | Tags, categories |

### 3.3 Typography Patterns

```css
/* Product Name */
.product-title {
  font-size: 16px;
  font-weight: 500;
  line-height: 1.5;
  color: #111827;
}

/* Product Price */
.product-price {
  font-family: 'JetBrains Mono', monospace;
  font-size: 18px;
  font-weight: 600;
  color: #111827;
}

/* Original Price (Strikethrough) */
.original-price {
  font-family: 'JetBrains Mono', monospace;
  font-size: 14px;
  color: #9CA3AF;
  text-decoration: line-through;
}

/* Discount Badge */
.discount-badge {
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Brand Name */
.brand-name {
  font-size: 12px;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: #6B7280;
}
```

---

## 4. Logo Usage

### 4.1 Logo Variants

```
PRIMARY LOGO
├── Full Color (Blue + Black)
├── Usage: Website header, marketing materials
└── Background: Light only

WHITE LOGO
├── Reversed (White)
├── Usage: Dark backgrounds, overlays
└── Background: Dark only

ICON ONLY
├── "S" Symbol
├── Usage: Favicon, app icon, social media avatars
└── Minimum size: 32x32px
```

### 4.2 Logo Clear Space

```
Minimum clear space around logo: 
├── Equal to the height of the "S" in the logo
├── No text, graphics, or other elements within this space
└── Maintain on all sides

Minimum Size:
├── Digital: 120px width
├── Print: 40mm width
```

### 4.3 Logo Don'ts

```
❌ Don't:
├── Stretch or compress the logo
├── Rotate the logo
├── Change the logo colors
├── Add effects (shadows, outlines)
├── Place on busy backgrounds
├── Use the icon smaller than minimum size
├── Alter the proportions
```

---

## 5. Imagery Guidelines

### 5.1 Product Photography

```
PHOTOGRAPHY STYLE
├── Clean, white or light gray backgrounds
├── High resolution (min 1200x1200px)
├── Consistent lighting
├── Multiple angles (front, back, detail)
├── Lifestyle shots for key products
└── Square aspect ratio (1:1)

PRODUCT IMAGES REQUIREMENTS
├── Main image: Product on white background
├── Gallery: 4-6 images per product
├── Format: JPG (high quality) or WebP
├── Maximum file size: 500KB per image
└── Color profile: sRGB
```

### 5.2 Hero & Marketing Images

```
HERO BANNER SPECIFICATIONS
├── Dimensions: 1920x600px (desktop), 768x400px (mobile)
├── Subject: Family-oriented, warm, aspirational
├── Style: Lifestyle photography with products
├── Color Treatment: Bright, vibrant, slightly warm
└── Text Safe Zone: Center-left, clear background

CATEGORY IMAGES
├── Dimensions: 600x400px
├── Style: Clean product grouping or lifestyle
├── Background: Solid color or subtle gradient
└── Treatment: Consistent across all categories
```

### 5.3 Iconography

```
ICON LIBRARY: Lucide React
├── Style: Outlined, 2px stroke
├── Size variants: 16px, 20px, 24px, 32px
├── Color: Inherit from text color
└── Usage: UI elements, navigation, actions

ICON USAGE
├── Navigation: 20px
├── Buttons: 16px (with text), 24px (icon-only)
├── Feature highlights: 32px
└── Status indicators: 16px
```

---

## 6. Voice & Tone

### 6.1 Brand Voice

```
CHARACTERISTICS:
├── Warm: Friendly, approachable, human
├── Trustworthy: Reliable, honest, transparent
├── Helpful: Informative, guiding, supportive
├── Professional: Competent, efficient, knowledgeable
└── Family-Focused: Caring, protective, nurturing
```

### 6.2 Tone by Context

| Context | Tone | Example |
|---------|------|---------|
| Homepage | Enthusiastic, welcoming | "Welcome to Smart Distribution - Quality products for your family" |
| Product Page | Informative, reassuring | "Trusted by over 50,000 families across Bangladesh" |
| Checkout | Clear, helpful | "You're almost there! Just a few more steps to complete your order" |
| Error | Apologetic, solution-focused | "Oops! Something went wrong. Let's fix that together" |
| Confirmation | Celebratory, grateful | "Thank you for your order! We appreciate your trust" |

### 6.3 Writing Guidelines

```
DO:
├── Use clear, simple language
├── Address customers as "you"
├── Be concise and scannable
├── Use active voice
├── Include specific benefits
└── Add personality to microcopy

DON'T:
├── Use jargon or technical terms
├── Write in all caps
├── Use excessive punctuation!!!
├── Be overly formal or stiff
├── Make promises we can't keep
└── Use generic placeholder text
```

### 6.4 Microcopy Examples

```
BUTTONS
├── Add to Cart → "Add to Cart"
├── Buy Now → "Buy Now"
├── Checkout → "Proceed to Checkout"
├── Continue → "Continue"
├── Submit → "Place Order"
└── Cancel → "Cancel"

FORM LABELS
├── Name → "Full Name"
├── Phone → "Phone Number"
├── Address → "Delivery Address"
├── City → "City"
└── Email → "Email Address"

MESSAGES
├── Empty Cart → "Your cart is empty. Let's find something great!"
├── Error → "Something went wrong. Please try again."
├── Success → "Great! Your item has been added to cart."
└── Loading → "Loading your products..."
```

---

## 7. Application Examples

### 7.1 Button Styles

```
PRIMARY BUTTON
┌────────────────────────────────────────┐
│ Background: #0066CC                    │
│ Text: White, 16px, Medium              │
│ Padding: 12px 24px                     │
│ Border Radius: 8px                     │
│ Hover: #0052A3                         │
│ Active: #003D7A                        │
└────────────────────────────────────────┘

SECONDARY BUTTON
┌────────────────────────────────────────┐
│ Background: White                      │
│ Border: 1px solid #0066CC              │
│ Text: #0066CC, 16px, Medium            │
│ Padding: 12px 24px                     │
│ Border Radius: 8px                     │
│ Hover: #E6F2FF                         │
└────────────────────────────────────────┘
```

### 7.2 Card Styles

```
PRODUCT CARD
┌────────────────────────────────────────┐
│ Background: White                      │
│ Border: 1px solid #E5E7EB              │
│ Border Radius: 12px                    │
│ Shadow: 0 1px 3px rgba(0,0,0,0.1)      │
│ Padding: 0                             │
│                                        │
│ [Image Area]                           │
│   - Aspect: 1:1                        │
│   - Border Radius: 12px 12px 0 0       │
│                                        │
│ [Content Area]                         │
│   - Padding: 16px                      │
│   - Brand: 12px, uppercase, gray       │
│   - Title: 16px, medium, dark          │
│   - Price: 18px, bold, dark            │
│   - Original: 14px, gray, strikethrough│
└────────────────────────────────────────┘
```

### 7.3 Form Styles

```
INPUT FIELD
┌────────────────────────────────────────┐
│ Label: 14px, Medium, #374151           │
│ Margin Bottom: 4px                     │
│                                        │
│ Input:                                 │
│   - Height: 48px                       │
│   - Padding: 12px 16px                 │
│   - Border: 1px solid #D1D5DB          │
│   - Border Radius: 8px                 │
│   - Focus: Border #0066CC              │
│   - Error: Border #EF4444              │
│                                        │
│ Error Message:                         │
│   - Color: #EF4444                     │
│   - Size: 14px                         │
│   - Margin Top: 4px                    │
└────────────────────────────────────────┘
```

---

## References

- [Inter Font](https://rsms.me/inter/)
- [Material Design Color System](https://m3.material.io/styles/color/overview)
- [Google Fonts](https://fonts.google.com/)
