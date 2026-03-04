# Operations Manual
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-001-OM |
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
| 1.0 | Feb 8, 2026 | Ops Lead | Complete operations manual | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Operations Overview](#2-operations-overview)
3. [Operational Procedures](#3-operational-procedures)
4. [System Monitoring](#4-system-monitoring)
5. [Incident Management](#5-incident-management)
6. [Maintenance Windows](#6-maintenance-windows)
7. [Emergency Procedures](#7-emergency-procedures)
8. [Contact Information](#8-contact-information)

---

## 1. Introduction

### 1.1 Purpose

This Operations Manual provides comprehensive guidance for the daily operation, monitoring, and maintenance of the Smart Distribution D2C E-Commerce Platform. It serves as the primary reference for operations staff responsible for ensuring system availability, performance, and reliability.

### 1.2 Scope

This manual covers:
- Daily operational procedures
- System monitoring and health checks
- Incident detection and response
- Routine maintenance activities
- Emergency response procedures
- Escalation protocols

### 1.3 Target Systems

| System | Environment | URL |
|--------|-------------|-----|
| E-Commerce Website | Production | https://shop.smartdistributionbd.com |
| E-Commerce Website | Staging | https://staging.smartdistributionbd.com |
| Odoo Backend | Production | https://erp.smartdistributionbd.com |
| Admin Dashboard | Production | https://admin.smartdistributionbd.com |

### 1.4 Operational Hours

| Day | Hours | Support Level |
|-----|-------|---------------|
| Sunday - Thursday | 08:00 - 22:00 | Full Support |
| Friday - Saturday | 10:00 - 18:00 | Limited Support |
| Public Holidays | On-call only | Emergency Only |

---

## 2. Operations Overview

### 2.1 Operations Team Structure

```
┌─────────────────────────────────────────────────────────────┐
│                    OPERATIONS MANAGER                        │
│                   ( escalation@smartdist.com )               │
└───────────────────────┬─────────────────────────────────────┘
                        │
        ┌───────────────┼───────────────┐
        │               │               │
┌───────▼──────┐ ┌──────▼──────┐ ┌──────▼──────┐
│ L1 Support   │ │ L2 Support  │ │ L3 Support  │
│ (Shift A/B)  │ │ (Backend)   │ │ (Dev/Infra) │
│ 08:00-20:00  │ │ 09:00-18:00 │ │ On-Call     │
└──────────────┘ └─────────────┘ └─────────────┘
```

### 2.2 Key Responsibilities

| Role | Responsibilities |
|------|-----------------|
| **Operations Manager** | Overall system health, major incident coordination, stakeholder communication |
| **L1 Support** | First response, ticket triage, basic troubleshooting, user assistance |
| **L2 Support** | Complex issue resolution, system administration, database queries |
| **L3 Support** | Code-level debugging, infrastructure issues, architectural decisions |

### 2.3 Operational Tools

| Tool | Purpose | URL/Access |
|------|---------|------------|
| Grafana | Monitoring Dashboards | https://grafana.smartdistributionbd.com |
| Prometheus | Metrics Collection | Internal |
| Kibana | Log Aggregation | https://logs.smartdistributionbd.com |
| PagerDuty | Incident Alerting | https://smartdistribution.pagerduty.com |
| Jira | Ticket Management | https://smartdistribution.atlassian.net |
| Confluence | Documentation | https://smartdistribution.atlassian.net/wiki |

---

## 3. Operational Procedures

### 3.1 Shift Handover Procedure

**Frequency:** Every shift change (08:00, 20:00)

#### Step-by-Step Process:

1. **Review Active Incidents (10 minutes)**
   - Check Jira dashboard for open tickets
   - Review incident status and progress
   - Note any escalated issues

2. **System Health Review (10 minutes)**
   - Check Grafana dashboards
   - Review overnight alerts (if applicable)
   - Verify backup completion status

3. **Handover Documentation (10 minutes)**
   ```
   Shift Handover Template:
   
   Date: [YYYY-MM-DD]
   Outgoing: [Name] | Incoming: [Name]
   
   Active Incidents:
   - INC-XXX: [Brief description] - Status: [Status]
   
   System Status:
   - Website: [Healthy/Degraded/Down]
   - Database: [Healthy/Degraded/Down]
   - APIs: [Healthy/Degraded/Down]
   
   Scheduled Activities:
   - [Activity] at [Time]
   
   Notes:
   - [Any important notes]
   ```

### 3.2 Morning Startup Checklist

**Time:** 08:00 - 08:30 daily

| # | Task | Command/URL | Expected Result | Check |
|---|------|-------------|-----------------|-------|
| 1 | Verify website accessibility | `curl -I https://shop.smartdistributionbd.com` | HTTP 200 | ☐ |
| 2 | Check homepage load time | GTMetrix or PageSpeed | < 3 seconds | ☐ |
| 3 | Verify SSL certificate validity | SSL Labs Test | Grade A+ | ☐ |
| 4 | Check database connectivity | Grafana PostgreSQL dashboard | Connection active | ☐ |
| 5 | Review overnight error logs | Kibana dashboard | No critical errors | ☐ |
| 6 | Verify payment gateway status | SSLCommerz/bKash status pages | All operational | ☐ |
| 7 | Check disk space | Grafana node exporter | < 80% usage | ☐ |
| 8 | Verify backup completion | Backup dashboard | Last backup: success | ☐ |
| 9 | Check queue processing | Celery Flower dashboard | No backlog | ☐ |
| 10 | Review security alerts | WAF dashboard | No active threats | ☐ |

### 3.3 Evening Shutdown Checklist

**Time:** 21:30 - 22:00 daily

| # | Task | Check |
|---|------|-------|
| 1 | Schedule nightly backup | ☐ |
| 2 | Clear temporary files and caches | ☐ |
| 3 | Review day's error logs | ☐ |
| 4 | Document any incidents or anomalies | ☐ |
| 5 | Verify all scheduled jobs completed | ☐ |
| 6 | Handover to night shift (if applicable) | ☐ |

---

## 4. System Monitoring

### 4.1 Critical Metrics Dashboard

Access: https://grafana.smartdistributionbd.com/d/operations-overview

#### Key Performance Indicators (KPIs)

| Metric | Warning Threshold | Critical Threshold | Response Time |
|--------|------------------|-------------------|---------------|
| Website Response Time | > 2s | > 5s | Immediate |
| Error Rate | > 1% | > 5% | Immediate |
| CPU Usage | > 70% | > 90% | 15 minutes |
| Memory Usage | > 80% | > 95% | 15 minutes |
| Disk Usage | > 80% | > 90% | 30 minutes |
| Database Connections | > 80% | > 95% | 10 minutes |
| Queue Depth | > 1000 | > 5000 | 5 minutes |
| SSL Expiry | < 30 days | < 7 days | Daily |

### 4.2 Monitoring Alert Response Matrix

| Alert Level | Response Time | Escalation | Notification Channels |
|-------------|---------------|------------|----------------------|
| **INFO** | N/A | None | Email digest |
| **WARNING** | 30 minutes | L1 Support | Slack #ops-alerts |
| **CRITICAL** | 5 minutes | L2 Support | Slack, SMS, PagerDuty |
| **EMERGENCY** | Immediate | L3 + Management | All channels + Phone |

### 4.3 Health Check Endpoints

| Service | Health Check URL | Expected Response |
|---------|------------------|-------------------|
| Website | `https://shop.smartdistributionbd.com/api/health` | `{"status":"ok"}` |
| API | `https://api.smartdistributionbd.com/health` | `{"status":"ok"}` |
| Database | Internal check | Connection successful |
| Redis | Internal check | PONG |
| Celery | Flower dashboard | Workers active |

---

## 5. Incident Management

### 5.1 Incident Severity Levels

| Level | Description | Examples | Response Time | Resolution Target |
|-------|-------------|----------|---------------|-------------------|
| **P1 - Critical** | Complete service outage | Website down, payment failure | 15 minutes | 4 hours |
| **P2 - High** | Major functionality impaired | Checkout broken, login issues | 30 minutes | 8 hours |
| **P3 - Medium** | Partial functionality affected | Slow performance, minor bugs | 2 hours | 24 hours |
| **P4 - Low** | Minor issues, workarounds exist | Cosmetic issues, documentation | 4 hours | 72 hours |

### 5.2 Incident Response Procedure

#### Step 1: Detection and Logging (0-5 minutes)
1. Acknowledge alert in PagerDuty
2. Create Jira incident ticket
3. Log incident in #incidents Slack channel

#### Step 2: Initial Assessment (5-15 minutes)
1. Determine scope of impact
2. Identify affected users/systems
3. Assess if rollback is needed
4. Classify severity level

#### Step 3: Communication (15-30 minutes)
1. Notify stakeholders based on severity:
   - P1: Immediate call to Operations Manager + Management
   - P2: Slack notification to #operations
   - P3/P4: Jira comment update

#### Step 4: Resolution (Variable)
1. Apply fix or workaround
2. Verify resolution
3. Document actions taken
4. Update status page if customer-facing

#### Step 5: Post-Incident (Within 24 hours)
1. Complete incident report
2. Schedule post-mortem (P1/P2)
3. Update runbooks if needed

### 5.3 Status Page Updates

Access: https://status.smartdistributionbd.com

Update triggers:
- Any P1 incident (immediate)
- Any P2 incident affecting customers (within 30 minutes)
- Scheduled maintenance (24 hours advance)

---

## 6. Maintenance Windows

### 6.1 Scheduled Maintenance Calendar

| Day | Time | Activity | Duration |
|-----|------|----------|----------|
| Sunday | 02:00 - 04:00 | Security patches | 2 hours |
| Wednesday | 02:00 - 03:00 | Database maintenance | 1 hour |
| Last Saturday | 01:00 - 05:00 | Major releases | 4 hours |

### 6.2 Maintenance Procedure

#### Pre-Maintenance (T-24 hours)
- [ ] Announce maintenance window to customers
- [ ] Update status page
- [ ] Notify all stakeholders
- [ ] Prepare rollback plan
- [ ] Verify backup completion

#### During Maintenance
- [ ] Enable maintenance page if required
- [ ] Execute maintenance tasks
- [ ] Monitor system metrics
- [ ] Document any issues

#### Post-Maintenance
- [ ] Run smoke tests
- [ ] Verify all services operational
- [ ] Disable maintenance page
- [ ] Send completion notification
- [ ] Monitor for 2 hours post-maintenance

---

## 7. Emergency Procedures

### 7.1 Emergency Contacts

| Role | Name | Phone | Email |
|------|------|-------|-------|
| Operations Manager | [Name] | +880-1XXX-XXXXXX | ops.manager@smartdistributionbd.com |
| CTO | [Name] | +880-1XXX-XXXXXX | cto@smartdistributionbd.com |
| Infrastructure Lead | [Name] | +880-1XXX-XXXXXX | infra@smartdistributionbd.com |
| Database Administrator | [Name] | +880-1XXX-XXXXXX | dba@smartdistributionbd.com |
| Cloud Provider Support | AWS/DigitalOcean | See contract | - |

### 7.2 Emergency Scenarios

#### Scenario 1: Complete Website Outage

1. **Immediate Actions (0-5 minutes)**
   - Check CloudFlare status
   - Verify load balancer health
   - Check Kubernetes pod status

2. **Recovery Actions (5-30 minutes)**
   - Restart affected services
   - Scale up pod replicas if needed
   - Check database connectivity

3. **Communication**
   - Update status page
   - Notify stakeholders
   - Post on social media if extended

#### Scenario 2: Database Failure

1. **Immediate Actions**
   - Verify replica status
   - Initiate failover if primary is down
   - Check disk space and logs

2. **Recovery Actions**
   - Promote replica to primary
   - Update connection strings
   - Restore from backup if needed

3. **Post-Recovery**
   - Verify data integrity
   - Analyze root cause
   - Document lessons learned

#### Scenario 3: Security Breach

1. **Immediate Actions**
   - Isolate affected systems
   - Preserve logs and evidence
   - Notify security team

2. **Investigation**
   - Analyze attack vector
   - Determine scope of breach
   - Check for data exfiltration

3. **Recovery**
   - Apply security patches
   - Reset compromised credentials
   - Implement additional controls

---

## 8. Contact Information

### 8.1 Internal Contacts

| Team | Slack Channel | Email | Escalation |
|------|--------------|-------|------------|
| Operations | #operations | operations@smartdistributionbd.com | Operations Manager |
| Development | #dev-team | dev@smartdistributionbd.com | Tech Lead |
| Infrastructure | #infrastructure | infra@smartdistributionbd.com | Infrastructure Lead |
| Database | #database | dba@smartdistributionbd.com | DBA Lead |
| Security | #security | security@smartdistributionbd.com | CISO |

### 8.2 External Vendor Contacts

| Vendor | Support Portal | Phone | Escalation |
|--------|---------------|-------|------------|
| AWS | aws.amazon.com/support | N/A | Enterprise Support |
| CloudFlare | dash.cloudflare.com | N/A | Business Plan |
| SSLCommerz | support.sslcommerz.com | N/A | Account Manager |
| Pathao | merchant.pathao.com | N/A | Partner Support |

---

## Appendix A: Quick Reference Commands

### Kubernetes Commands
```bash
# Check pod status
kubectl get pods -n production

# Check logs
kubectl logs -f deployment/web -n production

# Scale deployment
kubectl scale deployment web --replicas=5 -n production

# Restart deployment
kubectl rollout restart deployment/web -n production
```

### Database Commands
```bash
# Check database connections
psql -h $DB_HOST -U $DB_USER -c "SELECT count(*) FROM pg_stat_activity;"

# Check database size
psql -h $DB_HOST -U $DB_USER -c "SELECT pg_size_pretty(pg_database_size('smart_dist'));"

# Check slow queries
psql -h $DB_HOST -U $DB_USER -c "SELECT * FROM pg_stat_statements ORDER BY total_time DESC LIMIT 10;"
```

### Odoo Commands
```bash
# Restart Odoo service
sudo systemctl restart odoo

# Check Odoo logs
sudo tail -f /var/log/odoo/odoo.log

# Update module
./odoo-bin -c /etc/odoo.conf -u sd_ecommerce_website --stop-after-init
```

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026  
**Distribution:** Operations, Infrastructure, Management

---
*End of Operations Manual*
