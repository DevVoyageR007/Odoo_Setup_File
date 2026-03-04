# OPERATIONS AND MAINTENANCE GUIDE
## Smart Distribution ERP Implementation
### OPS-001 | Phase 6: Operations Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | OPS-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Operations Engineer |
| Date | February 04, 2026 |
| Classification | Internal - Confidential |
| Target Audience | IT Operations Team, System Administrators |

---

## TABLE OF CONTENTS

1. [Operations Overview](#1-operations-overview)
2. [Daily Operations](#2-daily-operations)
3. [Weekly Operations](#3-weekly-operations)
4. [Monthly Operations](#4-monthly-operations)
5. [Maintenance Windows](#5-maintenance-windows)
6. [Incident Management](#6-incident-management)
7. [Change Management](#7-change-management)
8. [Problem Management](#8-problem-management)
9. [User Support](#9-user-support)
10. [System Optimization](#10-system-optimization)
11. [Capacity Planning](#11-capacity-planning)
12. [Appendices](#12-appendices)

---

## 1. OPERATIONS OVERVIEW

### 1.1 Purpose of Operations Guide

This Operations and Maintenance Guide (OPS-001) provides comprehensive procedures, checklists, and protocols for the day-to-day operation and maintenance of the Smart Distribution UniERP Ver 19.00 system. This document serves as the authoritative reference for the IT Operations team to ensure system availability, performance, and reliability.

**Document Objectives:**
- Establish standardized operational procedures for all team members
- Define clear escalation paths and responsibilities
- Provide quick-reference commands and scripts for common tasks
- Ensure compliance with SLAs and business continuity requirements
- Maintain system performance at 99.5% uptime target

### 1.2 System Context

**Platform Overview:**
| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| ERP Platform | Odoo Community Edition | 19.0 | Core business application |
| Database | PostgreSQL | 15.x | Primary data store |
| Operating System | Ubuntu Server LTS | 24.04 | Server OS |
| Web Server | Nginx | 1.24.x | Reverse proxy & load balancer |
| Caching | Redis | 7.x | Session store & cache |
| Containerization | Docker + Kubernetes | 1.28+ | Application orchestration |
| Monitoring | Prometheus + Grafana | Latest | Metrics & dashboards |

**Business Context:**
- **Users:** 70+ active users across 7 departments
- **Transaction Volume:** 500+ orders/day, 50+ GRNs/day
- **Operating Hours:** 08:00 - 20:00 BDT (Sunday - Thursday), 09:00 - 14:00 BDT (Saturday)
- **Critical Processes:** LC processing, Inventory management, Financial reporting
- **Peak Hours:** 10:00 - 12:00 BDT, 15:00 - 17:00 BDT

### 1.3 Operations Team Structure

#### 1.3.1 Team Roles and Responsibilities

| Role | Primary Responsibilities | Shift Coverage |
|------|-------------------------|----------------|
| **IT Operations Manager** | Overall operations oversight, escalations, vendor management | Business hours |
| **Senior System Administrator** | Complex issues, architecture decisions, disaster recovery | Business hours + On-call |
| **System Administrator (L2)** | Daily operations, maintenance tasks, user support | Business hours |
| **System Administrator (L1)** | Monitoring, routine checks, first-line support | 08:00 - 20:00 BDT |
| **Database Administrator** | Database health, performance tuning, backups | Business hours + On-call |

#### 1.3.2 Responsibility Matrix

| Function | IT Ops Manager | Sr. SysAdmin | SysAdmin L2 | SysAdmin L1 | DBA |
|----------|---------------|--------------|-------------|-------------|-----|
| Daily health checks | A | C | R | R | C |
| Incident response (P1) | I | R | C | C | C |
| Incident response (P2) | I | A | R | C | C |
| Incident response (P3/P4) | I | A | A | R | - |
| Backup verification | - | A | C | R | R |
| Database maintenance | - | C | - | - | R |
| User access management | A | C | R | C | - |
| Change implementation | A | R | C | - | C |
| Security patching | A | R | C | - | C |
| Capacity planning | R | R | C | - | R |

**Legend:** R = Responsible, A = Accountable, C = Consulted, I = Informed

### 1.4 Escalation Matrix

#### 1.4.1 Incident Escalation

| Level | Trigger | Response Time | Escalate To | Contact Method |
|-------|---------|---------------|-------------|----------------|
| **L1** | Initial alert detection | 5 minutes | L2 Support | PagerDuty/Slack |
| **L2** | L1 unable to resolve in 15 min | 15 minutes | Sr. SysAdmin | Phone + Email |
| **L3** | L2 unable to resolve in 30 min | 30 minutes | IT Ops Manager | Phone + SMS |
| **L4** | Critical business impact | 60 minutes | Project Sponsor | Phone + Email |
| **Vendor** | Infrastructure issues | Per SLA | DigitalOcean/AWS | Support Portal |

#### 1.4.2 Escalation Contacts

| Role | Name | Primary Contact | Secondary Contact | After Hours |
|------|------|-----------------|-------------------|-------------|
| IT Operations Manager | [Name] | +880 1XXX-XXXXXX | ops.manager@smartdistribution.lk | +880 1XXX-XXXXXX |
| Senior System Administrator | [Name] | +880 1XXX-XXXXXX | sr.admin@smartdistribution.lk | +880 1XXX-XXXXXX |
| Database Administrator | [Name] | +880 1XXX-XXXXXX | dba@smartdistribution.lk | +880 1XXX-XXXXXX |
| Unisoft Support (Vendor) | Support Team | +880 2-XXXXXXX | support@unisoftsolutions.com | emergency@unisoftsolutions.com |
| DigitalOcean Support | Cloud Support | - | support@digitalocean.com | - |

### 1.5 Key Contacts and External Dependencies

#### 1.5.1 Internal Stakeholders

| Department | Contact Person | Role | Escalation Reason |
|------------|---------------|------|-------------------|
| Finance & Accounts | Chief Accountant | Financial reporting issues, month-end support | P2 |
| Sales | Sales Manager | Order processing, customer issues | P2 |
| Procurement | Procurement Manager | LC processing, vendor issues | P2 |
| Warehouse | Warehouse Manager | Inventory, GRN issues | P2 |
| Manufacturing | Production Manager | MRP, work order issues | P3 |
| HR & Admin | HR Manager | Payroll, attendance issues | P3 |

#### 1.5.2 External Dependencies

| Service Provider | Service | Contact | SLA |
|-----------------|---------|---------|-----|
| DigitalOcean | Cloud Infrastructure | support@digitalocean.com | 99.99% uptime |
| Bangladesh Bank | Exchange Rate API | - | Business hours |
| SSL Wireless/bKash | Payment Gateway | support@sslwireless.com | 99.9% uptime |
| Internet Service Provider | Connectivity | [Local ISP] | 99.5% uptime |
| Unisoft Solutions | ERP Support | support@unisoftsolutions.com | 4-hour response |

### 1.6 Bangladesh Business Context

#### 1.6.1 Working Hours and Timezone

**Bangladesh Standard Time (BST):** UTC+6

| Day | Business Hours | ERP Availability | Support Coverage |
|-----|---------------|------------------|------------------|
| Sunday - Thursday | 08:00 - 20:00 BDT | Full operations | Full coverage |
| Saturday | 09:00 - 14:00 BDT | Limited operations | Limited coverage |
| Friday | Closed | Maintenance window | Emergency only |

#### 1.6.2 Bangladesh Bank Working Days

**Critical for LC Processing:**
- Bangladesh Bank operates Sunday - Thursday
- Saturday: Limited services (no LC processing)
- Friday: Closed
- LC-related integrations should be monitored during Bangladesh Bank working days

#### 1.6.3 Local Holidays (2026)

| Date | Holiday | Impact on Operations |
|------|---------|---------------------|
| February 21 | International Mother Language Day | Reduced staff |
| March 17 | Bangabandhu's Birthday | Reduced staff |
| March 26 | Independence Day | Holiday (Emergency only) |
| April 14 | Pohela Boishakh | Holiday (Emergency only) |
| May 1 | May Day | Holiday (Emergency only) |
| Various | Eid-ul-Fitr | 3-day closure |
| Various | Eid-ul-Adha | 3-day closure |
| Various | Durga Puja | 2-day closure |
| December 16 | Victory Day | Holiday (Emergency only) |

---

## 2. DAILY OPERATIONS

### 2.1 Morning Checks (Start of Day)

**Execution Time:** 07:30 - 08:00 BDT (Daily)
**Responsible:** System Administrator L1

#### 2.1.1 System Availability Check

**Purpose:** Verify all critical services are accessible before business hours.

**Checklist:**
- [ ] Production ERP accessible via https://erp.smartdistribution.lk
- [ ] Login functionality working
- [ ] Database connection active
- [ ] All Kubernetes pods in Running state
- [ ] Load balancer responding

**Commands:**
```bash
# Check system accessibility
curl -f -s https://erp.smartdistribution.lk/web/login > /dev/null && echo "ERP OK" || echo "ERP DOWN"

# Check HTTP response time
RESPONSE_TIME=$(curl -o /dev/null -s -w "%{time_total}" https://erp.smartdistribution.lk/web/login)
echo "Response time: ${RESPONSE_TIME}s"

# Check Kubernetes pods
kubectl get pods -n odoo-production

# Check pod status summary
kubectl get pods -n odoo-production --field-selector=status.phase!=Running
```

**Expected Results:**
| Check | Expected Result | Action if Failed |
|-------|-----------------|------------------|
| HTTP Status | 200 OK | Check Nginx/Odoo pods |
| Response Time | < 3 seconds | Investigate performance |
| Pod Status | All Running | Check events and logs |
| Database | Connection OK | Check PostgreSQL status |

#### 2.1.2 Backup Status Verification

**Purpose:** Ensure overnight backups completed successfully.

**Commands:**
```bash
# Check PostgreSQL backup status (pgBackRest)
pgbackrest --stanza=smart-distribution-erp info

# Verify latest backup
pgbackrest --stanza=smart-distribution-erp check

# Check backup file sizes
ls -lh /var/lib/pgbackrest/backup/smart-distribution-erp/latest/

# Check S3 sync status
aws s3 ls s3://smart-distribution-backups/pgbackrest/ --recursive | tail -20

# Check Odoo filestore backup
ls -lh /backups/filestore/$(date +%Y%m%d)/
```

**Automated Backup Verification Script:**
```bash
#!/bin/bash
# backup-status-check.sh

STANZA="smart-distribution-erp"
ALERT_EMAIL="ops@smartdistribution.lk"

# Check if backup exists for today
TODAY_BACKUP=$(pgbackrest --stanza=$STANZA info --output=json | jq -r '.[0].backup[-1].label' | grep $(date +%Y%m%d))

if [ -z "$TODAY_BACKUP" ]; then
    echo "ERROR: No backup found for today"
    echo "Backup check FAILED at $(date)" | mail -s "CRITICAL: Backup Missing" $ALERT_EMAIL
    exit 1
fi

# Verify backup integrity
pgbackrest --stanza=$STANZA verify
if [ $? -ne 0 ]; then
    echo "ERROR: Backup verification failed"
    echo "Backup verification FAILED at $(date)" | mail -s "CRITICAL: Backup Verification Failed" $ALERT_EMAIL
    exit 1
fi

echo "Backup status: OK - $TODAY_BACKUP"
exit 0
```

#### 2.1.3 Overnight Job Status Review

**Purpose:** Verify scheduled jobs (cron) executed successfully.

**Commands:**
```bash
# Check Odoo scheduled actions log
tail -100 /var/log/odoo/odoo-server.log | grep -i "cron\|scheduled"

# Check specific job execution
kubectl logs -n odoo-production deployment/odoo-cron --tail=200 | grep -i "completed\|error\|failed"

# Check database for failed cron jobs
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT name, lastcall, nextcall, numbercall, active
FROM ir_cron
WHERE active = true
ORDER BY lastcall DESC
LIMIT 20;"

# Check for failed jobs
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT name, lastcall, nextcall, active
FROM ir_cron
WHERE active = true
  AND (nextcall < NOW() - INTERVAL '2 hours'
       OR lastcall < NOW() - INTERVAL '1 day')
ORDER BY lastcall;"
```

**Key Scheduled Jobs to Monitor:**
| Job Name | Frequency | Last Run Check | Business Impact |
|----------|-----------|----------------|-----------------|
| Exchange Rate Update | Daily 06:00 BDT | Within last 24 hours | High |
| Auto Backup | Daily 02:00 BDT | Within last 24 hours | Critical |
| Email Queue Process | Every 5 minutes | Within last 10 minutes | High |
| MRP Scheduler | Daily 01:00 BDT | Within last 24 hours | Medium |
| Invoice Validation | Hourly | Within last 2 hours | Medium |
| Data Cleanup | Weekly Sunday | Within last 7 days | Low |

#### 2.1.4 Email Queue Check

**Purpose:** Ensure email notifications are being processed.

**Commands:**
```bash
# Check mail queue status
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT 
    state,
    COUNT(*) as count,
    MIN(date) as oldest,
    MAX(date) as newest
FROM mail_mail
WHERE state IN ('outgoing', 'exception')
GROUP BY state;"

# Check for stuck emails (> 1 hour old)
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT id, subject, email_from, email_to, state, date
FROM mail_mail
WHERE state = 'outgoing'
  AND date < NOW() - INTERVAL '1 hour'
ORDER BY date;"

# Force send pending emails (if needed)
# Run in Odoo shell or via API call
```

**Alert Thresholds:**
| Metric | Warning | Critical |
|--------|---------|----------|
| Pending emails | > 50 | > 200 |
| Stuck emails (> 1hr) | > 10 | > 50 |
| Failed emails (24hr) | > 5 | > 20 |

#### 2.1.5 Error Log Review

**Purpose:** Identify errors and warnings from overnight processing.

**Commands:**
```bash
# Check Odoo error logs
tail -500 /var/log/odoo/odoo-server.log | grep -E "ERROR|CRITICAL|WARNING" | tail -50

# Check for database errors
journalctl -u postgresql@15-main --since "24 hours ago" | grep -E "ERROR|FATAL|PANIC"

# Check Nginx error logs
tail -200 /var/log/nginx/error.log

# Check for specific error patterns
grep -E "(IntegrityError|ValidationError|TimeoutError)" /var/log/odoo/odoo-server.log | tail -20

# Check Kubernetes pod events
kubectl get events -n odoo-production --sort-by='.lastTimestamp' | tail -30
```

**Error Analysis Template:**
```
Date: ___________
Shift: ___________

ERRORS FOUND:
1. [ ] None
2. [ ] Minor warnings only
3. [ ] Errors requiring investigation

Details:
- Error Type: ___________
- Frequency: ___________
- Affected Module: ___________
- Action Taken: ___________
- Escalated To: ___________
```

### 2.2 Daily Monitoring Tasks

**Execution Time:** Throughout business hours (08:00 - 20:00 BDT)
**Responsible:** System Administrator L1/L2

#### 2.2.1 User Support Ticket Review

**Purpose:** Monitor and triage user-reported issues.

**Commands/Procedures:**
```bash
# Check Odoo internal support tickets (if using Odoo Helpdesk)
# Access via: https://erp.smartdistribution.lk/web#action=helpdesk

# Check external ticketing system (if applicable)
# Example: Jira, Zendesk, etc.

# Check email support inbox
# support@smartdistribution.lk
```

**Ticket Triage Process:**
1. Check ticket queue at 08:30, 13:00, and 17:00 BDT
2. Categorize tickets by priority (P1-P4)
3. Assign to appropriate team member
4. Update ticket status within 30 minutes
5. Document resolution steps

#### 2.2.2 Performance Metrics Check

**Purpose:** Monitor system performance against defined SLAs.

**Dashboard URLs:**
- Grafana: https://grafana.smartdistribution.lk
- Prometheus: https://prometheus.smartdistribution.lk
- Odoo System Monitor: https://erp.smartdistribution.lk/web#action=system_monitor

**Key Metrics to Monitor:**

| Metric | Target | Warning | Critical |
|--------|--------|---------|----------|
| CPU Usage | < 60% | 60-80% | > 80% |
| Memory Usage | < 70% | 70-85% | > 85% |
| Disk Usage | < 70% | 70-85% | > 85% |
| Database Connections | < 80% | 80-90% | > 90% |
| Response Time | < 3s | 3-5s | > 5s |
| Error Rate | < 1% | 1-5% | > 5% |

**Commands:**
```bash
# Check system resources
kubectl top nodes
kubectl top pods -n odoo-production

# Check database metrics
psql -h $DB_HOST -U odoo -c "
SELECT 
    count(*) as active_connections,
    (SELECT setting::int FROM pg_settings WHERE name = 'max_connections') as max_connections,
    round(100.0 * count(*) / (SELECT setting::int FROM pg_settings WHERE name = 'max_connections'), 2) as usage_pct
FROM pg_stat_activity
WHERE state = 'active';"

# Check database performance
psql -h $DB_HOST -U odoo -c "
SELECT 
    schemaname,
    tablename,
    n_tup_ins as inserts,
    n_tup_upd as updates,
    n_tup_del as deletes,
    n_live_tup as live_tuples
FROM pg_stat_user_tables
ORDER BY n_live_tup DESC
LIMIT 10;"
```

#### 2.2.3 Disk Space Monitoring

**Purpose:** Prevent disk space issues that could cause system failures.

**Commands:**
```bash
# Check disk usage on all nodes
kubectl exec -it -n odoo-production deployment/odoo-web -- df -h

# Check PostgreSQL disk usage
psql -h $DB_HOST -U postgres -c "
SELECT 
    pg_database.datname,
    pg_size_pretty(pg_database_size(pg_database.datname)) as size
FROM pg_database
WHERE pg_database.datname = 'smart_distribution_erp';"

# Check table sizes
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC
LIMIT 20;"

# Check filestore size
du -sh /var/lib/odoo/filestore/smart_distribution_erp/

# Check log sizes
find /var/log/odoo -name "*.log" -size +100M
```

**Automated Disk Alert Script:**
```bash
#!/bin/bash
# disk-space-alert.sh

THRESHOLD=80
ALERT_EMAIL="ops@smartdistribution.lk"

# Check disk usage
USAGE=$(df -h / | awk 'NR==2 {print $5}' | sed 's/%//')

if [ $USAGE -gt $THRESHOLD ]; then
    echo "WARNING: Disk usage is at ${USAGE}%" | mail -s "Disk Space Alert - $(hostname)" $ALERT_EMAIL
fi
```

#### 2.2.4 Memory Usage Check

**Purpose:** Monitor memory utilization to prevent OOM (Out of Memory) conditions.

**Commands:**
```bash
# Check memory usage
free -h

# Check Odoo process memory
docker stats --no-stream

# Check Kubernetes pod memory
kubectl top pods -n odoo-production --sort-by=memory

# Check for memory leaks (increasing RSS over time)
ps aux --sort=-%mem | head -20

# Check PostgreSQL memory usage
psql -h $DB_HOST -U postgres -c "
SELECT 
    pg_size_pretty(pg_total_memory_usage()) as total_usage;"
```

#### 2.2.5 Database Connection Monitoring

**Purpose:** Ensure database connections are within acceptable limits.

**Commands:**
```bash
# Check active connections
psql -h $DB_HOST -U postgres -c "
SELECT 
    datname,
    usename,
    state,
    COUNT(*)
FROM pg_stat_activity
WHERE datname = 'smart_distribution_erp'
GROUP BY datname, usename, state;"

# Check long-running queries
psql -h $DB_HOST -U postgres -c "
SELECT 
    pid,
    usename,
    application_name,
    state,
    query_start,
    NOW() - query_start as duration,
    LEFT(query, 100) as query_preview
FROM pg_stat_activity
WHERE state != 'idle'
  AND NOW() - query_start > INTERVAL '5 minutes'
ORDER BY query_start;"

# Check connection pool status (PgBouncer)
psql -h $DB_HOST -p 6432 -U pgbouncer pgbouncer -c "SHOW POOLS;"
```

### 2.3 Evening Checks (End of Day)

**Execution Time:** 19:30 - 20:00 BDT (Daily)
**Responsible:** System Administrator L1

#### 2.3.1 Backup Job Status

**Purpose:** Verify evening backup jobs are scheduled/started.

**Commands:**
```bash
# Verify backup cron job is scheduled
crontab -l | grep pgbackrest

# Check if incremental backup will run tonight
echo "Tonight's backup schedule:"
crontab -l | grep -E "0 2.*pgbackrest"

# Pre-verify backup storage availability
df -h /var/lib/pgbackrest/
```

#### 2.3.2 Scheduled Task Verification

**Purpose:** Ensure all scheduled tasks completed during the day.

**Commands:**
```bash
# Generate daily cron report
#!/bin/bash
# daily-cron-report.sh

psql -h $DB_HOST -U odoo -d smart_distribution_erp << EOF
SELECT 
    name,
    lastcall,
    nextcall,
    interval_num || ' ' || interval_type as frequency,
    CASE 
        WHEN lastcall IS NULL THEN 'Never Run'
        WHEN lastcall < NOW() - INTERVAL '2 days' THEN 'Stale'
        ELSE 'OK'
    END as status
FROM ir_cron
WHERE active = true
ORDER BY lastcall DESC;
EOF
```

#### 2.3.3 Log Rotation Check

**Purpose:** Ensure logs are rotating properly to prevent disk space issues.

**Commands:**
```bash
# Check logrotate status
logrotate -d /etc/logrotate.d/odoo

# Force log rotation if needed
logrotate -f /etc/logrotate.d/odoo

# Check log file ages
find /var/log/odoo -name "*.log" -mtime +7

# Check compressed logs
ls -lh /var/log/odoo/*.gz | tail -10
```

**Log Retention Policy:**
| Log Type | Retention | Location |
|----------|-----------|----------|
| Odoo application logs | 30 days | /var/log/odoo/ |
| PostgreSQL logs | 14 days | /var/log/postgresql/ |
| Nginx access logs | 30 days | /var/log/nginx/ |
| Nginx error logs | 30 days | /var/log/nginx/ |
| System logs | 30 days | /var/log/syslog |

#### 2.3.4 Security Log Review

**Purpose:** Identify potential security incidents.

**Commands:**
```bash
# Check for failed login attempts
grep "authentication failed" /var/log/odoo/odoo-server.log | tail -20

# Check for suspicious IP addresses
grep "Failed password" /var/log/auth.log | tail -20

# Check for SQL injection attempts
grep -i "union.*select\|drop.*table\|--" /var/log/nginx/access.log | tail -10

# Check for rate limiting violations
grep "limiting requests" /var/log/nginx/error.log | tail -10

# Review user access patterns
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT 
    login,
    login_date,
    COALESCE(login_date < NOW() - INTERVAL '30 days', true) as inactive_30days
FROM res_users
WHERE active = true
ORDER BY login_date DESC
LIMIT 20;"
```

#### 2.3.5 Handover Notes for Next Shift

**Purpose:** Document important information for the next operations shift.

**Handover Template:**
```
═══════════════════════════════════════════════════════════
DAILY HANDOVER REPORT
Date: ___________    Shift: ___________
Prepared By: ___________    Time: ___________
═══════════════════════════════════════════════════════════

1. SYSTEM STATUS:
   [ ] All systems operational
   [ ] Minor issues (see details below)
   [ ] Major issues requiring attention

2. INCIDENTS/ISSUES:
   - Issue 1: ___________
     Status: ___________
     Action Required: ___________
   
   - Issue 2: ___________
     Status: ___________
     Action Required: ___________

3. MAINTENANCE ACTIVITIES:
   - Completed: ___________
   - Scheduled: ___________

4. BACKUP STATUS:
   - Last Backup: ___________
   - Status: [ ] OK [ ] Failed [ ] In Progress

5. SPECIAL INSTRUCTIONS:
   ___________

6. ESCALATIONS PENDING:
   - ___________

Signed: ___________
═══════════════════════════════════════════════════════════
```

---

## 3. WEEKLY OPERATIONS

### 3.1 Monday Operations

**Execution Time:** 08:00 - 10:00 BDT (Every Monday)
**Responsible:** System Administrator L2

#### 3.1.1 Review Weekend Alerts

**Purpose:** Address any alerts that occurred during the weekend.

**Commands:**
```bash
# Check AlertManager history
curl -s http://alertmanager:9093/api/v1/alerts | jq '.data[] | select(.startsAt > "'$(date -d 'last saturday' +%Y-%m-%d)'")'

# Check Sentry for weekend errors
# Access via: https://sentry.smartdistribution.lk

# Review Grafana alerts
curl -s "https://grafana.smartdistribution.lk/api/alerts?state=alerting"
```

**Weekend Alert Review Template:**
```
WEEKEND ALERT SUMMARY - Week of ___________

ALERTS RECEIVED: _____
RESOLVED AUTOMATICALLY: _____
REQUIRING ACTION: _____

DETAILS:
1. Alert: ___________
   Time: ___________
   Severity: ___________
   Resolution: ___________

FOLLOW-UP REQUIRED:
[ ] Yes  [ ] No
Details: ___________
```

#### 3.1.2 Check Backup Success Rate

**Purpose:** Verify backup integrity over the past week.

**Commands:**
```bash
#!/bin/bash
# weekly-backup-report.sh

echo "=== Weekly Backup Report ==="
echo "Week: $(date +%Y-W%U)"
echo ""

# Check last 7 days of backups
for i in {0..6}; do
    DATE=$(date -d "$i days ago" +%Y%m%d)
    DAY=$(date -d "$i days ago" +%A)
    
    # Check if backup exists
    BACKUP=$(pgbackrest --stanza=smart-distribution-erp info --output=json | jq -r ".[0].backup[] | select(.label | contains(\"$DATE\")) | .label")
    
    if [ -n "$BACKUP" ]; then
        STATUS="✓ OK"
    else
        STATUS="✗ MISSING"
    fi
    
    echo "$DAY ($DATE): $STATUS"
done

# Calculate success rate
echo ""
echo "Success Rate: ___%"
```

#### 3.1.3 Update Ticket Priorities

**Purpose:** Review and re-prioritize support tickets.

**Procedure:**
1. Review all open tickets from previous week
2. Re-prioritize based on business impact
3. Update ticket assignments
4. Set target resolution dates
5. Communicate updates to stakeholders

### 3.2 Wednesday Operations

**Execution Time:** 14:00 - 17:00 BDT (Every Wednesday)
**Responsible:** Database Administrator

#### 3.2.1 Database Maintenance Check

**Purpose:** Perform routine database maintenance tasks.

**Commands:**
```bash
# Check database bloat
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size,
    n_dead_tup as dead_tuples,
    n_live_tup as live_tuples,
    round(100.0 * n_dead_tup / nullif(n_live_tup + n_dead_tup, 0), 2) as dead_tuple_pct
FROM pg_stat_user_tables
WHERE n_dead_tup > 1000
ORDER BY n_dead_tup DESC
LIMIT 20;"

# Check autovacuum status
psql -h $DB_HOST -U postgres -c "
SELECT 
    schemaname,
    relname,
    last_vacuum,
    last_autovacuum,
    last_analyze,
    last_autoanalyze,
    vacuum_count,
    autovacuum_count
FROM pg_stat_user_tables
WHERE last_autovacuum < NOW() - INTERVAL '7 days'
  AND n_live_tup > 10000
ORDER BY n_live_tup DESC
LIMIT 20;"

# Check for tables needing vacuum
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    schemaname,
    tablename,
    n_dead_tup,
    ROUND(100 * n_dead_tup / NULLIF(n_live_tup + n_dead_tup, 0), 2) AS dead_pct
FROM pg_stat_user_tables
WHERE n_dead_tup > 10000
  AND (100 * n_dead_tup / NULLIF(n_live_tup + n_dead_tup, 0)) > 10
ORDER BY n_dead_tup DESC;"
```

#### 3.2.2 Index Usage Review

**Purpose:** Identify unused or inefficient indexes.

**Commands:**
```bash
# Find unused indexes
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    schemaname,
    relname as table_name,
    indexrelname as index_name,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size,
    idx_scan as index_scans,
    idx_tup_read as tuples_read,
    idx_tup_fetch as tuples_fetched
FROM pg_stat_user_indexes
WHERE idx_scan = 0
  AND indexrelname NOT LIKE 'pg_toast%'
  AND indexrelname NOT LIKE 'pg_catalog%'
  AND indexrelname LIKE 'idx_%'
ORDER BY pg_relation_size(indexrelid) DESC
LIMIT 20;"

# Find frequently scanned indexes (potential optimization candidates)
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    schemaname,
    relname as table_name,
    indexrelname as index_name,
    idx_scan,
    idx_tup_read,
    idx_tup_fetch,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
WHERE idx_scan > 10000
ORDER BY idx_scan DESC
LIMIT 20;"
```

#### 3.2.3 Long-Running Query Analysis

**Purpose:** Identify and optimize slow queries.

**Commands:**
```bash
# Get slow query report
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    substring(query, 1, 100) as query_preview,
    calls,
    round(total_exec_time::numeric, 2) as total_time_ms,
    round(mean_exec_time::numeric, 2) as avg_time_ms,
    round(stddev_exec_time::numeric, 2) as stddev_ms,
    rows as total_rows,
    round(100.0 * shared_blks_hit / nullif(shared_blks_hit + shared_blks_read, 0), 2) as cache_hit_pct
FROM pg_stat_statements
WHERE mean_exec_time > 100  -- > 100ms average
ORDER BY total_exec_time DESC
LIMIT 25;"

# Reset stats for next week (optional)
# psql -h $DB_HOST -U postgres -c "SELECT pg_stat_statements_reset();"
```

### 3.3 Friday Operations

**Execution Time:** 14:00 - 17:00 BDT (Every Friday)
**Responsible:** Senior System Administrator

#### 3.3.1 Weekly Performance Report

**Purpose:** Generate comprehensive performance report.

**Report Template:**
```
═══════════════════════════════════════════════════════════
WEEKLY PERFORMANCE REPORT
Week: ___________
Period: ___________ to ___________
═══════════════════════════════════════════════════════════

1. AVAILABILITY:
   - Uptime: _____% (Target: 99.5%)
   - Downtime: _____ minutes
   - Incidents: _____

2. PERFORMANCE METRICS:
   - Avg Response Time: _____ ms
   - P95 Response Time: _____ ms
   - Max Concurrent Users: _____
   - Peak CPU: _____%
   - Peak Memory: _____%

3. DATABASE METRICS:
   - Avg Connections: _____
   - Peak Connections: _____
   - Slow Queries (>1s): _____
   - Cache Hit Ratio: _____%

4. TOP ISSUES:
   1. ___________
   2. ___________
   3. ___________

5. RECOMMENDATIONS:
   ___________

Prepared By: ___________
═══════════════════════════════════════════════════════════
```

#### 3.3.2 Capacity Planning Review

**Purpose:** Assess current capacity and plan for growth.

**Commands:**
```bash
# Calculate growth trends
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    DATE_TRUNC('week', date_order) as week,
    COUNT(*) as order_count,
    COUNT(DISTINCT partner_id) as unique_customers
FROM sale_order
WHERE date_order > NOW() - INTERVAL '12 weeks'
GROUP BY DATE_TRUNC('week', date_order)
ORDER BY week;"

# Check database growth
psql -h $DB_HOST -U postgres -c "
SELECT 
    datname,
    pg_size_pretty(pg_database_size(datname)) as size,
    pg_database_size(datname) as size_bytes
FROM pg_database
WHERE datname = 'smart_distribution_erp';"
```

#### 3.3.3 User Access Review

**Purpose:** Audit user accounts and access rights.

**Commands:**
```bash
# List inactive users (> 30 days)
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT 
    ru.id,
    rp.name,
    ru.login,
    ru.login_date,
    rg.name as group_names,
    CASE WHEN ru.login_date < NOW() - INTERVAL '30 days' THEN 'Inactive' ELSE 'Active' END as status
FROM res_users ru
JOIN res_partner rp ON ru.partner_id = rp.id
LEFT JOIN (
    SELECT uid, string_agg(g.name, ', ') as name
    FROM res_groups_users_rel rgr
    JOIN res_groups g ON rgr.gid = g.id
    GROUP BY uid
) rg ON rg.uid = ru.id
WHERE ru.active = true
ORDER BY ru.login_date NULLS LAST;"

# Check for users with elevated privileges
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
SELECT 
    rp.name,
    ru.login,
    g.name as group_name
FROM res_users ru
JOIN res_partner rp ON ru.partner_id = rp.id
JOIN res_groups_users_rel rgr ON rgr.uid = ru.id
JOIN res_groups g ON rgr.gid = g.id
WHERE g.name LIKE '%Admin%'
   OR g.name LIKE '%Manager%'
ORDER BY rp.name;"
```

#### 3.3.4 Log Cleanup

**Purpose:** Remove old log files to free disk space.

**Commands:**
```bash
# Clean old Odoo logs
find /var/log/odoo -name "*.log.*" -mtime +30 -delete

# Clean old PostgreSQL logs
find /var/log/postgresql -name "*.log.*" -mtime +14 -delete

# Clean old Nginx logs
find /var/log/nginx -name "*.gz" -mtime +30 -delete

# Vacuum log tables in database
psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
DELETE FROM ir_logging
WHERE create_date < NOW() - INTERVAL '30 days';"
```

### 3.4 Weekly Maintenance Tasks

#### 3.4.1 Database Vacuum and Analyze

**Purpose:** Maintain database performance through regular vacuuming.

**Commands:**
```bash
#!/bin/bash
# weekly-vacuum.sh

# Vacuum and analyze specific high-traffic tables
psql -h $DB_HOST -U postgres -d smart_distribution_erp << EOF
VACUUM ANALYZE sale_order;
VACUUM ANALYZE sale_order_line;
VACUUM ANALYZE purchase_order;
VACUUM ANALYZE purchase_order_line;
VACUUM ANALYZE stock_move;
VACUUM ANALYZE stock_picking;
VACUUM ANALYZE account_move;
VACUUM ANALYZE account_move_line;
EOF

echo "Weekly vacuum completed: $(date)"
```

#### 3.4.2 Security Patch Check

**Purpose:** Identify available security updates.

**Commands:**
```bash
# Check for Ubuntu security updates
apt-get update
apt-get -s upgrade | grep -i security

# Check for Docker updates
docker version
docker info | grep "Server Version"

# Check Kubernetes version
kubectl version

# Check PostgreSQL version
psql -h $DB_HOST -U postgres -c "SELECT version();"

# Document available updates
cat > /tmp/security-updates-$(date +%Y%m%d).txt << EOF
Security Update Check - $(date)
========================================
$(apt-get -s upgrade | grep -i security)

Recommended Actions:
- Review changelog for critical CVEs
- Schedule maintenance window if needed
- Test updates in staging first
EOF
```

#### 3.4.3 User Feedback Review

**Purpose:** Collect and analyze user feedback for continuous improvement.

**Procedure:**
1. Review support ticket trends
2. Analyze user satisfaction scores
3. Document common pain points
4. Prepare recommendations for development team

---

## 4. MONTHLY OPERATIONS

### 4.1 Week 1: System Performance Review

**Execution Time:** First week of month
**Responsible:** Senior System Administrator, Database Administrator

#### 4.1.1 System Performance Review

**Purpose:** Comprehensive analysis of system performance.

**Monthly Performance Report Template:**
```
═══════════════════════════════════════════════════════════
MONTHLY PERFORMANCE REPORT
Month: ___________
═══════════════════════════════════════════════════════════

EXECUTIVE SUMMARY:
- Overall Uptime: _____%
- Critical Incidents: _____
- Performance Degradation Events: _____

DETAILED METRICS:
1. Response Times (ms):
   - P50: _____  Target: <1000
   - P95: _____  Target: <2000
   - P99: _____  Target: <3000

2. Throughput:
   - Peak Requests/Min: _____
   - Avg Requests/Min: _____

3. Resource Utilization:
   - Avg CPU: _____%
   - Peak CPU: _____%
   - Avg Memory: _____%
   - Peak Memory: _____%

4. Database Performance:
   - Avg Query Time: _____ ms
   - Slow Queries: _____
   - Cache Hit Ratio: _____%

TRENDS VS PREVIOUS MONTH:
- Response Time: [ ] Improved [ ] Stable [ ] Degraded
- Resource Usage: [ ] Improved [ ] Stable [ ] Degraded
- Stability: [ ] Improved [ ] Stable [ ] Degraded

ACTION ITEMS:
1. ___________
2. ___________
3. ___________
═══════════════════════════════════════════════════════════
```

#### 4.1.2 Resource Utilization Analysis

**Commands:**
```bash
# Generate monthly resource report from Prometheus
# Access Grafana dashboard for historical data

# Calculate database growth rate
psql -h $DB_HOST -U postgres -c "
WITH monthly_sizes AS (
    SELECT 
        DATE_TRUNC('month', stats_reset) as month,
        pg_database_size('smart_distribution_erp') as size_bytes
    FROM pg_stat_database
    WHERE datname = 'smart_distribution_erp'
)
SELECT 
    month,
    pg_size_pretty(size_bytes) as size,
    pg_size_pretty(size_bytes - LAG(size_bytes) OVER (ORDER BY month)) as growth
FROM monthly_sizes
ORDER BY month DESC
LIMIT 6;"
```

#### 4.1.3 Capacity Planning Update

**Purpose:** Update capacity projections based on actual growth.

**Capacity Planning Worksheet:**
```
Current Capacity:
- Users: _____ / _____ (capacity)
- Database: _____ GB / _____ GB
- Storage: _____ GB / _____ GB
- Concurrent Connections: _____ / _____

Growth Rate (Monthly):
- Users: _____%
- Data Volume: _____%
- Transaction Volume: _____%

Projected Timeline to Capacity:
- Users: _____ months
- Database: _____ months
- Storage: _____ months

Recommendations:
[ ] Scale up resources
[ ] Optimize performance
[ ] Implement archiving
[ ] Schedule upgrade
```

### 4.2 Week 2: Backup and Disaster Recovery

**Execution Time:** Second week of month
**Responsible:** Senior System Administrator

#### 4.2.1 Backup Restore Test

**Purpose:** Validate backup integrity through test restoration.

**Procedure:**
```bash
#!/bin/bash
# monthly-backup-test.sh

TEST_DB="restore_test_$(date +%Y%m%d)"
BACKUP_LABEL=$(pgbackrest --stanza=smart-distribution-erp info --output=json | jq -r '.[0].backup[-1].label')

echo "Testing backup restore: $BACKUP_LABEL"

# Create test database
psql -h $DB_HOST -U postgres -c "CREATE DATABASE $TEST_DB;"

# Restore backup to test database
pgbackrest --stanza=smart-distribution-erp \
    --set=$BACKUP_LABEL \
    --db-include=$TEST_DB \
    restore

# Verify restore
if psql -h $DB_HOST -U postgres -d $TEST_DB -c "SELECT COUNT(*) FROM res_users;" > /dev/null 2>&1; then
    echo "✓ Restore test PASSED"
    STATUS="PASSED"
else
    echo "✗ Restore test FAILED"
    STATUS="FAILED"
fi

# Cleanup
dropdb -h $DB_HOST -U postgres $TEST_DB

# Log result
echo "$(date): Backup test $STATUS for $BACKUP_LABEL" >> /var/log/backup-tests.log

# Send notification
if [ "$STATUS" = "FAILED" ]; then
    echo "Backup restore test failed" | mail -s "CRITICAL: Backup Test Failed" ops@smartdistribution.lk
fi
```

#### 4.2.2 Disaster Recovery Documentation Update

**Purpose:** Keep DR procedures current and accurate.

**Checklist:**
- [ ] Review and update contact lists
- [ ] Verify vendor support agreements
- [ ] Update system inventory
- [ ] Review and test failover procedures
- [ ] Update runbooks with any recent changes
- [ ] Schedule DR drill for next quarter

#### 4.2.3 Security Audit

**Purpose:** Comprehensive security review.

**Security Audit Checklist:**
```
ACCESS CONTROL:
[ ] Review user access rights
[ ] Check for dormant accounts
[ ] Verify admin account usage
[ ] Review API key inventory
[ ] Check password policy compliance

NETWORK SECURITY:
[ ] Review firewall rules
[ ] Check VPN access logs
[ ] Verify SSL certificate expiry
[ ] Review Nginx access rules
[ ] Check for unusual traffic patterns

DATA SECURITY:
[ ] Verify encryption at rest
[ ] Check backup encryption
[ ] Review data retention compliance
[ ] Audit sensitive data access

SYSTEM SECURITY:
[ ] Check OS patch levels
[ ] Review container security
[ ] Verify logging integrity
[ ] Check for unauthorized software
```

### 4.3 Week 3: Training and Documentation

**Execution Time:** Third week of month
**Responsible:** IT Operations Manager

#### 4.3.1 User Training Needs Assessment

**Purpose:** Identify training gaps and requirements.

**Assessment Criteria:**
- Support ticket analysis (common issues)
- User feedback and satisfaction scores
- New feature adoption rates
- Compliance training requirements

#### 4.3.2 System Documentation Update

**Purpose:** Maintain accurate and current documentation.

**Documentation Review List:**
- [ ] Update architecture diagrams
- [ ] Review and update procedures
- [ ] Update configuration documentation
- [ ] Review troubleshooting guides
- [ ] Update contact lists
- [ ] Review vendor documentation

#### 4.3.3 License Review

**Purpose:** Ensure license compliance.

**License Inventory:**
```
LICENSE INVENTORY - Month: ___________

Odoo Community Edition:
- License: AGPL-3
- Users: _____
- Status: [ ] Compliant [ ] Review Required

Third-Party Components:
1. ___________
   - License: ___________
   - Expiry: ___________
   - Status: [ ] Valid [ ] Expiring Soon [ ] Expired

2. ___________
   - License: ___________
   - Expiry: ___________
   - Status: [ ] Valid [ ] Expiring Soon [ ] Expired

Action Items:
___________
```

### 4.4 Week 4: Reporting and Planning

**Execution Time:** Fourth week of month
**Responsible:** IT Operations Manager

#### 4.4.1 Monthly Operations Report

**Purpose:** Comprehensive monthly report for stakeholders.

**Report Template:**
```
═══════════════════════════════════════════════════════════
MONTHLY OPERATIONS REPORT
Month: ___________
Prepared By: ___________
Date: ___________
═══════════════════════════════════════════════════════════

EXECUTIVE SUMMARY:
System availability remained at _____%, exceeding the 99.5% SLA target.
_____ incidents were resolved with an average resolution time of _____ minutes.

KEY ACHIEVEMENTS:
1. ___________
2. ___________

CHALLENGES:
1. ___________
2. ___________

METRICS SUMMARY:
┌─────────────────────┬──────────┬──────────┬──────────┐
│ Metric              │ Target   │ Actual   │ Status   │
├─────────────────────┼──────────┼──────────┼──────────┤
│ Uptime              │ 99.5%    │ _____%   │ [ ] OK   │
│ Avg Response Time   │ < 3s     │ _____s   │ [ ] OK   │
│ Incident Resolution │ < 4 hrs  │ _____hrs │ [ ] OK   │
│ Backup Success      │ 100%     │ _____%   │ [ ] OK   │
└─────────────────────┴──────────┴──────────┴──────────┘

INCIDENT SUMMARY:
- Total Incidents: _____
- P1 (Critical): _____
- P2 (High): _____
- P3 (Medium): _____
- P4 (Low): _____

WORK COMPLETED:
1. ___________
2. ___________

UPCOMING ACTIVITIES:
1. ___________
2. ___________

BUDGET STATUS:
- Infrastructure Costs: $_____ / $_____
- Support Costs: $_____ / $_____

RECOMMENDATIONS:
___________

Approved By: ___________
═══════════════════════════════════════════════════════════
```

#### 4.4.2 KPI Review

**Purpose:** Review Key Performance Indicators against targets.

**KPI Dashboard:**
| KPI | Target | Actual | Trend | Action |
|-----|--------|--------|-------|--------|
| System Uptime | 99.5% | | | |
| Mean Time to Resolution | < 4 hrs | | | |
| First Response Time | < 30 min | | | |
| Backup Success Rate | 100% | | | |
| User Satisfaction | > 4.0/5 | | | |
| Security Incidents | 0 | | | |

#### 4.4.3 Continuous Improvement Planning

**Purpose:** Plan improvements based on operational experience.

**Improvement Register:**
```
IMPROVEMENT OPPORTUNITIES:

1. Issue: ___________
   Impact: ___________
   Proposed Solution: ___________
   Priority: [ ] High [ ] Medium [ ] Low
   Target Date: ___________

2. Issue: ___________
   Impact: ___________
   Proposed Solution: ___________
   Priority: [ ] High [ ] Medium [ ] Low
   Target Date: ___________
```

---



## 5. MAINTENANCE WINDOWS

### 5.1 Scheduling Maintenance

#### 5.1.1 Approved Maintenance Windows

**Primary Maintenance Window:**
| Environment | Day | Time (BDT) | Duration | Activities |
|-------------|-----|------------|----------|------------|
| Production | Saturday | 02:00 - 06:00 | 4 hours | Major updates, patching |
| Production | Friday | 02:00 - 04:00 | 2 hours | Minor updates, hotfixes |
| Staging | Any day | 10:00 - 14:00 | 4 hours | Testing, validation |
| Development | Any time | As needed | Flexible | Development work |

**Bangladesh Context Considerations:**
- Friday is the weekly holiday - ideal for extended maintenance
- Saturday has limited business hours (09:00 - 14:00 BDT)
- LC processing should not be scheduled during Bangladesh Bank working days
- Month-end financial closing periods require freeze on changes

#### 5.1.2 Change Approval Process

**Change Request Workflow:**
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Submit    │───►│   Review    │───►│   Approve   │───►│  Schedule   │
│    CR       │    │   Impact    │    │   CAB/IT    │    │  Window     │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
      │                  │                  │                  │
      ▼                  ▼                  ▼                  ▼
  ITSM Form        Technical          CAB Meeting        Change
  Documentation    Assessment         (Weekly)           Calendar
```

**Approval Levels:**
| Change Type | Approver | Lead Time |
|-------------|----------|-----------|
| Standard (Pre-approved) | SysAdmin L2 | 24 hours |
| Normal | IT Ops Manager | 1 week |
| Major | CAB + Project Sponsor | 2 weeks |
| Emergency | IT Ops Manager (post-hoc) | Immediate |

#### 5.1.3 User Notification Procedures

**Notification Timeline:**
| Notice Type | Timing | Method | Recipients |
|-------------|--------|--------|------------|
| Initial Notice | 7 days before | Email | All users |
| Reminder | 3 days before | Email + System Notice | All users |
| Final Notice | 24 hours before | Email + System Banner | All users |
| Maintenance Start | At start | System Banner | Logged-in users |
| Maintenance Complete | At completion | Email | All users |

**Email Template:**
```
Subject: Scheduled Maintenance - [Date] [Time] BDT

Dear Smart Distribution ERP Users,

Please be informed that the ERP system will undergo scheduled maintenance:

Date: ___________
Time: ___________ to ___________ BDT
Duration: Approximately _____ hours
Impact: System will be unavailable during this period

Purpose:
- ___________
- ___________

Workaround:
Please complete any urgent tasks before the maintenance window.

We apologize for any inconvenience caused.

IT Operations Team
Smart Distribution (Pvt.) Ltd
```

### 5.2 Pre-Maintenance

#### 5.2.1 Backup Verification

**Pre-Maintenance Checklist:**
```
BACKUP VERIFICATION CHECKLIST
Maintenance Window: ___________

□ Full database backup completed
  Command: pgbackrest --stanza=smart-distribution-erp backup --type=full
  Status: ___________
  Time: ___________

□ Filestore backup completed
  Location: /backups/filestore/
  Status: ___________
  Time: ___________

□ Backup integrity verified
  Command: pgbackrest --stanza=smart-distribution-erp verify
  Status: ___________

□ Configuration backup completed
  Files backed up:
    - /etc/odoo/odoo.conf
    - /etc/nginx/nginx.conf
    - /etc/postgresql/15/main/postgresql.conf
    - Kubernetes manifests

□ Backup restore tested (if major change)
  Status: ___________

Verified By: ___________ Date/Time: ___________
```

#### 5.2.2 Rollback Plan Preparation

**Rollback Plan Template:**
```
ROLLBACK PLAN
Change: ___________
Date: ___________

ROLLBACK CRITERIA:
- System down for > 30 minutes
- Critical functionality broken
- Data integrity issues
- Performance degradation > 50%

ROLLBACK PROCEDURES:

Step 1: Stop Application
  kubectl scale deployment odoo-web --replicas=0 -n odoo-production

Step 2: Restore Database
  pgbackrest --stanza=smart-distribution-erp restore \
    --set=[BACKUP_LABEL] \
    --force

Step 3: Restore Filestore
  rsync -av /backups/filestore/[DATE]/ /var/lib/odoo/filestore/

Step 4: Restore Configuration
  cp /backups/config/[DATE]/odoo.conf /etc/odoo/

Step 5: Start Application
  kubectl scale deployment odoo-web --replicas=5 -n odoo-production

Step 6: Verification
  - Login test
  - Key transaction test
  - User acceptance

ESTIMATED ROLLBACK TIME: _____ minutes
```

#### 5.2.3 Communication to Stakeholders

**Stakeholder Notification Matrix:**
| Stakeholder | Notification | Timing | Method |
|-------------|--------------|--------|--------|
| All Users | Maintenance Notice | 24 hrs before | Email + Banner |
| Department Heads | Detailed Impact | 48 hrs before | Email |
| IT Management | Technical Details | 72 hrs before | Meeting |
| Executive Team | Business Impact | 1 week before | Briefing |
| External Users (vendors) | Service Notice | 24 hrs before | Email |

#### 5.2.4 Maintenance Checklist

**Pre-Maintenance Readiness Checklist:**
```
PRE-MAINTENANCE READINESS
Maintenance: ___________
Scheduled Time: ___________

DOCUMENTATION:
□ Change Request approved
□ Rollback plan documented
□ Test plan documented
□ Communication sent

TECHNICAL PREPARATION:
□ Full backup completed and verified
□ Rollback procedure tested
□ Maintenance environment prepared
□ Required files/packages downloaded
□ Access credentials verified

TEAM PREPARATION:
□ Maintenance team assembled
□ Roles assigned
□ Communication channel established
□ Escalation contacts confirmed

SIGN-OFFS:
□ IT Ops Manager: ___________
□ Technical Lead: ___________
□ DBA: ___________

READY TO PROCEED: [ ] Yes [ ] No
```

### 5.3 During Maintenance

#### 5.3.1 Step-by-Step Execution

**Maintenance Execution Log:**
```
MAINTENANCE EXECUTION LOG
Maintenance: ___________
Start Time: ___________

Step | Time | Action | Status | Notes
-----|------|--------|--------|-------
1    |      |        |        |
2    |      |        |        |
3    |      |        |        |
4    |      |        |        |
5    |      |        |        |

DEVIATIONS:
- Planned: ___________
- Actual: ___________
- Reason: ___________

COMPLETION:
End Time: ___________
Total Duration: ___________

Signed: ___________
```

#### 5.3.2 Progress Monitoring

**Real-time Monitoring Commands:**
```bash
# Monitor pod status
watch kubectl get pods -n odoo-production

# Monitor logs
kubectl logs -f deployment/odoo-web -n odoo-production

# Check database connections
psql -h $DB_HOST -U postgres -c "SELECT count(*) FROM pg_stat_activity;"

# Monitor resource usage
kubectl top pods -n odoo-production

# Check service endpoints
kubectl get endpoints -n odoo-production
```

#### 5.3.3 Issue Escalation

**Maintenance Issue Escalation:**
| Issue Severity | Response Time | Action | Decision Maker |
|----------------|---------------|--------|----------------|
| Minor (extend < 30 min) | Immediate | Continue with monitoring | Technical Lead |
| Moderate (extend 30-60 min) | 15 minutes | Assess and decide | IT Ops Manager |
| Major (rollback needed) | 30 minutes | Execute rollback | IT Ops Manager |
| Critical | Immediate | Emergency procedures | Project Sponsor |

### 5.4 Post-Maintenance

#### 5.4.1 System Verification

**Post-Maintenance Verification Checklist:**
```
POST-MAINTENANCE VERIFICATION
Maintenance: ___________
Completion Time: ___________

SYSTEM HEALTH:
□ All pods in Running state
  kubectl get pods -n odoo-production

□ Database connections normal
  psql -h $DB_HOST -U postgres -c "SELECT count(*) FROM pg_stat_activity;"

□ No error logs
  tail -100 /var/log/odoo/odoo-server.log | grep ERROR

□ Response time acceptable
  curl -w "@curl-format.txt" -o /dev/null -s https://erp.smartdistribution.lk/web/login

FUNCTIONAL VERIFICATION:
□ User login works
□ Dashboard loads correctly
□ Key transactions process
□ Reports generate correctly
□ Email notifications work
□ Scheduled jobs running

Signed: ___________
```

#### 5.4.2 User Acceptance

**User Acceptance Process:**
1. Notify key users that system is available
2. Request smoke testing from each department
3. Collect feedback within 2 hours
4. Address any issues immediately
5. Confirm all-clear with department heads

#### 5.4.3 Documentation Update

**Post-Maintenance Documentation:**
- Update maintenance log
- Document any deviations
- Update runbooks if procedures changed
- Record actual vs. planned duration
- Update configuration documentation

#### 5.4.4 Retrospective

**Maintenance Retrospective Template:**
```
MAINTENANCE RETROSPECTIVE
Maintenance: ___________
Date: ___________

WHAT WENT WELL:
1. ___________
2. ___________

WHAT COULD BE IMPROVED:
1. ___________
2. ___________

LESSONS LEARNED:
___________

ACTION ITEMS:
1. ___________ (Owner: _____ Due: _____)
2. ___________ (Owner: _____ Due: _____)

ATTENDEES:
- ___________
- ___________

Next Review Date: ___________
```

---

## 6. INCIDENT MANAGEMENT

### 6.1 Incident Classification

#### 6.1.1 Priority Definitions

| Priority | Definition | Examples | Response Time | Resolution Target |
|----------|------------|----------|---------------|-------------------|
| **P1 - Critical** | Complete system outage, data loss | ERP down, Database corruption, Security breach | 15 minutes | 4 hours |
| **P2 - High** | Major functionality impaired | LC processing down, Payment failures, Reports not generating | 30 minutes | 8 hours |
| **P3 - Medium** | Minor issues, workarounds available | Slow performance, Non-critical features broken | 2 hours | 24 hours |
| **P4 - Low** | Cosmetic issues, enhancement requests | UI glitches, Feature requests, Documentation | 4 hours | 72 hours |

#### 6.1.2 Business Impact Assessment

**Impact Levels:**
| Impact | Users Affected | Business Function | Financial Impact |
|--------|---------------|-------------------|------------------|
| Critical | All (70+ users) | Core operations stopped | > BDT 500,000/day |
| High | Department (15+ users) | Key process affected | BDT 100,000-500,000/day |
| Medium | Team (5+ users) | Workaround available | < BDT 100,000/day |
| Low | Individual | Minimal impact | None |

### 6.2 Incident Response Procedures

#### 6.2.1 Detection and Logging

**Incident Detection Methods:**
- Automated monitoring alerts (Prometheus/Grafana)
- User reports via helpdesk
- Proactive health checks
- Log analysis

**Incident Logging Template:**
```
INCIDENT RECORD
Incident ID: INC-_______
Date/Time Detected: ___________
Detected By: ___________

SUMMARY:
___________

AFFECTED SYSTEMS:
- ___________
- ___________

AFFECTED USERS:
- ___________

INITIAL PRIORITY: [ ] P1 [ ] P2 [ ] P3 [ ] P4
```

#### 6.2.2 Initial Assessment

**Quick Assessment Checklist:**
```
INITIAL ASSESSMENT
Incident ID: ___________
Time: ___________

□ Identify scope (Who/What/Where is affected?)
□ Determine impact (How many users? Which functions?)
□ Check recent changes (Deployments? Updates?)
□ Review logs for errors
□ Check infrastructure status (CPU/Memory/Disk)
□ Verify external dependencies

ASSESSMENT:
Scope: ___________
Impact: ___________
Likely Cause: ___________
Priority: [ ] P1 [ ] P2 [ ] P3 [ ] P4

Next Action: ___________
```

#### 6.2.3 Team Notification

**Notification Escalation Tree:**
```
P1 (Critical) - Immediate
├── PagerDuty Alert (All on-call)
├── Phone call to IT Ops Manager
├── SMS to Senior Management
└── Slack #incidents channel

P2 (High) - Within 15 minutes
├── PagerDuty Alert (L2 + L3)
├── Email to IT Ops Manager
└── Slack #incidents channel

P3 (Medium) - Within 30 minutes
├── Ticket assignment
└── Email to assigned engineer

P4 (Low) - Next business day
└── Ticket creation
```

#### 6.2.4 User Communication

**User Communication Templates:**

**P1 - Critical:**
```
Subject: URGENT: ERP System Unavailable

Dear Users,

We are experiencing a critical issue affecting the ERP system. 
Our team is working to resolve this as quickly as possible.

Impact: Complete system unavailability
Estimated Resolution: _____
Updates: Every 30 minutes at #status-channel

For urgent matters, contact: +880 1XXX-XXXXXX
```

**P2 - High:**
```
Subject: ERP Issue - [Feature] Affected

Dear Users,

We are aware of an issue affecting [feature/function].
Our technical team is investigating.

Impact: [Description]
Workaround: [If available]
Estimated Resolution: _____

We apologize for the inconvenience.
```

#### 6.2.5 Resolution Steps

**Incident Resolution Workflow:**
```
1. ACKNOWLEDGE
   - Confirm receipt within SLA timeframe
   - Update incident status to "In Progress"

2. INVESTIGATE
   - Gather evidence (logs, metrics)
   - Identify root cause
   - Document findings

3. RESOLVE
   - Apply fix
   - Verify resolution
   - Test affected functionality

4. COMMUNICATE
   - Notify users of resolution
   - Update incident record
   - Schedule post-incident review
```

#### 6.2.6 Post-Incident Review

**Post-Incident Review Template:**
```
POST-INCIDENT REVIEW
Incident ID: ___________
Date: ___________

TIMELINE:
Detected: ___________
Acknowledged: ___________
Resolved: ___________
Total Duration: ___________

ROOT CAUSE:
___________

RESOLUTION:
___________

LESSONS LEARNED:
1. ___________
2. ___________

PREVENTIVE ACTIONS:
1. ___________ (Owner: _____ Due: _____)
2. ___________ (Owner: _____ Due: _____)

ATTENDEES:
- ___________

Approved By: ___________
```

### 6.3 Common Incident Playbooks

#### 6.3.1 Server Down Response

**Playbook: ERP Server Down**
```
INCIDENT: ERP Server Down (HTTP 502/503/Timeout)

STEP 1: Verify Scope (2 minutes)
□ Check from multiple locations
  curl -I https://erp.smartdistribution.lk
□ Check status page/external monitoring
□ Confirm with other team members

STEP 2: Check Infrastructure (3 minutes)
□ Kubernetes pod status
  kubectl get pods -n odoo-production
□ Node status
  kubectl get nodes
□ Resource usage
  kubectl top nodes

STEP 3: Check Database (3 minutes)
□ Database connectivity
  psql -h $DB_HOST -U odoo -c "SELECT 1;"
□ Active connections
  psql -h $DB_HOST -U postgres -c "SELECT count(*) FROM pg_stat_activity;"
□ Database logs
  kubectl logs deployment/postgres-primary

STEP 4: Check Application Logs (5 minutes)
□ Recent errors
  kubectl logs -n odoo-production deployment/odoo-web --tail=200
□ Check for OOM kills
  kubectl describe pods -n odoo-production | grep -A5 "Last State"

STEP 5: Resolution Actions
IF Pods not running:
  kubectl scale deployment odoo-web --replicas=0 -n odoo-production
  kubectl scale deployment odoo-web --replicas=5 -n odoo-production

IF Database issue:
  - Escalate to DBA immediately
  - Check replica status for failover

IF Resource exhaustion:
  - Identify cause
  - Kill offending processes if safe
  - Scale resources if needed

STEP 6: Verification
□ System accessible
□ Login works
□ Key functions operational
□ No new errors in logs

ESCALATION: If not resolved in 15 minutes, escalate to Senior SysAdmin
```

#### 6.3.2 Database Connection Issues

**Playbook: Database Connection Failures**
```
INCIDENT: Database Connection Errors

SYMPTOMS:
- Users see "Connection refused" or timeout errors
- Application logs show connection errors
- Slow response times

DIAGNOSIS:

1. Check Database Server Status
   sudo systemctl status postgresql@15-main
   
2. Check Connection Count
   psql -h $DB_HOST -U postgres -c "
   SELECT count(*), state 
   FROM pg_stat_activity 
   GROUP BY state;"

3. Check Max Connections
   psql -h $DB_HOST -U postgres -c "SHOW max_connections;"

4. Check for Blocking Queries
   psql -h $DB_HOST -U postgres -c "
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
   WHERE NOT blocked_locks.granted;"

RESOLUTION:

IF Connection Limit Reached:
  - Identify idle connections to terminate
    SELECT pg_terminate_backend(pid) FROM pg_stat_activity 
    WHERE state = 'idle' AND state_change < NOW() - INTERVAL '1 hour';
  - Increase connection pool temporarily if needed

IF Database Server Down:
  - Attempt restart: sudo systemctl restart postgresql@15-main
  - If restart fails, initiate failover to replica
  - Escalate to DBA immediately

IF Slow Queries Blocking:
  - Identify and terminate blocking queries if safe
  - Document for optimization review
```

#### 6.3.3 Slow Performance

**Playbook: System Performance Degradation**
```
INCIDENT: Slow System Performance

DIAGNOSIS:

1. Check Resource Utilization
   kubectl top nodes
   kubectl top pods -n odoo-production

2. Check Database Performance
   psql -h $DB_HOST -U postgres -c "
   SELECT pid, now() - query_start AS duration, query 
   FROM pg_stat_activity 
   WHERE state != 'idle' AND now() - query_start > interval '5 minutes';"

3. Check Slow Query Log
   tail -100 /var/log/postgresql/postgresql-15-main.log | grep "duration:"

4. Check for Table Bloat
   psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
   SELECT schemaname, tablename, n_dead_tup, n_live_tup,
          round(100.0 * n_dead_tup / nullif(n_live_tup + n_dead_tup, 0), 2) as dead_pct
   FROM pg_stat_user_tables
   WHERE n_dead_tup > 10000
   ORDER BY n_dead_tup DESC
   LIMIT 10;"

5. Check Cache Hit Ratio
   psql -h $DB_HOST -U postgres -c "
   SELECT 
     sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) * 100 as cache_hit_ratio
   FROM pg_statio_user_tables;"

RESOLUTION:

IF High CPU/Memory:
  - Identify resource-intensive pods
  - Scale up if needed
  - Restart if memory leak suspected

IF Database Issues:
  - Kill long-running queries if safe
  - Run VACUUM ANALYZE on bloated tables
  - Consider restarting connection pool

IF Cache Issues:
  - Restart Redis if needed
  - Clear Odoo ORM cache
  - Monitor for improvement

VERIFICATION:
- Response time < 3 seconds
- CPU < 70%
- Memory < 80%
- Cache hit ratio > 95%
```

#### 6.3.4 Login Issues

**Playbook: User Login Failures**
```
INCIDENT: Users Cannot Login

DIAGNOSIS:

1. Verify System Accessibility
   curl -f https://erp.smartdistribution.lk/web/login

2. Check Authentication Logs
   grep "authentication" /var/log/odoo/odoo-server.log | tail -50

3. Check for Account Lockouts
   psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
   SELECT login, active, login_date FROM res_users WHERE active = true;"

4. Check Session Store (Redis)
   redis-cli -h $REDIS_HOST ping
   redis-cli -h $REDIS_HOST info stats | grep rejected_connections

5. Check for IP Blocks
   grep "limiting requests" /var/log/nginx/error.log

RESOLUTION:

IF Redis Issues:
  - Check Redis status
  - Restart if necessary
  - Verify session persistence

IF Rate Limiting:
  - Check if legitimate traffic or attack
  - Adjust rate limits temporarily if needed
  - Whitelist office IPs if required

IF Password Issues:
  - Reset user password via admin
  - Check password policy settings

IF Account Issues:
  - Verify account is active
  - Check user groups/permissions
```

#### 6.3.5 Report Generation Failures

**Playbook: Reports Not Generating**
```
INCIDENT: Report Generation Errors

DIAGNOSIS:

1. Check Odoo Logs for Report Errors
   grep -i "report\|wkhtmltopdf" /var/log/odoo/odoo-server.log | tail -50

2. Check Wkhtmltopdf Installation
   wkhtmltopdf --version
   which wkhtmltopdf

3. Check Disk Space (for temp files)
   df -h /tmp

4. Check Report Timeout Settings
   grep "limit_time" /etc/odoo/odoo.conf

5. Test Simple Report
   # Generate a simple report via API

RESOLUTION:

IF Disk Space Issue:
  - Clean temp files: rm -rf /tmp/odoo_* /tmp/wkhtmltopdf*
  - Check log rotation

IF Wkhtmltopdf Issue:
  - Restart Odoo workers
  - Check font installation
  - Verify wkhtmltopdf path

IF Timeout Issue:
  - Temporarily increase limit_time_real
  - Optimize report query
  - Run report during off-peak

IF Memory Issue:
  - Scale up Odoo workers temporarily
  - Run report with smaller date range
```

#### 6.3.6 Integration Failures

**Playbook: External Integration Issues**
```
INCIDENT: Bangladesh Bank API / Payment Gateway / E-commerce Integration Down

DIAGNOSIS:

1. Check Integration Logs
   grep -i "bangladesh bank\|sslcommerz\|bkash" /var/log/odoo/odoo-server.log | tail -100

2. Test External Connectivity
   curl -I https://www.bb.org.bd
   curl -I https://sandbox.sslcommerz.com

3. Check API Credentials
   psql -h $DB_HOST -U odoo -d smart_distribution_erp -c "
   SELECT name, key, test_mode FROM payment_provider WHERE active = true;"

4. Check Rate Limits
   # Review integration configuration

5. Verify Certificate Validity
   openssl s_client -connect api.bangladeshbank.org.bd:443 -servername api.bangladeshbank.org.bd 2>/dev/null | openssl x509 -noout -dates

RESOLUTION:

IF External Service Down:
  - Check service status page
  - Contact provider if needed
  - Enable manual fallback procedures

IF Authentication Issue:
  - Verify API keys
  - Refresh tokens if expired
  - Update credentials if changed

IF Network Issue:
  - Check firewall rules
  - Verify DNS resolution
  - Test from different network

IF Certificate Issue:
  - Update CA certificates
  - Contact provider for certificate update

TEMPORARY WORKAROUNDS:
- Manual exchange rate entry (Bangladesh Bank)
- Manual payment recording (Payment Gateway)
- CSV import for orders (E-commerce)
```

---

## 7. CHANGE MANAGEMENT

### 7.1 Change Request Process

#### 7.1.1 Request Submission

**Change Request Form:**
```
CHANGE REQUEST (CR)
CR Number: CR-_______
Date Submitted: ___________
Submitted By: ___________

CHANGE DETAILS:
Title: ___________
Description: ___________
Business Justification: ___________

TYPE OF CHANGE:
[ ] Standard (Pre-approved)
[ ] Normal
[ ] Major
[ ] Emergency

AFFECTED SYSTEMS:
- ___________
- ___________

PROPOSED SCHEDULE:
Proposed Date: ___________
Proposed Time: ___________
Duration Estimate: ___________

RISK ASSESSMENT:
Impact: [ ] Low [ ] Medium [ ] High
Rollback Complexity: [ ] Low [ ] Medium [ ] High
Testing Required: [ ] Yes [ ] No
```

#### 7.1.2 Impact Assessment

**Impact Assessment Checklist:**
```
IMPACT ASSESSMENT
CR Number: ___________

BUSINESS IMPACT:
□ Users affected: _____
□ Business processes impacted: ___________
□ Critical period considerations: ___________

TECHNICAL IMPACT:
□ Components affected: ___________
□ Dependencies: ___________
□ Performance impact: ___________
□ Security impact: ___________

RISK ANALYSIS:
□ Failure probability: [ ] Low [ ] Medium [ ] High
□ Impact of failure: [ ] Low [ ] Medium [ ] High
□ Overall risk: [ ] Low [ ] Medium [ ] High

MITIGATION:
□ Rollback plan prepared: [ ] Yes [ ] No
□ Testing completed: [ ] Yes [ ] No
□ Backup verified: [ ] Yes [ ] No

ASSESSMENT BY: ___________
DATE: ___________
```

#### 7.1.3 Approval Workflow

**Approval Matrix:**
| Change Type | Technical Review | IT Ops Manager | CAB | Project Sponsor |
|-------------|------------------|----------------|-----|-----------------|
| Standard | Required | - | - | - |
| Normal | Required | Required | - | - |
| Major | Required | Required | Required | - |
| Emergency | Post-hoc | Post-hoc | Post-hoc | Inform |

#### 7.1.4 Implementation Planning

**Implementation Plan Template:**
```
IMPLEMENTATION PLAN
CR Number: ___________

PRE-IMPLEMENTATION:
□ Change request approved
□ Rollback plan tested
□ Communication sent to users
□ Maintenance window scheduled
□ Team assembled

IMPLEMENTATION STEPS:
Step | Action | Owner | Duration | Verification
-----|--------|-------|----------|-------------
1    |        |       |          |
2    |        |       |          |
3    |        |       |          |
4    |        |       |          |

POST-IMPLEMENTATION:
□ System verification completed
□ User acceptance confirmed
□ Monitoring for 24 hours
□ Documentation updated
```

#### 7.1.5 Testing Requirements

**Testing Checklist:**
```
CHANGE TESTING REQUIREMENTS
CR Number: ___________

TEST ENVIRONMENT:
□ Staging environment prepared
□ Test data ready
□ Test cases documented

TEST TYPES:
□ Unit tests passed
□ Integration tests passed
□ Performance tests passed
□ Security tests passed
□ User acceptance tests passed

TEST RESULTS:
Total Tests: _____
Passed: _____
Failed: _____
Blocked: _____

APPROVAL:
Tested By: ___________
Date: ___________
```

#### 7.1.6 Rollback Planning

Every change must include a rollback plan with:
- Trigger conditions for rollback
- Step-by-step rollback procedures
- Estimated rollback time
- Verification steps
- Communication plan

### 7.2 Change Types

#### 7.2.1 Standard Changes (Pre-approved)

**Standard Change Catalogue:**
| Change | Pre-approval | Implementation Window |
|--------|--------------|----------------------|
| User creation/modification | Auto-approved | Business hours |
| Security patch (critical) | IT Ops Manager | Within 24 hours |
| Log rotation config | Auto-approved | Any time |
| Monitoring threshold adjustment | Auto-approved | Any time |
| Backup verification | Auto-approved | Any time |

#### 7.2.2 Normal Changes (Require Approval)

**Examples:**
- Configuration changes
- Minor application updates
- Database schema changes
- New report creation
- Workflow modifications
- Integration updates

#### 7.2.3 Emergency Changes (Post-hoc Approval)

**Emergency Change Procedure:**
1. Obtain verbal approval from IT Ops Manager
2. Implement change with minimal testing
3. Document all actions taken
4. Submit post-hoc CR within 24 hours
5. Conduct retrospective review
6. Update CAB on next meeting

**Valid Emergency Reasons:**
- Security vulnerability requiring immediate patching
- System failure requiring configuration change
- Regulatory compliance requirement
- Business-critical function restoration

---

## 8. PROBLEM MANAGEMENT

### 8.1 Problem Identification

#### 8.1.1 Trend Analysis

**Monthly Problem Analysis:**
```bash
# Generate incident trend report
#!/bin/bash
# incident-trends.sh

echo "=== Incident Trend Analysis ==="
echo "Month: $(date +%B %Y)"
echo ""

# Count by category
echo "Incidents by Category:"
grep "ERROR\|CRITICAL" /var/log/odoo/odoo-server.log | \
    awk '{print $5}' | sort | uniq -c | sort -rn | head -20

# Count by module
echo ""
echo "Incidents by Module:"
grep "ERROR" /var/log/odoo/odoo-server.log | \
    grep -oP 'model=[^ ]+' | sort | uniq -c | sort -rn | head -10
```

#### 8.1.2 Root Cause Investigation

**Root Cause Analysis Template:**
```
ROOT CAUSE ANALYSIS (RCA)
Problem ID: PRB-_______
Related Incidents: ___________

PROBLEM STATEMENT:
___________

5 WHY ANALYSIS:
1. Why did this happen? ___________
2. Why? ___________
3. Why? ___________
4. Why? ___________
5. Why? ___________

ROOT CAUSE CATEGORY:
[ ] Hardware
[ ] Software
[ ] Configuration
[ ] Process
[ ] Human Error
[ ] External Factor

ROOT CAUSE:
___________

IMPACT ANALYSIS:
Users Affected: _____
Incidents Caused: _____
Downtime: _____ hours
Financial Impact: BDT _____
```

#### 8.1.3 Known Error Database

**Known Error Record:**
| Error ID | Description | Workaround | Permanent Fix Status |
|----------|-------------|------------|---------------------|
| KE-001 | LC calculation rounding issue | Manual adjustment | In Development |
| KE-002 | Report timeout on large datasets | Date range filter | Planned Q2 |
| KE-003 | Session timeout during batch entry | Save frequently | Under Review |

### 8.2 Permanent Fix Implementation

#### 8.2.1 Solution Design

**Solution Design Document:**
```
SOLUTION DESIGN
Problem ID: ___________

PROPOSED SOLUTION:
___________

TECHNICAL APPROACH:
□ Configuration change
□ Code fix
□ Process change
□ Infrastructure change
□ Training

IMPLEMENTATION PLAN:
Phase 1: ___________ (Due: _____)
Phase 2: ___________ (Due: _____)
Phase 3: ___________ (Due: _____)

TESTING STRATEGY:
___________

ROLLBACK PLAN:
___________
```

#### 8.2.2 Testing

All permanent fixes must undergo:
- Unit testing
- Integration testing
- Performance testing
- User acceptance testing
- Regression testing

#### 8.2.3 Deployment

Follow standard change management process for deploying permanent fixes.

#### 8.2.4 Knowledge Base Update

**Knowledge Base Article Template:**
```
KB ARTICLE
Article ID: KB-_______
Title: ___________
Related Problem: ___________

SYMPTOMS:
___________

CAUSE:
___________

SOLUTION:
___________

PREVENTION:
___________

RELATED ARTICLES:
- ___________

Last Updated: ___________
```

---

## 9. USER SUPPORT

### 9.1 Support Channels

#### 9.1.1 Help Desk System

**Odoo Helpdesk Module:**
- URL: https://erp.smartdistribution.lk/web#action=helpdesk
- Access: All users can create tickets
- Categories: Technical Issue, Feature Request, Training Request, Access Request

#### 9.1.2 Email Support

**Support Email:** support@smartdistribution.lk

**Email Handling:**
- Auto-acknowledgment within 15 minutes
- Triage within 30 minutes
- Assignment within 2 hours

#### 9.1.3 Phone Support

**Support Hotline:** +880 2-XXXXXXX

**Phone Support Hours:**
- Sunday - Thursday: 08:00 - 20:00 BDT
- Saturday: 09:00 - 14:00 BDT
- Friday: Emergency only

#### 9.1.4 Chat Support

**Internal Chat:**
- Microsoft Teams/Slack integration
- Channel: #erp-support
- Response time: < 15 minutes during business hours

### 9.2 SLA Definitions

#### 9.2.1 Response Time Targets

| Priority | First Response | Status Update | Resolution Target |
|----------|---------------|---------------|-------------------|
| P1 - Critical | 15 minutes | Every 30 min | 4 hours |
| P2 - High | 30 minutes | Every 2 hours | 8 hours |
| P3 - Medium | 2 hours | Every 4 hours | 24 hours |
| P4 - Low | 4 hours | Daily | 72 hours |

#### 9.2.2 Priority-Based SLAs

**Priority Determination:**
| Factor | Weight | Scoring |
|--------|--------|---------|
| Number of users affected | 30% | 1 user=1, Dept=5, Company=10 |
| Business impact | 40% | Low=1, Medium=3, High=5, Critical=10 |
| Workaround available | 20% | Yes=1, Partial=3, No=5 |
| Financial impact | 10% | None=1, <10K=2, 10K-100K=3, >100K=5 |

**Priority Score:**
- 1-10: P4 (Low)
- 11-20: P3 (Medium)
- 21-35: P2 (High)
- 36+: P1 (Critical)

### 9.3 Common Support Issues

#### 9.3.1 Password Reset Procedures

**Self-Service Password Reset:**
1. User clicks "Forgot Password" on login page
2. Enters registered email address
3. Receives reset link via email
4. Creates new password meeting policy

**Admin-Assisted Reset:**
```
# As admin, reset user password
# 1. Go to Settings > Users
# 2. Select user
# 3. Click "Change Password"
# 4. Generate temporary password
# 5. Require change on next login
```

#### 9.3.2 Access Request Handling

**Access Request Process:**
1. User submits access request form
2. Department manager approves
3. IT verifies requirements
4. Access granted within 24 hours
5. User notified

**Access Request Form:**
```
ACCESS REQUEST FORM
Date: ___________
Requestor: ___________
Department: ___________

ACCESS REQUIRED:
□ New user account
□ Additional module access
□ Report access
□ Admin rights

BUSINESS JUSTIFICATION:
___________

APPROVALS:
Department Head: ___________
IT Manager: ___________

COMPLETED BY: ___________ DATE: ___________
```

#### 9.3.3 Training Requests

**Training Request Categories:**
- New user onboarding
- Module-specific training
- Process training
- Advanced features
- Refresher training

**Training Scheduling:**
- Group training: Monthly
- Individual training: Within 1 week of request
- Refresher: Quarterly

#### 9.3.4 Bug Reporting

**Bug Report Template:**
```
BUG REPORT
Reported By: ___________
Date: ___________
Module: ___________

DESCRIPTION:
___________

STEPS TO REPRODUCE:
1. ___________
2. ___________
3. ___________

EXPECTED RESULT:
___________

ACTUAL RESULT:
___________

ENVIRONMENT:
Browser: ___________
OS: ___________
User: ___________

ATTACHMENTS:
[ ] Screenshot
[ ] Video recording
[ ] Sample data

SEVERITY: [ ] Critical [ ] High [ ] Medium [ ] Low
```

---

## 10. SYSTEM OPTIMIZATION

### 10.1 Performance Tuning

#### 10.1.1 Query Optimization

**Slow Query Identification:**
```sql
-- Find queries running > 1 second
SELECT 
    substring(query, 1, 100) as query_preview,
    calls,
    round(mean_exec_time::numeric, 2) as avg_time_ms,
    round(total_exec_time::numeric, 2) as total_time_ms
FROM pg_stat_statements
WHERE mean_exec_time > 1000
ORDER BY total_exec_time DESC
LIMIT 20;
```

**Query Optimization Checklist:**
- [ ] Add indexes for WHERE clause columns
- [ ] Add composite indexes for multi-column queries
- [ ] Update table statistics (ANALYZE)
- [ ] Rewrite inefficient queries
- [ ] Implement query result caching

#### 10.1.2 Index Optimization

**Index Maintenance Commands:**
```bash
# Find unused indexes
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    schemaname,
    relname as table,
    indexrelname as index,
    pg_size_pretty(pg_relation_size(indexrelid)) as size,
    idx_scan as scans
FROM pg_stat_user_indexes
WHERE idx_scan = 0
  AND indexrelname NOT LIKE 'pg_toast%'
  AND indexrelname NOT LIKE 'pg_catalog%'
ORDER BY pg_relation_size(indexrelid) DESC;"

# Reindex bloated indexes
REINDEX INDEX CONCURRENTLY idx_sale_order_partner_date;

# Analyze tables for statistics
ANALYZE sale_order;
ANALYZE stock_move;
```

#### 10.1.3 Cache Tuning

**Redis Optimization:**
```bash
# Check Redis memory usage
redis-cli INFO memory

# Check hit/miss ratio
redis-cli INFO stats | grep -E "keyspace_hits|keyspace_misses"

# Eviction policy
redis-cli CONFIG GET maxmemory-policy

# Recommended: allkeys-lru for session storage
redis-cli CONFIG SET maxmemory-policy allkeys-lru
```

**Odoo ORM Cache:**
```python
# Use ormcache decorator for frequently accessed data
from odoo.tools import ormcache

@ormcache('self.id')
def get_cached_data(self):
    return expensive_computation()
```

#### 10.1.4 Worker Configuration

**Worker Calculation:**
```
Workers = (CPU_cores × 2) + 1
Memory = Workers × 1.5 GB
```

**Odoo Configuration:**
```ini
[options]
workers = 9
max_cron_threads = 2
limit_memory_soft = 2147483648
limit_memory_hard = 2684354560
limit_time_cpu = 600
limit_time_real = 1200
```

### 10.2 Database Optimization

#### 10.2.1 Vacuum and Analyze

**Automated Vacuum Script:**
```bash
#!/bin/bash
# optimize-database.sh

echo "Starting database optimization: $(date)"

# Vacuum high-traffic tables
psql -h $DB_HOST -U postgres -d smart_distribution_erp << EOF
VACUUM ANALYZE sale_order;
VACUUM ANALYZE sale_order_line;
VACUUM ANALYZE purchase_order;
VACUUM ANALYZE purchase_order_line;
VACUUM ANALYZE stock_move;
VACUUM ANALYZE stock_picking;
VACUUM ANALYZE account_move;
VACUUM ANALYZE account_move_line;
EOF

echo "Optimization completed: $(date)"
```

#### 10.2.2 Index Rebuilding

**Index Rebuild Script:**
```bash
#!/bin/bash
# rebuild-indexes.sh

echo "Rebuilding indexes..."

psql -h $DB_HOST -U postgres -d smart_distribution_erp << EOF
-- Reindex high-bloat tables
REINDEX TABLE CONCURRENTLY sale_order;
REINDEX TABLE CONCURRENTLY stock_move;
REINDEX TABLE CONCURRENTLY account_move_line;

-- Update statistics
ANALYZE;
EOF

echo "Index rebuild completed: $(date)"
```

#### 10.2.3 Connection Pooling

**PgBouncer Optimization:**
```ini
[pgbouncer]
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 50
min_pool_size = 10
reserve_pool_size = 10
server_idle_timeout = 600
server_lifetime = 3600
```

#### 10.2.4 Query Plan Analysis

**Analyze Query Plans:**
```sql
-- Enable query plan analysis
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT so.name, so.date_order, rp.name as customer
FROM sale_order so
JOIN res_partner rp ON so.partner_id = rp.id
WHERE so.state = 'sale'
  AND so.date_order >= CURRENT_DATE - INTERVAL '30 days';
```

---

## 11. CAPACITY PLANNING

### 11.1 Resource Monitoring

#### 11.1.1 CPU Utilization Trends

**CPU Trend Analysis:**
```bash
# Check CPU usage trends (requires monitoring data)
# Example using Prometheus query
# rate(node_cpu_seconds_total{mode="user"}[5m])

# Current CPU usage
top -bn1 | grep "Cpu(s)"

# Per-process CPU
ps aux --sort=-%cpu | head -20
```

#### 11.1.2 Memory Usage Trends

**Memory Trend Commands:**
```bash
# Current memory usage
free -h

# Memory usage by process
ps aux --sort=-%mem | head -20

# Check for memory leaks in Odoo
grep -i "memory\|oom" /var/log/odoo/odoo-server.log | tail -20
```

#### 11.1.3 Disk Space Trends

**Disk Usage Monitoring:**
```bash
# Current disk usage
df -h

# Directory sizes
du -sh /var/lib/odoo/* /var/lib/postgresql/*

# Database size trend
psql -h $DB_HOST -U postgres -c "
SELECT 
    datname,
    pg_size_pretty(pg_database_size(datname)) as size
FROM pg_database
WHERE datname = 'smart_distribution_erp';"

# Table growth
cat > /tmp/table-growth.sh << 'EOF'
#!/bin/bash
DATE=$(date +%Y%m%d)
psql -h $DB_HOST -U postgres -d smart_distribution_erp -c "
SELECT 
    tablename,
    pg_total_relation_size(schemaname||'.'||tablename) as size_bytes
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC
LIMIT 20;
" > /var/log/db-size-$DATE.log
EOF
chmod +x /tmp/table-growth.sh
```

#### 11.1.4 Network Bandwidth

**Network Monitoring:**
```bash
# Check network interfaces
ip -s link

# Real-time bandwidth
iftop -i eth0

# Connection count
ss -s
```

### 11.2 Growth Projections

#### 11.2.1 User Growth Planning

**User Growth Projection:**
| Year | Current | Projected | Growth Rate |
|------|---------|-----------|-------------|
| Year 1 | 70 | 70 | - |
| Year 2 | 70 | 85 | 21% |
| Year 3 | 85 | 100 | 18% |
| Year 4 | 100 | 120 | 20% |
| Year 5 | 120 | 150 | 25% |

#### 11.2.2 Data Volume Projections

**Database Growth Projection:**
| Year | Database Size | Growth | Storage Required |
|------|--------------|--------|------------------|
| Year 1 | 40 GB | - | 100 GB |
| Year 2 | 60 GB | 50% | 150 GB |
| Year 3 | 85 GB | 42% | 200 GB |
| Year 4 | 115 GB | 35% | 250 GB |
| Year 5 | 150 GB | 30% | 300 GB |

#### 11.2.3 Transaction Volume Planning

**Transaction Growth:**
| Year | Orders/Day | Inventory Moves | Peak TPS |
|------|-----------|-----------------|----------|
| Year 1 | 500 | 2,000 | 10 |
| Year 2 | 1,000 | 4,000 | 25 |
| Year 3 | 2,000 | 8,000 | 50 |
| Year 4 | 3,000 | 12,000 | 75 |
| Year 5 | 4,000 | 16,000 | 100 |

### 11.3 Scaling Recommendations

#### 11.3.1 Horizontal Scaling

**Kubernetes Scaling:**
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: odoo-web-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: odoo-web
  minReplicas: 3
  maxReplicas: 15
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

#### 11.3.2 Vertical Scaling

**Resource Upgrade Path:**
| Phase | Users | CPU/RAM per Pod | DB Instance |
|-------|-------|-----------------|-------------|
| Current | 70 | 2 cores / 4 GB | 4 vCPU / 8 GB |
| Growth | 85 | 2 cores / 4 GB | 4 vCPU / 16 GB |
| Scale | 100 | 4 cores / 8 GB | 8 vCPU / 32 GB |
| Enterprise | 150 | 4 cores / 8 GB | 16 vCPU / 64 GB |

#### 11.3.3 Storage Expansion

**Storage Planning:**
```
CURRENT: 200 GB SSD
GROWTH RATE: 20-25 GB/month

EXPANSION TRIGGERS:
- 70% capacity: Plan expansion
- 80% capacity: Implement expansion
- 90% capacity: Emergency action

EXPANSION PROCEDURE:
1. Request storage increase from cloud provider
2. Expand filesystem
3. Verify PostgreSQL can use new space
4. Update monitoring thresholds
```

---

## 12. APPENDICES

### Appendix A: Quick Reference Commands

#### A.1 System Status Commands
```bash
# Check all services
kubectl get pods -n odoo-production

# Check database
psql -h $DB_HOST -U postgres -c "SELECT version();"

# Check disk space
df -h

# Check memory
free -h

# Check Odoo logs
tail -f /var/log/odoo/odoo-server.log

# Restart Odoo
kubectl rollout restart deployment/odoo-web -n odoo-production
```

#### A.2 PostgreSQL Commands
```bash
# Connect to database
psql -h $DB_HOST -U odoo -d smart_distribution_erp

# List active connections
SELECT * FROM pg_stat_activity WHERE state = 'active';

# Kill query
SELECT pg_terminate_backend(pid);

# Check table size
SELECT pg_size_pretty(pg_total_relation_size('sale_order'));

# Vacuum table
VACUUM ANALYZE sale_order;
```

#### A.3 Odoo CLI Commands
```bash
# Update module
./odoo-bin -c /etc/odoo/odoo.conf -d smart_distribution_erp -u module_name --stop-after-init

# Install module
./odoo-bin -c /etc/odoo/odoo.conf -d smart_distribution_erp -i module_name --stop-after-init

# Database backup
./odoo-bin -c /etc/odoo/odoo.conf -d smart_distribution_erp --backup --backup-dir=/backups

# Run tests
./odoo-bin -c /etc/odoo/odoo.conf -d test_db --test-enable -i module_name --stop-after-init
```

### Appendix B: Monitoring Dashboard URLs

| Dashboard | URL | Access |
|-----------|-----|--------|
| Grafana | https://grafana.smartdistribution.lk | Operations Team |
| Prometheus | https://prometheus.smartdistribution.lk | Operations Team |
| Odoo | https://erp.smartdistribution.lk | All Users |
| Sentry | https://sentry.smartdistribution.lk | Development Team |

### Appendix C: Log File Locations

| Service | Log Location | Rotation |
|---------|-------------|----------|
| Odoo Application | /var/log/odoo/odoo-server.log | Daily |
| PostgreSQL | /var/log/postgresql/postgresql-15-main.log | Daily |
| Nginx Access | /var/log/nginx/access.log | Daily |
| Nginx Error | /var/log/nginx/error.log | Daily |
| System | /var/log/syslog | Daily |
| Kubernetes | kubectl logs | Configurable |

### Appendix D: Configuration File Paths

| Component | Configuration File |
|-----------|-------------------|
| Odoo | /etc/odoo/odoo.conf |
| PostgreSQL | /etc/postgresql/15/main/postgresql.conf |
| PgBouncer | /etc/pgbouncer/pgbouncer.ini |
| Nginx | /etc/nginx/nginx.conf |
| Redis | /etc/redis/redis.conf |
| pgBackRest | /etc/pgbackrest/pgbackrest.conf |

### Appendix E: Templates

#### E.1 Daily Checklist Template
```
DAILY OPERATIONS CHECKLIST
Date: ___________ Shift: ___________
Operator: ___________

MORNING CHECKS (07:30-08:00):
□ System accessibility verified
□ Backup status checked
□ Overnight jobs reviewed
□ Email queue checked
□ Error logs reviewed

MONITORING (Throughout Day):
□ Tickets reviewed at 08:30, 13:00, 17:00
□ Performance metrics checked
□ Disk space monitored
□ Memory usage checked
□ Database connections monitored

EVENING CHECKS (19:30-20:00):
□ Backup job scheduled
□ Scheduled tasks verified
□ Log rotation checked
□ Security logs reviewed
□ Handover notes prepared

ISSUES LOGGED:
1. ___________
2. ___________

Shift Complete: ___________
```

#### E.2 Incident Report Template
```
INCIDENT REPORT
Incident ID: INC-_______
Date: ___________ Time: ___________

SUMMARY:
___________

IMPACT:
Users Affected: _____
Systems Affected: ___________
Business Impact: ___________

TIMELINE:
Detected: ___________
Acknowledged: ___________
Resolved: ___________
Duration: ___________

ROOT CAUSE:
___________

RESOLUTION:
___________

LESSONS LEARNED:
___________

FOLLOW-UP ACTIONS:
1. ___________ (Owner: _____ Due: _____)
2. ___________ (Owner: _____ Due: _____)

Reported By: ___________
```

#### E.3 Change Request Template
```
CHANGE REQUEST (CR-_______)
Title: ___________
Submitted By: ___________ Date: ___________

DESCRIPTION:
___________

JUSTIFICATION:
___________

AFFECTED SYSTEMS:
- ___________
- ___________

SCHEDULE:
Proposed Date: ___________
Duration: ___________
Maintenance Window: [ ] Yes [ ] No

RISK ASSESSMENT:
Impact: [ ] Low [ ] Medium [ ] High
Rollback Available: [ ] Yes [ ] No

APPROVALS:
Technical Review: ___________
IT Ops Manager: ___________
CAB: ___________
```

#### E.4 Maintenance Window Template
```
MAINTENANCE WINDOW NOTIFICATION
Maintenance ID: MW-_______

SCHEDULE:
Date: ___________
Start Time: ___________ BDT
End Time: ___________ BDT
Duration: _____ hours

PURPOSE:
___________

AFFECTED SERVICES:
- ___________
- ___________

IMPACT:
[ ] Complete outage
[ ] Degraded performance
[ ] Specific features unavailable
[ ] No impact (background)

PREPARATION REQUIRED:
[ ] Save all work before maintenance
[ ] Complete urgent transactions
[ ] No action required

CONTACT:
For urgent issues: +880 1XXX-XXXXXX

IT Operations Team
Smart Distribution (Pvt.) Ltd
```

#### E.5 Weekly Report Template
```
WEEKLY OPERATIONS REPORT
Week: ___________
Period: ___________ to ___________

AVAILABILITY:
Uptime: _____%
Downtime: _____ minutes
Incidents: _____

PERFORMANCE:
Avg Response Time: _____ ms
Peak CPU: _____%
Peak Memory: _____%
Database Connections (Avg): _____

WORK COMPLETED:
1. ___________
2. ___________

ISSUES ENCOUNTERED:
1. ___________
2. ___________

PLANNED FOR NEXT WEEK:
1. ___________
2. ___________

Prepared By: ___________
```

#### E.6 Handover Template
```
SHIFT HANDOVER
Date: ___________
Outgoing: ___________ Incoming: ___________
Time: ___________

SYSTEM STATUS:
[ ] All systems normal
[ ] Issues noted (see below)

OUTSTANDING ISSUES:
1. ___________
   Priority: [ ] P1 [ ] P2 [ ] P3 [ ] P4
   Status: ___________
   Next Action: ___________

2. ___________
   Priority: [ ] P1 [ ] P2 [ ] P3 [ ] P4
   Status: ___________
   Next Action: ___________

SCHEDULED TASKS:
□ ___________ at ___________
□ ___________ at ___________

SPECIAL INSTRUCTIONS:
___________

ACKNOWLEDGED: ___________
```

### Appendix F: Bangladesh Business Calendar 2026

| Month | Working Days | Key Dates |
|-------|--------------|-----------|
| January | 22 | - |
| February | 20 | Feb 21 - Language Day |
| March | 21 | Mar 17 - Bangabandhu Day, Mar 26 - Independence Day |
| April | 19 | Apr 14 - Pohela Boishakh |
| May | 20 | May 1 - May Day |
| June | 20 | Eid-ul-Fitr (dates TBD) |
| July | 22 | - |
| August | 21 | - |
| September | 21 | - |
| October | 20 | Durga Puja (dates TBD) |
| November | 22 | - |
| December | 20 | Dec 16 - Victory Day |

**Bangladesh Bank Holidays:** Follows government holidays plus special bank holidays.

### Appendix G: Emergency Contact Card

```
╔═══════════════════════════════════════════════════════════╗
║     SMART DISTRIBUTION ERP - EMERGENCY CONTACTS           ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║  IT Operations Manager                                    ║
║  Phone: +880 1XXX-XXXXXX                                  ║
║  Email: ops.manager@smartdistribution.lk                  ║
║                                                           ║
║  Senior System Administrator                              ║
║  Phone: +880 1XXX-XXXXXX                                  ║
║  Email: sr.admin@smartdistribution.lk                     ║
║                                                           ║
║  Database Administrator                                   ║
║  Phone: +880 1XXX-XXXXXX                                  ║
║  Email: dba@smartdistribution.lk                          ║
║                                                           ║
║  Unisoft Solutions (Vendor Support)                       ║
║  Phone: +880 2-XXXXXXX                                    ║
║  Email: emergency@unisoftsolutions.com                    ║
║                                                           ║
║  DigitalOcean Support                                     ║
║  https://cloud.digitalocean.com/support                   ║
║                                                           ║
╠═══════════════════════════════════════════════════════════╣
║  System Status: https://status.smartdistribution.lk       ║
║  ERP URL: https://erp.smartdistribution.lk                ║
╚═══════════════════════════════════════════════════════════╝
```

---

**Document Control**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Lead Operations Engineer | Initial release |

**Document Approval**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| IT Operations Manager | | | |
| Senior System Administrator | | | |
| Project Manager | | | |
| IT Director | | | |

---

*End of Document - OPS-001 Operations and Maintenance Guide*
