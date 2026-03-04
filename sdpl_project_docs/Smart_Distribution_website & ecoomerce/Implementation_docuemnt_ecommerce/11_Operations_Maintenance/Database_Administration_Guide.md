# Database Administration Guide
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-009-DAG |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Database Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use - Restricted |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | DBA Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | DBA Lead | Complete guide | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Database Architecture](#2-database-architecture)
3. [Daily Operations](#3-daily-operations)
4. [User Management](#4-user-management)
5. [Backup and Recovery](#5-backup-and-recovery)
6. [Performance Tuning](#6-performance-tuning)
7. [Maintenance Procedures](#7-maintenance-procedures)
8. [Monitoring and Alerts](#8-monitoring-and-alerts)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. Introduction

### 1.1 Purpose

This guide provides comprehensive procedures for administering the PostgreSQL databases supporting the Smart Distribution E-Commerce Platform.

### 1.2 Database Environment

| Environment | Host | Database | Purpose |
|-------------|------|----------|---------|
| Production | sd-prod-db-01 | smart_dist | Primary production database |
| Production | sd-prod-db-02 | smart_dist | Hot standby replica |
| Staging | sd-staging-db-01 | smart_dist_staging | Staging environment |
| Development | sd-dev-db-01 | smart_dist_dev | Development environment |

### 1.3 Key Specifications

| Component | Specification |
|-----------|--------------|
| Database | PostgreSQL 15.6 |
| Connection Pooler | PgBouncer 1.21 |
| Primary Storage | 500 GB SSD |
| Max Connections | 200 |
| Shared Buffers | 4 GB |
| Effective Cache Size | 12 GB |

---

## 2. Database Architecture

### 2.1 High Availability Setup

```
                    Applications
                         |
                         v
                   +-----------+
                   |  PgBouncer |
                   |  (Pooling) |
                   +-----+-----+
                         |
            +------------+------------+
            |                         |
            v                         v
    +--------------+          +--------------+
    |   Primary    |<---------|    Replica   |
    |  (Read/Write)|  Stream  |   (Read Only)|
    |  sd-prod-db  |  Replica |  sd-prod-db  |
    |     -01      |          |     -02      |
    +--------------+          +--------------+
```

### 2.2 Connection Architecture

| Layer | Purpose | Connections |
|-------|---------|-------------|
| Application | Business logic | 50 |
| PgBouncer | Connection pooling | 20 actual |
| PostgreSQL | Database server | 200 max |

---

## 3. Daily Operations

### 3.1 Morning Health Check

```bash
#!/bin/bash
# db_health_check.sh

DB_HOST="localhost"
DB_NAME="smart_dist"
DB_USER="odoo"

echo "=== Database Health Check ==="
echo "Date: $(date)"

# Check 1: Connectivity
echo "--- Connectivity ---"
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "SELECT version();"

# Check 2: Connection count
echo "--- Connection Count ---"
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "
SELECT count(*) as connections,
       count(*) FILTER (WHERE state = 'active') as active,
       count(*) FILTER (WHERE state = 'idle') as idle
FROM pg_stat_activity;"

# Check 3: Replication lag (if replica)
echo "--- Replication Status ---"
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "
SELECT 
    client_addr,
    state,
    sent_lsn,
    write_lsn,
    flush_lsn,
    replay_lsn,
    write_lag,
    flush_lag,
    replay_lag
FROM pg_stat_replication;"

# Check 4: Database size
echo "--- Database Size ---"
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "
SELECT pg_size_pretty(pg_database_size('$DB_NAME'));"

# Check 5: Cache hit ratio
echo "--- Cache Hit Ratio ---"
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "
SELECT 
    sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) * 100 AS cache_hit_ratio
FROM pg_statio_user_tables;"

echo "=== Health Check Complete ==="
```

### 3.2 Connection Management

#### View Active Connections

```sql
-- All connections
SELECT pid, usename, application_name, client_addr, state, query_start, query
FROM pg_stat_activity
WHERE state IS NOT NULL;

-- Active queries only
SELECT pid, usename, query_start, query
FROM pg_stat_activity
WHERE state = 'active'
AND query NOT LIKE '%pg_stat_activity%'
ORDER BY query_start;

-- Idle connections
SELECT pid, usename, state_change, query
FROM pg_stat_activity
WHERE state = 'idle'
ORDER BY state_change;
```

#### Terminate Connections

```sql
-- Terminate specific connection
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE pid = [process_id];

-- Terminate idle connections
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE state = 'idle'
AND state_change < NOW() - INTERVAL '1 hour';

-- Terminate connections by user
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE usename = 'username';
```

### 3.3 Space Monitoring

```sql
-- Database size
SELECT pg_size_pretty(pg_database_size('smart_dist'));

-- Table sizes (top 20)
SELECT schemaname,
       tablename,
       pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC
LIMIT 20;

-- Index sizes
SELECT schemaname,
       tablename,
       indexname,
       pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
ORDER BY pg_relation_size(indexrelid) DESC
LIMIT 20;
```

---

## 4. User Management

### 4.1 Creating Database Users

```sql
-- Create read-only user
CREATE USER readonly WITH PASSWORD 'secure_password';
GRANT CONNECT ON DATABASE smart_dist TO readonly;
GRANT USAGE ON SCHEMA public TO readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO readonly;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO readonly;

-- Create application user
CREATE USER app_user WITH PASSWORD 'secure_password';
GRANT CONNECT ON DATABASE smart_dist TO app_user;
GRANT USAGE ON SCHEMA public TO app_user;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO app_user;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO app_user;
```

### 4.2 User Permissions

```sql
-- View user permissions
SELECT grantee, table_name, privilege_type
FROM information_schema.table_privileges
WHERE grantee = 'username';

-- Revoke permissions
REVOKE ALL PRIVILEGES ON ALL TABLES IN SCHEMA public FROM username;

-- Drop user
DROP USER IF EXISTS username;
```

### 4.3 Password Management

```sql
-- Change password
ALTER USER username WITH PASSWORD 'new_password';

-- Set password expiry
ALTER USER username VALID UNTIL '2026-12-31';

-- Require password change on next login
ALTER USER username PASSWORD EXPIRE;
```

---

## 5. Backup and Recovery

### 5.1 Backup Strategies

| Type | Frequency | Retention | Command |
|------|-----------|-----------|---------|
| Full | Daily | 30 days | pg_dump -Fc |
| Incremental | Continuous | 7 days | WAL archiving |
| Object-level | Weekly | 90 days | pg_dump -t |
| Config | Daily | 365 days | pg_dumpall -g |

### 5.2 Backup Procedures

#### Full Database Backup

```bash
#!/bin/bash
# full_backup.sh

DATE=$(date +%Y%m%d_%H%M%S)
DB_NAME="smart_dist"
BACKUP_DIR="/backup/database"
S3_BUCKET="s3://sd-backups/database"
RETENTION_DAYS=30

echo "Starting full backup: $DATE"

# Create backup
pg_dump -h localhost -U odoo -Fc -v \
    --exclude-table="*.log*" \
    --exclude-table="*.temp*" \
    -f $BACKUP_DIR/${DB_NAME}_${DATE}.dump $DB_NAME

# Compress
gzip $BACKUP_DIR/${DB_NAME}_${DATE}.dump

# Upload to S3
aws s3 cp $BACKUP_DIR/${DB_NAME}_${DATE}.dump.gz $S3_BUCKET/

# Verify
if aws s3 ls $S3_BUCKET/${DB_NAME}_${DATE}.dump.gz; then
    echo "Backup uploaded successfully"
    # Remove local copy
    rm $BACKUP_DIR/${DB_NAME}_${DATE}.dump.gz
else
    echo "Backup upload failed!"
    exit 1
fi

# Clean old backups
find $BACKUP_DIR -name "*.dump.gz" -mtime +$RETENTION_DAYS -delete
aws s3 ls $S3_BUCKET/ | awk '{print $4}' | while read file; do
    aws s3api head-object --bucket sd-backups --key database/$file | \
    jq -r '.LastModified' | while read date; do
        if [[ $(date -d "$date" +%s) -lt $(date -d "$RETENTION_DAYS days ago" +%s) ]]; then
            aws s3 rm $S3_BUCKET/$file
        fi
    done
done

echo "Backup complete: ${DB_NAME}_${DATE}.dump.gz"
```

#### Continuous Archiving (WAL)

```conf
# postgresql.conf
wal_level = replica
archive_mode = on
archive_command = 'test ! -f /backup/wal/%f && cp %p /backup/wal/%f'
archive_timeout = 300
max_wal_senders = 3
wal_keep_size = 1GB
```

### 5.3 Recovery Procedures

#### Full Database Restore

```bash
#!/bin/bash
# restore_database.sh

BACKUP_FILE="$1"
DB_NAME="smart_dist"

echo "Restoring database from: $BACKUP_FILE"

# Stop connections
sudo -u postgres psql -c "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '$DB_NAME';"

# Drop and recreate database
sudo -u postgres dropdb $DB_NAME
sudo -u postgres createdb -O odoo $DB_NAME

# Restore
if [[ $BACKUP_FILE == *.gz ]]; then
    gunzip -c $BACKUP_FILE | pg_restore -h localhost -U odoo -d $DB_NAME -v
else
    pg_restore -h localhost -U odoo -d $DB_NAME -v $BACKUP_FILE
fi

echo "Restore complete"
```

#### Point-in-Time Recovery

```bash
#!/bin/bash
# pit_recovery.sh

TARGET_TIME="2026-02-08 14:30:00"
RECOVERY_DIR="/var/lib/postgresql/recovery"

# Create recovery signal
touch $RECOVERY_DIR/recovery.signal

# Configure recovery
cat > $RECOVERY_DIR/postgresql.auto.conf << EOF
restore_command = 'cp /backup/wal/%f %p'
recovery_target_time = '$TARGET_TIME'
recovery_target_action = 'promote'
EOF

# Start PostgreSQL in recovery mode
sudo systemctl restart postgresql
```

---

## 6. Performance Tuning

### 6.1 Query Optimization

#### Identify Slow Queries

```sql
-- Top slowest queries
SELECT query,
       calls,
       total_time,
       mean_time,
       rows,
       100.0 * shared_blks_hit / nullif(shared_blks_hit + shared_blks_read, 0) AS hit_percent
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 20;
```

#### Analyze Query Plans

```sql
-- Get execution plan
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT * FROM sale_order
WHERE date_order > '2026-01-01'
AND state = 'sale';
```

### 6.2 Index Management

```sql
-- Find missing indexes
SELECT schemaname,
       tablename,
       attname as column,
       n_tup_read,
       n_tup_fetch
FROM pg_stats
WHERE schemaname = 'public'
ORDER BY n_tup_read DESC;

-- Create index
CREATE INDEX CONCURRENTLY idx_sale_order_date_state 
ON sale_order(date_order, state);

-- Analyze index usage
SELECT indexrelname,
       idx_scan,
       idx_tup_read,
       idx_tup_fetch
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC;

-- Drop unused indexes (caution!)
DROP INDEX CONCURRENTLY idx_unused_index;
```

### 6.3 Configuration Tuning

| Parameter | Current | Recommended | Notes |
|-----------|---------|-------------|-------|
| shared_buffers | 4GB | 8GB | 25% of RAM |
| effective_cache_size | 12GB | 24GB | 75% of RAM |
| work_mem | 20MB | 40MB | Per operation |
| maintenance_work_mem | 512MB | 1GB | For maintenance |
| max_connections | 200 | 200 | Current OK |
| random_page_cost | 4 | 1.1 | SSD storage |
| effective_io_concurrency | 1 | 200 | SSD storage |

---

## 7. Maintenance Procedures

### 7.1 VACUUM Operations

```sql
-- Regular vacuum (update statistics)
VACUUM ANALYZE;

-- Vacuum specific tables
VACUUM ANALYZE sale_order;
VACUUM ANALYZE stock_move;
VACUUM ANALYZE account_move;

-- Full vacuum (requires exclusive lock)
VACUUM FULL;

-- Autovacuum monitoring
SELECT schemaname,
       tablename,
       last_vacuum,
       last_autovacuum,
       last_analyze,
       last_autoanalyze
FROM pg_stat_user_tables
ORDER BY last_autovacuum NULLS FIRST;
```

### 7.2 REINDEX Operations

```sql
-- Reindex specific table
REINDEX TABLE CONCURRENTLY sale_order;

-- Reindex specific index
REINDEX INDEX CONCURRENTLY idx_sale_order_name;

-- Check index bloat
SELECT schemaname,
       tablename,
       indexname,
       pg_size_pretty(pg_relation_size(indexrelid)) as index_size,
       idx_scan
FROM pg_stat_user_indexes
ORDER BY pg_relation_size(indexrelid) DESC;
```

### 7.3 Table Maintenance

```sql
-- Update table statistics
ANALYZE tablename;

-- Analyze all tables
ANALYZE;

-- Check table bloat
SELECT schemaname,
       tablename,
       n_tup_ins,
       n_tup_upd,
       n_tup_del,
       n_live_tup,
       n_dead_tup
FROM pg_stat_user_tables
WHERE n_dead_tup > 1000
ORDER BY n_dead_tup DESC;
```

---

## 8. Monitoring and Alerts

### 8.1 Key Metrics

| Metric | Warning | Critical | Query |
|--------|---------|----------|-------|
| Connections | 160 | 180 | `SELECT count(*) FROM pg_stat_activity` |
| Replication Lag | 10s | 60s | `SELECT extract(epoch from replay_lag)` |
| Cache Hit Ratio | 95% | 90% | See below |
| Dead Tuples | 10K | 100K | `SELECT n_dead_tup FROM pg_stat_user_tables` |
| Disk Usage | 80% | 90% | `SELECT pg_database_size()` |

### 8.2 Alerting Queries

```sql
-- High connection count alert
SELECT count(*) as connection_count,
       CASE 
           WHEN count(*) > 180 THEN 'CRITICAL'
           WHEN count(*) > 160 THEN 'WARNING'
           ELSE 'OK'
       END as status
FROM pg_stat_activity;

-- Replication lag alert
SELECT client_addr,
       extract(epoch from replay_lag) as lag_seconds,
       CASE 
           WHEN extract(epoch from replay_lag) > 60 THEN 'CRITICAL'
           WHEN extract(epoch from replay_lag) > 10 THEN 'WARNING'
           ELSE 'OK'
       END as status
FROM pg_stat_replication;

-- Low cache hit ratio
SELECT sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) * 100 as cache_hit_ratio,
       CASE 
           WHEN sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) < 0.90 THEN 'CRITICAL'
           WHEN sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) < 0.95 THEN 'WARNING'
           ELSE 'OK'
       END as status
FROM pg_statio_user_tables;
```

---

## 9. Troubleshooting

### 9.1 Connection Issues

```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Check logs
sudo tail -f /var/log/postgresql/postgresql-15-main.log

# Check listening ports
sudo ss -tulnp | grep 5432

# Test connection
psql -h localhost -U odoo -d smart_dist -c "SELECT 1;"

# Check pg_hba.conf
cat /etc/postgresql/15/main/pg_hba.conf
```

### 9.2 Performance Issues

```sql
-- Lock monitoring
SELECT blocked_locks.pid AS blocked_pid,
       blocked_activity.usename AS blocked_user,
       blocking_locks.pid AS blocking_pid,
       blocking_activity.usename AS blocking_user,
       blocked_activity.query AS blocked_statement,
       blocking_activity.query AS blocking_statement
FROM pg_catalog.pg_locks blocked_locks
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
JOIN pg_catalog.pg_locks blocking_locks ON blocking_locks.locktype = blocked_locks.locktype
JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
WHERE NOT blocked_locks.granted;

-- Long-running queries
SELECT pid, usename, query_start, query
FROM pg_stat_activity
WHERE state = 'active'
AND query_start < NOW() - INTERVAL '5 minutes';
```

### 9.3 Recovery Issues

```bash
# Check database consistency
pg_dump -h localhost -U odoo -Fc smart_dist > /dev/null

# Check for corrupted pages
sudo -u postgres pg_checksums -c -D /var/lib/postgresql/15/main

# Repair permissions
sudo -u postgres psql -c "REINDEX DATABASE smart_dist;"
```

---

**Document Owner:** Database Administration Team  
**Next Review Date:** May 8, 2026

---
*End of Database Administration Guide*
