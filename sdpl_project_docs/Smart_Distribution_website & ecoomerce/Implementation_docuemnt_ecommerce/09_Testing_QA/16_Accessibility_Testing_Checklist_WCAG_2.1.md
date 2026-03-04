# Accessibility Testing Checklist (WCAG 2.1)
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-016-ATC |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Perceivable (WCAG 1.x)](#2-perceivable-wcag-1x)
3. [Operable (WCAG 2.x)](#3-operable-wcag-2x)
4. [Understandable (WCAG 3.x)](#4-understandable-wcag-3x)
5. [Robust (WCAG 4.x)](#5-robust-wcag-4x)
6. [Testing Tools](#6-testing-tools)

---

## 1. Introduction

### 1.1 WCAG 2.1 Compliance Target

| Level | Target | Priority |
|-------|--------|----------|
| A | 100% compliance | Required |
| AA | 100% compliance | Required |
| AAA | As feasible | Recommended |

### 1.2 Testing Approach

- Automated testing with axe-core
- Manual keyboard navigation testing
- Screen reader testing (NVDA, VoiceOver)
- Color contrast analysis

---

## 2. Perceivable (WCAG 1.x)

### 2.1 Text Alternatives (1.1)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-1.1.1-A | Non-text content | All images have alt text | Screen reader + axe | ⬜ |
| A11Y-1.1.1-B | Decorative images | Empty alt for decorative | Code review | ⬜ |
| A11Y-1.1.1-C | Form buttons | Descriptive button text | Screen reader | ⬜ |
| A11Y-1.1.1-D | CAPTCHA | Alternative provided | Manual test | ⬜ |

### 2.2 Time-based Media (1.2)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-1.2.1-A | Audio/video transcripts | Text alternative available | Manual | ⬜ |
| A11Y-1.2.2-A | Captions (prerecorded) | Captions present | Manual | ⬜ |

### 2.3 Adaptable (1.3)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-1.3.1-A | Info and relationships | Semantic HTML used | axe + manual | ⬜ |
| A11Y-1.3.1-B | Form labels | Labels associated with inputs | axe | ⬜ |
| A11Y-1.3.1-C | Data tables | Headers properly marked | axe | ⬜ |
| A11Y-1.3.2-A | Meaningful sequence | Logical reading order | Screen reader | ⬜ |
| A11Y-1.3.3-A | Sensory characteristics | No "see image on left" | Manual review | ⬜ |
| A11Y-1.3.4-A | Orientation | Works in any orientation | Device rotation | ⬜ |
| A11Y-1.3.5-A | Input purpose | Autocomplete attributes | axe | ⬜ |

### 2.4 Distinguishable (1.4)

| ID | Guideline | Test Case | Target | Status |
|----|-----------|-----------|--------|--------|
| A11Y-1.4.1-A | Use of color | Info not conveyed by color alone | Manual | ⬜ |
| A11Y-1.4.2-A | Audio control | User can pause/stop audio | Manual | ⬜ |
| A11Y-1.4.3-A | Contrast (minimum) | Text contrast 4.5:1 | axe | ⬜ |
| A11Y-1.4.3-B | Large text contrast | 18pt+ bold: 3:1 | axe | ⬜ |
| A11Y-1.4.4-A | Resize text | 200% zoom without loss | Browser zoom | ⬜ |
| A11Y-1.4.5-A | Images of text | Avoid text in images | Manual | ⬜ |
| A11Y-1.4.10-A | Reflow | 320px viewport no scroll | Browser resize | ⬜ |
| A11Y-1.4.11-A | Non-text contrast | UI components 3:1 contrast | axe | ⬜ |
| A11Y-1.4.12-A | Text spacing | Readable with increased spacing | CSS override | ⬜ |
| A11Y-1.4.13-A | Content on hover | Dismissible, hoverable, persistent | Manual | ⬜ |

---

## 3. Operable (WCAG 2.x)

### 3.1 Keyboard Accessible (2.1)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-2.1.1-A | Keyboard | All functionality via keyboard | Tab navigation | ⬜ |
| A11Y-2.1.1-B | No keyboard traps | Can tab away from all elements | Keyboard test | ⬜ |
| A11Y-2.1.2-A | No keyboard trap | Escape key works | Keyboard test | ⬜ |
| A11Y-2.1.4-A | Character key shortcuts | Can be turned off/modified | Manual | ⬜ |

### 3.2 Enough Time (2.2)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-2.2.1-A | Timing adjustable | Can extend time limits | Manual | ⬜ |
| A11Y-2.2.2-A | Pause, stop, hide | Auto-play can be stopped | Manual | ⬜ |

### 3.3 Seizures and Physical Reactions (2.3)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-2.3.1-A | Three flashes or below | No flashing >3Hz | Analysis tool | ⬜ |

### 3.4 Navigable (2.4)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-2.4.1-A | Bypass blocks | Skip links provided | Keyboard | ⬜ |
| A11Y-2.4.2-A | Page titled | Descriptive page titles | axe | ⬜ |
| A11Y-2.4.3-A | Focus order | Logical focus sequence | Tab test | ⬜ |
| A11Y-2.4.4-A | Link purpose (in context) | Link text is meaningful | axe | ⬜ |
| A11Y-2.4.5-A | Multiple ways | Search + navigation available | Manual | ⬜ |
| A11Y-2.4.6-A | Headings and labels | Descriptive headings | axe | ⬜ |
| A11Y-2.4.7-A | Focus visible | Clear focus indicator | Visual | ⬜ |
| A11Y-2.4.11-A | Focus not obscured | Focused element visible | Visual | ⬜ |

### 3.5 Input Modalities (2.5)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-2.5.1-A | Pointer gestures | Single pointer alternative | Touch/Mouse | ⬜ |
| A11Y-2.5.2-A | Pointer cancellation | Action on up event | Touch test | ⬜ |
| A11Y-2.5.3-A | Label in name | Visible label in accessible name | axe | ⬜ |
| A11Y-2.5.4-A | Motion actuation | Motion can be disabled | Device test | ⬜ |
| A11Y-2.5.5-A | Target size | 44x44 CSS pixels minimum | Measure | ⬜ |

---

## 4. Understandable (WCAG 3.x)

### 4.1 Readable (3.1)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-3.1.1-A | Language of page | HTML lang attribute set | axe | ⬜ |
| A11Y-3.1.2-A | Language of parts | Lang attribute for foreign text | axe | ⬜ |

### 4.2 Predictable (3.2)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-3.2.1-A | On focus | Focus doesn't trigger action | Manual | ⬜ |
| A11Y-3.2.2-A | On input | Input doesn't auto-submit | Manual | ⬜ |
| A11Y-3.2.3-A | Consistent navigation | Nav in consistent location | Visual | ⬜ |
| A11Y-3.2.4-A | Consistent identification | Same icons/buttons same function | Visual | ⬜ |

### 4.3 Input Assistance (3.3)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-3.3.1-A | Error identification | Errors clearly identified | Manual | ⬜ |
| A11Y-3.3.2-A | Labels or instructions | Required fields marked | axe | ⬜ |
| A11Y-3.3.3-A | Error suggestion | Correction guidance provided | Manual | ⬜ |
| A11Y-3.3.4-A | Error prevention | Review before submission | Manual | ⬜ |
| A11Y-3.3.7-A | Redundant entry | Auto-fill or select available | Manual | ⬜ |
| A11Y-3.3.8-A | Accessible authentication | No cognitive function tests | Manual | ⬜ |

---

## 5. Robust (WCAG 4.x)

### 5.1 Compatible (4.1)

| ID | Guideline | Test Case | Method | Status |
|----|-----------|-----------|--------|--------|
| A11Y-4.1.1-A | Parsing | Valid HTML | W3C validator | ⬜ |
| A11Y-4.1.2-A | Name, role, value | Custom components have ARIA | axe | ⬜ |
| A11Y-4.1.3-A | Status messages | Status announced by screen reader | Screen reader | ⬜ |

---

## 6. Testing Tools

### 6.1 Automated Tools

| Tool | Purpose | Integration |
|------|---------|-------------|
| axe-core | Automated WCAG testing | Jest, Playwright |
| Lighthouse | Accessibility audit | CI/CD |
| WAVE | Visual accessibility check | Manual |
| pa11y | CLI accessibility testing | CI/CD |

### 6.2 Manual Testing

| Method | Tool | Frequency |
|--------|------|-----------|
| Screen reader | NVDA, VoiceOver | Per release |
| Keyboard navigation | Keyboard only | Per release |
| Color contrast | Contrast checker | Per release |
| Zoom testing | Browser zoom | Per release |

### 6.3 Test Script Example

```typescript
// e2e/accessibility.spec.ts
import { test, expect } from '@playwright/test';
import { injectAxe, checkA11y } from 'axe-playwright';

test.describe('Accessibility Tests', () => {
  
  test.beforeEach(async ({ page }) => {
    await injectAxe(page);
  });

  test('Homepage meets WCAG 2.1 AA', async ({ page }) => {
    await page.goto('/');
    await checkA11y(page, {
      axeOptions: {
        runOnly: {
          type: 'tag',
          values: ['wcag2a', 'wcag2aa', 'wcag21aa'],
        },
      },
    });
  });

  test('Product page is keyboard accessible', async ({ page }) => {
    await page.goto('/products/nannys-baby-wipes');
    
    // Tab through interactive elements
    await page.keyboard.press('Tab'); // Skip link
    await page.keyboard.press('Tab'); // Logo
    await page.keyboard.press('Tab'); // Search
    await page.keyboard.press('Tab'); // Cart
    
    // Focus should be visible
    const focusedElement = await page.evaluate(() => document.activeElement?.tagName);
    expect(focusedElement).not.toBe('BODY');
  });
});
```

---

**End of Accessibility Testing Checklist Document**
