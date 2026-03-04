# API Endpoint Catalog

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

## Table of Contents

1. [Overview](#overview)
2. [Authentication Endpoints](#authentication-endpoints)
3. [Product Catalog Endpoints](#product-catalog-endpoints)
4. [Order Management Endpoints](#order-management-endpoints)
5. [Customer Account Endpoints](#customer-account-endpoints)
6. [Inventory Endpoints](#inventory-endpoints)
7. [Payment Endpoints](#payment-endpoints)
8. [Shipping Endpoints](#shipping-endpoints)
9. [Cart Endpoints](#cart-endpoints)
10. [Wishlist Endpoints](#wishlist-endpoints)
11. [Review Endpoints](#review-endpoints)
12. [Webhook Endpoints](#webhook-endpoints)
13. [Admin Endpoints](#admin-endpoints)
14. [External Integration Endpoints](#external-integration-endpoints)

---

## Overview

This catalog provides a comprehensive list of all API endpoints available in the Smart Distribution E-Commerce platform, organized by functional category.

### Base URL
```
Production:  https://api.smartdistributionbd.com/v1
Staging:     https://api-staging.smartdistributionbd.com/v1
Development: https://api-dev.smartdistributionbd.com/v1
```

### Authentication
All endpoints except `/auth/*` require authentication via Bearer token or API key.

---

## Authentication Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/auth/register` | Register new customer | No |
| POST | `/auth/login` | Customer login (email/password) | No |
| POST | `/auth/login-phone` | Customer login (phone/OTP) | No |
| POST | `/auth/phone-otp` | Request phone OTP | No |
| POST | `/auth/verify-otp` | Verify phone OTP | No |
| POST | `/auth/social/{provider}` | Social login (Google, Facebook) | No |
| POST | `/auth/refresh` | Refresh access token | No |
| POST | `/auth/logout` | Logout customer | Yes |
| POST | `/auth/forgot-password` | Request password reset | No |
| POST | `/auth/reset-password` | Reset password | No |
| GET | `/auth/me` | Get current user info | Yes |

---

## Product Catalog Endpoints

### Products

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/products` | List all products | Public |
| GET | `/products/{id}` | Get product by ID | Public |
| GET | `/products/{id}/variants` | Get product variants | Public |
| GET | `/products/search` | Search products | Public |
| GET | `/products/featured` | Get featured products | Public |
| GET | `/products/new-arrivals` | Get new arrivals | Public |
| GET | `/products/best-sellers` | Get best selling products | Public |
| GET | `/products/related/{id}` | Get related products | Public |
| GET | `/products/recommendations` | Get personalized recommendations | Yes |
| POST | `/products/{id}/notify` | Notify when back in stock | Public |

### Categories

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/categories` | List all categories | Public |
| GET | `/categories/{id}` | Get category details | Public |
| GET | `/categories/{id}/products` | Get products in category | Public |
| GET | `/categories/{id}/subcategories` | Get subcategories | Public |
| GET | `/categories/tree` | Get full category tree | Public |

### Brands

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/brands` | List all brands | Public |
| GET | `/brands/{id}` | Get brand details | Public |
| GET | `/brands/{id}/products` | Get products by brand | Public |

### Search & Filter

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/search` | Global search | Public |
| GET | `/search/suggestions` | Search autocomplete | Public |
| GET | `/search/filters` | Get available filters | Public |
| GET | `/search/facets` | Get search facets | Public |

---

## Order Management Endpoints

### Customer Orders

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/orders` | List customer orders | Yes |
| POST | `/orders` | Create new order | Yes |
| GET | `/orders/{id}` | Get order details | Yes |
| PUT | `/orders/{id}` | Update order (before processing) | Yes |
| POST | `/orders/{id}/cancel` | Cancel order | Yes |
| POST | `/orders/{id}/reorder` | Reorder previous order | Yes |
| GET | `/orders/{id}/tracking` | Track order status | Yes |
| GET | `/orders/{id}/invoice` | Get order invoice | Yes |
| POST | `/orders/{id}/return` | Initiate return request | Yes |
| GET | `/orders/validate-coupon` | Validate coupon code | Yes |

### Order Items

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/orders/{id}/items` | Get order items | Yes |
| POST | `/orders/{id}/items` | Add item to order | Yes |
| PUT | `/orders/{id}/items/{item_id}` | Update order item | Yes |
| DELETE | `/orders/{id}/items/{item_id}` | Remove order item | Yes |

### Admin Order Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/admin/orders` | List all orders | Admin |
| GET | `/admin/orders/{id}` | Get order details | Admin |
| PUT | `/admin/orders/{id}/status` | Update order status | Admin |
| POST | `/admin/orders/{id}/process` | Process order | Admin |
| POST | `/admin/orders/{id}/ship` | Mark as shipped | Admin |
| POST | `/admin/orders/{id}/deliver` | Mark as delivered | Admin |
| POST | `/admin/orders/import` | Import external orders | Admin |
| GET | `/admin/orders/export` | Export orders | Admin |

---

## Customer Account Endpoints

### Profile Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/account/profile` | Get customer profile | Yes |
| PUT | `/account/profile` | Update profile | Yes |
| PATCH | `/account/profile` | Partial profile update | Yes |
| POST | `/account/avatar` | Upload profile picture | Yes |
| DELETE | `/account` | Delete account | Yes |

### Address Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/account/addresses` | List saved addresses | Yes |
| POST | `/account/addresses` | Add new address | Yes |
| GET | `/account/addresses/{id}` | Get address details | Yes |
| PUT | `/account/addresses/{id}` | Update address | Yes |
| DELETE | `/account/addresses/{id}` | Delete address | Yes |
| POST | `/account/addresses/{id}/default` | Set as default | Yes |

### Order History

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/account/orders` | Get order history | Yes |
| GET | `/account/orders/recent` | Get recent orders | Yes |
| GET | `/account/purchases` | Get purchase history | Yes |

### Preferences

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/account/preferences` | Get preferences | Yes |
| PUT | `/account/preferences` | Update preferences | Yes |
| GET | `/account/notifications` | Get notification settings | Yes |
| PUT | `/account/notifications` | Update notification settings | Yes |

---

## Inventory Endpoints

### Stock Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/inventory/products/{id}` | Get product stock level | Public |
| GET | `/inventory/products/{id}/availability` | Check availability | Public |
| POST | `/inventory/reserve` | Reserve stock | Yes |
| POST | `/inventory/release` | Release reservation | Yes |
| GET | `/inventory/warehouses` | List warehouses | Public |
| GET | `/inventory/warehouses/{id}` | Get warehouse details | Public |

### Admin Inventory

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/admin/inventory/stock` | Get all stock levels | Admin |
| PUT | `/admin/inventory/stock/{id}` | Update stock level | Admin |
| POST | `/admin/inventory/adjust` | Adjust inventory | Admin |
| GET | `/admin/inventory/movements` | Get stock movements | Admin |
| GET | `/admin/inventory/low-stock` | Get low stock alerts | Admin |
| GET | `/admin/inventory/out-of-stock` | Get out of stock items | Admin |

---

## Payment Endpoints

### Payment Processing

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/payments/initiate` | Initiate payment | Yes |
| POST | `/payments/execute` | Execute payment | Yes |
| POST | `/payments/verify` | Verify payment | Yes |
| GET | `/payments/{id}` | Get payment details | Yes |
| GET | `/payments/{id}/status` | Check payment status | Yes |
| POST | `/payments/{id}/cancel` | Cancel payment | Yes |
| POST | `/payments/{id}/refund` | Process refund | Yes |

### Payment Methods

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/payments/methods` | List available methods | Public |
| GET | `/payments/methods/{id}` | Get method details | Public |

### Transactions

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/payments/transactions` | List transactions | Yes |
| GET | `/payments/transactions/{id}` | Get transaction details | Yes |

### bKash Integration

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/payments/bkash/grant-token` | Get bKash token | Server |
| POST | `/payments/bkash/create` | Create bKash payment | Yes |
| POST | `/payments/bkash/execute` | Execute bKash payment | Yes |
| POST | `/payments/bkash/query` | Query bKash payment | Server |
| POST | `/payments/bkash/refund` | Refund bKash payment | Server |

### Nagad Integration

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/payments/nagad/initialize` | Initialize Nagad payment | Yes |
| POST | `/payments/nagad/complete` | Complete Nagad payment | Yes |
| POST | `/payments/nagad/verify` | Verify Nagad payment | Server |

### SSLCommerz Integration

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/payments/sslcommerz/initiate` | Initiate SSLCommerz | Yes |
| POST | `/payments/sslcommerz/validate` | Validate SSLCommerz | Server |
| POST | `/payments/sslcommerz/ipn` | IPN webhook | Server |

---

## Shipping Endpoints

### Shipping Calculation

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/shipping/calculate` | Calculate shipping cost | Public |
| GET | `/shipping/zones` | Get delivery zones | Public |
| GET | `/shipping/zones/{id}` | Get zone details | Public |
| POST | `/shipping/estimate` | Estimate delivery time | Public |

### Courier Integration

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/shipping/pathao/create` | Create Pathao parcel | Admin |
| GET | `/shipping/pathao/track/{id}` | Track Pathao shipment | Yes |
| POST | `/shipping/redx/create` | Create Redx parcel | Admin |
| GET | `/shipping/redx/track/{id}` | Track Redx shipment | Yes |

### Delivery Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/shipping/orders/{id}/status` | Get delivery status | Yes |
| POST | `/shipping/orders/{id}/reschedule` | Reschedule delivery | Yes |
| GET | `/shipping/track/{tracking_number}` | Track by tracking number | Public |

---

## Cart Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/cart` | Get current cart | Yes/Guest |
| POST | `/cart/items` | Add item to cart | Yes/Guest |
| PUT | `/cart/items/{id}` | Update cart item | Yes/Guest |
| DELETE | `/cart/items/{id}` | Remove cart item | Yes/Guest |
| DELETE | `/cart` | Clear cart | Yes/Guest |
| POST | `/cart/apply-coupon` | Apply coupon code | Yes/Guest |
| DELETE | `/cart/coupon` | Remove coupon | Yes/Guest |
| POST | `/cart/merge` | Merge guest cart | Yes |
| GET | `/cart/summary` | Get cart summary | Yes/Guest |

---

## Wishlist Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/wishlist` | Get wishlist items | Yes |
| POST | `/wishlist` | Add to wishlist | Yes |
| DELETE | `/wishlist/{product_id}` | Remove from wishlist | Yes |
| POST | `/wishlist/{product_id}/move-to-cart` | Move to cart | Yes |
| DELETE | `/wishlist` | Clear wishlist | Yes |

---

## Review Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/products/{id}/reviews` | Get product reviews | Public |
| POST | `/products/{id}/reviews` | Add review | Yes |
| PUT | `/reviews/{id}` | Update review | Yes |
| DELETE | `/reviews/{id}` | Delete review | Yes |
| POST | `/reviews/{id}/helpful` | Mark as helpful | Yes |
| GET | `/account/reviews` | Get my reviews | Yes |

---

## Webhook Endpoints

### Webhook Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/webhooks` | List registered webhooks | Admin |
| POST | `/webhooks` | Register webhook | Admin |
| GET | `/webhooks/{id}` | Get webhook details | Admin |
| PUT | `/webhooks/{id}` | Update webhook | Admin |
| DELETE | `/webhooks/{id}` | Delete webhook | Admin |
| POST | `/webhooks/{id}/test` | Test webhook | Admin |

### Provider Webhooks (Inbound)

| Method | Endpoint | Description | Source |
|--------|----------|-------------|--------|
| POST | `/webhooks/foodpanda` | Foodpanda events | Foodpanda |
| POST | `/webhooks/rokomari` | Rokomari events | Rokomari |
| POST | `/webhooks/othoba` | Othoba events | Othoba |
| POST | `/webhooks/chaldal` | Chaldal events | Chaldal |
| POST | `/webhooks/bkash` | bKash IPN | bKash |
| POST | `/webhooks/nagad` | Nagad IPN | Nagad |
| POST | `/webhooks/sslcommerz` | SSLCommerz IPN | SSLCommerz |
| POST | `/webhooks/pathao` | Pathao tracking | Pathao |
| POST | `/webhooks/redx` | Redx tracking | Redx |

---

## Admin Endpoints

### Dashboard

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/admin/dashboard` | Get dashboard data | Admin |
| GET | `/admin/dashboard/stats` | Get statistics | Admin |
| GET | `/admin/dashboard/revenue` | Get revenue data | Admin |
| GET | `/admin/dashboard/orders` | Get order metrics | Admin |

### Product Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/admin/products` | List all products | Admin |
| POST | `/admin/products` | Create product | Admin |
| PUT | `/admin/products/{id}` | Update product | Admin |
| DELETE | `/admin/products/{id}` | Delete product | Admin |
| POST | `/admin/products/bulk` | Bulk operations | Admin |
| POST | `/admin/products/import` | Import products | Admin |
| GET | `/admin/products/export` | Export products | Admin |

### Customer Management

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/admin/customers` | List customers | Admin |
| GET | `/admin/customers/{id}` | Get customer | Admin |
| PUT | `/admin/customers/{id}` | Update customer | Admin |
| GET | `/admin/customers/{id}/orders` | Get customer orders | Admin |

### Reports

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/admin/reports/sales` | Sales report | Admin |
| GET | `/admin/reports/products` | Product report | Admin |
| GET | `/admin/reports/customers` | Customer report | Admin |
| GET | `/admin/reports/inventory` | Inventory report | Admin |
| GET | `/admin/reports/payments` | Payment report | Admin |

### Configuration

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/admin/config` | Get configuration | Admin |
| PUT | `/admin/config` | Update configuration | Admin |
| GET | `/admin/channels` | List channels | Admin |
| PUT | `/admin/channels/{id}` | Update channel | Admin |

---

## External Integration Endpoints

### Marketplace Integration

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/integrations/marketplaces` | List marketplaces | Admin |
| GET | `/integrations/marketplaces/{id}/status` | Get connection status | Admin |
| POST | `/integrations/marketplaces/{id}/sync` | Trigger sync | Admin |
| GET | `/integrations/marketplaces/{id}/logs` | Get sync logs | Admin |

### Product Mapping

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/integrations/mappings` | List product mappings | Admin |
| POST | `/integrations/mappings` | Create mapping | Admin |
| PUT | `/integrations/mappings/{id}` | Update mapping | Admin |
| DELETE | `/integrations/mappings/{id}` | Delete mapping | Admin |
| POST | `/integrations/mappings/bulk` | Bulk mapping | Admin |

---

## API Endpoint Summary

| Category | Public | Authenticated | Admin | Total |
|----------|--------|---------------|-------|-------|
| Authentication | 9 | 1 | 0 | 10 |
| Product Catalog | 11 | 1 | 0 | 12 |
| Order Management | 0 | 9 | 8 | 17 |
| Customer Account | 0 | 13 | 0 | 13 |
| Inventory | 4 | 2 | 5 | 11 |
| Payment | 2 | 6 | 0 | 8 |
| Shipping | 6 | 1 | 2 | 9 |
| Cart | 0 | 9 | 0 | 9 |
| Wishlist | 0 | 5 | 0 | 5 |
| Reviews | 1 | 5 | 0 | 6 |
| Webhooks | 0 | 0 | 9 | 9 |
| Admin | 0 | 0 | 22 | 22 |
| External Integration | 0 | 0 | 9 | 9 |
| **TOTAL** | **33** | **52** | **55** | **140** |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial catalog |
| 1.0 | Feb 8, 2026 | Technical Team | Complete endpoint listing |

---

## Related Documents

- RESTful API Specification Document
- OpenAPI/Swagger Specification
- API Authentication Guide
