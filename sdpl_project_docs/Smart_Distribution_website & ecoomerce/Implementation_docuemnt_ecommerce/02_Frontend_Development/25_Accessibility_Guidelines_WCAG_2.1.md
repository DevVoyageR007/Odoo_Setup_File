# Accessibility Guidelines (WCAG 2.1)

## Smart Distribution E-Commerce Platform

**Document ID:** FED-AGW-025  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [WCAG 2.1 Overview](#1-wcag-21-overview)
2. [Keyboard Navigation](#2-keyboard-navigation)
3. [Screen Reader Support](#3-screen-reader-support)
4. [Visual Design](#4-visual-design)
5. [Implementation](#5-implementation)

---

## 1. WCAG 2.1 Overview

### 1.1 Compliance Level

Target: **WCAG 2.1 Level AA**

### 1.2 POUR Principles

| Principle | Description |
|-----------|-------------|
| **Perceivable** | Information must be presentable in ways users can perceive |
| **Operable** | Interface components must be operable by all users |
| **Understandable** | Information and operation must be understandable |
| **Robust** | Content must work with current and future assistive technologies |

---

## 2. Keyboard Navigation

### 2.1 Focus Management

```typescript
// Visible focus indicator
*:focus-visible {
  outline: 2px solid #0066CC;
  outline-offset: 2px;
}

// Focus trap for modals
function Modal({ isOpen, onClose, children }) {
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
  
  // Trap focus within modal
  useFocusTrap(modalRef, isOpen);
  
  return (
    <div ref={modalRef} tabIndex={-1} role="dialog" aria-modal="true">
      {children}
    </div>
  );
}
```

### 2.2 Keyboard Shortcuts

```typescript
// Skip to main content
<a href="#main-content" className="skip-link">
  Skip to main content
</a>

<main id="main-content">
  {/* Page content */}
</main>

// Escape to close
useEffect(() => {
  const handleKeyDown = (e: KeyboardEvent) => {
    if (e.key === 'Escape') {
      onClose();
    }
  };
  window.addEventListener('keydown', handleKeyDown);
  return () => window.removeEventListener('keydown', handleKeyDown);
}, [onClose]);
```

---

## 3. Screen Reader Support

### 3.1 ARIA Labels

```typescript
// Meaningful labels
<button aria-label="Add Premium Diapers to cart">
  <ShoppingCart /> Add to Cart
</button>

// Live regions for updates
<div aria-live="polite" aria-atomic="true" className="sr-only">
  3 items added to cart
</div>

// Described by for complex inputs
<input
  aria-describedby="password-help"
  type="password"
/>
<span id="password-help">
  Password must be at least 8 characters
</span>
```

### 3.2 Semantic HTML

```typescript
// Use semantic elements
<nav aria-label="Main navigation">
<main>
<article>
<aside>
<header>
<footer>

// Proper heading hierarchy
<h1>Page Title</h1>
  <h2>Section</h2>
    <h3>Subsection</h3>
```

---

## 4. Visual Design

### 4.1 Color Contrast

```
Minimum Contrast Ratios (AA):
- Normal text: 4.5:1
- Large text (18px+): 3:1
- UI Components: 3:1

Examples:
- Black (#000) on White (#FFF): 21:1 ✓
- Dark Gray (#333) on White (#FFF): 12.6:1 ✓
- Blue (#0066CC) on White (#FFF): 5.1:1 ✓
- Light Gray (#999) on White (#FFF): 2.8:1 ✗
```

### 4.2 Focus Visible

```css
/* Never remove focus outline without replacement */
/* Bad */
:focus { outline: none; }

/* Good */
:focus-visible {
  outline: 2px solid #0066CC;
  outline-offset: 2px;
}
```

---

## 5. Implementation

### 5.1 Testing Checklist

```
Accessibility Testing:
├── Keyboard navigation works
├── Focus indicators visible
├── Screen reader announces correctly
├── Color contrast meets standards
├── Images have alt text
├── Forms have labels
├── Error messages are clear
└── Page has proper heading structure
```

### 5.2 Tools

- axe DevTools
- Lighthouse Accessibility Audit
- NVDA/JAWS (Screen readers)
- WAVE Browser Extension
