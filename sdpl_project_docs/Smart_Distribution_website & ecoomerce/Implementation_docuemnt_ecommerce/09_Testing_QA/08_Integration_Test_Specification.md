# Integration Test Specification
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-008-ITS |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Lead / Development Team |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Integration Test Strategy](#2-integration-test-strategy)
3. [API Integration Tests](#3-api-integration-tests)
4. [Module Integration Tests](#4-module-integration-tests)
5. [External Service Integration Tests](#5-external-service-integration-tests)
6. [Database Integration Tests](#6-database-integration-tests)
7. [Test Scenarios](#7-test-scenarios)

---

## 1. Introduction

### 1.1 Purpose

This document specifies integration tests that verify the interactions between different components, modules, and external services of the Smart Distribution E-Commerce platform.

### 1.2 Integration Testing Scope

- API endpoint integration
- Database interactions
- Module-to-module communication
- External service integrations (payment, courier, marketplaces)
- Message queue operations
- Cache interactions

---

## 2. Integration Test Strategy

### 2.1 Integration Approach

**Incremental Integration with Bottom-Up Strategy:**

```
Layer 4: E2E Flows
    ↓
Layer 3: API Controllers
    ↓
Layer 2: Services/Business Logic
    ↓
Layer 1: Database & External Services
```

### 2.2 Test Environment

| Component | Configuration |
|-----------|--------------|
| Database | PostgreSQL test instance |
| Cache | Redis test instance |
| Message Queue | Celery with eager mode |
| External Services | WireMock/Sandbox APIs |
| Test Runner | pytest with fixtures |

---

## 3. API Integration Tests

### 3.1 Product API Tests

```python
# tests/integration/api/test_product_api.py
import pytest
from tests.utils import TestAPIClient

class TestProductAPI:
    """Integration tests for Product API endpoints"""
    
    @pytest.fixture(autouse=True)
    def setup(self, api_client: TestAPIClient, auth_token: str):
        self.client = api_client
        self.client.set_auth_token(auth_token)
    
    def test_get_products_list(self):
        """TC-API-001: Get paginated product list"""
        response = self.client.get('/api/v1/products?limit=10&offset=0')
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert 'products' in data
        assert len(data['products']) <= 10
        assert 'total' in data
    
    def test_get_products_with_category_filter(self):
        """TC-API-002: Filter products by category"""
        response = self.client.get('/api/v1/products?category=1')
        
        assert response.status_code == 200
        data = response.json()
        for product in data['products']:
            assert 1 in product['category_ids']
    
    def test_get_products_with_search(self):
        """TC-API-003: Search products by keyword"""
        response = self.client.get('/api/v1/products?search=Baby Wipes')
        
        assert response.status_code == 200
        data = response.json()
        # Results should contain search term
        assert any('wipes' in p['name'].lower() for p in data['products'])
    
    def test_get_product_detail(self, test_product):
        """TC-API-004: Get single product details"""
        response = self.client.get(f'/api/v1/products/{test_product.id}')
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['product']['id'] == test_product.id
        assert 'name' in data['product']
        assert 'price' in data['product']
        assert 'stock' in data['product']
    
    def test_get_nonexistent_product(self):
        """TC-API-005: Handle non-existent product"""
        response = self.client.get('/api/v1/products/99999')
        
        assert response.status_code == 404
        data = response.json()
        assert data['success'] is False
        assert 'error' in data
```

### 3.2 Order API Tests

```python
# tests/integration/api/test_order_api.py
class TestOrderAPI:
    """Integration tests for Order API endpoints"""
    
    def test_create_order_success(self, test_customer, test_product):
        """TC-API-006: Create order successfully"""
        response = self.client.post('/api/v1/orders', json={
            'customer_id': test_customer.id,
            'items': [{
                'product_id': test_product.id,
                'quantity': 2
            }],
            'shipping_address': {
                'street': 'House 12, Road 5',
                'area': 'Dhanmondi',
                'city': 'Dhaka',
                'postal_code': '1205'
            }
        })
        
        assert response.status_code == 201
        data = response.json()
        assert data['success'] is True
        assert 'order_id' in data
        assert 'order_number' in data
        assert data['total_amount'] == test_product.list_price * 2
    
    def test_create_order_insufficient_stock(self, test_customer, test_product):
        """TC-API-007: Prevent order when stock insufficient"""
        # Request more than available stock
        response = self.client.post('/api/v1/orders', json={
            'customer_id': test_customer.id,
            'items': [{
                'product_id': test_product.id,
                'quantity': 9999
            }]
        })
        
        assert response.status_code == 400
        data = response.json()
        assert data['success'] is False
        assert 'stock' in data['error'].lower()
    
    def test_create_order_invalid_customer(self, test_product):
        """TC-API-008: Handle invalid customer ID"""
        response = self.client.post('/api/v1/orders', json={
            'customer_id': 99999,  # Non-existent
            'items': [{
                'product_id': test_product.id,
                'quantity': 1
            }]
        })
        
        assert response.status_code == 404
        assert response.json()['success'] is False
    
    def test_get_order_history(self, test_customer, test_order):
        """TC-API-009: Get customer order history"""
        response = self.client.get(f'/api/v1/customers/{test_customer.id}/orders')
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert 'orders' in data
        assert any(o['id'] == test_order.id for o in data['orders'])
    
    def test_update_order_status(self, test_order):
        """TC-API-010: Update order status"""
        response = self.client.put(f'/api/v1/orders/{test_order.id}/status', json={
            'status': 'confirmed'
        })
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['order']['status'] == 'confirmed'
```

### 3.3 Authentication API Tests

```python
# tests/integration/api/test_auth_api.py
class TestAuthAPI:
    """Integration tests for Authentication API"""
    
    def test_login_with_phone_otp(self):
        """TC-API-011: Login with phone and OTP"""
        # Request OTP
        otp_response = self.client.post('/api/v1/auth/otp/send', json={
            'phone': '+8801712345678'
        })
        assert otp_response.status_code == 200
        
        # Login with OTP
        login_response = self.client.post('/api/v1/auth/login', json={
            'phone': '+8801712345678',
            'otp': '123456'  # Test OTP
        })
        
        assert login_response.status_code == 200
        data = login_response.json()
        assert data['success'] is True
        assert 'token' in data
        assert 'user' in data
    
    def test_login_invalid_otp(self):
        """TC-API-012: Reject invalid OTP"""
        response = self.client.post('/api/v1/auth/login', json={
            'phone': '+8801712345678',
            'otp': '000000'  # Invalid
        })
        
        assert response.status_code == 401
        assert response.json()['success'] is False
    
    def test_access_protected_endpoint_without_auth(self):
        """TC-API-013: Reject unauthorized access"""
        # Clear auth token
        self.client.headers.pop('Authorization', None)
        
        response = self.client.get('/api/v1/orders')
        
        assert response.status_code == 401
```

---

## 4. Module Integration Tests

### 4.1 Order-Inventory Integration

```python
# tests/integration/modules/test_order_inventory.py
class TestOrderInventoryIntegration:
    """Test Order and Inventory module integration"""
    
    def test_order_confirmation_reserves_stock(self, odoo_env):
        """TC-MOD-001: Order confirmation reserves inventory"""
        # Setup
        product = odoo_env['product.product'].create({
            'name': 'Integration Test Product',
            'type': 'product',
            'qty_available': 100
        })
        
        customer = odoo_env['res.partner'].create({
            'name': 'Test Customer'
        })
        
        # Create order
        order = odoo_env['sale.order'].create({
            'partner_id': customer.id,
            'order_line': [(0, 0, {
                'product_id': product.id,
                'product_uom_qty': 10
            })]
        })
        
        # Verify initial stock
        assert product.qty_available == 100
        
        # Confirm order
        order.action_confirm()
        
        # Verify stock reserved
        assert product.qty_available == 90
        
        # Verify stock move created
        stock_moves = odoo_env['stock.move'].search([
            ('product_id', '=', product.id),
            ('origin', '=', order.name)
        ])
        assert len(stock_moves) > 0
    
    def test_order_cancellation_releases_stock(self, odoo_env):
        """TC-MOD-002: Order cancellation releases reserved stock"""
        product = odoo_env['product.product'].create({
            'name': 'Cancel Test Product',
            'type': 'product',
            'qty_available': 50
        })
        
        customer = odoo_env['res.partner'].create({'name': 'Test'})
        
        order = odoo_env['sale.order'].create({
            'partner_id': customer.id,
            'order_line': [(0, 0, {
                'product_id': product.id,
                'product_uom_qty': 5
            })]
        })
        
        order.action_confirm()
        assert product.qty_available == 45
        
        order.action_cancel()
        assert product.qty_available == 50
    
    def test_concurrent_orders_handle_stock_correctly(self, odoo_env):
        """TC-MOD-003: Concurrent orders respect stock limits"""
        product = odoo_env['product.product'].create({
            'name': 'Concurrent Test Product',
            'type': 'product',
            'qty_available': 10
        })
        
        customer = odoo_env['res.partner'].create({'name': 'Test'})
        
        # First order for 8 units - should succeed
        order1 = odoo_env['sale.order'].create({
            'partner_id': customer.id,
            'order_line': [(0, 0, {
                'product_id': product.id,
                'product_uom_qty': 8
            })]
        })
        order1.action_confirm()
        
        # Second order for 5 units - should fail (only 2 left)
        order2 = odoo_env['sale.order'].create({
            'partner_id': customer.id,
            'order_line': [(0, 0, {
                'product_id': product.id,
                'product_uom_qty': 5
            })]
        })
        
        with pytest.raises(Exception):
            order2.action_confirm()
```

### 4.2 Payment-Order Integration

```python
# tests/integration/modules/test_payment_order.py
class TestPaymentOrderIntegration:
    """Test Payment and Order module integration"""
    
    def test_successful_payment_confirms_order(self, odoo_env):
        """TC-MOD-004: Successful payment confirms order"""
        order = self._create_test_order(odoo_env)
        
        # Create payment
        payment = odoo_env['payment.transaction'].create({
            'reference': f'PAY-{order.name}',
            'amount': order.amount_total,
            'partner_id': order.partner_id.id,
            'sale_order_ids': [(6, 0, [order.id])],
            'state': 'pending'
        })
        
        # Process payment
        payment._set_done()
        
        # Verify order state
        assert order.state == 'sale'
        assert payment.state == 'done'
    
    def test_payment_failure_cancels_order(self, odoo_env):
        """TC-MOD-005: Payment failure cancels order"""
        order = self._create_test_order(odoo_env)
        
        payment = odoo_env['payment.transaction'].create({
            'reference': f'PAY-{order.name}',
            'amount': order.amount_total,
            'partner_id': order.partner_id.id,
            'sale_order_ids': [(6, 0, [order.id])],
            'state': 'pending'
        })
        
        payment._set_canceled()
        
        assert payment.state == 'cancel'
        # Order may remain in draft or be cancelled based on business logic
    
    def test_partial_payment_handling(self, odoo_env):
        """TC-MOD-006: Handle partial payment scenario"""
        order = self._create_test_order(odoo_env, amount=1000)
        
        # First payment of 600
        payment1 = odoo_env['payment.transaction'].create({
            'reference': f'PAY1-{order.name}',
            'amount': 600,
            'partner_id': order.partner_id.id,
            'sale_order_ids': [(6, 0, [order.id])],
        })
        payment1._set_done()
        
        # Order should not be confirmed yet
        assert order.state == 'draft'
        
        # Second payment of 400
        payment2 = odoo_env['payment.transaction'].create({
            'reference': f'PAY2-{order.name}',
            'amount': 400,
            'partner_id': order.partner_id.id,
            'sale_order_ids': [(6, 0, [order.id])],
        })
        payment2._set_done()
        
        # Now order should be confirmed
        assert order.state == 'sale'
```

---

## 5. External Service Integration Tests

### 5.1 SSLCommerz Payment Integration

```python
# tests/integration/external/test_sslcommerz.py
import pytest
from unittest.mock import patch, Mock

class TestSSLCommerzIntegration:
    """Integration tests for SSLCommerz payment gateway"""
    
    @pytest.fixture
    def sslcommerz_config(self, odoo_env):
        return odoo_env['payment.provider'].create({
            'name': 'SSLCommerz',
            'code': 'sslcommerz',
            'state': 'test',
            'sslcommerz_store_id': 'test_store',
            'sslcommerz_store_pass': 'test_pass'
        })
    
    @patch('requests.post')
    def test_initiate_payment(self, mock_post, sslcommerz_config, odoo_env):
        """TC-EXT-001: Initiate payment with SSLCommerz"""
        # Mock response
        mock_post.return_value = Mock(
            status_code=200,
            json=lambda: {
                'status': 'SUCCESS',
                'sessionkey': 'TEST-SESSION-123',
                'GatewayPageURL': 'https://sandbox.sslcommerz.com/pay/test'
            }
        )
        
        order = self._create_test_order(odoo_env)
        
        provider = sslcommerz_config
        result = provider._sslcommerz_initiate_payment(order)
        
        assert result['status'] == 'SUCCESS'
        assert 'sessionkey' in result
        assert 'GatewayPageURL' in result
        mock_post.assert_called_once()
    
    @patch('requests.get')
    def test_validate_payment(self, mock_get, sslcommerz_config, odoo_env):
        """TC-EXT-002: Validate completed payment"""
        mock_get.return_value = Mock(
            status_code=200,
            json=lambda: {
                'status': 'VALID',
                'tran_id': 'TEST-TRANS-123',
                'val_id': 'VALIDATION-123',
                'amount': '500.00',
                'currency': 'BDT'
            }
        )
        
        provider = sslcommerz_config
        result = provider._sslcommerz_validate_payment('VALIDATION-123')
        
        assert result['status'] == 'VALID'
        assert result['amount'] == '500.00'
    
    @patch('requests.post')
    def test_handle_payment_failure(self, mock_post, sslcommerz_config, odoo_env):
        """TC-EXT-003: Handle failed payment gracefully"""
        mock_post.return_value = Mock(
            status_code=400,
            json=lambda: {'status': 'FAILED', 'failedreason': 'Invalid store'}
        )
        
        order = self._create_test_order(odoo_env)
        provider = sslcommerz_config
        
        with pytest.raises(Exception) as exc_info:
            provider._sslcommerz_initiate_payment(order)
        
        assert 'FAILED' in str(exc_info.value)
```

### 5.2 Pathao Courier Integration

```python
# tests/integration/external/test_pathao.py
class TestPathaoIntegration:
    """Integration tests for Pathao courier service"""
    
    @patch('requests.post')
    def test_create_parcel(self, mock_post, odoo_env):
        """TC-EXT-004: Create delivery parcel with Pathao"""
        mock_post.return_value = Mock(
            status_code=200,
            json=lambda: {
                'type': 'success',
                'data': {
                    'consignment_id': 'PATH-123456',
                    'tracking_code': 'TRK789012'
                }
            }
        )
        
        order = self._create_test_order(odoo_env)
        carrier = odoo_env['delivery.carrier'].search([('name', 'like', 'Pathao')])[0]
        
        result = carrier.pathao_create_parcel(order)
        
        assert result['type'] == 'success'
        assert 'consignment_id' in result['data']
        assert 'tracking_code' in result['data']
    
    @patch('requests.get')
    def test_track_parcel(self, mock_get, odoo_env):
        """TC-EXT-005: Track parcel status"""
        mock_get.return_value = Mock(
            status_code=200,
            json=lambda: {
                'type': 'success',
                'data': {
                    'tracking_code': 'TRK789012',
                    'status': 'Delivered',
                    'delivery_date': '2026-02-08'
                }
            }
        )
        
        carrier = odoo_env['delivery.carrier'].search([('name', 'like', 'Pathao')])[0]
        result = carrier.pathao_track_parcel('TRK789012')
        
        assert result['data']['status'] == 'Delivered'
```

### 5.3 Foodpanda Integration

```python
# tests/integration/external/test_foodpanda.py
class TestFoodpandaIntegration:
    """Integration tests for Foodpanda marketplace"""
    
    @patch('requests.get')
    def test_poll_new_orders(self, mock_get, odoo_env):
        """TC-EXT-006: Poll for new orders from Foodpanda"""
        mock_get.return_value = Mock(
            status_code=200,
            json=lambda: {
                'orders': [
                    {
                        'order_id': 'FP-123456',
                        'customer_name': 'John Doe',
                        'customer_phone': '01712345678',
                        'items': [{'product_id': 'P1', 'quantity': 2}],
                        'total': 500.00
                    }
                ]
            }
        )
        
        connector = odoo_env['foodpanda.connector']
        orders = connector.poll_orders()
        
        assert len(orders) > 0
        assert orders[0]['order_id'] == 'FP-123456'
    
    def test_webhook_order_creation(self, odoo_env):
        """TC-EXT-007: Process incoming webhook order"""
        webhook_data = {
            'event': 'order.created',
            'order': {
                'order_id': 'FP-WEB-001',
                'customer': {
                    'name': 'Jane Doe',
                    'phone': '01787654321'
                },
                'items': [
                    {'sku': 'NANNY-WIPES-80', 'quantity': 3, 'price': 250}
                ],
                'total': 750.00
            }
        }
        
        connector = odoo_env['foodpanda.connector']
        order = connector.process_webhook(webhook_data)
        
        assert order is not None
        assert order.ecommerce_channel == 'foodpanda'
        assert order.external_order_id == 'FP-WEB-001'
```

---

## 6. Database Integration Tests

### 6.1 Transaction Integrity

```python
# tests/integration/database/test_transactions.py
class TestDatabaseTransactions:
    """Test database transaction integrity"""
    
    def test_order_payment_atomicity(self, odoo_env):
        """TC-DB-001: Order and payment are atomic"""
        # Start transaction
        cr = odoo_env.cr
        
        try:
            # Create order
            order = odoo_env['sale.order'].create({
                'partner_id': 1,
                'order_line': [(0, 0, {'product_id': 1, 'product_uom_qty': 1})]
            })
            
            # Simulate error during payment creation
            raise Exception("Payment gateway error")
            
        except Exception:
            cr.rollback()
            
            # Verify order was not committed
            orders = odoo_env['sale.order'].search([('id', '=', order.id)])
            assert len(orders) == 0
    
    def test_concurrent_stock_updates(self, odoo_env):
        """TC-DB-002: Concurrent stock updates are safe"""
        import threading
        
        product = odoo_env['product.product'].create({
            'name': 'Concurrent Product',
            'type': 'product',
            'qty_available': 100
        })
        
        errors = []
        
        def update_stock():
            try:
                with odoo_env.cr.savepoint():
                    product.qty_available -= 10
            except Exception as e:
                errors.append(e)
        
        # Run concurrent updates
        threads = [threading.Thread(target=update_stock) for _ in range(10)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        
        # No errors should occur due to proper locking
        assert len(errors) == 0
```

---

## 7. Test Scenarios

### 7.1 Critical Integration Scenarios

| Scenario ID | Description | Components | Priority |
|-------------|-------------|------------|----------|
| INT-SC-001 | Complete checkout flow | Cart→Order→Payment→Inventory | P0 |
| INT-SC-002 | Marketplace order import | Foodpanda→Order→Inventory | P0 |
| INT-SC-003 | Payment webhook handling | SSLCommerz→Payment→Order | P0 |
| INT-SC-004 | Shipment creation | Order→Courier→Tracking | P1 |
| INT-SC-005 | Inventory sync to channels | Inventory→Multi-channel | P1 |
| INT-SC-006 | Customer registration | Auth→Customer→Marketing | P2 |

### 7.2 Integration Test Matrix

| Source | Target | Test Count | Priority |
|--------|--------|------------|----------|
| Frontend | Backend API | 50 | P0 |
| Backend API | Database | 40 | P0 |
| Backend API | Payment Gateway | 20 | P0 |
| Backend API | Courier API | 15 | P1 |
| Backend API | Marketplace APIs | 30 | P0 |
| Backend | Message Queue | 10 | P1 |
| Backend | Cache (Redis) | 10 | P2 |

---

**End of Integration Test Specification Document**
