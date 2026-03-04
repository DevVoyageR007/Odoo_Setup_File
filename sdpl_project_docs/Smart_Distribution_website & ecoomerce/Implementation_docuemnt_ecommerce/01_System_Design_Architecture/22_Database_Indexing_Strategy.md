# Database Indexing Strategy

**Document ID:** SD-022  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Indexing Strategy Overview

### 1.1 Index Categories

| Category | Purpose | Examples |
|----------|---------|----------|
| Primary Keys | Unique row identification | id columns |
| Foreign Keys | Relationship optimization | *_id columns |
| Search | Query filtering | status, email, slug |
| Sorting | Order by optimization | created_at, price |
| Full-Text | Text search | name, description |
| Composite | Multi-column queries | customer + status |
| Partial | Conditional indexing | WHERE is_active = TRUE |
| Covering | Include columns for index-only scans | - |

### 1.2 Index Naming Convention

```
{table}_{column(s)}_{type}

Examples:
- idx_orders_customer (B-tree on customer_id)
- idx_products_slug (B-tree on slug)
- idx_orders_status_created (Composite B-tree)
- idx_products_search (GIN full-text)
- idx_orders_active (Partial index)
```

## 2. Table-Specific Indexing

### 2.1 customers Table

```sql
-- Primary Key (automatically indexed)
-- id BIGSERIAL PRIMARY KEY

-- Unique constraints (automatically indexed)
-- email VARCHAR(255) UNIQUE

-- Foreign key indexes
CREATE INDEX idx_customers_group ON customers.customers(customer_group_id);

-- Search indexes
CREATE INDEX idx_customers_email_lower ON customers.customers(LOWER(email));
CREATE INDEX idx_customers_phone ON customers.customers(phone);
CREATE INDEX idx_customers_name ON customers.customers(last_name, first_name);

-- Partial indexes for common queries
CREATE INDEX idx_customers_active ON customers.customers(id) 
    WHERE is_active = TRUE;

CREATE INDEX idx_customers_verified ON customers.customers(id) 
    WHERE email_verified_at IS NOT NULL;
```

### 2.2 products Table

```sql
-- Primary Key (automatically indexed)
-- id BIGSERIAL PRIMARY KEY

-- Unique constraints
-- sku VARCHAR(100) UNIQUE
-- slug VARCHAR(255) UNIQUE

-- Foreign key indexes
CREATE INDEX idx_products_category ON ecommerce.products(category_id);

-- Search and filter indexes
CREATE INDEX idx_products_brand ON ecommerce.products(brand);
CREATE INDEX idx_products_price ON ecommerce.products(base_price);
CREATE INDEX idx_products_created ON ecommerce.products(created_at);

-- Composite indexes for common queries
CREATE INDEX idx_products_published_price ON ecommerce.products(base_price, sale_price) 
    WHERE is_published = TRUE;

CREATE INDEX idx_products_category_published ON ecommerce.products(category_id) 
    WHERE is_published = TRUE;

-- Partial indexes
CREATE INDEX idx_products_featured ON ecommerce.products(id) 
    WHERE is_featured = TRUE AND is_published = TRUE;

CREATE INDEX idx_products_low_stock ON ecommerce.products(id) 
    WHERE manage_stock = TRUE AND stock_quantity <= low_stock_threshold;

CREATE INDEX idx_products_active ON ecommerce.products(id) 
    WHERE deleted_at IS NULL;

-- Full-text search index
CREATE INDEX idx_products_search ON ecommerce.products 
    USING gin(to_tsvector('english', 
        coalesce(name, '') || ' ' || 
        coalesce(description, '') || ' ' || 
        coalesce(brand, '')
    ));

-- Trigram index for fuzzy search
CREATE INDEX idx_products_name_trgm ON ecommerce.products 
    USING gin(name gin_trgm_ops);
```

### 2.3 orders Table

```sql
-- Primary Key (automatically indexed)
-- id BIGSERIAL PRIMARY KEY

-- Unique constraints
-- order_number VARCHAR(50) UNIQUE

-- Foreign key indexes
CREATE INDEX idx_orders_customer ON sales.orders(customer_id);

-- Status and filter indexes
CREATE INDEX idx_orders_status ON sales.orders(status);
CREATE INDEX idx_orders_payment_status ON sales.orders(payment_status);
CREATE INDEX idx_orders_created ON sales.orders(created_at);
CREATE INDEX idx_orders_source ON sales.orders(source);

-- Composite indexes for dashboard queries
CREATE INDEX idx_orders_status_created ON sales.orders(status, created_at);
CREATE INDEX idx_orders_customer_created ON sales.orders(customer_id, created_at DESC);

-- Partial indexes for active orders
CREATE INDEX idx_orders_pending ON sales.orders(id) 
    WHERE status IN ('pending', 'confirmed', 'processing');

CREATE INDEX idx_orders_unpaid ON sales.orders(id) 
    WHERE payment_status = 'pending' AND status != 'cancelled';

-- Covering index for order list queries
CREATE INDEX idx_orders_list ON sales.orders(customer_id, created_at DESC) 
    INCLUDE (order_number, status, grand_total);
```

### 2.4 order_lines Table

```sql
-- Foreign key indexes
CREATE INDEX idx_order_lines_order ON sales.order_lines(order_id);
CREATE INDEX idx_order_lines_product ON sales.order_lines(product_id);

-- Composite for reporting
CREATE INDEX idx_order_lines_product_date ON sales.order_lines(product_id, created_at);
```

### 2.5 stock_quant Table

```sql
-- Foreign key indexes
CREATE INDEX idx_stock_quant_product ON inventory.stock_quant(product_id);
CREATE INDEX idx_stock_quant_warehouse ON inventory.stock_quant(warehouse_id);

-- Partial index for available stock
CREATE INDEX idx_stock_quant_available ON inventory.stock_quant(product_id, available_quantity) 
    WHERE available_quantity > 0;

-- Composite for warehouse stock queries
CREATE INDEX idx_stock_quant_warehouse_product ON inventory.stock_quant(warehouse_id, product_id);
```

### 2.6 payments Table

```sql
-- Foreign key indexes
CREATE INDEX idx_payments_order ON payments.payments(order_id);

-- Status and method indexes
CREATE INDEX idx_payments_status ON payments.payments(status);
CREATE INDEX idx_payments_method ON payments.payments(method);
CREATE INDEX idx_payments_gateway ON payments.payments(gateway);
CREATE INDEX idx_payments_created ON payments.payments(created_at);

-- Transaction lookup
CREATE INDEX idx_payments_transaction ON payments.payments(transaction_id);

-- Partial for pending payments
CREATE INDEX idx_payments_pending ON payments.payments(id) 
    WHERE status IN ('pending', 'processing');

-- Composite for reporting
CREATE INDEX idx_payments_method_date ON payments.payments(method, created_at);
```

## 3. Index Maintenance

### 3.1 Index Monitoring

```sql
-- Find unused indexes
SELECT 
    schemaname || '.' || relname AS table,
    indexrelname AS index,
    pg_size_pretty(pg_relation_size(indexrelid)) AS index_size,
    idx_scan AS index_scans
FROM pg_stat_user_indexes
WHERE idx_scan = 0 
    AND schemaname NOT IN ('pg_catalog', 'information_schema')
ORDER BY pg_relation_size(indexrelid) DESC;

-- Find missing indexes (sequential scans on large tables)
SELECT 
    schemaname || '.' || relname AS table,
    seq_scan,
    seq_tup_read,
    idx_scan,
    n_live_tup AS estimated_rows
FROM pg_stat_user_tables
WHERE seq_scan > 0 
    AND n_live_tup > 10000
    AND (idx_scan IS NULL OR seq_scan > idx_scan * 10)
ORDER BY seq_tup_read DESC;
```

### 3.2 Index Maintenance Commands

```sql
-- Reindex specific table
REINDEX INDEX CONCURRENTLY idx_products_search;

-- Analyze table for query planner
ANALYZE ecommerce.products;

-- Vacuum and analyze
VACUUM ANALYZE sales.orders;
```

## 4. Appendix

### 4.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Database Indexing Strategy*
