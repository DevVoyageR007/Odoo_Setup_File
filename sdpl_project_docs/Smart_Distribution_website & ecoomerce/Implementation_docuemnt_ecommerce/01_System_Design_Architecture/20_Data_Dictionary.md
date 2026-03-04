# Data Dictionary

**Document ID:** SD-020  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Data Dictionary Overview

This document provides a comprehensive data dictionary for the Smart Distribution E-Commerce platform database. It defines all tables, columns, data types, constraints, and business meanings.

## 2. Schema: customers

### 2.1 customers

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| email | VARCHAR(255) | NO | - | Unique email address |
| password_hash | VARCHAR(255) | YES | NULL | Bcrypt hashed password |
| first_name | VARCHAR(100) | NO | - | Customer first name |
| last_name | VARCHAR(100) | NO | - | Customer last name |
| phone | VARCHAR(20) | YES | NULL | Phone number |
| date_of_birth | DATE | YES | NULL | Date of birth |
| gender | VARCHAR(10) | YES | NULL | Gender: male, female, other |
| marketing_consent | BOOLEAN | YES | FALSE | Marketing email consent |
| email_verified_at | TIMESTAMPTZ | YES | NULL | Email verification timestamp |
| phone_verified_at | TIMESTAMPTZ | YES | NULL | Phone verification timestamp |
| customer_group_id | BIGINT | YES | NULL | FK to customer_groups |
| is_active | BOOLEAN | YES | TRUE | Account status |
| failed_login_attempts | INTEGER | YES | 0 | Failed login count |
| locked_until | TIMESTAMPTZ | YES | NULL | Account lock expiry |
| created_at | TIMESTAMPTZ | YES | NOW() | Record creation time |
| updated_at | TIMESTAMPTZ | YES | NOW() | Last update time |

### 2.2 addresses

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| customer_id | BIGINT | NO | - | FK to customers |
| type | VARCHAR(20) | NO | - | Type: shipping/billing |
| is_default | BOOLEAN | YES | FALSE | Default address flag |
| label | VARCHAR(50) | YES | NULL | Address label (Home, Office) |
| name | VARCHAR(200) | NO | - | Recipient name |
| phone | VARCHAR(20) | NO | - | Recipient phone |
| address_line1 | VARCHAR(255) | NO | - | Street address |
| address_line2 | VARCHAR(255) | YES | NULL | Apartment, suite, etc. |
| city | VARCHAR(100) | NO | - | City name |
| district | VARCHAR(100) | NO | - | District name |
| postal_code | VARCHAR(20) | YES | NULL | Postal/ZIP code |
| country | VARCHAR(100) | YES | 'Bangladesh' | Country |
| instructions | TEXT | YES | NULL | Delivery instructions |
| created_at | TIMESTAMPTZ | YES | NOW() | Record creation time |
| updated_at | TIMESTAMPTZ | YES | NOW() | Last update time |

## 3. Schema: ecommerce

### 3.1 products

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| sku | VARCHAR(100) | NO | - | Stock keeping unit |
| name | VARCHAR(255) | NO | - | Product name |
| slug | VARCHAR(255) | NO | - | URL-friendly identifier |
| description | TEXT | YES | NULL | Full description (HTML) |
| short_description | VARCHAR(500) | YES | NULL | Short description |
| category_id | BIGINT | YES | NULL | FK to categories |
| brand | VARCHAR(100) | YES | NULL | Brand name |
| base_price | DECIMAL(15,2) | NO | - | Regular price |
| sale_price | DECIMAL(15,2) | YES | NULL | Sale price if discounted |
| cost_price | DECIMAL(15,2) | YES | NULL | Cost for profit calc |
| tax_class | VARCHAR(50) | YES | 'standard' | Tax classification |
| weight | DECIMAL(10,3) | YES | NULL | Weight in kg |
| dimensions | JSONB | YES | NULL | {l, w, h} in cm |
| is_published | BOOLEAN | YES | FALSE | Published status |
| is_featured | BOOLEAN | YES | FALSE | Featured product flag |
| is_digital | BOOLEAN | YES | FALSE | Digital product flag |
| manage_stock | BOOLEAN | YES | TRUE | Stock tracking enabled |
| stock_quantity | INTEGER | YES | 0 | Current stock level |
| low_stock_threshold | INTEGER | YES | 10 | Low stock alert level |
| meta_title | VARCHAR(70) | YES | NULL | SEO title |
| meta_description | VARCHAR(160) | YES | NULL | SEO description |
| meta_keywords | VARCHAR(255) | YES | NULL | SEO keywords |
| created_at | TIMESTAMPTZ | YES | NOW() | Record creation time |
| updated_at | TIMESTAMPTZ | YES | NOW() | Last update time |
| deleted_at | TIMESTAMPTZ | YES | NULL | Soft delete timestamp |

### 3.2 categories

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| parent_id | BIGINT | YES | NULL | FK to parent category |
| name | VARCHAR(200) | NO | - | Category name |
| slug | VARCHAR(200) | NO | - | URL identifier |
| description | TEXT | YES | NULL | Category description |
| image_url | VARCHAR(500) | YES | NULL | Category image |
| meta_title | VARCHAR(70) | YES | NULL | SEO title |
| meta_description | VARCHAR(160) | YES | NULL | SEO description |
| sort_order | INTEGER | YES | 0 | Display order |
| is_active | BOOLEAN | YES | TRUE | Active status |
| path | VARCHAR(500) | NO | - | Full category path |
| created_at | TIMESTAMPTZ | YES | NOW() | Record creation time |
| updated_at | TIMESTAMPTZ | YES | NOW() | Last update time |

## 4. Schema: sales

### 4.1 orders

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| order_number | VARCHAR(50) | NO | - | Human-readable order ID |
| customer_id | BIGINT | YES | NULL | FK to customers |
| customer_email | VARCHAR(255) | NO | - | Customer email snapshot |
| customer_phone | VARCHAR(20) | YES | NULL | Customer phone snapshot |
| status | VARCHAR(50) | NO | 'pending' | Order status |
| payment_status | VARCHAR(50) | NO | 'pending' | Payment status |
| fulfillment_status | VARCHAR(50) | YES | 'unfulfilled' | Fulfillment status |
| currency | CHAR(3) | YES | 'BDT' | Currency code |
| subtotal | DECIMAL(15,2) | NO | 0 | Sum of line items |
| discount_total | DECIMAL(15,2) | YES | 0 | Total discounts |
| shipping_cost | DECIMAL(15,2) | YES | 0 | Shipping cost |
| tax_total | DECIMAL(15,2) | YES | 0 | Tax amount |
| grand_total | DECIMAL(15,2) | NO | 0 | Final total |
| coupon_code | VARCHAR(50) | YES | NULL | Applied coupon |
| payment_method | VARCHAR(50) | YES | NULL | Payment method |
| payment_transaction_id | VARCHAR(255) | YES | NULL | Gateway transaction ID |
| paid_at | TIMESTAMPTZ | YES | NULL | Payment timestamp |
| shipping_address | JSONB | NO | - | Delivery address |
| billing_address | JSONB | YES | NULL | Billing address |
| shipping_method | VARCHAR(100) | YES | NULL | Shipping method |
| source | VARCHAR(50) | YES | 'website' | Order source |
| notes | TEXT | YES | NULL | Customer notes |
| internal_notes | TEXT | YES | NULL | Staff notes |
| ip_address | INET | YES | NULL | Customer IP |
| user_agent | TEXT | YES | NULL | Browser user agent |
| created_at | TIMESTAMPTZ | YES | NOW() | Record creation time |
| updated_at | TIMESTAMPTZ | YES | NOW() | Last update time |
| confirmed_at | TIMESTAMPTZ | YES | NULL | Confirmation time |
| packed_at | TIMESTAMPTZ | YES | NULL | Packing completion |
| shipped_at | TIMESTAMPTZ | YES | NULL | Shipping time |
| delivered_at | TIMESTAMPTZ | YES | NULL | Delivery time |
| cancelled_at | TIMESTAMPTZ | YES | NULL | Cancellation time |

### 4.2 order_lines

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| order_id | BIGINT | NO | - | FK to orders |
| product_id | BIGINT | YES | NULL | FK to products |
| product_name | VARCHAR(255) | NO | - | Product name snapshot |
| product_sku | VARCHAR(100) | NO | - | SKU snapshot |
| product_image | VARCHAR(500) | YES | NULL | Image URL snapshot |
| quantity | INTEGER | NO | - | Quantity ordered |
| unit_price | DECIMAL(15,2) | NO | - | Price per unit |
| original_price | DECIMAL(15,2) | YES | NULL | Original price |
| discount_amount | DECIMAL(15,2) | YES | 0 | Line discount |
| tax_amount | DECIMAL(15,2) | YES | 0 | Line tax |
| line_total | DECIMAL(15,2) | NO | - | Line total |
| attributes | JSONB | YES | NULL | Selected attributes |
| created_at | TIMESTAMPTZ | YES | NOW() | Record creation time |

## 5. Schema: payments

### 5.1 payments

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| order_id | BIGINT | NO | - | FK to orders |
| amount | DECIMAL(15,2) | NO | - | Payment amount |
| currency | CHAR(3) | YES | 'BDT' | Currency code |
| method | VARCHAR(50) | NO | - | Payment method code |
| gateway | VARCHAR(50) | NO | - | Gateway provider |
| transaction_id | VARCHAR(255) | YES | NULL | Gateway transaction ID |
| gateway_response | JSONB | YES | NULL | Raw gateway response |
| status | VARCHAR(50) | NO | 'pending' | Payment status |
| paid_at | TIMESTAMPTZ | YES | NULL | Completion time |
| created_at | TIMESTAMPTZ | YES | NOW() | Record creation time |
| updated_at | TIMESTAMPTZ | YES | NOW() | Last update time |

## 6. Schema: inventory

### 6.1 stock_quant

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| product_id | BIGINT | NO | - | FK to products |
| warehouse_id | BIGINT | NO | - | FK to warehouses |
| location_id | BIGINT | YES | NULL | FK to locations |
| quantity | INTEGER | NO | 0 | Physical quantity |
| reserved_quantity | INTEGER | NO | 0 | Reserved for orders |
| available_quantity | INTEGER | NO | - | Computed: qty - reserved |
| lot_number | VARCHAR(100) | YES | NULL | Batch/lot number |
| expiry_date | DATE | YES | NULL | Expiration date |
| updated_at | TIMESTAMPTZ | YES | NOW() | Last update time |

### 6.2 stock_moves

| Column | Data Type | Nullable | Default | Description |
|--------|-----------|----------|---------|-------------|
| id | BIGSERIAL | NO | AUTO | Primary key |
| product_id | BIGINT | NO | - | FK to products |
| warehouse_id | BIGINT | NO | - | FK to warehouses |
| reference_type | VARCHAR(50) | YES | NULL | Source document type |
| reference_id | BIGINT | YES | NULL | Source document ID |
| quantity | INTEGER | NO | - | Movement quantity |
| move_type | VARCHAR(20) | NO | - | in/out/adjustment |
| source_location_id | BIGINT | YES | NULL | From location |
| dest_location_id | BIGINT | YES | NULL | To location |
| lot_number | VARCHAR(100) | YES | NULL | Lot number |
| notes | TEXT | YES | NULL | Movement notes |
| created_by | BIGINT | YES | NULL | User who created |
| created_at | TIMESTAMPTZ | YES | NOW() | Movement time |

## 7. Enumeration Values

### 7.1 Order Status Values

| Value | Description |
|-------|-------------|
| pending | Order created, awaiting confirmation |
| confirmed | Order confirmed, awaiting payment |
| processing | Payment received, processing order |
| packed | Items packed, ready for shipping |
| shipped | Order shipped to customer |
| delivered | Order delivered to customer |
| cancelled | Order cancelled |
| refunded | Order refunded |

### 7.2 Payment Status Values

| Value | Description |
|-------|-------------|
| pending | Payment initiated |
| processing | Payment in progress |
| completed | Payment successful |
| failed | Payment failed |
| cancelled | Payment cancelled |
| refunded | Payment refunded |

### 7.3 Payment Method Values

| Value | Description |
|-------|-------------|
| bkash | bKash mobile payment |
| nagad | Nagad mobile payment |
| sslcommerz | SSLCommerz gateway |
| rocket | Rocket mobile banking |
| cod | Cash on delivery |
| bank_transfer | Bank transfer |

## 8. Appendix

### 8.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Data Dictionary*
