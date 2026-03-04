# Test Approach & Methodology
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-003-TAM |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Test Levels](#2-test-levels)
3. [Test Design Techniques](#3-test-design-techniques)
4. [Test Execution Methodology](#4-test-execution-methodology)
5. [Test Type-Specific Approaches](#5-test-type-specific-approaches)
6. [Regression Testing Approach](#6-regression-testing-approach)
7. [Exploratory Testing](#7-exploratory-testing)

---

## 1. Introduction

### 1.1 Purpose

This document defines the detailed testing approaches and methodologies for the Smart Distribution E-Commerce project. It provides guidelines for test design, execution, and evaluation across all test types.

### 1.2 Testing Principles

1. **Testing shows presence of defects, not their absence**
2. **Exhaustive testing is impossible** - Risk-based prioritization
3. **Early testing saves time and cost** - Shift-left approach
4. **Defects cluster together** - Focus on high-risk areas
5. **Testing is context dependent** - Tailor approach to feature risk
6. **Absence-of-errors fallacy** - Validate business value, not just functionality

---

## 2. Test Levels

### 2.1 Unit Testing

#### 2.1.1 Scope
- Individual functions and methods
- Business logic validation
- Edge case handling
- Error condition testing

#### 2.1.2 Approach

**Backend (Python/Odoo):**
```python
# Example: Unit test for order validation
def test_validate_phone_number():
    """Test Bangladesh phone number validation"""
    # Valid numbers
    assert validate_phone('+8801712345678') == True
    assert validate_phone('01712345678') == True
    assert validate_phone('8801712345678') == True
    
    # Invalid numbers
    assert validate_phone('12345') == False
    assert validate_phone('') == False
    assert validate_phone('abcdefghij') == False
```

**Frontend (TypeScript/React):**
```typescript
// Example: Unit test for cart calculations
describe('calculateCartTotal', () => {
  it('calculates total with single item', () => {
    const items = [{ price: 250, quantity: 2 }];
    expect(calculateCartTotal(items)).toBe(500);
  });

  it('applies discount correctly', () => {
    const items = [{ price: 1000, quantity: 1 }];
    expect(calculateCartTotal(items, 10)).toBe(900);
  });
});
```

#### 2.1.3 Coverage Requirements
- Statement coverage: ≥90%
- Branch coverage: ≥85%
- Function coverage: 100%
- Line coverage: ≥90%

### 2.2 Integration Testing

#### 2.2.1 Scope
- API endpoint functionality
- Database interactions
- External service integrations
- Module interactions

#### 2.2.2 Approach

**Bottom-Up Integration:**
```
Database Layer → ORM Layer → Service Layer → API Layer
     ↓              ↓             ↓            ↓
   Tested       Tested        Tested      Tested
   First        Second        Third       Fourth
```

**API Integration Testing:**
```python
# Example: API integration test
def test_create_order_api(client, auth_headers):
    """Test order creation via API"""
    response = client.post('/api/v1/orders', 
        json={
            'customer_phone': '+8801712345678',
            'items': [{'product_id': 1, 'quantity': 2}],
            'payment_method': 'bkash'
        },
        headers=auth_headers
    )
    
    assert response.status_code == 201
    assert response.json['order_id'] is not None
    assert response.json['status'] == 'pending'
```

#### 2.2.3 Integration Test Types

| Integration Type | Focus | Test Method |
|-----------------|-------|-------------|
| Big Bang | All modules together | Limited use - risky |
| Incremental | Module by module | Primary approach |
| Sandwich | Top + Bottom simultaneously | For parallel development |

### 2.3 System Testing

#### 2.3.1 Scope
- End-to-end workflows
- Cross-functional scenarios
- System-wide requirements
- Non-functional attributes

#### 2.3.2 Approach

**Scenario-Based Testing:**
```
Scenario: Complete Purchase Journey
├── Step 1: Browse Products
├── Step 2: Add to Cart
├── Step 3: Checkout
├── Step 4: Payment
├── Step 5: Order Confirmation
└── Step 6: Track Order
```

**E2E Test Example (Playwright):**
```typescript
test('complete customer journey', async ({ page }) => {
  // Browse
  await page.goto('/products');
  await page.click('text=Nannys Baby Wipes');
  
  // Add to cart
  await page.fill('[name="quantity"]', '3');
  await page.click('text=Add to Cart');
  
  // Checkout
  await page.click('text=Proceed to Checkout');
  await page.fill('[name="phone"]', '+8801712345678');
  await page.fill('[name="address"]', 'House 12, Road 5, Dhaka');
  
  // Payment
  await page.click('text=bKash');
  await page.click('text=Place Order');
  
  // Verify
  await expect(page.locator('h1')).toContainText('Order Confirmed');
});
```

### 2.4 Acceptance Testing

#### 2.4.1 UAT Approach

**User Story Based:**
```
As a [Busy Mom Meera]
I want to [reorder my regular items quickly]
So that [I can save time on my weekly shopping]

Acceptance Criteria:
✓ One-click reorder from order history
✓ Items added to cart with previous quantities
✓ Saved address pre-selected
✓ Order completed in <2 minutes
```

#### 2.4.2 UAT Execution

| Phase | Activities | Duration |
|-------|-----------|----------|
| Preparation | Test data, environment, training | 3 days |
| Execution | Test case execution, defect logging | 10 days |
| Evaluation | Sign-off, go/no-go decision | 2 days |

---

## 3. Test Design Techniques

### 3.1 Black Box Techniques

#### 3.1.1 Equivalence Partitioning

**Phone Number Input:**
```
┌─────────────────────────────────────────────────────┐
│            EQUIVALENCE PARTITIONS                   │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Valid EPs                    Invalid EPs          │
│  ─────────                    ───────────          │
│                                                     │
│  EP1: +8801XXXXXXXXX          EP4: Non-numeric     │
│       (e.g., +8801712345678)        (e.g., abc)    │
│                                                     │
│  EP2: 01XXXXXXXXX             EP5: Wrong length    │
│       (e.g., 01712345678)           (e.g., 01712)  │
│                                                     │
│  EP3: 8801XXXXXXXXX           EP6: Wrong prefix    │
│       (e.g., 8801712345678)         (e.g., 02...)  │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Test Cases:**
| Test ID | Input | Expected Result | EP Covered |
|---------|-------|-----------------|------------|
| TC001 | +8801712345678 | Valid | EP1 |
| TC002 | 01712345678 | Valid | EP2 |
| TC003 | 8801712345678 | Valid | EP3 |
| TC004 | abcdef | Invalid | EP4 |
| TC005 | 01712 | Invalid | EP5 |
| TC006 | 02123456789 | Invalid | EP6 |

#### 3.1.2 Boundary Value Analysis

**Stock Quantity Validation:**
```
Valid Range: 0 to 9999

Boundaries:
├─ Lower boundary: 0 (valid)
├─ Lower boundary + 1: 1 (valid)
├─ Nominal: 5000 (valid)
├─ Upper boundary - 1: 9998 (valid)
└─ Upper boundary: 9999 (valid)

Invalid Boundaries:
├─ Lower boundary - 1: -1 (invalid)
└─ Upper boundary + 1: 10000 (invalid)
```

#### 3.1.3 Decision Table Testing

**Payment Method Selection:**

| Conditions | R1 | R2 | R3 | R4 | R5 | R6 |
|------------|----|----|----|----|----|----|
| Order Amount > BDT 5000 | Y | Y | N | N | Y | N |
| COD Available | Y | N | Y | N | - | - |
| Digital Payment Available | Y | Y | Y | Y | N | N |
| **Actions** | | | | | | |
| Show COD Option | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ |
| Show bKash Option | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Show Card Option | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Show "High Value" Warning | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ |

#### 3.1.4 State Transition Testing

**Order Lifecycle:**
```
                    ┌─────────────┐
         ┌─────────►│   Draft     │◄────────┐
         │          │  (created)  │         │
         │          └──────┬──────┘         │
         │                 │ confirm        │
         │                 ▼                │
         │          ┌─────────────┐         │
         │    cancel│  Confirmed  │         │
         │◄─────────┤  (stock     │────┐    │
         │          │  reserved)  │    │    │
         │          └──────┬──────┘    │    │
         │                 │ ship      │    │
         │                 ▼           │    │
         │          ┌─────────────┐    │    │
         │  cancel  │   Shipped   │    │    │
         │◄─────────┤  (tracking  │    │    │
         │          │  assigned)  │    │    │
         │          └──────┬──────┘    │    │
         │                 │ deliver   │    │
         │                 ▼           │    │
         │          ┌─────────────┐    │    │
         │          │  Delivered  │────┘    │
         │          │   (done)    │─────────┘
         │          └──────┬──────┘  reorder
         │                 │
         │          ┌──────┴──────┐
         └─────────►│   Cancelled │
                    │   (closed)  │
                    └─────────────┘
```

### 3.2 White Box Techniques

#### 3.2.1 Statement Coverage

```python
def calculate_discount(order_total, customer_type):
    """Calculate discount based on customer type"""
    if customer_type == 'VIP':           # Statement 1
        discount = 0.20                   # Statement 2
    elif customer_type == 'REGULAR':      # Statement 3
        discount = 0.10                   # Statement 4
    else:                                 # Statement 5
        discount = 0.05                   # Statement 6
    
    return order_total * discount         # Statement 7

# Test Cases for 100% Statement Coverage:
# TC1: customer_type='VIP' → covers statements 1,2,7
# TC2: customer_type='REGULAR' → covers statements 1,3,4,7
# TC3: customer_type='NEW' → covers statements 1,3,5,6,7
```

#### 3.2.2 Branch Coverage

```python
def can_checkout(cart_items, is_authenticated, stock_available):
    """Determine if checkout is allowed"""
    if not cart_items:                    # Branch 1: True/False
        return False, "Cart is empty"
    
    if not is_authenticated:              # Branch 2: True/False
        return False, "Please login"
    
    if not stock_available:               # Branch 3: True/False
        return False, "Item out of stock"
    
    return True, "Proceed to checkout"

# Test Cases for 100% Branch Coverage:
# TC1: cart_items=[] → Branch 1: True
# TC2: cart_items=[item], authenticated=False → Branch 1: False, Branch 2: True
# TC3: items exist, authenticated=True, stock=False → Branch 2: False, Branch 3: True
# TC4: items exist, authenticated=True, stock=True → Branch 3: False
```

### 3.3 Experience-Based Techniques

#### 3.3.1 Error Guessing

**Common E-Commerce Error Patterns:**

| Area | Common Errors | Test Focus |
|------|---------------|------------|
| Cart | Session timeout, concurrent access | Cart persistence, synchronization |
| Checkout | Double submission, network loss | Idempotency, error recovery |
| Payment | Currency conversion, timeout | Precision handling, retry logic |
| Inventory | Race conditions, overselling | Transaction integrity, locking |
| Search | Special characters, SQL injection | Input sanitization, escaping |

#### 3.3.2 Exploratory Testing Charters

```
Charter: Multi-Channel Inventory Consistency
Duration: 90 minutes
Tester: [Name]

Focus: Verify inventory consistency across D2C website and marketplaces

Areas to Explore:
1. Simultaneous purchases from different channels
2. Stock updates during active checkout
3. Failed sync recovery scenarios
4. Edge cases (last item, backorders)

Test Ideas:
• Buy last item on website while Foodpanda shows available
• Cancel order and verify stock return across channels
• Disconnect sync service mid-transaction
• Test with multiple warehouses

Notes:
[Tester fills during session]

Findings:
[Issues found, observations]
```

---

## 4. Test Execution Methodology

### 4.1 Test Execution Cycle

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Plan      │───►│  Prepare    │───►│  Execute    │───►│   Report    │
│             │    │             │    │             │    │             │
│ • Identify  │    │ • Setup env │    │ • Run tests │    │ • Results   │
│   scope     │    │ • Get data  │    │ • Log bugs  │    │ • Metrics   │
│ • Prioritize│    │ • Review    │    │ • Track     │    │ • Analysis  │
│             │    │   cases     │    │   coverage  │    │             │
└─────────────┘    └─────────────┘    └──────┬──────┘    └─────────────┘
                                             │
                                             ▼
                                      ┌─────────────┐
                                      │   Evaluate  │
                                      │             │
                                      │ • Analyze   │
                                      │   failures  │
                                      │ • Retest    │
                                      │   fixes     │
                                      │ • Sign-off  │
                                      └─────────────┘
```

### 4.2 Test Progression

| Phase | Entry Criteria | Activities | Exit Criteria |
|-------|---------------|------------|---------------|
| **Smoke** | Build deployed | Critical path validation | 100% smoke tests pass |
| **Sanity** | Smoke passed | Area-specific validation | No blockers |
| **Functional** | Sanity passed | Full functional testing | 95% pass rate |
| **Regression** | Feature complete | Full regression suite | 98% pass rate |
| **Final** | All fixes in | Verification testing | 100% pass rate |

### 4.3 Defect Triage Process

```
┌─────────────────────────────────────────────────────────────┐
│                    DEFECT TRIAGE FLOW                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐             │
│  │  Report  │───►│  Triage  │───►│  Assign  │             │
│  │   Bug    │    │  Meeting │    │  Owner   │             │
│  └──────────┘    └────┬─────┘    └──────────┘             │
│                       │                                      │
│                       ▼                                      │
│              ┌────────────────┐                            │
│              │  Classify:     │                            │
│              │  • Severity    │                            │
│              │  • Priority    │                            │
│              │  • Component   │                            │
│              │  • Sprint/Fix  │                            │
│              └────────────────┘                            │
│                                                              │
│  Frequency: Daily, 15 minutes                               │
│  Attendees: QA Lead, Tech Lead, Product Owner               │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 5. Test Type-Specific Approaches

### 5.1 API Testing Approach

#### 5.1.1 API Test Levels

```
Level 1: Contract Validation
├── Schema validation (OpenAPI/Swagger)
├── Required fields verification
├── Data type checking
└── Response format validation

Level 2: Functional Testing
├── CRUD operations
├── Business logic validation
├── Error handling
└── Edge cases

Level 3: Integration Testing
├── Authentication/Authorization
├── Rate limiting
├── Timeout handling
└── Error propagation

Level 4: E2E Flow Testing
├── Multi-step transactions
├── State management
├── Async operations
└── Webhook validation
```

#### 5.1.2 API Test Example

```python
# tests/api/test_payment_api.py

class TestPaymentAPI:
    """Test suite for payment API endpoints"""
    
    def test_initiate_payment_success(self, client, auth_token, test_order):
        """TC-PAY-001: Successful payment initiation"""
        response = client.post('/api/v1/payments/initiate',
            json={
                'order_id': test_order.id,
                'amount': 2500.00,
                'currency': 'BDT',
                'method': 'bkash'
            },
            headers={'Authorization': f'Bearer {auth_token}'}
        )
        
        assert response.status_code == 200
        assert response.json['success'] is True
        assert 'payment_id' in response.json
        assert 'redirect_url' in response.json
        assert response.json['amount'] == 2500.00
    
    def test_initiate_payment_invalid_amount(self, client, auth_token, test_order):
        """TC-PAY-002: Payment with invalid amount"""
        response = client.post('/api/v1/payments/initiate',
            json={
                'order_id': test_order.id,
                'amount': -100,  # Invalid
                'currency': 'BDT',
                'method': 'bkash'
            },
            headers={'Authorization': f'Bearer {auth_token}'}
        )
        
        assert response.status_code == 400
        assert 'error' in response.json
        assert 'amount' in response.json['error'].lower()
    
    def test_payment_webhook_validation(self, client):
        """TC-PAY-003: Webhook signature validation"""
        payload = {'payment_id': 'PAY123', 'status': 'completed'}
        
        # Invalid signature
        response = client.post('/api/v1/payments/webhook/bkash',
            json=payload,
            headers={'X-Signature': 'invalid'}
        )
        
        assert response.status_code == 401
        
        # Valid signature
        valid_sig = generate_signature(payload, WEBHOOK_SECRET)
        response = client.post('/api/v1/payments/webhook/bkash',
            json=payload,
            headers={'X-Signature': valid_sig}
        )
        
        assert response.status_code == 200
```

### 5.2 UI Testing Approach

#### 5.2.1 Page Object Model

```typescript
// e2e/pages/ProductPage.ts
export class ProductPage {
  constructor(private page: Page) {}
  
  async goto(productSlug: string) {
    await this.page.goto(`/products/${productSlug}`);
  }
  
  async addToCart(quantity: number = 1) {
    await this.page.fill('[data-testid="quantity"]', quantity.toString());
    await this.page.click('[data-testid="add-to-cart"]');
  }
  
  async getPrice(): Promise<number> {
    const priceText = await this.page.textContent('[data-testid="price"]');
    return parseInt(priceText.replace(/[^0-9]/g, ''));
  }
  
  async isInStock(): Promise<boolean> {
    const stockStatus = await this.page.textContent('[data-testid="stock-status"]');
    return stockStatus.includes('In Stock');
  }
  
  // Visual testing
  async screenshot(name: string) {
    await expect(this.page).toHaveScreenshot(`${name}.png`);
  }
}

// Usage in test
import { test, expect } from '@playwright/test';
import { ProductPage } from './pages/ProductPage';

test('product can be added to cart', async ({ page }) => {
  const productPage = new ProductPage(page);
  await productPage.goto('nannys-baby-wipes');
  
  expect(await productPage.isInStock()).toBe(true);
  
  await productPage.addToCart(3);
  
  await expect(page.locator('[data-testid="cart-count"]'))
    .toHaveText('3');
});
```

### 5.3 Performance Testing Approach

#### 5.3.1 Load Testing Scenarios

```javascript
// performance/load-test.js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '2m', target: 100 },  // Ramp up
    { duration: '5m', target: 100 },  // Steady state
    { duration: '2m', target: 200 },  // Ramp up
    { duration: '5m', target: 200 },  // Steady state
    { duration: '2m', target: 0 },    // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<1500'], // 95% requests under 1.5s
    http_req_failed: ['rate<0.01'],    // Error rate < 1%
  },
};

export default function () {
  // Homepage
  const homeRes = http.get('https://shop.smartdistributionbd.com');
  check(homeRes, {
    'homepage status is 200': (r) => r.status === 200,
    'homepage loads < 2s': (r) => r.timings.duration < 2000,
  });
  
  sleep(1);
  
  // Product page
  const productRes = http.get('https://shop.smartdistributionbd.com/products/nannys-baby-wipes');
  check(productRes, {
    'product page status is 200': (r) => r.status === 200,
    'product page loads < 3s': (r) => r.timings.duration < 3000,
  });
  
  sleep(2);
}
```

---

## 6. Regression Testing Approach

### 6.1 Regression Test Suite

| Priority | Test Cases | Execution Trigger | Automation |
|----------|------------|-------------------|------------|
| P0 - Critical | 100 | Every commit | 100% |
| P1 - High | 200 | Every PR | 100% |
| P2 - Medium | 300 | Nightly | 80% |
| P3 - Low | 200 | Weekly | 50% |

### 6.2 Regression Selection Strategy

**Code Change Impact Analysis:**
```
Change in: payment_module.py
├── Direct impact: Payment tests (all)
├── Related impact: 
│   ├── Order tests
│   ├── Checkout tests
│   └── Refund tests
└── Indirect impact: 
    └── Full regression (if core change)
```

**Smart Regression:**
- Use code coverage to identify affected tests
- Prioritize tests based on change impact
- Run full regression before release

---

## 7. Exploratory Testing

### 7.1 Session-Based Test Management

| Session Type | Duration | Focus | Output |
|--------------|----------|-------|--------|
| Analysis | 45 min | Understand feature | Questions, risks |
| Design | 45 min | Design test approach | Test ideas, charters |
| Execution | 90 min | Execute exploration | Findings, bugs |
| Reporting | 30 min | Document results | Session report |

### 7.2 Exploratory Testing Charters

```
Charter Template:
────────────────────────────────────────────────────────
Session: ET-001 - Payment Flow Edge Cases
Date: [Date]
Tester: [Name]
Duration: 90 minutes

Explore: Payment processing with various edge cases
With: Different payment methods, amounts, network conditions
To Discover: Error handling, security issues, UX problems

Test Notes:
[Fill during session]

Bugs Found:
1. [Bug ID] - [Description]
2. [Bug ID] - [Description]

Questions Raised:
1. [Question]
2. [Question]

Coverage Areas:
☑ Credit card payments
☑ bKash payments
☑ Network timeout handling
☐ Insufficient funds scenario
☐ Concurrent payment attempts
────────────────────────────────────────────────────────
```

---

## 8. Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| QA Lead | | | |
| Tech Lead | | | |
| Product Owner | | | |

---

**End of Test Approach & Methodology Document**
