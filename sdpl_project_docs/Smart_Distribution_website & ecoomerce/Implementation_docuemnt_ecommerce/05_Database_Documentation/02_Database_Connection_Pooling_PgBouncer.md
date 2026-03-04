# Database Connection Pooling with PgBouncer

**Document ID:** DB-002  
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
2. [Architecture Overview](#2-architecture-overview)
3. [Installation](#3-installation)
4. [Configuration](#4-configuration)
5. [Pool Modes](#5-pool-modes)
6. [Monitoring & Statistics](#6-monitoring--statistics)
7. [High Availability Setup](#7-high-availability-setup)
8. [Troubleshooting](#8-troubleshooting)
9. [Best Practices](#9-best-practices)

---

## 1. Executive Summary

### 1.1 Purpose
This document details the PgBouncer connection pooling setup for Smart Distribution E-Commerce platform to manage database connections efficiently between Odoo 19 CE, Next.js frontend, and other application components.

### 1.2 Why PgBouncer?

| Problem | Impact | PgBouncer Solution |
|---------|--------|-------------------|
| Too many direct connections | PostgreSQL performance degradation | Connection pooling reduces actual DB connections |
| Connection overhead (5-10ms) | Slow request response times | Persistent connections eliminate setup time |
| Connection leaks | Resource exhaustion | Automatic cleanup of idle connections |
| No connection queue | Request failures under load | Queued connections with timeout |

### 1.3 Connection Requirements

| Component | Est. Connections | Pool Size |
|-----------|-----------------|-----------|
| Odoo 19 CE Workers | 40 | 30 |
| Next.js API Routes | 20 | 15 |
| Celery Workers | 30 | 20 |
| Analytics/Reporting | 10 | 5 |
| Admin/Monitoring | 5 | 3 |
| **Buffer** | - | 27 |
| **Total** | **105** | **100** |

---

## 2. Architecture Overview

```
┌──────────────────────────────────────────────────────────────────────┐
│                    CONNECTION POOLING ARCHITECTURE                   │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                        APPLICATION LAYER                        │ │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐          │ │
│  │  │  Odoo    │ │ Next.js  │ │  Celery  │ │Analytics │          │ │
│  │  │  Workers │ │   API    │ │ Workers  │ │ Queries  │          │ │
│  │  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘          │ │
│  └───────┼────────────┼────────────┼────────────┼────────────────┘ │
│          │            │            │            │                   │
│          ▼            ▼            ▼            ▼                   │
│  ┌──────────────────────────────────────────────────────────────┐ │
│  │                    PgBouncer (Port 6432)                      │ │
│  │  ┌─────────────────────────────────────────────────────────┐ │ │
│  │  │  Pool Configuration:                                    │ │ │
│  │  │  • default_pool_size = 20                               │ │ │
│  │  │  • max_client_conn = 500                                │ │ │
│  │  │  • reserve_pool_size = 5                                │ │ │
│  │  │  • reserve_pool_timeout = 3s                            │ │ │
│  │  └─────────────────────────────────────────────────────────┘ │ │
│  └─────────────────────┬────────────────────────────────────────┘ │
│                        │                                            │
│                        ▼                                            │
│  ┌──────────────────────────────────────────────────────────────┐ │
│  │              PostgreSQL 15.6 (Port 5432)                      │ │
│  │              max_connections = 200                            │ │
│  └──────────────────────────────────────────────────────────────┘ │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 3. Installation

### 3.1 Package Installation

```bash
# Update package lists
sudo apt update

# Install PgBouncer
sudo apt install -y pgbouncer

# Verify installation
pgbouncer --version
# Output: PgBouncer 1.22.0

# Create log directory
sudo mkdir -p /var/log/pgbouncer
sudo chown postgres:postgres /var/log/pgbouncer
```

### 3.2 Service Configuration

```bash
# Enable service
sudo systemctl enable pgbouncer

# Start service
sudo systemctl start pgbouncer

# Check status
sudo systemctl status pgbouncer
```

---

## 4. Configuration

### 4.1 Main Configuration File

**File:** `/etc/pgbouncer/pgbouncer.ini`

```ini
;===========================================================
; PgBouncer Configuration for Smart Distribution E-Commerce
;===========================================================

[databases]
; Database aliases pointing to actual PostgreSQL
smart_distribution = host=localhost port=5432 dbname=smart_distribution_prod
smart_distribution_staging = host=localhost port=5432 dbname=smart_distribution_staging

;===========================================================
; Connection Settings
;===========================================================
[pgbouncer]
listen_addr = 0.0.0.0
listen_port = 6432

; Unix socket for local connections (faster)
unix_socket_dir = /var/run/postgresql

; Authentication
auth_type = hba
auth_hba_file = /etc/pgbouncer/pg_hba.conf
auth_file = /etc/pgbouncer/userlist.txt
auth_query = SELECT usename, passwd FROM pg_shadow WHERE usename=$1

; Pool settings
default_pool_size = 20          ; Connections per pool
min_pool_size = 5               ; Keep minimum connections warm
reserve_pool_size = 5           ; Extra connections for bursts
reserve_pool_timeout = 3        ; Seconds before using reserve pool
max_client_conn = 500           ; Max client connections allowed
max_db_connections = 100        ; Max connections to PostgreSQL per DB
max_user_connections = 100      ; Max connections per user

; Connection limits (must be < PostgreSQL max_connections)
server_idle_timeout = 600       ; Close idle server connections (10 min)
server_lifetime = 3600          ; Maximum connection lifetime (1 hour)
server_connect_timeout = 15     ; Connection timeout
server_login_retry = 15         ; Retry delay on connection failure

; Pool mode - TRANSACTION recommended for Odoo
pool_mode = transaction

; Connection retry
default_pool_size = 20
min_pool_size = 5

;===========================================================
; Timeouts
;===========================================================
; Client idle timeout
client_idle_timeout = 0         ; 0 = never (handle in app)
client_login_timeout = 60       ; Client auth timeout

; Query timeouts
query_timeout = 0               ; 0 = disabled (handle in PostgreSQL)
query_wait_timeout = 120        ; Max time to wait for connection

; Server timeouts
idle_transaction_timeout = 0    ; Odoo uses long transactions

;===========================================================
; Logging
;===========================================================
logfile = /var/log/pgbouncer/pgbouncer.log
pidfile = /var/run/pgbouncer/pgbouncer.pid

; Log settings
syslog = 0
log_connections = 1
log_disconnections = 1
log_pooler_errors = 1
log_stats = 1
stats_period = 60

; Verbosity: fatal, error, warning, notice, info, debug, debug_verbose
verbose = 1

;===========================================================
; Administration
;===========================================================
admin_users = postgres, odoo
stats_users = stats_collector, sd_monitoring

;===========================================================
; TLS/SSL (Production)
;===========================================================
; client_tls_sslmode = require
; client_tls_key_file = /etc/ssl/private/pgbouncer.key
; client_tls_cert_file = /etc/ssl/certs/pgbouncer.crt
; client_tls_ca_file = /etc/ssl/certs/ca.crt

; server_tls_sslmode = prefer
; server_tls_key_file = /etc/ssl/private/pgbouncer.key
; server_tls_cert_file = /etc/ssl/certs/pgbouncer.crt

;===========================================================
; Performance Tuning
;===========================================================
; Disable Nagle's algorithm for lower latency
tcp_nodelay = 1

; Socket buffer sizes (0 = system default)
tcp_socket_buffer = 0

; Maximum packet size
pkt_buf = 8192

; Listen backlog
listen_backlog = 256

; Maximum number of prepared statements (for session pooling only)
max_prepared_statements = 0
```

### 4.2 User Authentication File

**File:** `/etc/pgbouncer/userlist.txt`

```text
; PgBouncer User List
; Format: "username" "password"

; Application users
"odoo" "odoo_app_password_here"
"sd_ecommerce" "ecommerce_app_password_here"
"sd_analytics" "analytics_password_here"
"sd_monitoring" "monitoring_password_here"

; Admin users
"postgres" "postgres_password_here"
```

**Generate userlist.txt from PostgreSQL:**

```bash
# Export current PostgreSQL users to PgBouncer format
sudo -u postgres psql -Atq -c "SELECT concat('\"', usename, '\" \"', passwd, '\"') FROM pg_shadow WHERE passwd IS NOT NULL;" > /etc/pgbouncer/userlist.txt

# Secure the file
sudo chmod 640 /etc/pgbouncer/userlist.txt
sudo chown postgres:postgres /etc/pgbouncer/userlist.txt
```

### 4.3 HBA Configuration for PgBouncer

**File:** `/etc/pgbouncer/pg_hba.conf`

```text
# PgBouncer HBA Configuration
# TYPE  DATABASE                USER                ADDRESS                 METHOD

# Local connections via Unix socket
local   all                     all                                         scram-sha-256

# IPv4 local connections
host    all                     all                 127.0.0.1/32            scram-sha-256

# Application servers
host    smart_distribution      odoo                10.0.1.0/24             scram-sha-256
host    smart_distribution      sd_ecommerce        10.0.1.0/24             scram-sha-256
host    smart_distribution      sd_analytics        10.0.1.10/32            scram-sha-256

# Monitoring
host    smart_distribution      sd_monitoring       10.0.1.20/32            scram-sha-256

# Deny all others
host    all                     all                 0.0.0.0/0               reject
```

### 4.4 Application Connection Strings

#### Odoo Configuration

```ini
; File: /etc/odoo/odoo.conf
[options]
; Use PgBouncer instead of direct PostgreSQL
db_host = localhost
db_port = 6432
db_user = odoo
db_password = odoo_app_password_here
db_name = smart_distribution_prod

; Connection pool settings (must align with PgBouncer)
db_maxconn = 64
```

#### Next.js/Direct Connection

```javascript
// lib/db.js
const { Pool } = require('pg');

const pool = new Pool({
  host: 'localhost',
  port: 6432,              // PgBouncer port
  database: 'smart_distribution',
  user: 'sd_ecommerce',
  password: 'ecommerce_app_password_here',
  
  // Connection pool settings
  max: 20,                 // Max connections in pool
  idleTimeoutMillis: 30000,
  connectionTimeoutMillis: 5000,
  
  // Important: Disable prepared statements for transaction pooling
  prepare: false,
});

module.exports = { pool };
```

#### Python/Celery Connection

```python
# config/database.py
import psycopg2.pool

# Connection pool for Celery workers
pg_pool = psycopg2.pool.ThreadedConnectionPool(
    minconn=5,
    maxconn=20,
    host='localhost',
    port=6432,  # PgBouncer port
    database='smart_distribution',
    user='sd_ecommerce',
    password='ecommerce_app_password_here',
    # Disable prepared statements for transaction pooling
    options='-c statement_timeout=30000'
)

def get_connection():
    return pg_pool.getconn()

def release_connection(conn):
    pg_pool.putconn(conn)
```

---

## 5. Pool Modes

### 5.1 Mode Comparison

| Mode | Connection Reuse | Best For | Notes |
|------|-----------------|----------|-------|
| **Session** | Per session | PGAdmin, psql, migrations | Connection lasts until disconnect |
| **Transaction** | Per transaction | Odoo, web apps | Default, recommended for Odoo |
| **Statement** | Per statement | Simple reads only | Aggressive pooling |

### 5.2 Transaction Pool Mode (Recommended)

```
┌────────────────────────────────────────────────────────────────┐
│              TRANSACTION POOL MODE FLOW                         │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Client 1 ──┐                                                  │
│  Client 2 ──┼──▶ PgBouncer ──▶ PostgreSQL Connections (Pool)   │
│  Client 3 ──┘        │                                         │
│                      │                                         │
│  Transaction 1: ─────┼─────▶ Server Conn A (reserved)          │
│  Transaction 2: ─────┼─────▶ Server Conn B (reserved)          │
│  Transaction 3: ─────┴─────▶ Server Conn A (reused)            │
│                                                                 │
│  After T1 commits: Server Conn A returned to pool              │
│  After T2 commits: Server Conn B returned to pool              │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

### 5.3 When to Use Different Modes

```ini
; PgBouncer.ini - Per-database pool modes
[databases]
; Odoo main database - transaction pooling
smart_distribution = host=localhost port=5432 dbname=smart_distribution_prod pool_size=30

; For migrations or admin work - session pooling
smart_distribution_admin = host=localhost port=5432 dbname=smart_distribution_prod pool_mode=session
```

---

## 6. Monitoring & Statistics

### 6.1 PgBouncer Admin Console

```bash
# Connect to PgBouncer admin console
psql -p 6432 pgbouncer -U postgres

# Show statistics
SHOW STATS;
SHOW POOLS;
SHOW CLIENTS;
SHOW SERVERS;
SHOW CONFIG;

# Detailed stats
SHOW STATS_TOTALS;
SHOW STATS_AVERAGES;
```

### 6.2 Key Metrics to Monitor

| Metric | Command | Warning Threshold | Critical Threshold |
|--------|---------|-------------------|-------------------|
| Active clients | `SHOW POOLS;` | > 80% of max | > 95% of max |
| Waiting clients | `SHOW POOLS;` | > 10 | > 50 |
| Server connections | `SHOW SERVERS;` | > 80% of max | > 95% of max |
| Query wait time | `SHOW STATS;` | > 100ms | > 500ms |
| Connection errors | `SHOW STATS;` | > 1% | > 5% |

### 6.3 Prometheus/Grafana Integration

```yaml
# docker-compose.yml for monitoring
version: '3'
services:
  pgbouncer-exporter:
    image: spreaker/pgbouncer-exporter:latest
    environment:
      - PGBOUNCER_EXPORTER_CONNECTION_STRING=postgres://sd_monitoring:password@localhost:6432/pgbouncer?sslmode=disable
    ports:
      - "9127:9127"
```

### 6.4 Custom Monitoring Script

```bash
#!/bin/bash
# File: /usr/local/bin/pgbouncer_health_check.sh

# Check PgBouncer is responding
if ! psql -h localhost -p 6432 -U sd_monitoring -d pgbouncer -c "SHOW STATS;" > /dev/null 2>&1; then
    echo "CRITICAL: PgBouncer not responding"
    exit 2
fi

# Check waiting clients
WAITING=$(psql -h localhost -p 6432 -U sd_monitoring -d pgbouncer -Atc "SELECT SUM(waiting) FROM pools;")
if [ "$WAITING" -gt "50" ]; then
    echo "WARNING: $WAITING clients waiting for connection"
    exit 1
fi

# Check active server connections
ACTIVE=$(psql -h localhost -p 6432 -U sd_monitoring -d pgbouncer -Atc "SELECT SUM(cl_active) FROM pools;")
if [ "$ACTIVE" -gt "90" ]; then
    echo "WARNING: $ACTIVE active server connections (high load)"
    exit 1
fi

echo "OK: PgBouncer healthy"
exit 0
```

---

## 7. High Availability Setup

### 7.1 Active-Standby Configuration

```
┌─────────────────────────────────────────────────────────────────┐
│              HIGH AVAILABILITY PGBOUNCER SETUP                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│                    ┌──────────────────┐                         │
│                    │   Virtual IP     │                         │
│                    │  (Keepalived)    │                         │
│                    └────────┬─────────┘                         │
│                             │                                    │
│              ┌──────────────┴──────────────┐                    │
│              │                             │                    │
│     ┌────────▼────────┐          ┌────────▼────────┐           │
│     │  PgBouncer 1    │◀────────▶│  PgBouncer 2    │           │
│     │  (Active)       │   Sync   │  (Standby)      │           │
│     │  Port: 6432     │          │  Port: 6432     │           │
│     └────────┬────────┘          └─────────────────┘           │
│              │                                                   │
│              ▼                                                   │
│     ┌────────────────┐                                          │
│     │  PostgreSQL    │                                          │
│     │  Primary       │                                          │
│     └────────────────┘                                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 7.2 Keepalived Configuration

```bash
# Install Keepalived
sudo apt install -y keepalived

# /etc/keepalived/keepalived.conf (Primary)
vrrp_script chk_pgbouncer {
    script "/usr/local/bin/pgbouncer_health_check.sh"
    interval 2
    weight 2
}

vrrp_instance VI_PGPOOL {
    state MASTER
    interface eth0
    virtual_router_id 51
    priority 101
    advert_int 1
    
    authentication {
        auth_type PASS
        auth_pass pgb@uncer
    }
    
    virtual_ipaddress {
        10.0.1.100/24
    }
    
    track_script {
        chk_pgbouncer
    }
}
```

---

## 8. Troubleshooting

### 8.1 Common Issues

| Issue | Symptoms | Solution |
|-------|----------|----------|
| "Pooler Error: no more connections allowed" | Connection rejected | Increase max_client_conn or check for connection leaks |
| "Query timeout" | Slow queries | Check query_wait_timeout, increase or optimize queries |
| "Server conn crashed" | Disconnections | Check server_lifetime, PostgreSQL logs |
| "Auth failed" | Cannot connect | Verify userlist.txt, auth_type configuration |
| High wait times | Slow response | Increase pool_size or add reserve_pool |

### 8.2 Debug Logging

```ini
; Enable debug logging in pgbouncer.ini
verbose = 3
log_connections = 1
log_disconnections = 1

; Reload configuration
sudo systemctl reload pgbouncer
```

### 8.3 Connection Leak Detection

```sql
-- In PgBouncer admin console
SHOW CLIENTS;

-- Look for clients in 'idle' state for long time
-- Check application connection pool settings
```

---

## 9. Best Practices

### 9.1 Configuration Checklist

- [ ] Set appropriate pool_size based on PostgreSQL max_connections
- [ ] Use transaction pooling mode for web applications
- [ ] Configure reserve_pool for traffic spikes
- [ ] Set server_lifetime to recycle connections
- [ ] Enable logging for monitoring
- [ ] Use Unix sockets for local connections (faster)
- [ ] Configure TLS for production
- [ ] Set up health checks and monitoring

### 9.2 Performance Tuning

```ini
; For high-throughput scenarios
default_pool_size = 25
min_pool_size = 10
reserve_pool_size = 10
reserve_pool_timeout = 2

; Reduce latency
tcp_nodelay = 1
server_round_robin = 1

; Connection management
server_idle_timeout = 300
server_lifetime = 1800
```

### 9.3 Security Best Practices

1. **Use scram-sha-256 authentication**
2. **Secure userlist.txt** - chmod 640
3. **Enable TLS in production**
4. **Restrict network access** - firewall rules
5. **Use separate users** per application
6. **Regular password rotation**

---

## Appendix A: Quick Reference

### Commands

```bash
# Reload configuration
sudo systemctl reload pgbouncer

# View logs
sudo tail -f /var/log/pgbouncer/pgbouncer.log

# Connect to admin console
psql -p 6432 pgbouncer -U postgres

# Check status
pgbouncer -V
sudo systemctl status pgbouncer
```

### Configuration Files

| File | Purpose |
|------|---------|
| `/etc/pgbouncer/pgbouncer.ini` | Main configuration |
| `/etc/pgbouncer/userlist.txt` | User credentials |
| `/etc/pgbouncer/pg_hba.conf` | Access control |
| `/var/log/pgbouncer/pgbouncer.log` | Log file |
| `/var/run/pgbouncer/pgbouncer.pid` | PID file |

---

**Document End**
