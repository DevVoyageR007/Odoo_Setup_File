# System Health Check Procedures
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-006-SHC |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Operations Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Ops Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Ops Lead | Complete procedures | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Health Check Overview](#2-health-check-overview)
3. [Website Health Checks](#3-website-health-checks)
4. [Application Health Checks](#4-application-health-checks)
5. [Database Health Checks](#5-database-health-checks)
6. [Infrastructure Health Checks](#6-infrastructure-health-checks)
7. [Integration Health Checks](#7-integration-health-checks)
8. [Security Health Checks](#8-security-health-checks)
9. [Automated Health Monitoring](#9-automated-health-monitoring)

---

## 1. Introduction

### 1.1 Purpose

This document provides comprehensive procedures for conducting systematic health checks across all components of the Smart Distribution E-Commerce Platform. These procedures ensure proactive identification of potential issues before they impact customers.

### 1.2 Scope

Health checks covered in this document:
- Website and frontend components
- Application services and APIs
- Database systems
- Infrastructure and servers
- Third-party integrations
- Security posture

### 1.3 Health Check Levels

| Level | Frequency | Depth | Audience |
|-------|-----------|-------|----------|
| **L1 - Basic** | Every 5 minutes | Automated | Monitoring systems |
| **L2 - Standard** | Every hour | Automated + Quick manual | Operations team |
| **L3 - Comprehensive** | Daily | Detailed analysis | L2 Support |
| **L4 - Deep Diagnostic** | Weekly/On-demand | Full system review | L3 Support |

---

## 2. Health Check Overview

### 2.1 Health Score Methodology

Each component is rated on a scale of 0-100:

| Score | Status | Description | Action |
|-------|--------|-------------|--------|
| 90-100 | Healthy | All metrics normal | Continue monitoring |
| 70-89 | Warning | Minor issues detected | Investigate within 24h |
| 50-69 | Degraded | Performance impacted | Investigate within 4h |
| 0-49 | Critical | Service affected | Immediate action |

### 2.2 Health Check Dashboard

Access: https://grafana.smartdistributionbd.com/d/system-health

#### Component Overview

| Component | Weight | Current Score | Status | Last Check |
|-----------|--------|---------------|--------|------------|
| Website | 25% | | | |
| API Services | 25% | | | |
| Database | 20% | | | |
| Infrastructure | 15% | | | |
| Integrations | 10% | | | |
| Security | 5% | | | |
| **Overall** | 100% | | | |

---

## 3. Website Health Checks

### 3.1 Basic Website Health Check

**Frequency:** Every 5 minutes (automated)
**Tool:** Uptime monitoring + curl/wget

#### Automated Checks

```bash
#!/bin/bash
# website_health_check.sh

URL="https://shop.smartdistributionbd.com"
HEALTH_ENDPOINT="$URL/api/health"

# Check 1: HTTP Response
echo "=== Check 1: HTTP Response ==="
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" $URL)
if [ "$HTTP_CODE" -eq 200 ]; then
    echo "✓ HTTP 200 OK"
else
    echo "✗ HTTP $HTTP_CODE - ALERT!"
fi

# Check 2: Response Time
echo "=== Check 2: Response Time ==="
RESPONSE_TIME=$(curl -s -o /dev/null -w "%{time_total}" $URL)
echo "Response time: ${RESPONSE_TIME}s"
if (( $(echo "$RESPONSE_TIME < 3.0" | bc -l) )); then
    echo "✓ Response time acceptable"
else
    echo "✗ Response time too slow"
fi

# Check 3: SSL Certificate
echo "=== Check 3: SSL Certificate ==="
EXPIRY=$(echo | openssl s_client -servername shop.smartdistributionbd.com -connect shop.smartdistributionbd.com:443 2>/dev/null | openssl x509 -noout -dates | grep notAfter | cut -d= -f2)
echo "Certificate expires: $EXPIRY"

# Check 4: Health Endpoint
echo "=== Check 4: Health Endpoint ==="
HEALTH_RESPONSE=$(curl -s $HEALTH_ENDPOINT)
echo "Health check response: $HEALTH_RESPONSE"
```

#### Check Results

| # | Check | Target | Actual | Status |
|---|-------|--------|--------|--------|
| 1 | HTTP Status Code | 200 | | |
| 2 | Response Time | < 3s | | |
| 3 | SSL Validity | > 30 days | | |
| 4 | Health Endpoint | `{"status":"ok"}` | | |
| 5 | Content Check | "Smart Distribution" present | | |

### 3.2 Comprehensive Website Health Check

**Frequency:** Daily
**Duration:** 15 minutes

#### Page Performance Checks

| Page | Load Time Target | Mobile Score | Desktop Score | Status |
|------|------------------|--------------|---------------|--------|
| Homepage | < 3s | > 90 | > 90 | ☐ |
| Product Listing | < 3s | > 85 | > 90 | ☐ |
| Product Detail | < 3s | > 85 | > 90 | ☐ |
| Cart | < 2s | > 90 | > 95 | ☐ |
| Checkout | < 3s | > 85 | > 90 | ☐ |
| Account | < 2s | > 90 | > 95 | ☐ |

#### Functionality Tests

| # | Test Scenario | Steps | Expected Result | Status |
|---|---------------|-------|-----------------|--------|
| 1 | User Registration | 1. Click Register<br>2. Fill form<br>3. Submit | Account created, email sent | ☐ |
| 2 | Product Search | 1. Enter search term<br>2. Submit | Relevant results displayed | ☐ |
| 3 | Add to Cart | 1. Navigate to product<br>2. Click Add to Cart | Item added, cart updated | ☐ |
| 4 | Checkout Flow | 1. Cart → Checkout<br>2. Fill shipping<br>3. Payment | Order placed successfully | ☐ |
| 5 | Order Tracking | 1. Go to orders<br>2. Click track | Tracking info displayed | ☐ |

---

## 4. Application Health Checks

### 4.1 API Health Checks

**Endpoint:** https://api.smartdistributionbd.com/health

#### API Response Verification

```bash
#!/bin/bash
# api_health_check.sh

BASE_URL="https://api.smartdistributionbd.com"

# Check critical endpoints
endpoints=(
    "/health"
    "/api/v1/products"
    "/api/v1/categories"
    "/api/v1/cart"
    "/api/v1/orders"
    "/api/v1/auth/verify"
)

echo "=== API Health Check ==="
for endpoint in "${endpoints[@]}"; do
    url="$BASE_URL$endpoint"
    start_time=$(date +%s%N)
    response=$(curl -s -w "\n%{http_code}" "$url")
    end_time=$(date +%s%N)
    
    http_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | sed '$d')
    duration=$(( (end_time - start_time) / 1000000 ))
    
    echo "Endpoint: $endpoint"
    echo "  Status: $http_code"
    echo "  Response time: ${duration}ms"
    echo "  Response: $body"
    echo ""
done
```

#### API Health Metrics

| Endpoint | Target RPS | Avg Latency | Error Rate | Status |
|----------|------------|-------------|------------|--------|
| /health | - | < 100ms | 0% | |
| /products | 100 | < 200ms | < 1% | |
| /orders | 50 | < 300ms | < 1% | |
| /auth | 200 | < 150ms | < 0.5% | |
| /payment | 30 | < 500ms | < 1% | |

### 4.2 Odoo Backend Health Checks

#### Service Status

| Service | Check Command | Expected Status | Actual | Status |
|---------|---------------|-----------------|--------|--------|
| Odoo Service | `systemctl status odoo` | active (running) | | ☐ |
| Worker Processes | `ps aux | grep odoo` | 4+ workers | | ☐ |
| Queue Workers | Flower dashboard | All active | | ☐ |
| Cron Jobs | Odoo Scheduled Actions | Running on time | | ☐ |

#### Backend Functionality

| # | Check | Method | Expected | Status |
|---|-------|--------|----------|--------|
| 1 | Login functionality | Manual test | Successful | ☐ |
| 2 | Product search | Test query | Results in < 2s | ☐ |
| 3 | Order creation | Test order | Created successfully | ☐ |
| 4 | Report generation | Run report | Generated in < 30s | ☐ |
| 5 | Export functionality | Test export | File generated | ☐ |

---

## 5. Database Health Checks

### 5.1 PostgreSQL Health Checks

#### Connection Health

```sql
-- Check 1: Active connections
SELECT 
    count(*) as total_connections,
    count(*) FILTER (WHERE state = 'active') as active,
    count(*) FILTER (WHERE state = 'idle') as idle,
    count(*) FILTER (WHERE state = 'idle in transaction') as idle_in_transaction
FROM pg_stat_activity;

-- Check 2: Connection pool status
SELECT 
    pool_mode,
    max_client_conn,
    current_connections,
    paused
FROM pgbouncer.stats;

-- Check 3: Replication lag
SELECT 
    extract(epoch from (now() - pg_last_xact_replay_timestamp())) AS lag_seconds
FROM pg_stat_wal_receiver;
```

#### Performance Metrics

| Metric | Query | Healthy Range | Current | Status |
|--------|-------|---------------|---------|--------|
| Active connections | Above | < max_connections (100) | | |
| Replication lag | Above | < 5 seconds | | |
| Cache hit ratio | `SELECT sum(blks_hit)/(sum(blks_hit)+sum(blks_read)) FROM pg_statio_user_tables` | > 99% | | |
| Transaction rate | `SELECT xact_commit+xact_rollback FROM pg_stat_database` | Trending | | |
| Lock waits | `SELECT count(*) FROM pg_locks WHERE NOT granted` | 0 | | |
| Long-running queries | See below | < 5 minutes | | |

```sql
-- Long-running queries
SELECT 
    pid,
    now() - query_start AS duration,
    state,
    left(query, 100) AS query_snippet
FROM pg_stat_activity
WHERE state != 'idle'
AND query_start < now() - interval '5 minutes'
ORDER BY duration DESC;
```

### 5.2 Database Storage Health

| Check | Query/Command | Warning Threshold | Critical Threshold | Status |
|-------|---------------|-------------------|-------------------|--------|
| Database size | `SELECT pg_size_pretty(pg_database_size('smart_dist'))` | > 100GB | > 150GB | |
| Table bloat | pgstattuple extension | > 20% | > 40% | |
| Index bloat | pgstattuple extension | > 30% | > 50% | |
| WAL archive | `du -sh /var/lib/postgresql/archive` | > 50GB | > 100GB | |
| Temp files | `SELECT * FROM pg_stat_database` | > 10GB | > 50GB | |

### 5.3 Redis Health Checks

```bash
#!/bin/bash
# redis_health_check.sh

REDIS_HOST="localhost"
REDIS_PORT="6379"

echo "=== Redis Health Check ==="

# Check 1: Connectivity
echo "--- Check 1: Connectivity ---"
redis-cli -h $REDIS_HOST -p $REDIS_PORT PING

# Check 2: Memory usage
echo "--- Check 2: Memory Usage ---"
redis-cli -h $REDIS_HOST -p $REDIS_PORT INFO memory | grep used_memory_human

# Check 3: Connected clients
echo "--- Check 3: Connected Clients ---"
redis-cli -h $REDIS_HOST -p $REDIS_PORT INFO clients | grep connected_clients

# Check 4: Hit rate
echo "--- Check 4: Cache Hit Rate ---"
redis-cli -h $REDIS_HOST -p $REDIS_PORT INFO stats | grep -E "keyspace_hits|keyspace_misses"

# Check 5: Slow log
echo "--- Check 5: Slow Log ---"
redis-cli -h $REDIS_HOST -p $REDIS_PORT SLOWLOG LEN
```

| Metric | Target | Current | Status |
|--------|--------|---------|--------|
| Connectivity | PONG | | |
| Memory usage | < 80% | | |
| Connected clients | < 1000 | | |
| Hit rate | > 85% | | |
| Slow queries (last hour) | 0 | | |

---

## 6. Infrastructure Health Checks

### 6.1 Server Health Checks

#### CPU and Memory

```bash
#!/bin/bash
# server_health_check.sh

echo "=== Server Health Check ==="

# CPU Usage
echo "--- CPU Usage ---"
CPU_USAGE=$(top -bn1 | grep "Cpu(s)" | awk '{print $2}' | cut -d'%' -f1)
echo "CPU Usage: ${CPU_USAGE}%"

# Memory Usage
echo "--- Memory Usage ---"
free -h

# Disk Usage
echo "--- Disk Usage ---"
df -h | grep -E '^/dev'

# Load Average
echo "--- Load Average ---"
uptime

# Top Processes
echo "--- Top 5 CPU Processes ---"
ps aux --sort=-%cpu | head -6

echo "--- Top 5 Memory Processes ---"
ps aux --sort=-%mem | head -6
```

| Resource | Warning | Critical | Current | Status |
|----------|---------|----------|---------|--------|
| CPU Usage | > 70% | > 90% | | |
| Memory Usage | > 80% | > 95% | | |
| Disk Usage | > 80% | > 90% | | |
| Load Average | > 4 | > 8 | | |
| Inode Usage | > 80% | > 90% | | |

### 6.2 Network Health Checks

| # | Check | Command | Expected | Status |
|---|-------|---------|----------|--------|
| 1 | Internet connectivity | `ping 8.8.8.8` | < 50ms | ☐ |
| 2 | DNS resolution | `nslookup shop.smartdistributionbd.com` | Resolves | ☐ |
| 3 | CDN connectivity | `ping cdn.smartdistributionbd.com` | < 30ms | ☐ |
| 4 | Database connectivity | `telnet db-host 5432` | Connected | ☐ |
| 5 | Redis connectivity | `telnet redis-host 6379` | Connected | ☐ |
| 6 | Load balancer health | `curl -I lb-host/health` | HTTP 200 | ☐ |

### 6.3 Kubernetes Health Checks

```bash
#!/bin/bash
# k8s_health_check.sh

NAMESPACE="production"

echo "=== Kubernetes Health Check ==="

# Check 1: Node status
echo "--- Node Status ---"
kubectl get nodes

# Check 2: Pod status
echo "--- Pod Status ---"
kubectl get pods -n $NAMESPACE

# Check 3: Resource usage
echo "--- Resource Usage ---"
kubectl top nodes
kubectl top pods -n $NAMESPACE

# Check 4: Events
echo "--- Recent Events ---"
kubectl get events -n $NAMESPACE --sort-by='.lastTimestamp' | tail -20

# Check 5: Persistent volumes
echo "--- PVC Status ---"
kubectl get pvc -n $NAMESPACE
```

| Component | Check | Expected | Status |
|-----------|-------|----------|--------|
| Nodes | All Ready | 3+ nodes | |
| Pods | Running | 100% | |
| CPU (cluster) | Usage | < 70% | |
| Memory (cluster) | Usage | < 80% | |
| PVCs | Bound | 100% | |

---

## 7. Integration Health Checks

### 7.1 Payment Gateway Health

| Gateway | Check Type | Endpoint | Expected Response | Status |
|---------|-----------|----------|-------------------|--------|
| SSLCommerz | Status Page | status.sslcommerz.com | Operational | ☐ |
| bKash | API Health | /health | Active | ☐ |
| Nagad | API Health | /health | Active | ☐ |

#### Payment Flow Test

| # | Test Scenario | Amount | Expected Result | Status |
|---|---------------|--------|-----------------|--------|
| 1 | SSLCommerz test payment | BDT 10 | Success, callback received | ☐ |
| 2 | bKash test payment | BDT 10 | Success, callback received | ☐ |
| 3 | Nagad test payment | BDT 10 | Success, callback received | ☐ |
| 4 | Webhook processing | N/A | Webhook logged and processed | ☐ |

### 7.2 Courier Integration Health

| Courier | API Status | Response Time | Last 24h Success Rate | Status |
|---------|-----------|---------------|----------------------|--------|
| Pathao | | < 2s | > 99% | |
| Redx | | < 2s | > 99% | |

### 7.3 Marketplace Integration Health

| Marketplace | Product Sync | Order Sync | Inventory Sync | Status |
|-------------|--------------|------------|----------------|--------|
| Rokomari | | | | ☐ |
| Foodpanda | | | | ☐ |
| Othoba | | | | ☐ |
| Chaldal | | | | ☐ |

---

## 8. Security Health Checks

### 8.1 Access Control Health

| # | Check | Method | Expected | Status |
|---|-------|--------|----------|--------|
| 1 | Failed login attempts | Kibana | < 10/hour | ☐ |
| 2 | Active admin sessions | Odoo | Review list | ☐ |
| 3 | API key usage | Logs | No anomalies | ☐ |
| 4 | Privileged command usage | Audit logs | Reviewed | ☐ |

### 8.2 Vulnerability Status

| Scan Type | Last Scan | Critical | High | Medium | Status |
|-----------|-----------|----------|------|--------|--------|
| Infrastructure | | 0 | 0 | < 5 | ☐ |
| Application | | 0 | 0 | < 5 | ☐ |
| Dependencies | | 0 | 0 | < 10 | ☐ |
| Containers | | 0 | 0 | < 5 | ☐ |

### 8.3 SSL/TLS Health

| Endpoint | Grade | Protocol | Cipher Strength | Expiry | Status |
|----------|-------|----------|-----------------|--------|--------|
| shop.smartdistributionbd.com | A+ | TLS 1.3 | Strong | > 30d | |
| api.smartdistributionbd.com | A+ | TLS 1.3 | Strong | > 30d | |
| erp.smartdistributionbd.com | A+ | TLS 1.3 | Strong | > 30d | |

---

## 9. Automated Health Monitoring

### 9.1 Monitoring Stack Configuration

| Tool | Purpose | Check Frequency | Alert Threshold |
|------|---------|-----------------|-----------------|
| Prometheus | Metrics collection | 15s | - |
| Grafana | Visualization | Real-time | - |
| AlertManager | Alert routing | Real-time | - |
| PagerDuty | Incident management | Real-time | - |
| Uptime Robot | External uptime | 5 min | 2 failures |

### 9.2 Automated Health Check Scripts

```yaml
# Kubernetes CronJob for automated health checks
apiVersion: batch/v1
kind: CronJob
metadata:
  name: automated-health-check
spec:
  schedule: "*/5 * * * *"  # Every 5 minutes
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: health-check
            image: smartdist/health-checker:latest
            env:
            - name: ALERT_WEBHOOK
              value: "https://alerts.smartdistributionbd.com/webhook"
            command:
            - /bin/sh
            - -c
            - |
              /app/run_health_checks.sh && \
              curl -X POST $ALERT_WEBHOOK \
                -H "Content-Type: application/json" \
                -d @/tmp/health_report.json
          restartPolicy: OnFailure
```

### 9.3 Health Check Alert Rules

```yaml
# Prometheus Alert Rules
groups:
- name: health_checks
  rules:
  - alert: WebsiteDown
    expr: up{job="website"} == 0
    for: 1m
    labels:
      severity: critical
    annotations:
      summary: "Website is down"
      
  - alert: HighResponseTime
    expr: histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m])) > 5
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "High response time detected"
      
  - alert: DatabaseConnectionsHigh
    expr: pg_stat_activity_count > 80
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "Database connections approaching limit"
      
  - alert: RedisMemoryHigh
    expr: redis_memory_used_bytes / redis_memory_max_bytes > 0.8
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "Redis memory usage high"
```

### 9.4 Health Report Template

```json
{
  "timestamp": "2026-02-08T10:00:00Z",
  "overall_health_score": 95,
  "status": "HEALTHY",
  "components": [
    {
      "name": "Website",
      "score": 98,
      "status": "HEALTHY",
      "checks": [
        {"name": "HTTP Status", "passed": true, "value": "200"},
        {"name": "Response Time", "passed": true, "value": "1.2s"},
        {"name": "SSL Validity", "passed": true, "value": "45 days"}
      ]
    },
    {
      "name": "Database",
      "score": 92,
      "status": "HEALTHY",
      "checks": [
        {"name": "Connections", "passed": true, "value": "45/100"},
        {"name": "Replication Lag", "passed": true, "value": "0.5s"},
        {"name": "Cache Hit Ratio", "passed": true, "value": "99.2%"}
      ]
    }
  ]
}
```

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026

---
*End of System Health Check Procedures*
