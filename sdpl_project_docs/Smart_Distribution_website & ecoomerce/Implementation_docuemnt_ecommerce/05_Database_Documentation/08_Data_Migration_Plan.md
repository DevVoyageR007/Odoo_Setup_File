# Data Migration Plan

**Document ID:** DB-008  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Plan | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Migration Scope](#2-migration-scope)
3. [Pre-Migration Activities](#3-pre-migration-activities)
4. [Migration Strategy](#4-migration-strategy)
5. [Migration Execution](#5-migration-execution)
6. [Post-Migration Activities](#6-post-migration-activities)
7. [Rollback Plan](#7-rollback-plan)
8. [Risk Management](#8-risk-management)
9. [Migration Schedule](#9-migration-schedule)

---

## 1. Executive Summary

### 1.1 Purpose
This document outlines the comprehensive data migration plan for transitioning data from existing systems to the Smart Distribution E-Commerce platform, including ERP integration and multi-channel marketplace data synchronization.

### 1.2 Migration Objectives

| Objective | Target |
|-----------|--------|
| Zero Data Loss | 100% data integrity |
| Downtime | < 4 hours for cutover |
| Data Accuracy | > 99.9% accuracy post-migration |
| Rollback Capability | < 30 minutes to previous state |

### 1.3 Migration Scope Summary

| Data Category | Source | Records | Priority |
|---------------|--------|---------|----------|
| Products | Odoo ERP | 500+ SKUs | Critical |
| Customers | Odoo + Marketplaces | 50,000+ | Critical |
| Orders | Multi-channel | 100,000+ | Critical |
| Inventory | Odoo Stock | Real-time | Critical |
| Channel Configs | Manual/API | 4 channels | High |
| Historical Data | Archives | 2 years | Medium |

---

## 2. Migration Scope

### 2.1 Data Sources

```
┌──────────────────────────────────────────────────────────────────────┐
│                     DATA MIGRATION SOURCES                            │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐          │
│  │   Odoo 19 CE   │  │  Marketplaces  │  │ Legacy Systems │          │
│  │     ERP        │  │                │  │                │          │
│  ├────────────────┤  ├────────────────┤  ├────────────────┤          │
│  │ • Products     │  │ • Rokomari     │  │ • Excel Files  │          │
│  │ • Customers    │  │ • Foodpanda    │  │ • CSV Exports  │          │
│  │ • Inventory    │  │ • Othoba       │  │ • Old DB       │          │
│  │ • Categories   │  │ • Chaldal      │  │                │          │
│  │ • Prices       │  │                │  │                │          │
│  └───────┬────────┘  └───────┬────────┘  └───────┬────────┘          │
│          │                   │                   │                    │
│          └───────────────────┼───────────────────┘                    │
│                              │                                        │
│                              ▼                                        │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │           Smart Distribution E-Commerce Platform                │ │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐           │ │
│  │  │   PostgreSQL │ │    Redis     │ │ ElasticSearch│           │ │
│  │  │  (Primary)   │  │  (Cache)     │  │  (Search)    │           │ │
│  │  └──────────────┘ └──────────────┘ └──────────────┘           │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

### 2.2 Migration Data Matrix

| Entity | Source Table | Target Table | Volume | Transform |
|--------|--------------|--------------|--------|-----------|
| Products | product_template | product_template | 500 | Minimal |
| Product Variants | product_product | product_product | 1,000 | Minimal |
| Categories | product_category | product_category | 20 | Minimal |
| Customers | res_partner | res_partner + ecommerce_customer_profile | 50,000 | Moderate |
| Orders | External APIs | ecommerce_order | 100,000 | Complex |
| Order Lines | External APIs | ecommerce_order_line | 500,000 | Complex |
| Inventory | stock_quant | stock_quant + ecommerce_stock_buffer | 10,000 | Moderate |
| Channels | Manual | ecommerce_channel | 4 | Manual |
| Mappings | Manual/API | ecommerce_product_mapping | 2,000 | Complex |

---

## 3. Pre-Migration Activities

### 3.1 Data Quality Assessment

```python
# data_quality_check.py
"""
Pre-migration data quality assessment script
"""
import psycopg2
import pandas as pd
from datetime import datetime

def assess_data_quality():
    conn = psycopg2.connect(
        host="localhost",
        database="smart_distribution_prod",
        user="sd_ecommerce",
        password="password"
    )
    
    quality_report = {}
    
    # 1. Product Data Quality
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            COUNT(*) as total_products,
            COUNT(*) FILTER (WHERE default_code IS NULL) as missing_sku,
            COUNT(*) FILTER (WHERE list_price IS NULL OR list_price <= 0) as invalid_price,
            COUNT(*) FILTER (WHERE categ_id IS NULL) as missing_category
        FROM product_template
        WHERE active = TRUE;
    """)
    result = cursor.fetchone()
    quality_report['products'] = {
        'total': result[0],
        'missing_sku': result[1],
        'invalid_price': result[2],
        'missing_category': result[3],
        'quality_score': round(
            (result[0] - result[1] - result[2] - result[3]) / result[0] * 100, 2
        )
    }
    
    # 2. Customer Data Quality
    cursor.execute("""
        SELECT 
            COUNT(*) as total_customers,
            COUNT(*) FILTER (WHERE phone IS NULL AND mobile IS NULL) as missing_phone,
            COUNT(*) FILTER (WHERE email IS NULL) as missing_email,
            COUNT(*) FILTER (WHERE name IS NULL OR name = '') as missing_name
        FROM res_partner
        WHERE customer_rank > 0;
    """)
    result = cursor.fetchone()
    quality_report['customers'] = {
        'total': result[0],
        'missing_phone': result[1],
        'missing_email': result[2],
        'missing_name': result[3],
        'quality_score': round(
            (result[0] - result[1] - result[2] - result[3]) / result[0] * 100, 2
        )
    }
    
    # 3. Generate report
    report_file = f"/tmp/data_quality_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_file, 'w') as f:
        json.dump(quality_report, f, indent=2)
    
    print(f"Data quality report saved to: {report_file}")
    return quality_report

if __name__ == "__main__":
    assess_data_quality()
```

### 3.2 Data Cleansing

```sql
-- Data cleansing scripts to run before migration

-- 1. Standardize phone numbers
UPDATE res_partner 
SET phone = regexp_replace(phone, '[^0-9]', '', 'g')
WHERE phone IS NOT NULL;

-- Add +88 prefix for Bangladesh numbers
UPDATE res_partner 
SET phone = '+88' || phone
WHERE phone IS NOT NULL 
AND phone NOT LIKE '+%'
AND LENGTH(phone) = 11;

-- 2. Remove duplicate customers by phone
WITH duplicates AS (
    SELECT phone, MIN(id) as keep_id
    FROM res_partner
    WHERE phone IS NOT NULL
    GROUP BY phone
    HAVING COUNT(*) > 1
)
UPDATE res_partner rp
SET active = FALSE
FROM duplicates d
WHERE rp.phone = d.phone
AND rp.id != d.keep_id;

-- 3. Clean product SKUs
UPDATE product_template
SET default_code = UPPER(TRIM(default_code))
WHERE default_code IS NOT NULL;

-- 4. Fix product prices
UPDATE product_template
SET list_price = 0
WHERE list_price IS NULL OR list_price < 0;

-- 5. Standardize email addresses
UPDATE res_partner
SET email = LOWER(TRIM(email))
WHERE email IS NOT NULL;
```

### 3.3 Environment Preparation

```bash
#!/bin/bash
# pre_migration_setup.sh

echo "Pre-migration environment setup..."

# 1. Create migration schema
sudo -u postgres psql -d smart_distribution_prod << 'EOF'
CREATE SCHEMA IF NOT EXISTS migration;

-- Migration tracking table
CREATE TABLE IF NOT EXISTS migration.migration_log (
    id SERIAL PRIMARY KEY,
    migration_name VARCHAR(100) NOT NULL,
    entity_type VARCHAR(50) NOT NULL,
    source_count INTEGER,
    target_count INTEGER,
    success_count INTEGER,
    error_count INTEGER,
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    status VARCHAR(20) DEFAULT 'pending',
    error_log TEXT,
    executed_by VARCHAR(100)
);

-- Migration validation table
CREATE TABLE IF NOT EXISTS migration.validation_results (
    id SERIAL PRIMARY KEY,
    migration_id INTEGER REFERENCES migration.migration_log(id),
    validation_type VARCHAR(100),
    expected_value INTEGER,
    actual_value INTEGER,
    passed BOOLEAN,
    details TEXT,
    validated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
EOF

# 2. Backup current database
echo "Creating pre-migration backup..."
mkdir -p /backup/migration
sudo -u postgres pg_dump -Fc smart_distribution_prod > /backup/migration/pre_migration_$(date +%Y%m%d_%H%M%S).dump

# 3. Disable triggers temporarily
echo "Preparing database for migration..."
sudo -u postgres psql -d smart_distribution_prod << 'EOF'
-- Disable triggers that might interfere with migration
ALTER TABLE ecommerce_order DISABLE TRIGGER ALL;
ALTER TABLE ecommerce_order_line DISABLE TRIGGER ALL;
ALTER TABLE ecommerce_product_mapping DISABLE TRIGGER ALL;
EOF

echo "Pre-migration setup complete!"
```

---

## 4. Migration Strategy

### 4.1 Migration Approaches

| Approach | Use Case | Pros | Cons |
|----------|----------|------|------|
| **Bulk Import** | Initial data load | Fast, efficient | Requires downtime |
| **Incremental Sync** | Ongoing synchronization | No downtime | Complex conflict handling |
| **API Integration** | Real-time marketplace data | Always current | Rate limits, latency |
| **ETL Pipeline** | Complex transformations | Flexible | Development time |

### 4.2 Phased Migration Strategy

```
┌──────────────────────────────────────────────────────────────────────┐
│                    MIGRATION PHASES                                   │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Phase 1: Foundation (Week 1)                                        │
│  ├─── Products and Categories                                        │
│  ├─── Pricing Information                                            │
│  └─── Inventory Initial Load                                         │
│                                                                       │
│  Phase 2: Customers (Week 2)                                         │
│  ├─── Customer Master Data                                           │
│  ├─── Address Information                                            │
│  └─── Customer Segmentation                                          │
│                                                                       │
│  Phase 3: Historical Orders (Week 3)                                 │
│  ├─── Order Header Import                                            │
│  ├─── Order Line Import                                              │
│  └─── Payment Information                                            │
│                                                                       │
│  Phase 4: Channel Integration (Week 4)                               │
│  ├─── Channel Configuration                                          │
│  ├─── Product Mappings                                               │
│  └─── Real-time Sync Setup                                           │
│                                                                       │
│  Phase 5: Go-Live (Week 5)                                           │
│  ├─── Delta Sync                                                      │
│  ├─── Validation                                                      │
│  └─── Cutover                                                         │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

### 4.3 ETL Pipeline Architecture

```python
# etl_pipeline.py
"""
ETL Pipeline for Smart Distribution E-Commerce Migration
"""
import pandas as pd
import psycopg2
from psycopg2.extras import execute_batch
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ETLPipeline:
    def __init__(self, source_config, target_config):
        self.source_conn = psycopg2.connect(**source_config)
        self.target_conn = psycopg2.connect(**target_config)
        self.migration_id = None
        
    def start_migration(self, migration_name, entity_type):
        """Record migration start"""
        cursor = self.target_conn.cursor()
        cursor.execute("""
            INSERT INTO migration.migration_log 
            (migration_name, entity_type, started_at, status, executed_by)
            VALUES (%s, %s, NOW(), 'running', CURRENT_USER)
            RETURNING id;
        """, (migration_name, entity_type))
        self.migration_id = cursor.fetchone()[0]
        self.target_conn.commit()
        logger.info(f"Started migration {migration_name} with ID {self.migration_id}")
        
    def extract(self, query, params=None):
        """Extract data from source"""
        logger.info(f"Extracting data with query: {query[:100]}...")
        return pd.read_sql(query, self.source_conn, params=params)
    
    def transform(self, df, transformations):
        """Apply transformations to data"""
        logger.info(f"Transforming {len(df)} records...")
        for column, transform_func in transformations.items():
            if column in df.columns:
                df[column] = df[column].apply(transform_func)
        return df
    
    def load(self, df, table_name, columns, batch_size=1000):
        """Load data to target in batches"""
        logger.info(f"Loading {len(df)} records to {table_name}...")
        
        cursor = self.target_conn.cursor()
        
        # Prepare insert query
        placeholders = ','.join(['%s'] * len(columns))
        query = f"INSERT INTO {table_name} ({','.join(columns)}) VALUES ({placeholders})"
        
        # Batch insert
        records = df[columns].values.tolist()
        success_count = 0
        error_count = 0
        
        for i in range(0, len(records), batch_size):
            batch = records[i:i+batch_size]
            try:
                execute_batch(cursor, query, batch)
                self.target_conn.commit()
                success_count += len(batch)
            except Exception as e:
                logger.error(f"Batch insert error: {e}")
                error_count += len(batch)
                self.target_conn.rollback()
        
        # Update migration log
        cursor.execute("""
            UPDATE migration.migration_log 
            SET target_count = %s, success_count = %s, error_count = %s
            WHERE id = %s;
        """, (len(df), success_count, error_count, self.migration_id))
        self.target_conn.commit()
        
        logger.info(f"Load complete: {success_count} success, {error_count} errors")
        return success_count, error_count
    
    def complete_migration(self, status='completed', error_log=None):
        """Record migration completion"""
        cursor = self.target_conn.cursor()
        cursor.execute("""
            UPDATE migration.migration_log 
            SET completed_at = NOW(), status = %s, error_log = %s
            WHERE id = %s;
        """, (status, error_log, self.migration_id))
        self.target_conn.commit()
        logger.info(f"Migration {self.migration_id} completed with status: {status}")

# Example usage
if __name__ == "__main__":
    source_config = {
        'host': 'erp-source.smartdist.local',
        'database': 'smart_distribution_prod',
        'user': 'migration_user',
        'password': 'secure_password'
    }
    
    target_config = {
        'host': 'localhost',
        'database': 'smart_distribution_prod',
        'user': 'sd_ecommerce',
        'password': 'secure_password'
    }
    
    pipeline = ETLPipeline(source_config, target_config)
    
    # Migrate products
    pipeline.start_migration('product_migration', 'product_template')
    df = pipeline.extract("SELECT * FROM product_template WHERE active = TRUE")
    
    transformations = {
        'name': lambda x: x.strip() if x else x,
        'default_code': lambda x: x.upper() if x else x,
        'list_price': lambda x: float(x) if x else 0.0
    }
    
    df = pipeline.transform(df, transformations)
    columns = ['id', 'name', 'default_code', 'categ_id', 'list_price', 'standard_price']
    pipeline.load(df, 'product_template', columns)
    pipeline.complete_migration()
```

---

## 5. Migration Execution

### 5.1 Product Migration Script

```sql
-- migrate_products.sql
-- Phase 1: Product and Category Migration

BEGIN;

-- Log migration start
INSERT INTO migration.migration_log (migration_name, entity_type, started_at, status)
VALUES ('product_category_migration', 'product_category', NOW(), 'running')
RETURNING id INTO @migration_id;

-- Migrate categories
INSERT INTO product_category (id, name, parent_id, complete_name)
SELECT id, name, parent_id, complete_name
FROM source_db.product_category
WHERE id NOT IN (SELECT id FROM product_category);

-- Get count
SELECT COUNT(*) INTO @category_count FROM product_category;

-- Migrate products
INSERT INTO product_template (
    id, name, default_code, categ_id, list_price, 
    standard_price, type, sale_ok, purchase_ok,
    website_published, description_sale, active
)
SELECT 
    id, 
    TRIM(name),
    UPPER(TRIM(default_code)),
    categ_id,
    COALESCE(list_price, 0),
    COALESCE(standard_price, 0),
    COALESCE(type, 'product'),
    COALESCE(sale_ok, TRUE),
    COALESCE(purchase_ok, TRUE),
    TRUE, -- website_published
    description_sale,
    COALESCE(active, TRUE)
FROM source_db.product_template
WHERE active = TRUE
AND id NOT IN (SELECT id FROM product_template);

-- Get count
SELECT COUNT(*) INTO @product_count FROM product_template;

-- Update migration log
UPDATE migration.migration_log 
SET 
    completed_at = NOW(),
    status = 'completed',
    source_count = (SELECT COUNT(*) FROM source_db.product_template WHERE active = TRUE),
    target_count = @product_count
WHERE id = @migration_id;

COMMIT;
```

### 5.2 Customer Migration Script

```python
# migrate_customers.py
"""
Customer migration with phone number deduplication
"""
import psycopg2
import re
from fuzzywuzzy import fuzz

def normalize_phone(phone):
    """Normalize Bangladesh phone numbers"""
    if not phone:
        return None
    # Remove all non-numeric characters
    phone = re.sub(r'[^0-9]', '', str(phone))
    # Add +88 prefix if missing
    if len(phone) == 11 and phone.startswith('01'):
        phone = '+88' + phone
    elif len(phone) == 13 and phone.startswith('880'):
        phone = '+' + phone
    return phone

def find_duplicate_customers(conn, threshold=90):
    """Find potential duplicate customers using fuzzy matching"""
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, phone, email
        FROM res_partner
        WHERE customer_rank > 0 AND active = TRUE
    """)
    
    customers = cursor.fetchall()
    duplicates = []
    
    for i, (id1, name1, phone1, email1) in enumerate(customers):
        for id2, name2, phone2, email2 in customers[i+1:]:
            # Check phone match
            if phone1 and phone2 and normalize_phone(phone1) == normalize_phone(phone2):
                duplicates.append((id1, id2, 'phone'))
                continue
            
            # Check email match
            if email1 and email2 and email1.lower() == email2.lower():
                duplicates.append((id1, id2, 'email'))
                continue
            
            # Fuzzy name match (if same phone area)
            if fuzz.ratio(name1.lower(), name2.lower()) > threshold:
                duplicates.append((id1, id2, 'name_similarity'))
    
    return duplicates

def migrate_customers(source_conn, target_conn):
    """Migrate customers with deduplication"""
    source_cursor = source_conn.cursor()
    target_cursor = target_conn.cursor()
    
    # Fetch customers from source
    source_cursor.execute("""
        SELECT 
            id, name, street, street2, city, zip,
            country_id, phone, mobile, email,
            customer_rank, create_date
        FROM res_partner
        WHERE customer_rank > 0 OR EXISTS (
            SELECT 1 FROM sale_order WHERE partner_id = res_partner.id
        )
    """)
    
    customers = source_cursor.fetchall()
    migrated = 0
    skipped = 0
    
    for customer in customers:
        (id, name, street, street2, city, zip_code,
         country_id, phone, mobile, email, 
         customer_rank, create_date) = customer
        
        # Normalize phone
        phone = normalize_phone(phone)
        mobile = normalize_phone(mobile)
        
        # Check if customer already exists by phone
        if phone:
            target_cursor.execute(
                "SELECT id FROM res_partner WHERE phone = %s",
                (phone,)
            )
            if target_cursor.fetchone():
                skipped += 1
                continue
        
        # Insert customer
        try:
            target_cursor.execute("""
                INSERT INTO res_partner (
                    id, name, street, street2, city, zip,
                    country_id, phone, mobile, email,
                    customer_rank, create_date, active
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE)
                ON CONFLICT (id) DO UPDATE SET
                    name = EXCLUDED.name,
                    phone = EXCLUDED.phone,
                    customer_rank = EXCLUDED.customer_rank
            """, (id, name, street, street2, city, zip_code,
                  country_id, phone, mobile, email,
                  customer_rank, create_date))
            migrated += 1
        except Exception as e:
            print(f"Error migrating customer {id}: {e}")
            skipped += 1
    
    target_conn.commit()
    print(f"Migrated: {migrated}, Skipped: {skipped}")
    return migrated, skipped
```

### 5.3 Order Migration Script

```python
# migrate_orders.py
"""
Historical order migration from marketplace APIs
"""
import requests
import psycopg2
from datetime import datetime, timedelta

class MarketplaceOrderImporter:
    def __init__(self, db_config):
        self.conn = psycopg2.connect(**db_config)
        
    def import_rokomari_orders(self, api_key, start_date, end_date):
        """Import orders from Rokomari API"""
        url = "https://api.rokomari.com/v1/orders"
        headers = {"Authorization": f"Bearer {api_key}"}
        
        cursor = self.conn.cursor()
        page = 1
        total_imported = 0
        
        while True:
            params = {
                "start_date": start_date.strftime("%Y-%m-%d"),
                "end_date": end_date.strftime("%Y-%m-%d"),
                "page": page,
                "per_page": 100
            }
            
            response = requests.get(url, headers=headers, params=params)
            data = response.json()
            
            if not data.get("orders"):
                break
            
            for order in data["orders"]:
                # Check if order already exists
                cursor.execute(
                    "SELECT id FROM ecommerce_order WHERE external_order_id = %s AND channel_id = 1",
                    (order["order_id"],)
                )
                if cursor.fetchone():
                    continue
                
                # Insert order
                cursor.execute("""
                    INSERT INTO ecommerce_order (
                        channel_id, external_order_id, external_order_number,
                        customer_name, customer_phone, customer_email,
                        delivery_address, delivery_city, delivery_postal_code,
                        order_date, total_amount, currency, payment_method,
                        payment_status, import_status, created_at
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                    RETURNING id
                """, (
                    1,  # Rokomari channel_id
                    order["order_id"],
                    order["order_number"],
                    order["customer_name"],
                    order["customer_phone"],
                    order.get("customer_email"),
                    order["shipping_address"],
                    order["city"],
                    order.get("postal_code"),
                    order["order_date"],
                    order["total_amount"],
                    order.get("currency", "BDT"),
                    order.get("payment_method"),
                    order.get("payment_status", "completed"),
                    "completed"
                ))
                
                order_id = cursor.fetchone()[0]
                
                # Insert order lines
                for line in order.get("items", []):
                    cursor.execute("""
                        INSERT INTO ecommerce_order_line (
                            ecommerce_order_id, external_product_id,
                            external_product_name, quantity, unit_price, line_total
                        ) VALUES (%s, %s, %s, %s, %s, %s)
                    """, (
                        order_id,
                        line["product_id"],
                        line["product_name"],
                        line["quantity"],
                        line["unit_price"],
                        line["total"]
                    ))
                
                total_imported += 1
            
            self.conn.commit()
            page += 1
            
            if page > data.get("total_pages", 1):
                break
        
        print(f"Imported {total_imported} orders from Rokomari")
        return total_imported
```

---

## 6. Post-Migration Activities

### 6.1 Data Validation

```sql
-- post_migration_validation.sql

-- Validate product migration
SELECT 
    'Products' as entity,
    COUNT(*) as count,
    COUNT(*) FILTER (WHERE default_code IS NULL) as missing_sku,
    COUNT(*) FILTER (WHERE list_price IS NULL OR list_price = 0) as zero_price
FROM product_template
WHERE active = TRUE;

-- Validate customer migration
SELECT 
    'Customers' as entity,
    COUNT(*) as count,
    COUNT(*) FILTER (WHERE phone IS NULL) as missing_phone,
    COUNT(*) FILTER (WHERE email IS NULL) as missing_email
FROM res_partner
WHERE customer_rank > 0 AND active = TRUE;

-- Validate order migration by channel
SELECT 
    c.name as channel,
    COUNT(*) as order_count,
    MIN(eo.order_date) as earliest_order,
    MAX(eo.order_date) as latest_order,
    SUM(eo.total_amount) as total_revenue
FROM ecommerce_order eo
JOIN ecommerce_channel c ON eo.channel_id = c.id
GROUP BY c.name
ORDER BY order_count DESC;

-- Check for orphaned records
SELECT 'Orphaned Order Lines' as check_type, COUNT(*) as count
FROM ecommerce_order_line eol
WHERE NOT EXISTS (SELECT 1 FROM ecommerce_order eo WHERE eo.id = eol.ecommerce_order_id);

-- Check data consistency
SELECT 
    'Order Amount Mismatch' as check_type,
    COUNT(*) as count
FROM ecommerce_order eo
WHERE eo.total_amount != (
    SELECT COALESCE(SUM(line_total), 0) 
    FROM ecommerce_order_line 
    WHERE ecommerce_order_id = eo.id
);
```

### 6.2 Re-enable Triggers and Constraints

```sql
-- Re-enable all triggers
ALTER TABLE ecommerce_order ENABLE TRIGGER ALL;
ALTER TABLE ecommerce_order_line ENABLE TRIGGER ALL;
ALTER TABLE ecommerce_product_mapping ENABLE TRIGGER ALL;

-- Rebuild indexes
REINDEX INDEX CONCURRENTLY idx_ecommerce_order_customer_phone;
REINDEX INDEX CONCURRENTLY idx_ecommerce_product_mapping_channel;

-- Update statistics
ANALYZE ecommerce_order;
ANALYZE ecommerce_order_line;
ANALYZE ecommerce_product_mapping;
```

---

## 7. Rollback Plan

### 7.1 Rollback Procedures

```bash
#!/bin/bash
# rollback_migration.sh

MIGRATION_ID="${1}"
BACKUP_FILE="${2:-/backup/migration/pre_migration_latest.dump}"

echo "Initiating rollback for migration ${MIGRATION_ID}"
echo "Using backup: ${BACKUP_FILE}"

# Confirm rollback
read -p "Are you sure? This will restore the database to pre-migration state. (yes/no): " CONFIRM
if [ "${CONFIRM}" != "yes" ]; then
    echo "Rollback cancelled"
    exit 0
fi

# Stop applications
sudo systemctl stop odoo
sudo systemctl stop pgbouncer

# Restore from backup
echo "Restoring database from backup..."
sudo -u postgres pg_restore \
    --dbname=smart_distribution_prod \
    --clean \
    --if-exists \
    --verbose \
    "${BACKUP_FILE}"

# Restart applications
sudo systemctl start pgbouncer
sudo systemctl start odoo

echo "Rollback completed"
```

---

## 8. Risk Management

### 8.1 Risk Register

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Data corruption | Low | Critical | Full backup before migration, validation scripts |
| Extended downtime | Medium | High | Parallel migration, incremental approach |
| API rate limiting | Medium | Medium | Throttling, retry logic, batch processing |
| Data inconsistency | Medium | High | Validation scripts, checksums, reconciliation |
| Performance degradation | Low | Medium | Off-peak migration, resource monitoring |

### 8.2 Contingency Plans

- **Partial Migration Failure:** Skip failed records, log for manual review
- **API Unavailable:** Queue for retry, use cached data
- **Performance Issues:** Reduce batch sizes, add delays between batches
- **Disk Space Issues:** Monitor continuously, archive old data first

---

## 9. Migration Schedule

### 9.1 Timeline

| Week | Activity | Duration | Owner |
|------|----------|----------|-------|
| 1 | Data quality assessment | 3 days | DBA |
| 1 | Data cleansing | 2 days | DBA |
| 2 | Products & Categories migration | 2 days | DBA |
| 2 | Customer migration | 3 days | DBA |
| 3 | Historical order import | 5 days | DBA |
| 4 | Channel configuration | 2 days | Dev |
| 4 | Product mapping | 3 days | DBA |
| 5 | Validation & testing | 3 days | QA |
| 5 | Go-live & cutover | 1 day | All |

### 9.2 Cutover Checklist

- [ ] Pre-migration backup verified
- [ ] All stakeholders notified
- [ ] Downtime window confirmed
- [ ] Rollback plan tested
- [ ] Migration scripts validated
- [ ] Post-migration validation ready
- [ ] Support team on standby

---

**Document End**
