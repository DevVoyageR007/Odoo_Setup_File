# PERFORMANCE OPTIMIZATION GUIDE
## Smart Distribution ERP Implementation
### FND-005 | Phase 1: Foundation Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | FND-005 |
| Version | 1.0 |
| Status | Final |
| Author | Senior Performance Engineer |
| Date | February 03, 2026 |
| Platform | Odoo 19 Community Edition |
| Technology | Python 3.11, PostgreSQL 15, OWL Framework |
| Target Users | 30 Initial → 100+ Scaled |
| Daily Transactions | 500+ Orders, 50+ GRNs |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Performance Overview and Targets](#2-performance-overview-and-targets)
3. [Database Query Optimization](#3-database-query-optimization)
4. [Database Indexing Strategy](#4-database-indexing-strategy)
5. [Caching Mechanisms](#5-caching-mechanisms)
6. [Code-Level Optimization](#6-code-level-optimization)
7. [Asynchronous Processing](#7-asynchronous-processing)
8. [Frontend Performance](#8-frontend-performance)
9. [Load Testing Methodology](#9-load-testing-methodology)
10. [Performance Monitoring](#10-performance-monitoring)
11. [Performance KPIs and Metrics](#11-performance-kpis-and-metrics)
12. [Implementation Guidelines](#12-implementation-guidelines)
13. [Appendices](#13-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Performance Vision

Smart Distribution ERP shall deliver sub-second response times for all transactional operations at full operational scale. The system architecture prioritizes horizontal scalability, enabling seamless growth from 30 to 150+ concurrent users without performance degradation. Every architectural decision balances immediate performance gains with long-term scalability considerations.

### 1.2 Performance Targets

The following targets establish the performance baseline for all development activities:

| Metric | Target | Critical Threshold | Business Impact |
|--------|--------|-------------------|-----------------|
| Page Load Time | <3 seconds | >5 seconds | User productivity loss |
| Database Query Time | <500ms | >1 second | Transaction processing delays |
| API Response Time | <1 second | >2 seconds | Integration failures |
| Report Generation | <30 seconds | >60 seconds | Decision-making delays |
| Complex Reports | <2 minutes | >5 minutes | Management reporting failures |
| System Uptime | 99.5% | <99% | Business disruption |
| Concurrent Users | 100+ | <50 | Operational capacity limits |

### 1.3 Performance Architecture

The performance optimization strategy employs a multi-layered approach:

1. **Database Layer**: Query optimization, strategic indexing, connection pooling, and partitioning
2. **Application Layer**: ORM optimization, caching strategies, and asynchronous processing
3. **Frontend Layer**: Asset optimization, lazy loading, and CDN integration
4. **Infrastructure Layer**: Load balancing, auto-scaling, and monitoring

---

## 2. PERFORMANCE OVERVIEW AND TARGETS

### 2.1 Performance Targets Table

#### 2.1.1 Response Time Targets

| Operation Type | P50 Target | P95 Target | P99 Target | Maximum |
|---------------|------------|------------|------------|---------|
| Login | 1.0s | 2.0s | 3.0s | 5.0s |
| Dashboard Load | 1.5s | 2.5s | 3.0s | 5.0s |
| List View (100 records) | 1.0s | 1.5s | 2.0s | 3.0s |
| Form View Load | 0.5s | 1.0s | 1.5s | 2.0s |
| Save Operation | 0.5s | 1.0s | 1.5s | 2.0s |
| Search | 0.5s | 1.0s | 1.5s | 2.0s |
| Sales Order Creation | 1.0s | 2.0s | 3.0s | 5.0s |
| Inventory Movement | 0.5s | 1.0s | 1.5s | 2.0s |
| Report Generation | 15s | 25s | 30s | 60s |
| LC Processing | 1.0s | 2.0s | 3.0s | 5.0s |

#### 2.1.2 Database Performance Targets

| Query Type | Target | Critical |
|-----------|--------|----------|
| Simple SELECT | <50ms | >100ms |
| JOIN Query | <200ms | >500ms |
| Aggregate Query | <300ms | >1s |
| Full-Text Search | <500ms | >1s |
| Write Operation | <100ms | >500ms |
| Batch Insert (1000) | <5s | >10s |

### 2.2 User Experience Targets

#### 2.2.1 Perceived Performance

- **First Contentful Paint (FCP)**: <1.5 seconds
- **Time to Interactive (TTI)**: <3.5 seconds
- **Cumulative Layout Shift (CLS)**: <0.1
- **Total Blocking Time (TBT)**: <300ms

#### 2.2.2 Interaction Response

- Button click to visual feedback: <100ms
- Form submission to processing start: <200ms
- Search-as-you-type delay: <300ms debounce
- Modal/dialog open: <200ms

### 2.3 Scalability Targets

#### 2.3.1 User Growth Path

| Phase | Users | Daily Orders | Database Size | Timeline |
|-------|-------|--------------|---------------|----------|
| Initial | 30 | 500 | 10GB | Month 1-6 |
| Growth | 60 | 1,000 | 50GB | Month 7-12 |
| Scale | 100 | 2,000 | 100GB | Year 2 |
| Enterprise | 150 | 3,500 | 250GB | Year 3+ |

#### 2.3.2 Transaction Volume

| Metric | Initial | Growth | Scale | Enterprise |
|--------|---------|--------|-------|------------|
| Orders/Day | 500 | 1,000 | 2,000 | 3,500 |
| GRNs/Day | 50 | 100 | 200 | 350 |
| Invoices/Day | 550 | 1,100 | 2,200 | 3,850 |
| Inventory Moves/Day | 2,000 | 4,000 | 8,000 | 14,000 |
| Report Requests/Day | 100 | 200 | 400 | 700 |
| Peak TPS | 10 | 25 | 50 | 100 |

---

## 3. DATABASE QUERY OPTIMIZATION

### 3.1 Query Analysis Tools

#### 3.1.1 PostgreSQL Query Analysis

Enable and configure query analysis tools:

```sql
-- Enable pg_stat_statements extension
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- Configure in postgresql.conf
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.track = all
pg_stat_statements.max = 10000
pg_stat_statements.track_utility = off
```

Query to analyze slow queries:

```sql
-- Top 20 slowest queries by total time
SELECT 
    query,
    calls,
    total_exec_time,
    mean_exec_time,
    rows,
    100.0 * shared_blks_hit / nullif(shared_blks_hit + shared_blks_read, 0) AS hit_percent
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 20;
```

#### 3.1.2 Odoo Query Logging

Enable query logging in Odoo configuration:

```ini
[options]
log_level = debug_sql
log_db = True
log_db_level = debug
```

Monitor queries through Odoo shell:

```python
# Enable query timing in Odoo shell
env.cr.execute("SET log_min_duration_statement = 100;")

# Profile specific operations
import time
start = time.time()
orders = env['sale.order'].search([('state', '=', 'sale')])
orders.read(['name', 'partner_id', 'amount_total'])
print(f"Query time: {(time.time() - start) * 1000:.2f}ms")
```

### 3.2 Query Optimization Techniques

#### 3.2.1 EXPLAIN ANALYZE Usage

Always use EXPLAIN ANALYZE for query optimization:

```sql
-- Basic EXPLAIN ANALYZE
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT so.name, so.date_order, rp.name as customer, sol.name as product
FROM sale_order so
JOIN res_partner rp ON so.partner_id = rp.id
JOIN sale_order_line sol ON sol.order_id = so.id
WHERE so.state = 'sale'
  AND so.date_order >= CURRENT_DATE - INTERVAL '30 days';
```

#### 3.2.2 Common Query Optimization Patterns

**Optimize OR conditions:**

```sql
-- INEFFICIENT: Multiple OR conditions
SELECT * FROM sale_order 
WHERE state = 'draft' OR state = 'sent' OR state = 'sale';

-- EFFICIENT: Use IN operator
SELECT * FROM sale_order 
WHERE state IN ('draft', 'sent', 'sale');
```

**Optimize date range queries:**

```sql
-- INEFFICIENT: Function on column prevents index usage
SELECT * FROM sale_order 
WHERE EXTRACT(MONTH FROM date_order) = 2;

-- EFFICIENT: Range query uses index
SELECT * FROM sale_order 
WHERE date_order >= '2026-02-01' 
  AND date_order < '2026-03-01';
```

**Optimize LIKE queries:**

```sql
-- INEFFICIENT: Leading wildcard prevents index usage
SELECT * FROM res_partner WHERE name LIKE '%smart%';

-- EFFICIENT: Trailing wildcard can use index
SELECT * FROM res_partner WHERE name LIKE 'Smart%';
```

### 3.3 Connection Pooling with PgBouncer

#### 3.3.1 PgBouncer Configuration

Install and configure PgBouncer for connection pooling:

```ini
; /etc/pgbouncer/pgbouncer.ini
[databases]
odoo_production = host=localhost port=5432 dbname=smart_distribution

[pgbouncer]
listen_port = 6432
listen_addr = 127.0.0.1
auth_type = md5
auth_file = /etc/pgbouncer/userlist.txt

; Pooling settings
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 25
min_pool_size = 10
reserve_pool_size = 5
reserve_pool_timeout = 3

; Connection limits
max_db_connections = 100
max_user_connections = 100

; Timeouts
server_idle_timeout = 600
server_lifetime = 3600
server_connect_timeout = 15
query_timeout = 0
query_wait_timeout = 120
client_idle_timeout = 0
client_login_timeout = 60

; Logging
log_connections = 1
log_disconnections = 1
log_pooler_errors = 1
stats_period = 60
```

#### 3.3.2 Odoo Configuration for PgBouncer

```ini
[options]
db_host = 127.0.0.1
db_port = 6432
db_name = odoo_production
db_user = odoo
db_password = your_secure_password
db_maxconn = 64
```

#### 3.3.3 Connection Pool Sizing

Calculate optimal pool size using the formula:

```
connections = ((core_count * 2) + effective_spindle_count)
```

For Smart Distribution ERP:

| Environment | CPU Cores | Recommended Pool Size | Max Connections |
|------------|-----------|----------------------|-----------------|
| Development | 4 | 10 | 20 |
| Testing | 8 | 20 | 40 |
| Production | 16 | 40 | 100 |

### 3.4 Query Plan Analysis

#### 3.4.1 Reading Query Plans

```sql
-- Example query plan analysis for sales reporting
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT 
    p.name as product,
    pt.categ_id,
    SUM(sol.product_uom_qty) as total_qty,
    SUM(sol.price_subtotal) as total_revenue
FROM sale_order_line sol
JOIN sale_order so ON sol.order_id = so.id
JOIN product_product p ON sol.product_id = p.id
JOIN product_template pt ON p.product_tmpl_id = pt.id
WHERE so.date_order >= '2026-01-01'
  AND so.state = 'sale'
GROUP BY p.name, pt.categ_id
ORDER BY total_revenue DESC;
```

**Key metrics to monitor:**
- **Seq Scan**: Indicates missing index - investigate
- **Nested Loop**: Check if small table driving large
- **Hash Join**: Memory-intensive, monitor work_mem
- **Bitmap Heap Scan**: Good for selective queries

#### 3.4.2 Query Plan Optimization Checklist

- [ ] No Seq Scan on large tables (>10,000 rows)
- [ ] Index usage on WHERE clause columns
- [ ] JOIN conditions use indexed columns
- [ ] LIMIT applied before sorting when possible
- [ ] Avoid sorting large result sets
- [ ] Use appropriate JOIN types (INNER vs LEFT)

### 3.5 Partitioning Strategy

#### 3.5.1 Partition Large Tables

Implement partitioning for high-volume tables:

```sql
-- Create partitioned table for stock_move
CREATE TABLE stock_move_partitioned (
    id SERIAL,
    product_id INTEGER NOT NULL,
    location_id INTEGER NOT NULL,
    location_dest_id INTEGER NOT NULL,
    date TIMESTAMP NOT NULL,
    state VARCHAR(20),
    product_uom_qty NUMERIC
) PARTITION BY RANGE (date);

-- Create monthly partitions
CREATE TABLE stock_move_y2026m01 PARTITION OF stock_move_partitioned
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
CREATE TABLE stock_move_y2026m02 PARTITION OF stock_move_partitioned
    FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');
```

#### 3.5.2 Tables Requiring Partitioning

| Table | Partition Key | Recommended Strategy |
|-------|--------------|---------------------|
| stock_move | date | Monthly partitions |
| sale_order | date_order | Monthly partitions |
| purchase_order | date_order | Monthly partitions |
| account_move | date | Monthly partitions |
| account_move_line | date | Monthly partitions |
| mail_message | date | Weekly partitions |
| ir_attachment | create_date | Monthly partitions |


---

## 4. DATABASE INDEXING STRATEGY

### 4.1 Index Types

#### 4.1.1 B-tree Index (Default)

```sql
-- Standard B-tree index for equality and range queries
CREATE INDEX idx_sale_order_state_date ON sale_order(state, date_order);

-- Partial index for active orders only
CREATE INDEX idx_sale_order_active ON sale_order(date_order, partner_id)
    WHERE state IN ('draft', 'sent', 'sale');
```

#### 4.1.2 Hash Index

```sql
-- Hash index for equality-only queries
CREATE INDEX idx_res_partner_email_hash ON res_partner USING HASH(email);
```

#### 4.1.3 GiST Index

```sql
-- GiST for range types and geometric data
CREATE INDEX idx_stock_quant_lot_dates ON stock_quant 
    USING GiST (lot_id, int4range(id, id));
```

#### 4.1.4 GIN Index

```sql
-- GIN for full-text search
CREATE INDEX idx_product_template_name_gin ON product_template 
    USING GIN (to_tsvector('english', name || ' ' || COALESCE(description, '')));

-- GIN for JSONB columns
CREATE INDEX idx_sale_order_jsonb_data ON sale_order USING GIN (jsonb_data);
```

#### 4.1.5 BRIN Index

```sql
-- BRIN for large, naturally ordered tables
CREATE INDEX idx_stock_move_date_brin ON stock_move 
    USING BRIN (date) WITH (pages_per_range = 128);
```

### 4.2 When to Create Indexes

#### 4.2.1 Index Decision Matrix

| Factor | Create Index | Avoid Index |
|--------|-------------|-------------|
| Query Frequency | >100/day | <10/day |
| Table Size | >10,000 rows | <1,000 rows |
| Cardinality | High (>100 distinct) | Low (<10 distinct) |
| Write Frequency | Read-heavy | Write-heavy |
| Query Type | SELECT, JOIN | INSERT, UPDATE |

#### 4.2.2 Index Creation Criteria

Create indexes when:
- Column used in WHERE clauses frequently
- Column used in JOIN conditions
- Column used in ORDER BY clauses
- Foreign key columns (automatically created by Odoo)
- Columns used in GROUP BY for aggregation

Avoid indexes when:
- Table has <1000 rows
- Column has very low cardinality (boolean, status with few values)
- Write-heavy tables with infrequent reads
- Frequently updated columns

### 4.3 Index Strategy by Module

#### 4.3.1 LC Management Module

```sql
-- LC Management indexes
CREATE INDEX idx_lc_management_state ON lc_management(state);
CREATE INDEX idx_lc_management_date ON lc_management(lc_opening_date);
CREATE INDEX idx_lc_management_partner ON lc_management(partner_id, state);
CREATE INDEX idx_lc_management_currency ON lc_management(currency_id, state);
CREATE INDEX idx_lc_management_expiry ON lc_management(expiry_date) 
    WHERE state NOT IN ('closed', 'cancelled');
CREATE INDEX idx_lc_shipment_lc_id ON lc_shipment(lc_id, state);
CREATE INDEX idx_lc_cost_distribution_lc ON lc_cost_distribution(lc_id);
```

#### 4.3.2 Inventory Module

```sql
-- Stock move indexes
CREATE INDEX idx_stock_move_product_date ON stock_move(product_id, date DESC);
CREATE INDEX idx_stock_move_location ON stock_move(location_id, location_dest_id);
CREATE INDEX idx_stock_move_state_date ON stock_move(state, date);
CREATE INDEX idx_stock_move_origin ON stock_move(origin);
CREATE INDEX idx_stock_move_picking ON stock_move(picking_id);

-- Stock quant indexes
CREATE INDEX idx_stock_quant_product_location ON stock_quant(product_id, location_id);
CREATE INDEX idx_stock_quant_lot ON stock_quant(lot_id) WHERE lot_id IS NOT NULL;
CREATE INDEX idx_stock_quant_available ON stock_quant(product_id, location_id, quantity)
    WHERE quantity > 0;

-- Lot/Serial indexes
CREATE INDEX idx_stock_production_lot_product ON stock_production_lot(product_id);
CREATE INDEX idx_stock_production_lot_expiry ON stock_production_lot(expiration_date)
    WHERE expiration_date IS NOT NULL;
```

#### 4.3.3 Sales Module

```sql
-- Sale order indexes
CREATE INDEX idx_sale_order_partner_date ON sale_order(partner_id, date_order DESC);
CREATE INDEX idx_sale_order_state_date ON sale_order(state, date_order);
CREATE INDEX idx_sale_order_user_id ON sale_order(user_id, state);
CREATE INDEX idx_sale_order_name ON sale_order(name);
CREATE INDEX idx_sale_order_origin ON sale_order(origin);

-- Sale order line indexes
CREATE INDEX idx_sale_order_line_order ON sale_order_line(order_id);
CREATE INDEX idx_sale_order_line_product ON sale_order_line(product_id);
CREATE INDEX idx_sale_order_line_invoice ON sale_order_line(invoice_lines);
```

#### 4.3.4 Purchase Module

```sql
-- Purchase order indexes
CREATE INDEX idx_purchase_order_partner_date ON purchase_order(partner_id, date_order DESC);
CREATE INDEX idx_purchase_order_state ON purchase_order(state);
CREATE INDEX idx_purchase_order_date_planned ON purchase_order(date_planned);

-- Purchase order line indexes
CREATE INDEX idx_purchase_order_line_order ON purchase_order_line(order_id);
CREATE INDEX idx_purchase_order_line_product ON purchase_order_line(product_id);
```

#### 4.3.5 Accounting Module

```sql
-- Account move indexes
CREATE INDEX idx_account_move_date ON account_move(date);
CREATE INDEX idx_account_move_state ON account_move(state);
CREATE INDEX idx_account_move_partner ON account_move(partner_id, date);
CREATE INDEX idx_account_move_name ON account_move(name);

-- Account move line indexes
CREATE INDEX idx_account_move_line_move ON account_move_line(move_id);
CREATE INDEX idx_account_move_line_account ON account_move_line(account_id, date);
CREATE INDEX idx_account_move_line_partner ON account_move_line(partner_id, date);
CREATE INDEX idx_account_move_line_reconcile ON account_move_line(reconciled, full_reconcile_id)
    WHERE reconciled = false;
```

### 4.4 Index Maintenance

#### 4.4.1 Index Monitoring

```sql
-- Find unused indexes (run after representative workload)
SELECT 
    schemaname,
    relname as table_name,
    indexrelname as index_name,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size,
    idx_scan as index_scans
FROM pg_stat_user_indexes
WHERE idx_scan = 0 
  AND indexrelname NOT LIKE 'pg_toast%'
  AND indexrelname NOT LIKE 'pg_catalog%'
ORDER BY pg_relation_size(indexrelid) DESC;
```

#### 4.4.2 Index Rebuilding

```sql
-- Reindex bloated indexes
REINDEX INDEX CONCURRENTLY idx_sale_order_partner_date;

-- Reindex entire table
REINDEX TABLE CONCURRENTLY sale_order;

-- Find bloated indexes
SELECT 
    current_database() AS db, 
    schemaname, 
    tablename, 
    indexname,
    pg_size_pretty(pg_relation_size(indexrelid)) AS index_size,
    idx_scan as index_scans
FROM pg_stat_user_indexes
JOIN pg_index USING (indexrelid)
WHERE pg_relation_size(indexrelid) > 100000000
ORDER BY pg_relation_size(indexrelid) DESC;
```

### 4.5 Composite Indexes

#### 4.5.1 Multi-Column Index Design

```sql
-- Composite index for common query pattern
CREATE INDEX idx_sale_order_state_date_desc ON sale_order(state, date_order DESC);

-- Composite index for reporting queries
CREATE INDEX idx_sale_order_partner_state_date ON sale_order(partner_id, state, date_order);

-- Covering index for common lookups
CREATE INDEX idx_product_product_template_active ON product_product(product_tmpl_id, active) 
    INCLUDE (default_code, barcode);
```

#### 4.5.2 Index Column Ordering

Follow these rules for composite index column ordering:

1. **Equality columns first**: Columns with `=` conditions
2. **Range columns second**: Columns with `>, <, BETWEEN`
3. **ORDER BY columns last**: Columns in ORDER BY clause

```sql
-- Good: Equality first, range second, sort last
CREATE INDEX idx_good ON sale_order(state, date_order, name);

-- Bad: Range first prevents use for other equality conditions
CREATE INDEX idx_bad ON sale_order(date_order, state, name);
```

---

## 5. CACHING MECHANISMS

### 5.1 Caching Architecture

The Smart Distribution ERP implements a multi-level caching strategy:

| Level | Technology | Use Case | TTL |
|-------|-----------|----------|-----|
| Browser | HTTP Cache | Static assets | 1 year |
| CDN | CloudFlare/AWS CloudFront | Static files | 1 year |
| Application | Odoo ORM Cache | Computed values | Varies |
| Session | Redis | User sessions | 7 days |
| Data Cache | Redis | Query results | 5-60 min |
| Database | PostgreSQL Shared Buffers | Disk pages | Persistent |

### 5.2 Redis Implementation

#### 5.2.1 Redis Installation and Configuration

```bash
# Install Redis
sudo apt-get update
sudo apt-get install redis-server

# Configure Redis for Odoo
sudo nano /etc/redis/redis.conf
```

```conf
# /etc/redis/redis.conf - Optimized for Odoo
maxmemory 2gb
maxmemory-policy allkeys-lru
maxmemory-samples 5

save 900 1
save 300 10
save 60 10000

tcp-keepalive 300
timeout 0
tcp-backlog 511

hz 10
dynamic-hz yes

requirepass your_redis_password_here

notify-keyspace-events Ex
```

#### 5.2.2 Odoo Configuration for Redis

```ini
[options]
session_store = redis
redis_host = localhost
redis_port = 6379
redis_password = your_redis_password_here
redis_dbindex = 0

redis_cache_host = localhost
redis_cache_port = 6379
redis_cache_dbindex = 1

longpolling_port = 8072
```

#### 5.2.3 Redis Session Store Implementation

```python
# custom_addons/redis_session_store/session.py
import json
import redis
from odoo.http import OpenERPSession
from odoo.tools import config

class RedisSessionStore:
    def __init__(self):
        self.redis = redis.Redis(
            host=config.get('redis_host', 'localhost'),
            port=int(config.get('redis_port', 6379)),
            password=config.get('redis_password'),
            db=int(config.get('redis_dbindex', 0)),
            decode_responses=True
        )
        self.session_lifetime = 60 * 60 * 24 * 7
    
    def get(self, sid):
        data = self.redis.get(f"session:{sid}")
        if data:
            return json.loads(data)
        return {}
    
    def save(self, session):
        sid = session.sid
        data = session.get_pseudo_session_dict()
        serialized = json.dumps(data, default=str)
        self.redis.setex(f"session:{sid}", self.session_lifetime, serialized)
    
    def delete(self, session):
        self.redis.delete(f"session:{session.sid}")
```

### 5.3 Application-Level Caching

#### 5.3.1 ORM Cache Decorator

```python
from odoo import api, models, tools
from odoo.tools import ormcache

class ProductProduct(models.Model):
    _inherit = 'product.product'
    
    @tools.ormcache('self.id')
    def get_product_price_cache(self, pricelist_id, quantity=1.0):
        return self.with_context(pricelist=pricelist_id).price
    
    @api.model
    @tools.ormcache('template_id')
    def get_product_variant_count(self, template_id):
        return self.search_count([('product_tmpl_id', '=', template_id)])
    
    def clear_price_cache(self):
        self.get_product_price_cache.clear_cache(self.env.cr.dbname)
```

#### 5.3.2 Custom Cache Implementation

```python
# custom_addons/performance_tools/cache_manager.py
import hashlib
import json
from functools import wraps
from odoo.tools import config
import redis

class CacheManager:
    def __init__(self):
        self.redis = redis.Redis(
            host=config.get('redis_cache_host', 'localhost'),
            port=int(config.get('redis_cache_port', 6379)),
            password=config.get('redis_password'),
            db=int(config.get('redis_cache_dbindex', 1)),
            decode_responses=True
        )
        self.default_ttl = 3600
    
    def _generate_key(self, prefix, *args, **kwargs):
        key_data = json.dumps({'args': args, 'kwargs': kwargs}, sort_keys=True, default=str)
        hash_key = hashlib.md5(key_data.encode()).hexdigest()
        return f"{prefix}:{hash_key}"
    
    def get(self, key, default=None):
        value = self.redis.get(key)
        if value:
            return json.loads(value)
        return default
    
    def set(self, key, value, ttl=None):
        ttl = ttl or self.default_ttl
        serialized = json.dumps(value, default=str)
        self.redis.setex(key, ttl, serialized)
    
    def delete_pattern(self, pattern):
        for key in self.redis.scan_iter(match=pattern):
            self.redis.delete(key)
    
    def cached(self, prefix, ttl=None):
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                cache_key = self._generate_key(prefix, *args, **kwargs)
                cached_value = self.get(cache_key)
                if cached_value is not None:
                    return cached_value
                result = func(*args, **kwargs)
                self.set(cache_key, result, ttl)
                return result
            return wrapper
        return decorator

cache = CacheManager()
```

### 5.4 Query Result Caching

```python
# custom_addons/performance_tools/query_cache.py
from odoo import api, models
from .cache_manager import cache

class BaseModelCache(models.AbstractModel):
    _name = 'base.model.cache'
    _description = 'Base Model with Query Caching'
    
    @api.model
    def cached_search_read(self, domain=None, fields=None, offset=0, limit=None, order=None, cache_ttl=300):
        cache_key = f"search_read:{self._name}:{hash(str(domain))}:{hash(str(fields))}"
        result = cache.get(cache_key)
        if result is not None:
            return result
        result = self.search_read(domain, fields, offset, limit, order)
        cache.set(cache_key, result, cache_ttl)
        return result

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    @api.model
    def get_dashboard_stats_cached(self):
        @cache.cached('dashboard_stats', ttl=300)
        def _compute_stats():
            return {
                'draft_count': self.search_count([('state', '=', 'draft')]),
                'today_orders': self.search_count([
                    ('date_order', '>=', fields.Date.today()),
                    ('state', 'in', ['sale', 'done'])
                ]),
            }
        return _compute_stats()
```

### 5.5 Cache Invalidation

```python
# custom_addons/performance_tools/cache_invalidation.py
from odoo import api, models
from .cache_manager import cache

class CacheInvalidationMixin(models.AbstractModel):
    _name = 'cache.invalidation.mixin'
    _description = 'Cache Invalidation Mixin'
    
    def write(self, vals):
        result = super().write(vals)
        self._invalidate_model_cache()
        return result
    
    def unlink(self):
        self._invalidate_model_cache()
        return super().unlink()
    
    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        self._invalidate_model_cache()
        return records
    
    def _invalidate_model_cache(self):
        cache_pattern = f"*{self._name}*"
        cache.delete_pattern(cache_pattern)

class ProductTemplate(models.Model):
    _inherit = ['product.template', 'cache.invalidation.mixin']
    _name = 'product.template'
```

---

## 6. CODE-LEVEL OPTIMIZATION

### 6.1 ORM Query Optimization

#### 6.1.1 search_read vs search + read

```python
# INEFFICIENT: Separate search and read
def get_orders_inefficient(self):
    orders = self.env['sale.order'].search([('state', '=', 'sale')])
    result = []
    for order in orders:
        result.append({
            'name': order.name,
            'partner': order.partner_id.name,
            'amount': order.amount_total,
        })
    return result

# EFFICIENT: Use search_read
def get_orders_efficient(self):
    return self.env['sale.order'].search_read(
        [('state', '=', 'sale')],
        ['name', 'partner_id', 'amount_total'],
        limit=100
    )
```

#### 6.1.2 Field Selection Optimization

```python
# INEFFICIENT: Read all fields
def get_product_details_bad(self, product_ids):
    products = self.env['product.product'].browse(product_ids)
    return products.read()

# EFFICIENT: Read only needed fields
def get_product_details_good(self, product_ids):
    products = self.env['product.product'].browse(product_ids)
    return products.read(['name', 'list_price', 'default_code', 'qty_available'])

# EFFICIENT: Use mapped for single field
def get_product_names(self, product_ids):
    products = self.env['product.product'].browse(product_ids)
    return products.mapped('name')
```

### 6.2 Avoiding N+1 Queries

```python
# INEFFICIENT: N+1 query problem
def get_order_details_bad(self):
    orders = self.env['sale.order'].search([('state', '=', 'sale')], limit=100)
    result = []
    for order in orders:
        result.append({
            'order': order.name,
            'customer': order.partner_id.name,
            'salesperson': order.user_id.name,
        })
    return result

# EFFICIENT: Prefetch related records
def get_order_details_good(self):
    orders = self.env['sale.order'].search([('state', '=', 'sale')], limit=100)
    orders.mapped('partner_id')
    orders.mapped('user_id')
    
    result = []
    for order in orders:
        result.append({
            'order': order.name,
            'customer': order.partner_id.name,
            'salesperson': order.user_id.name,
        })
    return result
```

### 6.3 Computed Fields Optimization

```python
# INEFFICIENT: Non-stored computed field
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    total_weight = fields.Float(compute='_compute_total_weight')

# EFFICIENT: Store computed fields
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    total_weight = fields.Float(
        compute='_compute_total_weight',
        store=True,
        readonly=True,
    )
    
    @api.depends('order_line.product_id', 'order_line.product_uom_qty')
    def _compute_total_weight(self):
        for order in self:
            order.total_weight = sum(
                line.product_id.weight * line.product_uom_qty 
                for line in order.order_line
            )
```

### 6.4 Batch Processing

```python
class StockPicking(models.Model):
    _inherit = 'stock.picking'
    
    def action_confirm_batch(self, picking_ids):
        pickings = self.browse(picking_ids)
        batch_size = 100
        for i in range(0, len(pickings), batch_size):
            batch = pickings[i:i + batch_size]
            batch.action_confirm()
            if i + batch_size < len(pickings):
                self.env.cr.commit()

def iterate_large_dataset(self, domain, batch_size=1000):
    offset = 0
    while True:
        batch = self.search(domain, limit=batch_size, offset=offset)
        if not batch:
            break
        yield batch
        offset += batch_size
        if offset % 5000 == 0:
            self.env.cache.invalidate()
```

---

## 7. ASYNCHRONOUS PROCESSING

### 7.1 Background Jobs with ir.cron

```xml
<!-- data/cron_jobs.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="ir_cron_daily_sales_report" model="ir.cron">
        <field name="name">Generate Daily Sales Report</field>
        <field name="model_id" ref="model_sale_report"/>
        <field name="state">code</field>
        <field name="code">model.generate_daily_report()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">days</field>
        <field name="numbercall">-1</field>
    </record>

    <record id="ir_cron_lc_expiry_check" model="ir.cron">
        <field name="name">Check LC Expiry Dates</field>
        <field name="model_id" ref="model_lc_management"/>
        <field name="state">code</field>
        <field name="code">model.check_expiring_lcs()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">days</field>
    </record>

    <record id="ir_cron_reorder_check" model="ir.cron">
        <field name="name">Check Inventory Reorder Levels</field>
        <field name="model_id" ref="model_stock_warehouse_orderpoint"/>
        <field name="state">code</field>
        <field name="code">model.run_scheduler()</field>
        <field name="interval_number">4</field>
        <field name="interval_type">hours</field>
    </record>
</odoo>
```

### 7.2 Queue Management

```python
# models/queue_job.py
from odoo import api, fields, models
import json
import traceback

class QueueJob(models.Model):
    _name = 'queue.job'
    _description = 'Background Job Queue'
    _order = 'priority DESC, create_date ASC'
    
    name = fields.Char(required=True)
    model_name = fields.Char(required=True)
    method_name = fields.Char(required=True)
    args = fields.Text()
    kwargs = fields.Text()
    priority = fields.Integer(default=5)
    state = fields.Selection([
        ('pending', 'Pending'),
        ('started', 'Started'),
        ('done', 'Done'),
        ('failed', 'Failed'),
    ], default='pending')
    retry_count = fields.Integer(default=0)
    max_retries = fields.Integer(default=3)
    
    @api.model
    def enqueue(self, model, method, args=None, kwargs=None, priority=5, max_retries=3, description=None):
        return self.create({
            'name': description or f"{model}.{method}",
            'model_name': model,
            'method_name': method,
            'args': json.dumps(args or []),
            'kwargs': json.dumps(kwargs or {}),
            'priority': priority,
            'max_retries': max_retries,
        })
    
    def run(self):
        self.ensure_one()
        try:
            self.write({'state': 'started'})
            self.env.cr.commit()
            
            model = self.env[self.model_name]
            method = getattr(model, self.method_name)
            args = json.loads(self.args)
            kwargs = json.loads(self.kwargs)
            
            result = method.with_user(self.user_id)(*args, **kwargs)
            self.write({'state': 'done', 'result': json.dumps(result, default=str)})
        except Exception as e:
            if self.retry_count < self.max_retries:
                self.write({
                    'retry_count': self.retry_count + 1,
                    'state': 'pending',
                })
            else:
                self.write({
                    'state': 'failed',
                    'error_message': traceback.format_exc(),
                })
```

### 7.3 Long-Running Task Handling

```python
class ReportGenerator(models.Model):
    _name = 'report.generator'
    
    def generate_large_report_async(self, report_type, date_from, date_to):
        job = self.env['queue.job'].enqueue(
            model='report.generator',
            method='_generate_report_job',
            args=[report_type, date_from, date_to],
            priority=8,
            description=f"Generate {report_type} Report"
        )
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Report Queued'),
                'message': _('Your report will be ready soon. Job ID: %s') % job.id,
                'type': 'success',
            }
        }
    
    def _generate_report_job(self, report_type, date_from, date_to):
        if report_type == 'sales_detailed':
            return self._generate_sales_report(date_from, date_to)
    
    def _generate_sales_report(self, date_from, date_to):
        orders = self.env['sale.order'].search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', '=', 'sale'),
        ])
        
        report_lines = []
        for order in orders:
            for line in order.order_line:
                report_lines.append({
                    'order': order.name,
                    'date': order.date_order.strftime('%Y-%m-%d'),
                    'customer': order.partner_id.name,
                    'product': line.product_id.name,
                    'quantity': line.product_uom_qty,
                    'total': line.price_subtotal,
                })
        
        report = self.env['generated.report'].create({
            'name': f'Sales Report {date_from} to {date_to}',
            'report_type': 'sales',
            'data': json.dumps(report_lines),
        })
        
        return {'report_id': report.id, 'record_count': len(report_lines)}
```


---

## 8. FRONTEND PERFORMANCE

### 8.1 JavaScript Optimization

#### 8.1.1 OWL Component Optimization

```javascript
// static/src/js/optimized_component.js
/** @odoo-module **/

import { Component, useState, onMounted } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

export class OptimizedDashboard extends Component {
    setup() {
        super.setup();
        
        this.state = useState({
            loading: false,
            data: null,
        });
        
        this.debouncedSearch = this.debounce(this.onSearch.bind(this), 300);
        this.rpc = useService("rpc");
        this.orm = useService("orm");
        
        onMounted(() => {
            this.loadData();
        });
    }
    
    async loadData() {
        if (this.state.loading) return;
        
        this.state.loading = true;
        try {
            const [orders, products] = await Promise.all([
                this.orm.searchRead("sale.order", [["state", "=", "sale"]], ["name", "amount_total"], { limit: 100 }),
                this.orm.searchRead("product.product", [["active", "=", true]], ["name"], { limit: 50 }),
            ]);
            
            this.state.data = { orders, products };
        } catch (error) {
            console.error("Failed to load data", error);
        } finally {
            this.state.loading = false;
        }
    }
    
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
}
```

#### 8.1.2 Asset Loading Optimization

```python
# __manifest__.py - Asset optimization
{
    'name': 'Smart Distribution Performance',
    'assets': {
        'web.assets_backend': [
            ('preload', 'smart_distribution/static/src/js/critical.js'),
            ('lazy', 'smart_distribution/static/src/js/charts.js'),
            'smart_distribution/static/src/js/utils.js',
        ],
        'web.assets_frontend': [
            'smart_distribution/static/dist/frontend.min.js',
            'smart_distribution/static/dist/frontend.min.css',
        ],
    },
}
```

### 8.2 CSS Optimization

```scss
// static/src/scss/critical.scss
.odoo-dashboard {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1rem;
    padding: 1rem;
    
    .dashboard-card {
        background: white;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        padding: 1.5rem;
        min-height: 200px;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        
        &:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.15);
        }
    }
    
    .chart-container {
        contain: layout style paint;
        content-visibility: auto;
    }
}

:root {
    --primary-color: #714B67;
    --secondary-color: #00A09D;
    --border-radius: 8px;
    --transition-speed: 0.2s;
}
```

### 8.3 Image Optimization

```python
# models/ir_attachment.py
from odoo import api, models
from PIL import Image
import io

class IrAttachment(models.Model):
    _inherit = 'ir.attachment'
    
    def _process_image_upload(self):
        for attachment in self:
            if attachment.mimetype and attachment.mimetype.startswith('image/'):
                try:
                    self._convert_to_webp(attachment)
                except Exception as e:
                    _logger.warning(f"Image optimization failed: {e}")
    
    def _convert_to_webp(self, attachment):
        image = Image.open(io.BytesIO(attachment.datas))
        output = io.BytesIO()
        
        if image.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', image.size, (255, 255, 255))
            background.paste(image, mask=image.split()[-1] if image.mode != 'P' else None)
            image = background
        
        image.save(output, 'WEBP', quality=85, method=6)
        
        attachment.write({
            'datas': output.getvalue(),
            'name': attachment.name.rsplit('.', 1)[0] + '.webp',
        })
```

### 8.4 CDN Integration

```nginx
# /etc/nginx/sites-available/odoo-cdn
server {
    listen 443 ssl http2;
    server_name cdn.smartdistributionbd.com;
    
    ssl_certificate /etc/ssl/certs/cdn.crt;
    ssl_certificate_key /etc/ssl/private/cdn.key;
    
    gzip on;
    gzip_types text/plain text/css application/json application/javascript;
    gzip_min_length 1000;
    
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot|webp)$ {
        root /var/www/odoo/static;
        expires 1y;
        add_header Cache-Control "public, immutable";
        add_header Vary "Accept-Encoding";
    }
}
```

---

## 9. LOAD TESTING METHODOLOGY

### 9.1 Load Testing Tools

#### 9.1.1 Locust Load Testing Script

```python
# locustfile.py
from locust import HttpUser, task, between
import random

class OdooUser(HttpUser):
    wait_time = between(1, 5)
    
    def on_start(self):
        self.login()
    
    def login(self):
        response = self.client.post("/web/session/authenticate", json={
            "jsonrpc": "2.0",
            "params": {
                "db": "smart_distribution",
                "login": f"user{self.user_id}@test.com",
                "password": "test123"
            }
        })
        if response.status_code == 200:
            result = response.json()
            self.uid = result.get("result", {}).get("uid")
    
    @task(10)
    def load_dashboard(self):
        self.client.get("/web")
    
    @task(5)
    def search_sales_orders(self):
        self.client.post("/web/dataset/call_kw/sale.order/search_read", json={
            "jsonrpc": "2.0",
            "params": {
                "model": "sale.order",
                "method": "search_read",
                "args": [[["state", "=", "sale"]]],
                "kwargs": {
                    "fields": ["name", "partner_id", "amount_total"],
                    "limit": 80
                }
            }
        })
    
    @task(3)
    def create_sales_order(self):
        partner_id = random.randint(1, 1000)
        product_id = random.randint(1, 500)
        
        self.client.post("/web/dataset/call_kw/sale.order/create", json={
            "jsonrpc": "2.0",
            "params": {
                "model": "sale.order",
                "method": "create",
                "args": [{
                    "partner_id": partner_id,
                    "order_line": [[0, 0, {
                        "product_id": product_id,
                        "product_uom_qty": random.randint(1, 100)
                    }]]
                }],
            }
        })
```

### 9.2 Test Scenarios

| Scenario | Users | Duration | Ramp-up | Target TPS |
|----------|-------|----------|---------|------------|
| Baseline | 10 | 10 min | 2 min | 5 |
| Normal Load | 30 | 30 min | 5 min | 15 |
| Peak Load | 60 | 30 min | 10 min | 30 |
| Stress Test | 100 | 1 hour | 15 min | 50 |

### 9.3 Transaction Mix

| Transaction Type | Normal Load % | Peak Load % |
|-----------------|---------------|-------------|
| Login | 10% | 5% |
| Dashboard View | 25% | 20% |
| List View Load | 20% | 15% |
| Create Record | 15% | 20% |
| Update Record | 10% | 15% |
| Report Generation | 3% | 5% |

### 9.4 System Monitoring During Load Tests

```python
# monitoring/load_test_monitor.py
import psutil
import psycopg2
import time
import json

class LoadTestMonitor:
    def __init__(self, db_config):
        self.db_config = db_config
        self.metrics = []
    
    def collect_system_metrics(self):
        return {
            'timestamp': time.time(),
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_io': psutil.disk_io_counters()._asdict(),
        }
    
    def collect_postgres_metrics(self):
        conn = psycopg2.connect(**self.db_config)
        cursor = conn.cursor()
        
        cursor.execute("SELECT count(*) FROM pg_stat_activity WHERE state = 'active'")
        active_connections = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT count(*) FROM pg_stat_activity 
            WHERE state = 'active' AND now() - query_start > interval '5 seconds'
        """)
        slow_queries = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'active_connections': active_connections,
            'slow_queries': slow_queries,
        }
    
    def start_monitoring(self, duration_minutes=30):
        end_time = time.time() + (duration_minutes * 60)
        
        while time.time() < end_time:
            metrics = {
                'system': self.collect_system_metrics(),
                'postgres': self.collect_postgres_metrics(),
            }
            self.metrics.append(metrics)
            time.sleep(10)
        
        with open('load_test_metrics.json', 'w') as f:
            json.dump(self.metrics, f, indent=2, default=str)
```

### 9.5 Capacity Planning

| Users | CPU Cores | RAM | PostgreSQL Connections | Odoo Workers |
|-------|-----------|-----|------------------------|--------------|
| 30 | 4 | 16GB | 50 | 2-3 |
| 60 | 8 | 32GB | 100 | 4-5 |
| 100 | 16 | 64GB | 200 | 6-8 |
| 150 | 24 | 128GB | 300 | 10-12 |

---

## 10. PERFORMANCE MONITORING

### 10.1 APM Tools Setup

```python
# models/performance_log.py
from odoo import api, fields, models
import time
import psutil

class PerformanceLog(models.Model):
    _name = 'performance.log'
    _description = 'Performance Log Entry'
    _order = 'create_date DESC'
    
    name = fields.Char(required=True)
    model_name = fields.Char()
    method_name = fields.Char()
    execution_time_ms = fields.Float()
    memory_usage_mb = fields.Float()
    query_count = fields.Integer()
    user_id = fields.Many2one('res.users')
    
    @api.model
    def log_performance(self, name, execution_time, query_count=0, model_name=None, method_name=None):
        process = psutil.Process()
        memory_mb = process.memory_info().rss / 1024 / 1024
        
        self.create({
            'name': name,
            'model_name': model_name,
            'method_name': method_name,
            'execution_time_ms': execution_time * 1000,
            'memory_usage_mb': memory_mb,
            'query_count': query_count,
            'user_id': self.env.user.id,
        })
```

### 10.2 Query Performance Monitoring

```sql
-- Analyze slow queries
SELECT 
    query,
    calls,
    round(total_exec_time::numeric, 2) as total_time_ms,
    round(mean_exec_time::numeric, 2) as avg_time_ms,
    rows,
    round((100 * total_exec_time / sum(total_exec_time) OVER ())::numeric, 2) as percent_time
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 20;
```

### 10.3 Server Resource Monitoring

```python
# models/system_monitor.py
from odoo import api, fields, models
import psutil

class SystemMonitor(models.Model):
    _name = 'system.monitor'
    _description = 'System Resource Monitor'
    
    timestamp = fields.Datetime(default=fields.Datetime.now)
    cpu_percent = fields.Float()
    memory_percent = fields.Float()
    memory_used_mb = fields.Float()
    memory_total_mb = fields.Float()
    disk_percent = fields.Float()
    postgres_connections = fields.Integer()
    
    @api.model
    def collect_metrics(self):
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        self.env.cr.execute("SELECT count(*) FROM pg_stat_activity WHERE datname = current_database()")
        postgres_connections = self.env.cr.fetchone()[0]
        
        return self.create({
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': memory.percent,
            'memory_used_mb': memory.used / 1024 / 1024,
            'memory_total_mb': memory.total / 1024 / 1024,
            'disk_percent': disk.percent,
            'postgres_connections': postgres_connections,
        })
```

### 10.4 Real User Monitoring (RUM)

```javascript
// static/src/js/rum_monitor.js
class RUMMonitor {
    constructor() {
        this.metrics = {};
        this.init();
    }
    
    init() {
        this.observeLCP();
        this.observeFID();
        this.observeCLS();
        this.measureNavigationTiming();
        window.addEventListener('beforeunload', () => this.sendMetrics());
    }
    
    observeLCP() {
        new PerformanceObserver((list) => {
            const entries = list.getEntries();
            const lastEntry = entries[entries.length - 1];
            this.metrics.lcp = lastEntry.renderTime || lastEntry.loadTime;
        }).observe({ entryTypes: ['largest-contentful-paint'] });
    }
    
    observeFID() {
        new PerformanceObserver((list) => {
            for (const entry of list.getEntries()) {
                this.metrics.fid = entry.processingStart - entry.startTime;
            }
        }).observe({ entryTypes: ['first-input'] });
    }
    
    observeCLS() {
        let clsValue = 0;
        new PerformanceObserver((list) => {
            for (const entry of list.getEntries()) {
                if (!entry.hadRecentInput) {
                    clsValue += entry.value;
                }
            }
            this.metrics.cls = clsValue;
        }).observe({ entryTypes: ['layout-shift'] });
    }
    
    measureNavigationTiming() {
        window.addEventListener('load', () => {
            setTimeout(() => {
                const navEntry = performance.getEntriesByType('navigation')[0];
                if (navEntry) {
                    this.metrics.ttfb = navEntry.responseStart - navEntry.startTime;
                    this.metrics.loadTime = navEntry.loadEventEnd - navEntry.startTime;
                }
            }, 0);
        });
    }
    
    sendMetrics() {
        const data = {
            ...this.metrics,
            url: window.location.href,
            timestamp: new Date().toISOString(),
        };
        navigator.sendBeacon('/web/rum/metrics', JSON.stringify(data));
    }
}

new RUMMonitor();
```

---

## 11. PERFORMANCE KPIS AND METRICS

### 11.1 Response Time Metrics

| Metric | P50 | P95 | P99 | Critical |
|--------|-----|-----|-----|----------|
| Page Load | 1.5s | 3.0s | 5.0s | >5s |
| API Response | 200ms | 800ms | 1500ms | >2s |
| Database Query | 50ms | 300ms | 800ms | >1s |
| Report Generation | 10s | 25s | 45s | >60s |

### 11.2 Throughput Metrics

| Endpoint | Target RPS | Burst RPS |
|----------|-----------|-----------|
| /web/login | 10 | 50 |
| /web | 20 | 100 |
| /web/dataset/call_kw | 50 | 200 |
| /web/export | 5 | 20 |

### 11.3 Error Rate Metrics

| Error Category | Target | Warning | Critical |
|---------------|--------|---------|----------|
| HTTP 5xx | <0.1% | 0.5% | >1% |
| HTTP 4xx | <1% | 5% | >10% |
| Database Errors | <0.01% | 0.1% | >0.5% |

### 11.4 Resource Utilization

| Resource | Normal | Warning | Critical |
|----------|--------|---------|----------|
| CPU Usage | <50% | 50-75% | >75% |
| Memory Usage | <60% | 60-80% | >80% |
| Disk Usage | <70% | 70-85% | >85% |

---

## 12. IMPLEMENTATION GUIDELINES

### 12.1 Performance Checklist

```markdown
## Pre-Deployment Performance Checklist

### Database Optimization
- [ ] All necessary indexes created
- [ ] pg_stat_statements enabled
- [ ] Slow query logging configured (>500ms)
- [ ] Connection pooling (PgBouncer) configured
- [ ] PostgreSQL performance parameters tuned
- [ ] Partitioning configured for large tables
- [ ] VACUUM and ANALYZE run on all tables

### Application Optimization
- [ ] ORM queries reviewed for N+1 problems
- [ ] search_read used instead of search + read loops
- [ ] Computed fields marked with store=True
- [ ] Batch operations implemented
- [ ] Caching configured (Redis)
- [ ] Session store moved to Redis

### Frontend Optimization
- [ ] JavaScript bundles minified
- [ ] CSS compiled and minified
- [ ] Images optimized and converted to WebP
- [ ] Lazy loading implemented
- [ ] CDN configured

### Testing
- [ ] Load tests passed (30 users, 30 min)
- [ ] Response times <3 seconds (P95)
- [ ] Error rate <1%
- [ ] Database query time <500ms (avg)
```

### 12.2 Code Review Performance Gates

```markdown
## Performance Code Review Checklist

### Query Performance
- [ ] No queries inside loops
- [ ] search_read used for list views
- [ ] read() with specific fields
- [ ] N+1 queries prevented
- [ ] Database indexes exist

### Memory Management
- [ ] Large datasets processed in batches
- [ ] Cache invalidation handled
- [ ] No memory leaks in loops

### Caching
- [ ] @tools.ormcache used for static data
- [ ] Appropriate TTL values set
```

### 12.3 Performance Testing Schedule

| Test Type | Frequency | Trigger |
|-----------|-----------|---------|
| Unit Performance Tests | Every commit | CI/CD |
| Load Test (30 users) | Weekly | Release candidate |
| Stress Test (100 users) | Monthly | Major release |
| Endurance Test (8 hours) | Quarterly | Before deployment |

---

## 13. APPENDICES

### Appendix A: Index Creation Scripts

```sql
-- ============================================
-- SMART DISTRIBUTION ERP - INDEX CREATION SCRIPT
-- ============================================

-- LC Management Indexes
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lc_management_state ON lc_management(state);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lc_management_date ON lc_management(lc_opening_date);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lc_management_partner_state ON lc_management(partner_id, state);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lc_management_expiry ON lc_management(expiry_date) 
    WHERE state NOT IN ('closed', 'cancelled');
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lc_shipment_lc_id ON lc_shipment(lc_id, state);

-- Sales Indexes
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_sale_order_partner_date ON sale_order(partner_id, date_order DESC);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_sale_order_state_date ON sale_order(state, date_order);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_sale_order_user_state ON sale_order(user_id, state);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_sale_order_line_order_product ON sale_order_line(order_id, product_id);

-- Purchase Indexes
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_purchase_order_partner_date ON purchase_order(partner_id, date_order DESC);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_purchase_order_state_date ON purchase_order(state, date_order);

-- Inventory Indexes
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_stock_move_product_date ON stock_move(product_id, date DESC);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_stock_move_location ON stock_move(location_id, location_dest_id);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_stock_move_state_date ON stock_move(state, date);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_stock_quant_product_location ON stock_quant(product_id, location_id);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_stock_production_lot_expiry ON stock_production_lot(expiration_date)
    WHERE expiration_date IS NOT NULL;

-- Accounting Indexes
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_account_move_date ON account_move(date);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_account_move_state ON account_move(state);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_account_move_partner_date ON account_move(partner_id, date);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_account_move_line_account_date ON account_move_line(account_id, date);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_account_move_line_reconcile ON account_move_line(reconciled, full_reconcile_id) 
    WHERE reconciled = false;

-- Product Indexes
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_product_product_template_active ON product_product(product_tmpl_id, active);

-- Partner Indexes
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_res_partner_customer ON res_partner(customer_rank) WHERE customer_rank > 0;
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_res_partner_supplier ON res_partner(supplier_rank) WHERE supplier_rank > 0;

-- Analyze all tables
ANALYZE lc_management;
ANALYZE sale_order;
ANALYZE purchase_order;
ANALYZE stock_move;
ANALYZE stock_quant;
ANALYZE account_move;
ANALYZE account_move_line;
ANALYZE product_product;
ANALYZE res_partner;
```

### Appendix B: PostgreSQL Performance Configuration

```conf
# ============================================
# postgresql.conf - Performance Configuration
# ============================================

# Connection Settings
max_connections = 200
superuser_reserved_connections = 5
listen_addresses = 'localhost'
port = 5432

# Memory Settings
shared_buffers = 8GB
effective_cache_size = 24GB
work_mem = 16MB
maintenance_work_mem = 2GB
huge_pages = try

# Query Planning
random_page_cost = 1.1
effective_io_concurrency = 200
default_statistics_target = 100

# WAL Configuration
wal_buffers = 16MB
min_wal_size = 1GB
max_wal_size = 4GB
checkpoint_completion_target = 0.9
checkpoint_timeout = 10min

# Query Logging
log_destination = 'stderr'
logging_collector = on
log_directory = 'log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_rotation_age = 1d
log_rotation_size = 100MB
log_min_duration_statement = 500
log_checkpoints = on
log_connections = on
log_disconnections = on
log_lock_waits = on
log_temp_files = 0
log_autovacuum_min_duration = 0
log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '

# Autovacuum
autovacuum = on
autovacuum_max_workers = 3
autovacuum_naptime = 1min
autovacuum_vacuum_threshold = 50
autovacuum_analyze_threshold = 50
autovacuum_vacuum_scale_factor = 0.1
autovacuum_analyze_scale_factor = 0.05

# Extensions
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.track = all
pg_stat_statements.max = 10000

# Locale
datestyle = 'iso, mdy'
timezone = 'Asia/Dhaka'
default_text_search_config = 'pg_catalog.english'
```

### Appendix C: Odoo Performance Configuration

```ini
; ============================================
; odoo.conf - Performance Configuration
; ============================================

[options]
; Database Configuration
db_host = 127.0.0.1
db_port = 6432
db_name = smart_distribution
db_user = odoo
db_password = your_secure_password
db_maxconn = 64

; Server Configuration
http_port = 8069
longpolling_port = 8072
proxy_mode = True
workers = 9
max_cron_threads = 2
limit_memory_soft = 2147483648
limit_memory_hard = 2684354560
limit_request = 8192
limit_time_cpu = 120
limit_time_real = 240
limit_time_real_cron = 600

; Performance Tuning
osv_memory_age_limit = 1.0
transient_age_limit = 1.0

; Caching Configuration
session_store = redis
redis_host = localhost
redis_port = 6379
redis_password = your_redis_password
redis_dbindex = 0

redis_cache_host = localhost
redis_cache_port = 6379
redis_cache_dbindex = 1

; Data Directory
data_dir = /var/lib/odoo/.local/share/Odoo

; Logging Configuration
logfile = /var/log/odoo/odoo-server.log
log_level = info
log_handler = [':INFO', 'odoo.http.rpc:DEBUG']

; Security
list_db = False

; Addons Path
addons_path = /opt/odoo/odoo/addons,/opt/odoo/custom_addons

; Demo Data
without_demo = all
```

### Appendix D: Load Test Scripts

#### D.1 Locust Test Script

```python
#!/usr/bin/env python3
"""
Smart Distribution ERP Load Testing Script
"""

from locust import HttpUser, task, between
import random

class OdooBaseUser(HttpUser):
    abstract = True
    
    def on_start(self):
        self.login()
    
    def login(self):
        response = self.client.post("/web/session/authenticate", json={
            "jsonrpc": "2.0",
            "params": {
                "db": "smart_distribution",
                "login": f"user{self.user_id}@test.com",
                "password": "test123"
            }
        })
        if response.status_code == 200:
            result = response.json()
            self.uid = result.get("result", {}).get("uid")

class SalesUser(OdooBaseUser):
    wait_time = between(2, 10)
    weight = 5
    
    @task(10)
    def load_dashboard(self):
        self.client.get("/web")
    
    @task(20)
    def search_sales_orders(self):
        self.client.post("/web/dataset/call_kw/sale.order/search_read", json={
            "jsonrpc": "2.0",
            "params": {
                "model": "sale.order",
                "method": "search_read",
                "args": [[["state", "=", "sale"]]],
                "kwargs": {
                    "fields": ["name", "partner_id", "amount_total"],
                    "limit": 80
                }
            }
        })
    
    @task(5)
    def create_sales_order(self):
        partner_id = random.randint(1, 1000)
        product_id = random.randint(1, 500)
        
        self.client.post("/web/dataset/call_kw/sale.order/create", json={
            "jsonrpc": "2.0",
            "params": {
                "model": "sale.order",
                "method": "create",
                "args": [{
                    "partner_id": partner_id,
                    "order_line": [[0, 0, {
                        "product_id": product_id,
                        "product_uom_qty": random.randint(1, 100)
                    }]]
                }],
            }
        })

class WarehouseUser(OdooBaseUser):
    wait_time = between(5, 15)
    weight = 3
    
    @task(10)
    def process_delivery(self):
        self.client.post("/web/dataset/call_kw/stock.picking/search_read", json={
            "jsonrpc": "2.0",
            "params": {
                "model": "stock.picking",
                "method": "search_read",
                "args": [[["state", "=", "assigned"]]],
                "kwargs": {
                    "fields": ["name", "origin", "state"],
                    "limit": 50
                }
            }
        })
```

#### D.2 Monitoring Script

```python
# monitor.py - Standalone monitoring script
import psutil
import requests
import time
import json
from datetime import datetime

def collect_metrics():
    return {
        'timestamp': datetime.now().isoformat(),
        'cpu_percent': psutil.cpu_percent(interval=1),
        'memory': {
            'percent': psutil.virtual_memory().percent,
            'used_gb': psutil.virtual_memory().used / (1024**3),
            'total_gb': psutil.virtual_memory().total / (1024**3),
        },
        'disk': {
            'percent': psutil.disk_usage('/').percent,
            'used_gb': psutil.disk_usage('/').used / (1024**3),
        },
    }

def check_odoo_health(url='http://localhost:8069'):
    try:
        response = requests.get(f"{url}/web/health", timeout=5)
        return {
            'status': 'up' if response.status_code == 200 else 'down',
            'response_time': response.elapsed.total_seconds(),
        }
    except Exception as e:
        return {'status': 'error', 'error': str(e)}

if __name__ == "__main__":
    metrics = {
        'system': collect_metrics(),
        'odoo': check_odoo_health(),
    }
    
    with open(f"metrics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(json.dumps(metrics, indent=2))
```

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Senior Performance Engineer | Initial release |

---

## Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Performance Lead | [Name] | _____________ | ________ |
| Technical Architect | [Name] | _____________ | ________ |
| Project Manager | [Name] | _____________ | ________ |

---

**END OF DOCUMENT**
