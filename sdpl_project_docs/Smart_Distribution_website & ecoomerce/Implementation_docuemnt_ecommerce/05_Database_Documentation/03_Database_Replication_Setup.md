# Database Replication Setup Guide

**Document ID:** DB-003  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Configuration | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Replication Architecture](#2-replication-architecture)
3. [Primary Server Configuration](#3-primary-server-configuration)
4. [Standby Server Configuration](#4-standby-server-configuration)
5. [Streaming Replication Setup](#5-streaming-replication-setup)
6. [Logical Replication](#6-logical-replication)
7. [Failover Procedures](#7-failover-procedures)
8. [Monitoring & Maintenance](#8-monitoring--maintenance)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. Executive Summary

### 1.1 Purpose
This document provides comprehensive instructions for setting up PostgreSQL streaming replication for the Smart Distribution E-Commerce platform, ensuring high availability and read scalability.

### 1.2 Replication Strategy

| Aspect | Configuration |
|--------|--------------|
| Type | Streaming Physical Replication |
| Mode | Asynchronous (with synchronous option) |
| Standby Count | 1-2 hot standby servers |
| Replication Type | Hot Standby (read queries allowed) |
| WAL Level | Replica |
| Slot Usage | Physical replication slots |

### 1.3 Benefits

- **High Availability:** Automatic failover capability
- **Read Scaling:** Offload reporting queries to standby
- **Disaster Recovery:** Geographic redundancy
- **Zero-Downtime Maintenance:** Rolling upgrades

---

## 2. Replication Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                   REPLICATION ARCHITECTURE                            │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                     PRIMARY SERVER                              │ │
│  │                   db-primary.smartdist.local                    │ │
│  │                     10.0.1.10:5432                              │ │
│  │  ┌──────────────────────────────────────────────────────────┐ │ │
│  │  │  • Read/Write Operations                                  │ │ │
│  │  │  • Application Connections                                │ │ │
│  │  │  • WAL Archiving                                          │ │ │
│  │  │  • Streaming to Standby                                   │ │ │
│  │  └──────────────────────────────────────────────────────────┘ │ │
│  └───────────────────────┬────────────────────────────────────────┘ │
│                          │ WAL Stream                                │
│          ┌───────────────┴───────────────┐                           │
│          │                               │                           │
│          ▼                               ▼                           │
│  ┌──────────────────┐          ┌──────────────────┐                 │
│  │ STANDBY SERVER 1 │          │ STANDBY SERVER 2 │                 │
│  │ (Hot Standby)    │          │ (Hot Standby)    │                 │
│  │ 10.0.1.11:5432   │          │ 10.0.1.12:5432   │                 │
│  │                  │          │                  │                 │
│  │ • Read Replica   │          │ • Disaster       │                 │
│  │ • Analytics      │          │   Recovery       │                 │
│  │ • Reports        │          │ • Cross-region   │                 │
│  └──────────────────┘          └──────────────────┘                 │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                  WAL ARCHIVE (S3/MinIO)                         │ │
│  │           Point-in-Time Recovery (PITR) Backup                  │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

### 2.1 Server Specifications

| Server | Role | Specs | IP Address |
|--------|------|-------|------------|
| db-primary | Primary | 32GB RAM, 8 vCPU, NVMe SSD | 10.0.1.10 |
| db-standby-1 | Hot Standby | 32GB RAM, 8 vCPU, NVMe SSD | 10.0.1.11 |
| db-standby-2 | DR Standby | 16GB RAM, 4 vCPU, SSD | 10.0.1.12 |

---

## 3. Primary Server Configuration

### 3.1 Pre-Configuration Requirements

```bash
# Ensure sufficient WAL retention
# Primary server needs to keep WAL files until standby receives them

# Check current disk space for WAL
sudo -u postgres psql -c "SHOW data_directory;"
df -h /var/lib/postgresql/15/main/pg_wal/
```

### 3.2 postgresql.conf (Primary)

```ini
# File: /etc/postgresql/15/main/postgresql.conf
# Primary Server Configuration for Streaming Replication

#------------------------------------------------------------------------------
# WAL ARCHIVING
#------------------------------------------------------------------------------
wal_level = replica                    # Enable WAL for replication
wal_log_hints = on                     # Required for pg_rewind
max_wal_size = 4GB                     # WAL retention before checkpoint
min_wal_size = 1GB                     # Minimum WAL to keep
wal_keep_size = 2GB                    # Minimum WAL to keep for standby

# WAL Archiving to S3/MinIO (optional but recommended)
archive_mode = on
archive_command = 'aws s3 cp %p s3://smartdist-wal-archive/wal/%f --endpoint-url=http://minio:9000 || true'
archive_timeout = 300                  # Force archive every 5 minutes

#------------------------------------------------------------------------------
# REPLICATION
#------------------------------------------------------------------------------
max_wal_senders = 10                   # Max concurrent replication connections
max_replication_slots = 5              # Max replication slots
wal_sender_timeout = 60s               # Timeout for sender

# Hot Standby feedback (prevents query cancellation on standby)
hot_standby_feedback = on

#------------------------------------------------------------------------------
# CONNECTIONS
#------------------------------------------------------------------------------
listen_addresses = '*'                 # Listen on all interfaces
max_connections = 200                  # Total connections

#------------------------------------------------------------------------------
# LOGGING
#------------------------------------------------------------------------------
log_replication_commands = on          # Log replication commands
log_connections = on
log_disconnections = on
```

### 3.3 pg_hba.conf (Primary)

```ini
# File: /etc/postgresql/15/main/pg_hba.conf
# Primary Server Access Control

# TYPE  DATABASE        USER            ADDRESS                 METHOD

# Local connections
local   all             postgres                                peer
local   replication     postgres                                peer

# Replication connections from standby servers
host    replication     replicator      10.0.1.11/32            scram-sha-256
host    replication     replicator      10.0.1.12/32            scram-sha-256

# Application connections
host    smart_distribution_prod  odoo            10.0.1.0/24     scram-sha-256
host    smart_distribution_prod  sd_ecommerce    10.0.1.0/24     scram-sha-256

# Deny other replication connections
host    replication     all             0.0.0.0/0               reject
```

### 3.4 Create Replication User

```sql
-- Connect to primary as postgres
sudo -u postgres psql

-- Create replication user
CREATE USER replicator WITH REPLICATION ENCRYPTED PASSWORD 'strong_replication_password';

-- Grant connection limit
ALTER USER replicator WITH CONNECTION LIMIT 5;

-- Exit
\q
```

### 3.5 Create Replication Slot

```sql
-- Create physical replication slot for each standby
-- This ensures primary keeps WAL files until standby receives them

SELECT pg_create_physical_replication_slot('standby_1_slot', true);
SELECT pg_create_physical_replication_slot('standby_2_slot', true);

-- Verify slots
SELECT slot_name, slot_type, active, restart_lsn 
FROM pg_replication_slots;
```

### 3.6 Restart Primary

```bash
# Reload configuration
sudo systemctl restart postgresql

# Verify WAL level
sudo -u postgres psql -c "SHOW wal_level;"
# Should return: replica
```

---

## 4. Standby Server Configuration

### 4.1 Prepare Standby Server

```bash
# On standby server, install PostgreSQL 15
sudo apt update
sudo apt install -y postgresql-15 postgresql-contrib-15

# Stop PostgreSQL service
sudo systemctl stop postgresql

# Remove default data directory
sudo rm -rf /var/lib/postgresql/15/main/*
```

### 4.2 Base Backup from Primary

```bash
# On standby server, run pg_basebackup
sudo -u postgres pg_basebackup \
    -h 10.0.1.10 \
    -D /var/lib/postgresql/15/main \
    -U replicator \
    -P \
    -v \
    -R \
    -W \
    --slot=standby_1_slot \
    --wal-method=stream

# Explanation:
# -h: Primary host
# -D: Data directory
# -U: Replication user
# -P: Show progress
# -v: Verbose
# -R: Create standby.signal and configure
# -W: Force password prompt
# --slot: Use replication slot
# --wal-method=stream: Stream WAL during backup
```

### 4.3 postgresql.conf (Standby)

```ini
# File: /etc/postgresql/15/main/postgresql.conf
# Standby Server Configuration

# Inherit from primary via base backup
# Add/modify these settings:

#------------------------------------------------------------------------------
# HOT STANDBY
#------------------------------------------------------------------------------
hot_standby = on                       # Allow read-only queries
max_standby_archive_delay = 30s        # Max delay before canceling queries
max_standby_streaming_delay = 30s      # Max streaming delay

#------------------------------------------------------------------------------
# STANDBY FEEDBACK
#------------------------------------------------------------------------------
hot_standby_feedback = on              # Send feedback to primary

#------------------------------------------------------------------------------
# QUERY TUNING (for read-only workload)
#------------------------------------------------------------------------------
# Increase work_mem for analytics queries
work_mem = 128MB

#------------------------------------------------------------------------------
# CONNECTIONS
#------------------------------------------------------------------------------
max_connections = 200                  # Must be >= primary

#------------------------------------------------------------------------------
# IDENTIFICATION
#------------------------------------------------------------------------------
cluster_name = 'standby1'
```

### 4.4 Create standby.signal

```bash
# This file signals PostgreSQL to start as standby
# Usually created by pg_basebackup with -R flag

sudo -u postgres touch /var/lib/postgresql/15/main/standby.signal

# Verify postgresql.auto.conf was created by pg_basebackup
cat /var/lib/postgresql/15/main/postgresql.auto.conf
```

### 4.5 Configure Recovery Parameters

The `postgresql.auto.conf` should contain:

```ini
# File: /var/lib/postgresql/15/main/postgresql.auto.conf
# Auto-generated by pg_basebackup

primary_conninfo = 'host=10.0.1.10 port=5432 user=replicator password=strong_replication_password application_name=standby_1'
primary_slot_name = 'standby_1_slot'
```

### 4.6 Start Standby

```bash
# Set correct permissions
sudo chown -R postgres:postgres /var/lib/postgresql/15/main
sudo chmod 700 /var/lib/postgresql/15/main

# Start PostgreSQL
sudo systemctl start postgresql

# Check status
sudo systemctl status postgresql

# View logs
sudo tail -f /var/log/postgresql/postgresql-15-main.log
```

---

## 5. Streaming Replication Setup

### 5.1 Verify Replication Status

```sql
-- On PRIMARY: Check replication status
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
FROM pg_stat_replication;

-- On STANDBY: Check receiver status
SELECT 
    status,
    receive_start_lsn,
    received_lsn,
    latest_end_lsn,
    last_msg_send_time,
    last_msg_receipt_time
FROM pg_stat_wal_receiver;
```

### 5.2 Check Replication Lag

```sql
-- On PRIMARY: Check replication lag per standby
SELECT 
    application_name,
    client_addr,
    state,
    pg_size_pretty(pg_wal_lsn_diff(sent_lsn, replay_lsn)) as replication_lag
FROM pg_stat_replication;

-- On STANDBY: Check how far behind
SELECT 
    pg_last_wal_receive_lsn() as received_lsn,
    pg_last_wal_replay_lsn() as replayed_lsn,
    pg_last_xact_replay_timestamp() as last_replay_time,
    pg_wal_lsn_diff(pg_last_wal_receive_lsn(), pg_last_wal_replay_lsn()) as lag_bytes;
```

### 5.3 Test Read-Only Queries on Standby

```sql
-- Connect to standby
psql -h 10.0.1.11 -U sd_analytics -d smart_distribution_prod

-- This should work (read-only)
SELECT COUNT(*) FROM product_template;

-- This should fail (standby is read-only)
INSERT INTO product_template (name) VALUES ('Test');
-- ERROR: cannot execute INSERT in a read-only transaction
```

---

## 6. Logical Replication

### 6.1 When to Use Logical Replication

| Use Case | Solution |
|----------|----------|
| Replicate specific tables only | Logical replication |
| Cross-version replication | Logical replication |
| Replicate to different schema | Logical replication |
| Bi-directional replication | Logical replication with conflict resolution |

### 6.2 Setup Logical Replication

```sql
-- On PRIMARY: Enable logical decoding
ALTER SYSTEM SET wal_level = logical;
SELECT pg_reload_conf();

-- Restart required for wal_level change
sudo systemctl restart postgresql

-- Create publication for e-commerce tables
CREATE PUBLICATION ecommerce_tables FOR TABLE 
    ecommerce_channel,
    ecommerce_product_mapping,
    ecommerce_order,
    ecommerce_order_line,
    ecommerce_sync_log;

-- Create publication for all tables (alternative)
-- CREATE PUBLICATION all_tables FOR ALL TABLES;
```

### 6.3 Logical Replication Subscriber

```sql
-- On SUBSCRIBER server:

-- Create subscription
CREATE SUBSCRIPTION ecommerce_subscription
    CONNECTION 'host=10.0.1.10 port=5432 user=replicator password=strong_replication_password dbname=smart_distribution_prod'
    PUBLICATION ecommerce_tables;

-- Check subscription status
SELECT 
    subname,
    pid,
    received_lsn,
    latest_end_lsn,
    latest_end_time
FROM pg_stat_subscription;

-- Check replication slots on primary
SELECT * FROM pg_replication_slots WHERE slot_type = 'logical';
```

---

## 7. Failover Procedures

### 7.1 Manual Failover

```bash
#!/bin/bash
# failover_to_standby.sh

# 1. Stop primary (if accessible)
sudo systemctl stop postgresql

# 2. On standby, promote to primary
sudo -u postgres pg_ctl promote -D /var/lib/postgresql/15/main

# 3. Verify promotion
psql -c "SELECT pg_is_in_recovery();"  # Should return 'f'

# 4. Update application connection strings
# Point applications to new primary IP: 10.0.1.11
```

### 7.2 Using pg_ctl Promote

```bash
# Graceful promotion on standby
sudo -u postgres pg_ctl promote -D /var/lib/postgresql/15/main

# Check logs for promotion
sudo tail -f /var/log/postgresql/postgresql-15-main.log
# Look for: "database system is ready to accept read-write connections"
```

### 7.3 Rebuilding Old Primary as Standby

```bash
#!/bin/bash
# rebuild_primary_as_standby.sh

# 1. On old primary, clean data directory
sudo systemctl stop postgresql
sudo rm -rf /var/lib/postgresql/15/main/*

# 2. Take new base backup from new primary
sudo -u postgres pg_basebackup \
    -h 10.0.1.11 \
    -D /var/lib/postgresql/15/main \
    -U replicator \
    -P \
    -v \
    -R \
    -W

# 3. Start as standby
sudo systemctl start postgresql
```

### 7.4 Automatic Failover with repmgr

```bash
# Install repmgr
sudo apt install -y postgresql-15-repmgr

# /etc/repmgr.conf
node_id=1
node_name=db-primary
conninfo='host=10.0.1.10 port=5432 user=repmgr dbname=repmgr'
data_directory='/var/lib/postgresql/15/main'
failover=automatic
promote_command='/usr/bin/repmgr standby promote -f /etc/repmgr.conf'
follow_command='/usr/bin/repmgr standby follow -f /etc/repmgr.conf'
```

---

## 8. Monitoring & Maintenance

### 8.1 Key Replication Metrics

```sql
-- Replication lag monitoring query
SELECT 
    application_name,
    client_addr,
    state,
    sent_lsn,
    replay_lsn,
    pg_wal_lsn_diff(sent_lsn, replay_lsn) as lag_bytes,
    CASE 
        WHEN pg_wal_lsn_diff(sent_lsn, replay_lsn) > 100000000 THEN 'CRITICAL'
        WHEN pg_wal_lsn_diff(sent_lsn, replay_lsn) > 10000000 THEN 'WARNING'
        ELSE 'OK'
    END as lag_status
FROM pg_stat_replication;
```

### 8.2 Prometheus Exporter Setup

```yaml
# docker-compose.yml
services:
  postgres-exporter-primary:
    image: prometheuscommunity/postgres-exporter:latest
    environment:
      DATA_SOURCE_NAME: "postgresql://sd_monitoring:password@10.0.1.10:5432/smart_distribution_prod?sslmode=disable"
    ports:
      - "9187:9187"
  
  postgres-exporter-standby:
    image: prometheuscommunity/postgres-exporter:latest
    environment:
      DATA_SOURCE_NAME: "postgresql://sd_monitoring:password@10.0.1.11:5432/smart_distribution_prod?sslmode=disable"
    ports:
      - "9188:9187"
```

### 8.3 Monitoring Alerts

```yaml
# Alert rules for replication monitoring
- alert: PostgreSQLReplicationLag
  expr: pg_stat_replication_pg_wal_lsn_diff / 1024 / 1024 > 100
  for: 5m
  labels:
    severity: warning
  annotations:
    summary: "PostgreSQL replication lag is high"
    description: "Replication lag is {{ $value }} MB on {{ $labels.application_name }}"

- alert: PostgreSQLReplicationDown
  expr: pg_stat_replication_state != "streaming"
  for: 1m
  labels:
    severity: critical
  annotations:
    summary: "PostgreSQL replication is down"
    description: "Replication state is {{ $labels.state }}"
```

### 8.4 Maintenance Tasks

```bash
#!/bin/bash
# replication_maintenance.sh

# Check replication slot health
psql -c "SELECT slot_name, active, restart_lsn FROM pg_replication_slots;"

# If slot is inactive for too long, it may cause WAL bloat
# Check WAL directory size
du -sh /var/lib/postgresql/15/main/pg_wal/

# Remove unused replication slots
# SELECT pg_drop_replication_slot('unused_slot');

# Check for replication conflicts on standby
psql -c "SELECT * FROM pg_stat_database_conflicts;"
```

---

## 9. Troubleshooting

### 9.1 Common Issues

| Issue | Symptom | Solution |
|-------|---------|----------|
| Replication lag | High lag_bytes | Check network, increase max_wal_size |
| Connection refused | Cannot connect to primary | Check pg_hba.conf, firewall |
| WAL archive failed | Archive command failures | Check S3/MinIO connectivity |
| Replication slot inactive | Slot shows active=false | Check standby is running |
| Query cancelled on standby | "canceling statement due to conflict" | Increase max_standby_streaming_delay |

### 9.2 Diagnostic Commands

```bash
# Check replication status on primary
sudo -u postgres psql -c "SELECT * FROM pg_stat_replication;"

# Check WAL receiver on standby
sudo -u postgres psql -c "SELECT * FROM pg_stat_wal_receiver;"

# Check replication slots
sudo -u postgres psql -c "SELECT * FROM pg_replication_slots;"

# Check WAL files
ls -lah /var/lib/postgresql/15/main/pg_wal/

# View PostgreSQL logs
sudo tail -n 100 /var/log/postgresql/postgresql-15-main.log
```

### 9.3 Recovery from Split-Brain

```bash
# If both servers think they are primary

# 1. Determine which has latest data
# Compare pg_current_wal_lsn() on both

# 2. Stop the outdated server
sudo systemctl stop postgresql

# 3. Rebuild it as standby (see section 7.3)

# 4. Use pg_rewind if possible (faster than base backup)
sudo -u postgres pg_rewind \
    --target-pgdata=/var/lib/postgresql/15/main \
    --source-server="host=10.0.1.11 port=5432 user=replicator password=pass" \
    --write-recovery-conf
```

---

## Appendix A: Quick Reference

### Essential Commands

```bash
# Check replication status
psql -c "SELECT * FROM pg_stat_replication;"

# Promote standby to primary
pg_ctl promote -D /var/lib/postgresql/15/main

# Create base backup
pg_basebackup -h primary -D /var/lib/postgresql/15/main -U replicator -P -v -R

# Check lag
psql -c "SELECT application_name, pg_wal_lsn_diff(sent_lsn, replay_lsn) FROM pg_stat_replication;"
```

### Configuration Files

| File | Primary | Standby |
|------|---------|---------|
| postgresql.conf | Custom | Custom + hot_standby=on |
| pg_hba.conf | Allow replication | Standard |
| postgresql.auto.conf | - | Created by pg_basebackup |
| standby.signal | - | Required |

---

**Document End**
