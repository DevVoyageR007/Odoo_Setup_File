# ERD Physical

**Document ID:** SD-019  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Physical Database Schema

### 1.1 Schema Creation Scripts

```sql
-- Create schemas
CREATE SCHEMA IF NOT EXISTS ecommerce;
CREATE SCHEMA IF NOT EXISTS sales;
CREATE SCHEMA IF NOT EXISTS customers;
CREATE SCHEMA IF NOT EXISTS inventory;
CREATE SCHEMA IF NOT EXISTS logistics;
CREATE SCHEMA IF NOT EXISTS payments;

-- Set search path
SET search_path TO ecommerce, sales, customers, inventory, logistics, payments, public;
```

### 1.2 Customers Schema

```sql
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
    customer_group_id BIGINT,
    is_active BOOLEAN DEFAULT TRUE,
    failed_login_attempts INTEGER DEFAULT 0,
    locked_until TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_customers_email ON customers.customers(email);
CREATE INDEX idx_customers_phone ON customers.customers(phone);
CREATE INDEX idx_customers_created ON customers.customers(created_at);

-- customers.addresses
CREATE TABLE customers.addresses (
    id BIGSERIAL PRIMARY KEY,
    customer_id BIGINT NOT NULL REFERENCES customers.customers(id) ON DELETE CASCADE,
    type VARCHAR(20) NOT NULL CHECK (type IN ('shipping', 'billing')),
    is_default BOOLEAN DEFAULT FALSE,
    label VARCHAR(50),
    name VARCHAR(200) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    address_line1 VARCHAR(255) NOT NULL,
    address_line2 VARCHAR(255),
    city VARCHAR(100) NOT NULL,
    district VARCHAR(100) NOT NULL,
    postal_code VARCHAR(20),
    country VARCHAR(100) DEFAULT 'Bangladesh',
    instructions TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_addresses_customer ON customers.addresses(customer_id);
CREATE INDEX idx_addresses_type ON customers.addresses(type);

-- customers.customer_groups
CREATE TABLE customers.customer_groups (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    code VARCHAR(50) NOT NULL UNIQUE,
    discount_percent DECIMAL(5,2) DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### 1.3 Ecommerce Schema

```sql
-- ecommerce.categories
CREATE TABLE ecommerce.categories (
    id BIGSERIAL PRIMARY KEY,
    parent_id BIGINT REFERENCES ecommerce.categories(id),
    name VARCHAR(200) NOT NULL,
    slug VARCHAR(200) NOT NULL UNIQUE,
    description TEXT,
    image_url VARCHAR(500),
    meta_title VARCHAR(70),
    meta_description VARCHAR(160),
    sort_order INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    path VARCHAR(500) GENERATED ALWAYS AS (
        COALESCE(
            (SELECT path FROM ecommerce.categories c WHERE c.id = parent_id) || '/',
            ''
        ) || slug
    ) STORED,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_categories_parent ON ecommerce.categories(parent_id);
CREATE INDEX idx_categories_slug ON ecommerce.categories(slug);
CREATE INDEX idx_categories_path ON ecommerce.categories(path);

-- ecommerce.products
CREATE TABLE ecommerce.products (
    id BIGSERIAL PRIMARY KEY,
    sku VARCHAR(100) NOT NULL UNIQUE,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) NOT NULL UNIQUE,
    description TEXT,
    short_description VARCHAR(500),
    category_id BIGINT REFERENCES ecommerce.categories(id),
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
CREATE INDEX idx_products_deleted ON ecommerce.products(deleted_at) WHERE deleted_at IS NULL;

-- ecommerce.product_images
CREATE TABLE ecommerce.product_images (
    id BIGSERIAL PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id) ON DELETE CASCADE,
    url VARCHAR(500) NOT NULL,
    alt_text VARCHAR(255),
    sort_order INTEGER DEFAULT 0,
    is_primary BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_product_images_product ON ecommerce.product_images(product_id);

-- ecommerce.attributes
CREATE TABLE ecommerce.attributes (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) NOT NULL UNIQUE,
    type VARCHAR(20) NOT NULL CHECK (type IN ('text', 'number', 'boolean', 'select', 'multiselect')),
    is_required BOOLEAN DEFAULT FALSE,
    is_filterable BOOLEAN DEFAULT FALSE,
    is_visible BOOLEAN DEFAULT TRUE,
    options JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ecommerce.product_attributes
CREATE TABLE ecommerce.product_attributes (
    id BIGSERIAL PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id) ON DELETE CASCADE,
    attribute_id BIGINT NOT NULL REFERENCES ecommerce.attributes(id),
    value VARCHAR(255) NOT NULL,
    UNIQUE(product_id, attribute_id)
);

CREATE INDEX idx_product_attrs_product ON ecommerce.product_attributes(product_id);
```

### 1.4 Sales Schema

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
    ))
);

CREATE INDEX idx_orders_customer ON sales.orders(customer_id);
CREATE INDEX idx_orders_status ON sales.orders(status);
CREATE INDEX idx_orders_payment_status ON sales.orders(payment_status);
CREATE INDEX idx_orders_created ON sales.orders(created_at);
CREATE INDEX idx_orders_number ON sales.orders(order_number);

-- sales.order_lines
CREATE TABLE sales.order_lines (
    id BIGSERIAL PRIMARY KEY,
    order_id BIGINT NOT NULL REFERENCES sales.orders(id) ON DELETE CASCADE,
    product_id BIGINT REFERENCES ecommerce.products(id),
    product_name VARCHAR(255) NOT NULL,
    product_sku VARCHAR(100) NOT NULL,
    product_image VARCHAR(500),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(15, 2) NOT NULL,
    original_price DECIMAL(15, 2),
    discount_amount DECIMAL(15, 2) DEFAULT 0,
    tax_amount DECIMAL(15, 2) DEFAULT 0,
    line_total DECIMAL(15, 2) NOT NULL,
    attributes JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_order_lines_order ON sales.order_lines(order_id);
CREATE INDEX idx_order_lines_product ON sales.order_lines(product_id);

-- sales.carts
CREATE TABLE sales.carts (
    id BIGSERIAL PRIMARY KEY,
    customer_id BIGINT REFERENCES customers.customers(id),
    session_id VARCHAR(255),
    coupon_code VARCHAR(50),
    subtotal DECIMAL(15, 2) DEFAULT 0,
    discount DECIMAL(15, 2) DEFAULT 0,
    shipping DECIMAL(15, 2) DEFAULT 0,
    tax DECIMAL(15, 2) DEFAULT 0,
    total DECIMAL(15, 2) DEFAULT 0,
    expires_at TIMESTAMP WITH TIME ZONE,
    converted_to_order_id BIGINT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_carts_customer ON sales.carts(customer_id);
CREATE INDEX idx_carts_session ON sales.carts(session_id);
CREATE INDEX idx_carts_expires ON sales.carts(expires_at);

-- sales.cart_items
CREATE TABLE sales.cart_items (
    id BIGSERIAL PRIMARY KEY,
    cart_id BIGINT NOT NULL REFERENCES sales.carts(id) ON DELETE CASCADE,
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(15, 2) NOT NULL,
    attributes JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(cart_id, product_id)
);

CREATE INDEX idx_cart_items_cart ON sales.cart_items(cart_id);
```

### 1.5 Payments Schema

```sql
-- payments.payments
CREATE TABLE payments.payments (
    id BIGSERIAL PRIMARY KEY,
    order_id BIGINT NOT NULL REFERENCES sales.orders(id),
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

-- payments.refunds
CREATE TABLE payments.refunds (
    id BIGSERIAL PRIMARY KEY,
    payment_id BIGINT NOT NULL REFERENCES payments.payments(id),
    amount DECIMAL(15, 2) NOT NULL CHECK (amount > 0),
    reason TEXT,
    gateway_refund_id VARCHAR(255),
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    processed_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_refunds_payment ON payments.refunds(payment_id);
```

### 1.6 Inventory Schema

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

-- inventory.locations
CREATE TABLE inventory.locations (
    id BIGSERIAL PRIMARY KEY,
    warehouse_id BIGINT NOT NULL REFERENCES inventory.warehouses(id),
    code VARCHAR(50) NOT NULL,
    name VARCHAR(200) NOT NULL,
    location_type VARCHAR(50) NOT NULL DEFAULT 'storage',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(warehouse_id, code)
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

-- inventory.stock_moves
CREATE TABLE inventory.stock_moves (
    id BIGSERIAL PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id),
    warehouse_id BIGINT NOT NULL REFERENCES inventory.warehouses(id),
    reference_type VARCHAR(50),
    reference_id BIGINT,
    quantity INTEGER NOT NULL,
    move_type VARCHAR(20) NOT NULL CHECK (move_type IN ('in', 'out', 'adjustment')),
    source_location_id BIGINT REFERENCES inventory.locations(id),
    dest_location_id BIGINT REFERENCES inventory.locations(id),
    lot_number VARCHAR(100),
    notes TEXT,
    created_by BIGINT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_stock_moves_product ON inventory.stock_moves(product_id);
CREATE INDEX idx_stock_moves_reference ON inventory.stock_moves(reference_type, reference_id);
CREATE INDEX idx_stock_moves_created ON inventory.stock_moves(created_at);
```

## 2. Partitioning Configuration

```sql
-- Partition orders by year
CREATE TABLE sales.orders_2026 PARTITION OF sales.orders
    FOR VALUES FROM ('2026-01-01') TO ('2027-01-01');

CREATE TABLE sales.orders_2027 PARTITION OF sales.orders
    FOR VALUES FROM ('2027-01-01') TO ('2028-01-01');

-- Partition stock_moves by month
CREATE TABLE inventory.stock_moves_y2026m01 PARTITION OF inventory.stock_moves
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
```

## 3. Appendix

### 3.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of ERD Physical*
