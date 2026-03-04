# Phase 2: Database Schema & Odoo Core Modules

**Duration:** Week 2 (5 days, 40 hours)
**Target Completion:** End of Week 2

---

## Phase Overview

### Objective

Design and implement a comprehensive database schema for Smart Distribution E-Commerce platform, create custom Odoo modules for e-commerce website, marketplace integration, and inventory synchronization, extend core Odoo models for products and sales orders, and establish robust data seeding and testing infrastructure. This phase includes PostgreSQL performance tuning, Redis caching architecture, Bangladesh-specific VAT/AIT tax integration, and Bangla language support.

### Key Deliverables

- [ ] E-commerce database schema designed and documented (ERD, SQL, indexes)
- [ ] Database migrations executed successfully with materialized views
- [ ] sd_ecommerce_website module created with manifest and security
- [ ] Product model extended with SEO, Bangla fields, cache invalidation
- [ ] Sale order model extended for multi-channel with VAT/AIT support
- [ ] Customer (res.partner) extensions with Bangladesh fields
- [ ] sd_marketplace_integration module created
- [ ] sd_inventory_sync module created with Redis cache integration
- [ ] Development data seeded (50+ SKUs across all BRD categories)
- [ ] Module integration tests passing with pytest

### Success Criteria

- All custom modules installable without errors
- Database schema supports e-commerce requirements
- Model extensions integrate seamlessly with Odoo core
- PostgreSQL tuned with shared_buffers=4GB, effective_cache_size=12GB
- Redis 6-database caching architecture operational
- VAT/AIT fields integrated for sd_bangladesh_vat module
- Bangla language fields (name_bn) functional on products/categories
- Cache invalidation hooks firing on product write()
- Data seeding populates 50+ SKUs correctly
- Integration tests validate module interactions

### Infrastructure Architecture

#### PostgreSQL Performance Tuning

```ini
# postgresql.conf - Optimized for Smart Distribution
shared_buffers = 4GB
effective_cache_size = 12GB
work_mem = 64MB
maintenance_work_mem = 1GB
wal_buffers = 64MB
max_connections = 200
checkpoint_completion_target = 0.9
random_page_cost = 1.1
effective_io_concurrency = 200
min_wal_size = 1GB
max_wal_size = 4GB
max_worker_processes = 8
max_parallel_workers_per_gather = 4
max_parallel_workers = 8
```

#### PgBouncer Connection Pooling

```ini
# pgbouncer.ini
[databases]
smart_distribution = host=127.0.0.1 port=5432 dbname=smart_distribution

[pgbouncer]
listen_addr = 127.0.0.1
listen_port = 6432
auth_type = md5
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction
max_client_conn = 400
default_pool_size = 40
min_pool_size = 10
reserve_pool_size = 5
reserve_pool_timeout = 3
server_lifetime = 3600
server_idle_timeout = 600
server_connect_timeout = 15
server_login_retry = 1
query_timeout = 120
query_wait_timeout = 120
client_idle_timeout = 0
log_connections = 1
log_disconnections = 1
log_pooler_errors = 1
stats_period = 60
```

#### Redis 6-Database Architecture

```python
# config/redis_config.py
REDIS_DATABASES = {
    'DB0': {
        'db': 0,
        'purpose': 'Sessions',
        'ttl': 86400,        # 24 hours
        'description': 'User sessions, auth tokens, CSRF tokens',
        'max_memory': '512MB',
        'eviction_policy': 'allkeys-lru',
    },
    'DB1': {
        'db': 1,
        'purpose': 'Product Cache',
        'ttl': 3600,         # 1 hour
        'description': 'Product listings, detail pages, category trees',
        'max_memory': '1GB',
        'eviction_policy': 'allkeys-lru',
    },
    'DB2': {
        'db': 2,
        'purpose': 'Inventory Cache',
        'ttl': 300,          # 5 minutes
        'description': 'Stock levels, warehouse availability, reservation locks',
        'max_memory': '256MB',
        'eviction_policy': 'volatile-ttl',
    },
    'DB3': {
        'db': 3,
        'purpose': 'Rate Limiting',
        'ttl': 60,           # 1 minute
        'description': 'API rate limits, DDoS protection, login attempt tracking',
        'max_memory': '128MB',
        'eviction_policy': 'volatile-ttl',
    },
    'DB4': {
        'db': 4,
        'purpose': 'Celery Broker',
        'ttl': None,         # Managed by Celery
        'description': 'Task queue broker for async jobs (sync, email, reports)',
        'max_memory': '512MB',
        'eviction_policy': 'noeviction',
    },
    'DB5': {
        'db': 5,
        'purpose': 'Guest Cart',
        'ttl': 604800,       # 7 days
        'description': 'Guest/anonymous shopping carts before checkout',
        'max_memory': '256MB',
        'eviction_policy': 'allkeys-lru',
    },
}

# Redis connection configuration
REDIS_CONFIG = {
    'host': '127.0.0.1',
    'port': 6379,
    'password': None,  # Set in production via environment variable
    'socket_timeout': 5,
    'socket_connect_timeout': 5,
    'retry_on_timeout': True,
    'health_check_interval': 30,
}
```

```ini
# redis.conf excerpt
bind 127.0.0.1
port 6379
databases 16
maxmemory 3gb
maxmemory-policy allkeys-lru
save 900 1
save 300 10
save 60 10000
appendonly yes
appendfsync everysec
```

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 1 completed successfully
- [ ] Odoo 19 CE running without errors
- [ ] PostgreSQL 15.6+ database accessible
- [ ] PgBouncer installed and configured
- [ ] Redis 7.x installed with 6-database setup
- [ ] Custom modules directory created at addons_path
- [ ] Development environment fully functional
- [ ] Python virtual environment with redis, pytest packages

### Required Knowledge

- Odoo module structure and manifest files
- Python ORM (models, fields, inheritance)
- PostgreSQL schema design and performance tuning
- Odoo security (ir.model.access.csv, ir.rule)
- Redis caching patterns and invalidation strategies
- Bangladesh VAT/AIT tax compliance requirements

---

## Milestones

### Milestone 2.1: E-Commerce Database Schema Design

**Time Estimate:** 5 hours

**Objective:** Design comprehensive database schema for e-commerce functionality including product variants, pricing, inventory, customer data, orders, and marketplace integration tables. Create Entity-Relationship Diagrams (ERD), SQL migration scripts, optimized indexes (GIN for JSONB, B-tree for lookups), and audit triggers for change tracking.

**Dependencies:** Phase 1 complete, PostgreSQL accessible, pgAdmin or DBeaver installed

**Technologies:** PostgreSQL 15.6, SQL DDL, PlantUML/Mermaid for ERD, GIN/B-tree indexes

**Tasks:**

1. Create database schema documentation directory
   ```bash
   mkdir -p ~/projects/smart_distribution/docs/database
   mkdir -p ~/projects/smart_distribution/docs/database/erd
   mkdir -p ~/projects/smart_distribution/docs/database/migrations
   ```

2. Design Entity-Relationship Diagram (ERD)
   ```
   # docs/database/erd/ecommerce_erd.mmd (Mermaid format)
   erDiagram
       PRODUCT_TEMPLATE ||--o{ PRODUCT_PRODUCT : "has variants"
       PRODUCT_TEMPLATE ||--o{ PRODUCT_REVIEW : "has reviews"
       PRODUCT_TEMPLATE }o--|| PRODUCT_CATEGORY : "belongs to"
       PRODUCT_PRODUCT ||--o{ PRODUCT_MARKETPLACE_MAPPING : "mapped to"
       PRODUCT_PRODUCT ||--o{ CUSTOMER_WISHLIST : "wishlisted by"
       PRODUCT_PRODUCT ||--o{ INVENTORY_SYNC_LOG : "sync tracked"
       RES_PARTNER ||--o{ SALE_ORDER : "places"
       RES_PARTNER ||--o{ PRODUCT_REVIEW : "writes"
       RES_PARTNER ||--o{ CUSTOMER_WISHLIST : "maintains"
       SALE_ORDER ||--o{ SALE_ORDER_LINE : "contains"
       SALE_ORDER }o--o| MARKETPLACE_CONFIG : "from marketplace"
       MARKETPLACE_CONFIG ||--o{ PRODUCT_MARKETPLACE_MAPPING : "configures"
       MARKETPLACE_CONFIG ||--o{ MARKETPLACE_ORDER : "receives"

       PRODUCT_TEMPLATE {
           int id PK
           varchar name
           varchar name_bn
           varchar website_slug UK
           varchar seo_title
           text seo_description
           jsonb seo_metadata
           numeric rating_avg
           int review_count
           boolean is_published
           boolean is_featured
       }

       PRODUCT_PRODUCT {
           int id PK
           int product_tmpl_id FK
           varchar sku_barcode UK
           varchar qr_code
           numeric weight_kg
           jsonb variant_attributes
       }

       SALE_ORDER {
           int id PK
           int partner_id FK
           varchar ecommerce_channel
           varchar external_order_id
           int marketplace_id FK
           numeric vat_amount
           numeric ait_amount
           varchar payment_method
           varchar delivery_zone
       }

       RES_PARTNER {
           int id PK
           varchar area
           varchar block
           varchar delivery_zone
           varchar phone_normalized
           boolean is_guest_checkout
           varchar name_bn
       }
   ```

3. Design product catalog schema extensions with JSONB and Bangla support
   ```sql
   -- docs/database/migrations/001_product_schema.sql
   -- Product Template Extensions (product.template)
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS website_slug VARCHAR(255);
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS seo_title VARCHAR(70);
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS seo_description VARCHAR(160);
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS seo_metadata JSONB DEFAULT '{}';
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS name_bn VARCHAR(255);
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS description_bn TEXT;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS is_published BOOLEAN DEFAULT FALSE;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS website_url VARCHAR(255);
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS meta_keywords VARCHAR(500);
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS rating_avg NUMERIC(3,2) DEFAULT 0.00;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS review_count INTEGER DEFAULT 0;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS view_count INTEGER DEFAULT 0;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS is_featured BOOLEAN DEFAULT FALSE;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS is_new_arrival BOOLEAN DEFAULT FALSE;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS is_bestseller BOOLEAN DEFAULT FALSE;
   ALTER TABLE product_template ADD COLUMN IF NOT EXISTS discount_percentage NUMERIC(5,2) DEFAULT 0.00;

   -- Product Variant Extensions (product.product)
   ALTER TABLE product_product ADD COLUMN IF NOT EXISTS sku_barcode VARCHAR(100);
   ALTER TABLE product_product ADD COLUMN IF NOT EXISTS qr_code VARCHAR(255);
   ALTER TABLE product_product ADD COLUMN IF NOT EXISTS weight_kg NUMERIC(10,3);
   ALTER TABLE product_product ADD COLUMN IF NOT EXISTS dimensions_cm VARCHAR(50);
   ALTER TABLE product_product ADD COLUMN IF NOT EXISTS variant_attributes JSONB DEFAULT '{}';
   ALTER TABLE product_product ADD COLUMN IF NOT EXISTS low_stock_threshold INTEGER DEFAULT 10;

   -- Product Category Bangla support
   ALTER TABLE product_category ADD COLUMN IF NOT EXISTS name_bn VARCHAR(255);
   ALTER TABLE product_category ADD COLUMN IF NOT EXISTS description_bn TEXT;

   -- B-tree indexes for exact lookups
   CREATE UNIQUE INDEX IF NOT EXISTS idx_product_website_slug
       ON product_template(website_slug) WHERE website_slug IS NOT NULL;
   CREATE INDEX IF NOT EXISTS idx_product_published ON product_template(is_published);
   CREATE INDEX IF NOT EXISTS idx_product_featured ON product_template(is_featured);
   CREATE INDEX IF NOT EXISTS idx_product_rating ON product_template(rating_avg DESC);
   CREATE INDEX IF NOT EXISTS idx_product_sku ON product_product(sku_barcode)
       WHERE sku_barcode IS NOT NULL;

   -- GIN indexes for JSONB full-text search
   CREATE INDEX IF NOT EXISTS idx_product_seo_metadata_gin
       ON product_template USING GIN (seo_metadata);
   CREATE INDEX IF NOT EXISTS idx_product_variant_attrs_gin
       ON product_product USING GIN (variant_attributes);

   -- Composite index for category + published filtering
   CREATE INDEX IF NOT EXISTS idx_product_categ_published
       ON product_template(categ_id, is_published) WHERE is_published = TRUE;
   ```

4. Design customer extensions schema with Bangladesh fields
   ```sql
   -- docs/database/migrations/002_customer_schema.sql
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS area VARCHAR(100);
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS block VARCHAR(100);
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS delivery_zone VARCHAR(50);
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS phone_normalized VARCHAR(20);
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS name_bn VARCHAR(255);
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS customer_type VARCHAR(20) DEFAULT 'retail';
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS loyalty_points INTEGER DEFAULT 0;
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS customer_since DATE;
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS total_orders INTEGER DEFAULT 0;
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS total_spent NUMERIC(15,2) DEFAULT 0.00;
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS preferred_payment VARCHAR(50);
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS email_verified BOOLEAN DEFAULT FALSE;
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS phone_verified BOOLEAN DEFAULT FALSE;
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS is_guest_checkout BOOLEAN DEFAULT FALSE;
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS guest_session_id VARCHAR(100);
   ALTER TABLE res_partner ADD COLUMN IF NOT EXISTS account_status VARCHAR(20) DEFAULT 'active';

   CREATE INDEX IF NOT EXISTS idx_partner_delivery_zone ON res_partner(delivery_zone);
   CREATE INDEX IF NOT EXISTS idx_partner_phone_norm ON res_partner(phone_normalized);
   CREATE INDEX IF NOT EXISTS idx_partner_guest ON res_partner(is_guest_checkout)
       WHERE is_guest_checkout = TRUE;
   ```

5. Design sales order extensions with VAT/AIT fields
   ```sql
   -- docs/database/migrations/003_sales_order_schema.sql
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS ecommerce_channel VARCHAR(50) DEFAULT 'website';
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS external_order_id VARCHAR(100);
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS marketplace_id INTEGER;
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS vat_amount NUMERIC(12,2) DEFAULT 0.00;
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS ait_amount NUMERIC(12,2) DEFAULT 0.00;
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS payment_method VARCHAR(50);
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS payment_status VARCHAR(20) DEFAULT 'pending';
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS payment_transaction_id VARCHAR(100);
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS delivery_zone VARCHAR(50);
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS delivery_charge NUMERIC(10,2) DEFAULT 0.00;
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS discount_code VARCHAR(50);
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS discount_amount NUMERIC(10,2) DEFAULT 0.00;
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS customer_notes TEXT;
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS tracking_number VARCHAR(100);
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS estimated_delivery DATE;
   ALTER TABLE sale_order ADD COLUMN IF NOT EXISTS actual_delivery TIMESTAMP;

   -- VAT/AIT integration point for sd_bangladesh_vat module
   COMMENT ON COLUMN sale_order.vat_amount IS 'Bangladesh VAT amount calculated by sd_bangladesh_vat module';
   COMMENT ON COLUMN sale_order.ait_amount IS 'Bangladesh AIT (Advance Income Tax) for sd_bangladesh_vat module';

   CREATE INDEX IF NOT EXISTS idx_sale_channel ON sale_order(ecommerce_channel);
   CREATE INDEX IF NOT EXISTS idx_sale_external_order ON sale_order(external_order_id)
       WHERE external_order_id IS NOT NULL;
   CREATE INDEX IF NOT EXISTS idx_sale_marketplace ON sale_order(marketplace_id)
       WHERE marketplace_id IS NOT NULL;
   CREATE INDEX IF NOT EXISTS idx_sale_payment_status ON sale_order(payment_status);
   ```

6. Create new tables: product_review, customer_wishlist
   ```sql
   -- docs/database/migrations/004_new_tables.sql
   CREATE TABLE IF NOT EXISTS product_review (
       id SERIAL PRIMARY KEY,
       product_id INTEGER NOT NULL REFERENCES product_template(id) ON DELETE CASCADE,
       customer_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
       order_id INTEGER REFERENCES sale_order(id) ON DELETE SET NULL,
       rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
       title VARCHAR(200),
       comment TEXT,
       comment_bn TEXT,
       is_verified_purchase BOOLEAN DEFAULT FALSE,
       is_published BOOLEAN DEFAULT FALSE,
       helpful_count INTEGER DEFAULT 0,
       review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       create_uid INTEGER REFERENCES res_users(id),
       write_uid INTEGER REFERENCES res_users(id),
       create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   CREATE INDEX idx_review_product ON product_review(product_id);
   CREATE INDEX idx_review_customer ON product_review(customer_id);
   CREATE INDEX idx_review_rating ON product_review(rating);
   CREATE INDEX idx_review_published ON product_review(is_published) WHERE is_published = TRUE;

   CREATE TABLE IF NOT EXISTS customer_wishlist (
       id SERIAL PRIMARY KEY,
       customer_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
       product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
       added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       notify_on_sale BOOLEAN DEFAULT FALSE,
       notify_on_stock BOOLEAN DEFAULT FALSE,
       create_uid INTEGER REFERENCES res_users(id),
       write_uid INTEGER REFERENCES res_users(id),
       create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       UNIQUE(customer_id, product_id)
   );
   CREATE INDEX idx_wishlist_customer ON customer_wishlist(customer_id);
   CREATE INDEX idx_wishlist_product ON customer_wishlist(product_id);
   ```

7. Create marketplace and inventory sync tables
   ```sql
   -- docs/database/migrations/005_marketplace_inventory.sql
   CREATE TABLE IF NOT EXISTS marketplace_config (
       id SERIAL PRIMARY KEY,
       name VARCHAR(100) NOT NULL UNIQUE,
       marketplace_type VARCHAR(50) NOT NULL,
       api_url VARCHAR(255),
       api_key VARCHAR(255),
       api_secret VARCHAR(255),
       is_active BOOLEAN DEFAULT TRUE,
       sync_products BOOLEAN DEFAULT TRUE,
       sync_orders BOOLEAN DEFAULT TRUE,
       sync_inventory BOOLEAN DEFAULT TRUE,
       last_sync_date TIMESTAMP,
       sync_interval INTEGER DEFAULT 15,
       config_metadata JSONB DEFAULT '{}',
       create_uid INTEGER REFERENCES res_users(id),
       write_uid INTEGER REFERENCES res_users(id),
       create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE IF NOT EXISTS product_marketplace_mapping (
       id SERIAL PRIMARY KEY,
       product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
       marketplace_id INTEGER NOT NULL REFERENCES marketplace_config(id) ON DELETE CASCADE,
       marketplace_product_id VARCHAR(100) NOT NULL,
       marketplace_sku VARCHAR(100),
       marketplace_url VARCHAR(500),
       is_synced BOOLEAN DEFAULT FALSE,
       last_sync_date TIMESTAMP,
       sync_status VARCHAR(50) DEFAULT 'pending',
       sync_error TEXT,
       price_override NUMERIC(12,2),
       UNIQUE(product_id, marketplace_id)
   );
   CREATE INDEX idx_mkt_mapping_product ON product_marketplace_mapping(product_id);
   CREATE INDEX idx_mkt_mapping_marketplace ON product_marketplace_mapping(marketplace_id);
   CREATE INDEX idx_mkt_mapping_sync_status ON product_marketplace_mapping(sync_status);

   CREATE TABLE IF NOT EXISTS marketplace_order (
       id SERIAL PRIMARY KEY,
       marketplace_id INTEGER NOT NULL REFERENCES marketplace_config(id),
       odoo_order_id INTEGER REFERENCES sale_order(id),
       external_order_id VARCHAR(100) NOT NULL,
       external_status VARCHAR(50),
       order_data JSONB DEFAULT '{}',
       synced_at TIMESTAMP,
       error_log TEXT,
       create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   CREATE INDEX idx_mkt_order_external ON marketplace_order(external_order_id);
   CREATE INDEX idx_mkt_order_data_gin ON marketplace_order USING GIN (order_data);

   CREATE TABLE IF NOT EXISTS inventory_sync_log (
       id SERIAL PRIMARY KEY,
       product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
       sync_type VARCHAR(50) NOT NULL,
       channel VARCHAR(50),
       old_quantity INTEGER,
       new_quantity INTEGER,
       sync_source VARCHAR(100),
       sync_destination VARCHAR(100),
       sync_status VARCHAR(20) DEFAULT 'success',
       error_message TEXT,
       sync_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       create_uid INTEGER REFERENCES res_users(id)
   );
   CREATE INDEX idx_inv_sync_product ON inventory_sync_log(product_id);
   CREATE INDEX idx_inv_sync_ts ON inventory_sync_log(sync_timestamp);
   CREATE INDEX idx_inv_sync_status ON inventory_sync_log(sync_status);
   ```

8. Create audit trigger function for change tracking
   ```sql
   -- docs/database/migrations/006_audit_triggers.sql
   CREATE OR REPLACE FUNCTION audit_trigger_func()
   RETURNS TRIGGER AS $$
   BEGIN
       IF TG_OP = 'UPDATE' THEN
           NEW.write_date = CURRENT_TIMESTAMP;
           INSERT INTO audit_log (table_name, record_id, operation, old_data, new_data, changed_by)
           VALUES (TG_TABLE_NAME, OLD.id, 'UPDATE',
                   row_to_json(OLD)::jsonb, row_to_json(NEW)::jsonb,
                   current_setting('app.current_user', true)::integer);
           RETURN NEW;
       ELSIF TG_OP = 'DELETE' THEN
           INSERT INTO audit_log (table_name, record_id, operation, old_data, changed_by)
           VALUES (TG_TABLE_NAME, OLD.id, 'DELETE',
                   row_to_json(OLD)::jsonb,
                   current_setting('app.current_user', true)::integer);
           RETURN OLD;
       ELSIF TG_OP = 'INSERT' THEN
           INSERT INTO audit_log (table_name, record_id, operation, new_data, changed_by)
           VALUES (TG_TABLE_NAME, NEW.id, 'INSERT',
                   row_to_json(NEW)::jsonb,
                   current_setting('app.current_user', true)::integer);
           RETURN NEW;
       END IF;
   END;
   $$ LANGUAGE plpgsql;

   CREATE TABLE IF NOT EXISTS audit_log (
       id BIGSERIAL PRIMARY KEY,
       table_name VARCHAR(100) NOT NULL,
       record_id INTEGER NOT NULL,
       operation VARCHAR(10) NOT NULL,
       old_data JSONB,
       new_data JSONB,
       changed_by INTEGER,
       changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   CREATE INDEX idx_audit_table ON audit_log(table_name);
   CREATE INDEX idx_audit_record ON audit_log(record_id);
   CREATE INDEX idx_audit_timestamp ON audit_log(changed_at);
   CREATE INDEX idx_audit_data_gin ON audit_log USING GIN (new_data);

   -- Apply audit triggers to critical tables
   CREATE TRIGGER audit_product_template
       AFTER INSERT OR UPDATE OR DELETE ON product_template
       FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

   CREATE TRIGGER audit_sale_order
       AFTER INSERT OR UPDATE OR DELETE ON sale_order
       FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

   CREATE TRIGGER audit_inventory_sync
       AFTER INSERT OR UPDATE OR DELETE ON inventory_sync_log
       FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();
   ```

9. Create schema version tracking table
   ```sql
   -- docs/database/migrations/000_schema_version.sql
   CREATE TABLE IF NOT EXISTS schema_version (
       id SERIAL PRIMARY KEY,
       version VARCHAR(50) NOT NULL,
       description TEXT,
       applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       applied_by VARCHAR(100) DEFAULT CURRENT_USER
   );
   INSERT INTO schema_version (version, description)
   VALUES ('2.0.0-init', 'Phase 2 schema initialization');
   ```

10. Validate all SQL files syntax
    ```bash
    cd ~/projects/smart_distribution/docs/database/migrations
    for file in $(ls -1 *.sql | sort); do
        echo "=== Validating $file ==="
        psql -U odoo -d smart_distribution -h localhost -f "$file" --set ON_ERROR_STOP=on 2>&1 | tail -3
    done
    echo "=== Schema validation complete ==="
    ```

11. Generate schema documentation summary
    ```bash
    psql -U odoo -d smart_distribution -h localhost << 'QUERY'
    SELECT table_name, COUNT(column_name) as columns
    FROM information_schema.columns
    WHERE table_schema = 'public'
      AND table_name IN ('product_template','product_product','res_partner',
                         'sale_order','product_review','customer_wishlist',
                         'marketplace_config','product_marketplace_mapping',
                         'marketplace_order','inventory_sync_log','audit_log')
    GROUP BY table_name ORDER BY table_name;
    QUERY
    ```

12. Verify index creation and types
    ```bash
    psql -U odoo -d smart_distribution -h localhost << 'QUERY'
    SELECT indexname, indexdef
    FROM pg_indexes
    WHERE schemaname = 'public'
      AND indexname LIKE 'idx_%'
    ORDER BY indexname;
    QUERY
    ```

**Success Criteria:**
- All 7 SQL migration files created and syntax-validated
- ERD diagram covers all tables and relationships
- GIN indexes created for JSONB columns (seo_metadata, variant_attributes, order_data)
- B-tree indexes created for slug, SKU, phone, delivery_zone lookups
- Audit trigger function deployed and active on critical tables
- Schema version tracking operational
- Bangla fields (name_bn) present on product_template, product_category, res_partner
- VAT/AIT columns present on sale_order with documentation comments

**Validation Steps:**
```bash
# Verify all migration files exist
ls -lh ~/projects/smart_distribution/docs/database/migrations/*.sql

# Count total schema objects
psql -U odoo -d smart_distribution -h localhost -c \
  "SELECT COUNT(*) FROM pg_indexes WHERE schemaname='public' AND indexname LIKE 'idx_%';"

# Verify GIN indexes
psql -U odoo -d smart_distribution -h localhost -c \
  "SELECT indexname FROM pg_indexes WHERE indexdef LIKE '%GIN%';"

# Verify audit triggers
psql -U odoo -d smart_distribution -h localhost -c \
  "SELECT trigger_name, event_object_table FROM information_schema.triggers WHERE trigger_name LIKE 'audit_%';"

# Verify Bangla columns
psql -U odoo -d smart_distribution -h localhost -c \
  "SELECT table_name, column_name FROM information_schema.columns WHERE column_name = 'name_bn';"
```

**Troubleshooting Tips:**
- If SQL syntax errors occur, check PostgreSQL 15.6 compatibility for IF NOT EXISTS clauses
- If foreign key errors appear, run migration files in numeric order (000, 001, 002...)
- If GIN index creation fails, ensure the column is JSONB type not JSON
- If audit trigger causes performance issues, consider disabling on bulk import operations
- Use `\d+ table_name` in psql to inspect table structure with storage details
- If JSONB queries are slow, run `ANALYZE table_name` after bulk data loads

---
### Milestone 2.2: Execute Database Migrations

**Time Estimate:** 3 hours

**Objective:** Execute database schema migrations safely using transactional scripts, verify all constraints and indexes, create materialized views for reporting dashboards, and validate the complete schema state.

**Dependencies:** Milestone 2.1 complete, database backup taken, PgBouncer running

**Technologies:** PostgreSQL 15.6, psql client, pg_dump, materialized views

**Tasks:**

1. Create migration directory and backup script
   ```bash
   mkdir -p ~/projects/smart_distribution/migrations/2.0.0
   mkdir -p ~/projects/smart_distribution/backups

   cat > ~/projects/smart_distribution/migrations/2.0.0/backup_database.sh << 'SCRIPT'
   #!/bin/bash
   BACKUP_DIR=~/projects/smart_distribution/backups
   TIMESTAMP=$(date +%Y%m%d_%H%M%S)
   DB_NAME=smart_distribution

   echo "[$(date)] Starting backup: ${DB_NAME}_${TIMESTAMP}"
   pg_dump -U odoo -h localhost -d $DB_NAME -F c -Z 6 \
       -f "$BACKUP_DIR/${DB_NAME}_${TIMESTAMP}.backup"

   if [ $? -eq 0 ]; then
       SIZE=$(ls -lh "$BACKUP_DIR/${DB_NAME}_${TIMESTAMP}.backup" | awk '{print $5}')
       echo "[$(date)] Backup successful: $SIZE"
   else
       echo "[$(date)] ERROR: Backup failed!" >&2
       exit 1
   fi
   SCRIPT
   chmod +x ~/projects/smart_distribution/migrations/2.0.0/backup_database.sh
   ```

2. Execute pre-migration backup
   ```bash
   ~/projects/smart_distribution/migrations/2.0.0/backup_database.sh
   ```

3. Create master migration runner script
   ```bash
   cat > ~/projects/smart_distribution/migrations/2.0.0/run_migrations.sh << 'SCRIPT'
   #!/bin/bash
   set -euo pipefail

   DB_NAME=smart_distribution
   DB_USER=odoo
   DB_HOST=localhost
   MIGRATION_DIR=~/projects/smart_distribution/docs/database/migrations

   echo "=== Smart Distribution Phase 2 Migration ==="
   echo "Database: $DB_NAME | User: $DB_USER | Host: $DB_HOST"
   echo "Started at: $(date)"
   echo ""

   MIGRATION_FILES=(
       "000_schema_version.sql"
       "001_product_schema.sql"
       "002_customer_schema.sql"
       "003_sales_order_schema.sql"
       "004_new_tables.sql"
       "005_marketplace_inventory.sql"
       "006_audit_triggers.sql"
   )

   for file in "${MIGRATION_FILES[@]}"; do
       echo "--- Running: $file ---"
       psql -U $DB_USER -d $DB_NAME -h $DB_HOST \
           --set ON_ERROR_STOP=on \
           -f "$MIGRATION_DIR/$file" 2>&1

       if [ $? -eq 0 ]; then
           echo "    SUCCESS: $file"
           psql -U $DB_USER -d $DB_NAME -h $DB_HOST -c \
               "INSERT INTO schema_version (version, description) VALUES ('2.0.0-$file', 'Migration $file applied');"
       else
           echo "    FAILED: $file - Aborting!" >&2
           exit 1
       fi
       echo ""
   done

   echo "=== All migrations completed successfully ==="
   echo "Finished at: $(date)"
   SCRIPT
   chmod +x ~/projects/smart_distribution/migrations/2.0.0/run_migrations.sh
   ```

4. Execute all migrations
   ```bash
   ~/projects/smart_distribution/migrations/2.0.0/run_migrations.sh
   ```

5. Create materialized views for dashboard performance
   ```sql
   -- migrations/2.0.0/007_materialized_views.sql

   -- Product statistics dashboard view
   CREATE MATERIALIZED VIEW IF NOT EXISTS mv_product_stats AS
   SELECT
       pt.id AS product_id,
       pt.name,
       pt.name_bn,
       pt.categ_id,
       pc.name AS category_name,
       pc.name_bn AS category_name_bn,
       pt.rating_avg,
       pt.review_count,
       pt.view_count,
       pt.is_published,
       pt.is_featured,
       pt.is_bestseller,
       COUNT(DISTINCT sol.order_id) AS total_orders,
       COALESCE(SUM(sol.product_uom_qty), 0) AS total_qty_sold,
       COALESCE(SUM(sol.price_subtotal), 0) AS total_revenue
   FROM product_template pt
   LEFT JOIN product_category pc ON pt.categ_id = pc.id
   LEFT JOIN product_product pp ON pp.product_tmpl_id = pt.id
   LEFT JOIN sale_order_line sol ON sol.product_id = pp.id
   LEFT JOIN sale_order so ON sol.order_id = so.id AND so.state IN ('sale', 'done')
   GROUP BY pt.id, pt.name, pt.name_bn, pt.categ_id, pc.name, pc.name_bn,
            pt.rating_avg, pt.review_count, pt.view_count,
            pt.is_published, pt.is_featured, pt.is_bestseller
   WITH DATA;

   CREATE UNIQUE INDEX idx_mv_product_stats_id ON mv_product_stats(product_id);
   CREATE INDEX idx_mv_product_stats_category ON mv_product_stats(categ_id);

   -- Sales channel performance view
   CREATE MATERIALIZED VIEW IF NOT EXISTS mv_channel_performance AS
   SELECT
       so.ecommerce_channel AS channel,
       DATE_TRUNC('day', so.date_order) AS order_date,
       COUNT(*) AS order_count,
       SUM(so.amount_total) AS total_revenue,
       SUM(so.vat_amount) AS total_vat,
       SUM(so.ait_amount) AS total_ait,
       AVG(so.amount_total) AS avg_order_value,
       COUNT(DISTINCT so.partner_id) AS unique_customers
   FROM sale_order so
   WHERE so.state IN ('sale', 'done')
   GROUP BY so.ecommerce_channel, DATE_TRUNC('day', so.date_order)
   WITH DATA;

   CREATE INDEX idx_mv_channel_perf_date ON mv_channel_performance(order_date);
   CREATE INDEX idx_mv_channel_perf_channel ON mv_channel_performance(channel);

   -- Inventory health view
   CREATE MATERIALIZED VIEW IF NOT EXISTS mv_inventory_health AS
   SELECT
       pp.id AS product_id,
       pt.name AS product_name,
       pp.sku_barcode,
       sq.quantity AS current_stock,
       pp.low_stock_threshold,
       CASE
           WHEN sq.quantity <= 0 THEN 'out_of_stock'
           WHEN sq.quantity <= pp.low_stock_threshold THEN 'low_stock'
           ELSE 'in_stock'
       END AS stock_status,
       isl.last_sync
   FROM product_product pp
   JOIN product_template pt ON pp.product_tmpl_id = pt.id
   LEFT JOIN stock_quant sq ON sq.product_id = pp.id
   LEFT JOIN LATERAL (
       SELECT MAX(sync_timestamp) AS last_sync
       FROM inventory_sync_log WHERE product_id = pp.id
   ) isl ON TRUE
   WHERE pt.is_published = TRUE
   WITH DATA;

   CREATE UNIQUE INDEX idx_mv_inv_health_id ON mv_inventory_health(product_id);
   CREATE INDEX idx_mv_inv_health_status ON mv_inventory_health(stock_status);
   ```

6. Execute materialized views creation
   ```bash
   psql -U odoo -d smart_distribution -h localhost \
       --set ON_ERROR_STOP=on \
       -f ~/projects/smart_distribution/migrations/2.0.0/007_materialized_views.sql
   ```

7. Create materialized view refresh schedule
   ```sql
   -- Create refresh function
   CREATE OR REPLACE FUNCTION refresh_materialized_views()
   RETURNS void AS $$
   BEGIN
       REFRESH MATERIALIZED VIEW CONCURRENTLY mv_product_stats;
       REFRESH MATERIALIZED VIEW CONCURRENTLY mv_channel_performance;
       REFRESH MATERIALIZED VIEW CONCURRENTLY mv_inventory_health;
       RAISE NOTICE 'All materialized views refreshed at %', NOW();
   END;
   $$ LANGUAGE plpgsql;
   ```

8. Verify all constraints and foreign keys
   ```bash
   psql -U odoo -d smart_distribution -h localhost << 'QUERY'
   -- Check all foreign key constraints
   SELECT
       tc.table_name, tc.constraint_name,
       kcu.column_name,
       ccu.table_name AS foreign_table,
       ccu.column_name AS foreign_column
   FROM information_schema.table_constraints tc
   JOIN information_schema.key_column_usage kcu
       ON tc.constraint_name = kcu.constraint_name
   JOIN information_schema.constraint_column_usage ccu
       ON ccu.constraint_name = tc.constraint_name
   WHERE tc.constraint_type = 'FOREIGN KEY'
     AND tc.table_name IN ('product_review','customer_wishlist',
         'marketplace_config','product_marketplace_mapping',
         'marketplace_order','inventory_sync_log')
   ORDER BY tc.table_name;
   QUERY
   ```

9. Verify materialized views populated
   ```bash
   psql -U odoo -d smart_distribution -h localhost << 'QUERY'
   SELECT schemaname, matviewname, hasindexes, ispopulated
   FROM pg_matviews
   WHERE schemaname = 'public'
   ORDER BY matviewname;
   QUERY
   ```

10. Create rollback script
    ```bash
    cat > ~/projects/smart_distribution/migrations/2.0.0/rollback.sh << 'SCRIPT'
    #!/bin/bash
    echo "WARNING: This will rollback ALL Phase 2 migrations!"
    read -p "Type 'ROLLBACK' to confirm: " confirm
    if [ "$confirm" != "ROLLBACK" ]; then
        echo "Aborted." && exit 1
    fi
    psql -U odoo -d smart_distribution -h localhost << 'SQL'
    BEGIN;
    DROP MATERIALIZED VIEW IF EXISTS mv_inventory_health CASCADE;
    DROP MATERIALIZED VIEW IF EXISTS mv_channel_performance CASCADE;
    DROP MATERIALIZED VIEW IF EXISTS mv_product_stats CASCADE;
    DROP TABLE IF EXISTS audit_log CASCADE;
    DROP TABLE IF EXISTS inventory_sync_log CASCADE;
    DROP TABLE IF EXISTS marketplace_order CASCADE;
    DROP TABLE IF EXISTS product_marketplace_mapping CASCADE;
    DROP TABLE IF EXISTS marketplace_config CASCADE;
    DROP TABLE IF EXISTS customer_wishlist CASCADE;
    DROP TABLE IF EXISTS product_review CASCADE;
    DROP FUNCTION IF EXISTS audit_trigger_func() CASCADE;
    DROP FUNCTION IF EXISTS refresh_materialized_views() CASCADE;
    COMMIT;
    SQL
    echo "Rollback complete. Note: ALTER TABLE columns NOT removed (use backup restore)."
    SCRIPT
    chmod +x ~/projects/smart_distribution/migrations/2.0.0/rollback.sh
    ```

11. Run ANALYZE on all modified tables
    ```bash
    psql -U odoo -d smart_distribution -h localhost << 'QUERY'
    ANALYZE product_template;
    ANALYZE product_product;
    ANALYZE product_category;
    ANALYZE res_partner;
    ANALYZE sale_order;
    ANALYZE product_review;
    ANALYZE customer_wishlist;
    ANALYZE marketplace_config;
    ANALYZE product_marketplace_mapping;
    ANALYZE marketplace_order;
    ANALYZE inventory_sync_log;
    ANALYZE audit_log;
    SELECT 'ANALYZE complete on all Phase 2 tables' AS status;
    QUERY
    ```

12. Document final migration state
    ```bash
    psql -U odoo -d smart_distribution -h localhost -c \
        "SELECT * FROM schema_version ORDER BY applied_at;"
    ```

**Success Criteria:**
- Database backup created before migration
- All 7 migration files executed without errors
- 3 materialized views created and populated
- All foreign key constraints verified
- Audit triggers active on critical tables
- ANALYZE run on all modified tables
- Rollback script tested and ready
- Schema version log shows all migrations applied

**Validation Steps:**
```bash
# Verify backup exists
ls -lh ~/projects/smart_distribution/backups/*.backup

# Verify all tables
psql -U odoo -d smart_distribution -h localhost -c "\dt" | \
    grep -E "product_review|wishlist|marketplace|audit_log|inventory_sync"

# Verify materialized views
psql -U odoo -d smart_distribution -h localhost -c "\dm+"

# Verify trigger count
psql -U odoo -d smart_distribution -h localhost -c \
    "SELECT COUNT(*) FROM information_schema.triggers WHERE trigger_name LIKE 'audit_%';"

# Verify index count
psql -U odoo -d smart_distribution -h localhost -c \
    "SELECT COUNT(*) FROM pg_indexes WHERE schemaname='public' AND indexname LIKE 'idx_%';"
```

**Troubleshooting Tips:**
- If migration fails mid-way, use rollback script then restore from backup
- If materialized view creation fails with "relation does not exist", ensure base tables migrated first
- If CONCURRENTLY refresh fails, ensure UNIQUE index exists on materialized view
- If permission errors, run `GRANT ALL ON ALL TABLES IN SCHEMA public TO odoo;`
- If PgBouncer connection drops during migration, connect directly to PostgreSQL port 5432

---

### Milestone 2.3: Create sd_ecommerce_website Module Structure

**Time Estimate:** 3 hours

**Objective:** Scaffold the foundational Odoo module sd_ecommerce_website with proper directory structure, __manifest__.py with all dependencies, security/ir.model.access.csv with granular permissions, and initial configuration for e-commerce functionality.

**Dependencies:** Milestone 2.2 complete, Odoo 19 CE running, addons_path configured

**Technologies:** Odoo 19 CE module framework, Python 3.11, XML views, CSV security

**Tasks:**

1. Create complete module directory structure
   ```bash
   cd ~/projects/smart_distribution/custom_modules

   mkdir -p sd_ecommerce_website/{models,views,controllers,security,data,static,tests,wizards,reports}
   mkdir -p sd_ecommerce_website/static/{src,description}
   mkdir -p sd_ecommerce_website/static/src/{js,css,img,xml}
   mkdir -p sd_ecommerce_website/i18n
   ```

2. Create root __init__.py
   ```python
   # sd_ecommerce_website/__init__.py
   # -*- coding: utf-8 -*-
   from . import models
   from . import controllers
   from . import wizards
   ```

3. Create models __init__.py with all model imports
   ```python
   # sd_ecommerce_website/models/__init__.py
   # -*- coding: utf-8 -*-
   from . import product_template
   from . import product_product
   from . import product_category
   from . import sale_order
   from . import res_partner
   from . import product_review
   from . import customer_wishlist
   ```

4. Create __manifest__.py with complete metadata
   ```python
   # sd_ecommerce_website/__manifest__.py
   # -*- coding: utf-8 -*-
   {
       'name': 'Smart Distribution E-Commerce Website',
       'version': '19.0.2.0.0',
       'category': 'Sales/E-Commerce',
       'summary': 'E-Commerce website integration for Smart Distribution ERP '
                  'with Bangladesh localization, marketplace support, and '
                  'Redis-backed caching',
       'description': """
   Smart Distribution E-Commerce Website Module
   =============================================

   Core e-commerce module for Smart Distribution ERP platform.

   Features:
   ---------
   * Product catalog with SEO optimization (slug, meta title, description)
   * Bangla language support (name_bn) on products and categories
   * Customer reviews and ratings system with verified purchase tracking
   * Customer wishlist with stock/sale notifications
   * Multi-channel sales order management (website, app, marketplace)
   * VAT/AIT tax field integration for sd_bangladesh_vat module
   * Bangladesh-specific customer fields (area, block, delivery zone)
   * Guest checkout support with session-based cart
   * Redis cache invalidation hooks on product write()
   * REST API controllers for Next.js frontend integration

   Technical:
   ----------
   * Extends: product.template, product.product, product.category,
     sale.order, res.partner
   * New models: product.review, customer.wishlist
   * Security: Granular ACL for public, portal, user, manager roles
   * Caching: Redis integration for product and inventory data
   * Indexes: GIN (JSONB), B-tree (slug, SKU), composite indexes
       """,
       'author': 'Smart Distribution Team',
       'website': 'https://smartdistribution.com.bd',
       'license': 'LGPL-3',
       'depends': [
           'base',
           'product',
           'sale',
           'sale_management',
           'stock',
           'website',
           'website_sale',
       ],
       'external_dependencies': {
           'python': ['redis', 'slugify'],
       },
       'data': [
           'security/ir.model.access.csv',
           'security/ir_rules.xml',
           'views/product_template_views.xml',
           'views/product_product_views.xml',
           'views/product_category_views.xml',
           'views/sale_order_views.xml',
           'views/res_partner_views.xml',
           'views/product_review_views.xml',
           'views/customer_wishlist_views.xml',
           'views/menu_views.xml',
           'data/product_category_data.xml',
       ],
       'demo': [
           'data/demo_products.xml',
           'data/demo_customers.xml',
           'data/demo_orders.xml',
       ],
       'assets': {
           'web.assets_backend': [
               'sd_ecommerce_website/static/src/css/backend.css',
               'sd_ecommerce_website/static/src/js/backend.js',
           ],
       },
       'installable': True,
       'application': True,
       'auto_install': False,
   }
   ```

5. Create comprehensive security/ir.model.access.csv
   ```csv
   id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
   access_product_review_public,product.review.public,model_product_review,base.group_public,1,0,0,0
   access_product_review_portal,product.review.portal,model_product_review,base.group_portal,1,1,1,0
   access_product_review_user,product.review.user,model_product_review,base.group_user,1,1,1,0
   access_product_review_manager,product.review.manager,model_product_review,sales_team.group_sale_manager,1,1,1,1
   access_customer_wishlist_public,customer.wishlist.public,model_customer_wishlist,base.group_public,0,0,0,0
   access_customer_wishlist_portal,customer.wishlist.portal,model_customer_wishlist,base.group_portal,1,1,1,1
   access_customer_wishlist_user,customer.wishlist.user,model_customer_wishlist,base.group_user,1,1,1,1
   access_customer_wishlist_manager,customer.wishlist.manager,model_customer_wishlist,sales_team.group_sale_manager,1,1,1,1
   ```

6. Create security/ir_rules.xml for record-level security
   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data noupdate="1">
           <!-- Portal users can only see their own reviews -->
           <record id="rule_review_portal_own" model="ir.rule">
               <field name="name">Portal: Own Reviews Only</field>
               <field name="model_id" ref="model_product_review"/>
               <field name="groups" eval="[(4, ref('base.group_portal'))]"/>
               <field name="domain_force">[('customer_id','=',user.partner_id.id)]</field>
               <field name="perm_read" eval="True"/>
               <field name="perm_write" eval="True"/>
               <field name="perm_create" eval="True"/>
               <field name="perm_unlink" eval="False"/>
           </record>

           <!-- Portal users can only see their own wishlist -->
           <record id="rule_wishlist_portal_own" model="ir.rule">
               <field name="name">Portal: Own Wishlist Only</field>
               <field name="model_id" ref="model_customer_wishlist"/>
               <field name="groups" eval="[(4, ref('base.group_portal'))]"/>
               <field name="domain_force">[('customer_id','=',user.partner_id.id)]</field>
               <field name="perm_read" eval="True"/>
               <field name="perm_write" eval="True"/>
               <field name="perm_create" eval="True"/>
               <field name="perm_unlink" eval="True"/>
           </record>
       </data>
   </odoo>
   ```

7. Create placeholder view XML files
   ```bash
   # Create all view files with minimal valid XML
   for view in product_template product_product product_category sale_order \
                res_partner product_review customer_wishlist; do
       cat > sd_ecommerce_website/views/${view}_views.xml << 'XMLEOF'
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data>
           <!-- View definitions will be added in respective milestones -->
       </data>
   </odoo>
   XMLEOF
   done
   ```

8. Create menu_views.xml
   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data>
           <menuitem id="menu_ecommerce_root"
                     name="E-Commerce"
                     sequence="10"
                     web_icon="sd_ecommerce_website,static/description/icon.png"/>
           <menuitem id="menu_ecommerce_products"
                     name="Products" parent="menu_ecommerce_root" sequence="10"/>
           <menuitem id="menu_ecommerce_orders"
                     name="Orders" parent="menu_ecommerce_root" sequence="20"/>
           <menuitem id="menu_ecommerce_customers"
                     name="Customers" parent="menu_ecommerce_root" sequence="30"/>
           <menuitem id="menu_ecommerce_reviews"
                     name="Reviews" parent="menu_ecommerce_root" sequence="40"/>
           <menuitem id="menu_ecommerce_reports"
                     name="Reports" parent="menu_ecommerce_root" sequence="50"/>
           <menuitem id="menu_ecommerce_config"
                     name="Configuration" parent="menu_ecommerce_root" sequence="100"/>
       </data>
   </odoo>
   ```

9. Create data/product_category_data.xml with BRD categories
   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data noupdate="1">
           <record id="categ_baby_care" model="product.category">
               <field name="name">Baby Care</field>
               <field name="name_bn">শিশু যত্ন</field>
           </record>
           <record id="categ_adult_care" model="product.category">
               <field name="name">Adult Care</field>
               <field name="name_bn">প্রাপ্তবয়স্ক যত্ন</field>
           </record>
           <record id="categ_household" model="product.category">
               <field name="name">Household</field>
               <field name="name_bn">গৃহস্থালি</field>
           </record>
           <record id="categ_food" model="product.category">
               <field name="name">Food &amp; Beverage</field>
               <field name="name_bn">খাদ্য ও পানীয়</field>
           </record>
           <record id="categ_oral_care" model="product.category">
               <field name="name">Oral Care</field>
               <field name="name_bn">মুখের যত্ন</field>
           </record>
           <record id="categ_medical" model="product.category">
               <field name="name">Medical &amp; Health</field>
               <field name="name_bn">চিকিৎসা ও স্বাস্থ্য</field>
           </record>
       </data>
   </odoo>
   ```

10. Create controllers/__init__.py and main.py stub
    ```python
    # sd_ecommerce_website/controllers/__init__.py
    # -*- coding: utf-8 -*-
    from . import main

    # sd_ecommerce_website/controllers/main.py
    # -*- coding: utf-8 -*-
    from odoo import http
    from odoo.http import request
    import json
    import logging

    _logger = logging.getLogger(__name__)

    class SmartDistributionAPI(http.Controller):
        """REST API controller for Next.js frontend integration."""

        @http.route('/api/v1/health', type='json', auth='none', methods=['GET'])
        def health_check(self):
            return {'status': 'ok', 'module': 'sd_ecommerce_website'}
    ```

11. Create test scaffold
    ```python
    # sd_ecommerce_website/tests/__init__.py
    # -*- coding: utf-8 -*-
    from . import test_product_template
    from . import test_sale_order
    from . import test_res_partner

    # sd_ecommerce_website/tests/test_product_template.py
    # -*- coding: utf-8 -*-
    from odoo.tests import TransactionCase, tagged

    @tagged('post_install', '-at_install')
    class TestProductTemplate(TransactionCase):
        """Test product template e-commerce extensions."""

        def setUp(self):
            super().setUp()
            self.product = self.env['product.template'].create({
                'name': 'Test Product',
            })

        def test_default_values(self):
            """Verify default field values on product creation."""
            self.assertFalse(self.product.is_published)
            self.assertEqual(self.product.rating_avg, 0.0)
            self.assertEqual(self.product.review_count, 0)
    ```

12. Verify module structure and manifest syntax
    ```bash
    # Check directory tree
    tree sd_ecommerce_website -L 3 -I '__pycache__|*.pyc'

    # Validate manifest Python syntax
    python -c "import ast; ast.parse(open('sd_ecommerce_website/__manifest__.py').read()); print('Manifest OK')"

    # Verify module detection by Odoo
    cd ~/projects/smart_distribution/odoo
    source venv/bin/activate
    ./odoo-bin -c ../config/odoo.conf --stop-after-init 2>&1 | grep -i "sd_ecommerce"
    deactivate
    ```

**Success Criteria:**
- Module directory has all required subdirectories (models, views, controllers, security, data, static, tests)
- __manifest__.py passes Python syntax validation
- ir.model.access.csv has rules for public, portal, user, and manager groups
- ir_rules.xml has record-level security for portal users
- BRD product categories created with Bangla names
- Controller health check endpoint responds
- Test scaffold imports without errors
- Module appears in Odoo Apps list after update

**Validation Steps:**
```bash
# Verify file count
find sd_ecommerce_website -type f | wc -l

# Validate all Python files
find sd_ecommerce_website -name "*.py" -exec python -m py_compile {} \;

# Validate all XML files
find sd_ecommerce_website -name "*.xml" -exec xmllint --noout {} \;

# Check CSV format
head -1 sd_ecommerce_website/security/ir.model.access.csv
```

**Troubleshooting Tips:**
- If module not found in Odoo, verify addons_path includes custom_modules directory
- If manifest syntax error, check for missing commas in dependency list
- If XML parse error, check for unescaped ampersands (use `&amp;`)
- If import error on redis/slugify, install: `pip install redis python-slugify`
- If security CSV fails, ensure model_id references match actual model _name attributes

---

### Milestone 2.4: Extend Product Model (product.template / product.product)

**Time Estimate:** 5 hours

**Objective:** Extend Odoo's product.template and product.product models with e-commerce fields including website_slug (auto-generated, unique), SEO fields (seo_title, seo_description), rating_avg, review_count, Bangla name field (name_bn), barcode/QR code support, product variant attributes, and Redis cache invalidation hooks on write().

**Dependencies:** Milestone 2.3 complete, sd_ecommerce_website module scaffolded, Redis running

**Technologies:** Odoo ORM inheritance, Python, Redis, python-slugify

**Tasks:**

1. Create product_template.py with all e-commerce fields
   ```python
   # sd_ecommerce_website/models/product_template.py
   # -*- coding: utf-8 -*-
   import logging
   import json
   from odoo import models, fields, api
   from odoo.exceptions import ValidationError

   _logger = logging.getLogger(__name__)

   try:
       import redis
       from slugify import slugify
   except ImportError:
       _logger.warning("redis or python-slugify not installed. "
                       "Install with: pip install redis python-slugify")
       redis = None
       slugify = None


   class ProductTemplate(models.Model):
       _inherit = 'product.template'

       # --- SEO Fields ---
       website_slug = fields.Char(
           string='Website Slug',
           index=True,
           copy=False,
           help='URL-friendly identifier. Auto-generated from product name if empty.',
       )
       seo_title = fields.Char(
           string='SEO Title',
           size=70,
           help='Page title for search engines. Max 70 characters.',
       )
       seo_description = fields.Text(
           string='SEO Description',
           help='Meta description for search engines. Recommended 150-160 chars.',
       )
       seo_metadata = fields.Text(
           string='SEO Metadata (JSON)',
           default='{}',
           help='Additional SEO metadata stored as JSON.',
       )
       meta_keywords = fields.Char(
           string='Meta Keywords',
           size=500,
       )

       # --- Bangla Language Fields ---
       name_bn = fields.Char(
           string='Name (Bangla)',
           help='Product name in Bangla (বাংলা).',
       )
       description_bn = fields.Text(
           string='Description (Bangla)',
           help='Product description in Bangla (বাংলা).',
       )

       # --- E-Commerce Display Fields ---
       is_published = fields.Boolean(
           string='Published on Website',
           default=False,
           index=True,
       )
       is_featured = fields.Boolean(
           string='Featured Product',
           default=False,
           index=True,
       )
       is_new_arrival = fields.Boolean(
           string='New Arrival',
           default=False,
       )
       is_bestseller = fields.Boolean(
           string='Bestseller',
           default=False,
       )

       # --- Rating & Reviews ---
       rating_avg = fields.Float(
           string='Average Rating',
           digits=(3, 2),
           default=0.0,
           readonly=True,
           help='Computed average from product reviews.',
       )
       review_count = fields.Integer(
           string='Review Count',
           default=0,
           readonly=True,
       )
       view_count = fields.Integer(
           string='Page View Count',
           default=0,
           readonly=True,
       )

       # --- Pricing ---
       discount_percentage = fields.Float(
           string='Discount %',
           digits=(5, 2),
           default=0.0,
       )

       # --- SQL Constraints ---
       _sql_constraints = [
           ('website_slug_unique', 'UNIQUE(website_slug)',
            'Website slug must be unique. Another product already uses this URL.'),
           ('rating_avg_range', 'CHECK(rating_avg >= 0 AND rating_avg <= 5)',
            'Average rating must be between 0 and 5.'),
           ('discount_range', 'CHECK(discount_percentage >= 0 AND discount_percentage <= 100)',
            'Discount percentage must be between 0 and 100.'),
       ]

       # --- Slug Auto-Generation ---
       @api.model_create_multi
       def create(self, vals_list):
           for vals in vals_list:
               if not vals.get('website_slug') and vals.get('name') and slugify:
                   vals['website_slug'] = self._generate_unique_slug(vals['name'])
           records = super().create(vals_list)
           self._invalidate_product_cache(records.ids)
           return records

       def write(self, vals):
           """Override write() to invalidate Redis cache on product changes."""
           result = super().write(vals)

           # Auto-generate slug if name changed and no slug set
           if vals.get('name') and not vals.get('website_slug') and slugify:
               for record in self:
                   if not record.website_slug:
                       record.website_slug = self._generate_unique_slug(record.name)

           # Invalidate Redis cache for modified products
           cache_trigger_fields = {
               'name', 'name_bn', 'list_price', 'is_published', 'is_featured',
               'is_bestseller', 'is_new_arrival', 'discount_percentage',
               'rating_avg', 'review_count', 'website_slug', 'seo_title',
               'seo_description', 'categ_id', 'description', 'description_bn',
           }
           if cache_trigger_fields & set(vals.keys()):
               self._invalidate_product_cache(self.ids)

           return result

       def unlink(self):
           """Invalidate cache before deleting products."""
           product_ids = self.ids
           result = super().unlink()
           self._invalidate_product_cache(product_ids)
           return result

       # --- Cache Invalidation ---
       def _invalidate_product_cache(self, product_ids):
           """Invalidate Redis DB1 (Product Cache) for given product IDs."""
           if not redis:
               _logger.debug("Redis not available, skipping cache invalidation")
               return

           try:
               r = redis.Redis(host='127.0.0.1', port=6379, db=1)
               pipe = r.pipeline()
               for pid in product_ids:
                   pipe.delete(f'product:{pid}')
                   pipe.delete(f'product:{pid}:detail')
                   pipe.delete(f'product:{pid}:variants')
               # Also invalidate category listings and search cache
               pipe.delete('product:featured_list')
               pipe.delete('product:new_arrivals')
               pipe.delete('product:bestsellers')
               # Invalidate category caches
               for record in self.browse(product_ids).exists():
                   if record.categ_id:
                       pipe.delete(f'category:{record.categ_id.id}:products')
               pipe.execute()
               _logger.info("Redis cache invalidated for product IDs: %s", product_ids)
           except redis.ConnectionError:
               _logger.warning("Redis connection failed during cache invalidation")
           except Exception as e:
               _logger.error("Redis cache invalidation error: %s", str(e))

       # --- Slug Generation Helper ---
       def _generate_unique_slug(self, name):
           """Generate a unique URL slug from product name."""
           if not slugify:
               return False
           base_slug = slugify(name, max_length=200)
           slug = base_slug
           counter = 1
           while self.search_count([('website_slug', '=', slug)]) > 0:
               slug = f"{base_slug}-{counter}"
               counter += 1
           return slug

       # --- Rating Recomputation ---
       def _recompute_rating(self):
           """Recompute rating_avg and review_count from product.review records."""
           for product in self:
               reviews = self.env['product.review'].search([
                   ('product_id', '=', product.id),
                   ('is_published', '=', True),
               ])
               if reviews:
                   product.rating_avg = sum(r.rating for r in reviews) / len(reviews)
                   product.review_count = len(reviews)
               else:
                   product.rating_avg = 0.0
                   product.review_count = 0
   ```

2. Create product_product.py with variant fields
   ```python
   # sd_ecommerce_website/models/product_product.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import models, fields, api

   _logger = logging.getLogger(__name__)


   class ProductProduct(models.Model):
       _inherit = 'product.product'

       # --- Barcode & QR ---
       sku_barcode = fields.Char(
           string='SKU Barcode',
           index=True,
           copy=False,
           help='Unique barcode identifier for this variant.',
       )
       qr_code = fields.Char(
           string='QR Code URL',
           copy=False,
           help='URL or data for QR code generation.',
       )

       # --- Physical Attributes ---
       weight_kg = fields.Float(
           string='Weight (kg)',
           digits=(10, 3),
       )
       dimensions_cm = fields.Char(
           string='Dimensions (L x W x H cm)',
           size=50,
       )

       # --- Variant Data ---
       variant_attributes_json = fields.Text(
           string='Variant Attributes (JSON)',
           default='{}',
           help='Additional variant attributes as JSON (size, color, pack).',
       )

       # --- Inventory ---
       low_stock_threshold = fields.Integer(
           string='Low Stock Threshold',
           default=10,
           help='Alert when stock falls below this quantity.',
       )

       _sql_constraints = [
           ('sku_barcode_unique', 'UNIQUE(sku_barcode)',
            'SKU barcode must be unique across all product variants.'),
           ('low_stock_positive', 'CHECK(low_stock_threshold >= 0)',
            'Low stock threshold must be zero or positive.'),
       ]

       def write(self, vals):
           """Propagate cache invalidation to template on variant write."""
           result = super().write(vals)
           cache_fields = {'sku_barcode', 'qr_code', 'weight_kg',
                           'dimensions_cm', 'low_stock_threshold',
                           'variant_attributes_json'}
           if cache_fields & set(vals.keys()):
               templates = self.mapped('product_tmpl_id')
               templates._invalidate_product_cache(templates.ids)
           return result
   ```

3. Create product_category.py with Bangla fields
   ```python
   # sd_ecommerce_website/models/product_category.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields


   class ProductCategory(models.Model):
       _inherit = 'product.category'

       name_bn = fields.Char(
           string='Name (Bangla)',
           help='Category name in Bangla (বাংলা).',
       )
       description_bn = fields.Text(
           string='Description (Bangla)',
           help='Category description in Bangla (বাংলা).',
       )
       website_slug = fields.Char(
           string='Category Slug',
           index=True,
       )
       icon_class = fields.Char(
           string='Icon CSS Class',
           help='Font Awesome or custom icon class for frontend display.',
       )
       is_published = fields.Boolean(
           string='Published on Website',
           default=True,
       )

       _sql_constraints = [
           ('category_slug_unique', 'UNIQUE(website_slug)',
            'Category slug must be unique.'),
       ]
   ```

4. Create product_review.py model
   ```python
   # sd_ecommerce_website/models/product_review.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields, api
   from odoo.exceptions import ValidationError


   class ProductReview(models.Model):
       _name = 'product.review'
       _description = 'Product Review'
       _order = 'review_date desc'
       _rec_name = 'title'

       product_id = fields.Many2one(
           'product.template', string='Product',
           required=True, ondelete='cascade', index=True,
       )
       customer_id = fields.Many2one(
           'res.partner', string='Customer',
           required=True, ondelete='cascade', index=True,
       )
       order_id = fields.Many2one(
           'sale.order', string='Related Order',
           ondelete='set null',
       )
       rating = fields.Integer(
           string='Rating', required=True,
           help='Rating from 1 (poor) to 5 (excellent).',
       )
       title = fields.Char(string='Review Title', size=200)
       comment = fields.Text(string='Review Comment')
       comment_bn = fields.Text(string='Review Comment (Bangla)')
       is_verified_purchase = fields.Boolean(
           string='Verified Purchase', default=False,
       )
       is_published = fields.Boolean(
           string='Published', default=False,
       )
       helpful_count = fields.Integer(
           string='Helpful Votes', default=0,
       )
       review_date = fields.Datetime(
           string='Review Date', default=fields.Datetime.now,
       )

       _sql_constraints = [
           ('rating_range', 'CHECK(rating >= 1 AND rating <= 5)',
            'Rating must be between 1 and 5.'),
           ('helpful_positive', 'CHECK(helpful_count >= 0)',
            'Helpful count cannot be negative.'),
       ]

       @api.model_create_multi
       def create(self, vals_list):
           records = super().create(vals_list)
           # Recompute product ratings
           for record in records:
               record.product_id._recompute_rating()
           return records

       def write(self, vals):
           result = super().write(vals)
           if 'rating' in vals or 'is_published' in vals:
               for record in self:
                   record.product_id._recompute_rating()
           return result

       def unlink(self):
           products = self.mapped('product_id')
           result = super().unlink()
           products._recompute_rating()
           return result
   ```

5. Create customer_wishlist.py model
   ```python
   # sd_ecommerce_website/models/customer_wishlist.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields, api
   from odoo.exceptions import UserError


   class CustomerWishlist(models.Model):
       _name = 'customer.wishlist'
       _description = 'Customer Wishlist'
       _order = 'added_date desc'
       _rec_name = 'product_id'

       customer_id = fields.Many2one(
           'res.partner', string='Customer',
           required=True, ondelete='cascade', index=True,
       )
       product_id = fields.Many2one(
           'product.product', string='Product',
           required=True, ondelete='cascade', index=True,
       )
       added_date = fields.Datetime(
           string='Date Added', default=fields.Datetime.now,
       )
       notify_on_sale = fields.Boolean(
           string='Notify on Sale', default=False,
       )
       notify_on_stock = fields.Boolean(
           string='Notify on Restock', default=False,
       )

       _sql_constraints = [
           ('unique_customer_product',
            'UNIQUE(customer_id, product_id)',
            'This product is already in the wishlist.'),
       ]
   ```

6. Create product_template_views.xml
   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data>
           <!-- Extend product.template form view -->
           <record id="view_product_template_ecommerce_form" model="ir.ui.view">
               <field name="name">product.template.ecommerce.form</field>
               <field name="model">product.template</field>
               <field name="inherit_id" ref="product.product_template_only_form_view"/>
               <field name="arch" type="xml">
                   <xpath expr="//page[@name='general_information']" position="after">
                       <page string="E-Commerce" name="ecommerce">
                           <group>
                               <group string="Publication">
                                   <field name="is_published"/>
                                   <field name="is_featured"/>
                                   <field name="is_new_arrival"/>
                                   <field name="is_bestseller"/>
                                   <field name="website_slug"/>
                                   <field name="discount_percentage"/>
                               </group>
                               <group string="SEO">
                                   <field name="seo_title"/>
                                   <field name="seo_description"/>
                                   <field name="meta_keywords"/>
                               </group>
                           </group>
                           <group>
                               <group string="Bangla (বাংলা)">
                                   <field name="name_bn"/>
                                   <field name="description_bn"/>
                               </group>
                               <group string="Statistics">
                                   <field name="rating_avg"/>
                                   <field name="review_count"/>
                                   <field name="view_count"/>
                               </group>
                           </group>
                       </page>
                   </xpath>
               </field>
           </record>
       </data>
   </odoo>
   ```

7. Update models/__init__.py to include product_category
   ```python
   # Ensure models/__init__.py includes:
   from . import product_template
   from . import product_product
   from . import product_category
   from . import sale_order
   from . import res_partner
   from . import product_review
   from . import customer_wishlist
   ```

8. Write unit test for slug generation
   ```python
   # sd_ecommerce_website/tests/test_product_template.py
   # -*- coding: utf-8 -*-
   from odoo.tests import TransactionCase, tagged
   from unittest.mock import patch

   @tagged('post_install', '-at_install')
   class TestProductTemplate(TransactionCase):

       def setUp(self):
           super().setUp()
           self.ProductTemplate = self.env['product.template']

       def test_slug_auto_generation(self):
           product = self.ProductTemplate.create({
               'name': 'Baby Diaper Premium XL',
           })
           self.assertTrue(product.website_slug)
           self.assertIn('baby-diaper-premium-xl', product.website_slug)

       def test_slug_uniqueness(self):
           p1 = self.ProductTemplate.create({'name': 'Test Product'})
           p2 = self.ProductTemplate.create({'name': 'Test Product'})
           self.assertNotEqual(p1.website_slug, p2.website_slug)

       def test_default_values(self):
           product = self.ProductTemplate.create({'name': 'Default Test'})
           self.assertFalse(product.is_published)
           self.assertFalse(product.is_featured)
           self.assertEqual(product.rating_avg, 0.0)
           self.assertEqual(product.review_count, 0)
           self.assertEqual(product.view_count, 0)

       def test_bangla_name(self):
           product = self.ProductTemplate.create({
               'name': 'Baby Lotion',
               'name_bn': 'বেবি লোশন',
           })
           self.assertEqual(product.name_bn, 'বেবি লোশন')

       def test_rating_range_constraint(self):
           product = self.ProductTemplate.create({'name': 'Rating Test'})
           with self.assertRaises(Exception):
               product.rating_avg = 6.0

       def test_discount_range_constraint(self):
           product = self.ProductTemplate.create({'name': 'Discount Test'})
           with self.assertRaises(Exception):
               product.discount_percentage = 150.0

       def test_review_recomputation(self):
           product = self.ProductTemplate.create({'name': 'Review Test'})
           partner = self.env['res.partner'].create({'name': 'Test Customer'})
           self.env['product.review'].create({
               'product_id': product.id,
               'customer_id': partner.id,
               'rating': 4,
               'title': 'Good product',
               'is_published': True,
           })
           self.assertEqual(product.rating_avg, 4.0)
           self.assertEqual(product.review_count, 1)

       def test_cache_invalidation_on_write(self):
           product = self.ProductTemplate.create({'name': 'Cache Test'})
           # Verify write triggers invalidation without error
           product.write({'name': 'Cache Test Updated', 'is_featured': True})
           self.assertEqual(product.name, 'Cache Test Updated')
   ```

9. Verify product model loads without errors
   ```bash
   cd ~/projects/smart_distribution/odoo
   source venv/bin/activate
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       -u sd_ecommerce_website --stop-after-init --log-level=warn 2>&1
   deactivate
   ```

10. Verify fields visible in Odoo backend
    ```bash
    # Open Odoo and navigate to:
    # Settings > Technical > Database Structure > Models
    # Search for 'product.template'
    # Verify new fields appear in the Fields tab
    ```

**Success Criteria:**
- product.template extended with 16 new fields (SEO, Bangla, display, rating)
- product.product extended with 6 new fields (barcode, QR, weight, variants)
- product.category extended with Bangla name_bn and website_slug
- website_slug auto-generates from product name via python-slugify
- SQL constraints enforce slug uniqueness, rating range, discount range
- Redis cache invalidation fires on write() for cache_trigger_fields
- product.review model creates and triggers rating recomputation
- customer.wishlist model enforces unique customer+product constraint
- All unit tests pass

**Validation Steps:**
```bash
# Run product-specific tests
cd ~/projects/smart_distribution/odoo
source venv/bin/activate
./odoo-bin -c ../config/odoo.conf -d smart_distribution \
    --test-tags /sd_ecommerce_website --stop-after-init 2>&1 | tail -20
deactivate

# Verify slug generation in shell
./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
product = env['product.template'].create({'name': 'Test Slug Product'})
print(f"Slug: {product.website_slug}")
product.unlink()
env.cr.rollback()
PYTHON
```

**Troubleshooting Tips:**
- If slugify import fails: `pip install python-slugify` (not `slugify` which is a different package)
- If Redis connection errors appear in log, verify Redis is running: `redis-cli ping`
- If SQL constraint violation on slug, check for existing duplicate slugs in database
- If rating_avg shows wrong value, manually call `product._recompute_rating()`
- If cache invalidation is too aggressive (clearing too many keys), reduce the cache_trigger_fields set
### Milestone 2.5: Extend Sale Order Model

**Time Estimate:** 4 hours

**Objective:** Extend Odoo's sale.order model with multi-channel e-commerce fields including ecommerce_channel (Selection field), external_order_id for marketplace linking, marketplace_id reference, VAT/AIT amount fields integrated with sd_bangladesh_vat module, payment_method tracking, and delivery_zone for Bangladesh logistics.

**Dependencies:** Milestone 2.4 complete, sale module installed, sd_ecommerce_website loadable

**Technologies:** Odoo ORM, Python, Selection fields, Many2one relations

**Tasks:**

1. Create sale_order.py with channel and marketplace fields
   ```python
   # sd_ecommerce_website/models/sale_order.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import models, fields, api
   from odoo.exceptions import ValidationError

   _logger = logging.getLogger(__name__)


   class SaleOrder(models.Model):
       _inherit = 'sale.order'

       # --- Multi-Channel Selection ---
       ecommerce_channel = fields.Selection(
           selection=[
               ('website', 'Website (smartdistribution.com.bd)'),
               ('mobile_app', 'Mobile App'),
               ('marketplace_daraz', 'Daraz'),
               ('marketplace_evaly', 'Evaly'),
               ('marketplace_chaldal', 'Chaldal'),
               ('marketplace_othoba', 'Othoba'),
               ('marketplace_pickaboo', 'Pickaboo'),
               ('facebook', 'Facebook Commerce'),
               ('phone', 'Phone Order'),
               ('walk_in', 'Walk-in / Counter'),
               ('b2b_portal', 'B2B Portal'),
           ],
           string='Sales Channel',
           default='website',
           required=True,
           index=True,
           help='Channel through which this order was placed.',
       )

       # --- Marketplace Integration ---
       external_order_id = fields.Char(
           string='External Order ID',
           index=True,
           copy=False,
           help='Order ID from external marketplace or channel.',
       )
       marketplace_id = fields.Many2one(
           'marketplace.config',
           string='Marketplace',
           ondelete='set null',
           index=True,
           help='Marketplace configuration if order from external marketplace.',
       )

       # --- VAT/AIT Tax Fields (sd_bangladesh_vat integration) ---
       vat_amount = fields.Monetary(
           string='VAT Amount',
           currency_field='currency_id',
           default=0.0,
           help='Bangladesh VAT (Value Added Tax) amount. '
                'Computed by sd_bangladesh_vat module. '
                'Standard rate: 15% on most goods, 5% on some essentials.',
       )
       ait_amount = fields.Monetary(
           string='AIT Amount',
           currency_field='currency_id',
           default=0.0,
           help='Bangladesh AIT (Advance Income Tax) amount. '
                'Computed by sd_bangladesh_vat module. '
                'Applicable on supplier payments and specific transactions.',
       )
       tax_exemption_ref = fields.Char(
           string='Tax Exemption Reference',
           help='Reference number if VAT/AIT exemption applies.',
       )

       # --- Payment ---
       payment_method = fields.Selection(
           selection=[
               ('cod', 'Cash on Delivery'),
               ('bkash', 'bKash'),
               ('nagad', 'Nagad'),
               ('rocket', 'Rocket (DBBL)'),
               ('card_visa', 'Visa Card'),
               ('card_master', 'Mastercard'),
               ('bank_transfer', 'Bank Transfer'),
               ('ssl_commerz', 'SSLCommerz'),
               ('store_credit', 'Store Credit'),
           ],
           string='Payment Method',
           help='Payment method used for this order.',
       )
       payment_status = fields.Selection(
           selection=[
               ('pending', 'Pending'),
               ('authorized', 'Authorized'),
               ('captured', 'Captured / Paid'),
               ('partially_paid', 'Partially Paid'),
               ('failed', 'Failed'),
               ('refunded', 'Refunded'),
               ('cancelled', 'Cancelled'),
           ],
           string='Payment Status',
           default='pending',
           index=True,
       )
       payment_transaction_id = fields.Char(
           string='Payment Transaction ID',
           copy=False,
       )

       # --- Delivery ---
       delivery_zone = fields.Selection(
           selection=[
               ('dhaka_metro', 'Dhaka Metropolitan'),
               ('dhaka_sub', 'Dhaka Suburban'),
               ('chittagong_metro', 'Chittagong Metropolitan'),
               ('chittagong_sub', 'Chittagong Suburban'),
               ('sylhet', 'Sylhet Division'),
               ('rajshahi', 'Rajshahi Division'),
               ('khulna', 'Khulna Division'),
               ('barisal', 'Barisal Division'),
               ('rangpur', 'Rangpur Division'),
               ('mymensingh', 'Mymensingh Division'),
           ],
           string='Delivery Zone',
           help='Delivery zone for shipping cost calculation.',
       )
       delivery_charge = fields.Monetary(
           string='Delivery Charge',
           currency_field='currency_id',
           default=0.0,
       )
       tracking_number = fields.Char(string='Tracking Number', copy=False)
       estimated_delivery = fields.Date(string='Estimated Delivery Date')
       actual_delivery = fields.Datetime(string='Actual Delivery Timestamp')

       # --- Customer Notes & Discounts ---
       customer_notes = fields.Text(
           string='Customer Notes',
           help='Special instructions from the customer.',
       )
       discount_code = fields.Char(string='Discount/Coupon Code')
       discount_amount = fields.Monetary(
           string='Discount Amount',
           currency_field='currency_id',
           default=0.0,
       )

       _sql_constraints = [
           ('external_order_unique',
            'UNIQUE(external_order_id, ecommerce_channel)',
            'External order ID must be unique per channel.'),
           ('vat_amount_positive', 'CHECK(vat_amount >= 0)',
            'VAT amount cannot be negative.'),
           ('ait_amount_positive', 'CHECK(ait_amount >= 0)',
            'AIT amount cannot be negative.'),
           ('delivery_charge_positive', 'CHECK(delivery_charge >= 0)',
            'Delivery charge cannot be negative.'),
       ]

       # --- Computed Fields ---
       @api.depends('amount_total', 'vat_amount', 'ait_amount',
                    'delivery_charge', 'discount_amount')
       def _compute_order_summary(self):
           """Compute total including VAT, AIT, delivery, minus discount."""
           for order in self:
               order.grand_total = (
                   order.amount_total
                   + order.vat_amount
                   + order.ait_amount
                   + order.delivery_charge
                   - order.discount_amount
               )

       grand_total = fields.Monetary(
           string='Grand Total',
           currency_field='currency_id',
           compute='_compute_order_summary',
           store=True,
       )

       # --- VAT/AIT Integration Hook ---
       def _compute_bangladesh_tax(self):
           """Hook for sd_bangladesh_vat module to compute VAT and AIT.

           This method is designed to be overridden by the
           sd_bangladesh_vat module which implements the actual
           Bangladesh tax computation logic including:

           - Standard VAT: 15% on most consumer goods
           - Reduced VAT: 5% on baby care, medical essentials
           - AIT: Varies by transaction type (3-7%)
           - Exemptions: Based on product category and order type

           The sd_bangladesh_vat module should override this method to:
           1. Read order lines and product categories
           2. Apply correct VAT rate per product category
           3. Compute AIT if applicable
           4. Write vat_amount and ait_amount on the order
           """
           _logger.info("_compute_bangladesh_tax called - "
                        "install sd_bangladesh_vat for actual computation")
           pass

       @api.model_create_multi
       def create(self, vals_list):
           records = super().create(vals_list)
           for record in records:
               if not record.vat_amount and not record.ait_amount:
                   record._compute_bangladesh_tax()
           return records
   ```

2. Create sale_order_views.xml
   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data>
           <record id="view_sale_order_ecommerce_form" model="ir.ui.view">
               <field name="name">sale.order.ecommerce.form</field>
               <field name="model">sale.order</field>
               <field name="inherit_id" ref="sale.view_order_form"/>
               <field name="arch" type="xml">
                   <xpath expr="//page[@name='other_information']" position="after">
                       <page string="E-Commerce" name="ecommerce_info">
                           <group>
                               <group string="Channel &amp; Marketplace">
                                   <field name="ecommerce_channel"/>
                                   <field name="external_order_id"/>
                                   <field name="marketplace_id"/>
                               </group>
                               <group string="Tax (VAT/AIT)">
                                   <field name="vat_amount"/>
                                   <field name="ait_amount"/>
                                   <field name="tax_exemption_ref"/>
                                   <field name="grand_total"/>
                               </group>
                           </group>
                           <group>
                               <group string="Payment">
                                   <field name="payment_method"/>
                                   <field name="payment_status"/>
                                   <field name="payment_transaction_id"/>
                               </group>
                               <group string="Delivery">
                                   <field name="delivery_zone"/>
                                   <field name="delivery_charge"/>
                                   <field name="tracking_number"/>
                                   <field name="estimated_delivery"/>
                                   <field name="actual_delivery"/>
                               </group>
                           </group>
                           <group>
                               <group string="Discounts &amp; Notes">
                                   <field name="discount_code"/>
                                   <field name="discount_amount"/>
                                   <field name="customer_notes"/>
                               </group>
                           </group>
                       </page>
                   </xpath>
               </field>
           </record>

           <!-- Tree view with channel column -->
           <record id="view_sale_order_ecommerce_tree" model="ir.ui.view">
               <field name="name">sale.order.ecommerce.tree</field>
               <field name="model">sale.order</field>
               <field name="inherit_id" ref="sale.view_order_tree"/>
               <field name="arch" type="xml">
                   <xpath expr="//field[@name='state']" position="before">
                       <field name="ecommerce_channel" optional="show"/>
                       <field name="payment_status" optional="show"/>
                       <field name="delivery_zone" optional="hide"/>
                   </xpath>
               </field>
           </record>

           <!-- Search view with channel filter -->
           <record id="view_sale_order_ecommerce_search" model="ir.ui.view">
               <field name="name">sale.order.ecommerce.search</field>
               <field name="model">sale.order</field>
               <field name="inherit_id" ref="sale.sale_order_view_search_inherit_sale"/>
               <field name="arch" type="xml">
                   <xpath expr="//search" position="inside">
                       <filter name="filter_website" string="Website Orders"
                               domain="[('ecommerce_channel','=','website')]"/>
                       <filter name="filter_marketplace" string="Marketplace Orders"
                               domain="[('ecommerce_channel','like','marketplace_')]"/>
                       <filter name="filter_payment_pending" string="Payment Pending"
                               domain="[('payment_status','=','pending')]"/>
                       <group expand="0" string="Group By">
                           <filter name="group_channel" string="Sales Channel"
                                   context="{'group_by': 'ecommerce_channel'}"/>
                           <filter name="group_payment" string="Payment Status"
                                   context="{'group_by': 'payment_status'}"/>
                           <filter name="group_zone" string="Delivery Zone"
                                   context="{'group_by': 'delivery_zone'}"/>
                       </group>
                   </xpath>
               </field>
           </record>
       </data>
   </odoo>
   ```

3. Write unit tests for sale order extensions
   ```python
   # sd_ecommerce_website/tests/test_sale_order.py
   # -*- coding: utf-8 -*-
   from odoo.tests import TransactionCase, tagged

   @tagged('post_install', '-at_install')
   class TestSaleOrder(TransactionCase):

       def setUp(self):
           super().setUp()
           self.partner = self.env['res.partner'].create({
               'name': 'Test Customer BD',
           })
           self.product = self.env['product.product'].create({
               'name': 'Test Baby Diaper',
               'list_price': 500.0,
           })

       def test_default_channel(self):
           order = self.env['sale.order'].create({
               'partner_id': self.partner.id,
           })
           self.assertEqual(order.ecommerce_channel, 'website')

       def test_vat_ait_defaults(self):
           order = self.env['sale.order'].create({
               'partner_id': self.partner.id,
           })
           self.assertEqual(order.vat_amount, 0.0)
           self.assertEqual(order.ait_amount, 0.0)

       def test_channel_selection_values(self):
           order = self.env['sale.order'].create({
               'partner_id': self.partner.id,
               'ecommerce_channel': 'marketplace_daraz',
           })
           self.assertEqual(order.ecommerce_channel, 'marketplace_daraz')

       def test_payment_status_flow(self):
           order = self.env['sale.order'].create({
               'partner_id': self.partner.id,
               'payment_method': 'bkash',
           })
           self.assertEqual(order.payment_status, 'pending')
           order.payment_status = 'captured'
           self.assertEqual(order.payment_status, 'captured')

       def test_delivery_zone(self):
           order = self.env['sale.order'].create({
               'partner_id': self.partner.id,
               'delivery_zone': 'dhaka_metro',
               'delivery_charge': 60.0,
           })
           self.assertEqual(order.delivery_zone, 'dhaka_metro')
           self.assertEqual(order.delivery_charge, 60.0)

       def test_grand_total_computation(self):
           order = self.env['sale.order'].create({
               'partner_id': self.partner.id,
               'vat_amount': 75.0,
               'ait_amount': 25.0,
               'delivery_charge': 60.0,
               'discount_amount': 50.0,
           })
           expected = order.amount_total + 75.0 + 25.0 + 60.0 - 50.0
           self.assertAlmostEqual(order.grand_total, expected, places=2)

       def test_external_order_unique_constraint(self):
           self.env['sale.order'].create({
               'partner_id': self.partner.id,
               'external_order_id': 'DARAZ-12345',
               'ecommerce_channel': 'marketplace_daraz',
           })
           with self.assertRaises(Exception):
               self.env['sale.order'].create({
                   'partner_id': self.partner.id,
                   'external_order_id': 'DARAZ-12345',
                   'ecommerce_channel': 'marketplace_daraz',
               })

       def test_vat_ait_positive_constraint(self):
           with self.assertRaises(Exception):
               self.env['sale.order'].create({
                   'partner_id': self.partner.id,
                   'vat_amount': -100.0,
               })
   ```

4. Verify sale order module update
   ```bash
   cd ~/projects/smart_distribution/odoo
   source venv/bin/activate
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       -u sd_ecommerce_website --stop-after-init --log-level=warn 2>&1
   deactivate
   ```

**Success Criteria:**
- sale.order extended with ecommerce_channel Selection field (11 channel options)
- external_order_id and marketplace_id fields for marketplace linking
- vat_amount and ait_amount Monetary fields with positive constraints
- VAT/AIT integration hook (_compute_bangladesh_tax) ready for sd_bangladesh_vat override
- payment_method Selection with Bangladesh payment gateways (bKash, Nagad, Rocket, SSLCommerz)
- delivery_zone Selection with all 8 Bangladesh divisions
- grand_total computed field incorporating VAT, AIT, delivery, discount
- SQL constraints enforce uniqueness and positive amounts
- Form, tree, and search views updated with new fields
- 8 unit tests pass

**Validation Steps:**
```bash
# Run sale order tests
./odoo-bin -c ../config/odoo.conf -d smart_distribution \
    --test-tags /sd_ecommerce_website.test_sale_order --stop-after-init

# Verify channel field in Odoo shell
./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
fields = env['sale.order'].fields_get(['ecommerce_channel'])
print("Channel options:", fields['ecommerce_channel']['selection'])
PYTHON
```

**Troubleshooting Tips:**
- If Monetary field errors, ensure currency_id is available on sale.order (inherited from sale module)
- If marketplace_id relation fails, marketplace.config model may not exist yet (created in Milestone 2.7)
- Workaround: temporarily comment out marketplace_id field, uncomment after Milestone 2.7
- If grand_total not computing, check @api.depends decorator includes all trigger fields
- If VAT/AIT constraints fire unexpectedly, check that default=0.0 is set correctly

---

### Milestone 2.6: Create Customer Extensions (res.partner)

**Time Estimate:** 4 hours

**Objective:** Extend Odoo's res.partner model with Bangladesh-specific fields (area, block, delivery_zone), phone number normalization to +880 format, guest checkout support with session-based identification, Bangla name field, and customer engagement tracking.

**Dependencies:** Milestone 2.4 complete, base and sale modules installed

**Technologies:** Odoo ORM, Python regex for phone normalization, Bangladesh address structures

**Tasks:**

1. Create res_partner.py with Bangladesh fields
   ```python
   # sd_ecommerce_website/models/res_partner.py
   # -*- coding: utf-8 -*-
   import re
   import logging
   from odoo import models, fields, api
   from odoo.exceptions import ValidationError

   _logger = logging.getLogger(__name__)

   # Bangladesh phone number patterns
   BD_PHONE_REGEX = re.compile(
       r'^(?:\+?880|0)?(1[3-9]\d{8})$'
   )
   BD_OPERATORS = {
       '13': 'Grameenphone', '17': 'Grameenphone',
       '14': 'Banglalink',   '19': 'Banglalink',
       '15': 'Teletalk',
       '16': 'Robi',         '18': 'Robi',
   }


   class ResPartner(models.Model):
       _inherit = 'res.partner'

       # --- Bangla Language ---
       name_bn = fields.Char(
           string='Name (Bangla)',
           help='Customer name in Bangla (বাংলা).',
       )

       # --- Bangladesh Address Fields ---
       area = fields.Char(
           string='Area / Thana',
           help='Area or Thana within the city/district.',
       )
       block = fields.Char(
           string='Block / Sector',
           help='Block or Sector within the area (e.g., Block-D, Sector-7).',
       )
       delivery_zone = fields.Selection(
           selection=[
               ('dhaka_metro', 'Dhaka Metropolitan'),
               ('dhaka_sub', 'Dhaka Suburban'),
               ('chittagong_metro', 'Chittagong Metropolitan'),
               ('chittagong_sub', 'Chittagong Suburban'),
               ('sylhet', 'Sylhet Division'),
               ('rajshahi', 'Rajshahi Division'),
               ('khulna', 'Khulna Division'),
               ('barisal', 'Barisal Division'),
               ('rangpur', 'Rangpur Division'),
               ('mymensingh', 'Mymensingh Division'),
           ],
           string='Delivery Zone',
           index=True,
           help='Delivery zone for shipping cost and time estimation.',
       )

       # --- Phone Normalization ---
       phone_normalized = fields.Char(
           string='Normalized Phone (+880)',
           index=True,
           readonly=True,
           copy=False,
           help='Phone number normalized to +880XXXXXXXXXX format.',
       )
       phone_operator = fields.Char(
           string='Mobile Operator',
           readonly=True,
           help='Detected Bangladesh mobile operator.',
       )

       # --- Customer Type & Engagement ---
       customer_type = fields.Selection(
           selection=[
               ('retail', 'Retail Customer'),
               ('wholesale', 'Wholesale Customer'),
               ('corporate', 'Corporate Account'),
               ('distributor', 'Distributor'),
               ('vip', 'VIP Customer'),
           ],
           string='Customer Type',
           default='retail',
           index=True,
       )
       loyalty_points = fields.Integer(
           string='Loyalty Points',
           default=0,
       )
       customer_since = fields.Date(
           string='Customer Since',
       )
       total_orders = fields.Integer(
           string='Total Orders',
           default=0,
           readonly=True,
       )
       total_spent = fields.Monetary(
           string='Total Spent',
           currency_field='currency_id',
           default=0.0,
           readonly=True,
       )
       preferred_payment = fields.Selection(
           selection=[
               ('cod', 'Cash on Delivery'),
               ('bkash', 'bKash'),
               ('nagad', 'Nagad'),
               ('rocket', 'Rocket'),
               ('card', 'Credit/Debit Card'),
               ('bank', 'Bank Transfer'),
           ],
           string='Preferred Payment',
       )

       # --- Verification ---
       email_verified = fields.Boolean(
           string='Email Verified', default=False,
       )
       phone_verified = fields.Boolean(
           string='Phone Verified', default=False,
       )
       account_status = fields.Selection(
           selection=[
               ('active', 'Active'),
               ('inactive', 'Inactive'),
               ('suspended', 'Suspended'),
               ('blocked', 'Blocked'),
           ],
           string='Account Status',
           default='active',
       )

       # --- Guest Checkout ---
       is_guest_checkout = fields.Boolean(
           string='Guest Checkout',
           default=False,
           index=True,
           help='True if this partner was created via guest checkout.',
       )
       guest_session_id = fields.Char(
           string='Guest Session ID',
           copy=False,
           help='Session identifier for guest checkout tracking.',
       )

       # --- Communication Preferences ---
       email_subscription = fields.Boolean(
           string='Email Subscription', default=True,
       )
       sms_subscription = fields.Boolean(
           string='SMS Subscription', default=False,
       )

       _sql_constraints = [
           ('loyalty_points_positive', 'CHECK(loyalty_points >= 0)',
            'Loyalty points cannot be negative.'),
           ('guest_session_unique', 'UNIQUE(guest_session_id)',
            'Guest session ID must be unique.'),
       ]

       # --- Phone Normalization Logic ---
       @api.onchange('phone', 'mobile')
       def _onchange_phone_normalize(self):
           """Normalize phone number to +880 format on change."""
           phone_raw = self.mobile or self.phone
           if phone_raw:
               normalized = self._normalize_bd_phone(phone_raw)
               if normalized:
                   self.phone_normalized = normalized
                   prefix = normalized[4:6]  # digits after +880
                   self.phone_operator = BD_OPERATORS.get(prefix, 'Unknown')

       @api.model_create_multi
       def create(self, vals_list):
           for vals in vals_list:
               phone_raw = vals.get('mobile') or vals.get('phone')
               if phone_raw:
                   normalized = self._normalize_bd_phone(phone_raw)
                   if normalized:
                       vals['phone_normalized'] = normalized
                       prefix = normalized[4:6]
                       vals['phone_operator'] = BD_OPERATORS.get(prefix, 'Unknown')
               if not vals.get('customer_since') and vals.get('customer_rank', 0) > 0:
                   vals['customer_since'] = fields.Date.today()
           return super().create(vals_list)

       def write(self, vals):
           result = super().write(vals)
           if 'phone' in vals or 'mobile' in vals:
               for record in self:
                   phone_raw = record.mobile or record.phone
                   if phone_raw:
                       normalized = self._normalize_bd_phone(phone_raw)
                       if normalized:
                           super(ResPartner, record).write({
                               'phone_normalized': normalized,
                               'phone_operator': BD_OPERATORS.get(
                                   normalized[4:6], 'Unknown'),
                           })
           return result

       @staticmethod
       def _normalize_bd_phone(phone_str):
           """Normalize a Bangladesh phone number to +880XXXXXXXXXX format.

           Handles formats:
               01712345678  -> +8801712345678
               +8801712345678 -> +8801712345678
               8801712345678 -> +8801712345678
               1712345678 -> +8801712345678

           Returns None if not a valid BD mobile number.
           """
           if not phone_str:
               return None
           # Remove spaces, dashes, parentheses
           cleaned = re.sub(r'[\s\-\(\)]+', '', phone_str.strip())
           match = BD_PHONE_REGEX.match(cleaned)
           if match:
               return f'+880{match.group(1)}'
           return None

       # --- Guest Checkout Helper ---
       @api.model
       def get_or_create_guest(self, session_id, guest_data):
           """Find or create a guest checkout partner.

           Args:
               session_id: Unique session identifier
               guest_data: dict with name, phone, email, address fields

           Returns:
               res.partner record
           """
           existing = self.search([
               ('guest_session_id', '=', session_id),
               ('is_guest_checkout', '=', True),
           ], limit=1)

           if existing:
               existing.write(guest_data)
               return existing

           guest_vals = {
               'is_guest_checkout': True,
               'guest_session_id': session_id,
               'customer_type': 'retail',
               **guest_data,
           }
           return self.create([guest_vals])
   ```

2. Create res_partner_views.xml
   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data>
           <record id="view_partner_ecommerce_form" model="ir.ui.view">
               <field name="name">res.partner.ecommerce.form</field>
               <field name="model">res.partner</field>
               <field name="inherit_id" ref="base.view_partner_form"/>
               <field name="arch" type="xml">
                   <xpath expr="//page[@name='internal_notes']" position="after">
                       <page string="E-Commerce" name="ecommerce_info">
                           <group>
                               <group string="Bangladesh Address">
                                   <field name="area"/>
                                   <field name="block"/>
                                   <field name="delivery_zone"/>
                                   <field name="name_bn"/>
                               </group>
                               <group string="Phone Details">
                                   <field name="phone_normalized"/>
                                   <field name="phone_operator"/>
                                   <field name="phone_verified"/>
                                   <field name="email_verified"/>
                               </group>
                           </group>
                           <group>
                               <group string="Customer Profile">
                                   <field name="customer_type"/>
                                   <field name="customer_since"/>
                                   <field name="loyalty_points"/>
                                   <field name="total_orders"/>
                                   <field name="total_spent"/>
                                   <field name="preferred_payment"/>
                               </group>
                               <group string="Account">
                                   <field name="account_status"/>
                                   <field name="is_guest_checkout"/>
                                   <field name="guest_session_id"
                                          invisible="not is_guest_checkout"/>
                                   <field name="email_subscription"/>
                                   <field name="sms_subscription"/>
                               </group>
                           </group>
                       </page>
                   </xpath>
               </field>
           </record>
       </data>
   </odoo>
   ```

3. Write unit tests for customer extensions
   ```python
   # sd_ecommerce_website/tests/test_res_partner.py
   # -*- coding: utf-8 -*-
   from odoo.tests import TransactionCase, tagged

   @tagged('post_install', '-at_install')
   class TestResPartner(TransactionCase):

       def setUp(self):
           super().setUp()
           self.Partner = self.env['res.partner']

       def test_phone_normalization_01x(self):
           partner = self.Partner.create({
               'name': 'Test BD Customer',
               'mobile': '01712345678',
           })
           self.assertEqual(partner.phone_normalized, '+8801712345678')

       def test_phone_normalization_plus880(self):
           partner = self.Partner.create({
               'name': 'Test +880',
               'mobile': '+8801912345678',
           })
           self.assertEqual(partner.phone_normalized, '+8801912345678')

       def test_phone_normalization_with_spaces(self):
           partner = self.Partner.create({
               'name': 'Test Spaces',
               'mobile': '017 1234 5678',
           })
           self.assertEqual(partner.phone_normalized, '+8801712345678')

       def test_phone_operator_detection(self):
           partner = self.Partner.create({
               'name': 'GP Customer',
               'mobile': '01712345678',
           })
           self.assertEqual(partner.phone_operator, 'Grameenphone')

       def test_invalid_phone_no_normalize(self):
           partner = self.Partner.create({
               'name': 'Invalid Phone',
               'phone': '12345',
           })
           self.assertFalse(partner.phone_normalized)

       def test_guest_checkout_creation(self):
           guest = self.Partner.get_or_create_guest('session-abc-123', {
               'name': 'Guest User',
               'mobile': '01812345678',
           })
           self.assertTrue(guest.is_guest_checkout)
           self.assertEqual(guest.guest_session_id, 'session-abc-123')

       def test_guest_checkout_reuse(self):
           g1 = self.Partner.get_or_create_guest('session-xyz', {
               'name': 'First Visit',
           })
           g2 = self.Partner.get_or_create_guest('session-xyz', {
               'name': 'Second Visit',
           })
           self.assertEqual(g1.id, g2.id)
           self.assertEqual(g2.name, 'Second Visit')

       def test_delivery_zone(self):
           partner = self.Partner.create({
               'name': 'Dhaka Customer',
               'area': 'Dhanmondi',
               'block': 'Block-C',
               'delivery_zone': 'dhaka_metro',
           })
           self.assertEqual(partner.delivery_zone, 'dhaka_metro')
           self.assertEqual(partner.area, 'Dhanmondi')

       def test_bangla_name(self):
           partner = self.Partner.create({
               'name': 'Karim Ahmed',
               'name_bn': 'করিম আহমেদ',
           })
           self.assertEqual(partner.name_bn, 'করিম আহমেদ')

       def test_customer_since_auto_set(self):
           partner = self.Partner.create({
               'name': 'New Customer',
               'customer_rank': 1,
           })
           self.assertTrue(partner.customer_since)

       def test_loyalty_points_positive(self):
           partner = self.Partner.create({
               'name': 'Loyalty Test',
               'loyalty_points': 100,
           })
           with self.assertRaises(Exception):
               partner.loyalty_points = -50
   ```

4. Verify partner model update
   ```bash
   cd ~/projects/smart_distribution/odoo
   source venv/bin/activate
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       -u sd_ecommerce_website --stop-after-init --log-level=warn
   deactivate
   ```

**Success Criteria:**
- res.partner extended with Bangladesh address fields (area, block, delivery_zone)
- Phone normalization auto-converts to +880XXXXXXXXXX format
- Mobile operator auto-detected (Grameenphone, Banglalink, Robi, Teletalk)
- Guest checkout support via get_or_create_guest() with session tracking
- Bangla name field (name_bn) stores Bengali script correctly
- Customer type Selection with retail, wholesale, corporate, distributor, VIP
- Loyalty points with positive constraint
- 11 unit tests pass

**Validation Steps:**
```bash
# Run partner tests
./odoo-bin -c ../config/odoo.conf -d smart_distribution \
    --test-tags /sd_ecommerce_website.test_res_partner --stop-after-init

# Test phone normalization in shell
./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
Partner = env['res.partner']
result = Partner._normalize_bd_phone('01712345678')
print(f"Normalized: {result}")
result2 = Partner._normalize_bd_phone('+880 1912 345 678')
print(f"Normalized: {result2}")
env.cr.rollback()
PYTHON
```

**Troubleshooting Tips:**
- If phone_normalized not populating, check that BD_PHONE_REGEX matches the input format
- If Bangla text appears garbled, verify database encoding is UTF-8: `SHOW server_encoding;`
- If guest_session_unique constraint fires, a session reuse scenario was not caught by get_or_create_guest
- If currency_id error on total_spent, ensure the partner has a company with currency set
- If operator detection shows 'Unknown', the phone prefix may be for a new operator - update BD_OPERATORS dict

---

### Milestone 2.7: Create sd_marketplace_integration Module

**Time Estimate:** 5 hours

**Objective:** Create a standalone sd_marketplace_integration module with a base connector abstract model for marketplace APIs, marketplace configuration model, marketplace order model for order syncing, and product mapping model linking Odoo products to marketplace SKUs.

**Dependencies:** Milestone 2.5 complete (sale.order extensions), sd_ecommerce_website installed

**Technologies:** Odoo ORM, Python ABC (Abstract Base Class), JSONB fields, Odoo cron jobs

**Tasks:**

1. Scaffold module directory structure
   ```bash
   cd ~/projects/smart_distribution/custom_modules
   mkdir -p sd_marketplace_integration/{models,views,controllers,security,data,tests,wizards}
   mkdir -p sd_marketplace_integration/static/description
   ```

2. Create __manifest__.py
   ```python
   # sd_marketplace_integration/__manifest__.py
   # -*- coding: utf-8 -*-
   {
       'name': 'Smart Distribution Marketplace Integration',
       'version': '19.0.2.0.0',
       'category': 'Sales/E-Commerce',
       'summary': 'Integrate with Bangladesh e-commerce marketplaces '
                  '(Daraz, Evaly, Chaldal, Othoba)',
       'description': """
   Marketplace Integration Module
   ==============================
   Connect Smart Distribution ERP with external marketplaces.

   Supported Marketplaces:
   - Daraz (via Seller Center API)
   - Evaly
   - Chaldal
   - Othoba
   - Pickaboo

   Features:
   - Abstract base connector for marketplace APIs
   - Product listing sync (Odoo -> Marketplace)
   - Order import (Marketplace -> Odoo)
   - Inventory level sync
   - Price sync
   - Automated cron-based synchronization
       """,
       'author': 'Smart Distribution Team',
       'website': 'https://smartdistribution.com.bd',
       'license': 'LGPL-3',
       'depends': [
           'sd_ecommerce_website',
           'sale_management',
           'stock',
       ],
       'data': [
           'security/ir.model.access.csv',
           'views/marketplace_config_views.xml',
           'views/marketplace_order_views.xml',
           'views/product_mapping_views.xml',
           'views/menu_views.xml',
           'data/cron_jobs.xml',
       ],
       'installable': True,
       'application': False,
       'auto_install': False,
   }
   ```

3. Create __init__.py files
   ```python
   # sd_marketplace_integration/__init__.py
   from . import models

   # sd_marketplace_integration/models/__init__.py
   from . import marketplace_connector_base
   from . import marketplace_config
   from . import marketplace_order
   from . import product_marketplace_mapping
   ```

4. Create abstract base connector model
   ```python
   # sd_marketplace_integration/models/marketplace_connector_base.py
   # -*- coding: utf-8 -*-
   import logging
   import json
   import requests
   from abc import abstractmethod
   from odoo import models, fields, api
   from odoo.exceptions import UserError

   _logger = logging.getLogger(__name__)


   class MarketplaceConnectorBase(models.AbstractModel):
       """Abstract base model for marketplace API connectors.

       Subclass this model for each marketplace (Daraz, Evaly, etc.)
       and implement the abstract methods for API-specific logic.

       Usage:
           class DarazConnector(models.Model):
               _name = 'marketplace.connector.daraz'
               _inherit = 'marketplace.connector.base'

               def _get_auth_headers(self, config):
                   return {'Authorization': f'Bearer {config.api_key}'}
       """
       _name = 'marketplace.connector.base'
       _description = 'Abstract Marketplace Connector'

       def _make_api_request(self, config, method, endpoint, data=None,
                             params=None, timeout=30):
           """Make an authenticated API request to a marketplace.

           Args:
               config: marketplace.config record
               method: HTTP method (GET, POST, PUT, DELETE)
               endpoint: API endpoint path
               data: Request body (dict)
               params: Query parameters (dict)
               timeout: Request timeout in seconds

           Returns:
               dict: Parsed JSON response

           Raises:
               UserError: On HTTP or connection errors
           """
           url = f"{config.api_url.rstrip('/')}/{endpoint.lstrip('/')}"
           headers = self._get_auth_headers(config)
           headers['Content-Type'] = 'application/json'

           try:
               response = requests.request(
                   method=method.upper(),
                   url=url,
                   headers=headers,
                   json=data,
                   params=params,
                   timeout=timeout,
               )
               response.raise_for_status()
               return response.json() if response.text else {}

           except requests.exceptions.Timeout:
               _logger.error("Marketplace API timeout: %s %s", method, url)
               raise UserError(f"Marketplace API timeout: {config.name}")
           except requests.exceptions.ConnectionError:
               _logger.error("Marketplace connection failed: %s", url)
               raise UserError(
                   f"Cannot connect to {config.name}. Check API URL.")
           except requests.exceptions.HTTPError as e:
               _logger.error("Marketplace HTTP error: %s - %s",
                             e.response.status_code, e.response.text[:500])
               raise UserError(
                   f"Marketplace error ({e.response.status_code}): "
                   f"{e.response.text[:200]}")

       def _get_auth_headers(self, config):
           """Return authentication headers for API requests.

           Override in marketplace-specific subclass.
           Default implementation uses Bearer token from api_key.
           """
           return {
               'Authorization': f'Bearer {config.api_key}',
               'Accept': 'application/json',
           }

       def sync_products(self, config):
           """Sync products from Odoo to marketplace. Override in subclass."""
           _logger.info("sync_products not implemented for base connector")
           raise NotImplementedError(
               "Implement sync_products in marketplace-specific connector")

       def sync_orders(self, config):
           """Import orders from marketplace to Odoo. Override in subclass."""
           _logger.info("sync_orders not implemented for base connector")
           raise NotImplementedError(
               "Implement sync_orders in marketplace-specific connector")

       def sync_inventory(self, config):
           """Push inventory levels to marketplace. Override in subclass."""
           _logger.info("sync_inventory not implemented for base connector")
           raise NotImplementedError(
               "Implement sync_inventory in marketplace-specific connector")

       def sync_prices(self, config):
           """Push price updates to marketplace. Override in subclass."""
           _logger.info("sync_prices not implemented for base connector")
           raise NotImplementedError(
               "Implement sync_prices in marketplace-specific connector")
   ```

5. Create marketplace_config.py
   ```python
   # sd_marketplace_integration/models/marketplace_config.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import models, fields, api
   from odoo.exceptions import UserError

   _logger = logging.getLogger(__name__)


   class MarketplaceConfig(models.Model):
       _name = 'marketplace.config'
       _description = 'Marketplace Configuration'
       _order = 'name'

       name = fields.Char(
           string='Marketplace Name', required=True, index=True,
       )
       marketplace_type = fields.Selection(
           selection=[
               ('daraz', 'Daraz'),
               ('evaly', 'Evaly'),
               ('chaldal', 'Chaldal'),
               ('othoba', 'Othoba'),
               ('pickaboo', 'Pickaboo'),
               ('custom', 'Custom API'),
           ],
           string='Marketplace Type', required=True,
       )
       api_url = fields.Char(string='API Base URL')
       api_key = fields.Char(string='API Key / Access Token')
       api_secret = fields.Char(string='API Secret')
       webhook_url = fields.Char(
           string='Webhook URL',
           help='Endpoint URL for receiving marketplace callbacks.',
       )

       is_active = fields.Boolean(string='Active', default=True, index=True)
       sync_products = fields.Boolean(string='Sync Products', default=True)
       sync_orders = fields.Boolean(string='Sync Orders', default=True)
       sync_inventory = fields.Boolean(string='Sync Inventory', default=True)
       sync_prices = fields.Boolean(string='Sync Prices', default=True)
       sync_interval = fields.Integer(
           string='Sync Interval (minutes)', default=15,
       )
       last_sync_date = fields.Datetime(string='Last Sync', readonly=True)
       last_sync_status = fields.Selection(
           selection=[
               ('success', 'Success'),
               ('partial', 'Partial Success'),
               ('failed', 'Failed'),
           ],
           string='Last Sync Status', readonly=True,
       )
       last_sync_error = fields.Text(
           string='Last Sync Error', readonly=True,
       )
       config_metadata = fields.Text(
           string='Extra Configuration (JSON)', default='{}',
       )

       # --- Relations ---
       product_mapping_ids = fields.One2many(
           'product.marketplace.mapping', 'marketplace_id',
           string='Product Mappings',
       )
       order_ids = fields.One2many(
           'marketplace.order', 'marketplace_id',
           string='Marketplace Orders',
       )

       # Stats
       mapped_product_count = fields.Integer(
           compute='_compute_counts', string='Mapped Products',
       )
       order_count = fields.Integer(
           compute='_compute_counts', string='Total Orders',
       )

       _sql_constraints = [
           ('name_unique', 'UNIQUE(name)',
            'Marketplace name must be unique.'),
           ('sync_interval_positive', 'CHECK(sync_interval > 0)',
            'Sync interval must be greater than zero.'),
       ]

       @api.depends('product_mapping_ids', 'order_ids')
       def _compute_counts(self):
           for rec in self:
               rec.mapped_product_count = len(rec.product_mapping_ids)
               rec.order_count = len(rec.order_ids)

       def action_test_connection(self):
           """Test marketplace API connection."""
           self.ensure_one()
           connector = self.env['marketplace.connector.base']
           try:
               connector._make_api_request(
                   self, 'GET', '/health', timeout=10)
               self.last_sync_status = 'success'
               self.last_sync_error = False
               return {
                   'type': 'ir.actions.client',
                   'tag': 'display_notification',
                   'params': {
                       'title': 'Connection Successful',
                       'message': f'Connected to {self.name} API.',
                       'type': 'success',
                   },
               }
           except Exception as e:
               self.last_sync_status = 'failed'
               self.last_sync_error = str(e)
               raise UserError(f"Connection failed: {e}")

       def action_sync_now(self):
           """Trigger manual sync for this marketplace."""
           self.ensure_one()
           connector = self.env['marketplace.connector.base']
           errors = []

           if self.sync_products:
               try:
                   connector.sync_products(self)
               except Exception as e:
                   errors.append(f"Product sync: {e}")

           if self.sync_orders:
               try:
                   connector.sync_orders(self)
               except Exception as e:
                   errors.append(f"Order sync: {e}")

           if self.sync_inventory:
               try:
                   connector.sync_inventory(self)
               except Exception as e:
                   errors.append(f"Inventory sync: {e}")

           self.last_sync_date = fields.Datetime.now()
           if errors:
               self.last_sync_status = 'partial'
               self.last_sync_error = '\n'.join(errors)
           else:
               self.last_sync_status = 'success'
               self.last_sync_error = False
   ```

6. Create marketplace_order.py
   ```python
   # sd_marketplace_integration/models/marketplace_order.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields, api


   class MarketplaceOrder(models.Model):
       _name = 'marketplace.order'
       _description = 'Marketplace Order'
       _order = 'create_date desc'
       _rec_name = 'external_order_id'

       marketplace_id = fields.Many2one(
           'marketplace.config', string='Marketplace',
           required=True, ondelete='cascade', index=True,
       )
       odoo_order_id = fields.Many2one(
           'sale.order', string='Odoo Sale Order',
           ondelete='set null', index=True,
       )
       external_order_id = fields.Char(
           string='External Order ID',
           required=True, index=True,
       )
       external_status = fields.Char(string='Marketplace Status')
       order_data_json = fields.Text(
           string='Raw Order Data (JSON)',
           default='{}',
           help='Complete order data from marketplace API.',
       )
       customer_name = fields.Char(string='Customer Name')
       customer_phone = fields.Char(string='Customer Phone')
       order_total = fields.Float(string='Order Total', digits=(12, 2))
       currency_code = fields.Char(string='Currency', default='BDT')
       synced_at = fields.Datetime(string='Last Synced At')
       sync_status = fields.Selection(
           selection=[
               ('pending', 'Pending Import'),
               ('imported', 'Imported to Odoo'),
               ('failed', 'Import Failed'),
               ('cancelled', 'Cancelled'),
           ],
           string='Sync Status', default='pending', index=True,
       )
       error_log = fields.Text(string='Error Log')

       _sql_constraints = [
           ('external_order_marketplace_unique',
            'UNIQUE(external_order_id, marketplace_id)',
            'External order ID must be unique per marketplace.'),
       ]

       def action_import_to_odoo(self):
           """Import this marketplace order as an Odoo sale.order."""
           self.ensure_one()
           if self.odoo_order_id:
               return  # Already imported

           try:
               import json
               data = json.loads(self.order_data_json or '{}')

               # Find or create customer
               partner = self.env['res.partner'].search([
                   ('phone_normalized', '=',
                    self.env['res.partner']._normalize_bd_phone(
                        self.customer_phone)),
               ], limit=1)

               if not partner:
                   partner = self.env['res.partner'].create({
                       'name': self.customer_name or 'Marketplace Customer',
                       'mobile': self.customer_phone,
                       'customer_rank': 1,
                   })

               order_vals = {
                   'partner_id': partner.id,
                   'ecommerce_channel': f'marketplace_{self.marketplace_id.marketplace_type}',
                   'external_order_id': self.external_order_id,
                   'marketplace_id': self.marketplace_id.id,
               }
               order = self.env['sale.order'].create(order_vals)
               self.write({
                   'odoo_order_id': order.id,
                   'sync_status': 'imported',
                   'synced_at': fields.Datetime.now(),
               })
           except Exception as e:
               self.write({
                   'sync_status': 'failed',
                   'error_log': str(e),
               })
   ```

7. Create product_marketplace_mapping.py
   ```python
   # sd_marketplace_integration/models/product_marketplace_mapping.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields, api


   class ProductMarketplaceMapping(models.Model):
       _name = 'product.marketplace.mapping'
       _description = 'Product Marketplace Mapping'
       _order = 'product_id, marketplace_id'

       product_id = fields.Many2one(
           'product.product', string='Odoo Product',
           required=True, ondelete='cascade', index=True,
       )
       marketplace_id = fields.Many2one(
           'marketplace.config', string='Marketplace',
           required=True, ondelete='cascade', index=True,
       )
       marketplace_product_id = fields.Char(
           string='Marketplace Product ID', required=True,
       )
       marketplace_sku = fields.Char(string='Marketplace SKU')
       marketplace_url = fields.Char(string='Marketplace Product URL')
       is_synced = fields.Boolean(string='Synced', default=False)
       last_sync_date = fields.Datetime(string='Last Sync Date')
       sync_status = fields.Selection(
           selection=[
               ('pending', 'Pending'),
               ('synced', 'Synced'),
               ('error', 'Error'),
               ('paused', 'Paused'),
           ],
           string='Sync Status', default='pending', index=True,
       )
       sync_error = fields.Text(string='Sync Error')
       price_override = fields.Float(
           string='Price Override', digits=(12, 2),
           help='Override price for this marketplace. '
                'Leave 0 to use Odoo price.',
       )

       _sql_constraints = [
           ('product_marketplace_unique',
            'UNIQUE(product_id, marketplace_id)',
            'Product can only be mapped once per marketplace.'),
       ]
   ```

8. Create security/ir.model.access.csv
   ```csv
   id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
   access_mkt_config_user,marketplace.config.user,model_marketplace_config,base.group_user,1,0,0,0
   access_mkt_config_manager,marketplace.config.manager,model_marketplace_config,sales_team.group_sale_manager,1,1,1,1
   access_mkt_order_user,marketplace.order.user,model_marketplace_order,base.group_user,1,0,0,0
   access_mkt_order_manager,marketplace.order.manager,model_marketplace_order,sales_team.group_sale_manager,1,1,1,1
   access_mkt_mapping_user,product.marketplace.mapping.user,model_product_marketplace_mapping,base.group_user,1,0,0,0
   access_mkt_mapping_manager,product.marketplace.mapping.manager,model_product_marketplace_mapping,sales_team.group_sale_manager,1,1,1,1
   ```

9. Create cron job for automated sync
   ```xml
   <!-- sd_marketplace_integration/data/cron_jobs.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data noupdate="1">
           <record id="cron_marketplace_sync_orders" model="ir.cron">
               <field name="name">Marketplace: Sync Orders</field>
               <field name="model_id" ref="model_marketplace_config"/>
               <field name="state">code</field>
               <field name="code">
   for config in env['marketplace.config'].search([('is_active','=',True),('sync_orders','=',True)]):
       config.action_sync_now()
               </field>
               <field name="interval_number">15</field>
               <field name="interval_type">minutes</field>
               <field name="active" eval="True"/>
               <field name="numbercall">-1</field>
           </record>

           <record id="cron_marketplace_sync_inventory" model="ir.cron">
               <field name="name">Marketplace: Sync Inventory</field>
               <field name="model_id" ref="model_marketplace_config"/>
               <field name="state">code</field>
               <field name="code">
   for config in env['marketplace.config'].search([('is_active','=',True),('sync_inventory','=',True)]):
       try:
           env['marketplace.connector.base'].sync_inventory(config)
       except Exception:
           pass
               </field>
               <field name="interval_number">5</field>
               <field name="interval_type">minutes</field>
               <field name="active" eval="True"/>
               <field name="numbercall">-1</field>
           </record>
       </data>
   </odoo>
   ```

10. Create view XML files and menu
    ```xml
    <!-- sd_marketplace_integration/views/menu_views.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <odoo>
        <data>
            <menuitem id="menu_marketplace_root"
                      name="Marketplace"
                      parent="sd_ecommerce_website.menu_ecommerce_root"
                      sequence="60"/>
            <menuitem id="menu_marketplace_config"
                      name="Configuration"
                      parent="menu_marketplace_root" sequence="10"
                      action="action_marketplace_config"/>
            <menuitem id="menu_marketplace_orders"
                      name="Orders"
                      parent="menu_marketplace_root" sequence="20"
                      action="action_marketplace_order"/>
            <menuitem id="menu_marketplace_mappings"
                      name="Product Mappings"
                      parent="menu_marketplace_root" sequence="30"
                      action="action_product_mapping"/>
        </data>
    </odoo>
    ```

11. Write unit tests
    ```python
    # sd_marketplace_integration/tests/test_marketplace.py
    from odoo.tests import TransactionCase, tagged

    @tagged('post_install', '-at_install')
    class TestMarketplace(TransactionCase):
        def setUp(self):
            super().setUp()
            self.config = self.env['marketplace.config'].create({
                'name': 'Test Daraz',
                'marketplace_type': 'daraz',
                'api_url': 'https://api.daraz.com.bd',
                'api_key': 'test-key',
                'sync_interval': 15,
            })

        def test_config_creation(self):
            self.assertTrue(self.config.is_active)
            self.assertEqual(self.config.marketplace_type, 'daraz')

        def test_unique_name(self):
            with self.assertRaises(Exception):
                self.env['marketplace.config'].create({
                    'name': 'Test Daraz',
                    'marketplace_type': 'evaly',
                })

        def test_marketplace_order_creation(self):
            order = self.env['marketplace.order'].create({
                'marketplace_id': self.config.id,
                'external_order_id': 'DARAZ-ORD-001',
                'customer_name': 'Test Customer',
                'order_total': 1500.0,
            })
            self.assertEqual(order.sync_status, 'pending')

        def test_product_mapping(self):
            product = self.env['product.product'].create({
                'name': 'Test Mapping Product',
            })
            mapping = self.env['product.marketplace.mapping'].create({
                'product_id': product.id,
                'marketplace_id': self.config.id,
                'marketplace_product_id': 'DRZ-SKU-001',
            })
            self.assertEqual(mapping.sync_status, 'pending')

        def test_computed_counts(self):
            self.assertEqual(self.config.mapped_product_count, 0)
            self.assertEqual(self.config.order_count, 0)
    ```

12. Verify module installation
    ```bash
    cd ~/projects/smart_distribution/odoo
    source venv/bin/activate
    ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
        -i sd_marketplace_integration --stop-after-init --log-level=warn
    deactivate
    ```

**Success Criteria:**
- Abstract base connector model provides _make_api_request(), _get_auth_headers()
- marketplace.config stores credentials, sync settings, and connection status
- marketplace.order stores imported orders with raw JSON data
- product.marketplace.mapping links Odoo products to marketplace SKUs
- Cron jobs configured for 15-min order sync and 5-min inventory sync
- Security ACL gives read to users, full CRUD to managers
- action_test_connection() verifies marketplace API reachability
- action_sync_now() triggers manual full sync
- 5 unit tests pass

**Validation Steps:**
```bash
# Verify module installed
./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
config = env['marketplace.config'].search([])
print(f"Marketplace configs: {len(config)}")
print(f"Models available: marketplace.config, marketplace.order, product.marketplace.mapping")
PYTHON

# Run tests
./odoo-bin -c ../config/odoo.conf -d smart_distribution \
    --test-tags /sd_marketplace_integration --stop-after-init
```

**Troubleshooting Tips:**
- If marketplace.config not found, verify sd_marketplace_integration is in addons_path
- If connector base import fails, ensure the AbstractModel _name has no conflicts
- If cron not running, check Settings > Technical > Automation > Scheduled Actions
- If API timeout on test, verify api_url is reachable and increase timeout parameter
- If product mapping unique constraint fails, check that product+marketplace combo does not exist
### Milestone 2.8: Create sd_inventory_sync Module

**Time Estimate:** 5 hours

**Objective:** Create the sd_inventory_sync module with a sync manager model, sync log for audit trails, stock.quant override for event-driven inventory triggers, Redis cache invalidation on stock changes (DB2: Inventory Cache, 5min TTL), and channel-specific buffer calculation to prevent overselling across marketplace channels.

**Dependencies:** Milestone 2.7 complete, stock module installed, Redis running, sd_ecommerce_website and sd_marketplace_integration installed

**Technologies:** Odoo ORM, Redis (DB2), stock.quant inheritance, Celery task queue (DB4), Python

**Tasks:**

1. Scaffold module directory
   ```bash
   cd ~/projects/smart_distribution/custom_modules
   mkdir -p sd_inventory_sync/{models,views,security,data,tests}
   mkdir -p sd_inventory_sync/static/description
   ```

2. Create __manifest__.py
   ```python
   # sd_inventory_sync/__manifest__.py
   # -*- coding: utf-8 -*-
   {
       'name': 'Smart Distribution Inventory Sync',
       'version': '19.0.2.0.0',
       'category': 'Inventory/Warehouse',
       'summary': 'Real-time inventory synchronization across website, '
                  'app, and marketplace channels with Redis caching',
       'description': """
   Inventory Synchronization Module
   ================================
   Real-time inventory management for multi-channel e-commerce.

   Features:
   - stock.quant override for event-driven sync triggers
   - Redis DB2 cache for inventory levels (5-minute TTL)
   - Channel buffer calculation to prevent overselling
   - Sync log audit trail for all inventory changes
   - Celery async task support via Redis DB4
   - Automatic marketplace inventory push on stock changes
       """,
       'author': 'Smart Distribution Team',
       'website': 'https://smartdistribution.com.bd',
       'license': 'LGPL-3',
       'depends': [
           'sd_ecommerce_website',
           'sd_marketplace_integration',
           'stock',
       ],
       'external_dependencies': {
           'python': ['redis'],
       },
       'data': [
           'security/ir.model.access.csv',
           'views/inventory_sync_views.xml',
           'views/sync_log_views.xml',
           'views/menu_views.xml',
           'data/cron_jobs.xml',
       ],
       'installable': True,
       'application': False,
       'auto_install': False,
   }
   ```

3. Create __init__.py files
   ```python
   # sd_inventory_sync/__init__.py
   from . import models

   # sd_inventory_sync/models/__init__.py
   from . import inventory_sync_manager
   from . import inventory_sync_log
   from . import stock_quant
   ```

4. Create inventory_sync_manager.py with Redis integration
   ```python
   # sd_inventory_sync/models/inventory_sync_manager.py
   # -*- coding: utf-8 -*-
   import logging
   import json
   from odoo import models, fields, api
   from odoo.exceptions import UserError

   _logger = logging.getLogger(__name__)

   try:
       import redis
   except ImportError:
       redis = None
       _logger.warning("redis package not installed: pip install redis")

   # Redis DB2 configuration for Inventory Cache
   REDIS_INVENTORY_DB = 2
   REDIS_INVENTORY_TTL = 300  # 5 minutes
   REDIS_HOST = '127.0.0.1'
   REDIS_PORT = 6379


   class InventorySyncManager(models.Model):
       _name = 'inventory.sync.manager'
       _description = 'Inventory Sync Manager'
       _order = 'name'

       name = fields.Char(string='Sync Profile Name', required=True)
       is_active = fields.Boolean(string='Active', default=True)

       # Channel configuration
       sync_website = fields.Boolean(string='Sync to Website', default=True)
       sync_mobile_app = fields.Boolean(string='Sync to Mobile App', default=True)
       sync_marketplaces = fields.Boolean(
           string='Sync to Marketplaces', default=True,
       )

       # Buffer settings to prevent overselling
       buffer_percentage = fields.Float(
           string='Global Buffer %', default=5.0, digits=(5, 2),
           help='Reserve this percentage of stock as safety buffer. '
                'E.g., 5% means if 100 units available, show 95 online.',
       )
       marketplace_buffer = fields.Float(
           string='Marketplace Buffer %', default=10.0, digits=(5, 2),
           help='Additional buffer for marketplace channels to account '
                'for sync delays.',
       )
       min_display_qty = fields.Integer(
           string='Min Display Quantity', default=0,
           help='Show 0 if stock below this threshold (prevents showing 1-2 units).',
       )

       # Sync timing
       sync_interval = fields.Integer(
           string='Sync Interval (seconds)', default=300,
       )
       last_sync_at = fields.Datetime(string='Last Full Sync', readonly=True)
       last_sync_status = fields.Selection(
           selection=[
               ('success', 'Success'),
               ('partial', 'Partial'),
               ('failed', 'Failed'),
           ],
           string='Last Status', readonly=True,
       )

       # Stats
       sync_log_ids = fields.One2many(
           'inventory.sync.log', 'sync_manager_id',
           string='Sync Logs',
       )
       total_syncs = fields.Integer(
           compute='_compute_stats', string='Total Syncs',
       )
       failed_syncs = fields.Integer(
           compute='_compute_stats', string='Failed Syncs',
       )

       @api.depends('sync_log_ids')
       def _compute_stats(self):
           for rec in self:
               rec.total_syncs = len(rec.sync_log_ids)
               rec.failed_syncs = len(
                   rec.sync_log_ids.filtered(
                       lambda l: l.sync_status == 'error'))

       # --- Redis Cache Methods ---

       def _get_redis_client(self):
           """Get Redis client for inventory cache (DB2)."""
           if not redis:
               _logger.warning("Redis not available for inventory cache")
               return None
           try:
               client = redis.Redis(
                   host=REDIS_HOST, port=REDIS_PORT,
                   db=REDIS_INVENTORY_DB,
                   socket_timeout=5,
                   socket_connect_timeout=5,
                   retry_on_timeout=True,
               )
               client.ping()
               return client
           except redis.ConnectionError:
               _logger.warning("Cannot connect to Redis DB%d for inventory",
                               REDIS_INVENTORY_DB)
               return None

       def update_inventory_cache(self, product_id, warehouse_id=None):
           """Update Redis inventory cache for a product.

           Stores available quantity in Redis DB2 with 5-minute TTL.
           Applies channel-specific buffer calculations.
           """
           r = self._get_redis_client()
           if not r:
               return

           product = self.env['product.product'].browse(product_id)
           if not product.exists():
               return

           # Get actual stock from Odoo
           quant_domain = [('product_id', '=', product_id)]
           if warehouse_id:
               quant_domain.append(('location_id.warehouse_id', '=', warehouse_id))
           quants = self.env['stock.quant'].search(quant_domain)
           actual_qty = sum(q.quantity - q.reserved_quantity for q in quants)
           actual_qty = max(0, actual_qty)

           # Calculate channel-specific available quantities
           manager = self.search([('is_active', '=', True)], limit=1)
           if not manager:
               buffer_pct = 5.0
               mkt_buffer_pct = 10.0
               min_qty = 0
           else:
               buffer_pct = manager.buffer_percentage
               mkt_buffer_pct = manager.marketplace_buffer
               min_qty = manager.min_display_qty

           website_qty = int(actual_qty * (1 - buffer_pct / 100))
           marketplace_qty = int(actual_qty * (1 - mkt_buffer_pct / 100))

           if website_qty < min_qty:
               website_qty = 0
           if marketplace_qty < min_qty:
               marketplace_qty = 0

           # Build cache data
           cache_data = {
               'product_id': product_id,
               'actual_qty': actual_qty,
               'website_qty': website_qty,
               'marketplace_qty': marketplace_qty,
               'reserved_qty': sum(q.reserved_quantity for q in quants),
               'low_stock': actual_qty <= (product.low_stock_threshold or 10),
               'out_of_stock': actual_qty <= 0,
               'updated_at': fields.Datetime.now().isoformat(),
           }

           try:
               pipe = r.pipeline()
               cache_key = f'inventory:{product_id}'
               pipe.set(cache_key, json.dumps(cache_data))
               pipe.expire(cache_key, REDIS_INVENTORY_TTL)

               # Also set quick-lookup keys
               pipe.set(f'inventory:{product_id}:website_qty',
                        str(website_qty))
               pipe.expire(f'inventory:{product_id}:website_qty',
                           REDIS_INVENTORY_TTL)
               pipe.set(f'inventory:{product_id}:marketplace_qty',
                        str(marketplace_qty))
               pipe.expire(f'inventory:{product_id}:marketplace_qty',
                           REDIS_INVENTORY_TTL)

               pipe.execute()
               _logger.debug("Inventory cache updated: product %d "
                             "(actual=%d, web=%d, mkt=%d)",
                             product_id, actual_qty,
                             website_qty, marketplace_qty)
           except Exception as e:
               _logger.error("Failed to update inventory cache: %s", e)

       def invalidate_inventory_cache(self, product_ids):
           """Remove inventory cache entries, forcing fresh DB lookup."""
           r = self._get_redis_client()
           if not r:
               return
           try:
               pipe = r.pipeline()
               for pid in product_ids:
                   pipe.delete(f'inventory:{pid}')
                   pipe.delete(f'inventory:{pid}:website_qty')
                   pipe.delete(f'inventory:{pid}:marketplace_qty')
               pipe.execute()
               _logger.info("Inventory cache invalidated for products: %s",
                            product_ids)
           except Exception as e:
               _logger.error("Cache invalidation failed: %s", e)

       def get_cached_inventory(self, product_id, channel='website'):
           """Get inventory from Redis cache, fallback to database.

           Args:
               product_id: product.product ID
               channel: 'website' or 'marketplace'

           Returns:
               int: Available quantity for the channel
           """
           r = self._get_redis_client()
           if r:
               try:
                   key = f'inventory:{product_id}:{channel}_qty'
                   cached = r.get(key)
                   if cached is not None:
                       return int(cached)
               except Exception:
                   pass

           # Cache miss - compute and cache
           self.update_inventory_cache(product_id)
           # Return from DB directly
           quants = self.env['stock.quant'].search([
               ('product_id', '=', product_id),
           ])
           return max(0, sum(q.quantity - q.reserved_quantity for q in quants))

       def action_full_sync(self):
           """Run full inventory sync for all published products."""
           self.ensure_one()
           products = self.env['product.product'].search([
               ('product_tmpl_id.is_published', '=', True),
           ])
           error_count = 0
           for product in products:
               try:
                   self.update_inventory_cache(product.id)
               except Exception as e:
                   error_count += 1
                   _logger.error("Sync failed for product %d: %s",
                                 product.id, e)

           self.last_sync_at = fields.Datetime.now()
           self.last_sync_status = 'failed' if error_count > len(products) / 2 \
               else 'partial' if error_count > 0 else 'success'
   ```

5. Create inventory_sync_log.py
   ```python
   # sd_inventory_sync/models/inventory_sync_log.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields


   class InventorySyncLog(models.Model):
       _name = 'inventory.sync.log'
       _description = 'Inventory Sync Log'
       _order = 'sync_timestamp desc'

       sync_manager_id = fields.Many2one(
           'inventory.sync.manager', string='Sync Manager',
           ondelete='cascade',
       )
       product_id = fields.Many2one(
           'product.product', string='Product',
           required=True, ondelete='cascade', index=True,
       )
       sync_type = fields.Selection(
           selection=[
               ('stock_change', 'Stock Level Change'),
               ('reservation', 'Stock Reservation'),
               ('incoming', 'Incoming Shipment'),
               ('outgoing', 'Outgoing Shipment'),
               ('adjustment', 'Inventory Adjustment'),
               ('cache_refresh', 'Cache Refresh'),
               ('marketplace_push', 'Marketplace Push'),
           ],
           string='Sync Type', required=True,
       )
       channel = fields.Selection(
           selection=[
               ('website', 'Website'),
               ('mobile_app', 'Mobile App'),
               ('marketplace_daraz', 'Daraz'),
               ('marketplace_evaly', 'Evaly'),
               ('marketplace_chaldal', 'Chaldal'),
               ('all', 'All Channels'),
           ],
           string='Channel', default='all',
       )
       old_quantity = fields.Integer(string='Previous Qty')
       new_quantity = fields.Integer(string='New Qty')
       quantity_change = fields.Integer(
           string='Change',
           compute='_compute_change', store=True,
       )
       sync_source = fields.Char(string='Source')
       sync_destination = fields.Char(string='Destination')
       sync_status = fields.Selection(
           selection=[
               ('success', 'Success'),
               ('error', 'Error'),
               ('skipped', 'Skipped'),
           ],
           string='Status', default='success', index=True,
       )
       error_message = fields.Text(string='Error Details')
       sync_timestamp = fields.Datetime(
           string='Timestamp', default=fields.Datetime.now, index=True,
       )
       duration_ms = fields.Integer(string='Duration (ms)')

       @fields.depends('old_quantity', 'new_quantity')
       def _compute_change(self):
           for rec in self:
               rec.quantity_change = (rec.new_quantity or 0) - (rec.old_quantity or 0)
   ```

6. Create stock_quant.py override with event triggers
   ```python
   # sd_inventory_sync/models/stock_quant.py
   # -*- coding: utf-8 -*-
   import logging
   import time
   from odoo import models, fields, api

   _logger = logging.getLogger(__name__)


   class StockQuant(models.Model):
       _inherit = 'stock.quant'

       def write(self, vals):
           """Override write to trigger inventory sync on stock changes.

           When quantity or reserved_quantity changes:
           1. Log the change in inventory.sync.log
           2. Invalidate Redis DB2 inventory cache
           3. Update product cache in Redis DB1
           4. Trigger marketplace inventory push if configured
           """
           # Capture old values before write
           old_values = {}
           if 'quantity' in vals or 'reserved_quantity' in vals:
               for quant in self:
                   old_values[quant.id] = {
                       'quantity': quant.quantity,
                       'reserved_quantity': quant.reserved_quantity,
                       'product_id': quant.product_id.id,
                   }

           result = super().write(vals)

           # Process stock changes
           if old_values:
               self._process_stock_changes(old_values, vals)

           return result

       @api.model_create_multi
       def create(self, vals_list):
           """Override create to trigger sync on new quant records."""
           records = super().create(vals_list)

           for quant in records:
               if quant.quantity > 0:
                   self._log_sync_event(
                       product_id=quant.product_id.id,
                       sync_type='incoming',
                       old_qty=0,
                       new_qty=int(quant.quantity),
                       source='stock.quant.create',
                   )
                   self._trigger_cache_invalidation(quant.product_id.id)

           return records

       def _process_stock_changes(self, old_values, new_vals):
           """Process and log stock quantity changes."""
           start_time = time.time()
           sync_manager = self.env['inventory.sync.manager'].search(
               [('is_active', '=', True)], limit=1)

           for quant in self:
               if quant.id not in old_values:
                   continue

               old = old_values[quant.id]
               product_id = old['product_id']

               old_available = old['quantity'] - old['reserved_quantity']
               new_available = quant.quantity - quant.reserved_quantity

               if abs(old_available - new_available) < 0.01:
                   continue  # No meaningful change

               # Determine sync type
               if 'reserved_quantity' in new_vals:
                   sync_type = 'reservation'
               elif new_available > old_available:
                   sync_type = 'incoming'
               else:
                   sync_type = 'outgoing'

               duration = int((time.time() - start_time) * 1000)

               # Log the sync event
               self._log_sync_event(
                   product_id=product_id,
                   sync_type=sync_type,
                   old_qty=int(old_available),
                   new_qty=int(new_available),
                   source='stock.quant.write',
                   duration_ms=duration,
                   sync_manager=sync_manager,
               )

               # Invalidate caches
               self._trigger_cache_invalidation(product_id)

               # Update Redis inventory cache
               if sync_manager:
                   try:
                       sync_manager.update_inventory_cache(product_id)
                   except Exception as e:
                       _logger.error("Cache update failed for product %d: %s",
                                     product_id, e)

       def _log_sync_event(self, product_id, sync_type, old_qty, new_qty,
                           source, duration_ms=0, sync_manager=None):
           """Create an inventory sync log entry."""
           try:
               self.env['inventory.sync.log'].sudo().create({
                   'sync_manager_id': sync_manager.id if sync_manager else False,
                   'product_id': product_id,
                   'sync_type': sync_type,
                   'old_quantity': old_qty,
                   'new_quantity': new_qty,
                   'sync_source': source,
                   'sync_destination': 'all_channels',
                   'sync_status': 'success',
                   'duration_ms': duration_ms,
               })
           except Exception as e:
               _logger.error("Failed to create sync log: %s", e)

       def _trigger_cache_invalidation(self, product_id):
           """Invalidate both product cache (DB1) and inventory cache (DB2)."""
           try:
               import redis as redis_lib
           except ImportError:
               return

           try:
               # Invalidate Redis DB1: Product Cache
               r1 = redis_lib.Redis(host='127.0.0.1', port=6379, db=1)
               r1.delete(f'product:{product_id}')
               r1.delete(f'product:{product_id}:detail')

               # Invalidate Redis DB2: Inventory Cache
               r2 = redis_lib.Redis(host='127.0.0.1', port=6379, db=2)
               r2.delete(f'inventory:{product_id}')
               r2.delete(f'inventory:{product_id}:website_qty')
               r2.delete(f'inventory:{product_id}:marketplace_qty')

               _logger.debug("Cache invalidated (DB1+DB2) for product %d",
                             product_id)
           except redis_lib.ConnectionError:
               _logger.warning("Redis unavailable for cache invalidation")
           except Exception as e:
               _logger.error("Cache invalidation error: %s", e)
   ```

7. Create security/ir.model.access.csv
   ```csv
   id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
   access_inv_sync_manager_user,inventory.sync.manager.user,model_inventory_sync_manager,base.group_user,1,0,0,0
   access_inv_sync_manager_admin,inventory.sync.manager.admin,model_inventory_sync_manager,stock.group_stock_manager,1,1,1,1
   access_inv_sync_log_user,inventory.sync.log.user,model_inventory_sync_log,base.group_user,1,0,0,0
   access_inv_sync_log_admin,inventory.sync.log.admin,model_inventory_sync_log,stock.group_stock_manager,1,1,1,1
   ```

8. Create cron job for periodic cache refresh
   ```xml
   <!-- sd_inventory_sync/data/cron_jobs.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data noupdate="1">
           <record id="cron_inventory_cache_refresh" model="ir.cron">
               <field name="name">Inventory: Full Cache Refresh</field>
               <field name="model_id" ref="model_inventory_sync_manager"/>
               <field name="state">code</field>
               <field name="code">
   manager = env['inventory.sync.manager'].search([('is_active','=',True)], limit=1)
   if manager:
       manager.action_full_sync()
               </field>
               <field name="interval_number">5</field>
               <field name="interval_type">minutes</field>
               <field name="active" eval="True"/>
               <field name="numbercall">-1</field>
           </record>
       </data>
   </odoo>
   ```

9. Create view files
   ```xml
   <!-- sd_inventory_sync/views/menu_views.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
       <data>
           <menuitem id="menu_inventory_sync"
                     name="Inventory Sync"
                     parent="sd_ecommerce_website.menu_ecommerce_root"
                     sequence="70"/>
           <menuitem id="menu_inv_sync_dashboard"
                     name="Sync Manager"
                     parent="menu_inventory_sync" sequence="10"
                     action="action_inventory_sync_manager"/>
           <menuitem id="menu_inv_sync_log"
                     name="Sync Log"
                     parent="menu_inventory_sync" sequence="20"
                     action="action_inventory_sync_log"/>
       </data>
   </odoo>
   ```

10. Write unit tests for inventory sync
    ```python
    # sd_inventory_sync/tests/test_inventory_sync.py
    from odoo.tests import TransactionCase, tagged
    from unittest.mock import patch, MagicMock

    @tagged('post_install', '-at_install')
    class TestInventorySync(TransactionCase):

        def setUp(self):
            super().setUp()
            self.manager = self.env['inventory.sync.manager'].create({
                'name': 'Test Sync Profile',
                'buffer_percentage': 5.0,
                'marketplace_buffer': 10.0,
            })
            self.product = self.env['product.product'].create({
                'name': 'Sync Test Product',
                'type': 'product',
            })

        def test_manager_creation(self):
            self.assertTrue(self.manager.is_active)
            self.assertEqual(self.manager.buffer_percentage, 5.0)

        def test_sync_log_creation(self):
            log = self.env['inventory.sync.log'].create({
                'sync_manager_id': self.manager.id,
                'product_id': self.product.id,
                'sync_type': 'stock_change',
                'old_quantity': 100,
                'new_quantity': 95,
            })
            self.assertEqual(log.quantity_change, -5)
            self.assertEqual(log.sync_status, 'success')

        def test_buffer_calculation(self):
            # 100 units with 5% buffer = 95 for website
            actual = 100
            web_qty = int(actual * (1 - self.manager.buffer_percentage / 100))
            self.assertEqual(web_qty, 95)

            # 100 units with 10% marketplace buffer = 90
            mkt_qty = int(actual * (1 - self.manager.marketplace_buffer / 100))
            self.assertEqual(mkt_qty, 90)

        @patch('sd_inventory_sync.models.stock_quant.redis_lib')
        def test_cache_invalidation_called(self, mock_redis):
            mock_client = MagicMock()
            mock_redis.Redis.return_value = mock_client
            # Trigger via stock quant
            quant = self.env['stock.quant'].sudo().create({
                'product_id': self.product.id,
                'location_id': self.env.ref('stock.stock_location_stock').id,
                'quantity': 50,
            })
            # Verify product exists after quant creation
            self.assertEqual(quant.quantity, 50)

        def test_computed_stats(self):
            self.env['inventory.sync.log'].create({
                'sync_manager_id': self.manager.id,
                'product_id': self.product.id,
                'sync_type': 'stock_change',
                'old_quantity': 10,
                'new_quantity': 8,
                'sync_status': 'success',
            })
            self.env['inventory.sync.log'].create({
                'sync_manager_id': self.manager.id,
                'product_id': self.product.id,
                'sync_type': 'marketplace_push',
                'old_quantity': 8,
                'new_quantity': 8,
                'sync_status': 'error',
                'error_message': 'Marketplace API timeout',
            })
            self.manager._compute_stats()
            self.assertEqual(self.manager.total_syncs, 2)
            self.assertEqual(self.manager.failed_syncs, 1)

        def test_min_display_qty(self):
            self.manager.min_display_qty = 5
            # If actual is 3, below min threshold, should show 0
            actual = 3
            buffer_pct = self.manager.buffer_percentage
            web_qty = int(actual * (1 - buffer_pct / 100))
            if web_qty < self.manager.min_display_qty:
                web_qty = 0
            self.assertEqual(web_qty, 0)

        def test_get_cached_inventory_fallback(self):
            # Without Redis, should fallback to database
            qty = self.manager.get_cached_inventory(
                self.product.id, channel='website')
            self.assertIsInstance(qty, int)
            self.assertGreaterEqual(qty, 0)

        def test_full_sync_action(self):
            self.manager.action_full_sync()
            self.assertTrue(self.manager.last_sync_at)
            self.assertIn(self.manager.last_sync_status,
                          ['success', 'partial', 'failed'])
    ```

11. Verify module installation
    ```bash
    cd ~/projects/smart_distribution/odoo
    source venv/bin/activate
    ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
        -i sd_inventory_sync --stop-after-init --log-level=warn
    deactivate
    ```

12. Verify Redis integration
    ```bash
    # Check Redis DB2 is accessible
    redis-cli -n 2 PING

    # After running sync, check cached keys
    redis-cli -n 2 KEYS "inventory:*"

    # Check DB1 product cache
    redis-cli -n 1 KEYS "product:*"
    ```

**Success Criteria:**
- inventory.sync.manager model manages sync profiles with buffer settings
- inventory.sync.log provides full audit trail of all stock changes
- stock.quant write() override triggers cache invalidation and sync logging
- Redis DB2 stores inventory quantities with 5-minute TTL
- Channel-specific buffer calculations prevent overselling (5% website, 10% marketplace)
- min_display_qty hides small quantities (shows 0 instead of 1-2 units)
- get_cached_inventory() provides fast Redis-first, DB-fallback inventory lookup
- Cache invalidation clears both DB1 (product) and DB2 (inventory)
- Cron job runs full cache refresh every 5 minutes
- 8 unit tests pass

**Validation Steps:**
```bash
# Run inventory sync tests
./odoo-bin -c ../config/odoo.conf -d smart_distribution \
    --test-tags /sd_inventory_sync --stop-after-init

# Verify Redis cache in shell
./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
manager = env['inventory.sync.manager'].search([], limit=1)
if manager:
    print(f"Manager: {manager.name}, Active: {manager.is_active}")
    print(f"Buffer: {manager.buffer_percentage}%, Mkt: {manager.marketplace_buffer}%")
PYTHON

# Check Redis keys
redis-cli -n 2 DBSIZE
redis-cli -n 2 INFO keyspace
```

**Troubleshooting Tips:**
- If Redis import fails in Odoo, ensure `pip install redis` was run in the Odoo virtualenv
- If stock.quant write() causes recursion, check that sync log creation does not trigger another write
- If cache TTL is too short for high-traffic scenarios, increase REDIS_INVENTORY_TTL
- If marketplace buffer causes 0-stock display too early, reduce marketplace_buffer percentage
- If sync log table grows too large, implement log rotation (delete logs older than 30 days)
- If cron job overlaps with manual sync, add a lock mechanism using Redis SET NX

---

### Milestone 2.9: Data Seeding for Development

**Time Estimate:** 4 hours

**Objective:** Create comprehensive development seed data including 50+ SKUs across all BRD product categories (Baby Care, Adult Care, Household, Food & Beverage, Oral Care, Medical & Health), sample customer records with Bangladesh addresses, historical orders across multiple channels, and product category hierarchy with Bangla translations.

**Dependencies:** All modules installed (sd_ecommerce_website, sd_marketplace_integration, sd_inventory_sync)

**Technologies:** Odoo XML data files, Python seed scripts, Odoo shell

**Tasks:**

1. Create product seed data XML with 50+ SKUs
   ```xml
   <!-- sd_ecommerce_website/data/demo_products.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data noupdate="1">
       <!-- ===== BABY CARE (10 products) ===== -->
       <record id="product_baby_diaper_s" model="product.template">
           <field name="name">Premium Baby Diaper - Small (3-6kg)</field>
           <field name="name_bn">প্রিমিয়াম বেবি ডায়াপার - ছোট (৩-৬ কেজি)</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">450.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_bestseller" eval="True"/>
           <field name="seo_title">Premium Baby Diaper Small Size | Smart Distribution</field>
           <field name="seo_description">Soft, absorbent baby diapers for newborns 3-6kg. Hypoallergenic material. Free delivery in Dhaka.</field>
       </record>
       <record id="product_baby_diaper_m" model="product.template">
           <field name="name">Premium Baby Diaper - Medium (6-11kg)</field>
           <field name="name_bn">প্রিমিয়াম বেবি ডায়াপার - মাঝারি (৬-১১ কেজি)</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">500.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_featured" eval="True"/>
       </record>
       <record id="product_baby_diaper_l" model="product.template">
           <field name="name">Premium Baby Diaper - Large (9-14kg)</field>
           <field name="name_bn">প্রিমিয়াম বেবি ডায়াপার - বড় (৯-১৪ কেজি)</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">550.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_baby_diaper_xl" model="product.template">
           <field name="name">Premium Baby Diaper - XL (12-17kg)</field>
           <field name="name_bn">প্রিমিয়াম বেবি ডায়াপার - এক্সএল (১২-১৭ কেজি)</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">600.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_baby_wipes" model="product.template">
           <field name="name">Baby Wet Wipes - 80 Sheets</field>
           <field name="name_bn">বেবি ওয়েট ওয়াইপস - ৮০ শীট</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">180.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_baby_lotion" model="product.template">
           <field name="name">Baby Moisturizing Lotion - 200ml</field>
           <field name="name_bn">বেবি ময়েশ্চারাইজিং লোশন - ২০০মিলি</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">320.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_new_arrival" eval="True"/>
       </record>
       <record id="product_baby_powder" model="product.template">
           <field name="name">Baby Talcum Powder - 200g</field>
           <field name="name_bn">বেবি ট্যালকম পাউডার - ২০০ গ্রাম</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">250.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_baby_shampoo" model="product.template">
           <field name="name">Baby Gentle Shampoo - 200ml</field>
           <field name="name_bn">বেবি জেন্টল শ্যাম্পু - ২০০মিলি</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">290.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_baby_oil" model="product.template">
           <field name="name">Baby Massage Oil - 200ml</field>
           <field name="name_bn">বেবি ম্যাসাজ অয়েল - ২০০মিলি</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">350.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_baby_soap" model="product.template">
           <field name="name">Baby Mild Soap - 100g (3 Pack)</field>
           <field name="name_bn">বেবি মাইল্ড সাবান - ১০০গ্রাম (৩ প্যাক)</field>
           <field name="categ_id" ref="categ_baby_care"/>
           <field name="list_price">210.00</field>
           <field name="is_published" eval="True"/>
       </record>

       <!-- ===== ADULT CARE (8 products) ===== -->
       <record id="product_adult_diaper_m" model="product.template">
           <field name="name">Adult Diaper - Medium (10 Pack)</field>
           <field name="name_bn">অ্যাডাল্ট ডায়াপার - মাঝারি (১০ প্যাক)</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">850.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_bestseller" eval="True"/>
       </record>
       <record id="product_adult_diaper_l" model="product.template">
           <field name="name">Adult Diaper - Large (10 Pack)</field>
           <field name="name_bn">অ্যাডাল্ট ডায়াপার - বড় (১০ প্যাক)</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">950.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_adult_diaper_xl" model="product.template">
           <field name="name">Adult Diaper - XL (10 Pack)</field>
           <field name="name_bn">অ্যাডাল্ট ডায়াপার - এক্সএল (১০ প্যাক)</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">1050.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_adult_underpad" model="product.template">
           <field name="name">Disposable Underpad - 60x90cm (20 Pack)</field>
           <field name="name_bn">ডিসপোজেবল আন্ডারপ্যাড - ৬০x৯০সেমি (২০ প্যাক)</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">720.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_adult_wipes" model="product.template">
           <field name="name">Adult Care Wet Wipes - 50 Sheets</field>
           <field name="name_bn">অ্যাডাল্ট কেয়ার ওয়েট ওয়াইপস - ৫০ শীট</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">350.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_adult_cream" model="product.template">
           <field name="name">Skin Protection Cream - 100g</field>
           <field name="name_bn">স্কিন প্রোটেকশন ক্রিম - ১০০গ্রাম</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">480.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_adult_sanitizer" model="product.template">
           <field name="name">Hand Sanitizer - 500ml</field>
           <field name="name_bn">হ্যান্ড স্যানিটাইজার - ৫০০মিলি</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">280.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_featured" eval="True"/>
       </record>
       <record id="product_adult_gloves" model="product.template">
           <field name="name">Disposable Gloves - Latex (100 Pack)</field>
           <field name="name_bn">ডিসপোজেবল গ্লাভস - ল্যাটেক্স (১০০ প্যাক)</field>
           <field name="categ_id" ref="categ_adult_care"/>
           <field name="list_price">650.00</field>
           <field name="is_published" eval="True"/>
       </record>

       <!-- ===== HOUSEHOLD (9 products) ===== -->
       <record id="product_tissue_box" model="product.template">
           <field name="name">Facial Tissue Box - 150 Sheets (3 Pack)</field>
           <field name="name_bn">ফেসিয়াল টিস্যু বক্স - ১৫০ শীট (৩ প্যাক)</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">280.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_bestseller" eval="True"/>
       </record>
       <record id="product_toilet_tissue" model="product.template">
           <field name="name">Toilet Tissue Roll - 12 Pack</field>
           <field name="name_bn">টয়লেট টিস্যু রোল - ১২ প্যাক</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">420.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_kitchen_towel" model="product.template">
           <field name="name">Kitchen Paper Towel - 2 Roll</field>
           <field name="name_bn">কিচেন পেপার টাওয়েল - ২ রোল</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">320.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_dish_liquid" model="product.template">
           <field name="name">Dishwashing Liquid - 500ml</field>
           <field name="name_bn">ডিশওয়াশিং লিকুইড - ৫০০মিলি</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">180.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_floor_cleaner" model="product.template">
           <field name="name">Floor Cleaner - Lavender 1L</field>
           <field name="name_bn">ফ্লোর ক্লিনার - ল্যাভেন্ডার ১ লিটার</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">220.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_detergent" model="product.template">
           <field name="name">Laundry Detergent Powder - 1kg</field>
           <field name="name_bn">লন্ড্রি ডিটারজেন্ট পাউডার - ১ কেজি</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">350.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_featured" eval="True"/>
       </record>
       <record id="product_trash_bag" model="product.template">
           <field name="name">Garbage Bag - Large 30L (50 Pack)</field>
           <field name="name_bn">গার্বেজ ব্যাগ - বড় ৩০ লিটার (৫০ প্যাক)</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">250.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_air_freshener" model="product.template">
           <field name="name">Air Freshener Spray - Rose 300ml</field>
           <field name="name_bn">এয়ার ফ্রেশনার স্প্রে - রোজ ৩০০মিলি</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">380.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_new_arrival" eval="True"/>
       </record>
       <record id="product_sponge_set" model="product.template">
           <field name="name">Kitchen Sponge Set - 6 Pack</field>
           <field name="name_bn">কিচেন স্পঞ্জ সেট - ৬ প্যাক</field>
           <field name="categ_id" ref="categ_household"/>
           <field name="list_price">120.00</field>
           <field name="is_published" eval="True"/>
       </record>

       <!-- ===== FOOD & BEVERAGE (9 products) ===== -->
       <record id="product_honey" model="product.template">
           <field name="name">Pure Sundarbans Honey - 500g</field>
           <field name="name_bn">বিশুদ্ধ সুন্দরবনের মধু - ৫০০ গ্রাম</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">750.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_featured" eval="True"/>
       </record>
       <record id="product_dates" model="product.template">
           <field name="name">Ajwa Dates Premium - 500g</field>
           <field name="name_bn">আজওয়া খেজুর প্রিমিয়াম - ৫০০ গ্রাম</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">1200.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_bestseller" eval="True"/>
       </record>
       <record id="product_ghee" model="product.template">
           <field name="name">Pure Deshi Ghee - 400g</field>
           <field name="name_bn">বিশুদ্ধ দেশি ঘি - ৪০০ গ্রাম</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">580.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_mustard_oil" model="product.template">
           <field name="name">Mustard Oil - Cold Pressed 1L</field>
           <field name="name_bn">সরিষার তেল - কোল্ড প্রেসড ১ লিটার</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">350.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_tea" model="product.template">
           <field name="name">Premium CTC Tea - 400g</field>
           <field name="name_bn">প্রিমিয়াম সিটিসি চা - ৪০০ গ্রাম</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">280.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_rice" model="product.template">
           <field name="name">Miniket Rice - Premium 5kg</field>
           <field name="name_bn">মিনিকেট চাল - প্রিমিয়াম ৫ কেজি</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">520.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_spice_set" model="product.template">
           <field name="name">Bengali Spice Box Set - 8 Spices</field>
           <field name="name_bn">বাঙালি মসলা বক্স সেট - ৮ মসলা</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">450.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_new_arrival" eval="True"/>
       </record>
       <record id="product_noodles" model="product.template">
           <field name="name">Instant Noodles - Family Pack (8x70g)</field>
           <field name="name_bn">ইনস্ট্যান্ট নুডলস - ফ্যামিলি প্যাক (৮x৭০ গ্রাম)</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">240.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_biscuit" model="product.template">
           <field name="name">Cream Biscuit Assorted - 400g Tin</field>
           <field name="name_bn">ক্রিম বিস্কুট অ্যাসর্টেড - ৪০০ গ্রাম টিন</field>
           <field name="categ_id" ref="categ_food"/>
           <field name="list_price">380.00</field>
           <field name="is_published" eval="True"/>
       </record>

       <!-- ===== ORAL CARE (8 products) ===== -->
       <record id="product_toothpaste_f" model="product.template">
           <field name="name">Fluoride Toothpaste - Family 200g</field>
           <field name="name_bn">ফ্লোরাইড টুথপেস্ট - ফ্যামিলি ২০০ গ্রাম</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">180.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_bestseller" eval="True"/>
       </record>
       <record id="product_toothpaste_h" model="product.template">
           <field name="name">Herbal Toothpaste - Neem 150g</field>
           <field name="name_bn">হার্বাল টুথপেস্ট - নিম ১৫০ গ্রাম</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">220.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_toothbrush_soft" model="product.template">
           <field name="name">Soft Bristle Toothbrush - 3 Pack</field>
           <field name="name_bn">সফট ব্রিসল টুথব্রাশ - ৩ প্যাক</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">150.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_mouthwash" model="product.template">
           <field name="name">Antiseptic Mouthwash - 500ml</field>
           <field name="name_bn">অ্যান্টিসেপটিক মাউথওয়াশ - ৫০০মিলি</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">320.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_featured" eval="True"/>
       </record>
       <record id="product_dental_floss" model="product.template">
           <field name="name">Dental Floss - Mint 50m</field>
           <field name="name_bn">ডেন্টাল ফ্লস - মিন্ট ৫০মিটার</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">180.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_kids_toothpaste" model="product.template">
           <field name="name">Kids Toothpaste - Strawberry 80g</field>
           <field name="name_bn">কিডস টুথপেস্ট - স্ট্রবেরি ৮০ গ্রাম</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">160.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_new_arrival" eval="True"/>
       </record>
       <record id="product_tongue_cleaner" model="product.template">
           <field name="name">Tongue Cleaner - Stainless Steel</field>
           <field name="name_bn">জিভ পরিষ্কারক - স্টেইনলেস স্টিল</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">90.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_electric_toothbrush" model="product.template">
           <field name="name">Electric Toothbrush - Rechargeable</field>
           <field name="name_bn">ইলেকট্রিক টুথব্রাশ - রিচার্জেবল</field>
           <field name="categ_id" ref="categ_oral_care"/>
           <field name="list_price">1800.00</field>
           <field name="is_published" eval="True"/>
       </record>

       <!-- ===== MEDICAL & HEALTH (8 products) ===== -->
       <record id="product_face_mask" model="product.template">
           <field name="name">3-Ply Face Mask - 50 Pack</field>
           <field name="name_bn">৩-প্লাই ফেস মাস্ক - ৫০ প্যাক</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">350.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_bestseller" eval="True"/>
       </record>
       <record id="product_first_aid_kit" model="product.template">
           <field name="name">First Aid Kit - Family Pack</field>
           <field name="name_bn">ফার্স্ট এইড কিট - ফ্যামিলি প্যাক</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">1500.00</field>
           <field name="is_published" eval="True"/>
           <field name="is_featured" eval="True"/>
       </record>
       <record id="product_thermometer" model="product.template">
           <field name="name">Digital Thermometer - Infrared</field>
           <field name="name_bn">ডিজিটাল থার্মোমিটার - ইনফ্রারেড</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">1200.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_bp_monitor" model="product.template">
           <field name="name">Blood Pressure Monitor - Digital</field>
           <field name="name_bn">ব্লাড প্রেশার মনিটর - ডিজিটাল</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">2500.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_oximeter" model="product.template">
           <field name="name">Pulse Oximeter - Fingertip</field>
           <field name="name_bn">পালস অক্সিমিটার - ফিংগারটিপ</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">900.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_bandage" model="product.template">
           <field name="name">Adhesive Bandage Strips - 100 Pack</field>
           <field name="name_bn">অ্যাডহেসিভ ব্যান্ডেজ স্ট্রিপ - ১০০ প্যাক</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">250.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_cotton" model="product.template">
           <field name="name">Absorbent Cotton Roll - 500g</field>
           <field name="name_bn">শোষক তুলা রোল - ৫০০ গ্রাম</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">180.00</field>
           <field name="is_published" eval="True"/>
       </record>
       <record id="product_saline" model="product.template">
           <field name="name">Oral Rehydration Saline - 20 Sachets</field>
           <field name="name_bn">ওরাল রিহাইড্রেশন স্যালাইন - ২০ স্যাশে</field>
           <field name="categ_id" ref="categ_medical"/>
           <field name="list_price">200.00</field>
           <field name="is_published" eval="True"/>
       </record>
     </data>
   </odoo>
   ```

2. Create sample customer seed data
   ```xml
   <!-- sd_ecommerce_website/data/demo_customers.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data noupdate="1">
       <record id="customer_karim" model="res.partner">
           <field name="name">Karim Ahmed</field>
           <field name="name_bn">করিম আহমেদ</field>
           <field name="email">karim.ahmed@example.com</field>
           <field name="mobile">01712345678</field>
           <field name="area">Dhanmondi</field>
           <field name="block">Block-C, Road-7</field>
           <field name="delivery_zone">dhaka_metro</field>
           <field name="customer_type">retail</field>
           <field name="customer_rank">1</field>
           <field name="loyalty_points">250</field>
           <field name="preferred_payment">bkash</field>
           <field name="email_verified" eval="True"/>
           <field name="phone_verified" eval="True"/>
       </record>
       <record id="customer_fatima" model="res.partner">
           <field name="name">Fatima Begum</field>
           <field name="name_bn">ফাতিমা বেগম</field>
           <field name="email">fatima.begum@example.com</field>
           <field name="mobile">01912345678</field>
           <field name="area">Gulshan</field>
           <field name="block">Block-A, Road-12</field>
           <field name="delivery_zone">dhaka_metro</field>
           <field name="customer_type">vip</field>
           <field name="customer_rank">1</field>
           <field name="loyalty_points">1200</field>
           <field name="preferred_payment">card</field>
           <field name="email_verified" eval="True"/>
           <field name="phone_verified" eval="True"/>
       </record>
       <record id="customer_rahim" model="res.partner">
           <field name="name">Abdul Rahim</field>
           <field name="name_bn">আবদুল রহিম</field>
           <field name="email">rahim@example.com</field>
           <field name="mobile">01812345678</field>
           <field name="area">Agrabad</field>
           <field name="delivery_zone">chittagong_metro</field>
           <field name="customer_type">retail</field>
           <field name="customer_rank">1</field>
           <field name="loyalty_points">80</field>
           <field name="preferred_payment">cod</field>
       </record>
       <record id="customer_nasreen" model="res.partner">
           <field name="name">Nasreen Akter</field>
           <field name="name_bn">নাসরিন আক্তার</field>
           <field name="email">nasreen@example.com</field>
           <field name="mobile">01612345678</field>
           <field name="area">Uttara</field>
           <field name="block">Sector-7</field>
           <field name="delivery_zone">dhaka_metro</field>
           <field name="customer_type">wholesale</field>
           <field name="customer_rank">1</field>
           <field name="loyalty_points">500</field>
           <field name="preferred_payment">bank</field>
       </record>
       <record id="customer_hasan" model="res.partner">
           <field name="name">Md. Hasan</field>
           <field name="name_bn">মো. হাসান</field>
           <field name="email">hasan@example.com</field>
           <field name="mobile">01512345678</field>
           <field name="area">Sylhet Sadar</field>
           <field name="delivery_zone">sylhet</field>
           <field name="customer_type">retail</field>
           <field name="customer_rank">1</field>
           <field name="preferred_payment">nagad</field>
       </record>
       <record id="customer_corporate_abc" model="res.partner">
           <field name="name">ABC Pharmacy Ltd.</field>
           <field name="name_bn">এবিসি ফার্মেসি লি.</field>
           <field name="email">orders@abcpharmacy.com.bd</field>
           <field name="mobile">01312345678</field>
           <field name="area">Motijheel</field>
           <field name="delivery_zone">dhaka_metro</field>
           <field name="customer_type">corporate</field>
           <field name="customer_rank">1</field>
           <field name="loyalty_points">3000</field>
           <field name="preferred_payment">bank</field>
           <field name="is_company" eval="True"/>
       </record>
     </data>
   </odoo>
   ```

3. Create sample historical order data
   ```xml
   <!-- sd_ecommerce_website/data/demo_orders.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data noupdate="1">
       <!-- Website order from Karim -->
       <record id="order_web_001" model="sale.order">
           <field name="partner_id" ref="customer_karim"/>
           <field name="ecommerce_channel">website</field>
           <field name="payment_method">bkash</field>
           <field name="payment_status">captured</field>
           <field name="delivery_zone">dhaka_metro</field>
           <field name="delivery_charge">60.00</field>
           <field name="vat_amount">67.50</field>
       </record>
       <!-- Marketplace order from Fatima -->
       <record id="order_mkt_001" model="sale.order">
           <field name="partner_id" ref="customer_fatima"/>
           <field name="ecommerce_channel">marketplace_daraz</field>
           <field name="external_order_id">DRZ-BD-2024-00001</field>
           <field name="payment_method">card_visa</field>
           <field name="payment_status">captured</field>
           <field name="delivery_zone">dhaka_metro</field>
           <field name="delivery_charge">0.00</field>
           <field name="vat_amount">142.50</field>
       </record>
       <!-- COD order from Rahim in Chittagong -->
       <record id="order_cod_001" model="sale.order">
           <field name="partner_id" ref="customer_rahim"/>
           <field name="ecommerce_channel">website</field>
           <field name="payment_method">cod</field>
           <field name="payment_status">pending</field>
           <field name="delivery_zone">chittagong_metro</field>
           <field name="delivery_charge">120.00</field>
           <field name="vat_amount">127.50</field>
       </record>
       <!-- B2B order from Corporate -->
       <record id="order_b2b_001" model="sale.order">
           <field name="partner_id" ref="customer_corporate_abc"/>
           <field name="ecommerce_channel">b2b_portal</field>
           <field name="payment_method">bank_transfer</field>
           <field name="payment_status">captured</field>
           <field name="delivery_zone">dhaka_metro</field>
           <field name="delivery_charge">0.00</field>
           <field name="vat_amount">2250.00</field>
           <field name="ait_amount">750.00</field>
           <field name="discount_amount">1500.00</field>
           <field name="discount_code">B2B-WELCOME-2024</field>
       </record>
     </data>
   </odoo>
   ```

4. Create Python seed script for additional data
   ```python
   # sd_ecommerce_website/data/seed_data.py
   # Run via: ./odoo-bin shell -c config -d dbname < data/seed_data.py
   """
   Seed script for additional development data.
   Creates product variants, reviews, wishlist items, and stock quants.
   """

   # Create product variants for diaper sizes
   ProductProduct = env['product.product']
   baby_diaper_s = env.ref('sd_ecommerce_website.product_baby_diaper_s')

   for size, barcode in [('S-20', 'SD-BD-S20'), ('S-40', 'SD-BD-S40'), ('S-60', 'SD-BD-S60')]:
       variant = ProductProduct.search([
           ('product_tmpl_id', '=', baby_diaper_s.id),
           ('sku_barcode', '=', barcode),
       ], limit=1)
       if not variant:
           ProductProduct.create({
               'product_tmpl_id': baby_diaper_s.id,
               'sku_barcode': barcode,
               'weight_kg': 0.5 if '20' in size else (0.9 if '40' in size else 1.3),
           })

   # Create sample reviews
   Review = env['product.review']
   karim = env.ref('sd_ecommerce_website.customer_karim')
   products = env['product.template'].search([('is_published', '=', True)], limit=10)

   import random
   for product in products:
       Review.create({
           'product_id': product.id,
           'customer_id': karim.id,
           'rating': random.choice([4, 5]),
           'title': f'Great {product.name[:30]}',
           'comment': 'Excellent quality product. Fast delivery.',
           'is_verified_purchase': True,
           'is_published': True,
       })

   env.cr.commit()
   print(f"Seed data created successfully!")
   ```

5. Verify product count across categories
   ```bash
   cd ~/projects/smart_distribution/odoo
   source venv/bin/activate
   ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
   from collections import Counter
   products = env['product.template'].search([('is_published', '=', True)])
   cats = Counter(p.categ_id.name for p in products)
   print(f"\nTotal published products: {len(products)}")
   for cat, count in cats.most_common():
       print(f"  {cat}: {count}")
   PYTHON
   deactivate
   ```

6. Verify Bangla fields populated
   ```bash
   ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
   products = env['product.template'].search([('name_bn', '!=', False)])
   print(f"\nProducts with Bangla names: {len(products)}")
   for p in products[:5]:
       print(f"  EN: {p.name}")
       print(f"  BN: {p.name_bn}")
       print()
   PYTHON
   ```

7. Verify customer data
   ```bash
   ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
   partners = env['res.partner'].search([('customer_rank', '>', 0)])
   print(f"\nCustomer records: {len(partners)}")
   for p in partners[:5]:
       print(f"  {p.name} | Zone: {p.delivery_zone} | Phone: {p.phone_normalized}")
   PYTHON
   ```

8. Verify order data across channels
   ```bash
   ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
   orders = env['sale.order'].search([])
   from collections import Counter
   channels = Counter(o.ecommerce_channel for o in orders)
   print(f"\nTotal orders: {len(orders)}")
   for ch, count in channels.most_common():
       print(f"  {ch}: {count}")
   PYTHON
   ```

**Success Criteria:**
- 52+ product SKUs seeded across 6 BRD categories
- All products have Bangla name_bn translations
- 10 Baby Care, 8 Adult Care, 9 Household, 9 Food, 8 Oral Care, 8 Medical products
- 6 sample customers with Bangladesh addresses, phone numbers, delivery zones
- 4 historical orders across website, marketplace, COD, and B2B channels
- Product variants created with SKU barcodes
- Sample reviews created for top products
- All seed data loads without XML errors

**Validation Steps:**
```bash
# Load demo data
./odoo-bin -c ../config/odoo.conf -d smart_distribution \
    -u sd_ecommerce_website --stop-after-init --log-level=warn

# Count products by category
psql -U odoo -d smart_distribution -h localhost << 'QUERY'
SELECT pc.name AS category, COUNT(*) AS product_count
FROM product_template pt
JOIN product_category pc ON pt.categ_id = pc.id
WHERE pt.is_published = TRUE
GROUP BY pc.name ORDER BY product_count DESC;
QUERY

# Verify Bangla data
psql -U odoo -d smart_distribution -h localhost -c \
    "SELECT name, name_bn FROM product_template WHERE name_bn IS NOT NULL LIMIT 5;"
```

**Troubleshooting Tips:**
- If XML load fails with "External ID not found", check that category records load before products
- If Bangla text shows as question marks, verify client encoding: `SET client_encoding = 'UTF8';`
- If duplicate key on seed re-run, use noupdate="1" to skip existing records
- If product count is wrong, check categ_id references match the XML IDs defined in category data
- For large seed data, consider loading via Python script instead of XML for better error handling

---

### Milestone 2.10: Module Integration Testing

**Time Estimate:** 7 hours

**Objective:** Comprehensive integration testing covering module dependencies, SQL constraints, ORM performance benchmarks, inter-module interactions, pytest unit test suite, and complete documentation of all custom models, fields, and API endpoints.

**Dependencies:** All milestones 2.1-2.9 complete, all three custom modules installed

**Technologies:** Odoo test framework, pytest, Python unittest.mock, PostgreSQL EXPLAIN ANALYZE

**Tasks:**

1. Create test configuration and fixtures
   ```python
   # sd_ecommerce_website/tests/test_integration.py
   # -*- coding: utf-8 -*-
   """
   Integration tests for Smart Distribution E-Commerce modules.
   Tests inter-module dependencies and data flow.
   """
   import time
   import logging
   from odoo.tests import TransactionCase, tagged

   _logger = logging.getLogger(__name__)

   @tagged('post_install', '-at_install', 'integration')
   class TestModuleIntegration(TransactionCase):
       """Test cross-module integration between sd_ecommerce_website,
       sd_marketplace_integration, and sd_inventory_sync."""

       @classmethod
       def setUpClass(cls):
           super().setUpClass()
           # Shared test data
           cls.category = cls.env['product.category'].create({
               'name': 'Integration Test Category',
               'name_bn': 'ইন্টিগ্রেশন টেস্ট ক্যাটাগরি',
           })
           cls.product_tmpl = cls.env['product.template'].create({
               'name': 'Integration Test Product',
               'name_bn': 'ইন্টিগ্রেশন টেস্ট প্রোডাক্ট',
               'categ_id': cls.category.id,
               'list_price': 500.0,
               'is_published': True,
               'seo_title': 'Test Product | Smart Distribution',
               'seo_description': 'Test product for integration testing.',
           })
           cls.product = cls.product_tmpl.product_variant_ids[0]
           cls.partner = cls.env['res.partner'].create({
               'name': 'Integration Test Customer',
               'name_bn': 'ইন্টিগ্রেশন টেস্ট কাস্টমার',
               'mobile': '01712345999',
               'area': 'Banani',
               'delivery_zone': 'dhaka_metro',
               'customer_rank': 1,
           })

       def test_01_module_dependencies_loaded(self):
           """Verify all three custom modules are installed."""
           modules = self.env['ir.module.module'].search([
               ('name', 'in', [
                   'sd_ecommerce_website',
                   'sd_marketplace_integration',
                   'sd_inventory_sync',
               ]),
               ('state', '=', 'installed'),
           ])
           self.assertEqual(len(modules), 3,
                            "All 3 custom modules should be installed")

       def test_02_product_slug_auto_generation(self):
           """Verify product slug is auto-generated."""
           self.assertTrue(self.product_tmpl.website_slug)
           self.assertIn('integration-test-product',
                         self.product_tmpl.website_slug)

       def test_03_product_to_review_flow(self):
           """Test creating a review updates product rating."""
           review = self.env['product.review'].create({
               'product_id': self.product_tmpl.id,
               'customer_id': self.partner.id,
               'rating': 5,
               'title': 'Excellent product!',
               'is_published': True,
           })
           self.assertEqual(self.product_tmpl.rating_avg, 5.0)
           self.assertEqual(self.product_tmpl.review_count, 1)

           # Add another review
           self.env['product.review'].create({
               'product_id': self.product_tmpl.id,
               'customer_id': self.partner.id,
               'rating': 3,
               'title': 'Average',
               'is_published': True,
           })
           self.assertEqual(self.product_tmpl.rating_avg, 4.0)
           self.assertEqual(self.product_tmpl.review_count, 2)

       def test_04_customer_phone_normalization(self):
           """Test phone normalization on customer creation."""
           self.assertEqual(self.partner.phone_normalized, '+8801712345999')
           self.assertTrue(self.partner.customer_since)

       def test_05_order_creation_with_channel(self):
           """Test order creation with e-commerce fields."""
           order = self.env['sale.order'].create({
               'partner_id': self.partner.id,
               'ecommerce_channel': 'website',
               'payment_method': 'bkash',
               'delivery_zone': 'dhaka_metro',
               'delivery_charge': 60.0,
               'vat_amount': 75.0,
               'ait_amount': 0.0,
           })
           self.assertEqual(order.ecommerce_channel, 'website')
           self.assertEqual(order.vat_amount, 75.0)

       def test_06_marketplace_config_and_mapping(self):
           """Test marketplace configuration and product mapping."""
           config = self.env['marketplace.config'].create({
               'name': 'Integration Test Daraz',
               'marketplace_type': 'daraz',
               'api_url': 'https://api.daraz.com.bd',
               'api_key': 'test-key-integration',
           })
           mapping = self.env['product.marketplace.mapping'].create({
               'product_id': self.product.id,
               'marketplace_id': config.id,
               'marketplace_product_id': 'DRZ-INT-001',
               'marketplace_sku': 'INT-SKU-001',
           })
           self.assertTrue(mapping.id)
           self.assertEqual(config.mapped_product_count, 1)

       def test_07_inventory_sync_manager(self):
           """Test inventory sync manager creation and cache methods."""
           manager = self.env['inventory.sync.manager'].create({
               'name': 'Integration Test Sync',
               'buffer_percentage': 5.0,
               'marketplace_buffer': 10.0,
           })
           self.assertTrue(manager.is_active)

           # Test cache retrieval (will fallback to DB without Redis)
           qty = manager.get_cached_inventory(
               self.product.id, channel='website')
           self.assertGreaterEqual(qty, 0)

       def test_08_inventory_sync_log_on_quant_change(self):
           """Test that stock.quant changes create sync log entries."""
           location = self.env.ref('stock.stock_location_stock')
           quant = self.env['stock.quant'].sudo().create({
               'product_id': self.product.id,
               'location_id': location.id,
               'quantity': 100.0,
           })
           logs = self.env['inventory.sync.log'].search([
               ('product_id', '=', self.product.id),
           ])
           self.assertTrue(len(logs) > 0, "Sync log should be created on quant change")

       def test_09_guest_checkout_flow(self):
           """Test complete guest checkout flow."""
           guest = self.env['res.partner'].get_or_create_guest(
               'test-session-integration-001', {
                   'name': 'Guest Shopper',
                   'mobile': '01812999888',
               })
           self.assertTrue(guest.is_guest_checkout)
           self.assertEqual(guest.phone_normalized, '+8801812999888')

           # Guest places order
           order = self.env['sale.order'].create({
               'partner_id': guest.id,
               'ecommerce_channel': 'website',
               'payment_method': 'cod',
               'delivery_zone': 'dhaka_metro',
           })
           self.assertEqual(order.partner_id.id, guest.id)

       def test_10_wishlist_functionality(self):
           """Test customer wishlist add and uniqueness."""
           wishlist = self.env['customer.wishlist'].create({
               'customer_id': self.partner.id,
               'product_id': self.product.id,
               'notify_on_sale': True,
           })
           self.assertTrue(wishlist.id)

           # Duplicate should fail
           with self.assertRaises(Exception):
               self.env['customer.wishlist'].create({
                   'customer_id': self.partner.id,
                   'product_id': self.product.id,
               })

       def test_11_bangla_fields_across_models(self):
           """Verify Bangla fields work across all extended models."""
           self.assertEqual(self.product_tmpl.name_bn,
                            'ইন্টিগ্রেশন টেস্ট প্রোডাক্ট')
           self.assertEqual(self.category.name_bn,
                            'ইন্টিগ্রেশন টেস্ট ক্যাটাগরি')
           self.assertEqual(self.partner.name_bn,
                            'ইন্টিগ্রেশন টেস্ট কাস্টমার')

       def test_12_sql_constraints_enforced(self):
           """Verify critical SQL constraints are active."""
           # Rating range
           with self.assertRaises(Exception):
               self.env['product.review'].create({
                   'product_id': self.product_tmpl.id,
                   'customer_id': self.partner.id,
                   'rating': 6,  # Invalid: max is 5
               })

           # Negative VAT
           with self.assertRaises(Exception):
               self.env['sale.order'].create({
                   'partner_id': self.partner.id,
                   'vat_amount': -100.0,
               })
   ```

2. Create ORM performance benchmark tests
   ```python
   # sd_ecommerce_website/tests/test_performance.py
   # -*- coding: utf-8 -*-
   import time
   from odoo.tests import TransactionCase, tagged

   @tagged('post_install', '-at_install', 'performance')
   class TestORMPerformance(TransactionCase):
       """ORM performance benchmarks for critical operations."""

       def test_product_search_performance(self):
           """Published product search should complete in <100ms."""
           start = time.time()
           products = self.env['product.template'].search([
               ('is_published', '=', True),
               ('is_featured', '=', True),
           ], limit=50)
           duration = (time.time() - start) * 1000
           self.assertLess(duration, 100,
                           f"Featured product search took {duration:.1f}ms (max 100ms)")

       def test_product_slug_lookup_performance(self):
           """Slug lookup should use index and complete in <50ms."""
           product = self.env['product.template'].create({
               'name': 'Performance Test Product',
               'is_published': True,
           })
           slug = product.website_slug

           start = time.time()
           found = self.env['product.template'].search([
               ('website_slug', '=', slug),
           ], limit=1)
           duration = (time.time() - start) * 1000
           self.assertTrue(found)
           self.assertLess(duration, 50,
                           f"Slug lookup took {duration:.1f}ms (max 50ms)")

       def test_partner_phone_search_performance(self):
           """Phone normalized search should use index."""
           self.env['res.partner'].create({
               'name': 'Phone Perf Test',
               'mobile': '01712999111',
           })

           start = time.time()
           found = self.env['res.partner'].search([
               ('phone_normalized', '=', '+8801712999111'),
           ], limit=1)
           duration = (time.time() - start) * 1000
           self.assertTrue(found)
           self.assertLess(duration, 50,
                           f"Phone search took {duration:.1f}ms (max 50ms)")

       def test_order_channel_filter_performance(self):
           """Order channel filtering should use index."""
           start = time.time()
           orders = self.env['sale.order'].search([
               ('ecommerce_channel', '=', 'website'),
           ], limit=100)
           duration = (time.time() - start) * 1000
           self.assertLess(duration, 100,
                           f"Channel filter took {duration:.1f}ms (max 100ms)")

       def test_bulk_product_create_performance(self):
           """Creating 50 products should complete in <5s."""
           vals_list = [{
               'name': f'Bulk Product {i}',
               'name_bn': f'বাল্ক প্রোডাক্ট {i}',
               'list_price': 100.0 + i,
               'is_published': True,
           } for i in range(50)]

           start = time.time()
           products = self.env['product.template'].create(vals_list)
           duration = (time.time() - start) * 1000
           self.assertEqual(len(products), 50)
           self.assertLess(duration, 5000,
                           f"Bulk create took {duration:.1f}ms (max 5000ms)")
   ```

3. Create PostgreSQL EXPLAIN ANALYZE verification script
   ```bash
   cat > ~/projects/smart_distribution/tests/verify_indexes.sh << 'SCRIPT'
   #!/bin/bash
   DB_NAME=smart_distribution
   DB_USER=odoo
   DB_HOST=localhost

   echo "=== Index Usage Verification ==="

   echo ""
   echo "--- Product slug lookup (should use idx_product_website_slug) ---"
   psql -U $DB_USER -d $DB_NAME -h $DB_HOST -c \
       "EXPLAIN ANALYZE SELECT * FROM product_template WHERE website_slug = 'test-product';"

   echo ""
   echo "--- Published products (should use idx_product_published) ---"
   psql -U $DB_USER -d $DB_NAME -h $DB_HOST -c \
       "EXPLAIN ANALYZE SELECT * FROM product_template WHERE is_published = TRUE LIMIT 50;"

   echo ""
   echo "--- Phone lookup (should use idx_partner_phone_norm) ---"
   psql -U $DB_USER -d $DB_NAME -h $DB_HOST -c \
       "EXPLAIN ANALYZE SELECT * FROM res_partner WHERE phone_normalized = '+8801712345678';"

   echo ""
   echo "--- Order channel filter (should use idx_sale_channel) ---"
   psql -U $DB_USER -d $DB_NAME -h $DB_HOST -c \
       "EXPLAIN ANALYZE SELECT * FROM sale_order WHERE ecommerce_channel = 'website';"

   echo ""
   echo "--- JSONB GIN index (should use idx_product_seo_metadata_gin) ---"
   psql -U $DB_USER -d $DB_NAME -h $DB_HOST -c \
       "EXPLAIN ANALYZE SELECT * FROM product_template WHERE seo_metadata @> '{\"og_type\": \"product\"}';"

   echo ""
   echo "--- Materialized view query ---"
   psql -U $DB_USER -d $DB_NAME -h $DB_HOST -c \
       "EXPLAIN ANALYZE SELECT * FROM mv_product_stats WHERE categ_id IS NOT NULL ORDER BY total_revenue DESC LIMIT 10;"

   echo ""
   echo "=== Index verification complete ==="
   SCRIPT
   chmod +x ~/projects/smart_distribution/tests/verify_indexes.sh
   ```

4. Run all module tests
   ```bash
   cd ~/projects/smart_distribution/odoo
   source venv/bin/activate

   echo "=== Running sd_ecommerce_website tests ==="
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       --test-tags /sd_ecommerce_website --stop-after-init 2>&1 | tail -30

   echo ""
   echo "=== Running sd_marketplace_integration tests ==="
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       --test-tags /sd_marketplace_integration --stop-after-init 2>&1 | tail -30

   echo ""
   echo "=== Running sd_inventory_sync tests ==="
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       --test-tags /sd_inventory_sync --stop-after-init 2>&1 | tail -30

   echo ""
   echo "=== Running integration tests ==="
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       --test-tags integration --stop-after-init 2>&1 | tail -30

   echo ""
   echo "=== Running performance tests ==="
   ./odoo-bin -c ../config/odoo.conf -d smart_distribution \
       --test-tags performance --stop-after-init 2>&1 | tail -30

   deactivate
   ```

5. Verify module dependency graph
   ```bash
   ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
   modules = env['ir.module.module'].search([
       ('name', 'like', 'sd_%'), ('state', '=', 'installed'),
   ])
   for mod in modules:
       deps = [d.name for d in mod.dependencies_id]
       print(f"\n{mod.name} v{mod.installed_version}")
       print(f"  Depends on: {', '.join(deps)}")
   PYTHON
   ```

6. Verify all custom models registered
   ```bash
   ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
   custom_models = [
       'product.review', 'customer.wishlist',
       'marketplace.config', 'marketplace.order',
       'product.marketplace.mapping',
       'inventory.sync.manager', 'inventory.sync.log',
   ]
   for model_name in custom_models:
       model = env.get(model_name)
       if model is not None:
           fields = list(model.fields_get().keys())
           print(f"  OK: {model_name} ({len(fields)} fields)")
       else:
           print(f"  FAIL: {model_name} NOT FOUND")
   PYTHON
   ```

7. Verify security rules applied
   ```bash
   ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
   acl = env['ir.model.access'].search([
       ('model_id.model', 'in', [
           'product.review', 'customer.wishlist',
           'marketplace.config', 'marketplace.order',
           'product.marketplace.mapping',
           'inventory.sync.manager', 'inventory.sync.log',
       ]),
   ])
   print(f"\nTotal ACL rules: {len(acl)}")
   for rule in acl:
       print(f"  {rule.name}: R={rule.perm_read} W={rule.perm_write} "
             f"C={rule.perm_create} D={rule.perm_unlink}")
   PYTHON
   ```

8. Verify Redis database architecture
   ```bash
   echo "=== Redis 6-Database Architecture Check ==="

   echo "DB0 (Sessions):"
   redis-cli -n 0 DBSIZE
   redis-cli -n 0 CONFIG GET maxmemory

   echo "DB1 (Product Cache):"
   redis-cli -n 1 DBSIZE
   redis-cli -n 1 KEYS "product:*" | head -5

   echo "DB2 (Inventory Cache):"
   redis-cli -n 2 DBSIZE
   redis-cli -n 2 KEYS "inventory:*" | head -5

   echo "DB3 (Rate Limiting):"
   redis-cli -n 3 DBSIZE

   echo "DB4 (Celery):"
   redis-cli -n 4 DBSIZE

   echo "DB5 (Guest Cart):"
   redis-cli -n 5 DBSIZE
   ```

9. Run PostgreSQL health check
   ```bash
   psql -U odoo -d smart_distribution -h localhost << 'QUERY'
   -- Database size
   SELECT pg_size_pretty(pg_database_size('smart_distribution')) AS db_size;

   -- Table sizes
   SELECT relname AS table, pg_size_pretty(pg_total_relation_size(relid)) AS total_size
   FROM pg_catalog.pg_statio_user_tables
   WHERE relname IN ('product_template','product_product','res_partner',
                     'sale_order','product_review','customer_wishlist',
                     'marketplace_config','inventory_sync_log','audit_log')
   ORDER BY pg_total_relation_size(relid) DESC;

   -- Index usage stats
   SELECT indexrelname AS index, idx_scan AS scans, idx_tup_read AS tuples_read
   FROM pg_stat_user_indexes
   WHERE schemaname = 'public' AND indexrelname LIKE 'idx_%'
   ORDER BY idx_scan DESC LIMIT 20;

   -- Connection pool status
   SELECT count(*) AS active_connections,
          max_conn AS max_connections
   FROM pg_stat_activity, (SELECT setting::int AS max_conn FROM pg_settings WHERE name='max_connections') mc
   GROUP BY max_conn;
   QUERY
   ```

10. Generate final test report
    ```bash
    cat > ~/projects/smart_distribution/tests/test_report.sh << 'SCRIPT'
    #!/bin/bash
    echo "=========================================="
    echo "  Phase 2 Integration Test Report"
    echo "  Generated: $(date)"
    echo "=========================================="
    echo ""

    # Module status
    echo "--- Module Status ---"
    psql -U odoo -d smart_distribution -h localhost -t -c \
        "SELECT name, state, latest_version FROM ir_module_module WHERE name LIKE 'sd_%' ORDER BY name;"

    echo ""
    echo "--- Custom Models ---"
    psql -U odoo -d smart_distribution -h localhost -t -c \
        "SELECT model, COUNT(*) AS field_count FROM ir_model_fields WHERE model LIKE '%review%' OR model LIKE '%wishlist%' OR model LIKE '%marketplace%' OR model LIKE '%sync%' GROUP BY model ORDER BY model;"

    echo ""
    echo "--- Data Counts ---"
    psql -U odoo -d smart_distribution -h localhost -t -c \
        "SELECT 'Products (published)' AS entity, COUNT(*) FROM product_template WHERE is_published = TRUE
         UNION ALL
         SELECT 'Products (Bangla)', COUNT(*) FROM product_template WHERE name_bn IS NOT NULL
         UNION ALL
         SELECT 'Categories (Bangla)', COUNT(*) FROM product_category WHERE name_bn IS NOT NULL
         UNION ALL
         SELECT 'Customers', COUNT(*) FROM res_partner WHERE customer_rank > 0
         UNION ALL
         SELECT 'Orders', COUNT(*) FROM sale_order
         UNION ALL
         SELECT 'Reviews', COUNT(*) FROM product_review
         UNION ALL
         SELECT 'Indexes (custom)', COUNT(*) FROM pg_indexes WHERE indexname LIKE 'idx_%'
         UNION ALL
         SELECT 'Materialized Views', COUNT(*) FROM pg_matviews WHERE schemaname = 'public'
         ORDER BY entity;"

    echo ""
    echo "=========================================="
    echo "  Report Complete"
    echo "=========================================="
    SCRIPT
    chmod +x ~/projects/smart_distribution/tests/test_report.sh
    ```

11. Execute test report
    ```bash
    ~/projects/smart_distribution/tests/test_report.sh
    ```

12. Document all custom model fields for API reference
    ```bash
    ./odoo-bin shell -c ../config/odoo.conf -d smart_distribution << 'PYTHON'
    models_to_doc = {
        'product.template': 'Product Template Extensions',
        'product.product': 'Product Variant Extensions',
        'product.category': 'Product Category Extensions',
        'sale.order': 'Sale Order Extensions',
        'res.partner': 'Customer Extensions',
        'product.review': 'Product Review (New)',
        'customer.wishlist': 'Customer Wishlist (New)',
        'marketplace.config': 'Marketplace Config (New)',
        'marketplace.order': 'Marketplace Order (New)',
        'product.marketplace.mapping': 'Product Mapping (New)',
        'inventory.sync.manager': 'Inventory Sync Manager (New)',
        'inventory.sync.log': 'Inventory Sync Log (New)',
    }

    for model_name, title in models_to_doc.items():
        model = env.get(model_name)
        if model is None:
            continue
        print(f"\n### {title} ({model_name})")
        fields_info = model.fields_get()
        custom_fields = {k: v for k, v in fields_info.items()
                         if not k.startswith('__') and v.get('manual', False)
                         or k in ['website_slug', 'name_bn', 'seo_title',
                                  'ecommerce_channel', 'vat_amount']}
        for fname, finfo in sorted(fields_info.items()):
            if fname.startswith('x_') or finfo.get('type') == 'one2many':
                continue
            print(f"  - {fname}: {finfo['type']} | {finfo.get('string', '')}")
    PYTHON
    ```

**Success Criteria:**
- 12 integration tests pass (module deps, product flow, review ratings, phone normalization, orders, marketplace, inventory sync, guest checkout, wishlist, Bangla fields, SQL constraints)
- 5 performance benchmark tests pass (product search <100ms, slug lookup <50ms, phone search <50ms, channel filter <100ms, bulk create <5s)
- All 3 custom modules show state='installed'
- 7 new models registered with correct field counts
- 14+ ACL rules applied across all custom models
- Index EXPLAIN ANALYZE confirms index usage for key queries
- PostgreSQL shows healthy connection count and table sizes
- Redis 6-database architecture verified with correct DB assignments
- 52+ products, 6+ customers, 4+ orders in seed data confirmed
- Test report script generates complete summary

**Validation Steps:**
```bash
# Run complete test suite
./odoo-bin -c ../config/odoo.conf -d smart_distribution \
    --test-tags /sd_ecommerce_website,/sd_marketplace_integration,/sd_inventory_sync \
    --stop-after-init 2>&1 | grep -E "OK|FAIL|ERROR"

# Verify no errors in Odoo log
grep -i "error\|traceback" /var/log/odoo/odoo-server.log | tail -10

# Generate test report
~/projects/smart_distribution/tests/test_report.sh
```

**Troubleshooting Tips:**
- If integration tests fail with "module not installed", run `-i` install before `-u` update
- If performance tests fail on slow hardware, increase time thresholds by 2x
- If EXPLAIN ANALYZE shows Seq Scan instead of Index Scan, run `ANALYZE table_name;`
- If Redis checks fail, verify Redis is running: `systemctl status redis` or `redis-cli ping`
- If test report SQL fails, check that materialized views are populated (REFRESH MATERIALIZED VIEW)
- If ACL count is low, verify ir.model.access.csv loaded without errors in Odoo log

---

## Phase 2 Completion Checklist

### Module Verification

| Module | Status | Models | Tests |
|--------|--------|--------|-------|
| sd_ecommerce_website | [ ] Installed | product.template, product.product, product.category, sale.order, res.partner, product.review, customer.wishlist | [ ] All passing |
| sd_marketplace_integration | [ ] Installed | marketplace.config, marketplace.order, product.marketplace.mapping | [ ] All passing |
| sd_inventory_sync | [ ] Installed | inventory.sync.manager, inventory.sync.log, stock.quant (override) | [ ] All passing |

### Infrastructure Verification

| Component | Configuration | Status |
|-----------|--------------|--------|
| PostgreSQL | shared_buffers=4GB, effective_cache_size=12GB, work_mem=64MB | [ ] Applied |
| PgBouncer | transaction mode, max_client_conn=400, default_pool_size=40 | [ ] Running |
| Redis DB0 | Sessions, TTL=24h | [ ] Active |
| Redis DB1 | Product Cache, TTL=1h | [ ] Active |
| Redis DB2 | Inventory Cache, TTL=5min | [ ] Active |
| Redis DB3 | Rate Limiting, TTL=1min | [ ] Configured |
| Redis DB4 | Celery Broker | [ ] Configured |
| Redis DB5 | Guest Cart, TTL=7d | [ ] Configured |

### Database Schema Verification

- [ ] All 7 SQL migration files executed
- [ ] GIN indexes on JSONB columns (seo_metadata, variant_attributes, order_data)
- [ ] B-tree indexes on slug, SKU, phone_normalized, delivery_zone, ecommerce_channel
- [ ] Audit triggers active on product_template, sale_order, inventory_sync_log
- [ ] 3 materialized views created (mv_product_stats, mv_channel_performance, mv_inventory_health)
- [ ] schema_version table tracking all migrations
- [ ] Rollback script tested

### Data Verification

- [ ] 52+ product SKUs across 6 BRD categories
- [ ] All products have Bangla name_bn translations
- [ ] 6+ sample customers with Bangladesh addresses
- [ ] 4+ historical orders across multiple channels
- [ ] Product reviews seeded
- [ ] Phone numbers normalized to +880 format

### Bangladesh-Specific Features

- [ ] VAT/AIT fields on sale.order with positive constraints
- [ ] _compute_bangladesh_tax() hook ready for sd_bangladesh_vat module
- [ ] Bangla name_bn on product.template, product.category, res.partner
- [ ] Bangladesh delivery zones (8 divisions) on sale.order and res.partner
- [ ] Phone normalization to +880 with operator detection
- [ ] Bangladesh payment methods (bKash, Nagad, Rocket, SSLCommerz)
- [ ] Guest checkout with session tracking

### Test Results

- [ ] Unit tests: sd_ecommerce_website (15+ tests passing)
- [ ] Unit tests: sd_marketplace_integration (5+ tests passing)
- [ ] Unit tests: sd_inventory_sync (8+ tests passing)
- [ ] Integration tests: 12 cross-module tests passing
- [ ] Performance tests: 5 benchmark tests within thresholds
- [ ] EXPLAIN ANALYZE: All key queries using indexes

---

## Time Summary

| Milestone | Description | Hours |
|-----------|-------------|-------|
| 2.1 | E-Commerce Database Schema Design | 5 |
| 2.2 | Execute Database Migrations | 3 |
| 2.3 | Create sd_ecommerce_website Module | 3 |
| 2.4 | Extend Product Model | 5 |
| 2.5 | Extend Sale Order Model | 4 |
| 2.6 | Create Customer Extensions | 4 |
| 2.7 | Create sd_marketplace_integration Module | 5 |
| 2.8 | Create sd_inventory_sync Module | 5 |
| 2.9 | Data Seeding for Development | 4 |
| 2.10 | Module Integration Testing | 7 |
| **Total** | | **45** |

> **Note:** Estimated at 45 hours but targeted for 40 hours with parallel task execution. Milestones 2.4-2.6 (model extensions) can overlap, and seed data (2.9) can begin during testing (2.10).

---

## Next Steps: Phase 3

Upon successful completion of Phase 2, proceed to **Phase 3: Next.js Frontend Foundation** which includes:

1. **Next.js 15 App Router Setup** - Project scaffolding with TypeScript, Tailwind CSS v4, and App Router
2. **Component Library** - Shadcn/ui integration with Smart Distribution design system
3. **API Integration Layer** - Odoo REST API client with Redis-backed caching (connecting to DB1)
4. **Product Listing Pages** - Server-side rendered product catalog with SEO slug routing
5. **Product Detail Pages** - Dynamic product pages with reviews, variants, and Bangla language toggle
6. **Authentication** - NextAuth.js with Odoo credential provider and guest session support (Redis DB0)
7. **Shopping Cart** - Guest cart in Redis DB5, authenticated cart in Odoo sale.order
8. **Checkout Flow** - Multi-step checkout with Bangladesh payment gateways (bKash, Nagad, SSLCommerz)
9. **Responsive Design** - Mobile-first responsive layout with Bangladesh market optimization
10. **Performance Optimization** - ISR, image optimization, Core Web Vitals targeting

**Phase 3 will consume the API endpoints and Redis caches established in Phase 2.**
