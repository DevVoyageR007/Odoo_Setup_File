# Unit Test Specification
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-007-UTS |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Development Team / QA Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Backend Unit Tests (Python/Odoo)](#2-backend-unit-tests-pythonodoo)
3. [Frontend Unit Tests (TypeScript/React)](#3-frontend-unit-tests-typescriptreact)
4. [Test Case Catalog](#4-test-case-catalog)
5. [Coverage Requirements](#5-coverage-requirements)

---

## 1. Introduction

### 1.1 Purpose

This document specifies the unit test requirements and test cases for the Smart Distribution E-Commerce platform. Unit tests verify the smallest testable parts of the application in isolation.

### 1.2 Unit Testing Principles

- **Isolation:** Tests run independently without external dependencies
- **Fast:** Each test completes in milliseconds
- **Repeatable:** Same input produces same output
- **Self-Validating:** Boolean pass/fail result
- **Timely:** Written before or alongside production code (TDD preferred)

### 1.3 Coverage Targets

| Component | Statement | Branch | Function | Line |
|-----------|-----------|--------|----------|------|
| Backend (Python) | 90% | 85% | 100% | 90% |
| Frontend (TypeScript) | 80% | 75% | 80% | 80% |

---

## 2. Backend Unit Tests (Python/Odoo)

### 2.1 Test Structure

```
tests/
├── unit/
│   ├── __init__.py
│   ├── conftest.py              # Shared fixtures
│   ├── test_models/
│   │   ├── __init__.py
│   │   ├── test_product.py      # Product model tests
│   │   ├── test_order.py        # Order model tests
│   │   ├── test_customer.py     # Customer model tests
│   │   └── test_payment.py      # Payment model tests
│   ├── test_services/
│   │   ├── __init__.py
│   │   ├── test_cart_service.py
│   │   ├── test_payment_service.py
│   │   └── test_inventory_service.py
│   └── test_utils/
│       ├── __init__.py
│       ├── test_validators.py
│       └── test_formatters.py
```

### 2.2 Model Unit Tests

#### Product Model Tests

```python
# tests/unit/test_models/test_product.py
import pytest
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError

class TestProductModel(TransactionCase):
    """Unit tests for product.product model"""
    
    def setUp(self):
        super().setUp()
        self.Product = self.env['product.product']
        self.Category = self.env['product.category']
        
        # Create test category
        self.category = self.Category.create({
            'name': 'Test Category'
        })
    
    def test_create_product_with_valid_data(self):
        """TC-PROD-001: Create product with valid data"""
        product = self.Product.create({
            'name': 'Test Product',
            'default_code': 'TEST-001',
            'list_price': 250.00,
            'standard_price': 180.00,
            'type': 'product',
            'categ_id': self.category.id
        })
        
        self.assertTrue(product.id)
        self.assertEqual(product.name, 'Test Product')
        self.assertEqual(product.default_code, 'TEST-001')
        self.assertEqual(product.list_price, 250.00)
    
    def test_product_price_must_be_positive(self):
        """TC-PROD-002: Product price must be positive"""
        with self.assertRaises(ValidationError):
            self.Product.create({
                'name': 'Invalid Product',
                'list_price': -100,
                'type': 'product'
            })
    
    def test_product_sku_unique(self):
        """TC-PROD-003: Product SKU must be unique"""
        self.Product.create({
            'name': 'Product One',
            'default_code': 'UNIQUE-001',
            'type': 'product'
        })
        
        with self.assertRaises(ValidationError):
            self.Product.create({
                'name': 'Product Two',
                'default_code': 'UNIQUE-001',  # Duplicate
                'type': 'product'
            })
    
    def test_calculate_margin(self):
        """TC-PROD-004: Calculate product margin correctly"""
        product = self.Product.create({
            'name': 'Margin Test',
            'list_price': 500.00,
            'standard_price': 350.00,
            'type': 'product'
        })
        
        margin = product._calculate_margin()
        self.assertEqual(margin, 150.00)
        
        margin_percent = product._calculate_margin_percent()
        self.assertEqual(margin_percent, 30.0)  # 30% margin
    
    def test_is_in_stock(self):
        """TC-PROD-005: Check stock availability"""
        product = self.Product.create({
            'name': 'Stock Test',
            'type': 'product',
            'qty_available': 10
        })
        
        self.assertTrue(product.is_in_stock())
        self.assertTrue(product.is_available_qty(5))
        self.assertFalse(product.is_available_qty(15))
    
    def test_update_stock(self):
        """TC-PROD-006: Update stock quantity"""
        product = self.Product.create({
            'name': 'Stock Update Test',
            'type': 'product',
            'qty_available': 100
        })
        
        product._update_stock(-10)  # Sell 10
        self.assertEqual(product.qty_available, 90)
        
        product._update_stock(50)  # Restock 50
        self.assertEqual(product.qty_available, 140)
```

#### Order Model Tests

```python
# tests/unit/test_models/test_order.py
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError, UserError

class TestOrderModel(TransactionCase):
    """Unit tests for sale.order model"""
    
    def setUp(self):
        super().setUp()
        self.Order = self.env['sale.order']
        self.Partner = self.env['res.partner']
        self.Product = self.env['product.product']
        
        self.customer = self.Partner.create({
            'name': 'Test Customer',
            'phone': '+8801712345678'
        })
        
        self.product = self.Product.create({
            'name': 'Test Product',
            'list_price': 250.00,
            'type': 'product',
            'qty_available': 100
        })
    
    def test_create_order(self):
        """TC-ORD-001: Create order with valid data"""
        order = self.Order.create({
            'partner_id': self.customer.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 2,
                'price_unit': 250.00
            })]
        })
        
        self.assertEqual(order.partner_id, self.customer)
        self.assertEqual(order.amount_total, 500.00)
        self.assertEqual(order.state, 'draft')
    
    def test_order_requires_customer(self):
        """TC-ORD-002: Order must have customer"""
        with self.assertRaises(ValidationError):
            self.Order.create({
                'order_line': [(0, 0, {
                    'product_id': self.product.id,
                    'product_uom_qty': 1
                })]
            })
    
    def test_confirm_order_reduces_stock(self):
        """TC-ORD-003: Confirm order reduces stock"""
        initial_stock = self.product.qty_available
        
        order = self.Order.create({
            'partner_id': self.customer.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 5
            })]
        })
        
        order.action_confirm()
        
        self.assertEqual(self.product.qty_available, initial_stock - 5)
        self.assertEqual(order.state, 'sale')
    
    def test_cannot_confirm_if_insufficient_stock(self):
        """TC-ORD-004: Cannot confirm if stock insufficient"""
        order = self.Order.create({
            'partner_id': self.customer.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 1000  # More than available
            })]
        })
        
        with self.assertRaises(UserError):
            order.action_confirm()
    
    def test_calculate_order_total(self):
        """TC-ORD-005: Calculate order total correctly"""
        order = self.Order.create({
            'partner_id': self.customer.id,
            'order_line': [
                (0, 0, {'product_id': self.product.id, 'product_uom_qty': 2, 'price_unit': 250}),
                (0, 0, {'product_id': self.product.id, 'product_uom_qty': 1, 'price_unit': 500})
            ]
        })
        
        # 2*250 + 1*500 = 1000
        self.assertEqual(order.amount_untaxed, 1000.00)
    
    def test_cancel_order_restores_stock(self):
        """TC-ORD-006: Cancel order restores stock"""
        initial_stock = self.product.qty_available
        
        order = self.Order.create({
            'partner_id': self.customer.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 10
            })]
        })
        
        order.action_confirm()
        self.assertEqual(self.product.qty_available, initial_stock - 10)
        
        order.action_cancel()
        self.assertEqual(self.product.qty_available, initial_stock)
```

#### Payment Model Tests

```python
# tests/unit/test_models/test_payment.py
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError

class TestPaymentModel(TransactionCase):
    """Unit tests for payment transaction model"""
    
    def setUp(self):
        super().setUp()
        self.Payment = self.env['payment.transaction']
        self.Order = self.env['sale.order']
        
        self.customer = self.env['res.partner'].create({
            'name': 'Test Customer'
        })
    
    def test_create_payment_transaction(self):
        """TC-PAY-001: Create payment transaction"""
        transaction = self.Payment.create({
            'reference': 'TXN-001',
            'amount': 2500.00,
            'currency_id': self.env.ref('base.BDT').id,
            'partner_id': self.customer.id,
            'provider': 'sslcommerz',
            'state': 'pending'
        })
        
        self.assertEqual(transaction.amount, 2500.00)
        self.assertEqual(transaction.state, 'pending')
    
    def test_payment_amount_must_be_positive(self):
        """TC-PAY-002: Payment amount must be positive"""
        with self.assertRaises(ValidationError):
            self.Payment.create({
                'reference': 'TXN-002',
                'amount': -100,
                'partner_id': self.customer.id
            })
    
    def test_payment_state_transitions(self):
        """TC-PAY-003: Payment state transitions"""
        transaction = self.Payment.create({
            'reference': 'TXN-003',
            'amount': 1000,
            'partner_id': self.customer.id,
            'state': 'pending'
        })
        
        # Pending → Done
        transaction._set_done()
        self.assertEqual(transaction.state, 'done')
        
        # Cannot go back to pending
        with self.assertRaises(ValidationError):
            transaction.state = 'pending'
    
    def test_payment_reference_unique(self):
        """TC-PAY-004: Payment reference must be unique"""
        self.Payment.create({
            'reference': 'UNIQUE-REF',
            'amount': 500,
            'partner_id': self.customer.id
        })
        
        with self.assertRaises(ValidationError):
            self.Payment.create({
                'reference': 'UNIQUE-REF',
                'amount': 500,
                'partner_id': self.customer.id
            })
```

### 2.3 Service Layer Tests

```python
# tests/unit/test_services/test_cart_service.py
import pytest
from unittest.mock import Mock, patch
from services.cart_service import CartService

class TestCartService:
    """Unit tests for CartService"""
    
    def setup_method(self):
        self.cart_repo = Mock()
        self.product_repo = Mock()
        self.inventory_service = Mock()
        
        self.service = CartService(
            cart_repo=self.cart_repo,
            product_repo=self.product_repo,
            inventory_service=self.inventory_service
        )
    
    def test_add_item_to_cart(self):
        """TC-CART-001: Add item to cart"""
        # Arrange
        customer_id = 1
        product_id = 100
        quantity = 2
        
        self.product_repo.get_by_id.return_value = Mock(
            id=product_id,
            price=250.00,
            is_active=True
        )
        self.inventory_service.check_availability.return_value = True
        self.cart_repo.get_or_create.return_value = Mock(id=1, items=[])
        
        # Act
        result = self.service.add_item(customer_id, product_id, quantity)
        
        # Assert
        assert result.success is True
        self.cart_repo.add_item.assert_called_once()
    
    def test_cannot_add_out_of_stock_item(self):
        """TC-CART-002: Cannot add out of stock item"""
        self.product_repo.get_by_id.return_value = Mock(
            id=100,
            price=250.00,
            is_active=True
        )
        self.inventory_service.check_availability.return_value = False
        
        with pytest.raises(InsufficientStockError):
            self.service.add_item(1, 100, 5)
    
    def test_calculate_cart_total(self):
        """TC-CART-003: Calculate cart total"""
        cart_items = [
            Mock(product_id=1, quantity=2, unit_price=250),
            Mock(product_id=2, quantity=1, unit_price=500)
        ]
        
        total = self.service.calculate_total(cart_items)
        
        assert total == 1000.00  # 2*250 + 1*500
    
    def test_apply_discount(self):
        """TC-CART-004: Apply discount to cart"""
        subtotal = 1000.00
        discount_percent = 10
        
        result = self.service.apply_discount(subtotal, discount_percent)
        
        assert result == 900.00
```

### 2.4 Utility Function Tests

```python
# tests/unit/test_utils/test_validators.py
import pytest
from utils.validators import validate_phone, validate_email, validate_password

class TestValidators:
    """Unit tests for validation utilities"""
    
    # Phone Validation Tests
    @pytest.mark.parametrize("phone,expected", [
        ("+8801712345678", True),      # Standard format
        ("01712345678", True),          # Without country code
        ("8801712345678", True),        # Without plus
        ("017-1234-5678", True),        # With dashes
        ("017 1234 5678", True),        # With spaces
        ("12345", False),               # Too short
        ("abcdefghij", False),          # Non-numeric
        ("", False),                    # Empty
        ("+99123456789", False),        # Wrong country
    ])
    def test_validate_phone(self, phone, expected):
        """TC-VAL-001: Validate Bangladesh phone numbers"""
        assert validate_phone(phone) == expected
    
    # Email Validation Tests
    @pytest.mark.parametrize("email,expected", [
        ("test@example.com", True),
        ("user.name@domain.co.bd", True),
        ("invalid-email", False),
        ("@domain.com", False),
        ("user@", False),
        ("", False),
    ])
    def test_validate_email(self, email, expected):
        """TC-VAL-002: Validate email addresses"""
        assert validate_email(email) == expected
    
    # Password Validation Tests
    @pytest.mark.parametrize("password,expected", [
        ("Secure123!", True),           # Valid
        ("short1!", False),             # Too short
        ("nouppercase123!", False),     # No uppercase
        ("NOLOWERCASE123!", False),     # No lowercase
        ("NoNumbers!", False),          # No numbers
        ("NoSpecial123", False),        # No special chars
    ])
    def test_validate_password(self, password, expected):
        """TC-VAL-003: Validate password strength"""
        assert validate_password(password) == expected
```

---

## 3. Frontend Unit Tests (TypeScript/React)

### 3.1 Component Tests

#### ProductCard Component

```typescript
// src/components/ProductCard/__tests__/ProductCard.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { ProductCard } from '../ProductCard';
import { CartProvider } from '@/contexts/CartContext';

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
};

describe('ProductCard', () => {
  const renderWithCart = (component: React.ReactNode) => {
    return render(<CartProvider>{component}</CartProvider>);
  };

  it('TC-UI-001: renders product information correctly', () => {
    renderWithCart(<ProductCard product={mockProduct} />);
    
    expect(screen.getByText('Nannys Baby Wipes')).toBeInTheDocument();
    expect(screen.getByText('৳250')).toBeInTheDocument();
    expect(screen.getByText('৳300')).toHaveClass('line-through');
    expect(screen.getByText('4.5')).toBeInTheDocument();
  });

  it('TC-UI-002: displays discount percentage', () => {
    renderWithCart(<ProductCard product={mockProduct} />);
    
    // (300-250)/300 = 16.67% ≈ 17%
    expect(screen.getByText('-17%')).toBeInTheDocument();
  });

  it('TC-UI-003: displays out of stock when stock is 0', () => {
    const outOfStockProduct = { ...mockProduct, stock: 0 };
    renderWithCart(<ProductCard product={outOfStockProduct} />);
    
    expect(screen.getByText('Out of Stock')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /add to cart/i })).toBeDisabled();
  });

  it('TC-UI-004: calls addToCart when button clicked', async () => {
    const addToCart = jest.fn();
    renderWithCart(
      <ProductCard product={mockProduct} onAddToCart={addToCart} />
    );
    
    await userEvent.click(screen.getByRole('button', { name: /add to cart/i }));
    
    expect(addToCart).toHaveBeenCalledWith(mockProduct.id, 1);
  });

  it('TC-UI-005: shows quantity selector when enabled', async () => {
    renderWithCart(<ProductCard product={mockProduct} showQuantity />);
    
    const quantityInput = screen.getByRole('spinbutton');
    expect(quantityInput).toHaveValue(1);
    
    await userEvent.clear(quantityInput);
    await userEvent.type(quantityInput, '3');
    
    expect(quantityInput).toHaveValue(3);
  });

  it('TC-UI-006: prevents quantity above stock', async () => {
    renderWithCart(<ProductCard product={mockProduct} showQuantity />);
    
    const quantityInput = screen.getByRole('spinbutton');
    await userEvent.clear(quantityInput);
    await userEvent.type(quantityInput, '100'); // Above stock of 50
    
    // Should cap at max stock
    expect(quantityInput).toHaveValue(50);
  });
});
```

#### Cart Hook Tests

```typescript
// src/hooks/__tests__/useCart.test.ts
import { renderHook, act } from '@testing-library/react';
import { useCart } from '../useCart';
import { CartProvider } from '@/contexts/CartContext';

const wrapper = ({ children }: { children: React.ReactNode }) => (
  <CartProvider>{children}</CartProvider>
);

describe('useCart', () => {
  it('TC-HOOK-001: initializes with empty cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper });
    
    expect(result.current.items).toEqual([]);
    expect(result.current.total).toBe(0);
    expect(result.current.itemCount).toBe(0);
  });

  it('TC-HOOK-002: adds item to cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 2);
    });
    
    expect(result.current.items).toHaveLength(1);
    expect(result.current.items[0].quantity).toBe(2);
    expect(result.current.total).toBe(500);
  });

  it('TC-HOOK-003: updates quantity for existing item', () => {
    const { result } = renderHook(() => useCart(), { wrapper });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 1);
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 2);
    });
    
    expect(result.current.items).toHaveLength(1);
    expect(result.current.items[0].quantity).toBe(3);
  });

  it('TC-HOOK-004: removes item from cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 1);
      result.current.removeItem('1');
    });
    
    expect(result.current.items).toHaveLength(0);
    expect(result.current.total).toBe(0);
  });

  it('TC-HOOK-005: clears cart', () => {
    const { result } = renderHook(() => useCart(), { wrapper });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 1);
      result.current.addItem({ id: '2', name: 'Test2', price: 500 }, 1);
      result.current.clearCart();
    });
    
    expect(result.current.items).toHaveLength(0);
    expect(result.current.itemCount).toBe(0);
  });

  it('TC-HOOK-006: calculates total correctly with multiple items', () => {
    const { result } = renderHook(() => useCart(), { wrapper });
    
    act(() => {
      result.current.addItem({ id: '1', name: 'Test', price: 250 }, 2);
      result.current.addItem({ id: '2', name: 'Test2', price: 500 }, 1);
    });
    
    expect(result.current.total).toBe(1000); // 2*250 + 1*500
    expect(result.current.itemCount).toBe(3); // 2 + 1
  });
});
```

### 3.2 Utility Function Tests

```typescript
// src/utils/__tests__/formatters.test.ts
import { formatPrice, formatPhone, formatDate } from '../formatters';

describe('formatPrice', () => {
  it('TC-FMT-001: formats price with BDT symbol', () => {
    expect(formatPrice(250)).toBe('৳250');
    expect(formatPrice(1250.50)).toBe('৳1,250.50');
  });

  it('TC-FMT-002: handles zero and negative', () => {
    expect(formatPrice(0)).toBe('৳0');
    expect(formatPrice(-100)).toBe('-৳100');
  });
});

describe('formatPhone', () => {
  it('TC-FMT-003: formats phone numbers consistently', () => {
    expect(formatPhone('01712345678')).toBe('+880 1712-345678');
    expect(formatPhone('+8801712345678')).toBe('+880 1712-345678');
  });

  it('TC-FMT-004: returns empty string for invalid input', () => {
    expect(formatPhone('')).toBe('');
    expect(formatPhone('invalid')).toBe('');
  });
});

describe('formatDate', () => {
  it('TC-FMT-005: formats date in Bangladesh locale', () => {
    const date = new Date('2026-02-08');
    expect(formatDate(date)).toBe('08 February 2026');
  });

  it('TC-FMT-006: handles relative dates', () => {
    const today = new Date();
    expect(formatDate(today, { relative: true })).toBe('Today');
  });
});
```

---

## 4. Test Case Catalog

### 4.1 Backend Test Cases Summary

| Test ID | Module | Test Case | Priority | Status |
|---------|--------|-----------|----------|--------|
| TC-PROD-001 | Product | Create product with valid data | P1 | Planned |
| TC-PROD-002 | Product | Product price must be positive | P1 | Planned |
| TC-PROD-003 | Product | Product SKU must be unique | P1 | Planned |
| TC-PROD-004 | Product | Calculate product margin | P2 | Planned |
| TC-PROD-005 | Product | Check stock availability | P1 | Planned |
| TC-PROD-006 | Product | Update stock quantity | P1 | Planned |
| TC-ORD-001 | Order | Create order with valid data | P1 | Planned |
| TC-ORD-002 | Order | Order must have customer | P1 | Planned |
| TC-ORD-003 | Order | Confirm order reduces stock | P1 | Planned |
| TC-ORD-004 | Order | Cannot confirm if insufficient stock | P1 | Planned |
| TC-ORD-005 | Order | Calculate order total | P1 | Planned |
| TC-ORD-006 | Order | Cancel order restores stock | P1 | Planned |
| TC-PAY-001 | Payment | Create payment transaction | P1 | Planned |
| TC-PAY-002 | Payment | Payment amount must be positive | P1 | Planned |
| TC-PAY-003 | Payment | Payment state transitions | P1 | Planned |
| TC-PAY-004 | Payment | Payment reference must be unique | P1 | Planned |
| TC-CART-001 | Cart | Add item to cart | P1 | Planned |
| TC-CART-002 | Cart | Cannot add out of stock item | P1 | Planned |
| TC-CART-003 | Cart | Calculate cart total | P1 | Planned |
| TC-CART-004 | Cart | Apply discount to cart | P2 | Planned |
| TC-VAL-001 | Utils | Validate phone numbers | P1 | Planned |
| TC-VAL-002 | Utils | Validate email addresses | P1 | Planned |
| TC-VAL-003 | Utils | Validate password strength | P1 | Planned |

### 4.2 Frontend Test Cases Summary

| Test ID | Component | Test Case | Priority | Status |
|---------|-----------|-----------|----------|--------|
| TC-UI-001 | ProductCard | Renders product information | P1 | Planned |
| TC-UI-002 | ProductCard | Displays discount percentage | P2 | Planned |
| TC-UI-003 | ProductCard | Displays out of stock | P1 | Planned |
| TC-UI-004 | ProductCard | Calls addToCart on click | P1 | Planned |
| TC-UI-005 | ProductCard | Shows quantity selector | P2 | Planned |
| TC-UI-006 | ProductCard | Prevents quantity above stock | P1 | Planned |
| TC-HOOK-001 | useCart | Initializes with empty cart | P1 | Planned |
| TC-HOOK-002 | useCart | Adds item to cart | P1 | Planned |
| TC-HOOK-003 | useCart | Updates quantity | P1 | Planned |
| TC-HOOK-004 | useCart | Removes item | P1 | Planned |
| TC-HOOK-005 | useCart | Clears cart | P1 | Planned |
| TC-HOOK-006 | useCart | Calculates total | P1 | Planned |
| TC-FMT-001 | Formatters | Formats price with BDT | P1 | Planned |
| TC-FMT-002 | Formatters | Handles zero/negative | P2 | Planned |
| TC-FMT-003 | Formatters | Formats phone numbers | P1 | Planned |
| TC-FMT-004 | Formatters | Handles invalid phone | P2 | Planned |
| TC-FMT-005 | Formatters | Formats date | P2 | Planned |
| TC-FMT-006 | Formatters | Handles relative dates | P2 | Planned |

---

## 5. Coverage Requirements

### 5.1 Minimum Coverage Thresholds

```yaml
# .codecov.yml
coverage:
  status:
    project:
      default:
        target: 85%
        threshold: 2%
      backend:
        target: 90%
        paths:
          - "custom_addons/**/*.py"
      frontend:
        target: 80%
        paths:
          - "src/**/*.ts"
          - "src/**/*.tsx"
    
    patch:
      default:
        target: 80%
        threshold: 2%

  ignore:
    - "**/migrations/**"
    - "**/tests/**"
    - "**/*.config.*"
    - "**/*.d.ts"
```

### 5.2 Coverage Reporting

```bash
# Run tests with coverage
pytest --cov=custom_addons --cov-report=html --cov-report=xml

# Check coverage
pytest --cov=custom_addons --cov-fail-under=90

# Generate HTML report
pytest --cov=custom_addons --cov-report=html:coverage_html
```

---

**End of Unit Test Specification Document**
