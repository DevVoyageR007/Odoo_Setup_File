# End-to-End (E2E) Test Scenarios
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-011-E2E |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Lead / Automation Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Critical User Journeys](#2-critical-user-journeys)
3. [Customer Scenarios](#3-customer-scenarios)
4. [Admin Scenarios](#4-admin-scenarios)
5. [Integration Scenarios](#5-integration-scenarios)
6. [Error Handling Scenarios](#6-error-handling-scenarios)

---

## 1. Introduction

### 1.1 Purpose

This document defines end-to-end test scenarios that validate complete user workflows across the Smart Distribution E-Commerce platform, simulating real user behavior from start to finish.

### 1.2 E2E Testing Scope

- Complete user journeys from landing to conversion
- Cross-browser and cross-device workflows
- Real-world scenario simulation
- Integration touchpoints across all systems

### 1.3 Test Tools

- **Playwright:** Primary E2E testing framework
- **Browser Support:** Chrome, Firefox, Safari, Edge
- **Device Emulation:** Mobile, Tablet, Desktop

---

## 2. Critical User Journeys

### 2.1 Customer Purchase Journey

```gherkin
Feature: Complete Purchase Journey
  As a customer
  I want to browse, select, and purchase products
  So that I can receive them at my doorstep

  @critical @e2e
  Scenario: E2E-001 - New customer completes first purchase
    Given I am on the homepage
    When I click on "Baby Care" category
    Then I see a list of baby care products
    When I click on "Nannys Baby Wipes"
    Then I am on the product detail page
    And I see product price "৳250"
    And I see "Add to Cart" button
    When I click "Add to Cart"
    Then I see "Added to cart" confirmation
    And cart icon shows "1" item
    When I click on cart icon
    Then I am on the cart page
    And I see "Nannys Baby Wipes" in cart
    When I click "Proceed to Checkout"
    Then I am on the checkout page
    When I enter phone number "01712345678"
    And I request OTP
    Then I receive OTP
    When I enter OTP "123456"
    And I enter shipping details:
      | Field     | Value                 |
      | Name      | Test Customer         |
      | Address   | House 12, Road 5      |
      | Area      | Dhanmondi             |
      | City      | Dhaka                 |
    And I select "Cash on Delivery" payment
    And I click "Place Order"
    Then I see "Order Confirmed" page
    And I see order number
    And I receive order confirmation SMS
```

### 2.2 Playwright Implementation

```typescript
// e2e/customer-journey.spec.ts
import { test, expect } from '@playwright/test';
import { HomePage } from './pages/HomePage';
import { ProductPage } from './pages/ProductPage';
import { CartPage } from './pages/CartPage';
import { CheckoutPage } from './pages/CheckoutPage';

test.describe('Critical Customer Journeys', () => {
  
  test('E2E-001: New customer completes first purchase', async ({ page }) => {
    // Initialize page objects
    const homePage = new HomePage(page);
    const productPage = new ProductPage(page);
    const cartPage = new CartPage(page);
    const checkoutPage = new CheckoutPage(page);

    // Navigate to homepage
    await homePage.goto();
    await expect(page).toHaveTitle(/Smart Distribution/);

    // Browse category
    await homePage.clickCategory('Baby Care');
    await expect(page).toHaveURL(/.*category/baby-care.*/);

    // Select product
    await homePage.clickProduct('Nannys Baby Wipes');
    await expect(page).toHaveURL(/.*products/nannys-baby-wipes.*/);
    await expect(page.locator('[data-testid="product-price"]')).toContainText('৳250');

    // Add to cart
    await productPage.addToCart();
    await expect(page.locator('[data-testid="cart-count"]')).toHaveText('1');

    // Go to cart
    await productPage.goToCart();
    await expect(page.locator('[data-testid="cart-item"]')).toContainText('Nannys Baby Wipes');

    // Proceed to checkout
    await cartPage.proceedToCheckout();
    await expect(page).toHaveURL(/.*checkout.*/);

    // Authentication
    await checkoutPage.enterPhone('+8801712345678');
    await checkoutPage.requestOTP();
    await checkoutPage.enterOTP('123456');

    // Shipping details
    await checkoutPage.fillShippingDetails({
      name: 'Test Customer',
      address: 'House 12, Road 5',
      area: 'Dhanmondi',
      city: 'Dhaka'
    });

    // Payment
    await checkoutPage.selectPaymentMethod('cod');

    // Place order
    await checkoutPage.placeOrder();
    
    // Verify confirmation
    await expect(page.locator('h1')).toContainText('Order Confirmed');
    await expect(page.locator('[data-testid="order-number"]')).toBeVisible();
  });

  test('E2E-002: Returning customer quick reorder', async ({ page }) => {
    const homePage = new HomePage(page);
    const loginPage = new LoginPage(page);
    const accountPage = new AccountPage(page);

    // Login
    await homePage.goto();
    await homePage.clickLogin();
    await loginPage.loginWithOTP('+8801712345678', '123456');

    // Go to order history
    await homePage.goToAccount();
    await accountPage.goToOrderHistory();

    // Reorder previous order
    await accountPage.clickReorderForOrder('SO-2026-001');

    // Verify cart populated
    await expect(page.locator('[data-testid="cart-count"]')).not.toHaveText('0');

    // Complete checkout faster with saved details
    await homePage.goToCart();
    await cartPage.proceedToCheckout();
    
    // Saved address should be pre-selected
    await expect(page.locator('[data-testid="saved-address"]')).toBeVisible();
    
    await checkoutPage.placeOrder();
    await expect(page.locator('h1')).toContainText('Order Confirmed');
  });
});
```

---

## 3. Customer Scenarios

### 3.1 Product Discovery

| Test ID | Scenario | Steps | Expected Result |
|---------|----------|-------|-----------------|
| E2E-003 | Search and filter products | 1. Search "wipes"<br>2. Filter by price<br>3. Sort by popularity | Filtered, sorted results |
| E2E-004 | Compare products | 1. View product A<br>2. Add to compare<br>3. View product B<br>4. Compare | Comparison table shown |
| E2E-005 | Check product availability | 1. View product<br>2. Check stock<br>3. View related products | Stock status accurate |
| E2E-006 | Read reviews | 1. View product<br>2. Read reviews<br>3. Sort by rating | Reviews displayed |

### 3.2 Cart Management

| Test ID | Scenario | Steps | Expected Result |
|---------|----------|-------|-----------------|
| E2E-007 | Add multiple items | 1. Add item A<br>2. Continue shopping<br>3. Add item B<br>4. View cart | Both items in cart |
| E2E-008 | Update quantities | 1. Add item<br>2. Change quantity<br>3. Update cart | Total recalculated |
| E2E-009 | Remove items | 1. Add 3 items<br>2. Remove 1<br>3. Clear cart | Cart operations work |
| E2E-010 | Apply discount code | 1. Add items<br>2. Apply code<br>3. Verify discount | Discount applied |
| E2E-011 | Cart persistence | 1. Add items<br>2. Close browser<br>3. Reopen | Cart retained |

### 3.3 Checkout Flows

| Test ID | Scenario | Payment Method | Expected Result |
|---------|----------|----------------|-----------------|
| E2E-012 | bKash payment | bKash | Redirect to bKash, complete payment |
| E2E-013 | Nagad payment | Nagad | Redirect to Nagad, complete payment |
| E2E-014 | Card payment | Credit Card | 3D Secure flow, payment success |
| E2E-015 | COD payment | Cash on Delivery | Order confirmed, COD flag set |
| E2E-016 | Failed payment retry | bKash (fail) | Error shown, can retry |

### 3.4 Order Management

```typescript
// e2e/order-management.spec.ts
test.describe('Order Management Scenarios', () => {
  
  test('E2E-017: Customer tracks order status', async ({ page }) => {
    // Login and go to order history
    await login(page, '+8801712345678', '123456');
    await page.goto('/account/orders');

    // Select an order
    await page.click('[data-testid="order-SO-2026-001"]');

    // View tracking information
    await expect(page.locator('[data-testid="order-status"]')).toContainText('Shipped');
    await expect(page.locator('[data-testid="tracking-number"]')).toBeVisible();

    // Click track button
    await page.click('[data-testid="track-order"]');
    await expect(page).toHaveURL(/.*tracking.*/);
    await expect(page.locator('[data-testid="tracking-timeline"]')).toBeVisible();
  });

  test('E2E-018: Customer requests return', async ({ page }) => {
    await login(page, '+8801712345678', '123456');
    await page.goto('/account/orders');

    // Find delivered order
    await page.click('[data-testid="order-SO-2026-001"]');

    // Request return
    await page.click('[data-testid="request-return"]');
    
    // Fill return form
    await page.selectOption('[name="reason"]', 'Defective product');
    await page.fill('[name="details"]', 'Product was damaged');
    await page.click('[data-testid="submit-return"]');

    // Verify return request created
    await expect(page.locator('[data-testid="return-confirmation"]')).toContainText('Return request submitted');
  });
});
```

---

## 4. Admin Scenarios

### 4.1 Order Processing

```typescript
// e2e/admin/order-processing.spec.ts
test.describe('Admin Order Processing', () => {
  
  test('E2E-019: Process new order from marketplace', async ({ page }) => {
    // Login as admin
    await adminLogin(page);

    // Check for new orders
    await page.goto('/admin/orders');
    await page.click('[data-testid="new-orders-tab"]');

    // Verify Foodpanda order imported
    await expect(page.locator('[data-testid="order-FP-123456"]')).toBeVisible();

    // View order details
    await page.click('[data-testid="order-FP-123456"]');
    
    // Confirm order
    await page.click('[data-testid="confirm-order"]');
    await page.selectOption('[name="warehouse"]', 'Main Warehouse');
    await page.click('[data-testid="confirm"]');

    // Verify order confirmed
    await expect(page.locator('[data-testid="order-status"]')).toContainText('Confirmed');
  });

  test('E2E-020: Create courier shipment', async ({ page }) => {
    await adminLogin(page);

    // Go to confirmed order
    await page.goto('/admin/orders/SO-2026-001');

    // Create shipment
    await page.click('[data-testid="create-shipment"]');
    await page.selectOption('[name="courier"]', 'Pathao');
    await page.fill('[name="weight"]', '2.5');
    await page.click('[data-testid="create-parcel"]');

    // Verify shipment created
    await expect(page.locator('[data-testid="tracking-number"]')).toBeVisible();
    await expect(page.locator('[data-testid="courier-name"]')).toContainText('Pathao');
  });
});
```

---

## 5. Integration Scenarios

### 5.1 Marketplace Integration

| Test ID | Scenario | Steps | Expected Result |
|---------|----------|-------|-----------------|
| E2E-021 | Foodpanda order flow | 1. Order placed on Foodpanda<br>2. Webhook received<br>3. Order created in system<br>4. Inventory updated<br>5. Status synced back | Complete flow works |
| E2E-022 | Rokomari order polling | 1. Poll Rokomari API<br>2. New orders imported<br>3. Customer matched/created | Orders imported correctly |
| E2E-023 | Stock sync to channels | 1. Stock changes<br>2. Sync triggered<br>3. All channels updated | Sync successful |
| E2E-024 | Order status push | 1. Order shipped<br>2. Status pushed to marketplace<br>3. Tracking sent | Status synced |

### 5.2 Payment Integration

```typescript
// e2e/payment-integration.spec.ts
test.describe('Payment Integration Scenarios', () => {
  
  test('E2E-025: Complete bKash payment flow', async ({ page }) => {
    // Create order
    await addProductToCart(page, 'nannys-baby-wipes');
    await proceedToCheckout(page, { phone: '+8801712345678' });

    // Select bKash
    await page.click('[data-testid="payment-bkash"]');
    await page.click('[data-testid="place-order"]');

    // Verify redirect to bKash
    await expect(page).toHaveURL(/.*bkash.*/);

    // Simulate bKash payment (in test mode)
    await page.fill('[name="wallet-number"]', '01712345678');
    await page.fill('[name="otp"]', '123456');
    await page.fill('[name="pin"]', '1234');
    await page.click('[data-testid="confirm-payment"]');

    // Verify redirect back and order confirmed
    await expect(page).toHaveURL(/.*order-confirmation.*/);
    await expect(page.locator('[data-testid="payment-status"]')).toContainText('Paid');
  });

  test('E2E-026: Handle payment failure', async ({ page }) => {
    await addProductToCart(page, 'nannys-baby-wipes');
    await proceedToCheckout(page, { phone: '+8801712345678' });

    // Select bKash
    await page.click('[data-testid="payment-bkash"]');
    await page.click('[data-testid="place-order"]');

    // Simulate failed payment
    await page.click('[data-testid="cancel-payment"]');

    // Verify error and retry option
    await expect(page.locator('[data-testid="payment-error"]')).toContainText('Payment cancelled');
    await expect(page.locator('[data-testid="retry-payment"]')).toBeVisible();
  });
});
```

---

## 6. Error Handling Scenarios

### 6.1 Network and API Errors

| Test ID | Scenario | Condition | Expected Behavior |
|---------|----------|-----------|-------------------|
| E2E-027 | API timeout | Slow network | Loading state, retry option |
| E2E-028 | 500 error | Server error | Error message, can retry |
| E2E-029 | Network offline | No connection | Offline message, cached data |
| E2E-030 | Session expired | Token invalid | Redirect to login, preserve state |

### 6.2 Validation Errors

```typescript
// e2e/error-handling.spec.ts
test.describe('Error Handling Scenarios', () => {
  
  test('E2E-031: Handle out of stock during checkout', async ({ page }) => {
    // Add item to cart
    await addProductToCart(page, 'nannys-baby-wipes');

    // Simulate stock running out (admin action in parallel)
    await simulateStockDepletion('nannys-baby-wipes');

    // Try to checkout
    await proceedToCheckout(page, { phone: '+8801712345678' });
    await page.click('[data-testid="place-order"]');

    // Verify error
    await expect(page.locator('[data-testid="stock-error"]')).toContainText('Out of stock');
    await expect(page.locator('[data-testid="remove-item"]')).toBeVisible();
  });

  test('E2E-032: Handle concurrent modification', async ({ page }) => {
    // Add item
    await addProductToCart(page, 'nannys-baby-wipes', 5);

    // Open checkout in another tab and complete
    // ... simulate concurrent purchase

    // Try to complete original checkout
    await proceedToCheckout(page, { phone: '+8801712345678' });
    await page.click('[data-testid="place-order"]');

    // Verify appropriate error
    await expect(page.locator('[data-testid="concurrent-error"]')).toContainText('Stock changed');
  });

  test('E2E-033: Handle payment gateway timeout', async ({ page }) => {
    await addProductToCart(page, 'nannys-baby-wipes');
    await proceedToCheckout(page, { phone: '+8801712345678' });

    // Select payment
    await page.click('[data-testid="payment-bkash"]');

    // Simulate gateway timeout
    await page.route('**/bkash/**', route => route.abort('timedout'));
    
    await page.click('[data-testid="place-order"]');

    // Verify timeout handling
    await expect(page.locator('[data-testid="timeout-error"]')).toContainText('Connection timeout');
    await expect(page.locator('[data-testid="retry-button"]')).toBeVisible();
  });
});
```

---

## 7. Test Execution Summary

| Category | Scenarios | Priority | Browser Matrix |
|----------|-----------|----------|----------------|
| Customer Journeys | 6 | P0 | Chrome, Firefox, Safari, Mobile |
| Product Discovery | 4 | P1 | Chrome, Mobile |
| Cart & Checkout | 8 | P0 | Chrome, Firefox, Mobile |
| Order Management | 4 | P1 | Chrome, Mobile |
| Admin Operations | 4 | P1 | Chrome |
| Integrations | 6 | P0 | Chrome |
| Error Handling | 7 | P1 | Chrome |
| **Total** | **39** | - | - |

---

**End of End-to-End Test Scenarios Document**
