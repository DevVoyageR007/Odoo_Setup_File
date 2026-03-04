# PostgreSQL Database Configuration Guide

**Document ID:** DB-001  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Configuration Guide | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Database Overview](#2-database-overview)
3. [Installation & Setup](#3-installation--setup)
4. [Configuration Parameters](#4-configuration-parameters)
5. [User & Role Management](#5-user--role-management)
6. [Database Schema Design](#6-database-schema-design)
7. [E-Commerce Custom Tables](#7-e-commerce-custom-tables)
8. [Partitioning Strategy](#8-partitioning-strategy)
9. [Security Configuration](#9-security-configuration)
10. [Best Practices](#10-best-practices)
11. [Troubleshooting](#11-troubleshooting)

---

## 1. Executive Summary

### 1.1 Purpose
This document provides comprehensive PostgreSQL 15+ configuration guidelines for the Smart Distribution E-Commerce platform, including Odoo 19 CE integration with custom e-commerce modules.

### 1.2 Scope
- PostgreSQL 15.6 installation and configuration
- E-commerce specific database schema
- Custom table definitions for multi-channel integration
- Security and access control setup
- Performance optimization parameters

### 1.3 Target Environment
| Parameter | Specification |
|-----------|---------------|
| Database | PostgreSQL 15.6 |
| Server OS | Ubuntu Server 24.04 LTS |
| RAM | 32 GB (Production) / 16 GB (Staging) |
| Storage | NVMe SSD with 500GB+ capacity |
| Character Set | UTF-8 |
| Timezone | Asia/Dhaka (UTC+6) |

---

## 2. Database Overview

### 2.1 Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                   DATABASE ARCHITECTURE                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │              PostgreSQL 15.6 Primary                     │   │
│  │  ┌─────────────────────────────────────────────────┐    │   │
│  │  │  smart_distribution_prod (Production DB)        │    │   │
│  │  │  ├─ Odoo Core Tables (500+)                     │    │   │
│  │  │  ├─ E-Commerce Custom Tables (25+)              │    │   │
│  │  │  └─ Partitioned Tables (orders, logs)           │    │   │
│  │  └─────────────────────────────────────────────────┘    │   │
│  │                                                              │
│  │  Connection Pool: PgBouncer (200 max connections)          │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                   │
│                              ▼                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │           PostgreSQL Read Replica (Optional)            │   │
│  │         For reporting and read-heavy operations         │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Database Specifications

| Specification | Value | Rationale |
|--------------|-------|-----------|
| Version | PostgreSQL 15.6 | Odoo 19 CE requirement |
| Encoding | UTF-8 | Bangla language support |
| Collation | en_US.UTF-8 | Sorting optimization |
| Max Connections | 200 | 100 concurrent users + buffers |
| Shared Buffers | 8GB | 25% of RAM (32GB server) |
| Effective Cache | 24GB | 75% of RAM |
| Work Memory | 64MB | Complex query optimization |

---

## 3. Installation & Setup

### 3.1 PostgreSQL 15.6 Installation

```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install PostgreSQL 15
sudo apt install -y postgresql-15 postgresql-contrib-15 postgresql-client-15

# Verify installation
psql --version
# Output: psql (PostgreSQL) 15.6

# Enable and start service
sudo systemctl enable postgresql
sudo systemctl start postgresql
```

### 3.2 Initial Database Setup

```bash
# Switch to postgres user
sudo -u postgres psql

-- Create database for Smart Distribution
CREATE DATABASE smart_distribution_prod
    WITH 
    OWNER = odoo
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.UTF-8'
    LC_CTYPE = 'en_US.UTF-8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

-- Create dedicated e-commerce database user
CREATE USER sd_ecommerce WITH ENCRYPTED PASSWORD 'your_secure_password_here';
GRANT CONNECT ON DATABASE smart_distribution_prod TO sd_ecommerce;

-- Create read-only user for analytics
CREATE USER sd_analytics WITH ENCRYPTED PASSWORD 'analytics_password_here';
GRANT CONNECT ON DATABASE smart_distribution_prod TO sd_analytics;

-- Exit psql
\q
```

### 3.3 Post-Installation Configuration

```bash
# Create data directories for tablespaces
sudo mkdir -p /var/lib/postgresql/tablespaces/ecommerce_data
sudo mkdir -p /var/lib/postgresql/tablespaces/ecommerce_indexes
sudo chown -R postgres:postgres /var/lib/postgresql/tablespaces

# Create tablespaces in PostgreSQL
sudo -u postgres psql -d smart_distribution_prod -c "
CREATE TABLESPACE ecommerce_data
    OWNER odoo
    LOCATION '/var/lib/postgresql/tablespaces/ecommerce_data';

CREATE TABLESPACE ecommerce_indexes
    OWNER odoo
    LOCATION '/var/lib/postgresql/tablespaces/ecommerce_indexes';
"
```

---

## 4. Configuration Parameters

### 4.1 postgresql.conf Configuration

```ini
# File: /etc/postgresql/15/main/postgresql.conf
# Smart Distribution E-Commerce PostgreSQL Configuration

#------------------------------------------------------------------------------
# CONNECTIONS AND AUTHENTICATION
#------------------------------------------------------------------------------
listen_addresses = '*'                  # Allow connections from application servers
port = 5432
max_connections = 200                   # 100 concurrent users + 100 buffer
superuser_reserved_connections = 3

#------------------------------------------------------------------------------
# RESOURCE USAGE (32GB RAM Server)
#------------------------------------------------------------------------------
shared_buffers = 8GB                    # 25% of total RAM
effective_cache_size = 24GB             # 75% of total RAM
work_mem = 64MB                         # Per-operation memory
maintenance_work_mem = 2GB              # For VACUUM, CREATE INDEX

#------------------------------------------------------------------------------
# WRITE-AHEAD LOG (WAL)
#------------------------------------------------------------------------------
wal_level = replica                     # Required for replication
max_wal_size = 4GB
min_wal_size = 1GB
wal_buffers = 16MB
checkpoint_completion_target = 0.9

#------------------------------------------------------------------------------
# QUERY PLANNER
#------------------------------------------------------------------------------
random_page_cost = 1.1                  # For SSD storage
effective_io_concurrency = 200          # For NVMe SSD
default_statistics_target = 100

#------------------------------------------------------------------------------
# LOGGING
#------------------------------------------------------------------------------
log_destination = 'stderr'
logging_collector = on
log_directory = 'log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_rotation_age = 1d
log_rotation_size = 100MB
log_min_duration_statement = 1000       # Log queries > 1 second
log_checkpoints = on
log_connections = on
log_disconnections = on
log_lock_waits = on
log_temp_files = 0                      # Log all temp files

#------------------------------------------------------------------------------
# AUTOVACUUM
#------------------------------------------------------------------------------
autovacuum = on
autovacuum_max_workers = 4
autovacuum_naptime = 1min
autovacuum_vacuum_threshold = 50
autovacuum_vacuum_scale_factor = 0.1

#------------------------------------------------------------------------------
# LOCALE AND FORMATTING
#------------------------------------------------------------------------------
datestyle = 'iso, mdy'
timezone = 'Asia/Dhaka'
lc_messages = 'en_US.UTF-8'
lc_monetary = 'en_US.UTF-8'
lc_numeric = 'en_US.UTF-8'
lc_time = 'en_US.UTF-8'
```

### 4.2 pg_hba.conf Configuration

```ini
# File: /etc/postgresql/15/main/pg_hba.conf
# Smart Distribution PostgreSQL Access Control

# TYPE  DATABASE                USER                ADDRESS                 METHOD

# Local connections
local   all                     postgres                                    peer
local   smart_distribution_prod odoo                                        md5
local   smart_distribution_prod sd_ecommerce                                md5
local   smart_distribution_prod sd_analytics                                md5

# IPv4 local connections
host    all                     all                 127.0.0.1/32            scram-sha-256

# Application server connections (adjust IP range as needed)
host    smart_distribution_prod odoo                10.0.1.0/24             scram-sha-256
host    smart_distribution_prod sd_ecommerce        10.0.1.0/24             scram-sha-256

# Read replica connection
host    replication             replicator          10.0.1.10/32            scram-sha-256

# Monitoring connections (Prometheus/Grafana)
host    smart_distribution_prod sd_monitoring       10.0.1.20/32            scram-sha-256

# Deny all other connections
host    all                     all                 0.0.0.0/0               reject
```

### 4.3 Apply Configuration Changes

```bash
# Reload PostgreSQL configuration
sudo systemctl reload postgresql

# Or restart for major changes
sudo systemctl restart postgresql

# Verify configuration
sudo -u postgres psql -c "SHOW max_connections;"
sudo -u postgres psql -c "SHOW shared_buffers;"
```

---

## 5. User & Role Management

### 5.1 Role Hierarchy

```sql
-- Create role groups
CREATE ROLE sd_admin;
CREATE ROLE sd_developer;
CREATE ROLE sd_analytics_role;
CREATE ROLE sd_app_role;

-- Grant privileges to roles
GRANT CREATE, CONNECT ON DATABASE smart_distribution_prod TO sd_admin;
GRANT CONNECT ON DATABASE smart_distribution_prod TO sd_developer;
GRANT CONNECT ON DATABASE smart_distribution_prod TO sd_analytics_role;
GRANT CONNECT ON DATABASE smart_distribution_prod TO sd_app_role;

-- Create users and assign roles
CREATE USER app_odoo WITH PASSWORD 'secure_app_password' IN ROLE sd_app_role;
CREATE USER app_ecommerce WITH PASSWORD 'secure_ecommerce_password' IN ROLE sd_app_role;
CREATE USER analyst_reporting WITH PASSWORD 'secure_analyst_password' IN ROLE sd_analytics_role;
```

### 5.2 Schema-Level Permissions

```sql
-- Grant schema usage
GRANT USAGE ON SCHEMA public TO sd_app_role;
GRANT USAGE ON SCHEMA public TO sd_analytics_role;

-- Grant table permissions to app role
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO sd_app_role;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO sd_app_role;

-- Grant sequence permissions
GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO sd_app_role;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT USAGE ON SEQUENCES TO sd_app_role;

-- Grant read-only access to analytics role
GRANT SELECT ON ALL TABLES IN SCHEMA public TO sd_analytics_role;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO sd_analytics_role;
```

---

## 6. Database Schema Design

### 6.1 Core Odoo Tables (Inherited)

| Table | Purpose | Est. Rows |
|-------|---------|-----------|
| res_partner | Customers, suppliers, contacts | 50,000+ |
| product_template | Product definitions | 500+ |
| product_product | Product variants | 1,000+ |
| sale_order | Sales orders | 100,000+/year |
| sale_order_line | Order line items | 500,000+/year |
| stock_quant | Inventory quantities | 10,000+ |
| account_move | Accounting entries | 200,000+/year |

### 6.2 Schema Relationship Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                    E-COMMERCE SCHEMA OVERVIEW                        │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐          │
│  │   res_partner│────▶│  sale_order  │◀────│  product_    │          │
│  │  (Customers) │     │   (Orders)   │     │  template    │          │
│  └──────┬───────┘     └──────┬───────┘     └──────────────┘          │
│         │                    │                                        │
│         │           ┌────────▼────────┐                              │
│         │           │ sale_order_line │                              │
│         │           └─────────────────┘                              │
│         │                                                             │
│         ▼                                                             │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐          │
│  │ecommerce_    │     │ecommerce_    │     │ecommerce_    │          │
│  │customer_     │────▶│order         │◀────│product_      │          │
│  │profile       │     │              │     │mapping       │          │
│  └──────────────┘     └──────┬───────┘     └──────────────┘          │
│                              │                                        │
│                    ┌─────────▼──────────┐                            │
│                    │ ecommerce_sync_log │                            │
│                    └────────────────────┘                            │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 7. E-Commerce Custom Tables

### 7.1 Table: ecommerce_channel

```sql
-- E-commerce sales channels/platforms
CREATE TABLE ecommerce_channel (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(20) UNIQUE NOT NULL,
    channel_type VARCHAR(50) NOT NULL CHECK (channel_type IN ('d2c', 'marketplace', 'social')),
    api_endpoint VARCHAR(500),
    api_key_encrypted TEXT,
    api_secret_encrypted TEXT,
    webhook_secret VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    sync_enabled BOOLEAN DEFAULT TRUE,
    sync_interval_minutes INTEGER DEFAULT 15,
    stock_buffer_percent DECIMAL(5,2) DEFAULT 10.00,
    commission_rate DECIMAL(5,2) DEFAULT 0.00,
    config JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by INTEGER REFERENCES res_users(id),
    updated_by INTEGER REFERENCES res_users(id)
) TABLESPACE ecommerce_data;

-- Indexes
CREATE INDEX idx_ecommerce_channel_code ON ecommerce_channel(code);
CREATE INDEX idx_ecommerce_channel_active ON ecommerce_channel(is_active) WHERE is_active = TRUE;

-- Comments
COMMENT ON TABLE ecommerce_channel IS 'Multi-channel e-commerce platforms configuration';
COMMENT ON COLUMN ecommerce_channel.channel_type IS 'Type: d2c (direct), marketplace, social';
COMMENT ON COLUMN ecommerce_channel.stock_buffer_percent IS 'Percentage buffer for stock sync (prevent overselling)';
```

### 7.2 Table: ecommerce_product_mapping

```sql
-- Product mapping between Odoo and external channels
CREATE TABLE ecommerce_product_mapping (
    id BIGSERIAL PRIMARY KEY,
    product_id INTEGER NOT NULL REFERENCES product_template(id) ON DELETE CASCADE,
    product_variant_id INTEGER REFERENCES product_product(id),
    channel_id INTEGER NOT NULL REFERENCES ecommerce_channel(id) ON DELETE CASCADE,
    external_product_id VARCHAR(100) NOT NULL,
    external_sku VARCHAR(100),
    external_name VARCHAR(500),
    channel_price DECIMAL(15,2),
    channel_currency VARCHAR(3) DEFAULT 'BDT',
    is_published BOOLEAN DEFAULT FALSE,
    sync_stock BOOLEAN DEFAULT TRUE,
    sync_price BOOLEAN DEFAULT FALSE,
    last_stock_sync TIMESTAMP WITH TIME ZONE,
    last_price_sync TIMESTAMP WITH TIME ZONE,
    last_sync_status VARCHAR(20) DEFAULT 'pending',
    last_sync_error TEXT,
    sync_attempts INTEGER DEFAULT 0,
    mapping_metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(channel_id, product_id, product_variant_id),
    UNIQUE(channel_id, external_product_id)
) PARTITION BY RANGE (channel_id) TABLESPACE ecommerce_data;

-- Create partitions for each channel
CREATE TABLE ecommerce_product_mapping_ch1 PARTITION OF ecommerce_product_mapping
    FOR VALUES FROM (1) TO (2);
CREATE TABLE ecommerce_product_mapping_ch2 PARTITION OF ecommerce_product_mapping
    FOR VALUES FROM (2) TO (3);
CREATE TABLE ecommerce_product_mapping_ch3 PARTITION OF ecommerce_product_mapping
    FOR VALUES FROM (3) TO (4);
CREATE TABLE ecommerce_product_mapping_ch4 PARTITION OF ecommerce_product_mapping
    FOR VALUES FROM (4) TO (MAXVALUE);

-- Indexes
CREATE INDEX idx_ecommerce_product_mapping_product ON ecommerce_product_mapping(product_id);
CREATE INDEX idx_ecommerce_product_mapping_channel ON ecommerce_product_mapping(channel_id);
CREATE INDEX idx_ecommerce_product_mapping_external ON ecommerce_product_mapping(channel_id, external_product_id);
CREATE INDEX idx_ecommerce_product_mapping_sync ON ecommerce_product_mapping(last_stock_sync) 
    WHERE sync_stock = TRUE AND is_published = TRUE;

-- Comments
COMMENT ON TABLE ecommerce_product_mapping IS 'Maps Odoo products to external channel products';
```

### 7.3 Table: ecommerce_order

```sql
-- E-commerce orders from external channels
CREATE TABLE ecommerce_order (
    id BIGSERIAL PRIMARY KEY,
    sale_order_id INTEGER REFERENCES sale_order(id) ON DELETE SET NULL,
    channel_id INTEGER NOT NULL REFERENCES ecommerce_channel(id),
    external_order_id VARCHAR(100) NOT NULL,
    external_order_number VARCHAR(100),
    channel_order_status VARCHAR(50),
    order_source VARCHAR(50),
    
    -- Customer Information
    customer_name VARCHAR(200) NOT NULL,
    customer_phone VARCHAR(20) NOT NULL,
    customer_email VARCHAR(200),
    customer_external_id VARCHAR(100),
    
    -- Delivery Address
    delivery_name VARCHAR(200),
    delivery_phone VARCHAR(20),
    delivery_address TEXT,
    delivery_city VARCHAR(100),
    delivery_zone VARCHAR(100),
    delivery_postal_code VARCHAR(20),
    delivery_country VARCHAR(2) DEFAULT 'BD',
    delivery_instructions TEXT,
    
    -- Order Details
    order_date TIMESTAMP WITH TIME ZONE NOT NULL,
    currency VARCHAR(3) DEFAULT 'BDT',
    subtotal_amount DECIMAL(15,2) NOT NULL,
    discount_amount DECIMAL(15,2) DEFAULT 0.00,
    shipping_amount DECIMAL(15,2) DEFAULT 0.00,
    tax_amount DECIMAL(15,2) DEFAULT 0.00,
    total_amount DECIMAL(15,2) NOT NULL,
    
    -- Payment
    payment_method VARCHAR(50),
    payment_status VARCHAR(50) DEFAULT 'pending',
    
    -- Processing Status
    import_status VARCHAR(20) DEFAULT 'pending',
    processing_status VARCHAR(20) DEFAULT 'pending',
    validation_errors JSONB DEFAULT '[]',
    
    -- Timestamps
    imported_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    processed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    UNIQUE(channel_id, external_order_id)
) PARTITION BY RANGE (order_date) TABLESPACE ecommerce_data;

-- Monthly partitions for orders
CREATE TABLE ecommerce_order_2026_01 PARTITION OF ecommerce_order
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
CREATE TABLE ecommerce_order_2026_02 PARTITION OF ecommerce_order
    FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');
-- Create partitions dynamically via script

-- Indexes
CREATE INDEX idx_ecommerce_order_sale_order ON ecommerce_order(sale_order_id);
CREATE INDEX idx_ecommerce_order_channel_external ON ecommerce_order(channel_id, external_order_id);
CREATE INDEX idx_ecommerce_order_phone ON ecommerce_order(customer_phone);
CREATE INDEX idx_ecommerce_order_status ON ecommerce_order(import_status, processing_status);
CREATE INDEX idx_ecommerce_order_date ON ecommerce_order(order_date);
```

### 7.4 Table: ecommerce_order_line

```sql
-- Order line items for e-commerce orders
CREATE TABLE ecommerce_order_line (
    id BIGSERIAL PRIMARY KEY,
    ecommerce_order_id BIGINT NOT NULL REFERENCES ecommerce_order(id) ON DELETE CASCADE,
    product_mapping_id BIGINT REFERENCES ecommerce_product_mapping(id),
    product_id INTEGER REFERENCES product_template(id),
    product_variant_id INTEGER REFERENCES product_product(id),
    
    -- External Product Info
    external_product_id VARCHAR(100),
    external_product_name VARCHAR(500),
    external_sku VARCHAR(100),
    
    -- Line Details
    quantity DECIMAL(10,2) NOT NULL,
    unit_price DECIMAL(15,2) NOT NULL,
    discount_amount DECIMAL(15,2) DEFAULT 0.00,
    tax_amount DECIMAL(15,2) DEFAULT 0.00,
    line_total DECIMAL(15,2) NOT NULL,
    
    -- Fulfillment
    fulfillment_status VARCHAR(50) DEFAULT 'pending',
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
) TABLESPACE ecommerce_data;

CREATE INDEX idx_ecommerce_order_line_order ON ecommerce_order_line(ecommerce_order_id);
CREATE INDEX idx_ecommerce_order_line_product ON ecommerce_order_line(product_id);
```

### 7.5 Table: ecommerce_sync_log

```sql
-- Synchronization activity log (partitioned by month)
CREATE TABLE ecommerce_sync_log (
    id BIGSERIAL,
    log_time TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    channel_id INTEGER REFERENCES ecommerce_channel(id),
    sync_type VARCHAR(50) NOT NULL, -- 'order_import', 'stock_sync', 'price_sync', 'product_sync'
    sync_direction VARCHAR(10) NOT NULL CHECK (sync_direction IN ('inbound', 'outbound')),
    entity_type VARCHAR(50), -- 'order', 'product', 'stock'
    entity_id VARCHAR(100),
    external_id VARCHAR(100),
    status VARCHAR(20) NOT NULL, -- 'success', 'failed', 'partial', 'skipped'
    request_payload JSONB,
    response_payload JSONB,
    error_message TEXT,
    execution_time_ms INTEGER,
    retry_count INTEGER DEFAULT 0,
    processed_by VARCHAR(100) -- hostname or worker ID
) PARTITION BY RANGE (log_time) TABLESPACE ecommerce_data;

-- Monthly partitions
CREATE TABLE ecommerce_sync_log_2026_02 PARTITION OF ecommerce_sync_log
    FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');

-- Primary key on partition
ALTER TABLE ecommerce_sync_log_2026_02 ADD PRIMARY KEY (id, log_time);

-- Indexes
CREATE INDEX idx_ecommerce_sync_log_time ON ecommerce_sync_log(log_time);
CREATE INDEX idx_ecommerce_sync_log_channel ON ecommerce_sync_log(channel_id);
CREATE INDEX idx_ecommerce_sync_log_type ON ecommerce_sync_log(sync_type, status);
CREATE INDEX idx_ecommerce_sync_log_error ON ecommerce_sync_log(status, log_time) 
    WHERE status = 'failed';

-- Retention: Auto-drop partitions older than 6 months
```

### 7.6 Table: ecommerce_customer_profile

```sql
-- Extended customer profile for e-commerce
CREATE TABLE ecommerce_customer_profile (
    id SERIAL PRIMARY KEY,
    partner_id INTEGER UNIQUE REFERENCES res_partner(id) ON DELETE CASCADE,
    
    -- E-commerce specific fields
    first_order_date DATE,
    last_order_date DATE,
    total_orders INTEGER DEFAULT 0,
    total_spent DECIMAL(15,2) DEFAULT 0.00,
    average_order_value DECIMAL(15,2) DEFAULT 0.00,
    
    -- Segmentation
    customer_segment VARCHAR(50), -- 'new', 'active', 'at_risk', 'churned', 'vip'
    rfm_score VARCHAR(10), -- R-F-M concatenated scores
    
    -- Preferences
    preferred_payment_method VARCHAR(50),
    preferred_delivery_time VARCHAR(50), -- 'morning', 'afternoon', 'evening'
    marketing_consent BOOLEAN DEFAULT FALSE,
    sms_consent BOOLEAN DEFAULT FALSE,
    email_consent BOOLEAN DEFAULT TRUE,
    
    -- Verification
    phone_verified BOOLEAN DEFAULT FALSE,
    email_verified BOOLEAN DEFAULT FALSE,
    
    -- Metadata
    notes TEXT,
    tags TEXT[],
    custom_attributes JSONB DEFAULT '{}',
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
) TABLESPACE ecommerce_data;

CREATE INDEX idx_ecommerce_customer_profile_partner ON ecommerce_customer_profile(partner_id);
CREATE INDEX idx_ecommerce_customer_profile_segment ON ecommerce_customer_profile(customer_segment);
CREATE INDEX idx_ecommerce_customer_profile_rfm ON ecommerce_customer_profile(rfm_score);
```

### 7.7 Table: ecommerce_stock_buffer

```sql
-- Channel-specific stock buffers and reserved quantities
CREATE TABLE ecommerce_stock_buffer (
    id SERIAL PRIMARY KEY,
    product_id INTEGER NOT NULL REFERENCES product_template(id) ON DELETE CASCADE,
    product_variant_id INTEGER REFERENCES product_product(id),
    warehouse_id INTEGER REFERENCES stock_warehouse(id),
    channel_id INTEGER REFERENCES ecommerce_channel(id),
    
    -- Buffer Configuration
    buffer_percent DECIMAL(5,2) DEFAULT 10.00,
    buffer_quantity DECIMAL(10,2) DEFAULT 0,
    min_publish_quantity DECIMAL(10,2) DEFAULT 5,
    
    -- Current State
    available_quantity DECIMAL(10,2) DEFAULT 0,
    reserved_quantity DECIMAL(10,2) DEFAULT 0,
    published_quantity DECIMAL(10,2) DEFAULT 0,
    
    -- Last Sync
    last_sync_at TIMESTAMP WITH TIME ZONE,
    last_published_quantity DECIMAL(10,2),
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    UNIQUE(product_id, product_variant_id, warehouse_id, channel_id)
) TABLESPACE ecommerce_data;

CREATE INDEX idx_ecommerce_stock_buffer_product ON ecommerce_stock_buffer(product_id, product_variant_id);
CREATE INDEX idx_ecommerce_stock_buffer_channel ON ecommerce_stock_buffer(channel_id);
CREATE INDEX idx_ecommerce_stock_buffer_warehouse ON ecommerce_stock_buffer(warehouse_id);
```

### 7.8 Table: ecommerce_promotion

```sql
-- E-commerce promotions and campaigns
CREATE TABLE ecommerce_promotion (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    code VARCHAR(50) UNIQUE,
    promotion_type VARCHAR(50) NOT NULL, -- 'percentage_discount', 'fixed_discount', 'buy_x_get_y', 'free_shipping'
    
    -- Discount Configuration
    discount_value DECIMAL(10,2),
    discount_percent DECIMAL(5,2),
    min_order_amount DECIMAL(10,2),
    max_discount_amount DECIMAL(10,2),
    
    -- Validity
    start_date TIMESTAMP WITH TIME ZONE NOT NULL,
    end_date TIMESTAMP WITH TIME ZONE NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    
    -- Applicability
    applicable_channels INTEGER[], -- Channel IDs
    applicable_products INTEGER[], -- Product IDs
    applicable_categories INTEGER[], -- Category IDs
    excluded_products INTEGER[],
    
    -- Limits
    usage_limit INTEGER, -- NULL = unlimited
    usage_count INTEGER DEFAULT 0,
    per_customer_limit INTEGER DEFAULT 1,
    
    -- Auto-apply
    auto_apply BOOLEAN DEFAULT FALSE,
    priority INTEGER DEFAULT 0,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
) TABLESPACE ecommerce_data;

CREATE INDEX idx_ecommerce_promotion_active ON ecommerce_promotion(is_active, start_date, end_date) 
    WHERE is_active = TRUE;
```

---

## 8. Partitioning Strategy

### 8.1 Partition Management Script

```sql
-- Function to create monthly partitions
CREATE OR REPLACE FUNCTION create_monthly_partition(
    p_table_name TEXT,
    p_year INTEGER,
    p_month INTEGER
) RETURNS TEXT AS $$
DECLARE
    partition_name TEXT;
    start_date DATE;
    end_date DATE;
BEGIN
    partition_name := p_table_name || '_' || p_year || '_' || LPAD(p_month::TEXT, 2, '0');
    start_date := MAKE_DATE(p_year, p_month, 1);
    end_date := start_date + INTERVAL '1 month';
    
    EXECUTE format(
        'CREATE TABLE IF NOT EXISTS %I PARTITION OF %I FOR VALUES FROM (%L) TO (%L)',
        partition_name,
        p_table_name,
        start_date,
        end_date
    );
    
    RETURN partition_name;
END;
$$ LANGUAGE plpgsql;

-- Function to drop old partitions (retention policy)
CREATE OR REPLACE FUNCTION drop_old_partitions(
    p_table_name TEXT,
    p_retention_months INTEGER
) RETURNS INTEGER AS $$
DECLARE
    partition_record RECORD;
    dropped_count INTEGER := 0;
    cutoff_date DATE;
BEGIN
    cutoff_date := CURRENT_DATE - (p_retention_months || ' months')::INTERVAL;
    
    FOR partition_record IN 
        SELECT inhrelid::regclass::TEXT AS partition_name
        FROM pg_inherits
        WHERE inhparent = p_table_name::regclass
    LOOP
        -- Extract date from partition name and check if older than retention
        IF partition_record.partition_name ~ '_\d{4}_\d{2}$' THEN
            DECLARE
                partition_year INTEGER;
                partition_month INTEGER;
                partition_date DATE;
            BEGIN
                partition_year := (regexp_match(partition_record.partition_name, '(\d{4})_(\d{2})$'))[1]::INTEGER;
                partition_month := (regexp_match(partition_record.partition_name, '(\d{4})_(\d{2})$'))[2]::INTEGER;
                partition_date := MAKE_DATE(partition_year, partition_month, 1);
                
                IF partition_date < cutoff_date THEN
                    EXECUTE format('DROP TABLE IF EXISTS %I', partition_record.partition_name);
                    dropped_count := dropped_count + 1;
                END IF;
            END;
        END IF;
    END LOOP;
    
    RETURN dropped_count;
END;
$$ LANGUAGE plpgsql;
```

### 8.2 Automated Partition Creation

```sql
-- Schedule partition creation for upcoming months
SELECT cron.schedule(
    'create-order-partitions',
    '0 1 25 * *', -- Run on 25th of each month
    $$
    SELECT create_monthly_partition('ecommerce_order', 
        EXTRACT(YEAR FROM CURRENT_DATE + INTERVAL '1 month')::INTEGER,
        EXTRACT(MONTH FROM CURRENT_DATE + INTERVAL '1 month')::INTEGER
    );
    SELECT create_monthly_partition('ecommerce_sync_log',
        EXTRACT(YEAR FROM CURRENT_DATE + INTERVAL '1 month')::INTEGER,
        EXTRACT(MONTH FROM CURRENT_DATE + INTERVAL '1 month')::INTEGER
    );
    $$
);

-- Schedule old partition cleanup (6-month retention)
SELECT cron.schedule(
    'cleanup-old-partitions',
    '0 2 1 * *', -- Run on 1st of each month
    $$
    SELECT drop_old_partitions('ecommerce_order', 6);
    SELECT drop_old_partitions('ecommerce_sync_log', 3);
    $$
);
```

---

## 9. Security Configuration

### 9.1 Row-Level Security (RLS)

```sql
-- Enable RLS on sensitive tables
ALTER TABLE ecommerce_customer_profile ENABLE ROW LEVEL SECURITY;

-- Policy: Users can only view their own profile
CREATE POLICY customer_profile_own_data ON ecommerce_customer_profile
    FOR SELECT
    USING (partner_id = current_setting('app.current_partner_id')::INTEGER);

-- Policy: Admin can view all
CREATE POLICY customer_profile_admin ON ecommerce_customer_profile
    FOR ALL
    TO sd_admin
    USING (true);
```

### 9.2 Data Encryption

```sql
-- Use pgcrypto for sensitive data
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Function to encrypt API keys
CREATE OR REPLACE FUNCTION encrypt_api_key(p_plain_text TEXT, p_key TEXT)
RETURNS TEXT AS $$
BEGIN
    RETURN encode(
        pgp_sym_encrypt(
            p_plain_text::BYTEA,
            p_key
        ),
        'base64'
    );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Function to decrypt API keys
CREATE OR REPLACE FUNCTION decrypt_api_key(p_encrypted_text TEXT, p_key TEXT)
RETURNS TEXT AS $$
BEGIN
    RETURN pgp_sym_decrypt(
        decode(p_encrypted_text, 'base64'),
        p_key
    )::TEXT;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;
```

---

## 10. Best Practices

### 10.1 Development Guidelines

1. **Always use parameterized queries** - Prevent SQL injection
2. **Index foreign key columns** - Improve join performance
3. **Use appropriate data types** - BIGINT for IDs, DECIMAL for money
4. **Partition large tables** - Orders and logs by date
5. **Regular VACUUM and ANALYZE** - Maintain table statistics

### 10.2 Performance Checklist

- [ ] All foreign keys have indexes
- [ ] Frequently queried columns are indexed
- [ ] Partial indexes for filtered queries
- [ ] Partition pruning enabled
- [ ] Connection pooling configured
- [ ] Query timeout configured
- [ ] Slow query logging enabled

### 10.3 Maintenance Schedule

| Task | Frequency | Command |
|------|-----------|---------|
| VACUUM ANALYZE | Daily | `VACUUM ANALYZE;` |
| REINDEX | Weekly | `REINDEX DATABASE;` |
| Check bloat | Weekly | `SELECT * FROM pgstattuple;` |
| Partition creation | Monthly | Automated |
| Old partition cleanup | Monthly | Automated |
| Backup test | Weekly | Restore test |

---

## 11. Troubleshooting

### 11.1 Common Issues

| Issue | Symptom | Solution |
|-------|---------|----------|
| Connection limit exceeded | "too many connections" | Increase max_connections or add PgBouncer |
| Slow queries | Query time > 1s | Check indexes, run ANALYZE, check query plan |
| Disk space full | Write failures | Archive logs, check partition cleanup |
| Lock contention | Timeout errors | Review transaction duration, add NOWAIT hints |
| Replication lag | Stale data | Check network, increase max_wal_size |

### 11.2 Diagnostic Queries

```sql
-- Check active connections
SELECT datname, usename, state, count(*) 
FROM pg_stat_activity 
GROUP BY datname, usename, state;

-- Find long-running queries
SELECT pid, usename, query_start, query 
FROM pg_stat_activity 
WHERE state = 'active' 
AND query_start < NOW() - INTERVAL '5 minutes';

-- Check table sizes
SELECT schemaname, tablename, 
       pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables 
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;

-- Check index usage
SELECT schemaname, tablename, indexname, idx_scan, idx_tup_read
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC;
```

---

## Appendix A: Complete Table List

### Odoo Core Tables (Selected)
- res_partner, res_users, res_company
- product_template, product_product, product_category
- sale_order, sale_order_line
- stock_quant, stock_move, stock_warehouse
- account_move, account_move_line

### E-Commerce Custom Tables
1. ecommerce_channel
2. ecommerce_product_mapping
3. ecommerce_order
4. ecommerce_order_line
5. ecommerce_sync_log
6. ecommerce_customer_profile
7. ecommerce_stock_buffer
8. ecommerce_promotion
9. ecommerce_cart_abandonment
10. ecommerce_review
11. ecommerce_coupon_usage
12. ecommerce_webhook_log
13. ecommerce_delivery_zone
14. ecommerce_payment_transaction
15. ecommerce_notification_queue

---

**Document End**

*This document should be reviewed and updated whenever database schema changes occur.*
