# Weekly Maintenance Tasks
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-004-WMT |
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
| 1.0 | Feb 8, 2026 | Ops Lead | Complete weekly tasks | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Sunday Maintenance Tasks](#2-sunday-maintenance-tasks)
3. [Monday Maintenance Tasks](#3-monday-maintenance-tasks)
4. [Tuesday Maintenance Tasks](#4-tuesday-maintenance-tasks)
5. [Wednesday Maintenance Tasks](#5-wednesday-maintenance-tasks)
6. [Thursday Maintenance Tasks](#6-thursday-maintenance-tasks)
7. [Weekend Maintenance Tasks](#7-weekend-maintenance-tasks)
8. [Weekly Reporting](#8-weekly-reporting)

---

## 1. Introduction

### 1.1 Purpose

This document outlines the weekly maintenance tasks required to maintain optimal performance, security, and reliability of the Smart Distribution E-Commerce Platform.

### 1.2 Schedule Overview

| Day | Primary Focus | Time Window | Duration |
|-----|--------------|-------------|----------|
| Sunday | Security & Patches | 02:00 - 04:00 | 2 hours |
| Monday | Performance Review | 09:00 - 12:00 | 3 hours |
| Tuesday | Data Maintenance | 14:00 - 16:00 | 2 hours |
| Wednesday | Database Maintenance | 02:00 - 03:00 | 1 hour |
| Thursday | Integration Review | 10:00 - 12:00 | 2 hours |
| Saturday | Major Releases | 01:00 - 05:00 | 4 hours |

### 1.3 Task Priority Levels

| Priority | Description | Response Required |
|----------|-------------|-------------------|
| **P1 - Critical** | Must be completed as scheduled | Yes - No deferral |
| **P2 - High** | Should be completed weekly | Yes - Can defer 1 day |
| **P3 - Medium** | Important but flexible | Yes - Can defer to weekend |
| **P4 - Low** | Nice to have | No - Optional |

---

## 2. Sunday Maintenance Tasks

### Security Updates and Patch Management

**Scheduled Window:** 02:00 - 04:00 (Low traffic period)
**Duration:** 2 hours
**Team:** Infrastructure + Security

#### Pre-Maintenance Checklist (T-24 hours)

| # | Task | Responsible | Status | Notes |
|---|------|-------------|--------|-------|
| 1 | Announce maintenance window | Operations Manager | ☐ | Email + Status page |
| 2 | Verify backup completion | DBA | ☐ | Last backup: ____ |
| 3 | Prepare rollback plan | Infrastructure | ☐ | Documented |
| 4 | Review pending patches | Security | ☐ | List prepared |
| 5 | Notify on-call team | Operations | ☐ | Confirmed |
| 6 | Enable maintenance page (if needed) | DevOps | ☐ | Tested |

#### Security Patch Procedures

##### 2.1 Operating System Updates

```bash
# Task: Apply OS security patches
# Priority: P1 - Critical
# Duration: 30 minutes

# Step 1: Check for available updates
sudo apt update
sudo apt list --upgradable

# Step 2: Review security advisories
# - Check Ubuntu Security Notices (USN)
# - Review CVSS scores
# - Prioritize critical/high vulnerabilities

# Step 3: Apply security patches only
sudo apt upgrade -y

# Step 4: Verify services after update
sudo systemctl status odoo
sudo systemctl status postgresql
sudo systemctl status nginx

# Step 5: Document applied patches
# Log to: /var/log/maintenance/security-updates-YYYY-MM-DD.log
```

| # | Step | Verification | Status |
|---|------|--------------|--------|
| 1 | Check available updates | List generated | ☐ |
| 2 | Review security advisories | High/Critical identified | ☐ |
| 3 | Create snapshot | AWS snapshot created | ☐ |
| 4 | Apply patches | Installation completed | ☐ |
| 5 | Reboot if required | System restarted | ☐ |
| 6 | Verify services | All services running | ☐ |
| 7 | Run smoke tests | Basic functionality OK | ☐ |
| 8 | Document changes | Log file updated | ☐ |

##### 2.2 SSL Certificate Review

| # | Task | Tool/Command | Expected Result | Status |
|---|------|--------------|-----------------|--------|
| 1 | Check certificate expiry | `openssl s_client` | All > 30 days | ☐ |
| 2 | Review certificate chain | SSL Labs | Grade A+ | ☐ |
| 3 | Check auto-renewal | Certbot logs | Functioning | ☐ |
| 4 | Verify intermediate certs | Browser test | No warnings | ☐ |
| 5 | Document expiry dates | Spreadsheet | Updated | ☐ |

##### 2.3 Security Scanning

| # | Scan Type | Tool | Frequency | Status |
|---|-----------|------|-----------|--------|
| 1 | Vulnerability scan | OpenVAS/Trivy | Weekly | ☐ |
| 2 | Dependency audit | npm audit / safety | Weekly | ☐ |
| 3 | Container scan | Trivy/Clair | Weekly | ☐ |
| 4 | Secrets scan | GitLeaks | Weekly | ☐ |
| 5 | Compliance check | CIS Benchmarks | Monthly | ☐ |

#### Post-Maintenance Verification

| # | Verification Task | Expected Result | Status |
|---|-------------------|-----------------|--------|
| 1 | Website accessibility | HTTP 200, < 3s | ☐ |
| 2 | Checkout flow test | Successful payment | ☐ |
| 3 | API health check | All endpoints OK | ☐ |
| 4 | Database connectivity | Connection successful | ☐ |
| 5 | SSL certificate valid | No warnings | ☐ |
| 6 | Send completion notification | Stakeholders notified | ☐ |

---

## 3. Monday Maintenance Tasks

### Performance Review and Optimization

**Scheduled Window:** 09:00 - 12:00
**Duration:** 3 hours
**Team:** Operations + Development

#### 3.1 Weekly Performance Review

| # | Metric | Source | Analysis Action | Status |
|---|--------|--------|-----------------|--------|
| 1 | Page load times | GTMetrix/PageSpeed | Identify slow pages | ☐ |
| 2 | API response times | APM Dashboard | Review p95/p99 | ☐ |
| 3 | Database query performance | pg_stat_statements | Find slow queries | ☐ |
| 4 | Error rates | Kibana/Sentry | Review error trends | ☐ |
| 5 | Cache hit rates | Redis Dashboard | Optimize if < 85% | ☐ |
| 6 | Resource utilization | Grafana | Capacity planning | ☐ |
| 7 | CDN performance | CloudFlare Analytics | Review cache ratio | ☐ |
| 8 | Mobile performance | Lighthouse | Score should be > 90 | ☐ |

#### 3.2 Performance Optimization Tasks

##### Database Optimization

```sql
-- Task: Identify and optimize slow queries
-- Priority: P2 - High
-- Duration: 1 hour

-- Step 1: Get top 10 slowest queries
SELECT 
    query,
    calls,
    total_time,
    mean_time,
    rows
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;

-- Step 2: Check for missing indexes
SELECT 
    schemaname,
    tablename,
    attname AS column,
    n_tup_read,
    n_tup_fetch
FROM pg_stats
WHERE schemaname = 'public'
ORDER BY n_tup_read DESC;

-- Step 3: Analyze tables with high activity
ANALYZE product_template;
ANALYZE sale_order;
ANALYZE stock_move;
```

| # | Optimization Task | Priority | Status | Notes |
|---|-------------------|----------|--------|-------|
| 1 | Add missing indexes | P2 | ☐ | |
| 2 | Update table statistics | P2 | ☐ | |
| 3 | Archive old data | P3 | ☐ | |
| 4 | Review and optimize slow queries | P2 | ☐ | |
| 5 | Check for table bloat | P3 | ☐ | |
| 6 | Vacuum analyze tables | P2 | ☐ | |

##### Application Optimization

| # | Task | Verification | Status |
|---|------|--------------|--------|
| 1 | Review error logs | < 100 errors/week | ☐ |
| 2 | Check memory leaks | Stable memory usage | ☐ |
| 3 | Review worker processes | Optimal count | ☐ |
| 4 | Optimize static assets | Minified & compressed | ☐ |
| 5 | Review API endpoints | Response time < 200ms | ☐ |

#### 3.3 Capacity Planning Review

| Resource | Current Usage | Trend | Action Required | Status |
|----------|--------------|-------|-----------------|--------|
| CPU | ___% | ↑↓→ | | ☐ |
| Memory | ___% | ↑↓→ | | ☐ |
| Disk | ___% | ↑↓→ | | ☐ |
| Database | ___GB | ↑↓→ | | ☐ |
| Bandwidth | ___Mbps | ↑↓→ | | ☐ |

---

## 4. Tuesday Maintenance Tasks

### Data Maintenance and Cleanup

**Scheduled Window:** 14:00 - 16:00
**Duration:** 2 hours
**Team:** Database Administrator

#### 4.1 Data Cleanup Tasks

| # | Cleanup Task | Target Tables | Records to Purge | Status |
|---|--------------|---------------|------------------|--------|
| 1 | Session cleanup | ir_session | > 7 days old | ☐ |
| 2 | Log rotation | Various logs | Per retention policy | ☐ |
| 3 | Temp file cleanup | /tmp, /var/tmp | > 24 hours old | ☐ |
| 4 | Cache cleanup | Redis | Expired keys only | ☐ |
| 5 | Email queue cleanup | mail_mail | Sent > 30 days | ☐ |
| 6 | Failed job cleanup | celery_taskmeta | > 7 days old | ☐ |
| 7 | Audit log archiving | audit_logs | > 90 days old | ☐ |
| 8 | Old export cleanup | ir_attachment | Temporary exports | ☐ |

#### 4.2 Data Quality Checks

```sql
-- Task: Data integrity verification
-- Priority: P2 - High
-- Duration: 45 minutes

-- Check 1: Orphaned records
SELECT COUNT(*) FROM sale_order_line 
WHERE order_id NOT IN (SELECT id FROM sale_order);

-- Check 2: Negative inventory
SELECT product_id, quantity 
FROM stock_quant 
WHERE quantity < 0;

-- Check 3: Duplicate customers
SELECT email, COUNT(*) 
FROM res_partner 
GROUP BY email 
HAVING COUNT(*) > 1;

-- Check 4: Price inconsistencies
SELECT pt.name, pl.price_unit
FROM product_template pt
JOIN product_product pp ON pt.id = pp.product_tmpl_id
JOIN product_pricelist_item pl ON pt.id = pl.product_tmpl_id
WHERE pl.price_unit <= 0;
```

| # | Data Quality Check | Expected Result | Action if Failed | Status |
|---|-------------------|-----------------|------------------|--------|
| 1 | Orphaned records | 0 | Investigate and fix | ☐ |
| 2 | Negative inventory | 0 | Adjust inventory | ☐ |
| 3 | Duplicate customers | 0 | Merge duplicates | ☐ |
| 4 | Price inconsistencies | 0 | Correct pricing | ☐ |
| 5 | Unmatched payments | 0 | Reconcile | ☐ |
| 6 | Failed webhooks | < 10 | Retry failed | ☐ |

#### 4.3 Backup Verification

| # | Task | Method | Expected Result | Status |
|---|------|--------|-----------------|--------|
| 1 | Verify backup integrity | Checksum | Match | ☐ |
| 2 | Test restore process | Staging restore | Successful | ☐ |
| 3 | Review backup logs | Log analysis | No errors | ☐ |
| 4 | Check backup storage | Capacity check | < 80% full | ☐ |
| 5 | Update backup documentation | Documentation | Current | ☐ |

---

## 5. Wednesday Maintenance Tasks

### Database Maintenance

**Scheduled Window:** 02:00 - 03:00 (Low traffic)
**Duration:** 1 hour
**Team:** Database Administrator

#### Pre-Maintenance (T-1 hour)

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Announce maintenance window | ☐ | |
| 2 | Verify backup completion | ☐ | |
| 3 | Notify stakeholders | ☐ | |

#### 5.1 Database Maintenance Procedures

##### Routine Maintenance

```sql
-- Task: PostgreSQL routine maintenance
-- Priority: P1 - Critical
-- Duration: 45 minutes

-- Step 1: Vacuum and analyze
VACUUM ANALYZE;

-- Step 2: Vacuum specific large tables
VACUUM ANALYZE sale_order;
VACUUM ANALYZE stock_move;
VACUUM ANALYZE account_move;

-- Step 3: Update table statistics
ANALYZE VERBOSE;

-- Step 4: Check for bloated indexes
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC
LIMIT 20;
```

| # | Maintenance Task | Duration | Status | Notes |
|---|------------------|----------|--------|-------|
| 1 | VACUUM ANALYZE | 20 min | ☐ | |
| 2 | Reindex tables (if needed) | 15 min | ☐ | |
| 3 | Update statistics | 10 min | ☐ | |
| 4 | Check replication lag | 5 min | ☐ | |
| 5 | Review connection pool | 5 min | ☐ | |
| 6 | Verify autovacuum settings | 5 min | ☐ | |

#### 5.2 Index Maintenance

| # | Task | Command | Status |
|---|------|---------|--------|
| 1 | Check index bloat | pgstattuple | ☐ |
| 2 | Reindex if bloat > 30% | REINDEX | ☐ |
| 3 | Update index statistics | ANALYZE | ☐ |
| 4 | Verify query plans | EXPLAIN ANALYZE | ☐ |

#### Post-Maintenance

| # | Task | Status |
|---|------|--------|
| 1 | Verify database connectivity | ☐ |
| 2 | Check application logs | ☐ |
| 3 | Run smoke tests | ☐ |
| 4 | Send completion notification | ☐ |

---

## 6. Thursday Maintenance Tasks

### Integration Review and Testing

**Scheduled Window:** 10:00 - 12:00
**Duration:** 2 hours
**Team:** Integration Team

#### 6.1 Integration Health Check

| Integration | API Endpoint | Status Check | Last 7 Days Success Rate | Status |
|-------------|--------------|--------------|--------------------------|--------|
| Rokomari | /api/products | ☐ | ___% | |
| Foodpanda | /api/orders | ☐ | ___% | |
| Othoba | /api/inventory | ☐ | ___% | |
| Chaldal | /api/products | ☐ | ___% | |
| Pathao | /api/shipments | ☐ | ___% | |
| Redx | /api/deliveries | ☐ | ___% | |
| bKash | /api/payments | ☐ | ___% | |
| Nagad | /api/payments | ☐ | ___% | |
| SSLCommerz | /api/transactions | ☐ | ___% | |
| SMS Gateway | /api/sms | ☐ | ___% | |

#### 6.2 Integration Testing

| # | Test Scenario | Expected Result | Status | Notes |
|---|---------------|-----------------|--------|-------|
| 1 | Product sync to marketplaces | Sync within 15 min | ☐ | |
| 2 | Order import from marketplaces | Import successful | ☐ | |
| 3 | Inventory update propagation | All channels updated | ☐ | |
| 4 | Payment webhook processing | Webhook handled | ☐ | |
| 5 | Shipping label generation | Label created | ☐ | |
| 6 | Tracking update sync | Status updated | ☐ | |
| 7 | Failed webhook retry | Retry successful | ☐ | |
| 8 | API rate limit monitoring | No rate limit hits | ☐ | |

#### 6.3 Credential Review

| Integration | Credential Type | Expiry Check | Rotation Due | Status |
|-------------|-----------------|--------------|--------------|--------|
| All | API Keys | ☐ | | |
| All | OAuth Tokens | ☐ | | |
| All | Webhook Secrets | ☐ | | |
| Database | DB Passwords | ☐ | | |
| Servers | SSH Keys | ☐ | | |

---

## 7. Weekend Maintenance Tasks

### Saturday - Major Releases

**Scheduled Window:** 01:00 - 05:00
**Duration:** 4 hours
**Team:** DevOps + Development + QA

#### Pre-Release Checklist

| # | Task | Responsible | Status |
|---|------|-------------|--------|
| 1 | Release notes finalized | Product | ☐ |
| 2 | All tests passing | QA | ☐ |
| 3 | Security scan clear | Security | ☐ |
| 4 | Database migration scripts ready | DBA | ☐ |
| 5 | Rollback plan documented | DevOps | ☐ |
| 6 | Staging validation complete | QA | ☐ |
| 7 | Stakeholder approval received | Management | ☐ |
| 8 | Support team briefed | Operations | ☐ |

#### Release Execution

Follow detailed procedures in: `10_Deployment_Release/10.1.4_Deployment_Procedures_Step_by_Step.md`

### Sunday - Extended Monitoring

| # | Task | Frequency | Status |
|---|------|-----------|--------|
| 1 | Extended system monitoring | Every 2 hours | ☐ |
| 2 | Post-release issue tracking | Continuous | ☐ |
| 3 | Performance baseline comparison | Once | ☐ |
| 4 | User feedback monitoring | Every 4 hours | ☐ |
| 5 | Error log review | Every 4 hours | ☐ |

---

## 8. Weekly Reporting

### 8.1 Weekly Operations Report Template

**Report Period:** ____/____/______ to ____/____/______
**Report Date:** ____/____/______
**Prepared By:** _______________________

#### Executive Summary

| Metric | This Week | Last Week | Change |
|--------|-----------|-----------|--------|
| System Uptime | ___% | ___% | |
| Total Orders | | | |
| Revenue (BDT) | | | |
| Average Response Time | | | |
| Error Rate | | | |
| Open Incidents | | | |

#### Maintenance Activities Completed

| Date | Activity | Duration | Status | Notes |
|------|----------|----------|--------|-------|
| | | | | |

#### Issues and Escalations

| Issue ID | Description | Severity | Status | Resolution |
|----------|-------------|----------|--------|------------|
| | | | | |

#### Planned Maintenance Next Week

| Date | Activity | Impact | Duration | Status |
|------|----------|--------|----------|--------|
| | | | | |

#### Recommendations

1. 
2. 
3. 

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026

---
*End of Weekly Maintenance Tasks*
