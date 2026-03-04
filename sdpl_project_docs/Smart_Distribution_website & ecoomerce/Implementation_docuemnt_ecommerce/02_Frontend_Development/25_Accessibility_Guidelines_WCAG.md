# Accessibility Guidelines (WCAG)

**Document ID:** FE-025  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. WCAG 2.1 Compliance

### 1.1 Target Level: AA

| Principle | Description | Key Requirements |
|-----------|-------------|------------------|
| Perceivable | Information must be presentable | Color contrast, alt text |
| Operable | Components must be operable | Keyboard navigation, focus |
| Understandable | Info and UI must be understandable | Labels, error messages |
| Robust | Content must work with assistive tech | ARIA, semantic HTML |

---

## 2. Color Contrast

### 2.1 Minimum Ratios

| Element | Ratio | Example |
|---------|-------|---------|
| Normal text | 4.5:1 | Dark gray on white |
| Large text (18px+) | 3:1 | Headers |
| UI Components | 3:1 | Buttons, form borders |

### 2.2 Testing Tools

```bash
# Install axe-core
npm install @axe-core/react

# Test in browser
npm run test:a11y
```

---

## 3. Keyboard Navigation

### 3.1 Focus Management

```tsx
// ✅ Good - visible focus indicator
<button className="focus:ring-2 focus:ring-primary focus:outline-none">
  Click me
</button>

// ✅ Good - focus trap in modal
<FocusTrap>
  <ModalContent />
</FocusTrap>
```

### 3.2 Skip Links

```tsx
// Skip to main content
<a href="#main-content" className="sr-only focus:not-sr-only">
  Skip to main content
</a>

<main id="main-content">
  {/* Page content */}
</main>
```

---

## 4. ARIA Guidelines

### 4.1 When to Use ARIA

```tsx
// ✅ Good - native HTML first
<button>Submit</button>

// ✅ Good - ARIA when needed
<div role="button" tabIndex={0} aria-pressed={isPressed}>
  Custom button
</div>
```

### 4.2 Common Patterns

```tsx
// Navigation
<nav aria-label="Main navigation">
  <ul role="menubar">
    <li role="none">
      <a role="menuitem" href="/">Home</a>
    </li>
  </ul>
</nav>

// Form error
<input 
  aria-invalid={hasError}
  aria-describedby={hasError ? 'email-error' : undefined}
/>
{hasError && <span id="email-error" role="alert">{error}</span>}

// Live regions
<div aria-live="polite" aria-atomic="true">
  {notification}
</div>
```

---

## 5. Screen Readers

### 5.1 Text Alternatives

```tsx
// ✅ Good - descriptive alt text
<Image 
  src="product.jpg" 
  alt="SmartCare Wet Wipes - 80 count pack"
/>

// ✅ Good - decorative images
<Image 
  src="decoration.jpg" 
  alt=""
  aria-hidden="true"
/>
```

### 5.2 Hidden Content

```tsx
// Visually hidden but available to screen readers
<span className="sr-only">Loading...</span>

// Hidden from all
<div aria-hidden="true">
  Decorative element
</div>
```

---

## 6. Form Accessibility

### 6.1 Labels

```tsx
// ✅ Good - explicit label
<label htmlFor="email">Email address</label>
<input id="email" type="email" />

// ✅ Good - aria-label when no visible label
<input 
  type="search" 
  aria-label="Search products"
  placeholder="Search..."
/>
```

### 6.2 Error Messages

```tsx
// ✅ Good - associate error with input
<input 
  aria-invalid={hasError}
  aria-describedby="email-error"
/ />
<span id="email-error" className="text-red-500">
  Please enter a valid email
</span>
```

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial accessibility guidelines |
