# Database Performance Tuning Guide

**Document ID:** DB-006  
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
2. [Performance Baseline](#2-performance-baseline)
3. [Memory Configuration](#3-memory-configuration)
4. [Storage Optimization](#4-storage-optimization)
5. [Connection Tuning](#5-connection-tuning)
6. [Autovacuum Tuning](#6-autovacuum-tuning)
7. [WAL Configuration](#7-wal-configuration)
8. [Query Planner Tuning](#8-query-planner-tuning)
9. [E-Commerce Specific Tuning](#9-e-commerce-specific-tuning)
10. [Monitoring & Alerting](#10-monitoring--alerting)
11. [Troubleshooting](#11-troubleshooting)

---

## 1. Executive Summary

### 1.1 Purpose
This document provides comprehensive performance tuning guidelines for the Smart Distribution E-Commerce PostgreSQL database to ensure optimal performance under varying loads.

### 1.2 Performance Targets

| Metric | Target | Critical Threshold |
|--------|--------|-------------------|
| Query Response Time (p95) | < 100ms | > 500ms |
| Transaction Throughput | > 1000 TPS | < 500 TPS |
| Connection Pool Utilization | < 80% | > 95% |
| Cache Hit Ratio | > 99% | < 95% |
| Vacuum Lag | < 1 hour | > 4 hours |
| Replication Lag | < 1 second | > 10 seconds |

### 1.3 Hardware Specifications

| Environment | CPU | RAM | Storage | Network |
|-------------|-----|-----|---------|---------|
| Production | 16 vCPU | 64 GB | NVMe SSD RAID 10 | 10 Gbps |
| Staging | 8 vCPU | 32 GB | SSD | 1 Gbps |
| Development | 4 vCPU | 16 GB | SSD | 1 Gbps |

---

## 2. Performance Baseline

### 2.1 Baseline Metrics Collection

```sql
-- Create performance monitoring schema
CREATE SCHEMA IF NOT EXISTS monitoring;

-- Table for storing baseline metrics
CREATE TABLE monitoring.performance_baseline (
    id SERIAL PRIMARY KEY,
    metric_name VARCHAR(100) NOT NULL,
    metric_value NUMERIC,
    metric_unit VARCHAR(20),
    collected_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    environment VARCHAR(50)
);

-- Collect baseline metrics
INSERT INTO monitoring.performance_baseline (metric_name, metric_value, metric_unit, environment)
SELECT 
    'database_size_mb',
    pg_database_size(current_database()) / 1024.0 / 1024.0,
    'MB',
    'production'
UNION ALL
SELECT 
    'table_count',
    COUNT(*),
    'count',
    'production'
FROM information_schema.tables 
WHERE table_schema = 'public'
UNION ALL
SELECT 
    'index_count',
    COUNT(*),
    'count',
    'production'
FROM pg_indexes 
WHERE schemaname = 'public'
UNION ALL
SELECT 
    'connection_count',
    COUNT(*),
    'count',
    'production'
FROM pg_stat_activity;
```

### 2.2 Key Performance Queries

```sql
-- Top tables by size
SELECT 
    schemaname,
    relname as table_name,
    pg_size_pretty(pg_total_relation_size(relid)) as total_size,
    pg_size_pretty(pg_relation_size(relid)) as table_size,
    pg_size_pretty(pg_indexes_size(relid)) as index_size,
    n_live_tup as row_count
FROM pg_stat_user_tables
ORDER BY pg_total_relation_size(relid) DESC
LIMIT 20;

-- Index usage statistics
SELECT 
    schemaname,
    relname as table_name,
    indexrelname as index_name,
    idx_scan as index_scans,
    idx_tup_read as tuples_read,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC
LIMIT 20;

-- Slow queries (requires pg_stat_statements)
SELECT 
    query,
    calls,
    round(total_exec_time::numeric, 2) as total_time,
    round(mean_exec_time::numeric, 2) as avg_time,
    rows
FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 20;
```

---

## 3. Memory Configuration

### 3.1 Memory Distribution Formula

```
Total RAM: 64 GB

┌─────────────────────────────────────────────────────────────────┐
│                     MEMORY ALLOCATION                            │
├─────────────────────────────────────────────────────────────────┤
│ shared_buffers:           16 GB (25% of RAM)                    │
│ effective_cache_size:     48 GB (75% of RAM)                    │
│ work_mem:                128 MB (per connection)                │
│ maintenance_work_mem:     2 GB (for maintenance ops)            │
│ autovacuum_work_mem:      1 GB (for vacuum)                     │
│ wal_buffers:             64 MB                                  │
│ temp_buffers:            16 MB                                  │
│                                                                 │
│ OS + Other:              ~14 GB (remaining)                     │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 postgresql.conf Memory Settings

```ini
# Memory Configuration for 64GB RAM Server
# File: /etc/postgresql/15/main/postgresql.conf

#------------------------------------------------------------------------------
# SHARED MEMORY
#------------------------------------------------------------------------------
shared_buffers = 16GB                  # 25% of RAM for shared buffers
# Effective cache size informs query planner about OS cache
# Set to 75% of total RAM (including OS file cache)
effective_cache_size = 48GB

#------------------------------------------------------------------------------
# PER-CONNECTION MEMORY
#------------------------------------------------------------------------------
# work_mem is per operation (sort, hash, etc.), not per connection
# Conservative setting for mixed workload
work_mem = 128MB

# For complex queries, can be increased per session:
# SET work_mem = '256MB';

# Maintenance operations (VACUUM, CREATE INDEX, etc.)
maintenance_work_mem = 2GB

# Autovacuum-specific work memory
autovacuum_work_mem = 1GB

#------------------------------------------------------------------------------
# WRITE-AHEAD LOG BUFFERS
#------------------------------------------------------------------------------
# WAL buffer size - auto-tuned but can be specified
wal_buffers = 64MB                     # Default is -1 (auto)

#------------------------------------------------------------------------------
# TEMPORARY BUFFERS
#------------------------------------------------------------------------------
temp_buffers = 16MB                    # Per-session temp table cache

#------------------------------------------------------------------------------
# HUGE PAGES (Linux only, for large shared_buffers)
#------------------------------------------------------------------------------
huge_pages = try                       # Try to use huge pages
```

### 3.3 Memory Monitoring

```sql
-- Check shared buffers usage
SELECT 
    'shared_buffers' as name,
    pg_size_pretty(setting::bigint * 8192) as value,
    'Configured' as status
FROM pg_settings 
WHERE name = 'shared_buffers'
UNION ALL
SELECT 
    'effective_cache_size',
    pg_size_pretty(setting::bigint * 8192),
    'Configured'
FROM pg_settings 
WHERE name = 'effective_cache_size';

-- Check current work_mem usage per connection
SELECT 
    pid,
    usename,
    application_name,
    client_addr,
    pg_size_pretty(pg_backend_memory_contexts.total_bytes) as memory_used
FROM pg_stat_activity
LEFT JOIN pg_backend_memory_contexts ON pg_stat_activity.pid = pg_backend_memory_contexts.pid
WHERE pid IS NOT NULL
ORDER BY pg_backend_memory_contexts.total_bytes DESC NULLS LAST
LIMIT 20;
```

---

## 4. Storage Optimization

### 4.1 Tablespace Configuration

```sql
-- Create optimized tablespaces for different data types
-- Fast SSD for high-traffic tables
CREATE TABLESPACE ecommerce_hot_data
    OWNER odoo
    LOCATION '/var/lib/postgresql/tablespaces/hot';

-- Standard storage for regular tables
CREATE TABLESPACE ecommerce_standard
    OWNER odoo
    LOCATION '/var/lib/postgresql/tablespaces/standard';

-- Archive storage for historical data
CREATE TABLESPACE ecommerce_archive
    OWNER odoo
    LOCATION '/var/lib/postgresql/tablespaces/archive';

-- Apply tablespaces to tables
ALTER TABLE ecommerce_order SET TABLESPACE ecommerce_hot_data;
ALTER TABLE ecommerce_order_line SET TABLESPACE ecommerce_hot_data;
ALTER TABLE ecommerce_sync_log SET TABLESPACE ecommerce_archive;
```

### 4.2 Storage Parameters

```ini
# Storage-related settings
# File: /etc/postgresql/15/main/postgresql.conf

# Random page cost - adjust based on storage type
# Lower for SSD (1.1), higher for HDD (4.0)
random_page_cost = 1.1                 # For NVMe SSD

# Sequential page cost
seq_page_cost = 1.0

# Effective I/O concurrency - number of concurrent disk I/O operations
# Higher for SSD
effective_io_concurrency = 200         # For NVMe SSD

# Default fill factor - leave space for updates
# Lower fill factor reduces page splits but uses more space
default_fill_factor = 90               # 90% full, 10% reserved for updates
```

### 4.3 Index Optimization

```sql
-- Create covering indexes for common queries
-- Index for order lookups by customer phone
CREATE INDEX CONCURRENTLY idx_ecommerce_order_customer_phone 
    ON ecommerce_order(customer_phone) 
    INCLUDE (id, order_date, total_amount, import_status)
    WHERE import_status = 'pending';

-- Index for sync log queries
CREATE INDEX CONCURRENTLY idx_ecommerce_sync_log_channel_time 
    ON ecommerce_sync_log(channel_id, log_time DESC)
    INCLUDE (sync_type, status)
    WHERE status = 'failed';

-- Partial index for active product mappings
CREATE INDEX CONCURRENTLY idx_ecommerce_product_mapping_active
    ON ecommerce_product_mapping(channel_id, product_id)
    WHERE is_published = TRUE AND sync_stock = TRUE;

-- Composite index for order processing
CREATE INDEX CONCURRENTLY idx_ecommerce_order_processing
    ON ecommerce_order(channel_id, import_status, processing_status)
    WHERE import_status IN ('pending', 'failed');
```

---

## 5. Connection Tuning

### 5.1 Connection Pool Configuration

```ini
# Connection settings
# File: /etc/postgresql/15/main/postgresql.conf

max_connections = 200                  # Total allowed connections
superuser_reserved_connections = 3     # Reserved for superuser

# Connection pooling via PgBouncer
# max_connections should be: PgBouncer max_db_connections + buffer

# TCP keepalive settings
tcp_keepalives_idle = 60               # Start sending keepalives after 60s
tcp_keepalives_interval = 10           # Interval between keepalives
tcp_keepalives_count = 6               # Number of keepalives before close
```

### 5.2 Connection Monitoring

```sql
-- Monitor connection usage
SELECT 
    datname,
    usename,
    application_name,
    state,
    COUNT(*)
FROM pg_stat_activity
GROUP BY datname, usename, application_name, state
ORDER BY COUNT(*) DESC;

-- Find idle connections
SELECT 
    pid,
    usename,
    application_name,
    client_addr,
    state,
    state_change,
    NOW() - state_change as idle_time
FROM pg_stat_activity
WHERE state = 'idle'
AND NOW() - state_change > INTERVAL '1 hour'
ORDER BY state_change;

-- Terminate long-idle connections
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE state = 'idle'
AND NOW() - state_change > INTERVAL '2 hours'
AND usename NOT IN ('postgres', 'replicator');
```

---

## 6. Autovacuum Tuning

### 6.1 Autovacuum Configuration

```ini
# Autovacuum settings
# File: /etc/postgresql/15/main/postgresql.conf

autovacuum = on

# Global autovacuum settings
autovacuum_max_workers = 4             # Number of parallel vacuum workers
autovacuum_naptime = 1min              # Check for vacuum needs every minute

# Thresholds for triggering vacuum
autovacuum_vacuum_threshold = 50       # Minimum dead tuples before vacuum
autovacuum_vacuum_scale_factor = 0.1   # 10% of table size
autovacuum_analyze_threshold = 50      # Minimum changes before analyze
autovacuum_analyze_scale_factor = 0.05 # 5% of table size

# Cost-based vacuum settings
autovacuum_vacuum_cost_delay = 2ms     # Pause between vacuum operations
autovacuum_vacuum_cost_limit = -1      # -1 = use vacuum_cost_limit (200)

# Vacuum cost limits
vacuum_cost_page_hit = 1               # Cost of vacuuming a page in cache
vacuum_cost_page_miss = 10             # Cost of vacuuming a page not in cache
vacuum_cost_page_dirty = 20            # Cost of dirtying a page
vacuum_cost_limit = 2000               # Cost limit per maintenance period
vacuum_cost_delay = 2ms                # Delay when cost limit reached

# Freeze settings
autovacuum_freeze_min_age = 50000000
autovacuum_freeze_table_age = 150000000
autovacuum_multixact_freeze_min_age = 5000000
autovacuum_multixact_freeze_table_age = 150000000
```

### 6.2 Table-Specific Autovacuum

```sql
-- High-traffic e-commerce tables need aggressive vacuuming

-- E-commerce orders - vacuum frequently due to high insert/update
ALTER TABLE ecommerce_order SET (
    autovacuum_vacuum_scale_factor = 0.05,  -- 5% of table
    autovacuum_vacuum_insert_scale_factor = 0.05,
    autovacuum_analyze_scale_factor = 0.02, -- 2% for analyze
    autovacuum_vacuum_cost_limit = 2000,
    autovacuum_vacuum_cost_delay = '2ms'
);

-- Sync log - very high insert rate
ALTER TABLE ecommerce_sync_log SET (
    autovacuum_vacuum_scale_factor = 0.02,  -- 2% of table
    autovacuum_vacuum_insert_scale_factor = 0.02,
    fillfactor = 80                           -- More space for HOT updates
);

-- Product mapping - moderate updates
ALTER TABLE ecommerce_product_mapping SET (
    autovacuum_vacuum_scale_factor = 0.1,
    autovacuum_analyze_scale_factor = 0.05
);
```

### 6.3 Vacuum Monitoring

```sql
-- Check vacuum statistics
SELECT 
    schemaname,
    relname,
    n_live_tup,
    n_dead_tup,
    ROUND(n_dead_tup::numeric / NULLIF(n_live_tup, 0) * 100, 2) as dead_tuple_ratio,
    last_vacuum,
    last_autovacuum,
    last_analyze,
    last_autoanalyze,
    vacuum_count,
    autovacuum_count
FROM pg_stat_user_tables
WHERE n_dead_tup > 1000
ORDER BY n_dead_tup DESC
LIMIT 20;

-- Tables needing vacuum
SELECT 
    relid::regclass as table_name,
    age(relfrozenxid) as xid_age,
    pg_size_pretty(pg_total_relation_size(relid)) as size
FROM pg_class
WHERE relkind = 'r'
AND age(relfrozenxid) > 100000000
ORDER BY age(relfrozenxid) DESC
LIMIT 20;

-- Manual vacuum for critical tables
VACUUM ANALYZE ecommerce_order;
VACUUM ANALYZE ecommerce_sync_log;
VACUUM ANALYZE ecommerce_product_mapping;
```

---

## 7. WAL Configuration

### 7.1 WAL Settings

```ini
# Write-Ahead Log configuration
# File: /etc/postgresql/15/main/postgresql.conf

wal_level = replica                    # Enable replication
wal_log_hints = on                     # Required for pg_rewind

# WAL file management
max_wal_size = 8GB                     # Max WAL before forcing checkpoint
min_wal_size = 2GB                     # Min WAL to maintain
wal_keep_size = 2GB                    # WAL retention for standby

# Checkpoint settings
checkpoint_timeout = 15min             # Force checkpoint every 15 minutes
checkpoint_completion_target = 0.9     # Spread checkpoint over 90% of interval
checkpoint_flush_after = 256kB         # Force OS flush after this much

# WAL archiving
archive_mode = on
archive_command = 'test ! -f /backup/postgresql/wal/%f && cp %p /backup/postgresql/wal/%f'
archive_timeout = 300                  # Force archive every 5 minutes

# WAL sender settings for replication
max_wal_senders = 10                   # Max concurrent replication connections
wal_sender_timeout = 60s
max_replication_slots = 5

# WAL writer settings
wal_writer_delay = 200ms               # WAL writer flush interval
wal_writer_flush_after = 1MB           # Flush after this much WAL

# Synchronous commit (balance durability vs performance)
# 'off' = fastest, risk of losing last transactions
# 'local' = wait for local WAL flush
# 'remote_write' = wait for standby to receive
# 'on' = wait for standby to flush (default)
# 'remote_apply' = wait for standby to apply
synchronous_commit = on

# Commit delay for batch operations
commit_delay = 0                       # No delay (default)
commit_siblings = 5                    # Minimum concurrent transactions
```

### 7.2 WAL Monitoring

```sql
-- WAL generation rate
SELECT 
    pg_wal_lsn_diff(pg_current_wal_lsn(), '0/00000000') / 1024 / 1024 / 1024 as total_wal_gb,
    pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), '0/00000000')) as total_wal;

-- Checkpoint statistics
SELECT 
    checkpoints_timed,
    checkpoints_req,
    checkpoint_write_time,
    checkpoint_sync_time,
    buffers_checkpoint,
    buffers_clean,
    buffers_backend
FROM pg_stat_bgwriter;

-- WAL files count
SELECT COUNT(*) as wal_file_count
FROM pg_ls_waldir()
WHERE name ~ '^[0-9A-F]{24}$';
```

---

## 8. Query Planner Tuning

### 8.1 Planner Configuration

```ini
# Query planner settings
# File: /etc/postgresql/15/main/postgresql.conf

# Statistics target for ANALYZE
default_statistics_target = 100        # Increase for better query plans

# Constraint exclusion for partitioned tables
constraint_exclusion = partition       # Enable for partitioned tables

# Cursor tuple fraction
cursor_tuple_fraction = 0.1            # Assume cursor fetches 10% of rows

# Planner cost constants (adjusted for SSD)
seq_page_cost = 1.0
random_page_cost = 1.1                 # Low for SSD

effective_cache_size = 48GB            # Should match OS cache

# Parallel query settings
max_parallel_workers_per_gather = 4    # Max parallel workers per query
max_parallel_workers = 8               # Max total parallel workers
max_parallel_maintenance_workers = 4   # For CREATE INDEX, VACUUM
parallel_tuple_cost = 0.1
parallel_setup_cost = 1000
min_parallel_table_scan_size = 8MB
min_parallel_index_scan_size = 512kB

# Join collapse limits
from_collapse_limit = 8
join_collapse_limit = 8
```

### 8.2 Statistics Collection

```sql
-- Enable pg_stat_statements for query analysis
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- Analyze all tables with increased statistics
ANALYZE VERBOSE;

-- Analyze specific high-traffic tables with higher target
ALTER TABLE ecommerce_order ALTER COLUMN customer_phone SET STATISTICS 1000;
ALTER TABLE ecommerce_order ALTER COLUMN channel_id SET STATISTICS 1000;
ANALYZE ecommerce_order;
```

---

## 9. E-Commerce Specific Tuning

### 9.1 High-Traffic Table Optimization

```sql
-- Optimize ecommerce_order table for high insert rate
ALTER TABLE ecommerce_order SET (
    fillfactor = 80,                     -- Leave room for HOT updates
    autovacuum_vacuum_insert_scale_factor = 0.02,
    toast_tuple_target = 128             -- Compress large fields
);

-- Partition large tables for better performance
CREATE TABLE ecommerce_order_2026_01 PARTITION OF ecommerce_order
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01')
    WITH (fillfactor = 80);

-- Optimize sync log for append-only workload
ALTER TABLE ecommerce_sync_log SET (
    fillfactor = 100,                    -- Append-only, no updates
    autovacuum_vacuum_insert_scale_factor = 0.01
);
```

### 9.2 Query Optimization

```sql
-- Create materialized view for dashboard queries
CREATE MATERIALIZED VIEW mv_ecommerce_daily_stats AS
SELECT 
    DATE_TRUNC('day', order_date) as day,
    channel_id,
    COUNT(*) as order_count,
    SUM(total_amount) as total_revenue,
    AVG(total_amount) as avg_order_value
FROM ecommerce_order
WHERE order_date >= CURRENT_DATE - INTERVAL '90 days'
GROUP BY DATE_TRUNC('day', order_date), channel_id;

CREATE UNIQUE INDEX idx_mv_ecommerce_daily_stats 
    ON mv_ecommerce_daily_stats(day, channel_id);

-- Refresh schedule
SELECT cron.schedule('refresh-daily-stats', '0 1 * * *', 
    'REFRESH MATERIALIZED VIEW CONCURRENTLY mv_ecommerce_daily_stats');
```

---

## 10. Monitoring & Alerting

### 10.1 Key Metrics to Monitor

```sql
-- Performance metrics collection
CREATE OR REPLACE FUNCTION monitoring.collect_metrics()
RETURNS void AS $$
BEGIN
    -- Cache hit ratio
    INSERT INTO monitoring.performance_baseline (metric_name, metric_value)
    SELECT 'cache_hit_ratio', 
        ROUND(blks_hit::numeric / (blks_hit + blks_read) * 100, 2)
    FROM pg_stat_database
    WHERE datname = current_database();
    
    -- Connection utilization
    INSERT INTO monitoring.performance_baseline (metric_name, metric_value)
    SELECT 'active_connections', COUNT(*)
    FROM pg_stat_activity;
    
    -- Transaction rate
    INSERT INTO monitoring.performance_baseline (metric_name, metric_value)
    SELECT 'transactions_per_sec', 
        (xact_commit + xact_rollback) / 60.0
    FROM pg_stat_database
    WHERE datname = current_database();
END;
$$ LANGUAGE plpgsql;
```

### 10.2 Alerting Thresholds

| Metric | Warning | Critical | Query |
|--------|---------|----------|-------|
| Cache Hit Ratio | < 98% | < 95% | `SELECT blks_hit/(blks_hit+blks_read)` |
| Connection Usage | > 80% | > 95% | `SELECT count(*)/max_connections` |
| Replication Lag | > 5s | > 30s | `SELECT replay_lag` |
| Dead Tuples | > 10% | > 20% | `SELECT n_dead_tup/n_live_tup` |
| Long Queries | > 30s | > 5min | `SELECT now()-query_start` |
| Lock Waits | > 10 | > 50 | `SELECT count(*) FROM pg_locks` |

---

## 11. Troubleshooting

### 11.1 Performance Diagnostics

```sql
-- Identify blocking queries
SELECT 
    blocked_locks.pid AS blocked_pid,
    blocked_activity.usename AS blocked_user,
    blocking_locks.pid AS blocking_pid,
    blocking_activity.usename AS blocking_user,
    blocked_activity.query AS blocked_statement,
    blocking_activity.query AS blocking_statement
FROM pg_catalog.pg_locks blocked_locks
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
JOIN pg_catalog.pg_locks blocking_locks ON blocking_locks.locktype = blocked_locks.locktype
    AND blocking_locks.relation = blocked_locks.relation
    AND blocking_locks.pid != blocked_locks.pid
JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
WHERE NOT blocked_locks.granted;

-- Check for missing indexes
SELECT 
    schemaname,
    relname,
    seq_scan,
    seq_tup_read,
    idx_scan,
    n_live_tup,
    CASE WHEN seq_scan > 0 THEN seq_tup_read / seq_scan ELSE 0 END as avg_tup_per_scan
FROM pg_stat_user_tables
WHERE seq_scan > 0
ORDER BY seq_tup_read DESC
LIMIT 20;
```

### 11.2 Quick Fixes

| Issue | Quick Fix |
|-------|-----------|
| High connection count | Restart PgBouncer, kill idle connections |
| Low cache hit ratio | Increase shared_buffers, add indexes |
| Slow vacuum | Increase autovacuum_work_mem, decrease scale factor |
| Table bloat | Run VACUUM FULL (requires lock) or pg_repack |
| Slow queries | Update statistics: ANALYZE; add missing indexes |
| WAL buildup | Force checkpoint: CHECKPOINT; archive WAL files |

---

**Document End**
