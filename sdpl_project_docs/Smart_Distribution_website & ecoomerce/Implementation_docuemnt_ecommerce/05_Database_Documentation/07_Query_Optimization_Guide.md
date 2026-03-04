# Query Optimization Guide

**Document ID:** DB-007  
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
2. [Query Analysis Fundamentals](#2-query-analysis-fundamentals)
3. [Indexing Strategies](#3-indexing-strategies)
4. [Query Optimization Techniques](#4-query-optimization-techniques)
5. [E-Commerce Query Patterns](#5-e-commerce-query-patterns)
6. [Slow Query Resolution](#6-slow-query-resolution)
7. [Partitioning Strategies](#7-partitioning-strategies)
8. [Caching Strategies](#8-caching-strategies)
9. [Best Practices](#9-best-practices)
10. [Query Templates](#10-query-templates)

---

## 1. Executive Summary

### 1.1 Purpose
This document provides comprehensive query optimization guidelines for the Smart Distribution E-Commerce platform, ensuring fast response times and efficient database resource utilization.

### 1.2 Query Performance Targets

| Query Type | Target Response Time | Maximum Acceptable |
|------------|---------------------|-------------------|
| Product Search | < 50ms | < 200ms |
| Order Lookup | < 30ms | < 100ms |
| Dashboard Stats | < 100ms | < 500ms |
| Report Generation | < 5s | < 30s |
| Sync Operations | < 2s | < 10s |
| Inventory Check | < 20ms | < 100ms |

---

## 2. Query Analysis Fundamentals

### 2.1 EXPLAIN ANALYZE Usage

```sql
-- Basic execution plan analysis
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT * FROM ecommerce_order 
WHERE customer_phone = '01712345678' 
AND order_date > '2026-01-01';

-- Detailed JSON output for complex analysis
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT * FROM ecommerce_order 
WHERE customer_phone = '01712345678' 
AND order_date > '2026-01-01';

-- Visualize with costs
EXPLAIN (ANALYZE, COSTS, VERBOSE, BUFFERS)
SELECT eo.*, eol.product_name
FROM ecommerce_order eo
JOIN ecommerce_order_line eol ON eo.id = eol.ecommerce_order_id
WHERE eo.channel_id = 1
AND eo.order_date > CURRENT_DATE - INTERVAL '30 days';
```

### 2.2 Understanding Execution Plans

```sql
-- Example: Sequential Scan (Bad for large tables)
EXPLAIN ANALYZE
SELECT * FROM ecommerce_order WHERE customer_phone = '01712345678';
-- Seq Scan on ecommerce_order (cost=0.00..1234.56 rows=10 width=420)

-- After adding index
EXPLAIN ANALYZE
SELECT * FROM ecommerce_order WHERE customer_phone = '01712345678';
-- Index Scan using idx_ecommerce_order_phone (cost=0.42..8.44 rows=10 width=420)
```

### 2.3 Query Performance Monitoring

```sql
-- Enable query tracking
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- Reset statistics
SELECT pg_stat_statements_reset();

-- Top slow queries by total time
SELECT 
    query,
    calls,
    round(total_exec_time::numeric, 2) as total_time,
    round(mean_exec_time::numeric, 2) as avg_time,
    round(stddev_exec_time::numeric, 2) as stddev_time,
    rows,
    round((100 * total_exec_time / sum(total_exec_time) OVER ())::numeric, 2) as pct_total_time
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 20;

-- Top slow queries by average time
SELECT 
    query,
    calls,
    round(mean_exec_time::numeric, 2) as avg_time,
    max_exec_time,
    rows
FROM pg_stat_statements
WHERE calls > 100
ORDER BY mean_exec_time DESC
LIMIT 20;
```

---

## 3. Indexing Strategies

### 3.1 Index Types and Use Cases

| Index Type | Best For | Example |
|------------|----------|---------|
| B-tree | Equality, range queries | Primary keys, timestamps |
| Hash | Exact match only | Phone numbers (rarely used) |
| GiST | Geographic data | PostGIS spatial queries |
| GIN | Full-text search, arrays | JSONB, text search |
| BRIN | Very large, ordered tables | Time-series data |

### 3.2 B-Tree Index Guidelines

```sql
-- Single column index for equality lookups
CREATE INDEX CONCURRENTLY idx_product_sku 
    ON product_template(default_code);

-- Composite index for multi-column queries (column order matters!)
-- Good for: WHERE channel_id = X AND order_date > Y
CREATE INDEX CONCURRENTLY idx_ecommerce_order_channel_date 
    ON ecommerce_order(channel_id, order_date DESC);

-- Bad index (wrong column order)
-- WHERE order_date > Y AND channel_id = X won't use this efficiently
CREATE INDEX idx_bad_order ON ecommerce_order(order_date, channel_id);

-- Partial index for filtered queries
CREATE INDEX CONCURRENTLY idx_ecommerce_order_pending 
    ON ecommerce_order(customer_phone) 
    WHERE import_status = 'pending';

-- Covering index to avoid table lookups
CREATE INDEX CONCURRENTLY idx_ecommerce_order_covering
    ON ecommerce_order(customer_phone, order_date) 
    INCLUDE (total_amount, import_status);
```

### 3.3 Index Maintenance

```sql
-- Find unused indexes
SELECT 
    schemaname,
    relname as table_name,
    indexrelname as index_name,
    idx_scan as times_used,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
WHERE idx_scan = 0
AND indexrelname NOT LIKE '%pk%'
AND indexrelname NOT LIKE '%uniq%'
ORDER BY pg_relation_size(indexrelid) DESC;

-- Find duplicate indexes
SELECT 
    t.tablename,
    array_agg(i.indexname) as indexes,
    pg_size_pretty(sum(pg_relation_size(i.indexname::regclass))) as total_size
FROM pg_indexes i
JOIN pg_indexes t ON i.tablename = t.tablename
    AND i.indexdef LIKE '%(' || split_part(split_part(t.indexdef, '(', 2), ')', 1) || '%'
WHERE i.indexname != t.indexname
GROUP BY t.tablename
HAVING count(*) > 1;

-- Reindex concurrently (no lock)
REINDEX INDEX CONCURRENTLY idx_ecommerce_order_channel_date;

-- Analyze after creating indexes
ANALYZE ecommerce_order;
```

---

## 4. Query Optimization Techniques

### 4.1 SELECT Optimization

```sql
-- ❌ Bad: SELECT *
SELECT * FROM ecommerce_order WHERE customer_phone = '01712345678';

-- ✅ Good: Select only needed columns
SELECT id, order_number, total_amount, order_status 
FROM ecommerce_order 
WHERE customer_phone = '01712345678';

-- ❌ Bad: Functions on indexed columns (prevents index usage)
SELECT * FROM ecommerce_order 
WHERE DATE(order_date) = '2026-02-08';

-- ✅ Good: Range comparison
SELECT * FROM ecommerce_order 
WHERE order_date >= '2026-02-08' 
AND order_date < '2026-02-09';

-- ❌ Bad: Leading wildcard (can't use index)
SELECT * FROM ecommerce_order 
WHERE customer_name LIKE '%Ahmed%';

-- ✅ Good: Trailing wildcard (can use index)
SELECT * FROM ecommerce_order 
WHERE customer_name LIKE 'Ahmed%';
```

### 4.2 JOIN Optimization

```sql
-- ✅ Use appropriate join types
-- INNER JOIN when both sides must match
SELECT eo.id, eol.product_name, eol.quantity
FROM ecommerce_order eo
INNER JOIN ecommerce_order_line eol ON eo.id = eol.ecommerce_order_id
WHERE eo.channel_id = 1;

-- LEFT JOIN when parent may not have children
SELECT eo.id, COUNT(eol.id) as line_count
FROM ecommerce_order eo
LEFT JOIN ecommerce_order_line eol ON eo.id = eol.ecommerce_order_id
GROUP BY eo.id;

-- ✅ Join order optimization (smallest table first)
-- PostgreSQL optimizer usually handles this, but explicit hints help
SELECT /*+ Leading(eo) */
    eo.id, epm.external_product_id, ec.name as channel_name
FROM ecommerce_order eo
JOIN ecommerce_product_mapping epm ON eo.channel_id = epm.channel_id
JOIN ecommerce_channel ec ON eo.channel_id = ec.id
WHERE eo.order_date > CURRENT_DATE - INTERVAL '7 days';
```

### 4.3 Aggregation Optimization

```sql
-- ❌ Bad: Multiple subqueries
SELECT 
    channel_id,
    (SELECT COUNT(*) FROM ecommerce_order WHERE channel_id = c.id) as order_count,
    (SELECT SUM(total_amount) FROM ecommerce_order WHERE channel_id = c.id) as revenue
FROM ecommerce_channel c;

-- ✅ Good: Single aggregation with GROUP BY
SELECT 
    c.id,
    c.name,
    COUNT(eo.id) as order_count,
    COALESCE(SUM(eo.total_amount), 0) as revenue
FROM ecommerce_channel c
LEFT JOIN ecommerce_order eo ON c.id = eo.channel_id
GROUP BY c.id, c.name;

-- ✅ Use FILTER clause for conditional aggregation
SELECT 
    channel_id,
    COUNT(*) as total_orders,
    COUNT(*) FILTER (WHERE import_status = 'completed') as completed_orders,
    COUNT(*) FILTER (WHERE import_status = 'failed') as failed_orders,
    AVG(total_amount) FILTER (WHERE import_status = 'completed') as avg_completed_amount
FROM ecommerce_order
WHERE order_date >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY channel_id;
```

### 4.4 Pagination Optimization

```sql
-- ❌ Bad: OFFSET for large pages (gets slower as OFFSET grows)
SELECT * FROM ecommerce_order 
ORDER BY order_date DESC 
LIMIT 20 OFFSET 10000;

-- ✅ Good: Keyset pagination (cursor-based)
-- First page
SELECT * FROM ecommerce_order 
WHERE order_date <= CURRENT_TIMESTAMP
ORDER BY order_date DESC, id DESC 
LIMIT 20;

-- Next page (use last values from previous page)
SELECT * FROM ecommerce_order 
WHERE order_date < '2026-02-08 10:30:00' 
   OR (order_date = '2026-02-08 10:30:00' AND id < 12345)
ORDER BY order_date DESC, id DESC 
LIMIT 20;

-- Alternative: Using row value comparison
SELECT * FROM ecommerce_order 
WHERE (order_date, id) < ('2026-02-08 10:30:00', 12345)
ORDER BY order_date DESC, id DESC 
LIMIT 20;
```

---

## 5. E-Commerce Query Patterns

### 5.1 Product Catalog Search

```sql
-- Optimized product search with full-text capabilities
CREATE INDEX CONCURRENTLY idx_product_name_trgm 
    ON product_template USING gin (name gin_trgm_ops);

-- Fast product search with multiple filters
EXPLAIN (ANALYZE, BUFFERS)
SELECT 
    pt.id,
    pt.name,
    pt.list_price,
    pt.default_code as sku,
    pt.qty_available as stock_quantity
FROM product_template pt
WHERE pt.website_published = TRUE
    AND pt.sale_ok = TRUE
    AND pt.qty_available > 0
    AND (
        pt.name ILIKE '%diaper%'
        OR pt.default_code ILIKE '%diaper%'
        OR pt.description_sale ILIKE '%diaper%'
    )
    AND EXISTS (
        SELECT 1 FROM product_category pc
        WHERE pt.categ_id = pc.id
        AND (pc.name = 'Baby Care' OR pc.parent_id IN (
            SELECT id FROM product_category WHERE name = 'Baby Care'
        ))
    )
ORDER BY pt.website_sequence NULLS LAST, pt.name
LIMIT 20;
```

### 5.2 Order Processing Queries

```sql
-- Optimized query for order import processing
-- Uses partial index on pending orders
CREATE INDEX CONCURRENTLY idx_ecommerce_order_import_pending
    ON ecommerce_order(channel_id, external_order_id)
    WHERE import_status = 'pending';

-- Fast lookup of pending orders by channel
SELECT 
    eo.id,
    eo.external_order_id,
    eo.customer_phone,
    eo.total_amount,
    eo.order_date
FROM ecommerce_order eo
WHERE eo.channel_id = 1
    AND eo.import_status = 'pending'
ORDER BY eo.order_date ASC
LIMIT 100;

-- Optimized query for duplicate order detection
CREATE INDEX CONCURRENTLY idx_ecommerce_order_duplicate_check
    ON ecommerce_order(channel_id, customer_phone, total_amount, DATE(order_date));

SELECT 
    eo1.id as original_order_id,
    eo2.id as potential_duplicate_id,
    eo1.external_order_id,
    eo2.external_order_id as duplicate_external_id
FROM ecommerce_order eo1
JOIN ecommerce_order eo2 ON 
    eo1.channel_id = eo2.channel_id
    AND eo1.customer_phone = eo2.customer_phone
    AND eo1.total_amount = eo2.total_amount
    AND DATE(eo1.order_date) = DATE(eo2.order_date)
    AND eo1.id < eo2.id
WHERE eo1.import_status = 'completed'
    AND eo2.import_status = 'pending'
    AND eo2.created_at > CURRENT_TIMESTAMP - INTERVAL '1 hour';
```

### 5.3 Inventory Synchronization

```sql
-- Optimized stock availability check
CREATE INDEX CONCURRENTLY idx_stock_quant_product_warehouse
    ON stock_quant(product_id, warehouse_id)
    WHERE quantity > 0;

-- Fast stock aggregation for sync
SELECT 
    sq.product_id,
    sq.warehouse_id,
    SUM(sq.quantity - sq.reserved_quantity) as available_quantity
FROM stock_quant sq
WHERE sq.product_id IN (1, 2, 3, 4, 5)
    AND sq.quantity > 0
GROUP BY sq.product_id, sq.warehouse_id;

-- Channel stock buffer calculation
SELECT 
    epm.product_id,
    epm.channel_id,
    COALESCE(esb.available_quantity, 0) as available_qty,
    COALESCE(esb.buffer_percent, 10) as buffer_pct,
    FLOOR(
        COALESCE(esb.available_quantity, 0) * 
        (1 - COALESCE(esb.buffer_percent, 10) / 100.0)
    ) as publish_quantity
FROM ecommerce_product_mapping epm
LEFT JOIN ecommerce_stock_buffer esb ON 
    epm.product_id = esb.product_id 
    AND epm.channel_id = esb.channel_id
WHERE epm.is_published = TRUE
    AND epm.sync_stock = TRUE
    AND epm.channel_id = 1
ORDER BY epm.product_id;
```

### 5.4 Analytics and Reporting

```sql
-- Materialized view for dashboard metrics
CREATE MATERIALIZED VIEW IF NOT EXISTS mv_ecommerce_metrics_daily AS
SELECT 
    DATE_TRUNC('day', eo.order_date) as day,
    eo.channel_id,
    ec.name as channel_name,
    COUNT(*) as order_count,
    COUNT(*) FILTER (WHERE eo.import_status = 'completed') as successful_orders,
    COUNT(*) FILTER (WHERE eo.import_status = 'failed') as failed_orders,
    SUM(eo.total_amount) as total_revenue,
    SUM(eo.total_amount) FILTER (WHERE eo.import_status = 'completed') as successful_revenue,
    AVG(eo.total_amount) as avg_order_value,
    COUNT(DISTINCT eo.customer_phone) as unique_customers
FROM ecommerce_order eo
JOIN ecommerce_channel ec ON eo.channel_id = ec.id
WHERE eo.order_date >= CURRENT_DATE - INTERVAL '90 days'
GROUP BY DATE_TRUNC('day', eo.order_date), eo.channel_id, ec.name
WITH DATA;

CREATE UNIQUE INDEX idx_mv_ecommerce_metrics_daily 
    ON mv_ecommerce_metrics_daily(day, channel_id);

-- Create index for common query patterns
CREATE INDEX idx_mv_ecommerce_metrics_channel 
    ON mv_ecommerce_metrics_daily(channel_id, day DESC);

-- Refresh concurrently (no locks)
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_ecommerce_metrics_daily;

-- Query the materialized view (fast!)
SELECT 
    day,
    channel_name,
    order_count,
    total_revenue,
    avg_order_value
FROM mv_ecommerce_metrics_daily
WHERE day >= CURRENT_DATE - INTERVAL '7 days'
ORDER BY day DESC, total_revenue DESC;
```

---

## 6. Slow Query Resolution

### 6.1 Query Analysis Workflow

```sql
-- Step 1: Identify slow queries from pg_stat_statements
SELECT 
    queryid,
    LEFT(query, 100) as query_preview,
    calls,
    mean_exec_time,
    max_exec_time,
    stddev_exec_time,
    rows
FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 10;

-- Step 2: Analyze specific slow query
EXPLAIN (ANALYZE, BUFFERS, COSTS, VERBOSE, FORMAT JSON)
-- Paste the slow query here
;

-- Step 3: Check table statistics
SELECT 
    relname,
    n_live_tup,
    n_dead_tup,
    last_vacuum,
    last_analyze,
    last_autoanalyze
FROM pg_stat_user_tables
WHERE relname = 'ecommerce_order';

-- Step 4: Check index usage
SELECT 
    indexrelname,
    idx_scan,
    idx_tup_read,
    idx_tup_fetch
FROM pg_stat_user_indexes
WHERE schemaname = 'public'
ORDER BY idx_scan DESC;
```

### 6.2 Common Slow Query Fixes

```sql
-- Issue: Missing index on foreign key
-- Fix: Add index
CREATE INDEX CONCURRENTLY idx_ecommerce_order_channel 
    ON ecommerce_order(channel_id);

-- Issue: Outdated statistics
-- Fix: Run ANALYZE
ANALYZE ecommerce_order;

-- Issue: Table bloat
-- Fix: Vacuum and reindex
VACUUM ANALYZE ecommerce_order;
REINDEX INDEX CONCURRENTLY idx_ecommerce_order_channel;

-- Issue: Sequential scan on large table
-- Diagnosis:
EXPLAIN ANALYZE SELECT * FROM ecommerce_order WHERE customer_phone = '01712345678';
-- If showing "Seq Scan", add index:
CREATE INDEX CONCURRENTLY idx_ecommerce_order_phone 
    ON ecommerce_order(customer_phone);
```

---

## 7. Partitioning Strategies

### 7.1 Time-Based Partitioning

```sql
-- Create partitioned table for orders
CREATE TABLE ecommerce_order_partitioned (
    id BIGSERIAL,
    channel_id INTEGER NOT NULL,
    external_order_id VARCHAR(100) NOT NULL,
    customer_phone VARCHAR(20) NOT NULL,
    total_amount DECIMAL(15,2) NOT NULL,
    order_date TIMESTAMP WITH TIME ZONE NOT NULL,
    import_status VARCHAR(20) DEFAULT 'pending',
    PRIMARY KEY (id, order_date)
) PARTITION BY RANGE (order_date);

-- Create monthly partitions
CREATE TABLE ecommerce_order_y2026m01 PARTITION OF ecommerce_order_partitioned
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');

CREATE TABLE ecommerce_order_y2026m02 PARTITION OF ecommerce_order_partitioned
    FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');

-- Create index on each partition
CREATE INDEX idx_ecommerce_order_2026m01_channel 
    ON ecommerce_order_y2026m01(channel_id);

-- Query planner automatically uses partition pruning
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM ecommerce_order_partitioned
WHERE order_date >= '2026-02-01' AND order_date < '2026-03-01';
-- Should show: "Partitions: ecommerce_order_y2026m02"
```

### 7.2 List Partitioning

```sql
-- Partition by channel for sync logs
CREATE TABLE ecommerce_sync_log_partitioned (
    id BIGSERIAL,
    log_time TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    channel_id INTEGER NOT NULL,
    sync_type VARCHAR(50),
    status VARCHAR(20),
    PRIMARY KEY (id, channel_id)
) PARTITION BY LIST (channel_id);

-- Create partitions for each channel
CREATE TABLE ecommerce_sync_log_ch1 PARTITION OF ecommerce_sync_log_partitioned
    FOR VALUES IN (1);

CREATE TABLE ecommerce_sync_log_ch2 PARTITION OF ecommerce_sync_log_partitioned
    FOR VALUES IN (2);

CREATE TABLE ecommerce_sync_log_other PARTITION OF ecommerce_sync_log_partitioned
    DEFAULT;
```

---

## 8. Caching Strategies

### 8.1 PostgreSQL Buffer Cache

```sql
-- Check buffer cache hit ratio
SELECT 
    'cache hit ratio' as metric,
    ROUND(
        (sum(heap_blks_hit) - sum(heap_blks_read))::numeric / 
        sum(heap_blks_hit) * 100, 
        2
    ) as percentage
FROM pg_statio_user_tables;

-- Check which tables are in cache
SELECT 
    relname,
    heap_blks_read,
    heap_blks_hit,
    ROUND(heap_blks_hit::numeric / (heap_blks_hit + heap_blks_read) * 100, 2) as cache_hit_pct
FROM pg_statio_user_tables
WHERE heap_blks_hit + heap_blks_read > 0
ORDER BY heap_blks_hit DESC
LIMIT 20;

-- Preload frequently accessed tables into cache
SELECT pg_prewarm('ecommerce_channel');
SELECT pg_prewarm('ecommerce_product_mapping');
SELECT pg_prewarm('ecommerce_order');
```

### 8.2 Application-Level Caching

```python
# Example: Redis caching for frequently accessed data
# cache_decorator.py

import redis
import json
from functools import wraps
from datetime import timedelta

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def cache_query(timeout=300):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Create cache key
            cache_key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            
            # Try to get from cache
            cached = redis_client.get(cache_key)
            if cached:
                return json.loads(cached)
            
            # Execute query
            result = func(*args, **kwargs)
            
            # Cache result
            redis_client.setex(
                cache_key, 
                timedelta(seconds=timeout),
                json.dumps(result, default=str)
            )
            
            return result
        return wrapper
    return decorator

# Usage example
@cache_query(timeout=60)  # Cache for 60 seconds
def get_product_stock(product_id):
    # Database query
    cursor.execute("""
        SELECT qty_available 
        FROM product_template 
        WHERE id = %s
    """, (product_id,))
    return cursor.fetchone()[0]
```

---

## 9. Best Practices

### 9.1 Query Writing Guidelines

1. **Always use EXPLAIN ANALYZE** for new complex queries
2. **Avoid SELECT *** - specify only needed columns
3. **Use appropriate indexes** - B-tree for ranges, GIN for arrays/JSON
4. **Write SARGable queries** - avoid functions on indexed columns
5. **Use LIMIT** for large result sets
6. **Prefer JOINs over subqueries** when possible
7. **Use prepared statements** for repeated queries
8. **Batch operations** instead of individual inserts/updates

### 9.2 Index Guidelines

1. **Index foreign keys** - always index columns used in JOINs
2. **Index WHERE clauses** - columns frequently used in filters
3. **Index ORDER BY columns** - for sorting optimization
4. **Consider partial indexes** - for filtered queries
5. **Use covering indexes** - INCLUDE columns to avoid heap access
6. **Monitor index usage** - remove unused indexes
7. **Build CONCURRENTLY** - avoid locks during index creation

---

## 10. Query Templates

### 10.1 Product Search Template

```sql
-- Standard product search query template
-- Parameters: $1 = search_term, $2 = category_id, $3 = limit, $4 = offset

SELECT 
    pt.id,
    pt.name,
    pt.default_code as sku,
    pt.list_price,
    pt.qty_available as stock_quantity,
    pt.website_url as product_url,
    json_agg(DISTINCT jsonb_build_object(
        'id', pc.id,
        'name', pc.name
    )) as categories
FROM product_template pt
LEFT JOIN product_category pc ON pt.categ_id = pc.id
WHERE pt.website_published = TRUE
    AND pt.sale_ok = TRUE
    AND (
        $1 IS NULL 
        OR pt.name ILIKE '%' || $1 || '%'
        OR pt.default_code ILIKE '%' || $1 || '%'
    )
    AND ($2 IS NULL OR pt.categ_id = $2)
GROUP BY pt.id
ORDER BY pt.website_sequence NULLS LAST, pt.name
LIMIT $3 OFFSET $4;
```

### 10.2 Order Summary Template

```sql
-- Daily order summary for dashboard
-- Parameters: $1 = start_date, $2 = end_date

SELECT 
    DATE_TRUNC('day', order_date) as date,
    channel_id,
    COUNT(*) as order_count,
    SUM(total_amount) as revenue,
    AVG(total_amount) as avg_order_value,
    COUNT(DISTINCT customer_phone) as unique_customers,
    SUM(CASE WHEN import_status = 'completed' THEN 1 ELSE 0 END) as successful_orders,
    SUM(CASE WHEN import_status = 'failed' THEN 1 ELSE 0 END) as failed_orders
FROM ecommerce_order
WHERE order_date >= $1 
    AND order_date < $2
GROUP BY DATE_TRUNC('day', order_date), channel_id
ORDER BY date DESC, revenue DESC;
```

---

**Document End**
