# Database Performance Optimization Strategy

**Document ID:** SD-025  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Performance Goals

| Metric | Target | Measurement |
|--------|--------|-------------|
| Query Response Time (p95) | < 100ms | pg_stat_statements |
| Query Response Time (p99) | < 500ms | pg_stat_statements |
| Connection Pool Wait | < 10ms | PgBouncer stats |
| Cache Hit Ratio | > 99% | pg_statio_user_tables |
| Index Usage Ratio | > 95% | pg_stat_user_indexes |

## 2. Query Optimization

### 2.1 Slow Query Analysis

```sql
-- Find slow queries
SELECT 
    query,
    calls,
    total_exec_time,
    mean_exec_time,
    rows,
    100.0 * shared_blks_hit / nullif(shared_blks_hit + shared_blks_read, 0) AS hit_percent
FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 20;
```

### 2.2 Query Plan Analysis

```sql
-- Analyze query execution plan
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT o.*, c.email
FROM sales.orders o
JOIN customers.customers c ON o.customer_id = c.id
WHERE o.status = 'pending'
ORDER BY o.created_at DESC
LIMIT 100;
```

## 3. Connection Pooling

### 3.1 PgBouncer Configuration

```ini
; pgbouncer.ini
[databases]
smart_distribution = host=localhost port=5432 dbname=smart_distribution

[pgbouncer]
listen_port = 6432
listen_addr = 0.0.0.0
auth_type = md5
auth_file = /etc/pgbouncer/userlist.txt

; Pool settings
pool_mode = transaction
max_client_conn = 10000
default_pool_size = 20
min_pool_size = 5
reserve_pool_size = 5
reserve_pool_timeout = 3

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

## 4. Caching Strategy

### 4.1 Application-Level Caching

| Data Type | Cache TTL | Invalidation |
|-----------|-----------|--------------|
| Product Details | 5 minutes | On product update |
| Product List | 1 minute | On stock change |
| Category Tree | 10 minutes | On category change |
| Customer Profile | 15 minutes | On profile update |
| Order Status | 30 seconds | Real-time via webhook |
| Cart | Session | On cart update |

### 4.2 Redis Configuration

```conf
# redis.conf
maxmemory 2gb
maxmemory-policy allkeys-lru

# Persistence
save 900 1
save 300 10
save 60 10000

# Performance
tcp-keepalive 60
timeout 0
tcp-backlog 511
```

## 5. Table Partitioning

### 5.1 Partition Strategy

| Table | Partition Type | Partition Key | Retention |
|-------|---------------|---------------|-----------|
| orders | Range | created_at | 2 years |
| order_lines | Range | created_at | 2 years |
| stock_moves | Range | created_at | 1 year |
| payments | Range | created_at | 2 years |
| audit_logs | Range | created_at | 90 days |

### 5.2 Partition Maintenance

```sql
-- Create new partition for next month
CREATE TABLE sales.orders_y2026m02 
    PARTITION OF sales.orders
    FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');

-- Detach old partition for archiving
ALTER TABLE sales.orders DETACH PARTITION sales.orders_y2024m01;

-- Archive and drop old data
-- (Implement based on archival strategy)
```

## 6. Monitoring and Alerting

### 6.1 Key Metrics

```sql
-- Connection count
SELECT count(*) FROM pg_stat_activity;

-- Lock waits
SELECT * FROM pg_locks WHERE NOT granted;

-- Replication lag
SELECT 
    client_addr,
    state,
    sent_lsn,
    write_lsn,
    flush_lsn,
    replay_lsn,
    pg_size_pretty(pg_wal_lsn_diff(sent_lsn, replay_lsn)) as replication_lag
FROM pg_stat_replication;

-- Table bloat
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables
WHERE schemaname NOT IN ('pg_catalog', 'information_schema')
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

### 6.2 Alert Thresholds

| Metric | Warning | Critical |
|--------|---------|----------|
| Connection Usage | > 70% | > 90% |
| Replication Lag | > 1s | > 10s |
| Query Time (p95) | > 100ms | > 500ms |
| Disk Usage | > 80% | > 90% |
| Cache Hit Ratio | < 98% | < 95% |

## 7. Appendix

### 7.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Database Performance Optimization Strategy*
