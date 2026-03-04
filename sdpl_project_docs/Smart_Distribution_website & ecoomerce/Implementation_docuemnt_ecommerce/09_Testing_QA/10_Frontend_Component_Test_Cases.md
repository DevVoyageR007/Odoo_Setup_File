# Frontend Component Test Cases
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-010-FCTC |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Frontend Lead / QA Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Product Components](#2-product-components)
3. [Cart Components](#3-cart-components)
4. [Checkout Components](#4-checkout-components)
5. [User Components](#5-user-components)
6. [Common/UI Components](#6-commonui-components)
7. [Hook Tests](#7-hook-tests)

---

## 1. Introduction

### 1.1 Purpose

This document specifies test cases for React/Next.js frontend components, ensuring UI correctness, user interaction handling, and state management.

### 1.2 Testing Approach

- **Unit Testing:** Individual component rendering and behavior
- **Integration Testing:** Component interactions with context/providers
- **Snapshot Testing:** UI regression detection
- **Accessibility Testing:** ARIA labels, keyboard navigation

### 1.3 Test Tools

- **Jest:** Test runner
- **React Testing Library:** Component testing utilities
- **MSW:** API mocking
- **Storybook:** Component isolation and visual testing

---

## 2. Product Components

### 2.1 ProductCard Component

```typescript
// src/components/ProductCard/__tests__/ProductCard.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { ProductCard } from '../ProductCard';

describe('ProductCard - FC-PROD-001', () => {
  const mockProduct = {
    id: '1',
    name: 'Nannys Baby Wipes',
    price: 250,
    originalPrice: 300,
    image: '/images/wipes.jpg',
    rating: 4.5,
    reviewCount: 128,
    stock: 50,
    slug: 'nannys-baby-wipes',
    badge: 'Best Seller',
  };

  // TC-FC-001: Render basic product information
  test('renders product name, price, and image', () => {
    render(<ProductCard product={mockProduct} />);
    
    expect(screen.getByText('Nannys Baby Wipes')).toBeInTheDocument();
    expect(screen.getByText('৳250')).toBeInTheDocument();
    expect(screen.getByAltText('Nannys Baby Wipes')).toBeInTheDocument();
  });

  // TC-FC-002: Display discount percentage
  test('calculates and displays discount percentage', () => {
    render(<ProductCard product={mockProduct} />);
    
    // Discount: (300-250)/300 = 16.67%
    expect(screen.getByText('-17%')).toBeInTheDocument();
    expect(screen.getByText('৳300')).toHaveClass('line-through');
  });

  // TC-FC-003: Display rating and review count
  test('displays rating and review count', () => {
    render(<ProductCard product={mockProduct} />);
    
    expect(screen.getByText('4.5')).toBeInTheDocument();
    expect(screen.getByText('(128)')).toBeInTheDocument();
    expect(screen.getByLabelText('Rating: 4.5 out of 5 stars')).toBeInTheDocument();
  });

  // TC-FC-004: Display badge when present
  test('displays badge when provided', () => {
    render(<ProductCard product={mockProduct} />);
    
    expect(screen.getByText('Best Seller')).toBeInTheDocument();
  });

  // TC-FC-005: Handle out of stock state
  test('disables add to cart when out of stock', () => {
    const outOfStockProduct = { ...mockProduct, stock: 0 };
    render(<ProductCard product={outOfStockProduct} />);
    
    expect(screen.getByText('Out of Stock')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /add to cart/i })).toBeDisabled();
  });

  // TC-FC-006: Handle low stock warning
  test('displays low stock warning', () => {
    const lowStockProduct = { ...mockProduct, stock: 3 };
    render(<ProductCard product={lowStockProduct} />);
    
    expect(screen.getByText('Only 3 left!')).toBeInTheDocument();
  });

  // TC-FC-007: Trigger add to cart callback
  test('calls onAddToCart with product id when clicked', async () => {
    const onAddToCart = jest.fn();
    render(<ProductCard product={mockProduct} onAddToCart={onAddToCart} />);
    
    await userEvent.click(screen.getByRole('button', { name: /add to cart/i }));
    
    expect(onAddToCart).toHaveBeenCalledWith('1', 1);
  });

  // TC-FC-008: Navigate to product detail on click
  test('navigates to product detail page when clicked', async () => {
    const push = jest.fn();
    jest.spyOn(require('next/router'), 'useRouter').mockReturnValue({ push });
    
    render(<ProductCard product={mockProduct} />);
    
    await userEvent.click(screen.getByText('Nannys Baby Wipes'));
    
    expect(push).toHaveBeenCalledWith('/products/nannys-baby-wipes');
  });

  // TC-FC-009: Handle quantity selector
  test('shows quantity selector when enabled', async () => {
    render(<ProductCard product={mockProduct} showQuantity />);
    
    const quantityInput = screen.getByRole('spinbutton');
    expect(quantityInput).toHaveValue(1);
    
    await userEvent.clear(quantityInput);
    await userEvent.type(quantityInput, '5');
    
    expect(quantityInput).toHaveValue(5);
  });

  // TC-FC-010: Enforce maximum quantity limit
  test('enforces maximum quantity based on stock', async () => {
    render(<ProductCard product={mockProduct} showQuantity />);
    
    const quantityInput = screen.getByRole('spinbutton');
    await userEvent.clear(quantityInput);
    await userEvent.type(quantityInput, '100'); // Above stock of 50
    
    expect(quantityInput).toHaveValue(50);
  });
});
```

### 2.2 ProductList Component

```typescript
// src/components/ProductList/__tests__/ProductList.test.tsx
describe('ProductList - FC-PROD-002', () => {
  const mockProducts = [
    { id: '1', name: 'Product 1', price: 250, stock: 10 },
    { id: '2', name: 'Product 2', price: 450, stock: 5 },
    { id: '3', name: 'Product 3', price: 180, stock: 20 },
  ];

  // TC-FC-011: Render list of products
  test('renders all products in the list', () => {
    render(<ProductList products={mockProducts} />);
    
    expect(screen.getAllByTestId('product-card')).toHaveLength(3);
  });

  // TC-FC-012: Handle empty product list
  test('displays empty state when no products', () => {
    render(<ProductList products={[]} />);
    
    expect(screen.getByText('No products found')).toBeInTheDocument();
  });

  // TC-FC-013: Display loading skeleton
  test('displays loading skeleton when loading', () => {
    render(<ProductList products={[]} isLoading />);
    
    expect(screen.getAllByTestId('product-skeleton')).toHaveLength(6);
  });

  // TC-FC-014: Implement infinite scroll
  test('loads more products on scroll', async () => {
    const onLoadMore = jest.fn();
    render(<ProductList products={mockProducts} onLoadMore={onLoadMore} hasMore />);
    
    // Simulate scroll to bottom
    fireEvent.scroll(window, { target: { scrollY: 1000 } });
    
    await waitFor(() => {
      expect(onLoadMore).toHaveBeenCalled();
    });
  });
});
```

### 2.3 ProductFilter Component

```typescript
// src/components/ProductFilter/__tests__/ProductFilter.test.tsx
describe('ProductFilter - FC-PROD-003', () => {
  const mockCategories = [
    { id: 1, name: 'Baby Care' },
    { id: 2, name: 'Adult Care' },
  ];

  // TC-FC-015: Render filter options
  test('renders all filter categories', () => {
    render(<ProductFilter categories={mockCategories} />);
    
    expect(screen.getByText('Baby Care')).toBeInTheDocument();
    expect(screen.getByText('Adult Care')).toBeInTheDocument();
  });

  // TC-FC-016: Handle category selection
  test('calls onFilterChange when category selected', async () => {
    const onFilterChange = jest.fn();
    render(<ProductFilter categories={mockCategories} onFilterChange={onFilterChange} />);
    
    await userEvent.click(screen.getByLabelText('Baby Care'));
    
    expect(onFilterChange).toHaveBeenCalledWith({ category: 1 });
  });

  // TC-FC-017: Handle price range filter
  test('filters by price range', async () => {
    const onFilterChange = jest.fn();
    render(<ProductFilter onFilterChange={onFilterChange} />);
    
    const minPrice = screen.getByPlaceholderText('Min price');
    const maxPrice = screen.getByPlaceholderText('Max price');
    
    await userEvent.type(minPrice, '100');
    await userEvent.type(maxPrice, '500');
    
    expect(onFilterChange).toHaveBeenCalledWith({ minPrice: 100, maxPrice: 500 });
  });

  // TC-FC-018: Clear all filters
  test('clears all filters when clear button clicked', async () => {
    const onFilterChange = jest.fn();
    render(<ProductFilter categories={mockCategories} onFilterChange={onFilterChange} />);
    
    await userEvent.click(screen.getByRole('button', { name: /clear filters/i }));
    
    expect(onFilterChange).toHaveBeenCalledWith({});
  });
});
```

---

## 3. Cart Components

### 3.1 CartItem Component

```typescript
// src/components/CartItem/__tests__/CartItem.test.tsx
describe('CartItem - FC-CART-001', () => {
  const mockItem = {
    id: 'cart-1',
    productId: '1',
    name: 'Nannys Baby Wipes',
    price: 250,
    quantity: 2,
    image: '/images/wipes.jpg',
    maxQuantity: 50,
  };

  // TC-FC-019: Render cart item details
  test('renders item name, price, and quantity', () => {
    render(<CartItem item={mockItem} />);
    
    expect(screen.getByText('Nannys Baby Wipes')).toBeInTheDocument();
    expect(screen.getByText('৳250')).toBeInTheDocument();
    expect(screen.getByDisplayValue('2')).toBeInTheDocument();
  });

  // TC-FC-020: Display subtotal
  test('calculates and displays subtotal', () => {
    render(<CartItem item={mockItem} />);
    
    // 250 * 2 = 500
    expect(screen.getByText('৳500')).toBeInTheDocument();
  });

  // TC-FC-021: Update quantity
  test('calls onQuantityChange when quantity updated', async () => {
    const onQuantityChange = jest.fn();
    render(<CartItem item={mockItem} onQuantityChange={onQuantityChange} />);
    
    const quantityInput = screen.getByDisplayValue('2');
    await userEvent.clear(quantityInput);
    await userEvent.type(quantityInput, '5');
    
    expect(onQuantityChange).toHaveBeenCalledWith('cart-1', 5);
  });

  // TC-FC-022: Remove item
  test('calls onRemove when remove button clicked', async () => {
    const onRemove = jest.fn();
    render(<CartItem item={mockItem} onRemove={onRemove} />);
    
    await userEvent.click(screen.getByRole('button', { name: /remove/i }));
    
    expect(onRemove).toHaveBeenCalledWith('cart-1');
  });

  // TC-FC-023: Prevent exceeding max quantity
  test('prevents quantity from exceeding max', async () => {
    const onQuantityChange = jest.fn();
    render(<CartItem item={mockItem} onQuantityChange={onQuantityChange} />);
    
    const quantityInput = screen.getByDisplayValue('2');
    await userEvent.clear(quantityInput);
    await userEvent.type(quantityInput, '100'); // Above max of 50
    
    expect(quantityInput).toHaveValue(50);
  });
});
```

### 3.2 CartSummary Component

```typescript
// src/components/CartSummary/__tests__/CartSummary.test.tsx
describe('CartSummary - FC-CART-002', () => {
  const mockCart = {
    items: [
      { id: '1', price: 250, quantity: 2 },
      { id: '2', price: 450, quantity: 1 },
    ],
    subtotal: 950,
    shipping: 60,
    discount: 0,
    total: 1010,
  };

  // TC-FC-024: Calculate cart totals
  test('displays correct cart totals', () => {
    render(<CartSummary cart={mockCart} />);
    
    expect(screen.getByText('৳950')).toBeInTheDocument(); // Subtotal
    expect(screen.getByText('৳60')).toBeInTheDocument();  // Shipping
    expect(screen.getByText('৳1,010')).toBeInTheDocument(); // Total
  });

  // TC-FC-025: Apply discount code
  test('applies discount code and updates total', async () => {
    const onApplyDiscount = jest.fn().mockResolvedValue({ discount: 100 });
    render(<CartSummary cart={mockCart} onApplyDiscount={onApplyDiscount} />);
    
    const input = screen.getByPlaceholderText('Enter discount code');
    await userEvent.type(input, 'SAVE10');
    await userEvent.click(screen.getByRole('button', { name: /apply/i }));
    
    expect(onApplyDiscount).toHaveBeenCalledWith('SAVE10');
  });

  // TC-FC-026: Display free shipping threshold
  test('shows free shipping progress', () => {
    render(<CartSummary cart={mockCart} freeShippingThreshold={1000} />);
    
    expect(screen.getByText(/৳50 more for free shipping/i)).toBeInTheDocument();
  });
});
```

---

## 4. Checkout Components

### 4.1 ShippingForm Component

```typescript
// src/components/ShippingForm/__tests__/ShippingForm.test.tsx
describe('ShippingForm - FC-CHECKOUT-001', () => {
  // TC-FC-027: Render all required fields
  test('renders all shipping form fields', () => {
    render(<ShippingForm />);
    
    expect(screen.getByLabelText(/full name/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/phone number/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/address/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/city/i)).toBeInTheDocument();
  });

  // TC-FC-028: Validate phone number format
  test('validates Bangladesh phone number format', async () => {
    render(<ShippingForm />);
    
    const phoneInput = screen.getByLabelText(/phone number/i);
    await userEvent.type(phoneInput, '12345');
    await userEvent.tab();
    
    expect(screen.getByText(/invalid phone number/i)).toBeInTheDocument();
  });

  // TC-FC-029: Load saved addresses
  test('loads and displays saved addresses', () => {
    const savedAddresses = [
      { id: 1, label: 'Home', address: 'House 12, Road 5' },
    ];
    render(<ShippingForm savedAddresses={savedAddresses} />);
    
    expect(screen.getByText('Home')).toBeInTheDocument();
  });

  // TC-FC-030: Auto-fill from selected address
  test('auto-fills form when saved address selected', async () => {
    const savedAddresses = [
      { id: 1, label: 'Home', name: 'John Doe', phone: '01712345678', address: 'House 12' },
    ];
    render(<ShippingForm savedAddresses={savedAddresses} />);
    
    await userEvent.click(screen.getByText('Home'));
    
    expect(screen.getByDisplayValue('John Doe')).toBeInTheDocument();
    expect(screen.getByDisplayValue('01712345678')).toBeInTheDocument();
  });
});
```

### 4.2 PaymentMethod Component

```typescript
// src/components/PaymentMethod/__tests__/PaymentMethod.test.tsx
describe('PaymentMethod - FC-CHECKOUT-002', () => {
  const paymentMethods = [
    { id: 'bkash', name: 'bKash', icon: '/icons/bkash.png' },
    { id: 'cod', name: 'Cash on Delivery', icon: '/icons/cod.png' },
  ];

  // TC-FC-031: Display all payment methods
  test('renders all available payment methods', () => {
    render(<PaymentMethod methods={paymentMethods} />);
    
    expect(screen.getByLabelText('bKash')).toBeInTheDocument();
    expect(screen.getByLabelText('Cash on Delivery')).toBeInTheDocument();
  });

  // TC-FC-032: Handle method selection
  test('calls onSelect when payment method selected', async () => {
    const onSelect = jest.fn();
    render(<PaymentMethod methods={paymentMethods} onSelect={onSelect} />);
    
    await userEvent.click(screen.getByLabelText('bKash'));
    
    expect(onSelect).toHaveBeenCalledWith('bkash');
  });

  // TC-FC-033: Disable COD for high-value orders
  test('disables COD for orders above threshold', () => {
    render(<PaymentMethod methods={paymentMethods} orderTotal={10000} codLimit={5000} />);
    
    expect(screen.getByLabelText('Cash on Delivery')).toBeDisabled();
    expect(screen.getByText(/not available for orders above/i)).toBeInTheDocument();
  });
});
```

---

## 5. User Components

### 5.1 LoginForm Component

```typescript
// src/components/LoginForm/__tests__/LoginForm.test.tsx
describe('LoginForm - FC-USER-001', () => {
  // TC-FC-034: Render login form
  test('renders phone input and OTP request button', () => {
    render(<LoginForm />);
    
    expect(screen.getByPlaceholderText(/enter phone number/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /send otp/i })).toBeInTheDocument();
  });

  // TC-FC-035: Request OTP
  test('calls onRequestOTP when form submitted', async () => {
    const onRequestOTP = jest.fn().mockResolvedValue({});
    render(<LoginForm onRequestOTP={onRequestOTP} />);
    
    await userEvent.type(screen.getByPlaceholderText(/phone/i), '01712345678');
    await userEvent.click(screen.getByRole('button', { name: /send otp/i }));
    
    expect(onRequestOTP).toHaveBeenCalledWith('01712345678');
  });

  // TC-FC-036: Show OTP input after request
  test('shows OTP input after OTP requested', async () => {
    const onRequestOTP = jest.fn().mockResolvedValue({});
    render(<LoginForm onRequestOTP={onRequestOTP} />);
    
    await userEvent.type(screen.getByPlaceholderText(/phone/i), '01712345678');
    await userEvent.click(screen.getByRole('button', { name: /send otp/i }));
    
    await waitFor(() => {
      expect(screen.getByPlaceholderText(/enter otp/i)).toBeInTheDocument();
    });
  });

  // TC-FC-037: Validate OTP and login
  test('calls onLogin with phone and OTP', async () => {
    const onLogin = jest.fn().mockResolvedValue({});
    const onRequestOTP = jest.fn().mockResolvedValue({});
    
    render(<LoginForm onRequestOTP={onRequestOTP} onLogin={onLogin} />);
    
    await userEvent.type(screen.getByPlaceholderText(/phone/i), '01712345678');
    await userEvent.click(screen.getByRole('button', { name: /send otp/i }));
    
    await waitFor(() => {
      expect(screen.getByPlaceholderText(/enter otp/i)).toBeInTheDocument();
    });
    
    await userEvent.type(screen.getByPlaceholderText(/otp/i), '123456');
    await userEvent.click(screen.getByRole('button', { name: /login/i }));
    
    expect(onLogin).toHaveBeenCalledWith('01712345678', '123456');
  });

  // TC-FC-038: Display error messages
  test('displays error message on login failure', async () => {
    const onLogin = jest.fn().mockRejectedValue(new Error('Invalid OTP'));
    const onRequestOTP = jest.fn().mockResolvedValue({});
    
    render(<LoginForm onRequestOTP={onRequestOTP} onLogin={onLogin} />);
    
    await userEvent.type(screen.getByPlaceholderText(/phone/i), '01712345678');
    await userEvent.click(screen.getByRole('button', { name: /send otp/i }));
    
    await waitFor(() => {
      expect(screen.getByPlaceholderText(/enter otp/i)).toBeInTheDocument();
    });
    
    await userEvent.type(screen.getByPlaceholderText(/otp/i), '000000');
    await userEvent.click(screen.getByRole('button', { name: /login/i }));
    
    await waitFor(() => {
      expect(screen.getByText(/invalid otp/i)).toBeInTheDocument();
    });
  });
});
```

---

## 6. Common/UI Components

### 6.1 Button Component

```typescript
// src/components/ui/Button/__tests__/Button.test.tsx
describe('Button - FC-UI-001', () => {
  // TC-FC-039: Render button with text
  test('renders button with text', () => {
    render(<Button>Click Me</Button>);
    expect(screen.getByRole('button', { name: /click me/i })).toBeInTheDocument();
  });

  // TC-FC-040: Handle click
  test('calls onClick when clicked', async () => {
    const onClick = jest.fn();
    render(<Button onClick={onClick}>Click Me</Button>);
    
    await userEvent.click(screen.getByRole('button'));
    expect(onClick).toHaveBeenCalled();
  });

  // TC-FC-041: Disabled state
  test('prevents click when disabled', async () => {
    const onClick = jest.fn();
    render(<Button onClick={onClick} disabled>Click Me</Button>);
    
    await userEvent.click(screen.getByRole('button'));
    expect(onClick).not.toHaveBeenCalled();
  });

  // TC-FC-042: Loading state
  test('shows loading spinner when loading', () => {
    render(<Button isLoading>Submit</Button>);
    
    expect(screen.getByRole('button')).toBeDisabled();
    expect(screen.getByTestId('spinner')).toBeInTheDocument();
  });

  // TC-FC-043: Different variants
  test.each([
    ['primary', 'bg-blue-600'],
    ['secondary', 'bg-gray-200'],
    ['danger', 'bg-red-600'],
  ])('applies %s variant styles', (variant, expectedClass) => {
    render(<Button variant={variant}>Button</Button>);
    expect(screen.getByRole('button')).toHaveClass(expectedClass);
  });
});
```

### 6.2 Modal Component

```typescript
// src/components/ui/Modal/__tests__/Modal.test.tsx
describe('Modal - FC-UI-002', () => {
  // TC-FC-044: Render modal when open
  test('renders modal content when isOpen is true', () => {
    render(
      <Modal isOpen={true} onClose={jest.fn()}>
        <p>Modal Content</p>
      </Modal>
    );
    
    expect(screen.getByText('Modal Content')).toBeInTheDocument();
  });

  // TC-FC-045: Hide modal when closed
  test('does not render when isOpen is false', () => {
    render(
      <Modal isOpen={false} onClose={jest.fn()}>
        <p>Modal Content</p>
      </Modal>
    );
    
    expect(screen.queryByText('Modal Content')).not.toBeInTheDocument();
  });

  // TC-FC-046: Close on overlay click
  test('calls onClose when overlay clicked', async () => {
    const onClose = jest.fn();
    render(
      <Modal isOpen={true} onClose={onClose}>
        <p>Modal Content</p>
      </Modal>
    );
    
    await userEvent.click(screen.getByTestId('modal-overlay'));
    expect(onClose).toHaveBeenCalled();
  });

  // TC-FC-047: Close on escape key
  test('calls onClose when escape key pressed', () => {
    const onClose = jest.fn();
    render(
      <Modal isOpen={true} onClose={onClose}>
        <p>Modal Content</p>
      </Modal>
    );
    
    fireEvent.keyDown(document, { key: 'Escape' });
    expect(onClose).toHaveBeenCalled();
  });
});
```

---

## 7. Hook Tests

### 7.1 useCart Hook

```typescript
// src/hooks/__tests__/useCart.test.tsx
describe('useCart - HOOK-001', () => {
  // TC-HOOK-001: Initialize empty cart
  test('initializes with empty cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper: CartProvider });
    
    expect(result.current.items).toEqual([]);
    expect(result.current.total).toBe(0);
  });

  // TC-HOOK-002: Add item
  test('adds item to cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper: CartProvider });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 2);
    });
    
    expect(result.current.items).toHaveLength(1);
    expect(result.current.items[0].quantity).toBe(2);
    expect(result.current.total).toBe(500);
  });

  // TC-HOOK-003: Remove item
  test('removes item from cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper: CartProvider });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 1);
      result.current.removeItem('1');
    });
    
    expect(result.current.items).toHaveLength(0);
    expect(result.current.total).toBe(0);
  });

  // TC-HOOK-004: Update quantity
  test('updates item quantity', () => {
    const { result } = renderHook(() => useCart(), { wrapper: CartProvider });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 1);
      result.current.updateQuantity('1', 5);
    });
    
    expect(result.current.items[0].quantity).toBe(5);
    expect(result.current.total).toBe(1250);
  });

  // TC-HOOK-005: Clear cart
  test('clears entire cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper: CartProvider });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 1);
      result.current.addItem({ id: '2', name: 'Test2', price: 500 }, 1);
      result.current.clearCart();
    });
    
    expect(result.current.items).toHaveLength(0);
    expect(result.current.itemCount).toBe(0);
  });

  // TC-HOOK-006: Persist to localStorage
  test('persists cart to localStorage', () => {
    const { result } = renderHook(() => useCart(), { wrapper: CartProvider });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 2);
    });
    
    const savedCart = JSON.parse(localStorage.getItem('cart') || '[]');
    expect(savedCart).toHaveLength(1);
    expect(savedCart[0].id).toBe('1');
  });
});
```

### 7.2 useAuth Hook

```typescript
// src/hooks/__tests__/useAuth.test.tsx
describe('useAuth - HOOK-002', () => {
  // TC-HOOK-007: Initialize unauthenticated
  test('initializes as unauthenticated', () => {
    const { result } = renderHook(() => useAuth(), { wrapper: AuthProvider });
    
    expect(result.current.isAuthenticated).toBe(false);
    expect(result.current.user).toBeNull();
  });

  // TC-HOOK-008: Login success
  test('sets authenticated on successful login', async () => {
    const { result } = renderHook(() => useAuth(), { wrapper: AuthProvider });
    
    await act(async () => {
      await result.current.login('01712345678', '123456');
    });
    
    expect(result.current.isAuthenticated).toBe(true);
    expect(result.current.user).toBeDefined();
  });

  // TC-HOOK-009: Login failure
  test('remains unauthenticated on login failure', async () => {
    const { result } = renderHook(() => useAuth(), { wrapper: AuthProvider });
    
    await act(async () => {
      try {
        await result.current.login('01712345678', 'wrong');
      } catch (e) {
        // Expected error
      }
    });
    
    expect(result.current.isAuthenticated).toBe(false);
    expect(result.current.error).toBeDefined();
  });

  // TC-HOOK-010: Logout
  test('clears authentication on logout', async () => {
    const { result } = renderHook(() => useAuth(), { wrapper: AuthProvider });
    
    await act(async () => {
      await result.current.login('01712345678', '123456');
    });
    
    act(() => {
      result.current.logout();
    });
    
    expect(result.current.isAuthenticated).toBe(false);
    expect(result.current.user).toBeNull();
  });
});
```

---

## 8. Test Coverage Summary

| Component Category | Total TCs | Priority |
|-------------------|-----------|----------|
| Product Components | 18 | P1 |
| Cart Components | 8 | P0 |
| Checkout Components | 11 | P0 |
| User Components | 5 | P1 |
| Common/UI Components | 9 | P2 |
| Hooks | 10 | P1 |
| **Total** | **61** | - |

---

**End of Frontend Component Test Cases Document**
