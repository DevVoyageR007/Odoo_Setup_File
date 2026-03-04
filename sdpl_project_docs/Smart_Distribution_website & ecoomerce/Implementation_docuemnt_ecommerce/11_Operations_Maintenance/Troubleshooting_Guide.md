# Troubleshooting Guide
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-013-TSG |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Support Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Support Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Support Lead | Complete guide | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Troubleshooting Methodology](#2-troubleshooting-methodology)
3. [System-Wide Issues](#3-system-wide-issues)
4. [Website Issues](#4-website-issues)
5. [Application Issues](#5-application-issues)
6. [Database Issues](#6-database-issues)
7. [Integration Issues](#7-integration-issues)
8. [Performance Issues](#8-performance-issues)
9. [Diagnostic Commands](#9-diagnostic-commands)

---

## 1. Introduction

### 1.1 Purpose

This guide provides systematic troubleshooting procedures for resolving issues across the Smart Distribution E-Commerce Platform.

### 1.2 How to Use This Guide

1. **Identify the symptom** - Match the problem description
2. **Follow the diagnostic steps** - Work through checks systematically
3. **Apply the solution** - Implement the recommended fix
4. **Verify resolution** - Confirm the issue is resolved
5. **Document the incident** - Log actions taken

---

## 2. Troubleshooting Methodology

### 2.1 The STOP Method

| Step | Action | Purpose |
|------|--------|---------|
| **S** - Stop | Pause and assess | Prevent making it worse |
| **T** - Think | Analyze the symptoms | Identify root cause |
| **O** - Observe | Gather information | Collect diagnostic data |
| **P** - Proceed | Apply fix carefully | Resolve systematically |

### 2.2 Information Gathering Checklist

Before troubleshooting:
- [ ] When did the issue start?
- [ ] What changed recently?
- [ ] Who is affected?
- [ ] What is the error message?
- [ ] Can the issue be reproduced?
- [ ] Are there any related alerts?
- [ ] What was the last successful action?

### 2.3 Severity Assessment

| Severity | Criteria | Response Time |
|----------|----------|---------------|
| **Critical** | Site down, no orders possible | Immediate |
| **High** | Major feature broken | 1 hour |
| **Medium** | Workaround available | 4 hours |
| **Low** | Minor issue, cosmetic | 24 hours |

---

## 3. System-Wide Issues

### 3.1 Complete Website Outage

#### Symptoms
- Website returns 502/503 errors
- Cannot access any pages
- Error logs show service failures

#### Diagnostic Steps

```bash
# 1. Check service status
sudo systemctl status odoo
sudo systemctl status nginx
sudo systemctl status postgresql

# 2. Check resource usage
free -h
df -h
top -bn1 | head -20

# 3. Check error logs
sudo tail -n 100 /var/log/odoo/odoo.log
sudo tail -n 100 /var/log/nginx/error.log
sudo tail -n 50 /var/log/postgresql/postgresql-15-main.log

# 4. Check connectivity
curl -I http://localhost:8069
curl -I http://localhost:80

# 5. Check database
sudo -u postgres psql -c "SELECT 1;"
```

#### Common Solutions

| Cause | Solution |
|-------|----------|
| Service crashed | `sudo systemctl restart odoo` |
| Out of memory | Restart services, check for leaks |
| Disk full | Clear logs, expand storage |
| Database locked | Restart PostgreSQL |
| Configuration error | Restore from backup |

### 3.2 Slow System Response

#### Symptoms
- Page load times > 10 seconds
- API timeouts
- Database queries hanging

#### Diagnostic Steps

```bash
# Check CPU load
uptime
mpstat -P ALL 1 5

# Check memory
vmstat 1 10
cat /proc/meminfo | grep -E "Mem|Swap"

# Check for slow queries
sudo -u postgres psql -c "
SELECT pid, query_start, query 
FROM pg_stat_activity 
WHERE state = 'active' 
AND query_start < NOW() - INTERVAL '5 minutes';"

# Check connections
sudo -u postgres psql -c "SELECT count(*) FROM pg_stat_activity;"

# Check nginx connections
sudo ss -tuln | grep :80
sudo nginx -t
```

#### Common Solutions

| Cause | Solution |
|-------|----------|
| High CPU | Scale up, optimize queries |
| Low memory | Add RAM, restart services |
| Slow queries | Kill long queries, add indexes |
| Too many connections | Increase limit, add pooling |
| Network issues | Check routing, DNS |

---

## 4. Website Issues

### 4.1 Page Not Loading

#### Symptoms
- 404 errors
- Blank pages
- Partial content loading

#### Diagnostic Steps

```bash
# Check specific URL
curl -v https://shop.smartdistributionbd.com/page

# Check static files
curl -I https://shop.smartdistributionbd.com/static/file.css

# Check Odoo routing
sudo tail -f /var/log/odoo/odoo.log | grep 404

# Check nginx config
sudo nginx -t
sudo nginx -T | grep location

# Verify file permissions
sudo ls -la /opt/odoo/addons/
sudo ls -la /var/www/
```

#### Solutions

| Issue | Solution |
|-------|----------|
| Missing static files | Regenerate assets: `./odoo-bin -u base` |
| Wrong permissions | `sudo chown -R odoo:odoo /opt/odoo/` |
| Nginx misconfig | Fix config and reload nginx |
| Cache issues | Clear browser and server cache |
| Module error | Update or reinstall module |

### 4.2 Checkout Issues

#### Symptoms
- Cannot add to cart
- Payment fails
- Order not created

#### Diagnostic Steps

```bash
# Check payment gateway
# - SSLCommerz status page
# - bKash API health
# - Nagad API health

# Check Odoo logs
sudo grep -i "payment\|checkout\|order" /var/log/odoo/odoo.log | tail -50

# Check database locks
sudo -u postgres psql -c "
SELECT blocked_locks.pid, blocked_activity.query
FROM pg_catalog.pg_locks blocked_locks
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
WHERE NOT blocked_locks.granted;"

# Test API endpoints
curl -X POST https://api.smartdistributionbd.com/v1/orders \
  -H "Content-Type: application/json" \
  -d '{"test": true}'
```

---

## 5. Application Issues

### 5.1 Odoo Service Issues

#### Symptoms
- 502 Bad Gateway
- Workers not responding
- Timeout errors

#### Diagnostic Steps

```bash
# Check Odoo status
sudo systemctl status odoo

# Check worker processes
ps aux | grep odoo

# Check Odoo logs
sudo journalctl -u odoo -n 200 --no-pager

# Check configuration
sudo cat /etc/odoo/odoo.conf | grep -E "workers|limit"

# Test database connection
sudo -u odoo psql -h localhost -U odoo -d smart_dist -c "SELECT 1;"
```

#### Solutions

```bash
# Restart Odoo
sudo systemctl restart odoo

# Increase worker limits (if memory allows)
# Edit /etc/odoo/odoo.conf:
# workers = 8
# limit_memory_hard = 5368709120

# Clear sessions
sudo rm -rf /opt/odoo/sessions/*

# Update modules (if corruption suspected)
sudo -u odoo ./odoo-bin -c /etc/odoo/odoo.conf -u base --stop-after-init
```

### 5.2 Module Errors

#### Symptoms
- Import errors
- Module not loading
- Feature unavailable

#### Diagnostic Steps

```bash
# Check module list
sudo -u odoo ./odoo-bin -c /etc/odoo/odoo.conf --update-list --stop-after-init

# Check for syntax errors
python3 -m py_compile /opt/odoo/custom-addons/module_name/*.py

# Check dependencies
sudo -u odoo ./odoo-bin -c /etc/odoo/odoo.conf -d smart_dist -u module_name --stop-after-init

# View detailed error
sudo grep -A 20 "ModuleNotFoundError\|SyntaxError" /var/log/odoo/odoo.log | tail -50
```

---

## 6. Database Issues

### 6.1 Connection Issues

#### Symptoms
- "Connection refused" errors
- "Too many connections"
- Intermittent disconnections

#### Diagnostic Steps

```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Check connection count
sudo -u postgres psql -c "SELECT count(*) FROM pg_stat_activity;"
sudo -u postgres psql -c "SELECT max_connections;"

# Check for locks
sudo -u postgres psql -c "
SELECT pid, state, query_start, query 
FROM pg_stat_activity 
WHERE state != 'idle';"

# Check logs
sudo tail -n 100 /var/log/postgresql/postgresql-15-main.log

# Test connection from Odoo server
psql -h 10.0.2.10 -U odoo -d smart_dist -c "SELECT 1;"
```

#### Solutions

```bash
# Restart PostgreSQL (if necessary)
sudo systemctl restart postgresql

# Kill idle connections
sudo -u postgres psql -c "
SELECT pg_terminate_backend(pid) 
FROM pg_stat_activity 
WHERE state = 'idle' 
AND state_change < NOW() - INTERVAL '1 hour';"

# Increase max connections
# Edit postgresql.conf:
# max_connections = 300
# Then restart PostgreSQL

# Restart PgBouncer
sudo systemctl restart pgbouncer
```

### 6.2 Database Corruption

#### Symptoms
- "Checksum mismatch" errors
- Unexpected query results
- Cannot read tables

#### Emergency Recovery

```bash
# 1. Stop applications
sudo systemctl stop odoo

# 2. Create backup of current state
sudo -u postgres pg_dump smart_dist > /backup/emergency_dump_$(date +%Y%m%d).sql

# 3. Attempt repair
sudo -u postgres psql -d smart_dist -c "REINDEX DATABASE smart_dist;"

# 4. If repair fails, restore from backup
# See Backup_Procedures.md for restore steps

# 5. Verify data integrity
sudo -u postgres psql -d smart_dist -c "SELECT count(*) FROM sale_order;"
```

---

## 7. Integration Issues

### 7.1 Payment Gateway Failures

#### Symptoms
- Payments not processing
- Webhook errors
- Timeout on payment page

#### Diagnostic Steps

```bash
# Check payment gateway status
# Visit: https://status.sslcommerz.com
# Visit: https://status.bKash.com

# Check webhook logs
sudo grep -i "webhook\|sslcommerz\|bkash" /var/log/odoo/odoo.log | tail -100

# Test API connectivity
curl -I https://securepay.sslcommerz.com/gwprocess/v4/api.php
curl -I https://tokenized.pay.bka.sh/v1.2.0-beta/tokenized/checkout

# Check SSL certificate
openssl s_client -connect shop.smartdistributionbd.com:443 -servername shop.smartdistributionbd.com
```

#### Solutions

| Issue | Solution |
|-------|----------|
| API credentials expired | Update in Odoo configuration |
| Webhook not received | Check firewall, verify URL |
| SSL certificate error | Renew certificate |
| Network timeout | Check connectivity, retry |

### 7.2 Marketplace Sync Issues

#### Symptoms
- Products not syncing
- Orders not importing
- Inventory mismatches

#### Diagnostic Steps

```bash
# Check integration logs
sudo tail -f /var/log/odoo/odoo.log | grep -i "marketplace\|rokumari\|foodpanda"

# Check Celery workers
sudo systemctl status celery
sudo celery -A sd_ecommerce status

# Check queue depth
redis-cli LLEN celery

# Test API manually
curl -H "Authorization: Bearer TOKEN" \
  https://api.rokomari.com/v1/products
```

---

## 8. Performance Issues

### 8.1 High CPU Usage

```bash
# Find high CPU processes
top -bn1 | head -20
ps aux --sort=-%cpu | head -10

# Check Odoo workers
ps aux | grep "odoo" | grep -v grep

# Check database CPU
sudo -u postgres psql -c "
SELECT pid, usename, query 
FROM pg_stat_activity 
WHERE state = 'active';"
```

**Solutions:**
- Scale horizontally (add more workers)
- Optimize slow queries
- Add caching
- Restart services to clear memory leaks

### 8.2 High Memory Usage

```bash
# Check memory usage
free -h
vmstat -s | head -10

# Check Odoo memory
ps aux | grep odoo | awk '{sum += $6} END {print sum / 1024 " MB"}'

# Check for memory leaks
sudo pmap $(pgrep -f "odoo-bin") | tail -1
```

**Solutions:**
- Restart Odoo workers
- Reduce worker count
- Increase swap space (temporary)
- Add more RAM

### 8.3 Disk Space Issues

```bash
# Check disk usage
df -h
ncdu /

# Find large files
find / -type f -size +100M 2>/dev/null

# Check log sizes
du -sh /var/log/*
```

**Solutions:**
- Rotate and compress logs
- Clean old backups
- Clear temporary files
- Expand storage volume

---

## 9. Diagnostic Commands

### 9.1 Quick Diagnostic Script

```bash
#!/bin/bash
# quick_diagnose.sh

echo "=== SYSTEM DIAGNOSTICS ==="
echo "Date: $(date)"
echo "Hostname: $(hostname)"
echo ""

echo "--- System Resources ---"
echo "Load: $(uptime | awk -F'load average:' '{print $2}')"
echo "Memory:"
free -h
echo "Disk:"
df -h / | tail -1

echo ""
echo "--- Service Status ---"
systemctl is-active odoo && echo "Odoo: RUNNING" || echo "Odoo: STOPPED"
systemctl is-active nginx && echo "Nginx: RUNNING" || echo "Nginx: STOPPED"
systemctl is-active postgresql && echo "PostgreSQL: RUNNING" || echo "PostgreSQL: STOPPED"

echo ""
echo "--- Database ---"
sudo -u postgres psql -c "SELECT version();" 2>/dev/null || echo "PostgreSQL: NOT ACCESSIBLE"
sudo -u postgres psql -c "SELECT count(*) FROM pg_stat_activity;" 2>/dev/null | tail -3

echo ""
echo "--- Recent Errors ---"
echo "Odoo errors (last 5):"
sudo grep "ERROR" /var/log/odoo/odoo.log 2>/dev/null | tail -5 || echo "No recent errors"

echo ""
echo "--- Network ---"
ping -c 1 8.8.8.8 > /dev/null 2>&1 && echo "Internet: OK" || echo "Internet: DOWN"
curl -s -o /dev/null -w "%{http_code}" http://localhost:8069 | grep -q "200" && echo "Odoo: RESPONDING" || echo "Odoo: NOT RESPONDING"

echo ""
echo "=== END DIAGNOSTICS ==="
```

### 9.2 Log Analysis Commands

```bash
# Count errors by type
sudo grep "ERROR" /var/log/odoo/odoo.log | awk '{print $6}' | sort | uniq -c | sort -rn

# Find slow requests
sudo grep -E "werkzeug.*POST|werkzeug.*GET" /var/log/odoo/odoo.log | \
  awk '{if ($NF > 5) print $0}' | tail -20

# Track specific user activity
sudo grep "user_id.*123" /var/log/odoo/odoo.log | tail -50

# Monitor real-time
sudo tail -f /var/log/odoo/odoo.log | grep -E "ERROR|CRITICAL|WARNING"
```

---

**Document Owner:** Support Team  
**Next Review Date:** May 8, 2026

---
*End of Troubleshooting Guide*
