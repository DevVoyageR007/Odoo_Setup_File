# Database Migration Plan

**Document ID:** SD-023  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Migration Strategy

### 1.1 Migration Principles

| Principle | Description |
|-----------|-------------|
| Version Control | All migrations tracked in Git |
| Idempotency | Migrations can be run multiple times safely |
| Reversibility | Every migration has a rollback script |
| Testing | Migrations tested in staging before production |
| Backup | Full database backup before any migration |

### 1.2 Migration Tools

- **Tool**: Flyway or Liquibase
- **Format**: SQL scripts with version naming
- **Location**: `/migrations/sql/`
- **Naming**: `V{version}__{description}.sql`

## 2. Migration Phases

### Phase 1: Foundation (Week 1-2)

```sql
-- V1.0__Create_schemas.sql
CREATE SCHEMA IF NOT EXISTS ecommerce;
CREATE SCHEMA IF NOT EXISTS sales;
CREATE SCHEMA IF NOT EXISTS customers;
CREATE SCHEMA IF NOT EXISTS inventory;
CREATE SCHEMA IF NOT EXISTS payments;

-- V1.1__Create_customer_tables.sql
CREATE TABLE customers.customer_groups (...);
CREATE TABLE customers.customers (...);
CREATE TABLE customers.addresses (...);

-- V1.2__Create_product_tables.sql
CREATE TABLE ecommerce.categories (...);
CREATE TABLE ecommerce.products (...);
CREATE TABLE ecommerce.product_images (...);

-- V1.3__Create_inventory_tables.sql
CREATE TABLE inventory.warehouses (...);
CREATE TABLE inventory.locations (...);
CREATE TABLE inventory.stock_quant (...);
```

### Phase 2: Core Functionality (Week 3-4)

```sql
-- V2.0__Create_order_tables.sql
CREATE TABLE sales.orders (...);
CREATE TABLE sales.order_lines (...);
CREATE TABLE sales.carts (...);
CREATE TABLE sales.cart_items (...);

-- V2.1__Create_payment_tables.sql
CREATE TABLE payments.payments (...);
CREATE TABLE payments.refunds (...);

-- V2.2__Create_indexes.sql
CREATE INDEX idx_customers_email ON customers.customers(email);
CREATE INDEX idx_products_category ON ecommerce.products(category_id);
-- ... etc
```

### Phase 3: Advanced Features (Week 5-6)

```sql
-- V3.0__Create_functions.sql
CREATE OR REPLACE FUNCTION inventory.reserve_stock(...);
CREATE OR REPLACE FUNCTION update_updated_at_column();

-- V3.1__Create_views.sql
CREATE VIEW ecommerce.v_product_catalog AS ...;
CREATE VIEW sales.v_order_summary AS ...;

-- V3.2__Create_triggers.sql
CREATE TRIGGER update_customers_updated_at ...;
```

### Phase 4: Data Migration (Week 7-8)

```sql
-- V4.0__Migrate_customer_data.sql
INSERT INTO customers.customers (...)
SELECT ... FROM legacy_system.customers;

-- V4.1__Migrate_product_data.sql
INSERT INTO ecommerce.products (...)
SELECT ... FROM legacy_system.products;

-- V4.2__Migrate_order_history.sql
INSERT INTO sales.orders (...)
SELECT ... FROM legacy_system.orders;
```

## 3. Migration Scripts Template

### 3.1 Forward Migration

```sql
-- V5.0__Add_coupon_support.sql
-- Description: Add coupon code functionality

-- Start transaction
BEGIN;

-- Create coupon table
CREATE TABLE sales.coupons (
    id BIGSERIAL PRIMARY KEY,
    code VARCHAR(50) NOT NULL UNIQUE,
    type VARCHAR(20) NOT NULL CHECK (type IN ('percentage', 'fixed')),
    value DECIMAL(15, 2) NOT NULL,
    min_order_amount DECIMAL(15, 2),
    max_uses INTEGER,
    uses_count INTEGER DEFAULT 0,
    starts_at TIMESTAMP WITH TIME ZONE,
    expires_at TIMESTAMP WITH TIME ZONE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Add coupon_code to orders
ALTER TABLE sales.orders 
    ADD COLUMN coupon_code VARCHAR(50),
    ADD COLUMN coupon_discount DECIMAL(15, 2) DEFAULT 0;

-- Create index
CREATE INDEX idx_orders_coupon ON sales.orders(coupon_code);

-- Commit
COMMIT;
```

### 3.2 Rollback Script

```sql
-- U5.0__Rollback_coupon_support.sql
-- Description: Rollback coupon code functionality

BEGIN;

-- Remove columns from orders
ALTER TABLE sales.orders 
    DROP COLUMN IF EXISTS coupon_code,
    DROP COLUMN IF EXISTS coupon_discount;

-- Drop coupon table
DROP TABLE IF EXISTS sales.coupons;

COMMIT;
```

## 4. Data Migration Procedures

### 4.1 Pre-Migration Checklist

- [ ] Full database backup created
- [ ] Migration scripts reviewed
- [ ] Staging environment tested
- [ ] Rollback plan prepared
- [ ] Maintenance window scheduled
- [ ] Team notified

### 4.2 Migration Execution

```bash
#!/bin/bash
# migrate.sh

set -e

ENVIRONMENT=$1
VERSION=$2

if [ -z "$ENVIRONMENT" ] || [ -z "$VERSION" ]; then
    echo "Usage: $0 <environment> <version>"
    exit 1
fi

# Backup before migration
echo "Creating backup..."
pg_dump -h $DB_HOST -U $DB_USER $DB_NAME > backups/pre_migration_$(date +%Y%m%d_%H%M%S).sql

# Run migration
echo "Running migration..."
flyway -configFiles=flyway.$ENVIRONMENT.conf migrate -target=$VERSION

# Verify migration
echo "Verifying migration..."
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "SELECT version FROM flyway_schema_history ORDER BY installed_rank DESC LIMIT 1;"

echo "Migration complete!"
```

## 5. Appendix

### 5.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Database Migration Plan*
