# Database Design Document (DDD)

**Document ID:** SD-016  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Executive Summary

This Database Design Document (DDD) provides comprehensive specifications for the database architecture of the Smart Distribution E-Commerce platform. It covers the data model design, entity relationships, normalization strategies, and storage optimization for PostgreSQL 15.

## 2. Database Architecture

### 2.1 Database Cluster Design

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           DATABASE ARCHITECTURE                                             │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────────┐
                              │  APPLICATION LAYER  │
                              │  (Next.js + Odoo)   │
                              └──────────┬──────────┘
                                         │
                              ┌──────────┴──────────┐
                              │   PgBouncer         │
                              │   (Connection Pool) │
                              └──────────┬──────────┘
                                         │
           ┌─────────────────────────────┼─────────────────────────────┐
           │                             │                             │
           ▼                             ▼                             ▼
┌─────────────────────┐       ┌─────────────────────┐       ┌─────────────────────┐
│  POSTGRESQL PRIMARY │       │  POSTGRESQL REPLICA │       │  POSTGRESQL REPLICA │
│  (Read/Write)       │◄─────►│  (Read Only)        │       │  (Read Only)        │
│                     │  Sync │                     │       │  (Reporting)        │
│  ┌───────────────┐  │       │  ┌───────────────┐  │       │  ┌───────────────┐  │
│  │ Main Database │  │       │  │ Main Database │  │       │  │ Main Database │  │
│  │ - Products    │  │       │  │ - Products    │  │       │  │ - Products    │  │
│  │ - Orders      │  │       │  │ - Orders      │  │       │  │ - Orders      │  │
│  │ - Customers   │  │       │  │ - Customers   │  │       │  │ - Customers   │  │
│  │ - Inventory   │  │       │  │ - Inventory   │  │       │  │ - Inventory   │  │
│  └───────────────┘  │       │  └───────────────┘  │       │  └───────────────┘  │
│                     │       │                     │       │                     │
│  ┌───────────────┐  │       │  ┌───────────────┐  │       │  ┌───────────────┐  │
│  │ Cache (Redis) │  │       │  │ Cache (Redis) │  │       │  │ Cache (Redis) │  │
│  └───────────────┘  │       │  └───────────────┘  │       │  └───────────────┘  │
└─────────────────────┘       └─────────────────────┘       └─────────────────────┘
```

### 2.2 Database Configuration

```ini
# postgresql.conf - Key Settings

# Connection Settings
max_connections = 200
shared_buffers = 4GB
effective_cache_size = 12GB
work_mem = 20MB
maintenance_work_mem = 512MB

# Write-Ahead Logging
wal_level = replica
max_wal_size = 2GB
min_wal_size = 512MB
wal_keep_size = 1GB

# Replication
max_wal_senders = 5
max_replication_slots = 5
hot_standby = on
hot_standby_feedback = on

# Query Planning
random_page_cost = 1.1
effective_io_concurrency = 200

# Logging
log_destination = 'stderr,csvlog'
logging_collector = on
log_directory = 'log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_rotation_age = 1d
log_rotation_size = 100MB
log_min_duration_statement = 1000
log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '
log_checkpoints = on
log_connections = on
log_disconnections = on
log_lock_waits = on
```

## 3. Schema Design

### 3.1 Schema Organization

```sql
-- Schema creation for multi-tenant support and organization
CREATE SCHEMA IF NOT EXISTS ecommerce;
CREATE SCHEMA IF NOT EXISTS inventory;
CREATE SCHEMA IF NOT EXISTS sales;
CREATE SCHEMA IF NOT EXISTS payments;
CREATE SCHEMA IF NOT EXISTS logistics;
CREATE SCHEMA IF NOT EXISTS customers;
CREATE SCHEMA IF NOT EXISTS audit;
```

### 3.2 Table Categories

| Schema | Tables | Description |
|--------|--------|-------------|
| ecommerce | products, categories, product_images, product_attributes | Product catalog |
| inventory | stock_moves, stock_quant, warehouses, locations | Inventory management |
| sales | orders, order_lines, carts, cart_items | Sales transactions |
| payments | payments, refunds, payment_methods | Payment processing |
| logistics | shipments, tracking_events, couriers | Delivery management |
| customers | customers, addresses, customer_groups | Customer data |
| audit | audit_logs, change_history | Audit trail |

## 4. Core Table Specifications

### 4.1 Products Table

```sql
CREATE TABLE ecommerce.products (
    id BIGSERIAL PRIMARY KEY,
    sku VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    description TEXT,
    short_description VARCHAR(500),
    category_id BIGINT REFERENCES ecommerce.categories(id),
    brand VARCHAR(100),
    base_price DECIMAL(15, 2) NOT NULL,
    sale_price DECIMAL(15, 2),
    cost_price DECIMAL(15, 2),
    tax_class VARCHAR(50) DEFAULT 'standard',
    weight DECIMAL(10, 3),
    is_published BOOLEAN DEFAULT false,
    is_featured BOOLEAN DEFAULT false,
    manage_stock BOOLEAN DEFAULT true,
    stock_quantity INTEGER DEFAULT 0,
    low_stock_threshold INTEGER DEFAULT 10,
    seo_title VARCHAR(70),
    seo_description VARCHAR(160),
    seo_keywords VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    deleted_at TIMESTAMP WITH TIME ZONE,
    
    CONSTRAINT positive_price CHECK (base_price >= 0),
    CONSTRAINT positive_stock CHECK (stock_quantity >= 0)
);

-- Indexes
CREATE INDEX idx_products_category ON ecommerce.products(category_id);
CREATE INDEX idx_products_published ON ecommerce.products(is_published) WHERE is_published = true;
CREATE INDEX idx_products_featured ON ecommerce.products(is_featured) WHERE is_featured = true;
CREATE INDEX idx_products_slug ON ecommerce.products(slug);
CREATE INDEX idx_products_price ON ecommerce.products(base_price);
CREATE INDEX idx_products_created ON ecommerce.products(created_at);
```

### 4.2 Orders Table

```sql
CREATE TABLE sales.orders (
    id BIGSERIAL PRIMARY KEY,
    order_number VARCHAR(50) UNIQUE NOT NULL,
    customer_id BIGINT REFERENCES customers.customers(id),
    customer_email VARCHAR(255) NOT NULL,
    customer_phone VARCHAR(20),
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    payment_status VARCHAR(50) NOT NULL DEFAULT 'pending',
    fulfillment_status VARCHAR(50) DEFAULT 'unfulfilled',
    
    -- Financial
    currency CHAR(3) DEFAULT 'BDT',
    subtotal DECIMAL(15, 2) NOT NULL DEFAULT 0,
    discount_total DECIMAL(15, 2) DEFAULT 0,
    shipping_cost DECIMAL(15, 2) DEFAULT 0,
    tax_total DECIMAL(15, 2) DEFAULT 0,
    grand_total DECIMAL(15, 2) NOT NULL DEFAULT 0,
    
    -- Payment
    payment_method VARCHAR(50),
    payment_transaction_id VARCHAR(255),
    paid_at TIMESTAMP WITH TIME ZONE,
    
    -- Shipping
    shipping_address JSONB NOT NULL,
    billing_address JSONB,
    shipping_method VARCHAR(100),
    tracking_number VARCHAR(100),
    
    -- Metadata
    source VARCHAR(50) DEFAULT 'website',
    notes TEXT,
    internal_notes TEXT,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    confirmed_at TIMESTAMP WITH TIME ZONE,
    shipped_at TIMESTAMP WITH TIME ZONE,
    delivered_at TIMESTAMP WITH TIME ZONE,
    cancelled_at TIMESTAMP WITH TIME ZONE,
    
    CONSTRAINT valid_status CHECK (status IN (
        'pending', 'confirmed', 'processing', 'packed', 
        'shipped', 'delivered', 'cancelled', 'refunded'
    ))
);

-- Indexes
CREATE INDEX idx_orders_customer ON sales.orders(customer_id);
CREATE INDEX idx_orders_status ON sales.orders(status);
CREATE INDEX idx_orders_payment_status ON sales.orders(payment_status);
CREATE INDEX idx_orders_created ON sales.orders(created_at);
CREATE INDEX idx_orders_number ON sales.orders(order_number);
```

### 4.3 Order Lines Table

```sql
CREATE TABLE sales.order_lines (
    id BIGSERIAL PRIMARY KEY,
    order_id BIGINT NOT NULL REFERENCES sales.orders(id) ON DELETE CASCADE,
    product_id BIGINT REFERENCES ecommerce.products(id),
    
    -- Product snapshot (denormalized for historical accuracy)
    product_name VARCHAR(255) NOT NULL,
    product_sku VARCHAR(100) NOT NULL,
    product_image VARCHAR(500),
    
    -- Pricing
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(15, 2) NOT NULL,
    original_price DECIMAL(15, 2),
    discount_amount DECIMAL(15, 2) DEFAULT 0,
    tax_amount DECIMAL(15, 2) DEFAULT 0,
    line_total DECIMAL(15, 2) NOT NULL,
    
    -- Attributes
    attributes JSONB,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_order_lines_order ON sales.order_lines(order_id);
CREATE INDEX idx_order_lines_product ON sales.order_lines(product_id);
```

### 4.4 Customers Table

```sql
CREATE TABLE customers.customers (
    id BIGSERIAL PRIMARY KEY,
    
    -- Auth
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255),
    
    -- Profile
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    phone VARCHAR(20),
    
    -- Preferences
    marketing_consent BOOLEAN DEFAULT false,
    email_verified BOOLEAN DEFAULT false,
    phone_verified BOOLEAN DEFAULT false,
    
    -- Segmentation
    customer_group VARCHAR(50) DEFAULT 'retail',
    lifetime_value DECIMAL(15, 2) DEFAULT 0,
    order_count INTEGER DEFAULT 0,
    
    -- Security
    failed_login_attempts INTEGER DEFAULT 0,
    locked_until TIMESTAMP WITH TIME ZONE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_login_at TIMESTAMP WITH TIME ZONE
);

-- Indexes
CREATE INDEX idx_customers_email ON customers.customers(email);
CREATE INDEX idx_customers_phone ON customers.customers(phone);
CREATE INDEX idx_customers_group ON customers.customers(customer_group);
```

### 4.5 Inventory Tables

```sql
-- Stock Quantity (Current stock levels)
CREATE TABLE inventory.stock_quant (
    id BIGSERIAL PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id),
    warehouse_id BIGINT NOT NULL REFERENCES inventory.warehouses(id),
    location_id BIGINT REFERENCES inventory.locations(id),
    quantity INTEGER NOT NULL DEFAULT 0,
    reserved_quantity INTEGER NOT NULL DEFAULT 0,
    available_quantity INTEGER GENERATED ALWAYS AS (quantity - reserved_quantity) STORED,
    lot_number VARCHAR(100),
    expiry_date DATE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    UNIQUE(product_id, warehouse_id, location_id, lot_number)
);

-- Stock Moves (Inventory transactions)
CREATE TABLE inventory.stock_moves (
    id BIGSERIAL PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id),
    warehouse_id BIGINT NOT NULL REFERENCES inventory.warehouses(id),
    
    reference_type VARCHAR(50), -- 'sale', 'purchase', 'adjustment', 'transfer'
    reference_id BIGINT,
    
    quantity INTEGER NOT NULL,
    move_type VARCHAR(20) NOT NULL CHECK (move_type IN ('in', 'out')),
    
    source_location_id BIGINT REFERENCES inventory.locations(id),
    dest_location_id BIGINT REFERENCES inventory.locations(id),
    
    lot_number VARCHAR(100),
    notes TEXT,
    
    created_by BIGINT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_stock_quant_product ON inventory.stock_quant(product_id);
CREATE INDEX idx_stock_quant_warehouse ON inventory.stock_quant(warehouse_id);
CREATE INDEX idx_stock_moves_product ON inventory.stock_moves(product_id);
CREATE INDEX idx_stock_moves_reference ON inventory.stock_moves(reference_type, reference_id);
```

## 5. Partitioning Strategy

### 5.1 Partitioned Tables

```sql
-- Partition orders table by year for performance
CREATE TABLE sales.orders_2026 PARTITION OF sales.orders
    FOR VALUES FROM ('2026-01-01') TO ('2027-01-01');

CREATE TABLE sales.orders_2027 PARTITION OF sales.orders
    FOR VALUES FROM ('2027-01-01') TO ('2028-01-01');

-- Partition stock_moves by month
CREATE TABLE inventory.stock_moves_y2026m01 PARTITION OF inventory.stock_moves
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
```

## 6. Data Retention and Archival

| Data Type | Retention Period | Archival Strategy |
|-----------|------------------|-------------------|
| Orders | 7 years | Partition + Archive |
| Cart Data | 30 days | Auto-delete |
| Audit Logs | 2 years | Compress & Archive |
| Session Data | 24 hours | Auto-delete |
| Failed Payment Logs | 90 days | Archive |

## 7. Backup Strategy

| Backup Type | Frequency | Retention | Method |
|-------------|-----------|-----------|--------|
| Full | Daily | 30 days | pg_dump |
| Incremental | Hourly | 7 days | WAL archiving |
| Point-in-time | Continuous | 7 days | WAL archiving |

## 8. Appendix

### 8.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Database Design Document*
