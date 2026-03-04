# Data Seeding Strategy

**Document ID:** DB-009  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Database Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Draft for Review

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 8, 2026 | DB Team | Initial Draft | Pending |
| 1.0 | Feb 8, 2026 | DB Team | Complete Strategy | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Seeding Scope](#2-seeding-scope)
3. [Reference Data](#3-reference-data)
4. [Configuration Data](#4-configuration-data)
5. [Sample Data](#5-sample-data)
6. [Seeding Scripts](#6-seeding-scripts)
7. [Environment-Specific Seeding](#7-environment-specific-seeding)
8. [Seeding Best Practices](#8-seeding-best-practices)

---

## 1. Executive Summary

### 1.1 Purpose
This document defines the data seeding strategy for initializing the Smart Distribution E-Commerce database with reference data, configuration settings, and sample data for development and testing environments.

### 1.2 Seeding Objectives

| Objective | Description |
|-----------|-------------|
| Consistency | Same reference data across all environments |
| Reproducibility | Repeatable seeding process |
| Environment Isolation | Different data for dev/staging/prod |
| Automation | Fully automated seeding pipeline |

### 1.3 Seeding Categories

| Category | Purpose | Environments |
|----------|---------|--------------|
| Reference Data | Lookup tables, enums | All |
| Configuration | System settings | All |
| Sample Data | Testing data | Dev, Staging |
| Demo Data | Sales presentations | Staging |
| Production Data | Real business data | Production only |

---

## 2. Seeding Scope

### 2.1 Data Categories

```
┌──────────────────────────────────────────────────────────────────────┐
│                    DATA SEEDING CATEGORIES                            │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  1. REFERENCE DATA (Required)                                        │
│     ├── E-commerce Channels                                          │
│     ├── Order Statuses                                               │
│     ├── Payment Methods                                              │
│     ├── Delivery Zones                                               │
│     └── Sync Types                                                   │
│                                                                       │
│  2. CONFIGURATION DATA (Required)                                    │
│     ├── System Parameters                                            │
│     ├── Integration Settings                                         │
│     ├── Tax Configuration                                            │
│     └── Notification Templates                                       │
│                                                                       │
│  3. SAMPLE DATA (Dev/Staging)                                        │
│     ├── Sample Products                                              │
│     ├── Sample Customers                                             │
│     ├── Sample Orders                                                │
│     └── Sample Inventory                                             │
│                                                                       │
│  4. DEMO DATA (Staging Only)                                         │
│     ├── Realistic Product Catalog                                    │
│     ├── Synthetic Customer Base                                      │
│     └── Historical Order Data                                        │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 3. Reference Data

### 3.1 E-Commerce Channels

```sql
-- 01_reference_channels.sql
-- E-commerce marketplace channels

INSERT INTO ecommerce_channel (id, name, code, channel_type, api_endpoint, is_active, sync_enabled, sync_interval_minutes, commission_rate) VALUES
(1, 'D2C Website', 'd2c', 'd2c', 'https://api.smartdistributionbd.com', TRUE, TRUE, 5, 0.00),
(2, 'Rokomari.com', 'rokomari', 'marketplace', 'https://api.rokomari.com/v1', TRUE, TRUE, 15, 12.00),
(3, 'Foodpanda', 'foodpanda', 'marketplace', 'https://api.foodpanda.bd', TRUE, TRUE, 5, 18.00),
(4, 'Othoba.com', 'othoba', 'marketplace', 'https://api.othoba.com/v2', TRUE, TRUE, 15, 10.00),
(5, 'Chaldal.com', 'chaldal', 'marketplace', 'https://api.chaldal.com/v1', FALSE, FALSE, 30, 15.00);

-- Configure channel-specific settings
UPDATE ecommerce_channel SET config = jsonb_build_object(
    'webhook_url', 'https://api.smartdistributionbd.com/webhooks/rokomari',
    'auth_type', 'api_key',
    'timeout_seconds', 30,
    'retry_attempts', 3,
    'stock_buffer_percent', 10
) WHERE code = 'rokomari';

UPDATE ecommerce_channel SET config = jsonb_build_object(
    'webhook_secret', 'foodpanda_webhook_secret_here',
    'auth_type', 'hmac',
    'timeout_seconds', 10,
    'retry_attempts', 5,
    'stock_buffer_percent', 5
) WHERE code = 'foodpanda';
```

### 3.2 Order Status Reference

```sql
-- 02_reference_order_statuses.sql
-- Order import and processing statuses

CREATE TABLE IF NOT EXISTS ecommerce_import_status (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    display_order INTEGER DEFAULT 0
);

INSERT INTO ecommerce_import_status (code, name, description, display_order) VALUES
('pending', 'Pending Import', 'Order waiting to be imported', 1),
('processing', 'Processing', 'Order import in progress', 2),
('completed', 'Completed', 'Order successfully imported', 3),
('failed', 'Failed', 'Order import failed', 4),
('skipped', 'Skipped', 'Order skipped (duplicate or invalid)', 5),
('retrying', 'Retrying', 'Retrying failed import', 6);

-- Processing statuses
CREATE TABLE IF NOT EXISTS ecommerce_processing_status (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE
);

INSERT INTO ecommerce_processing_status (code, name, description) VALUES
('pending', 'Pending Processing', 'Order imported, pending processing'),
('validated', 'Validated', 'Order validated successfully'),
('payment_pending', 'Pending Payment', 'Waiting for payment confirmation'),
('payment_confirmed', 'Payment Confirmed', 'Payment received and confirmed'),
('processing', 'Processing', 'Order being prepared'),
('packed', 'Packed', 'Order packed and ready for shipping'),
('shipped', 'Shipped', 'Order dispatched'),
('delivered', 'Delivered', 'Order delivered to customer'),
('cancelled', 'Cancelled', 'Order cancelled'),
('returned', 'Returned', 'Order returned by customer'),
('refunded', 'Refunded', 'Order refunded');
```

### 3.3 Payment Methods

```sql
-- 03_reference_payment_methods.sql
-- Payment method configuration

CREATE TABLE IF NOT EXISTS ecommerce_payment_method (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    name_bn VARCHAR(100),
    provider VARCHAR(50),
    is_active BOOLEAN DEFAULT TRUE,
    is_cod BOOLEAN DEFAULT FALSE,
    max_order_amount DECIMAL(15,2),
    config JSONB DEFAULT '{}',
    display_order INTEGER DEFAULT 0
);

INSERT INTO ecommerce_payment_method (code, name, name_bn, provider, is_active, is_cod, max_order_amount, config, display_order) VALUES
('cod', 'Cash on Delivery', 'ক্যাশ অন ডেলিভারি', 'internal', TRUE, TRUE, 10000.00, '{"icon": "cash", "instructions": "Have exact change ready"}', 1),
('bkash', 'bKash', 'বিকাশ', 'bkash', TRUE, FALSE, NULL, '{"icon": "bkash", "merchant_number": "01XXXXXXXXX"}', 2),
('nagad', 'Nagad', 'নগদ', 'nagad', TRUE, FALSE, NULL, '{"icon": "nagad", "merchant_number": "01XXXXXXXXX"}', 3),
('rocket', 'Rocket', 'রকেট', 'rocket', TRUE, FALSE, NULL, '{"icon": "rocket"}', 4),
('sslcommerz', 'Card/Mobile Banking', 'কার্ড/মোবাইল ব্যাংকিং', 'sslcommerz', TRUE, FALSE, NULL, '{"icon": "card", "supported_cards": ["visa", "mastercard", "amex"]}', 5),
('bank_transfer', 'Bank Transfer', 'ব্যাংক ট্রান্সফার', 'manual', TRUE, FALSE, NULL, '{"icon": "bank", "account_details": "Bank: XXX, Account: YYY"}', 6);
```

### 3.4 Delivery Zones

```sql
-- 04_reference_delivery_zones.sql
-- Delivery zone configuration for Bangladesh

CREATE TABLE IF NOT EXISTS ecommerce_delivery_zone (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    zone_type VARCHAR(50) NOT NULL, -- 'inside_dhaka', 'outside_dhaka', 'divisional'
    postcodes TEXT[],
    areas TEXT[],
    delivery_days_min INTEGER DEFAULT 1,
    delivery_days_max INTEGER DEFAULT 3,
    shipping_cost DECIMAL(10,2) DEFAULT 0.00,
    free_shipping_threshold DECIMAL(10,2),
    is_active BOOLEAN DEFAULT TRUE
);

INSERT INTO ecommerce_delivery_zone (name, zone_type, postcodes, areas, delivery_days_min, delivery_days_max, shipping_cost, free_shipping_threshold) VALUES
('Dhaka City', 'inside_dhaka', ARRAY['1000', '1100', '1200', '1201', '1202', '1203', '1204', '1205', '1206', '1207', '1208', '1209', '1210', '1211', '1212', '1213', '1214', '1215', '1216', '1217', '1219', '1220', '1221', '1222', '1223', '1224', '1225', '1229', '1230'], ARRAY['Gulshan', 'Banani', 'Baridhara', 'Uttara', 'Dhanmondi', 'Mohammadpur', 'Mirpur', 'Pallabi', 'Banasree', 'Rampura', 'Badda', 'Khilgaon', 'Motijheel', 'Paltan', 'Shahbagh', 'New Market', 'Lalmatia', 'Shyamoli', 'Kallyanpur', 'Agargaon', 'Sher-e-Bangla Nagar', 'Adabar', 'Bangshal', 'Chawkbazar', 'Kotwali', 'Lalbagh', 'Hazaribagh', 'Kamrangirchar', 'Dohar', 'Nawabganj', 'Demra', 'Jatrabari', 'Kadamtali', 'Sabujbagh', 'Shyampur', 'Sutrapur', 'Wari', 'Gendaria', 'Mugda', 'Maniknagar', 'Matuail', 'Dholaikhal', 'Gopibagh', 'Naya Bazar', 'Tanti Bazar', 'English Road', 'Tipu Sultan Road', 'Wari', 'Thathari Bazar', 'Gulistan', 'Paltan', 'Fakirapool', 'Motijheel', 'Arambagh', 'Nawabpur', 'Luxmibazar', 'Sutrapur', 'Gandaria', 'Kamrangirchar', 'Hajaribagh', 'Azimpur', 'New Market', 'Nilkhet', 'Elephant Road', 'Science Laboratory', 'Dhanmondi', 'Mohammadpur', 'Adabar', 'Shyamoli', 'Kallyanpur', 'Darussalam', 'Mirpur', 'Pallabi', 'Kazipara', 'Shewrapara', 'Taltola', 'Agargaon', 'Sherebanglanagar', 'Mohakhali', 'Tejgaon', 'Farmgate', 'Kawran Bazar', 'Mohakhali DOHS', 'Banani', 'Gulshan', 'Baridhara', 'Badda', 'Aftabnagar', 'Rampura', 'Banashree', 'Khilgaon', 'Sabujbagh', 'Mugdapara', 'Maniknagar', 'Goran', 'Basabo', 'Khilgaon', 'Malibagh', 'Mouchak', 'Rampura', 'Badda', 'Aftabnagar', 'Banasree', 'Merul', 'Satarkul', 'Nadda', ' Uttar Badda', ' Shahjadpur', ' Natun Bazar', ' Beraid', ' Khilkhet', ' Airport', ' Uttara', ' Uttara West', ' Uttara East', ' Uttara South', ' Uttara North', ' Turag', ' Shyampur', ' Bhasantek', ' Cantonment', ' Kafrul', ' Dhakshinkhan', ' Uttarkhan', ' Vasantek'], 1, 2, 60.00, 500.00),
('Dhaka Suburbs', 'inside_dhaka', ARRAY['1340', '1341', '1342', '1343', '1344', '1345', '1346', '1347', '1348', '1349', '1350', '1351', '1460', '1461', '1462', '1463', '1464'], ARRAY['Ashulia', 'Dhamrai', 'Savar', 'Keraniganj', 'Nabinagar', 'Hemayetpur', 'Zirani', 'Baipayl', 'Nobinagar', 'Savar Canttonment', 'Jahangirnagar University', 'DEPZ', 'EPZ', 'Ashulia Bazar', 'Rajphulbaria', 'Dhour', 'Beribadh', 'Gabtoli', 'Mirpur-1', 'Mirpur-2', 'Mirpur-6', 'Mirpur-7', 'Mirpur-10', 'Mirpur-11', 'Mirpur-12', 'Mirpur-13', 'Mirpur-14', 'Kochukhet', 'Bhashantek', 'Cantonment', 'Kafrul', 'Ibrahimpur', 'Dhaka Cantonment', 'Bhashantek', 'Cantonment', 'Kafrul', 'Ibrahimpur', 'Kochukhet', 'Tolarbag', 'Pirerbag', 'Rupnagar', 'Bawnia', 'Duaripara', 'Chatbari', 'Beribadh', 'Ahmed Nagar', 'Paikpara', 'Monipur', 'Salimullah Road', 'Rupnagar', 'Bawnia', 'Duaripara', 'Ahmed Nagar', 'Paikpara', 'Monipur', 'Salimullah Road', 'Ibrahimpur', 'Kochukhet', 'Tolarbag', 'Pirerbag', 'East Shewrapara', 'West Shewrapara', 'South Monipur', 'Borobagh'], 1, 3, 80.00, 1000.00),
('Chittagong', 'divisional', ARRAY['4000', '4100', '4200', '4210', '4211', '4212', '4213', '4214', '4215', '4216', '4217', '4218', '4219', '4220', '4221', '4222', '4223', '4224', '4225', '4226', '4227', '4228', '4229', '4230', '4310', '4311', '4320', '4330', '4340', '4350', '4360', '4370', '4380', '4390'], ARRAY['Agrabad', 'Halishahar', 'Nasirabad', 'Chawkbazar', 'Kotwali', 'Panchlaish', 'Khulshi', 'Double Mooring', 'Bandar', 'Patenga', 'Bakalia', 'Sadarghat', 'Pahartali', 'Lalkhan Bazar', 'Chandgaon', 'Bakalia', 'Sadarghat', 'Andarkilla', 'Panchlaish', 'Khulshi', 'Double Mooring', 'Bandar', 'Patenga', 'Bhatiari', 'Faujdarhat', 'Chittagong University', 'Hathazari', 'Fatikchhari', 'Sitakunda', 'Mirsarai', 'Patiya', 'Anowara', 'Banshkhali', 'Boalkhali', 'Chandanaish', 'Satkania', 'Lohagara', 'Sandwip'], 2, 4, 120.00, 1500.00),
('Sylhet', 'divisional', ARRAY['3100', '3101', '3102', '3103', '3104', '3105', '3106', '3107', '3108', '3109', '3110', '3111', '3112', '3113', '3114'], ARRAY['Zindabazar', 'Bandarbazar', 'Subidbazar', 'Ambarkhana', 'Tilagor', 'Shahjalal Upashahar', 'Dargah Gate', 'Lakkatura', 'Tukerbazar', 'Sylhet Sadar', 'Majumdari', 'Mendibagh', 'Khadimnagar', 'Gowainghat', 'Jaintiapur', 'Kanaighat', 'Companiganj', 'Zakiganj', 'Beanibazar', 'Golapganj', 'Fenchuganj', 'South Surma', 'Osmaninagar', 'Balaganj', 'Bishwanath'], 2, 4, 120.00, 1500.00),
('Khulna', 'divisional', ARRAY['9000', '9100', '9200', '9201', '9202', '9203', '9204', '9205', '9206', '9207', '9208', '9210', '9220', '9230', '9240', '9250', '9260', '9270', '9280', '9290', '9300', '9310', '9320'], ARRAY['Khalishpur', 'Daulatpur', 'Sonadanga', 'Boyra', 'Rupsa', 'Khan Jahan Ali', 'Aranghata', 'Shibbari', 'Nirala', 'Khalishpur Industrial Area', 'Khulna Sadar', 'Daulatpur', 'Sonadanga', 'Boyra', 'Rupsa', 'Khan Jahan Ali', 'Batiaghata', 'Dacope', 'Dumuria', 'Fultala', 'Koyra', 'Paikgachha', 'Phultala', 'Rupsa', 'Terokhada'], 2, 4, 120.00, 1500.00),
('Other Districts', 'outside_dhaka', ARRAY[]::TEXT[], ARRAY['All other districts in Bangladesh'], 3, 6, 150.00, 2000.00);
```

---

## 4. Configuration Data

### 4.1 System Parameters

```sql
-- 05_config_system_parameters.sql

CREATE TABLE IF NOT EXISTS ecommerce_system_parameter (
    id SERIAL PRIMARY KEY,
    key VARCHAR(100) UNIQUE NOT NULL,
    value TEXT,
    value_type VARCHAR(20) DEFAULT 'string', -- string, integer, float, boolean, json
    description TEXT,
    is_editable BOOLEAN DEFAULT TRUE,
    group_name VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

INSERT INTO ecommerce_system_parameter (key, value, value_type, description, group_name) VALUES
-- General Settings
('company.name', 'Smart Distribution (Pvt.) Ltd.', 'string', 'Company legal name', 'general'),
('company.trade_license', 'TRAD/DNCC/000000/2026', 'string', 'Trade license number', 'general'),
('company.vat_reg_no', 'VAT Registration Number', 'string', 'VAT registration number', 'general'),
('company.phone', '+880 2-9XXXXXX', 'string', 'Company phone number', 'general'),
('company.email', 'info@smartdistributionbd.com', 'string', 'Company email address', 'general'),
('company.address', 'Dhaka, Bangladesh', 'string', 'Company registered address', 'general'),

-- Order Settings
('order.auto_confirm', 'false', 'boolean', 'Auto-confirm orders on import', 'order'),
('order.duplicate_check_window', '24', 'integer', 'Hours to check for duplicate orders', 'order'),
('order.cod.max_amount', '10000', 'integer', 'Maximum order amount for COD', 'order'),
('order.reservation_timeout', '30', 'integer', 'Minutes to hold inventory reservation', 'order'),

-- Inventory Settings
('inventory.sync.enabled', 'true', 'boolean', 'Enable automatic inventory sync', 'inventory'),
('inventory.sync.interval', '300', 'integer', 'Seconds between inventory sync', 'inventory'),
('inventory.buffer.default', '10', 'integer', 'Default stock buffer percentage', 'inventory'),
('inventory.min_publish_qty', '5', 'integer', 'Minimum quantity to publish', 'inventory'),

-- Notification Settings
('notification.sms.enabled', 'true', 'boolean', 'Enable SMS notifications', 'notification'),
('notification.email.enabled', 'true', 'boolean', 'Enable email notifications', 'notification'),
('notification.whatsapp.enabled', 'true', 'boolean', 'Enable WhatsApp notifications', 'notification'),

-- Return Policy
('return.policy.enabled', 'true', 'boolean', 'Enable returns', 'returns'),
('return.policy.window', '7', 'integer', 'Days allowed for returns', 'returns');
```

### 4.2 Integration Settings

```sql
-- 06_config_integration_settings.sql

INSERT INTO ecommerce_system_parameter (key, value, value_type, description, group_name) VALUES
-- SSLCommerz Payment Gateway
('payment.sslcommerz.store_id', 'smartstore', 'string', 'SSLCommerz Store ID', 'payment'),
('payment.sslcommerz.store_password', 'xxxxxxxxxxxxxxxx', 'string', 'SSLCommerz Store Password', 'payment'),
('payment.sslcommerz.sandbox_mode', 'true', 'boolean', 'Use sandbox for testing', 'payment'),
('payment.sslcommerz.success_url', 'https://shop.smartdistributionbd.com/payment/success', 'string', 'Payment success redirect URL', 'payment'),
('payment.sslcommerz.fail_url', 'https://shop.smartdistributionbd.com/payment/fail', 'string', 'Payment failure redirect URL', 'payment'),
('payment.sslcommerz.cancel_url', 'https://shop.smartdistributionbd.com/payment/cancel', 'string', 'Payment cancel redirect URL', 'payment'),
('payment.sslcommerz.ipn_url', 'https://api.smartdistributionbd.com/webhooks/sslcommerz', 'string', 'Instant Payment Notification URL', 'payment'),

-- bKash Payment
('payment.bkash.app_key', 'xxxxxxxxxx', 'string', 'bKash App Key', 'payment'),
('payment.bkash.app_secret', 'xxxxxxxxxx', 'string', 'bKash App Secret', 'payment'),
('payment.bkash.username', 'sandboxUser', 'string', 'bKash Username', 'payment'),
('payment.bkash.password', 'xxxxxxxxxx', 'string', 'bKash Password', 'payment'),
('payment.bkash.base_url', 'https://tokenized.sandbox.bka.sh', 'string', 'bKash API Base URL', 'payment'),

-- Pathao Courier
('courier.pathao.client_id', 'xxxxxxxxxx', 'string', 'Pathao Client ID', 'courier'),
('courier.pathao.client_secret', 'xxxxxxxxxx', 'string', 'Pathao Client Secret', 'courier'),
('courier.pathao.username', 'smartdistribution', 'string', 'Pathao Username', 'courier'),
('courier.pathao.password', 'xxxxxxxxxx', 'string', 'Pathao Password', 'courier'),
('courier.pathao.base_url', 'https://api-hermes.pathao.com', 'string', 'Pathao API Base URL', 'courier'),
('courier.pathao.store_id', '12345', 'string', 'Pathao Store ID', 'courier'),

-- Redx Courier
('courier.redx.api_key', 'xxxxxxxxxx', 'string', 'Redx API Key', 'courier'),
('courier.redx.base_url', 'https://openapi.redx.com.bd', 'string', 'Redx API Base URL', 'courier');
```

---

## 5. Sample Data

### 5.1 Sample Products

```sql
-- 07_sample_products.sql
-- Sample products for development/testing

-- Only insert if in development environment
DO $$
BEGIN
    IF current_database() NOT LIKE '%prod%' THEN
        
        -- Sample categories if not exists
        INSERT INTO product_category (id, name, parent_id) VALUES
        (1001, 'Sample Baby Care', NULL),
        (1002, 'Sample Household', NULL),
        (1003, 'Sample Personal Care', NULL)
        ON CONFLICT (id) DO NOTHING;
        
        -- Sample products
        INSERT INTO product_template (id, name, default_code, categ_id, list_price, standard_price, type, sale_ok, website_published, active, qty_available) VALUES
        (10001, 'Sample Baby Diapers Large (Pack of 20)', 'SAMPLE-DIAPER-L-20', 1001, 450.00, 350.00, 'product', TRUE, TRUE, TRUE, 100),
        (10002, 'Sample Baby Wet Wipes (Pack of 3)', 'SAMPLE-WIPES-3PK', 1001, 180.00, 130.00, 'product', TRUE, TRUE, TRUE, 150),
        (10003, 'Sample Baby Oil 200ml', 'SAMPLE-BABYOIL-200', 1001, 120.00, 85.00, 'product', TRUE, TRUE, TRUE, 80),
        (10004, 'Sample Shoe Polish (Black)', 'SAMPLE-SHOEPOLISH-BLK', 1002, 75.00, 50.00, 'product', TRUE, TRUE, TRUE, 200),
        (10005, 'Sample Air Freshener 300ml', 'SAMPLE-AIRFRESH-300', 1002, 250.00, 180.00, 'product', TRUE, TRUE, TRUE, 120),
        (10006, 'Sample Toothpaste 150g', 'SAMPLE-TOOTHPASTE-150', 1003, 95.00, 65.00, 'product', TRUE, TRUE, TRUE, 300)
        ON CONFLICT (id) DO NOTHING;
        
    END IF;
END $$;
```

### 5.2 Sample Customers

```sql
-- 08_sample_customers.sql
-- Sample customers for development/testing

DO $$
BEGIN
    IF current_database() NOT LIKE '%prod%' THEN
        
        INSERT INTO res_partner (id, name, phone, email, street, city, zip, customer_rank, active) VALUES
        (20001, 'Test Customer One', '+8801712345671', 'test1@example.com', '123 Test Street', 'Dhaka', '1200', 1, TRUE),
        (20002, 'Test Customer Two', '+8801712345672', 'test2@example.com', '456 Sample Road', 'Dhaka', '1212', 1, TRUE),
        (20003, 'Test Customer Three', '+8801812345673', 'test3@example.com', '789 Demo Avenue', 'Chittagong', '4000', 1, TRUE),
        (20004, 'Test Customer Four', '+8801912345674', 'test4@example.com', '321 Example Lane', 'Sylhet', '3100', 1, TRUE),
        (20005, 'Test Customer Five', '+8801712345675', 'test5@example.com', '654 Test Block', 'Dhaka', '1229', 1, TRUE)
        ON CONFLICT (id) DO NOTHING;
        
        -- Create customer profiles
        INSERT INTO ecommerce_customer_profile (partner_id, customer_segment, marketing_consent, email_consent)
        SELECT id, 'new', TRUE, TRUE
        FROM res_partner
        WHERE id BETWEEN 20001 AND 20005
        ON CONFLICT (partner_id) DO NOTHING;
        
    END IF;
END $$;
```

### 5.3 Sample Orders

```sql
-- 09_sample_orders.sql
-- Sample orders for development/testing

DO $$
BEGIN
    IF current_database() NOT LIKE '%prod%' THEN
        
        -- Insert sample orders
        INSERT INTO ecommerce_order (id, channel_id, external_order_id, customer_name, customer_phone, delivery_address, delivery_city, order_date, total_amount, currency, payment_method, import_status, processing_status) VALUES
        (30001, 1, 'WEB-001', 'Test Customer One', '+8801712345671', '123 Test Street, Dhaka', 'Dhaka', NOW() - INTERVAL '2 days', 450.00, 'BDT', 'cod', 'completed', 'delivered'),
        (30002, 1, 'WEB-002', 'Test Customer Two', '+8801712345672', '456 Sample Road, Dhaka', 'Dhaka', NOW() - INTERVAL '1 day', 680.00, 'BDT', 'bkash', 'completed', 'shipped'),
        (30003, 2, 'ROK-1001', 'Test Customer Three', '+8801812345673', '789 Demo Avenue, Chittagong', 'Chittagong', NOW() - INTERVAL '12 hours', 250.00, 'BDT', 'sslcommerz', 'completed', 'processing')
        ON CONFLICT (id) DO NOTHING;
        
        -- Insert order lines
        INSERT INTO ecommerce_order_line (ecommerce_order_id, product_id, external_product_name, quantity, unit_price, line_total) VALUES
        (30001, 10001, 'Sample Baby Diapers Large', 1, 450.00, 450.00),
        (30002, 10002, 'Sample Baby Wet Wipes', 2, 180.00, 360.00),
        (30002, 10004, 'Sample Shoe Polish', 1, 75.00, 75.00),
        (30002, 10005, 'Sample Air Freshener', 1, 250.00, 250.00),
        (30003, 10006, 'Sample Toothpaste', 2, 95.00, 190.00),
        (30003, 10003, 'Sample Baby Oil', 1, 120.00, 120.00);
        
    END IF;
END $$;
```

---

## 6. Seeding Scripts

### 6.1 Master Seeding Script

```bash
#!/bin/bash
# seed_database.sh
# Master database seeding script

set -e

DB_NAME="${1:-smart_distribution_prod}"
ENVIRONMENT="${2:-development}"
SEED_DIR="$(dirname "$0")/seeds"

echo "======================================"
echo "Database Seeding Script"
echo "Database: ${DB_NAME}"
echo "Environment: ${ENVIRONMENT}"
echo "======================================"

# Check database connection
if ! psql -d "${DB_NAME}" -c "SELECT 1;" > /dev/null 2>&1; then
    echo "ERROR: Cannot connect to database ${DB_NAME}"
    exit 1
fi

# Function to execute SQL file
execute_sql() {
    local file="$1"
    echo "Executing: $(basename $file)"
    psql -d "${DB_NAME}" -f "$file"
}

# Always seed reference data
echo ""
echo "Seeding Reference Data..."
execute_sql "${SEED_DIR}/01_reference_channels.sql"
execute_sql "${SEED_DIR}/02_reference_order_statuses.sql"
execute_sql "${SEED_DIR}/03_reference_payment_methods.sql"
execute_sql "${SEED_DIR}/04_reference_delivery_zones.sql"

# Always seed configuration
echo ""
echo "Seeding Configuration Data..."
execute_sql "${SEED_DIR}/05_config_system_parameters.sql"
execute_sql "${SEED_DIR}/06_config_integration_settings.sql"

# Seed sample data for non-production environments
if [ "${ENVIRONMENT}" != "production" ]; then
    echo ""
    echo "Seeding Sample Data..."
    execute_sql "${SEED_DIR}/07_sample_products.sql"
    execute_sql "${SEED_DIR}/08_sample_customers.sql"
    execute_sql "${SEED_DIR}/09_sample_orders.sql"
fi

# Environment-specific seeding
echo ""
echo "Environment-specific seeding..."
if [ -f "${SEED_DIR}/10_${ENVIRONMENT}_specific.sql" ]; then
    execute_sql "${SEED_DIR}/10_${ENVIRONMENT}_specific.sql"
fi

echo ""
echo "======================================"
echo "Database seeding completed!"
echo "======================================"
```

### 6.2 Python Seeding Utility

```python
# seed_manager.py
"""
Database seeding management utility
"""
import os
import sys
import argparse
import psycopg2
from psycopg2.extras import RealDictCursor
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SeedManager:
    def __init__(self, db_config):
        self.conn = psycopg2.connect(**db_config)
        self.seed_dir = os.path.join(os.path.dirname(__file__), 'seeds')
        
    def get_seed_files(self, category=None):
        """Get list of seed SQL files"""
        files = []
        if os.path.exists(self.seed_dir):
            for f in sorted(os.listdir(self.seed_dir)):
                if f.endswith('.sql'):
                    if category is None or f.startswith(f"{category}_"):
                        files.append(os.path.join(self.seed_dir, f))
        return files
    
    def execute_seed_file(self, filepath):
        """Execute a seed SQL file"""
        logger.info(f"Executing: {os.path.basename(filepath)}")
        
        with open(filepath, 'r') as f:
            sql = f.read()
        
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql)
            self.conn.commit()
            logger.info(f"  ✓ Completed")
            return True
        except Exception as e:
            self.conn.rollback()
            logger.error(f"  ✗ Failed: {e}")
            return False
    
    def seed(self, category=None, environment='development'):
        """Run seeding process"""
        logger.info(f"Starting seeding for environment: {environment}")
        
        # Always seed reference and config
        for seed_type in ['reference', 'config']:
            files = self.get_seed_files(seed_type)
            for f in files:
                self.execute_seed_file(f)
        
        # Seed sample data for non-production
        if environment != 'production':
            files = self.get_seed_files('sample')
            for f in files:
                self.execute_seed_file(f)
        
        # Environment-specific
        env_file = os.path.join(self.seed_dir, f'{environment}.sql')
        if os.path.exists(env_file):
            self.execute_seed_file(env_file)
        
        logger.info("Seeding completed!")
    
    def reset(self):
        """Reset all seeded data"""
        logger.warning("Resetting all seeded data...")
        
        cursor = self.conn.cursor()
        
        # Truncate seeded tables (in correct order)
        tables = [
            'ecommerce_order_line',
            'ecommerce_order',
            'ecommerce_customer_profile',
            'ecommerce_product_mapping',
            'ecommerce_stock_buffer',
            'ecommerce_delivery_zone',
            'ecommerce_payment_method',
            'ecommerce_processing_status',
            'ecommerce_import_status',
            'ecommerce_channel',
            'ecommerce_system_parameter'
        ]
        
        for table in tables:
            try:
                cursor.execute(f"TRUNCATE TABLE {table} CASCADE;")
                logger.info(f"  Truncated: {table}")
            except Exception as e:
                logger.warning(f"  Could not truncate {table}: {e}")
        
        self.conn.commit()
        logger.info("Reset completed!")

def main():
    parser = argparse.ArgumentParser(description='Database Seeding Manager')
    parser.add_argument('--host', default='localhost', help='Database host')
    parser.add_argument('--database', default='smart_distribution_prod', help='Database name')
    parser.add_argument('--user', default='sd_ecommerce', help='Database user')
    parser.add_argument('--password', default='', help='Database password')
    parser.add_argument('--environment', default='development', 
                       choices=['development', 'staging', 'production'],
                       help='Target environment')
    parser.add_argument('--category', help='Specific category to seed')
    parser.add_argument('--reset', action='store_true', help='Reset seeded data')
    
    args = parser.parse_args()
    
    db_config = {
        'host': args.host,
        'database': args.database,
        'user': args.user,
        'password': args.password
    }
    
    manager = SeedManager(db_config)
    
    if args.reset:
        manager.reset()
    else:
        manager.seed(category=args.category, environment=args.environment)

if __name__ == '__main__':
    main()
```

---

## 7. Environment-Specific Seeding

### 7.1 Development Environment

```sql
-- development.sql
-- Development environment specific data

-- Enable test payment gateways in sandbox mode
UPDATE ecommerce_system_parameter 
SET value = 'true' 
WHERE key = 'payment.sslcommerz.sandbox_mode';

-- Add test courier configuration
INSERT INTO ecommerce_system_parameter (key, value, value_type, description, group_name) VALUES
('courier.test_mode', 'true', 'boolean', 'Enable test mode for couriers', 'courier'),
('notification.test_recipient', 'test@smartdistributionbd.com', 'string', 'Test notification recipient', 'notification');

-- Create test admin user (password should be changed)
-- Note: In production, use Odoo's user management
```

### 7.2 Staging Environment

```sql
-- staging.sql
-- Staging environment specific data

-- Realistic data volumes for performance testing
-- Generate synthetic order data
DO $$
DECLARE
    i INTEGER;
    customer_id INTEGER;
    channel_id INTEGER;
    order_id INTEGER;
BEGIN
    FOR i IN 1..1000 LOOP
        -- Random customer (from existing)
        SELECT id INTO customer_id 
        FROM res_partner 
        WHERE customer_rank > 0 
        ORDER BY RANDOM() 
        LIMIT 1;
        
        -- Random channel
        SELECT id INTO channel_id 
        FROM ecommerce_channel 
        WHERE is_active = TRUE 
        ORDER BY RANDOM() 
        LIMIT 1;
        
        -- Create synthetic order
        INSERT INTO ecommerce_order (
            channel_id, 
            external_order_id, 
            customer_name, 
            customer_phone,
            order_date,
            total_amount,
            import_status
        ) VALUES (
            channel_id,
            'STG-' || LPAD(i::TEXT, 6, '0'),
            'Staging Customer ' || i,
            '+88017' || LPAD((10000000 + i)::TEXT, 8, '0'),
            NOW() - (RANDOM() * INTERVAL '90 days'),
            ROUND((RANDOM() * 5000 + 500)::NUMERIC, 2),
            'completed'
        )
        RETURNING id INTO order_id;
        
        -- Add 1-3 order lines
        INSERT INTO ecommerce_order_line (
            ecommerce_order_id,
            quantity,
            unit_price,
            line_total
        )
        SELECT 
            order_id,
            (RANDOM() * 5 + 1)::INTEGER,
            ROUND((RANDOM() * 1000 + 100)::NUMERIC, 2),
            0
        FROM generate_series(1, (RANDOM() * 3 + 1)::INTEGER);
        
        -- Update line totals
        UPDATE ecommerce_order_line 
        SET line_total = quantity * unit_price 
        WHERE ecommerce_order_id = order_id;
        
    END LOOP;
END $$;
```

---

## 8. Seeding Best Practices

### 8.1 Seeding Guidelines

1. **Idempotency:** All seed scripts should be idempotent (safe to run multiple times)
2. **Environment Awareness:** Check environment before inserting sensitive data
3. **Referential Integrity:** Maintain foreign key constraints
4. **Realism:** Use realistic data patterns for testing
5. **Documentation:** Document all seeded data for reference

### 8.2 Security Considerations

- Never commit real credentials to seed files
- Use environment variables for sensitive values
- Mark test data clearly to avoid confusion
- Use `ON CONFLICT DO NOTHING` for safe re-runs

---

**Document End**
