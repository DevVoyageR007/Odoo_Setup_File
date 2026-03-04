# Frontend Testing Strategy

**Document ID:** FE-028  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Testing Pyramid

```
        /\
       /  \     E2E Tests (Playwright)
      /----\        10%
     /      \
    /--------\   Integration Tests
   /          \      20%
  /------------\ 
 /              \  Unit Tests
/----------------\    70%
```

---

## 2. Unit Testing

### 2.1 Component Tests

```tsx
// ProductCard.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { ProductCard } from './ProductCard';

describe('ProductCard', () => {
  const mockProduct = {
    id: '1',
    name: 'Test Product',
    price: 999,
    image: '/test.jpg',
  };

  it('renders product information', () => {
    render(<ProductCard product={mockProduct} />);
    
    expect(screen.getByText('Test Product')).toBeInTheDocument();
    expect(screen.getByText('৳999')).toBeInTheDocument();
  });

  it('calls onAddToCart when clicked', () => {
    const onAddToCart = jest.fn();
    render(<ProductCard product={mockProduct} onAddToCart={onAddToCart} />);
    
    fireEvent.click(screen.getByRole('button', { name: /add to cart/i }));
    expect(onAddToCart).toHaveBeenCalledWith(mockProduct);
  });
});
```

### 2.2 Hook Tests

```tsx
// useCart.test.ts
import { renderHook, act } from '@testing-library/react';
import { useCart } from './useCart';

describe('useCart', () => {
  it('adds item to cart', () => {
    const { result } = renderHook(() => useCart());
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Product', price: 100 });
    });
    
    expect(result.current.items).toHaveLength(1);
  });
});
```

---

## 3. Integration Testing

### 3.1 Page Tests

```tsx
// ProductPage.test.tsx
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

const queryClient = new QueryClient();

describe('ProductPage', () => {
  it('displays product after loading', async () => {
    render(
      <QueryClientProvider client={queryClient}>
        <ProductPage slug="test-product" />
      </QueryClientProvider>
    );
    
    expect(screen.getByText(/loading/i)).toBeInTheDocument();
    expect(await screen.findByText('Test Product')).toBeInTheDocument();
  });
});
```

---

## 4. E2E Testing

### 4.1 Playwright Tests

```typescript
// tests/e2e/checkout.spec.ts
import { test, expect } from '@playwright/test';

test('complete checkout flow', async ({ page }) => {
  // Add product to cart
  await page.goto('/products/test-product');
  await page.click('[data-testid="add-to-cart"]');
  
  // Go to cart
  await page.click('[data-testid="cart-link"]');
  await expect(page.locator('text=Test Product')).toBeVisible();
  
  // Proceed to checkout
  await page.click('[data-testid="checkout-button"]');
  await page.fill('[name="name"]', 'Test User');
  await page.fill('[name="phone"]', '01712345678');
  await page.click('[data-testid="place-order"]');
  
  // Verify order confirmation
  await expect(page.locator('text=Order Confirmed')).toBeVisible();
});
```

---

## 5. Testing Tools

| Type | Tool | Purpose |
|------|------|---------|
| Unit | Jest + RTL | Component/hook testing |
| E2E | Playwright | User flow testing |
| Visual | Chromatic | UI regression testing |
| A11y | Axe | Accessibility testing |
| Coverage | Istanbul | Code coverage |

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial testing strategy |
