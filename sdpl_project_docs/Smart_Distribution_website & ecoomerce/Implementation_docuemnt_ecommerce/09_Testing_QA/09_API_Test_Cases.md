# API Test Cases
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-009-APITC |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [API Overview](#1-api-overview)
2. [Product API Test Cases](#2-product-api-test-cases)
3. [Order API Test Cases](#3-order-api-test-cases)
4. [Customer API Test Cases](#4-customer-api-test-cases)
5. [Payment API Test Cases](#5-payment-api-test-cases)
6. [Cart API Test Cases](#6-cart-api-test-cases)
7. [Authentication API Test Cases](#7-authentication-api-test-cases)
8. [Inventory API Test Cases](#8-inventory-api-test-cases)

---

## 1. API Overview

### 1.1 API Base URLs

| Environment | Base URL |
|-------------|----------|
| Development | `http://localhost:8069/api/v1` |
| Staging | `https://staging-api.smartdistributionbd.com/api/v1` |
| Production | `https://api.smartdistributionbd.com/api/v1` |

### 1.2 Authentication

All API requests (except public endpoints) require Bearer token authentication:

```
Authorization: Bearer <jwt_token>
```

### 1.3 Response Format

Standard JSON response structure:

```json
{
  "success": true,
  "data": { ... },
  "message": "Optional message",
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 100
  }
}
```

Error response format:

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Error description",
    "details": { ... }
  }
}
```

---

## 2. Product API Test Cases

### 2.1 GET /products - List Products

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-PROD-001 | Get products list with default pagination | GET | 200 OK, returns 20 products |
| API-PROD-002 | Get products with custom limit | GET `?limit=50` | 200 OK, returns 50 products |
| API-PROD-003 | Get products with offset | GET `?offset=20` | 200 OK, skips first 20 |
| API-PROD-004 | Filter by category | GET `?category_id=1` | 200 OK, returns products in category |
| API-PROD-005 | Search products | GET `?search=baby wipes` | 200 OK, returns matching products |
| API-PROD-006 | Filter by price range | GET `?min_price=100&max_price=500` | 200 OK, filtered results |
| API-PROD-007 | Sort by price ascending | GET `?sort=price&order=asc` | 200 OK, sorted results |
| API-PROD-008 | Sort by popularity | GET `?sort=popularity` | 200 OK, sorted by sales |
| API-PROD-009 | Filter in-stock only | GET `?in_stock=true` | 200 OK, only products with stock > 0 |
| API-PROD-010 | Invalid limit parameter | GET `?limit=invalid` | 400 Bad Request |
| API-PROD-011 | Non-existent category | GET `?category_id=99999` | 200 OK, empty result |

### 2.2 GET /products/{id} - Get Product Details

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-PROD-012 | Get existing product | GET `/products/1` | 200 OK, product details |
| API-PROD-013 | Get product with reviews | GET `/products/1?include=reviews` | 200 OK, includes reviews |
| API-PROD-014 | Get product with related | GET `/products/1?include=related` | 200 OK, includes related products |
| API-PROD-015 | Get non-existent product | GET `/products/99999` | 404 Not Found |
| API-PROD-016 | Invalid product ID format | GET `/products/abc` | 400 Bad Request |

### 2.3 Test Script

```python
# tests/api/test_product_api_detailed.py
import pytest
import requests

BASE_URL = "http://localhost:8069/api/v1"

class TestProductAPI:
    
    def test_get_products_default_pagination(self):
        """API-PROD-001: Default pagination returns 20 items"""
        response = requests.get(f"{BASE_URL}/products")
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert len(data['data']['products']) <= 20
        assert 'meta' in data
        assert data['meta']['per_page'] == 20
    
    def test_get_products_custom_limit(self):
        """API-PROD-002: Custom limit parameter"""
        response = requests.get(f"{BASE_URL}/products?limit=50")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data['data']['products']) <= 50
    
    def test_filter_by_category(self):
        """API-PROD-004: Filter products by category"""
        response = requests.get(f"{BASE_URL}/products?category_id=1")
        
        assert response.status_code == 200
        data = response.json()
        for product in data['data']['products']:
            assert 1 in product['category_ids']
    
    def test_search_products(self):
        """API-PROD-005: Search products"""
        response = requests.get(f"{BASE_URL}/products?search=baby")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data['data']['products']) > 0
        # Verify search term in results
        found = any('baby' in p['name'].lower() for p in data['data']['products'])
        assert found, "Search should return matching products"
    
    def test_get_nonexistent_product(self):
        """API-PROD-015: Non-existent product returns 404"""
        response = requests.get(f"{BASE_URL}/products/99999")
        
        assert response.status_code == 404
        assert response.json()['success'] is False
```

---

## 3. Order API Test Cases

### 3.1 POST /orders - Create Order

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-ORD-001 | Create order with valid data | POST | 201 Created, order details |
| API-ORD-002 | Create order without authentication | POST | 401 Unauthorized |
| API-ORD-003 | Create order with invalid customer | POST | 404 Customer not found |
| API-ORD-004 | Create order with insufficient stock | POST | 400 Insufficient stock |
| API-ORD-005 | Create order with non-existent product | POST | 404 Product not found |
| API-ORD-006 | Create order with negative quantity | POST | 400 Invalid quantity |
| API-ORD-007 | Create order with zero quantity | POST | 400 Invalid quantity |
| API-ORD-008 | Create order without items | POST | 400 Order items required |
| API-ORD-009 | Create order with invalid phone | POST | 400 Invalid phone format |
| API-ORD-010 | Create order with COD payment | POST | 201 Created, COD order |
| API-ORD-011 | Create order with bKash payment | POST | 201 Created, payment URL |
| API-ORD-012 | Calculate shipping based on zone | POST | 201 Correct shipping cost |
| API-ORD-013 | Apply valid discount code | POST | 201 Discount applied |
| API-ORD-014 | Apply invalid discount code | POST | 400 Invalid code |

### 3.2 GET /orders/{id} - Get Order Details

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-ORD-015 | Get own order details | GET | 200 OK, order details |
| API-ORD-016 | Get other customer's order | GET | 403 Forbidden |
| API-ORD-017 | Get non-existent order | GET | 404 Not Found |
| API-ORD-018 | Get order with tracking info | GET `?include=tracking` | 200 OK, includes tracking |

### 3.3 PUT /orders/{id}/status - Update Order Status

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-ORD-019 | Update status (admin) | PUT | 200 OK, status updated |
| API-ORD-020 | Update status (customer) | PUT | 403 Forbidden |
| API-ORD-021 | Invalid status transition | PUT | 400 Invalid transition |

### 3.4 Test Script

```python
# tests/api/test_order_api_detailed.py
class TestOrderAPI:
    
    @pytest.fixture
    def auth_headers(self, customer_token):
        return {"Authorization": f"Bearer {customer_token}"}
    
    def test_create_order_success(self, auth_headers, test_product):
        """API-ORD-001: Create order with valid data"""
        payload = {
            "customer_id": 1,
            "items": [
                {"product_id": test_product['id'], "quantity": 2}
            ],
            "shipping_address": {
                "name": "Test Customer",
                "phone": "+8801712345678",
                "address": "House 12, Road 5, Dhanmondi",
                "city": "Dhaka",
                "postal_code": "1205"
            },
            "payment_method": "cod"
        }
        
        response = requests.post(
            f"{BASE_URL}/orders",
            json=payload,
            headers=auth_headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data['success'] is True
        assert 'order_id' in data['data']
        assert data['data']['total_amount'] == test_product['price'] * 2
    
    def test_create_order_without_auth(self):
        """API-ORD-002: Create order without authentication"""
        payload = {"items": [{"product_id": 1, "quantity": 1}]}
        
        response = requests.post(f"{BASE_URL}/orders", json=payload)
        
        assert response.status_code == 401
        assert response.json()['success'] is False
    
    def test_create_order_insufficient_stock(self, auth_headers):
        """API-ORD-004: Create order with insufficient stock"""
        payload = {
            "customer_id": 1,
            "items": [{"product_id": 1, "quantity": 99999}],
            "payment_method": "cod"
        }
        
        response = requests.post(
            f"{BASE_URL}/orders",
            json=payload,
            headers=auth_headers
        )
        
        assert response.status_code == 400
        assert "stock" in response.json()['error']['message'].lower()
    
    def test_create_order_invalid_phone(self, auth_headers):
        """API-ORD-009: Create order with invalid phone"""
        payload = {
            "customer_id": 1,
            "items": [{"product_id": 1, "quantity": 1}],
            "shipping_address": {
                "phone": "12345"  # Invalid
            },
            "payment_method": "cod"
        }
        
        response = requests.post(
            f"{BASE_URL}/orders",
            json=payload,
            headers=auth_headers
        )
        
        assert response.status_code == 400
        assert "phone" in response.json()['error']['message'].lower()
```

---

## 4. Customer API Test Cases

### 4.1 POST /customers/register - Register Customer

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CUST-001 | Register with valid data | POST | 201 Created, customer details |
| API-CUST-002 | Register with duplicate phone | POST | 409 Phone already exists |
| API-CUST-003 | Register with duplicate email | POST | 409 Email already exists |
| API-CUST-004 | Register with invalid phone | POST | 400 Invalid phone |
| API-CUST-005 | Register with invalid email | POST | 400 Invalid email |
| API-CUST-006 | Register with weak password | POST | 400 Weak password |
| API-CUST-007 | Register without required fields | POST | 400 Missing fields |

### 4.2 GET /customers/{id} - Get Customer Profile

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CUST-008 | Get own profile | GET | 200 OK, profile data |
| API-CUST-009 | Get other customer's profile | GET | 403 Forbidden |
| API-CUST-010 | Get profile with orders | GET `?include=orders` | 200 OK, includes orders |
| API-CUST-011 | Get profile with addresses | GET `?include=addresses` | 200 OK, includes addresses |

### 4.3 PUT /customers/{id} - Update Customer

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CUST-012 | Update own profile | PUT | 200 OK, updated profile |
| API-CUST-013 | Update other customer's profile | PUT | 403 Forbidden |
| API-CUST-014 | Update with invalid phone | PUT | 400 Invalid phone |

### 4.4 Test Script

```python
class TestCustomerAPI:
    
    def test_register_customer_success(self):
        """API-CUST-001: Register customer with valid data"""
        payload = {
            "name": "New Customer",
            "phone": "+8801798765432",
            "email": "newcustomer@test.com",
            "password": "SecurePass123!"
        }
        
        response = requests.post(f"{BASE_URL}/customers/register", json=payload)
        
        assert response.status_code == 201
        data = response.json()
        assert data['success'] is True
        assert data['data']['phone'] == payload['phone']
    
    def test_register_duplicate_phone(self):
        """API-CUST-002: Prevent duplicate phone registration"""
        payload = {
            "name": "Duplicate Customer",
            "phone": "+8801712345678",  # Existing phone
            "email": "duplicate@test.com",
            "password": "SecurePass123!"
        }
        
        response = requests.post(f"{BASE_URL}/customers/register", json=payload)
        
        assert response.status_code == 409
        assert "already exists" in response.json()['error']['message'].lower()
```

---

## 5. Payment API Test Cases

### 5.1 POST /payments/initiate - Initiate Payment

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-PAY-001 | Initiate SSLCommerz payment | POST | 200 OK, gateway URL |
| API-PAY-002 | Initiate bKash payment | POST | 200 OK, payment ID |
| API-PAY-003 | Initiate Nagad payment | POST | 200 OK, payment ID |
| API-PAY-004 | Initiate with invalid order | POST | 404 Order not found |
| API-PAY-005 | Initiate for already paid order | POST | 400 Already paid |
| API-PAY-006 | Initiate with invalid amount | POST | 400 Amount mismatch |

### 5.2 POST /payments/webhook/{provider} - Payment Webhook

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-PAY-007 | Handle SSLCommerz success webhook | POST | 200 OK, order confirmed |
| API-PAY-008 | Handle SSLCommerz failure webhook | POST | 200 OK, payment marked failed |
| API-PAY-009 | Handle bKash success webhook | POST | 200 OK, order confirmed |
| API-PAY-010 | Reject webhook with invalid signature | POST | 401 Unauthorized |
| API-PAY-011 | Handle duplicate webhook | POST | 200 OK, idempotent |

### 5.3 GET /payments/{id}/status - Check Payment Status

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-PAY-012 | Get payment status | GET | 200 OK, status details |
| API-PAY-013 | Get non-existent payment | GET | 404 Not Found |

### 5.4 Test Script

```python
class TestPaymentAPI:
    
    @patch('requests.post')
    def test_initiate_sslcommerz(self, mock_post, auth_headers, test_order):
        """API-PAY-001: Initiate SSLCommerz payment"""
        mock_post.return_value = Mock(
            status_code=200,
            json=lambda: {
                'status': 'SUCCESS',
                'GatewayPageURL': 'https://payment.gateway.com/pay'
            }
        )
        
        payload = {
            "order_id": test_order['id'],
            "method": "sslcommerz"
        }
        
        response = requests.post(
            f"{BASE_URL}/payments/initiate",
            json=payload,
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert 'gateway_url' in data['data']
```

---

## 6. Cart API Test Cases

### 6.1 GET /cart - Get Cart Contents

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CART-001 | Get empty cart | GET | 200 OK, empty items |
| API-CART-002 | Get cart with items | GET | 200 OK, cart items |
| API-CART-003 | Get cart without auth | GET | 401 Unauthorized |

### 6.2 POST /cart/items - Add Item to Cart

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CART-004 | Add item to cart | POST | 201 Created, item added |
| API-CART-005 | Add duplicate item (increments quantity) | POST | 200 OK, quantity updated |
| API-CART-006 | Add out-of-stock item | POST | 400 Out of stock |
| API-CART-007 | Add non-existent product | POST | 404 Product not found |
| API-CART-008 | Add with negative quantity | POST | 400 Invalid quantity |
| API-CART-009 | Add with zero quantity | POST | 400 Invalid quantity |

### 6.3 PUT /cart/items/{id} - Update Cart Item

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CART-010 | Update item quantity | PUT | 200 OK, quantity updated |
| API-CART-011 | Update to zero quantity (remove) | PUT | 200 OK, item removed |
| API-CART-012 | Update to quantity exceeding stock | PUT | 400 Exceeds stock |
| API-CART-013 | Update other customer's cart item | PUT | 403 Forbidden |

### 6.4 DELETE /cart/items/{id} - Remove Cart Item

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CART-014 | Remove item from cart | DELETE | 200 OK, item removed |
| API-CART-015 | Remove non-existent item | DELETE | 404 Not Found |

### 6.5 DELETE /cart - Clear Cart

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-CART-016 | Clear entire cart | DELETE | 200 OK, cart empty |

---

## 7. Authentication API Test Cases

### 7.1 POST /auth/login - Login

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-AUTH-001 | Login with valid credentials | POST | 200 OK, token returned |
| API-AUTH-002 | Login with invalid password | POST | 401 Invalid credentials |
| API-AUTH-003 | Login with non-existent user | POST | 401 Invalid credentials |
| API-AUTH-004 | Login with invalid phone format | POST | 400 Invalid phone |

### 7.2 POST /auth/otp/send - Request OTP

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-AUTH-005 | Request OTP for valid phone | POST | 200 OK, OTP sent |
| API-AUTH-006 | Request OTP for invalid phone | POST | 400 Invalid phone |
| API-AUTH-007 | Rate limit OTP requests | POST | 429 Too many requests |

### 7.3 POST /auth/otp/verify - Verify OTP

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-AUTH-008 | Verify valid OTP | POST | 200 OK, token returned |
| API-AUTH-009 | Verify invalid OTP | POST | 401 Invalid OTP |
| API-AUTH-010 | Verify expired OTP | POST | 401 OTP expired |
| API-AUTH-011 | Verify OTP with rate limit | POST | 429 Too many attempts |

### 7.4 POST /auth/refresh - Refresh Token

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-AUTH-012 | Refresh with valid token | POST | 200 OK, new token |
| API-AUTH-013 | Refresh with expired token | POST | 401 Token expired |
| API-AUTH-014 | Refresh with invalid token | POST | 401 Invalid token |

---

## 8. Inventory API Test Cases

### 8.1 GET /inventory/products/{id} - Get Product Inventory

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-INV-001 | Get product stock | GET | 200 OK, stock details |
| API-INV-002 | Get stock for non-existent product | GET | 404 Not Found |
| API-INV-003 | Get stock across warehouses | GET `?include=warehouses` | 200 OK, warehouse breakdown |

### 8.2 GET /inventory/check - Check Availability

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-INV-004 | Check single product availability | GET `?product_id=1&quantity=5` | 200 OK, availability status |
| API-INV-005 | Check multiple products | POST | 200 OK, availability for all |
| API-INV-006 | Check insufficient stock | GET | 200 OK, not available |

### 8.3 POST /inventory/reserve - Reserve Stock

| Test ID | Test Case | Method | Expected Result |
|---------|-----------|--------|-----------------|
| API-INV-007 | Reserve available stock | POST | 200 OK, reserved |
| API-INV-008 | Reserve insufficient stock | POST | 400 Insufficient stock |
| API-INV-009 | Release reserved stock | DELETE | 200 OK, released |

---

## 9. Test Execution Matrix

| API Category | Total TCs | Automated | Priority |
|--------------|-----------|-----------|----------|
| Product | 16 | 100% | P1 |
| Order | 21 | 100% | P0 |
| Customer | 14 | 100% | P1 |
| Payment | 12 | 100% | P0 |
| Cart | 16 | 100% | P1 |
| Authentication | 14 | 100% | P0 |
| Inventory | 9 | 100% | P1 |
| **Total** | **102** | **100%** | - |

---

**End of API Test Cases Document**
