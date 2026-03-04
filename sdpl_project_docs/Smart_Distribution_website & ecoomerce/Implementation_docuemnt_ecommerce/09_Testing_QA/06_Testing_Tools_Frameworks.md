# Testing Tools & Frameworks
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-006-TTF |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Tech Lead / QA Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Overview](#1-overview)
2. [Backend Testing Stack](#2-backend-testing-stack)
3. [Frontend Testing Stack](#3-frontend-testing-stack)
4. [E2E Testing Stack](#4-e2e-testing-stack)
5. [Performance Testing Stack](#5-performance-testing-stack)
6. [Security Testing Stack](#6-security-testing-stack)
7. [Test Management Tools](#7-test-management-tools)
8. [CI/CD Integration](#8-cicd-integration)

---

## 1. Overview

### 1.1 Testing Tool Philosophy

| Principle | Implementation |
|-----------|---------------|
| **Industry Standard** | Use tools with strong community support |
| **Integration First** | Tools must integrate with CI/CD pipeline |
| **Developer Friendly** | Easy to write, run, and debug tests |
| **Maintainable** | Clear structure, good documentation |
| **Scalable** | Handle growth in test suite size |

### 1.2 Tool Selection Matrix

| Test Type | Primary Tool | Version | Alternative | Rationale |
|-----------|-------------|---------|-------------|-----------|
| Backend Unit | pytest | 8.0+ | unittest | Python standard, rich ecosystem |
| Frontend Unit | Jest | 29.0+ | Vitest | React ecosystem standard |
| Component | React Testing Library | 14.0+ | Enzyme | Best practices, accessible |
| E2E | Playwright | 1.40+ | Cypress | Modern, reliable, parallel |
| API | pytest + requests | Latest | Postman | Code-based, version controlled |
| Performance | k6 | 0.48+ | JMeter | Developer-friendly, code-based |
| Security | OWASP ZAP | 2.14+ | Burp Suite | Open source, CI/CD ready |
| Mocking | WireMock | 3.3+ | Mountebank | Flexible, Docker-friendly |

---

## 2. Backend Testing Stack

### 2.1 pytest Configuration

```python
# pytest.ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*

addopts = 
    -v
    --tb=short
    --strict-markers
    --cov=custom_addons
    --cov-report=term-missing
    --cov-report=html:reports/coverage
    --cov-report=xml:reports/coverage.xml
    --html=reports/pytest-report.html
    --self-contained-html

markers =
    unit: Unit tests
    integration: Integration tests
    api: API tests
    slow: Slow running tests
    smoke: Smoke tests
    skip_in_ci: Skip in CI environment
```

### 2.2 pytest Fixtures

```python
# tests/conftest.py
import pytest
import factory
from faker import Faker
from odoo.tests.common import TransactionCase, HttpCase

fake = Faker()

# Database Fixtures
@pytest.fixture(scope='session')
def odoo_env():
    """Provide Odoo environment for tests"""
    # Setup
    registry = RegistryManager.get('smart_distribution_test')
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        yield env
        cr.rollback()

@pytest.fixture
def db_cursor(odoo_env):
    """Provide database cursor"""
    cursor = odoo_env.cr
    yield cursor
    cursor.rollback()

# Test Data Fixtures
@pytest.fixture
def test_customer(odoo_env):
    """Create test customer"""
    customer = odoo_env['res.partner'].create({
        'name': 'Test Customer',
        'phone': '+8801712345678',
        'email': 'test@example.com',
        'customer_rank': 1
    })
    yield customer
    customer.unlink()

@pytest.fixture
def test_product(odoo_env):
    """Create test product"""
    product = odoo_env['product.product'].create({
        'name': 'Test Product',
        'default_code': 'TEST-001',
        'list_price': 250.00,
        'standard_price': 180.00,
        'type': 'product',
        'qty_available': 100
    })
    yield product
    product.unlink()

@pytest.fixture
def test_order(odoo_env, test_customer, test_product):
    """Create test order"""
    order = odoo_env['sale.order'].create({
        'partner_id': test_customer.id,
        'order_line': [(0, 0, {
            'product_id': test_product.id,
            'product_uom_qty': 2,
            'price_unit': 250.00
        })]
    })
    yield order
    order.unlink()

# API Fixtures
@pytest.fixture
def api_client():
    """Provide test API client"""
    from tests.utils import TestAPIClient
    return TestAPIClient(base_url='http://localhost:8069')

@pytest.fixture
def auth_token(api_client):
    """Get authentication token"""
    response = api_client.post('/api/v1/auth/login', json={
        'login': 'test_admin',
        'password': 'test123'
    })
    return response.json()['token']
```

### 2.3 Custom Test Utilities

```python
# tests/utils.py
import requests
import json
from typing import Dict, Any

class TestAPIClient:
    """HTTP client for API testing"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.headers = {'Content-Type': 'application/json'}
    
    def set_auth_token(self, token: str):
        """Set authentication token"""
        self.headers['Authorization'] = f'Bearer {token}'
    
    def get(self, path: str, **kwargs) -> requests.Response:
        """Make GET request"""
        return self.session.get(
            f'{self.base_url}{path}',
            headers=self.headers,
            **kwargs
        )
    
    def post(self, path: str, json: Dict = None, **kwargs) -> requests.Response:
        """Make POST request"""
        return self.session.post(
            f'{self.base_url}{path}',
            headers=self.headers,
            json=json,
            **kwargs
        )
    
    def put(self, path: str, json: Dict = None, **kwargs) -> requests.Response:
        """Make PUT request"""
        return self.session.put(
            f'{self.base_url}{path}',
            headers=self.headers,
            json=json,
            **kwargs
        )
    
    def delete(self, path: str, **kwargs) -> requests.Response:
        """Make DELETE request"""
        return self.session.delete(
            f'{self.base_url}{path}',
            headers=self.headers,
            **kwargs
        )

class OdooTestCase(TransactionCase):
    """Base test case for Odoo tests"""
    
    def setUp(self):
        super().setUp()
        self.env = self.env(context=dict(self.env.context, tracking_disable=True))
    
    def create_customer(self, **kwargs):
        """Helper to create customer"""
        defaults = {
            'name': 'Test Customer',
            'phone': '+8801712345678',
            'email': 'test@example.com'
        }
        defaults.update(kwargs)
        return self.env['res.partner'].create(defaults)
    
    def create_product(self, **kwargs):
        """Helper to create product"""
        defaults = {
            'name': 'Test Product',
            'default_code': f'TEST-{self.env.cr.execute("SELECT nextval(\"product_code_seq\")")}',
            'list_price': 250.00,
            'type': 'product'
        }
        defaults.update(kwargs)
        return self.env['product.product'].create(defaults)
```

### 2.4 Coverage Configuration

```ini
# .coveragerc
[run]
source = custom_addons
omit = 
    */tests/*
    */migrations/*
    */__manifest__.py
    */__init__.py
branch = True

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
    if TYPE_CHECKING:

precision = 2
show_missing = True
skip_covered = False

[html]
directory = reports/coverage-html
```

---

## 3. Frontend Testing Stack

### 3.1 Jest Configuration

```javascript
// jest.config.js
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'jsdom',
  roots: ['<rootDir>/src'],
  testMatch: [
    '**/__tests__/**/*.+(ts|tsx|js)',
    '**/*.(test|spec).+(ts|tsx|js)'
  ],
  transform: {
    '^.+\\.(ts|tsx)$': 'ts-jest',
  },
  moduleNameMapping: {
    '^@/(.*)$': '<rootDir>/src/$1',
    '^@components/(.*)$': '<rootDir>/src/components/$1',
    '^@hooks/(.*)$': '<rootDir>/src/hooks/$1',
    '^@utils/(.*)$': '<rootDir>/src/utils/$1',
    '\\.(css|less|scss|sass)$': 'identity-obj-proxy',
  },
  setupFilesAfterEnv: ['<rootDir>/jest.setup.js'],
  coverageDirectory: 'reports/coverage',
  coverageReporters: ['text', 'lcov', 'html'],
  collectCoverageFrom: [
    'src/**/*.{ts,tsx}',
    '!src/**/*.d.ts',
    '!src/**/__tests__/**',
    '!src/**/*.stories.{ts,tsx}',
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80,
    },
  },
  testTimeout: 10000,
};
```

```javascript
// jest.setup.js
import '@testing-library/jest-dom';
import { server } from './src/mocks/server';

// MSW setup for API mocking
beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

// Mock next/router
jest.mock('next/router', () => ({
  useRouter: () => ({
    route: '/',
    pathname: '/',
    query: {},
    asPath: '/',
    push: jest.fn(),
    replace: jest.fn(),
  }),
}));

// Mock next/image
jest.mock('next/image', () => ({
  __esModule: true,
  default: (props) => {
    return <img {...props} />;
  },
}));
```

### 3.2 React Testing Library

```typescript
// src/components/ProductCard/__tests__/ProductCard.test.tsx
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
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

const renderWithProviders = (component: React.ReactNode) => {
  return render(
    <CartProvider>
      {component}
    </CartProvider>
  );
};

describe('ProductCard', () => {
  it('renders product information correctly', () => {
    renderWithProviders(<ProductCard product={mockProduct} />);
    
    expect(screen.getByText('Nannys Baby Wipes')).toBeInTheDocument();
    expect(screen.getByText('৳250')).toBeInTheDocument();
    expect(screen.getByText('৳300')).toHaveClass('line-through');
    expect(screen.getByText('4.5')).toBeInTheDocument();
    expect(screen.getByText('(128)')).toBeInTheDocument();
  });

  it('displays out of stock message when stock is 0', () => {
    const outOfStockProduct = { ...mockProduct, stock: 0 };
    renderWithProviders(<ProductCard product={outOfStockProduct} />);
    
    expect(screen.getByText('Out of Stock')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /add to cart/i })).toBeDisabled();
  });

  it('adds product to cart when clicked', async () => {
    const user = userEvent.setup();
    const addToCart = jest.fn();
    
    renderWithProviders(
      <ProductCard product={mockProduct} onAddToCart={addToCart} />
    );
    
    const addButton = screen.getByRole('button', { name: /add to cart/i });
    await user.click(addButton);
    
    expect(addToCart).toHaveBeenCalledWith(mockProduct.id);
  });

  it('navigates to product page when clicked', async () => {
    const user = userEvent.setup();
    const push = jest.fn();
    jest.spyOn(require('next/router'), 'useRouter').mockReturnValue({ push });
    
    renderWithProviders(<ProductCard product={mockProduct} />);
    
    const productLink = screen.getByRole('link', { name: /nannys baby wipes/i });
    await user.click(productLink);
    
    expect(push).toHaveBeenCalledWith('/products/nannys-baby-wipes');
  });

  it('shows loading state while adding to cart', async () => {
    const user = userEvent.setup();
    const addToCart = jest.fn(() => new Promise(resolve => setTimeout(resolve, 1000)));
    
    renderWithProviders(
      <ProductCard product={mockProduct} onAddToCart={addToCart} />
    );
    
    const addButton = screen.getByRole('button', { name: /add to cart/i });
    await user.click(addButton);
    
    expect(screen.getByText(/adding/i)).toBeInTheDocument();
    expect(addButton).toBeDisabled();
  });
});
```

### 3.3 MSW (Mock Service Worker)

```typescript
// src/mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  // Product API
  rest.get('/api/v1/products', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        success: true,
        count: 2,
        products: [
          {
            id: 1,
            name: 'Nannys Baby Wipes',
            price: 250,
            stock: 50,
          },
          {
            id: 2,
            name: 'SmartCare Adult Diapers',
            price: 450,
            stock: 30,
          },
        ],
      })
    );
  }),

  rest.get('/api/v1/products/:id', (req, res, ctx) => {
    const { id } = req.params;
    return res(
      ctx.status(200),
      ctx.json({
        success: true,
        product: {
          id: Number(id),
          name: 'Nannys Baby Wipes',
          price: 250,
          description: 'Premium quality baby wipes',
          stock: 50,
          images: ['/images/wipes-1.jpg'],
        },
      })
    );
  }),

  // Cart API
  rest.post('/api/v1/cart/items', async (req, res, ctx) => {
    const body = await req.json();
    return res(
      ctx.status(201),
      ctx.json({
        success: true,
        cartItem: {
          id: Date.now(),
          productId: body.productId,
          quantity: body.quantity,
        },
      })
    );
  }),

  // Auth API
  rest.post('/api/v1/auth/login', async (req, res, ctx) => {
    const body = await req.json();
    
    if (body.phone === '+8801712345678' && body.otp === '123456') {
      return res(
        ctx.status(200),
        ctx.json({
          success: true,
          token: 'mock-jwt-token',
          user: {
            id: 1,
            name: 'Test User',
            phone: body.phone,
          },
        })
      );
    }
    
    return res(
      ctx.status(401),
      ctx.json({
        success: false,
        error: 'Invalid credentials',
      })
    );
  }),
];

// src/mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

---

## 4. E2E Testing Stack

### 4.1 Playwright Configuration

```typescript
// playwright.config.ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: [
    ['html', { outputFolder: 'reports/playwright-report' }],
    ['junit', { outputFile: 'reports/playwright-junit.xml' }],
    ['list'],
  ],
  
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
    actionTimeout: 15000,
    navigationTimeout: 15000,
  },

  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] },
    },
    {
      name: 'webkit',
      use: { ...devices['Desktop Safari'] },
    },
    {
      name: 'Mobile Chrome',
      use: { ...devices['Pixel 5'] },
    },
    {
      name: 'Mobile Safari',
      use: { ...devices['iPhone 12'] },
    },
  ],

  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
    timeout: 120000,
  },
});
```

### 4.2 Playwright Test Examples

```typescript
// e2e/checkout.spec.ts
import { test, expect } from '@playwright/test';
import { CheckoutPage } from './pages/CheckoutPage';
import { ProductPage } from './pages/ProductPage';

test.describe('Checkout Flow', () => {
  test.beforeEach(async ({ page }) => {
    // Reset state
    await page.context().clearCookies();
    await page.goto('/');
  });

  test('completes checkout with bKash payment', async ({ page }) => {
    const productPage = new ProductPage(page);
    const checkoutPage = new CheckoutPage(page);

    // Add product to cart
    await productPage.goto('nannys-baby-wipes');
    await productPage.addToCart(2);
    
    // Proceed to checkout
    await checkoutPage.goto();
    await checkoutPage.fillShippingDetails({
      name: 'Test Customer',
      phone: '+8801712345678',
      address: 'House 12, Road 5, Dhanmondi',
      city: 'Dhaka',
    });
    
    // Select payment
    await checkoutPage.selectPaymentMethod('bkash');
    
    // Place order
    await checkoutPage.placeOrder();
    
    // Verify redirect to bKash
    await expect(page).toHaveURL(/.*bkash.*/);
  });

  test('validates phone number format', async ({ page }) => {
    const checkoutPage = new CheckoutPage(page);
    await checkoutPage.goto();
    
    await checkoutPage.fillShippingDetails({
      phone: '12345', // Invalid
    });
    
    await checkoutPage.placeOrder();
    
    await expect(checkoutPage.phoneError).toContainText('Invalid phone number');
  });

  test('calculates shipping based on zone', async ({ page }) => {
    const checkoutPage = new CheckoutPage(page);
    await checkoutPage.goto();
    
    // Inside Dhaka
    await checkoutPage.selectCity('Dhaka');
    await expect(checkoutPage.shippingCost).toContainText('৳60');
    
    // Outside Dhaka
    await checkoutPage.selectCity('Chittagong');
    await expect(checkoutPage.shippingCost).toContainText('৳120');
  });
});
```

### 4.3 Page Object Model

```typescript
// e2e/pages/BasePage.ts
export class BasePage {
  constructor(protected page: Page) {}

  async goto(path: string) {
    await this.page.goto(path);
    await this.page.waitForLoadState('networkidle');
  }

  async waitForElement(selector: string, timeout = 5000) {
    await this.page.waitForSelector(selector, { timeout });
  }

  async getText(selector: string): Promise<string> {
    return this.page.locator(selector).innerText();
  }
}

// e2e/pages/CheckoutPage.ts
import { BasePage } from './BasePage';

export class CheckoutPage extends BasePage {
  // Selectors
  readonly nameInput = '[data-testid="shipping-name"]';
  readonly phoneInput = '[data-testid="shipping-phone"]';
  readonly addressInput = '[data-testid="shipping-address"]';
  readonly citySelect = '[data-testid="shipping-city"]';
  readonly placeOrderButton = '[data-testid="place-order-button"]';
  readonly phoneError = '[data-testid="phone-error"]';
  readonly shippingCost = '[data-testid="shipping-cost"]';

  async fillShippingDetails(details: {
    name?: string;
    phone?: string;
    address?: string;
    city?: string;
  }) {
    if (details.name) {
      await this.page.fill(this.nameInput, details.name);
    }
    if (details.phone) {
      await this.page.fill(this.phoneInput, details.phone);
    }
    if (details.address) {
      await this.page.fill(this.addressInput, details.address);
    }
    if (details.city) {
      await this.page.selectOption(this.citySelect, details.city);
    }
  }

  async selectPaymentMethod(method: 'bkash' | 'nagad' | 'cod' | 'card') {
    await this.page.click(`[data-testid="payment-${method}"]`);
  }

  async placeOrder() {
    await this.page.click(this.placeOrderButton);
  }

  async selectCity(city: string) {
    await this.page.selectOption(this.citySelect, city);
  }
}
```

---

## 5. Performance Testing Stack

### 5.1 k6 Configuration

```javascript
// performance/load-test.js
import http from 'k6/http';
import { check, sleep, group } from 'k6';
import { Rate, Trend } from 'k6/metrics';

// Custom metrics
const errorRate = new Rate('errors');
const apiResponseTime = new Trend('api_response_time');

export const options = {
  stages: [
    { duration: '2m', target: 50 },   // Ramp up
    { duration: '5m', target: 50 },   // Steady state
    { duration: '2m', target: 100 },  // Ramp up
    { duration: '5m', target: 100 },  // Steady state
    { duration: '2m', target: 200 },  // Stress test
    { duration: '5m', target: 200 },  // Sustained load
    { duration: '2m', target: 0 },    // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<1500'], // 95% under 1.5s
    http_req_failed: ['rate<0.01'],    // Error rate < 1%
    errors: ['rate<0.05'],             // Custom error rate < 5%
  },
  ext: {
    loadimpact: {
      distribution: {
        'amazon:bd:dhaka': { loadZone: 'amazon:bd:dhaka', percent: 100 },
      },
    },
  },
};

export default function () {
  group('Homepage', () => {
    const homeRes = http.get('https://shop.smartdistributionbd.com');
    const homeSuccess = check(homeRes, {
      'homepage status is 200': (r) => r.status === 200,
      'homepage loads < 2s': (r) => r.timings.duration < 2000,
    });
    errorRate.add(!homeSuccess);
    sleep(1);
  });

  group('Product List', () => {
    const listRes = http.get('https://shop.smartdistributionbd.com/products');
    const listSuccess = check(listRes, {
      'product list status is 200': (r) => r.status === 200,
      'product list loads < 3s': (r) => r.timings.duration < 3000,
    });
    errorRate.add(!listSuccess);
    sleep(2);
  });

  group('Product Detail', () => {
    const detailRes = http.get('https://shop.smartdistributionbd.com/products/nannys-baby-wipes');
    const detailSuccess = check(detailRes, {
      'product detail status is 200': (r) => r.status === 200,
      'product detail loads < 3s': (r) => r.timings.duration < 3000,
    });
    errorRate.add(!detailSuccess);
    sleep(2);
  });

  group('API - Products', () => {
    const apiRes = http.get('https://api.smartdistributionbd.com/api/v1/products?limit=20');
    apiResponseTime.add(apiRes.timings.duration);
    const apiSuccess = check(apiRes, {
      'api status is 200': (r) => r.status === 200,
      'api response < 500ms': (r) => r.timings.duration < 500,
    });
    errorRate.add(!apiSuccess);
    sleep(1);
  });
}
```

### 5.2 Lighthouse CI

```json
// lighthouserc.js
module.exports = {
  ci: {
    collect: {
      url: [
        'http://localhost:3000/',
        'http://localhost:3000/products',
        'http://localhost:3000/products/nannys-baby-wipes',
        'http://localhost:3000/cart',
      ],
      numberOfRuns: 3,
    },
    assert: {
      assertions: {
        'categories:performance': ['error', { minScore: 0.8 }],
        'categories:accessibility': ['error', { minScore: 0.9 }],
        'categories:best-practices': ['error', { minScore: 0.9 }],
        'categories:seo': ['error', { minScore: 0.9 }],
        'first-contentful-paint': ['error', { maxNumericValue: 1800 }],
        'largest-contentful-paint': ['error', { maxNumericValue: 2500 }],
        'cumulative-layout-shift': ['error', { maxNumericValue: 0.1 }],
      },
    },
    upload: {
      target: 'temporary-public-storage',
    },
  },
};
```

---

## 6. Security Testing Stack

### 6.1 OWASP ZAP Integration

```yaml
# .github/workflows/security.yml
name: Security Scan

on:
  schedule:
    - cron: '0 2 * * 0'  # Weekly on Sunday
  workflow_dispatch:

jobs:
  zap-scan:
    runs-on: ubuntu-latest
    steps:
      - name: ZAP Baseline Scan
        uses: zaproxy/action-baseline@v0.10.0
        with:
          target: 'https://staging.smartdistributionbd.com'
          rules_file_name: '.zap/rules.tsv'
          cmd_options: '-a'

      - name: Upload ZAP Report
        uses: actions/upload-artifact@v3
        with:
          name: zap-report
          path: report_*
```

### 6.2 Security Test Cases

```python
# tests/security/test_security.py
import requests
import pytest

class TestSecurity:
    """Security test cases"""
    
    def test_sql_injection_protection(self, api_client):
        """Test SQL injection prevention"""
        malicious_inputs = [
            "' OR '1'='1",
            "'; DROP TABLE users; --",
            "1' UNION SELECT * FROM passwords --",
        ]
        
        for payload in malicious_inputs:
            response = api_client.get(f'/api/v1/products', 
                params={'search': payload})
            # Should not return database errors
            assert response.status_code in [200, 400]
            assert 'sql' not in response.text.lower()
            assert 'database' not in response.text.lower()
    
    def test_xss_protection(self, api_client):
        """Test XSS prevention"""
        xss_payload = '<script>alert("xss")</script>'
        
        response = api_client.post('/api/v1/contact', json={
            'name': xss_payload,
            'message': 'Test message'
        })
        
        # Check that script tags are escaped
        assert '<script>' not in response.text
    
    def test_authentication_required(self, api_client):
        """Test protected endpoints require auth"""
        protected_endpoints = [
            '/api/v1/orders',
            '/api/v1/user/profile',
            '/api/v1/cart',
        ]
        
        for endpoint in protected_endpoints:
            response = api_client.get(endpoint)
            assert response.status_code == 401
```

---

## 7. Test Management Tools

### 7.1 TestRail Integration

```python
# tests/utils/testrail.py
import requests
from typing import Dict, List

class TestRailClient:
    """TestRail API client for test case management"""
    
    def __init__(self, base_url: str, username: str, api_key: str):
        self.base_url = base_url
        self.auth = (username, api_key)
    
    def create_test_run(self, project_id: int, suite_id: int, name: str) -> int:
        """Create new test run"""
        response = requests.post(
            f'{self.base_url}/index.php?/api/v2/add_run/{project_id}',
            auth=self.auth,
            json={
                'suite_id': suite_id,
                'name': name,
                'include_all': True
            }
        )
        return response.json()['id']
    
    def add_result(self, run_id: int, case_id: int, status: str, comment: str = ''):
        """Add test result"""
        status_ids = {
            'passed': 1,
            'blocked': 2,
            'untested': 3,
            'retest': 4,
            'failed': 5
        }
        
        requests.post(
            f'{self.base_url}/index.php?/api/v2/add_result_for_case/{run_id}/{case_id}',
            auth=self.auth,
            json={
                'status_id': status_ids.get(status, 3),
                'comment': comment
            }
        )
```

---

## 8. CI/CD Integration

### 8.1 GitHub Actions Complete Pipeline

```yaml
# .github/workflows/complete-pipeline.yml
name: Complete Test Pipeline

on: [push, pull_request]

jobs:
  # 1. Code Quality
  lint-and-format:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Python Lint
        run: |
          pip install flake8 black
          flake8 custom_addons/ --max-line-length=88
          black --check custom_addons/
      
      - name: JavaScript Lint
        run: |
          npm ci
          npm run lint
          npm run format:check

  # 2. Unit Tests
  unit-tests:
    runs-on: ubuntu-latest
    needs: lint-and-format
    steps:
      - uses: actions/checkout@v4
      
      - name: Backend Unit Tests
        run: |
          pip install -r requirements.txt
          pytest tests/unit -v --cov --cov-report=xml
      
      - name: Frontend Unit Tests
        run: |
          npm ci
          npm test -- --coverage --watchAll=false

  # 3. Integration Tests
  integration-tests:
    runs-on: ubuntu-latest
    needs: unit-tests
    services:
      postgres:
        image: postgres:15.6
        env:
          POSTGRES_DB: test
          POSTGRES_USER: test
          POSTGRES_PASSWORD: test
        ports:
          - 5432:5432
    steps:
      - uses: actions/checkout@v4
      - name: Run Integration Tests
        run: pytest tests/integration -v

  # 4. E2E Tests
  e2e-tests:
    runs-on: ubuntu-latest
    needs: integration-tests
    steps:
      - uses: actions/checkout@v4
      - name: Run Playwright Tests
        run: |
          npm ci
          npx playwright install --with-deps
          npx playwright test

  # 5. Performance Tests (on schedule)
  performance-tests:
    runs-on: ubuntu-latest
    if: github.event_name == 'schedule'
    steps:
      - uses: actions/checkout@v4
      - name: Run k6 Tests
        uses: grafana/k6-action@v0.3.1
        with:
          filename: performance/load-test.js

  # 6. Security Scan
  security-scan:
    runs-on: ubuntu-latest
    needs: e2e-tests
    steps:
      - uses: actions/checkout@v4
      - name: Run Security Tests
        run: pytest tests/security -v
      - name: OWASP ZAP Scan
        uses: zaproxy/action-baseline@v0.10.0
        with:
          target: 'https://staging.smartdistributionbd.com'
```

---

**End of Testing Tools & Frameworks Document**
