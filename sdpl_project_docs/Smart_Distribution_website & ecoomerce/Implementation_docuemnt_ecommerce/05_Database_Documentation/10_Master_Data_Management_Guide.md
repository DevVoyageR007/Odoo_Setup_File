# Master Data Management Guide

**Document ID:** DB-010  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Guide | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Master Data Architecture](#2-master-data-architecture)
3. [Data Governance](#3-data-governance)
4. [Product Master Data](#4-product-master-data)
5. [Customer Master Data](#5-customer-master-data)
6. [Supplier Master Data](#6-supplier-master-data)
7. [Price Management](#7-price-management)
8. [Data Quality Management](#8-data-quality-management)
9. [Master Data Synchronization](#9-master-data-synchronization)

---

## 1. Executive Summary

### 1.1 Purpose
This document establishes the Master Data Management (MDM) framework for the Smart Distribution E-Commerce platform, ensuring data consistency, accuracy, and governance across all business processes and channels.

### 1.2 Master Data Scope

| Domain | Entities | Records | Owner |
|--------|----------|---------|-------|
| Product | Products, Categories, Attributes | 500+ SKUs | Product Manager |
| Customer | Customers, Addresses, Contacts | 50,000+ | CRM Manager |
| Supplier | Vendors, Manufacturers | 100+ | Procurement |
| Pricing | Price Lists, Discounts, Promotions | Dynamic | Commercial |
| Location | Warehouses, Stores, Zones | 5 | Operations |

### 1.3 MDM Objectives

- **Single Source of Truth:** Centralized master data repository
- **Data Quality:** >99% accuracy for critical master data
- **Governance:** Clear ownership and approval workflows
- **Synchronization:** Real-time sync across all channels

---

## 2. Master Data Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                  MASTER DATA ARCHITECTURE                             │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                  MASTER DATA HUB                                │ │
│  │                     Odoo 19 CE                                  │ │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │ │
│  │  │ Products │  │Customers │  │Suppliers │  │  Prices  │       │ │
│  │  │  (500+)  │  │ (50000+) │  │  (100+)  │  │ (Dynamic)│       │ │
│  │  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘       │ │
│  └───────┼────────────┼────────────┼────────────┼───────────────┘ │
│          │            │            │            │                   │
│          └────────────┴────────────┴────────────┘                   │
│                       │                                             │
│                       ▼                                             │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │               MASTER DATA MANAGEMENT LAYER                      │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │ │
│  │  │ Data Quality │  │   Workflow   │  │   Audit Log  │          │ │
│  │  │   Engine     │  │   Engine     │  │    System    │          │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │ │
│  └────────────────────┬───────────────────────────────────────────┘ │
│                       │                                             │
│          ┌────────────┼────────────┐                                │
│          ▼            ▼            ▼                                │
│  ┌──────────────┐ ┌──────────┐ ┌──────────┐                       │
│  │   E-Commerce │ │  Mobile  │ │  External│                       │
│  │    Website   │ │   App    │ │ Channels │                       │
│  └──────────────┘ └──────────┘ └──────────┘                       │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 3. Data Governance

### 3.1 Data Ownership Matrix

| Data Entity | Owner | Stewards | Approvers |
|-------------|-------|----------|-----------|
| Product Master | Product Manager | Category Managers | Commercial Director |
| Product Pricing | Commercial Manager | Pricing Analyst | CFO |
| Customer Master | CRM Manager | Sales Team | Sales Director |
| Supplier Master | Procurement Manager | Buying Team | COO |
| Channel Configuration | E-commerce Manager | Operations Team | CTO |

### 3.2 Data Quality Rules

```sql
-- Data quality rules engine
CREATE TABLE md_data_quality_rules (
    id SERIAL PRIMARY KEY,
    entity_type VARCHAR(50) NOT NULL,
    field_name VARCHAR(100) NOT NULL,
    rule_type VARCHAR(50) NOT NULL, -- required, unique, format, range, reference
    rule_config JSONB NOT NULL,
    error_message VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    severity VARCHAR(20) DEFAULT 'error' -- error, warning
);

-- Product data quality rules
INSERT INTO md_data_quality_rules (entity_type, field_name, rule_type, rule_config, error_message) VALUES
('product', 'default_code', 'required', '{}', 'Product SKU is required'),
('product', 'default_code', 'unique', '{}', 'Product SKU must be unique'),
('product', 'name', 'required', '{}', 'Product name is required'),
('product', 'list_price', 'range', '{"min": 0}', 'Price must be positive'),
('product', 'categ_id', 'reference', '{"table": "product_category"}', 'Invalid category'),
('product', 'barcode', 'format', '{"pattern": "^[0-9]{8,13}$"}', 'Barcode must be 8-13 digits');

-- Customer data quality rules
INSERT INTO md_data_quality_rules (entity_type, field_name, rule_type, rule_config, error_message, severity) VALUES
('customer', 'name', 'required', '{}', 'Customer name is required', 'error'),
('customer', 'phone', 'format', '{"pattern": "^\\+88[0-9]{11}$"}', 'Phone must be +88 followed by 11 digits', 'error'),
('customer', 'email', 'format', '{"pattern": "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$"}', 'Invalid email format', 'warning');
```

### 3.3 Change Approval Workflow

```sql
-- Master data change requests
CREATE TABLE md_change_request (
    id SERIAL PRIMARY KEY,
    entity_type VARCHAR(50) NOT NULL,
    entity_id INTEGER NOT NULL,
    change_type VARCHAR(20) NOT NULL, -- create, update, delete
    changes JSONB NOT NULL,
    requested_by INTEGER REFERENCES res_users(id),
    requested_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    status VARCHAR(20) DEFAULT 'pending', -- pending, approved, rejected, implemented
    approved_by INTEGER REFERENCES res_users(id),
    approved_at TIMESTAMP WITH TIME ZONE,
    rejection_reason TEXT,
    implemented_at TIMESTAMP WITH TIME ZONE,
    implementation_log TEXT
);

-- Function to create change request
CREATE OR REPLACE FUNCTION md_create_change_request(
    p_entity_type VARCHAR,
    p_entity_id INTEGER,
    p_change_type VARCHAR,
    p_changes JSONB,
    p_requested_by INTEGER
) RETURNS INTEGER AS $$
DECLARE
    v_request_id INTEGER;
BEGIN
    INSERT INTO md_change_request (entity_type, entity_id, change_type, changes, requested_by)
    VALUES (p_entity_type, p_entity_id, p_change_type, p_changes, p_requested_by)
    RETURNING id INTO v_request_id;
    
    -- Notify approvers
    -- Implementation depends on notification system
    
    RETURN v_request_id;
END;
$$ LANGUAGE plpgsql;
```

---

## 4. Product Master Data

### 4.1 Product Data Model

```sql
-- Extended product master with e-commerce fields
CREATE TABLE IF NOT EXISTS md_product_master (
    id SERIAL PRIMARY KEY,
    product_id INTEGER UNIQUE REFERENCES product_template(id) ON DELETE CASCADE,
    
    -- E-commerce specific fields
    ecommerce_name VARCHAR(500),
    ecommerce_description TEXT,
    short_description VARCHAR(500),
    
    -- SEO fields
    meta_title VARCHAR(70),
    meta_description VARCHAR(160),
    meta_keywords VARCHAR(500),
    url_key VARCHAR(255) UNIQUE,
    
    -- Display fields
    is_featured BOOLEAN DEFAULT FALSE,
    display_order INTEGER DEFAULT 0,
    badge_text VARCHAR(50),
    badge_color VARCHAR(20),
    
    -- Inventory fields
    safety_stock INTEGER DEFAULT 10,
    reorder_point INTEGER DEFAULT 20,
    max_stock INTEGER,
    
    -- Shipping fields
    weight DECIMAL(10,3),
    length DECIMAL(10,3),
    width DECIMAL(10,3),
    height DECIMAL(10,3),
    
    -- Channel specific
    is_published_d2c BOOLEAN DEFAULT FALSE,
    is_published_marketplace BOOLEAN DEFAULT FALSE,
    
    -- Audit
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by INTEGER REFERENCES res_users(id),
    updated_by INTEGER REFERENCES res_users(id)
);

-- Trigger to update timestamp
CREATE OR REPLACE FUNCTION md_update_product_timestamp()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_md_product_master_update
    BEFORE UPDATE ON md_product_master
    FOR EACH ROW
    EXECUTE FUNCTION md_update_product_timestamp();
```

### 4.2 Product Attributes

```sql
-- Product attribute management
CREATE TABLE IF NOT EXISTS md_product_attribute_value (
    id SERIAL PRIMARY KEY,
    product_id INTEGER REFERENCES product_template(id) ON DELETE CASCADE,
    attribute_name VARCHAR(100) NOT NULL,
    attribute_value TEXT NOT NULL,
    value_type VARCHAR(20) DEFAULT 'string', -- string, number, boolean, date
    display_order INTEGER DEFAULT 0,
    is_filterable BOOLEAN DEFAULT FALSE,
    is_visible BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Common product attributes for Smart Distribution
INSERT INTO md_product_attribute_value (product_id, attribute_name, attribute_value, value_type, is_filterable) 
SELECT 
    pt.id,
    'Brand',
    CASE 
        WHEN pt.name ILIKE '%nannys%' THEN 'Nannys'
        WHEN pt.name ILIKE '%smart%' THEN 'Smart'
        WHEN pt.name ILIKE '%erman%' THEN 'Ermani'
        ELSE 'Generic'
    END,
    'string',
    TRUE
FROM product_template pt
WHERE pt.id NOT IN (SELECT product_id FROM md_product_attribute_value WHERE attribute_name = 'Brand');
```

### 4.3 Product Category Hierarchy

```sql
-- Category management with breadcrumb
CREATE OR REPLACE VIEW md_category_hierarchy AS
WITH RECURSIVE category_tree AS (
    -- Base case: top-level categories
    SELECT 
        id,
        name,
        parent_id,
        name AS path,
        0 AS level,
        ARRAY[id] AS path_ids
    FROM product_category
    WHERE parent_id IS NULL
    
    UNION ALL
    
    -- Recursive case: subcategories
    SELECT 
        c.id,
        c.name,
        c.parent_id,
        ct.path || ' > ' || c.name,
        ct.level + 1,
        ct.path_ids || c.id
    FROM product_category c
    JOIN category_tree ct ON c.parent_id = ct.id
)
SELECT 
    id,
    name,
    parent_id,
    path AS complete_name,
    level,
    path_ids
FROM category_tree
ORDER BY path;

-- Function to get category breadcrumb
CREATE OR REPLACE FUNCTION md_get_category_breadcrumb(p_category_id INTEGER)
RETURNS TEXT AS $$
DECLARE
    v_breadcrumb TEXT;
BEGIN
    SELECT path INTO v_breadcrumb
    FROM md_category_hierarchy
    WHERE id = p_category_id;
    
    RETURN v_breadcrumb;
END;
$$ LANGUAGE plpgsql;
```

---

## 5. Customer Master Data

### 5.1 Customer Data Model

```sql
-- Enhanced customer profile
CREATE TABLE IF NOT EXISTS md_customer_master (
    id SERIAL PRIMARY KEY,
    partner_id INTEGER UNIQUE REFERENCES res_partner(id) ON DELETE CASCADE,
    
    -- Classification
    customer_type VARCHAR(50) DEFAULT 'retail', -- retail, wholesale, corporate
    customer_segment VARCHAR(50), -- new, active, vip, at_risk, dormant
    lifetime_value_tier VARCHAR(20), -- bronze, silver, gold, platinum
    
    -- Verification status
    phone_verified BOOLEAN DEFAULT FALSE,
    email_verified BOOLEAN DEFAULT FALSE,
    identity_verified BOOLEAN DEFAULT FALSE,
    verification_date TIMESTAMP WITH TIME ZONE,
    
    -- Preferences
    preferred_language VARCHAR(10) DEFAULT 'en',
    preferred_contact_method VARCHAR(20) DEFAULT 'sms',
    preferred_delivery_time VARCHAR(20), -- morning, afternoon, evening
    
    -- Consent
    marketing_consent BOOLEAN DEFAULT FALSE,
    marketing_consent_date TIMESTAMP WITH TIME ZONE,
    sms_consent BOOLEAN DEFAULT FALSE,
    email_consent BOOLEAN DEFAULT TRUE,
    data_processing_consent BOOLEAN DEFAULT FALSE,
    
    -- Risk flags
    fraud_score INTEGER DEFAULT 0,
    is_blacklisted BOOLEAN DEFAULT FALSE,
    blacklist_reason TEXT,
    
    -- Audit
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    first_order_date DATE,
    last_order_date DATE
);

-- Customer merge log
CREATE TABLE md_customer_merge_log (
    id SERIAL PRIMARY KEY,
    source_customer_id INTEGER NOT NULL,
    target_customer_id INTEGER NOT NULL,
    merge_date TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    merged_by INTEGER REFERENCES res_users(id),
    merge_reason TEXT,
    orders_transferred INTEGER,
    data_snapshot JSONB
);
```

### 5.2 Customer Deduplication

```sql
-- Function to find duplicate customers
CREATE OR REPLACE FUNCTION md_find_duplicate_customers(
    p_match_threshold INTEGER DEFAULT 90
)
RETURNS TABLE (
    customer_1_id INTEGER,
    customer_1_name VARCHAR,
    customer_1_phone VARCHAR,
    customer_2_id INTEGER,
    customer_2_name VARCHAR,
    customer_2_phone VARCHAR,
    match_type VARCHAR,
    match_score INTEGER
) AS $$
BEGIN
    RETURN QUERY
    WITH customer_pairs AS (
        SELECT 
            rp1.id AS c1_id,
            rp1.name AS c1_name,
            rp1.phone AS c1_phone,
            rp2.id AS c2_id,
            rp2.name AS c2_name,
            rp2.phone AS c2_phone,
            CASE 
                WHEN rp1.phone IS NOT NULL AND rp1.phone = rp2.phone THEN 'phone_exact'
                WHEN similarity(lower(rp1.name), lower(rp2.name)) > 0.8 THEN 'name_similar'
                ELSE NULL
            END AS match_type,
            CASE 
                WHEN rp1.phone IS NOT NULL AND rp1.phone = rp2.phone THEN 100
                ELSE (similarity(lower(rp1.name), lower(rp2.name)) * 100)::INTEGER
            END AS match_score
        FROM res_partner rp1
        JOIN res_partner rp2 ON rp1.id < rp2.id
        WHERE rp1.customer_rank > 0
        AND rp2.customer_rank > 0
        AND rp1.active = TRUE
        AND rp2.active = TRUE
    )
    SELECT 
        c1_id,
        c1_name,
        c1_phone,
        c2_id,
        c2_name,
        c2_phone,
        match_type,
        match_score
    FROM customer_pairs
    WHERE match_type IS NOT NULL
    AND match_score >= p_match_threshold
    ORDER BY match_score DESC;
END;
$$ LANGUAGE plpgsql;

-- Function to merge customers
CREATE OR REPLACE FUNCTION md_merge_customers(
    p_source_id INTEGER,
    p_target_id INTEGER,
    p_merged_by INTEGER,
    p_reason TEXT
)
RETURNS BOOLEAN AS $$
DECLARE
    v_orders_transferred INTEGER;
BEGIN
    -- Update orders to point to target customer
    UPDATE sale_order 
    SET partner_id = p_target_id 
    WHERE partner_id = p_source_id;
    
    GET DIAGNOSTICS v_orders_transferred = ROW_COUNT;
    
    -- Log the merge
    INSERT INTO md_customer_merge_log (
        source_customer_id, 
        target_customer_id, 
        merged_by, 
        merge_reason, 
        orders_transferred,
        data_snapshot
    ) VALUES (
        p_source_id, 
        p_target_id, 
        p_merged_by, 
        p_reason, 
        v_orders_transferred,
        (SELECT to_jsonb(rp.*) FROM res_partner rp WHERE rp.id = p_source_id)
    );
    
    -- Deactivate source customer
    UPDATE res_partner 
    SET active = FALSE, 
        comment = COALESCE(comment || '; ', '') || 'Merged into customer ID: ' || p_target_id
    WHERE id = p_source_id;
    
    RETURN TRUE;
EXCEPTION WHEN OTHERS THEN
    RETURN FALSE;
END;
$$ LANGUAGE plpgsql;
```

---

## 6. Supplier Master Data

### 6.1 Supplier Data Model

```sql
-- Extended supplier information
CREATE TABLE IF NOT EXISTS md_supplier_master (
    id SERIAL PRIMARY KEY,
    partner_id INTEGER UNIQUE REFERENCES res_partner(id) ON DELETE CASCADE,
    
    -- Supplier classification
    supplier_type VARCHAR(50), -- manufacturer, distributor, importer
    supplier_tier VARCHAR(20), -- tier1, tier2, tier3
    risk_rating VARCHAR(20), -- low, medium, high
    
    -- Commercial terms
    payment_terms VARCHAR(100),
    credit_limit DECIMAL(15,2),
    credit_days INTEGER,
    currency VARCHAR(3) DEFAULT 'BDT',
    
    -- Performance metrics
    on_time_delivery_rate DECIMAL(5,2),
    quality_rating DECIMAL(3,2),
    lead_time_days INTEGER,
    
    -- Contact information
    account_manager_name VARCHAR(100),
    account_manager_phone VARCHAR(20),
    account_manager_email VARCHAR(100),
    
    -- Status
    is_approved BOOLEAN DEFAULT FALSE,
    approval_date DATE,
    is_active BOOLEAN DEFAULT TRUE,
    
    -- Audit
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Supplier product mapping
CREATE TABLE md_supplier_product (
    id SERIAL PRIMARY KEY,
    supplier_id INTEGER REFERENCES md_supplier_master(id),
    product_id INTEGER REFERENCES product_template(id),
    supplier_sku VARCHAR(100),
    supplier_product_name VARCHAR(255),
    supplier_price DECIMAL(15,2),
    minimum_order_qty DECIMAL(10,2) DEFAULT 1,
    lead_time_days INTEGER,
    is_preferred BOOLEAN DEFAULT FALSE,
    UNIQUE(supplier_id, product_id)
);
```

---

## 7. Price Management

### 7.1 Price List Management

```sql
-- Price list structure
CREATE TABLE IF NOT EXISTS md_price_list (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(20) UNIQUE NOT NULL,
    price_list_type VARCHAR(50), -- standard, promotional, clearance, b2b
    currency VARCHAR(3) DEFAULT 'BDT',
    is_active BOOLEAN DEFAULT TRUE,
    valid_from DATE,
    valid_to DATE,
    priority INTEGER DEFAULT 0,
    channel_ids INTEGER[], -- NULL = all channels
    customer_segment VARCHAR(50), -- NULL = all segments
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Price list items
CREATE TABLE md_price_list_item (
    id SERIAL PRIMARY KEY,
    price_list_id INTEGER REFERENCES md_price_list(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES product_template(id),
    min_quantity DECIMAL(10,2) DEFAULT 1,
    base_price DECIMAL(15,2) NOT NULL,
    discount_percent DECIMAL(5,2) DEFAULT 0,
    discount_amount DECIMAL(15,2) DEFAULT 0,
    final_price DECIMAL(15,2) NOT NULL,
    cost_price DECIMAL(15,2),
    margin_percent DECIMAL(5,2),
    is_active BOOLEAN DEFAULT TRUE,
    UNIQUE(price_list_id, product_id, min_quantity)
);

-- Channel-specific pricing
CREATE TABLE md_channel_price (
    id SERIAL PRIMARY KEY,
    product_id INTEGER REFERENCES product_template(id),
    channel_id INTEGER REFERENCES ecommerce_channel(id),
    base_price DECIMAL(15,2) NOT NULL,
    markup_percent DECIMAL(5,2) DEFAULT 0,
    markup_amount DECIMAL(15,2) DEFAULT 0,
    final_price DECIMAL(15,2) NOT NULL,
    min_advertised_price DECIMAL(15,2),
    is_sync_enabled BOOLEAN DEFAULT TRUE,
    last_sync_at TIMESTAMP WITH TIME ZONE,
    UNIQUE(product_id, channel_id)
);

-- Insert default price lists
INSERT INTO md_price_list (name, code, price_list_type, priority) VALUES
('Standard Retail', 'STANDARD', 'standard', 100),
('VIP Customers', 'VIP', 'standard', 200),
('Wholesale', 'B2B', 'b2b', 150),
('Promotional', 'PROMO', 'promotional', 250);
```

### 7.2 Dynamic Price Calculation

```sql
-- Function to calculate product price
CREATE OR REPLACE FUNCTION md_calculate_product_price(
    p_product_id INTEGER,
    p_channel_id INTEGER DEFAULT NULL,
    p_customer_id INTEGER DEFAULT NULL,
    p_quantity DECIMAL DEFAULT 1
)
RETURNS TABLE (
    base_price DECIMAL(15,2),
    discount_amount DECIMAL(15,2),
    final_price DECIMAL(15,2),
    price_list_used VARCHAR(100)
) AS $$
DECLARE
    v_customer_segment VARCHAR(50);
    v_price_list_id INTEGER;
    v_channel_markup DECIMAL(5,2);
BEGIN
    -- Get customer segment
    IF p_customer_id IS NOT NULL THEN
        SELECT customer_segment INTO v_customer_segment
        FROM md_customer_master
        WHERE partner_id = p_customer_id;
    END IF;
    
    -- Find applicable price list
    SELECT id INTO v_price_list_id
    FROM md_price_list
    WHERE is_active = TRUE
    AND (valid_from IS NULL OR valid_from <= CURRENT_DATE)
    AND (valid_to IS NULL OR valid_to >= CURRENT_DATE)
    AND (channel_ids IS NULL OR p_channel_id = ANY(channel_ids))
    AND (customer_segment IS NULL OR customer_segment = v_customer_segment)
    ORDER BY priority DESC
    LIMIT 1;
    
    -- Get price from price list
    RETURN QUERY
    SELECT 
        pli.base_price,
        COALESCE(pli.discount_amount, pli.base_price * pli.discount_percent / 100, 0),
        pli.final_price,
        pl.name
    FROM md_price_list_item pli
    JOIN md_price_list pl ON pli.price_list_id = pl.id
    WHERE pli.price_list_id = v_price_list_id
    AND pli.product_id = p_product_id
    AND pli.min_quantity <= p_quantity
    AND pli.is_active = TRUE
    ORDER BY pli.min_quantity DESC
    LIMIT 1;
    
    -- If no price list found, use product's list price
    IF NOT FOUND THEN
        RETURN QUERY
        SELECT 
            pt.list_price,
            0::DECIMAL(15,2),
            pt.list_price,
            'Product Standard'::VARCHAR(100)
        FROM product_template pt
        WHERE pt.id = p_product_id;
    END IF;
END;
$$ LANGUAGE plpgsql;
```

---

## 8. Data Quality Management

### 8.1 Data Quality Dashboard

```sql
-- Data quality metrics view
CREATE OR REPLACE VIEW md_data_quality_dashboard AS
WITH product_quality AS (
    SELECT 
        'product' as entity_type,
        COUNT(*) as total_records,
        COUNT(*) FILTER (WHERE default_code IS NULL) as missing_sku,
        COUNT(*) FILTER (WHERE name IS NULL OR name = '') as missing_name,
        COUNT(*) FILTER (WHERE list_price IS NULL OR list_price <= 0) as invalid_price,
        COUNT(*) FILTER (WHERE categ_id IS NULL) as missing_category
    FROM product_template
    WHERE active = TRUE
),
customer_quality AS (
    SELECT 
        'customer' as entity_type,
        COUNT(*) as total_records,
        COUNT(*) FILTER (WHERE phone IS NULL) as missing_phone,
        COUNT(*) FILTER (WHERE email IS NULL) as missing_email,
        COUNT(*) FILTER (WHERE street IS NULL) as missing_address,
        0 as extra_column
    FROM res_partner
    WHERE customer_rank > 0 AND active = TRUE
)
SELECT 
    entity_type,
    total_records,
    missing_sku + missing_name + invalid_price + missing_category + missing_phone + missing_email + missing_address as total_issues,
    ROUND((total_records - (missing_sku + missing_name + invalid_price + missing_category + missing_phone + missing_email + missing_address))::numeric / total_records * 100, 2) as quality_score
FROM (
    SELECT * FROM product_quality
    UNION ALL
    SELECT entity_type, total_records, missing_phone, missing_email, missing_address, 0, 0, 0 FROM customer_quality
) combined;

-- Query the dashboard
SELECT * FROM md_data_quality_dashboard;
```

### 8.2 Data Quality Monitoring

```sql
-- Create data quality monitoring table
CREATE TABLE md_data_quality_monitor (
    id SERIAL PRIMARY KEY,
    check_date DATE DEFAULT CURRENT_DATE,
    entity_type VARCHAR(50),
    check_name VARCHAR(100),
    total_records INTEGER,
    issue_count INTEGER,
    issue_percentage DECIMAL(5,2),
    details JSONB
);

-- Function to run daily data quality checks
CREATE OR REPLACE FUNCTION md_run_data_quality_checks()
RETURNS void AS $$
BEGIN
    -- Product checks
    INSERT INTO md_data_quality_monitor (entity_type, check_name, total_records, issue_count, issue_percentage, details)
    SELECT 
        'product',
        'missing_sku',
        COUNT(*),
        COUNT(*) FILTER (WHERE default_code IS NULL),
        ROUND(COUNT(*) FILTER (WHERE default_code IS NULL)::numeric / COUNT(*) * 100, 2),
        jsonb_build_object('sample_ids', (
            SELECT jsonb_agg(id) 
            FROM product_template 
            WHERE default_code IS NULL 
            LIMIT 10
        ))
    FROM product_template
    WHERE active = TRUE;
    
    -- Customer checks
    INSERT INTO md_data_quality_monitor (entity_type, check_name, total_records, issue_count, issue_percentage)
    SELECT 
        'customer',
        'invalid_phone',
        COUNT(*),
        COUNT(*) FILTER (WHERE phone IS NOT NULL AND phone !~ '^\+88[0-9]{11}$'),
        ROUND(COUNT(*) FILTER (WHERE phone IS NOT NULL AND phone !~ '^\+88[0-9]{11}$')::numeric / COUNT(*) * 100, 2)
    FROM res_partner
    WHERE customer_rank > 0 AND active = TRUE;
END;
$$ LANGUAGE plpgsql;

-- Schedule daily checks
SELECT cron.schedule('data-quality-checks', '0 3 * * *', 'SELECT md_run_data_quality_checks()');
```

---

## 9. Master Data Synchronization

### 9.1 Channel Synchronization

```sql
-- Product sync queue
CREATE TABLE md_product_sync_queue (
    id SERIAL PRIMARY KEY,
    product_id INTEGER REFERENCES product_template(id),
    channel_id INTEGER REFERENCES ecommerce_channel(id),
    sync_type VARCHAR(20), -- full, price, stock
    status VARCHAR(20) DEFAULT 'pending',
    retry_count INTEGER DEFAULT 0,
    error_message TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    processed_at TIMESTAMP WITH TIME ZONE,
    UNIQUE(product_id, channel_id, sync_type, status)
);

-- Trigger to queue product changes
CREATE OR REPLACE FUNCTION md_queue_product_sync()
RETURNS TRIGGER AS $$
BEGIN
    -- Queue for all active channels
    INSERT INTO md_product_sync_queue (product_id, channel_id, sync_type)
    SELECT 
        NEW.id,
        c.id,
        CASE 
            WHEN TG_OP = 'INSERT' THEN 'full'
            WHEN OLD.list_price IS DISTINCT FROM NEW.list_price THEN 'price'
            ELSE 'full'
        END
    FROM ecommerce_channel c
    WHERE c.is_active = TRUE
    AND c.sync_enabled = TRUE
    ON CONFLICT (product_id, channel_id, sync_type, status) DO NOTHING;
    
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_product_sync
    AFTER INSERT OR UPDATE ON product_template
    FOR EACH ROW
    EXECUTE FUNCTION md_queue_product_sync();
```

### 9.2 Sync Monitoring

```sql
-- Sync status view
CREATE OR REPLACE VIEW md_sync_status AS
SELECT 
    c.name as channel_name,
    COUNT(*) FILTER (WHERE q.status = 'pending') as pending_count,
    COUNT(*) FILTER (WHERE q.status = 'processing') as processing_count,
    COUNT(*) FILTER (WHERE q.status = 'failed') as failed_count,
    COUNT(*) FILTER (WHERE q.status = 'completed') as completed_count,
    MAX(q.processed_at) FILTER (WHERE q.status = 'completed') as last_sync
FROM ecommerce_channel c
LEFT JOIN md_product_sync_queue q ON c.id = q.channel_id
WHERE c.is_active = TRUE
GROUP BY c.id, c.name;

-- Query sync status
SELECT * FROM md_sync_status;
```

---

**Document End**
