# Database Schema Specification

**Document ID:** SD-021  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Schema Creation Scripts

### 1.1 Initialize Database

```sql
-- Create database
CREATE DATABASE smart_distribution_ecommerce
    WITH 
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.UTF-8'
    LC_CTYPE = 'en_US.UTF-8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";
CREATE EXTENSION IF NOT EXISTS "btree_gin";
```

### 1.2 Create Schemas

```sql
-- Create application schemas
CREATE SCHEMA IF NOT EXISTS ecommerce;
CREATE SCHEMA IF NOT EXISTS sales;
CREATE SCHEMA IF NOT EXISTS customers;
CREATE SCHEMA IF NOT EXISTS inventory;
CREATE SCHEMA IF NOT EXISTS logistics;
CREATE SCHEMA IF NOT EXISTS payments;
CREATE SCHEMA IF NOT EXISTS audit;

-- Set permissions
GRANT USAGE ON SCHEMA ecommerce TO app_user;
GRANT USAGE ON SCHEMA sales TO app_user;
GRANT USAGE ON SCHEMA customers TO app_user;
GRANT USAGE ON SCHEMA inventory TO app_user;
GRANT USAGE ON SCHEMA logistics TO app_user;
GRANT USAGE ON SCHEMA payments TO app_user;
```

## 2. Table Creation Scripts

### 2.1 Customer Tables

```sql
-- customers.customer_groups
CREATE TABLE customers.customer_groups (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    code VARCHAR(50) NOT NULL UNIQUE,
    discount_percent DECIMAL(5,2) DEFAULT 0 CHECK (discount_percent >= 0 AND discount_percent <= 100),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- customers.customers
CREATE TABLE customers.customers (
    id BIGSERIAL PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255),
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    date_of_birth DATE,
    gender VARCHAR(10) CHECK (gender IN ('male', 'female', 'other')),
    marketing_consent BOOLEAN DEFAULT FALSE,
    email_verified_at TIMESTAMP WITH TIME ZONE,
    phone_verified_at TIMESTAMP WITH TIME ZONE,
    customer_group_id BIGINT REFERENCES customers.customer_groups(id),
    is_active BOOLEAN DEFAULT TRUE,
    failed_login_attempts INTEGER DEFAULT 0,
    locked_until TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_customers_email ON customers.customers(email);
CREATE INDEX idx_customers_phone ON customers.customers(phone);
CREATE INDEX idx_customers_group ON customers.customers(customer_group_id);
CREATE INDEX idx_customers_active ON customers.customers(is_active) WHERE is_active = TRUE;

-- Trigger for updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_customers_updated_at
    BEFORE UPDATE ON customers.customers
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 2.2 Product Tables

```sql
-- ecommerce.categories
CREATE TABLE ecommerce.categories (
    id BIGSERIAL PRIMARY KEY,
    parent_id BIGINT REFERENCES ecommerce.categories(id) ON DELETE SET NULL,
    name VARCHAR(200) NOT NULL,
    slug VARCHAR(200) NOT NULL UNIQUE,
    description TEXT,
    image_url VARCHAR(500),
    meta_title VARCHAR(70),
    meta_description VARCHAR(160),
    sort_order INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_categories_parent ON ecommerce.categories(parent_id);
CREATE INDEX idx_categories_slug ON ecommerce.categories(slug);
CREATE INDEX idx_categories_active ON ecommerce.categories(is_active) WHERE is_active = TRUE;

CREATE TRIGGER update_categories_updated_at
    BEFORE UPDATE ON ecommerce.categories
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ecommerce.products
CREATE TABLE ecommerce.products (
    id BIGSERIAL PRIMARY KEY,
    sku VARCHAR(100) NOT NULL UNIQUE,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) NOT NULL UNIQUE,
    description TEXT,
    short_description VARCHAR(500),
    category_id BIGINT REFERENCES ecommerce.categories(id) ON DELETE SET NULL,
    brand VARCHAR(100),
    base_price DECIMAL(15, 2) NOT NULL CHECK (base_price >= 0),
    sale_price DECIMAL(15, 2) CHECK (sale_price IS NULL OR sale_price >= 0),
    cost_price DECIMAL(15, 2) CHECK (cost_price IS NULL OR cost_price >= 0),
    tax_class VARCHAR(50) DEFAULT 'standard',
    weight DECIMAL(10, 3),
    dimensions JSONB,
    is_published BOOLEAN DEFAULT FALSE,
    is_featured BOOLEAN DEFAULT FALSE,
    is_digital BOOLEAN DEFAULT FALSE,
    manage_stock BOOLEAN DEFAULT TRUE,
    stock_quantity INTEGER DEFAULT 0 CHECK (stock_quantity >= 0),
    low_stock_threshold INTEGER DEFAULT 10,
    meta_title VARCHAR(70),
    meta_description VARCHAR(160),
    meta_keywords VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_products_category ON ecommerce.products(category_id);
CREATE INDEX idx_products_published ON ecommerce.products(is_published) WHERE is_published = TRUE;
CREATE INDEX idx_products_featured ON ecommerce.products(is_featured) WHERE is_featured = TRUE;
CREATE INDEX idx_products_slug ON ecommerce.products(slug);
CREATE INDEX idx_products_sku ON ecommerce.products(sku);
CREATE INDEX idx_products_price ON ecommerce.products(base_price);
CREATE INDEX idx_products_created ON ecommerce.products(created_at);
CREATE INDEX idx_products_deleted ON ecommerce.products(deleted_at) WHERE deleted_at IS NULL;

-- Full-text search index
CREATE INDEX idx_products_search ON ecommerce.products 
    USING gin(to_tsvector('english', name || ' ' || COALESCE(description, '')));

CREATE TRIGGER update_products_updated_at
    BEFORE UPDATE ON ecommerce.products
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 2.3 Order Tables

```sql
-- sales.orders
CREATE TABLE sales.orders (
    id BIGSERIAL PRIMARY KEY,
    order_number VARCHAR(50) NOT NULL UNIQUE,
    customer_id BIGINT REFERENCES customers.customers(id),
    customer_email VARCHAR(255) NOT NULL,
    customer_phone VARCHAR(20),
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    payment_status VARCHAR(50) NOT NULL DEFAULT 'pending',
    fulfillment_status VARCHAR(50) DEFAULT 'unfulfilled',
    currency CHAR(3) DEFAULT 'BDT',
    subtotal DECIMAL(15, 2) NOT NULL DEFAULT 0,
    discount_total DECIMAL(15, 2) DEFAULT 0,
    shipping_cost DECIMAL(15, 2) DEFAULT 0,
    tax_total DECIMAL(15, 2) DEFAULT 0,
    grand_total DECIMAL(15, 2) NOT NULL DEFAULT 0,
    coupon_code VARCHAR(50),
    payment_method VARCHAR(50),
    payment_transaction_id VARCHAR(255),
    paid_at TIMESTAMP WITH TIME ZONE,
    shipping_address JSONB NOT NULL,
    billing_address JSONB,
    shipping_method VARCHAR(100),
    source VARCHAR(50) DEFAULT 'website',
    notes TEXT,
    internal_notes TEXT,
    ip_address INET,
    user_agent TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    confirmed_at TIMESTAMP WITH TIME ZONE,
    packed_at TIMESTAMP WITH TIME ZONE,
    shipped_at TIMESTAMP WITH TIME ZONE,
    delivered_at TIMESTAMP WITH TIME ZONE,
    cancelled_at TIMESTAMP WITH TIME ZONE,
    
    CONSTRAINT valid_status CHECK (status IN (
        'pending', 'confirmed', 'processing', 'packed', 
        'shipped', 'delivered', 'cancelled', 'refunded'
    )),
    CONSTRAINT valid_payment_status CHECK (payment_status IN (
        'pending', 'processing', 'completed', 'failed', 'refunded'
    ))
);

CREATE INDEX idx_orders_customer ON sales.orders(customer_id);
CREATE INDEX idx_orders_status ON sales.orders(status);
CREATE INDEX idx_orders_payment_status ON sales.orders(payment_status);
CREATE INDEX idx_orders_created ON sales.orders(created_at);
CREATE INDEX idx_orders_number ON sales.orders(order_number);
CREATE INDEX idx_orders_source ON sales.orders(source);

CREATE TRIGGER update_orders_updated_at
    BEFORE UPDATE ON sales.orders
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 2.4 Payment Tables

```sql
-- payments.payments
CREATE TABLE payments.payments (
    id BIGSERIAL PRIMARY KEY,
    order_id BIGINT NOT NULL REFERENCES sales.orders(id) ON DELETE CASCADE,
    amount DECIMAL(15, 2) NOT NULL CHECK (amount > 0),
    currency CHAR(3) DEFAULT 'BDT',
    method VARCHAR(50) NOT NULL,
    gateway VARCHAR(50) NOT NULL,
    transaction_id VARCHAR(255),
    gateway_response JSONB,
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    paid_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    CONSTRAINT valid_payment_status CHECK (status IN (
        'pending', 'processing', 'completed', 'failed', 'cancelled', 'refunded'
    ))
);

CREATE INDEX idx_payments_order ON payments.payments(order_id);
CREATE INDEX idx_payments_status ON payments.payments(status);
CREATE INDEX idx_payments_transaction ON payments.payments(transaction_id);
CREATE INDEX idx_payments_created ON payments.payments(created_at);

CREATE TRIGGER update_payments_updated_at
    BEFORE UPDATE ON payments.payments
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 2.5 Inventory Tables

```sql
-- inventory.warehouses
CREATE TABLE inventory.warehouses (
    id BIGSERIAL PRIMARY KEY,
    code VARCHAR(50) NOT NULL UNIQUE,
    name VARCHAR(200) NOT NULL,
    address JSONB NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- inventory.stock_quant
CREATE TABLE inventory.stock_quant (
    id BIGSERIAL PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id),
    warehouse_id BIGINT NOT NULL REFERENCES inventory.warehouses(id),
    location_id BIGINT REFERENCES inventory.locations(id),
    quantity INTEGER NOT NULL DEFAULT 0 CHECK (quantity >= 0),
    reserved_quantity INTEGER NOT NULL DEFAULT 0 CHECK (reserved_quantity >= 0),
    available_quantity INTEGER GENERATED ALWAYS AS (quantity - reserved_quantity) STORED,
    lot_number VARCHAR(100),
    expiry_date DATE,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(product_id, warehouse_id, location_id, lot_number)
);

CREATE INDEX idx_stock_quant_product ON inventory.stock_quant(product_id);
CREATE INDEX idx_stock_quant_warehouse ON inventory.stock_quant(warehouse_id);
CREATE INDEX idx_stock_quant_available ON inventory.stock_quant(available_quantity) WHERE available_quantity > 0;
```

## 3. Views

### 3.1 Product Catalog View

```sql
CREATE VIEW ecommerce.v_product_catalog AS
SELECT 
    p.id,
    p.sku,
    p.name,
    p.slug,
    p.short_description,
    p.base_price,
    p.sale_price,
    p.is_published,
    p.is_featured,
    p.stock_quantity,
    p.created_at,
    c.name AS category_name,
    c.slug AS category_slug,
    pi.url AS primary_image
FROM ecommerce.products p
LEFT JOIN ecommerce.categories c ON p.category_id = c.id
LEFT JOIN ecommerce.product_images pi ON p.id = pi.product_id AND pi.is_primary = TRUE
WHERE p.deleted_at IS NULL;
```

### 3.2 Order Summary View

```sql
CREATE VIEW sales.v_order_summary AS
SELECT 
    o.id,
    o.order_number,
    o.customer_email,
    o.status,
    o.payment_status,
    o.grand_total,
    o.currency,
    o.created_at,
    COUNT(ol.id) AS item_count,
    SUM(ol.quantity) AS total_quantity
FROM sales.orders o
LEFT JOIN sales.order_lines ol ON o.id = ol.order_id
GROUP BY o.id, o.order_number, o.customer_email, o.status, o.payment_status, o.grand_total, o.currency, o.created_at;
```

## 4. Functions and Procedures

### 4.1 Reserve Stock Function

```sql
CREATE OR REPLACE FUNCTION inventory.reserve_stock(
    p_product_id BIGINT,
    p_warehouse_id BIGINT,
    p_quantity INTEGER
) RETURNS BOOLEAN AS $$
DECLARE
    v_available INTEGER;
BEGIN
    -- Check available stock
    SELECT available_quantity INTO v_available
    FROM inventory.stock_quant
    WHERE product_id = p_product_id AND warehouse_id = p_warehouse_id
    FOR UPDATE;
    
    IF v_available IS NULL OR v_available < p_quantity THEN
        RETURN FALSE;
    END IF;
    
    -- Reserve stock
    UPDATE inventory.stock_quant
    SET reserved_quantity = reserved_quantity + p_quantity,
        updated_at = NOW()
    WHERE product_id = p_product_id AND warehouse_id = p_warehouse_id;
    
    RETURN TRUE;
END;
$$ LANGUAGE plpgsql;
```

## 5. Appendix

### 5.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Database Schema Specification*
