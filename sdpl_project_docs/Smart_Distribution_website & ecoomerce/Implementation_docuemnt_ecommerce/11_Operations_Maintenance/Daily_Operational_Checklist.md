# Daily Operational Checklist
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-003-DOC |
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
| 1.0 | Feb 8, 2026 | Ops Lead | Complete checklist | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Morning Checklist (08:00 - 09:00)](#2-morning-checklist-0800---0900)
3. [Midday Checklist (12:00 - 13:00)](#3-midday-checklist-1200---1300)
4. [Evening Checklist (17:00 - 18:00)](#4-evening-checklist-1700---1800)
5. [End of Day Checklist (21:00 - 22:00)](#5-end-of-day-checklist-2100---2200)
6. [Weekend Checklist](#6-weekend-checklist)
7. [Emergency Procedures](#7-emergency-procedures)

---

## 1. Introduction

### 1.1 Purpose

This Daily Operational Checklist provides a structured framework for operations staff to perform routine checks and ensure the Smart Distribution E-Commerce Platform operates smoothly throughout the day.

### 1.2 How to Use This Document

1. Print or access the digital checklist at shift start
2. Complete each item in sequence
3. Mark each item with: ☐ (pending), ☑ (completed), or N/A (not applicable)
4. Note any issues or anomalies in the comments section
5. Sign off at the end of each checklist period
6. Escalate any critical findings immediately

### 1.3 Shift Information

| Shift | Time | Primary Responsibility |
|-------|------|----------------------|
| Morning | 08:00 - 16:00 | L1 Support Team A |
| Evening | 16:00 - 00:00 | L1 Support Team B |
| Night | 00:00 - 08:00 | On-call only |

---

## 2. Morning Checklist (08:00 - 09:00)

### System Health Verification

**Operator Name:** _________________ **Date:** _________________ **Shift:** Morning

#### 2.1 Website Availability

| # | Check Item | Method | Expected Result | Status | Notes |
|---|------------|--------|-----------------|--------|-------|
| 1 | Homepage loads | Browser visit | < 3 seconds load time | ☐ | |
| 2 | SSL certificate valid | SSL Labs test | Grade A+ | ☐ | |
| 3 | Mobile site functional | Mobile browser | No errors | ☐ | |
| 4 | CDN functioning | CloudFlare status | Operational | ☐ | |
| 5 | All regions accessible | VPN checks | Global access OK | ☐ | |

#### 2.2 Application Services

| # | Check Item | Command/URL | Expected Result | Status | Notes |
|---|------------|-------------|-----------------|--------|-------|
| 6 | API health check | `/api/health` | `{"status":"ok"}` | ☐ | |
| 7 | Odoo backend | Login test | Successful login | ☐ | |
| 8 | Admin dashboard | Access test | Dashboard loads | ☐ | |
| 9 | Search functionality | Test query | Results returned | ☐ | |
| 10 | Product pages | Random sample | Pages load | ☐ | |

#### 2.3 Database Status

| # | Check Item | Dashboard | Expected Result | Status | Notes |
|---|------------|-----------|-----------------|--------|-------|
| 11 | PostgreSQL primary | Grafana | Status: UP | ☐ | |
| 12 | PostgreSQL replicas | Grafana | Replication lag < 1s | ☐ | |
| 13 | Connection pool | Grafana | < 80% utilized | ☐ | |
| 14 | Query performance | Grafana | Avg query < 100ms | ☐ | |
| 15 | Backup status | Backup dashboard | Last backup: SUCCESS | ☐ | |

#### 2.4 Infrastructure Metrics

| # | Check Item | Metric | Threshold | Status | Notes |
|---|------------|--------|-----------|--------|-------|
| 16 | CPU Usage | < 70% | Per node | ☐ | |
| 17 | Memory Usage | < 80% | Per node | ☐ | |
| 18 | Disk Usage | < 80% | All volumes | ☐ | |
| 19 | Network I/O | Normal range | Baseline ±20% | ☐ | |
| 20 | Load Balancer | Health checks | All targets healthy | ☐ | |

#### 2.5 Cache & Queue Status

| # | Check Item | Tool | Expected Result | Status | Notes |
|---|------------|------|-----------------|--------|-------|
| 21 | Redis cluster | Redis CLI | All nodes connected | ☐ | |
| 22 | Redis memory | Grafana | < 80% used | ☐ | |
| 23 | Celery workers | Flower dashboard | All workers active | ☐ | |
| 24 | Task queue depth | Flower | < 1000 pending | ☐ | |
| 25 | Failed tasks | Flower | 0 unhandled failures | ☐ | |

#### 2.6 Payment Systems

| # | Check Item | Source | Expected Result | Status | Notes |
|---|------------|--------|-----------------|--------|-------|
| 26 | SSLCommerz status | Status page | Operational | ☐ | |
| 27 | bKash status | Status page | Operational | ☐ | |
| 28 | Nagad status | Status page | Operational | ☐ | |
| 29 | Yesterday's settlements | Gateway reports | All matched | ☐ | |
| 30 | Failed payment rate | Odoo reports | < 2% | ☐ | |

#### 2.7 Security Status

| # | Check Item | Dashboard | Expected Result | Status | Notes |
|---|------------|-----------|-----------------|--------|-------|
| 31 | WAF alerts | CloudFlare | No critical alerts | ☐ | |
| 32 | Failed logins | Kibana | < 10 attempts/hour | ☐ | |
| 33 | Suspicious traffic | WAF | No DDoS detected | ☐ | |
| 34 | SSL expiry | Cert monitor | > 30 days remaining | ☐ | |
| 35 | Vulnerability scans | Security dashboard | No critical findings | ☐ | |

#### 2.8 Overnight Processing

| # | Check Item | Location | Expected Result | Status | Notes |
|---|------------|----------|-----------------|--------|-------|
| 36 | Nightly backup | Backup system | Completed | ☐ | |
| 37 | Report generation | Email/files | Reports received | ☐ | |
| 38 | Log rotation | Server | No disk space issues | ☐ | |
| 39 | Automated syncs | Integration logs | All successful | ☐ | |
| 40 | Data cleanup | Cron logs | Completed | ☐ | |

### Morning Sign-Off

**Checklist Completed:** ☐ Yes ☐ No (if No, specify reason: _________________)

**Issues Found:**
- ☐ None
- ☐ Minor (documented below)
- ☐ Critical (escalated to: _________________)

**Comments:**
_____________________________________________________________________________
_____________________________________________________________________________

**Operator Signature:** _________________ **Time:** _________________

---

## 3. Midday Checklist (12:00 - 13:00)

### Peak Hours Monitoring

**Operator Name:** _________________ **Date:** _________________

#### 3.1 Traffic & Performance

| # | Check Item | Metric | Threshold | Status | Notes |
|---|------------|--------|-----------|--------|-------|
| 1 | Page load time | GTMetrix | < 3 seconds | ☐ | |
| 2 | Error rate | Grafana | < 1% | ☐ | |
| 3 | Concurrent users | Analytics | Normal range | ☐ | |
| 4 | Server response time | APM | < 500ms | ☐ | |
| 5 | Cart abandonment rate | Analytics | < 70% | ☐ | |

#### 3.2 Order Processing

| # | Check Item | Dashboard | Expected Result | Status | Notes |
|---|------------|-----------|-----------------|--------|-------|
| 6 | Orders in queue | Odoo | Processing normally | ☐ | |
| 7 | Payment success rate | Gateway | > 95% | ☐ | |
| 8 | Inventory sync status | Integration | All channels synced | ☐ | |
| 9 | Shipping label generation | Courier | Working normally | ☐ | |
| 10 | Email notifications | Mail logs | Sending correctly | ☐ | |

#### 3.3 Integration Health

| # | Check Item | Status Page | Expected Result | Status | Notes |
|---|------------|-------------|-----------------|--------|-------|
| 11 | Rokomari API | Internal check | Response < 2s | ☐ | |
| 12 | Foodpanda API | Internal check | Response < 2s | ☐ | |
| 13 | Pathao Courier | API test | Response < 2s | ☐ | |
| 14 | Redx Courier | API test | Response < 2s | ☐ | |
| 15 | SMS Gateway | Test SMS | Delivery < 30s | ☐ | |

#### 3.4 Customer Support

| # | Check Item | Metric | Threshold | Status | Notes |
|---|------------|--------|-----------|--------|-------|
| 16 | Open tickets | Jira | < 20 open | ☐ | |
| 17 | Ticket response time | Jira | < 30 minutes | ☐ | |
| 18 | High priority tickets | Jira | < 5 open | ☐ | |
| 19 | Escalated tickets | Jira | Reviewed | ☐ | |
| 20 | Customer complaints | CS dashboard | < 5 today | ☐ | |

### Midday Sign-Off

**Checklist Completed:** ☐ Yes ☐ No

**Comments:**
_____________________________________________________________________________

**Operator Signature:** _________________ **Time:** _________________

---

## 4. Evening Checklist (17:00 - 18:00)

### Afternoon Status Review

**Operator Name:** _________________ **Date:** _________________ **Shift:** Evening

#### 4.1 System Performance Review

| # | Check Item | Metric | Expected | Status | Notes |
|---|------------|--------|----------|--------|-------|
| 1 | Average response time | Grafana | < 500ms | ☐ | |
| 2 | 95th percentile latency | Grafana | < 1000ms | ☐ | |
| 3 | Database query time | Grafana | < 100ms avg | ☐ | |
| 4 | Cache hit ratio | Redis | > 85% | ☐ | |
| 5 | Error log entries | Kibana | < 50 for day | ☐ | |

#### 4.2 Business Metrics Review

| # | Check Item | Source | Expected | Status | Notes |
|---|------------|--------|----------|--------|-------|
| 6 | Today's orders | Odoo | Compare to yesterday | ☐ | |
| 7 | Revenue vs. target | Dashboard | > 90% of daily target | ☐ | |
| 8 | Conversion rate | Analytics | > 2% | ☐ | |
| 9 | Average order value | Analytics | Trending stable/up | ☐ | |
| 10 | New registrations | Analytics | Normal range | ☐ | |

#### 4.3 Outstanding Issues

| # | Check Item | Action | Status | Notes |
|---|------------|--------|--------|-------|
| 11 | Morning issues resolved | Review tickets | ☐ | |
| 12 | Pending deployments | Check with Dev | ☐ | |
| 13 | Scheduled maintenance | Verify notifications | ☐ | |
| 14 | Customer escalations | Review with CS | ☐ | |
| 15 | Vendor issues | Check all partners | ☐ | |

#### 4.4 Preparation for Peak Hours

| # | Check Item | Action | Status | Notes |
|---|------------|--------|--------|-------|
| 16 | Scale check | Verify auto-scaling ready | ☐ | |
| 17 | Alert thresholds | Confirm settings | ☐ | |
| 18 | On-call engineer | Confirm availability | ☐ | |
| 19 | Emergency contacts | Verify updated list | ☐ | |
| 20 | Rollback procedures | Quick access ready | ☐ | |

### Evening Sign-Off

**Checklist Completed:** ☐ Yes ☐ No

**Shift Handover Notes:**
_____________________________________________________________________________
_____________________________________________________________________________

**Outgoing Operator:** _________________ **Time:** _________________
**Incoming Operator:** _________________ **Time:** _________________

---

## 5. End of Day Checklist (21:00 - 22:00)

### Day-End Procedures

**Operator Name:** _________________ **Date:** _________________

#### 5.1 Daily Statistics

| # | Metric | Today's Value | Yesterday | Notes |
|---|--------|---------------|-----------|-------|
| 1 | Total Orders | _______ | _______ | |
| 2 | Total Revenue (BDT) | _______ | _______ | |
| 3 | Unique Visitors | _______ | _______ | |
| 4 | New Registrations | _______ | _______ | |
| 5 | Conversion Rate | _______% | _______% | |
| 6 | Average Order Value | _______ | _______ | |
| 7 | Support Tickets Created | _______ | _______ | |
| 8 | System Uptime | _______% | _______% | |

#### 5.2 End-of-Day Tasks

| # | Task | Action | Status | Notes |
|---|------|--------|--------|-------|
| 9 | Verify all orders processed | Check Odoo | ☐ | |
| 10 | Confirm payment reconciliation | Finance check | ☐ | |
| 11 | Verify inventory sync | All channels | ☐ | |
| 12 | Check failed jobs | Celery/Flower | ☐ | |
| 13 | Review security alerts | WAF/Logs | ☐ | |

#### 5.3 Night Processing Setup

| # | Task | Action | Status | Notes |
|---|------|--------|--------|-------|
| 14 | Schedule nightly backup | Verify cron | ☐ | |
| 15 | Enable report generation | Confirm settings | ☐ | |
| 16 | Set up log rotation | Check disk space | ☐ | |
| 17 | Verify automated syncs | Check schedule | ☐ | |
| 18 | Queue cleanup jobs | Review cron | ☐ | |

#### 5.4 Communication & Documentation

| # | Task | Action | Status | Notes |
|---|------|--------|--------|-------|
| 19 | Update incident log | Document day's events | ☐ | |
| 20 | Send daily report | Email to stakeholders | ☐ | |
| 21 | Update status page | If any issues | ☐ | |
| 22 | Handover to night shift | Briefing (if applicable) | ☐ | |
| 23 | Lock sensitive areas | Physical security | ☐ | |

### End of Day Sign-Off

**Checklist Completed:** ☐ Yes ☐ No

**Outstanding Items for Tomorrow:**
_____________________________________________________________________________
_____________________________________________________________________________

**Operator Signature:** _________________ **Time:** _________________
**Supervisor Review:** _________________ **Time:** _________________

---

## 6. Weekend Checklist

### Saturday & Sunday Monitoring

**Operator Name:** _________________ **Date:** _________________

#### 6.1 Reduced Service Level Checks

| # | Check Item | Frequency | Status | Notes |
|---|------------|-----------|--------|-------|
| 1 | Website availability | Every 4 hours | ☐ | |
| 2 | Payment gateway status | Every 4 hours | ☐ | |
| 3 | Critical alerts | Continuous | ☐ | |
| 4 | Backup completion | Daily | ☐ | |
| 5 | Security monitoring | Continuous | ☐ | |

#### 6.2 Weekend-Specific Tasks

| # | Task | Action | Status | Notes |
|---|------|--------|--------|-------|
| 6 | Weekly report preparation | Compile data | ☐ | |
| 7 | Capacity planning review | Analyze trends | ☐ | |
| 8 | Patch deployment (if scheduled) | Follow procedure | ☐ | |
| 9 | Log archive verification | Check storage | ☐ | |
| 10 | System optimization review | Performance analysis | ☐ | |

---

## 7. Emergency Procedures

### 7.1 Immediate Response Actions

If critical issue detected during checklist:

1. **STOP** - Do not proceed with remaining checks
2. **ASSESS** - Determine scope and impact
3. **ALERT** - Notify appropriate team member
4. **DOCUMENT** - Record time and initial observations
5. **RESPOND** - Begin resolution per incident management procedure

### 7.2 Escalation Matrix

| Severity | Contact | Response Time | Phone |
|----------|---------|---------------|-------|
| Critical (P1) | Operations Manager | Immediate | +880-XXXX |
| High (P2) | L2 Support Lead | 15 minutes | +880-XXXX |
| Medium (P3) | L1 Support Lead | 1 hour | Slack/Email |
| Low (P4) | Next shift | Next business day | Email |

### 7.3 Emergency Contacts Quick Reference

```
PRIMARY CONTACTS:
Operations Manager: +880-1XXX-XXXXXX
Infrastructure Lead: +880-1XXX-XXXXXX
Database Admin: +880-1XXX-XXXXXX

VENDOR SUPPORT:
AWS Support: aws.amazon.com/support
CloudFlare: dash.cloudflare.com
SSLCommerz: support@sslcommerz.com

INTERNAL TOOLS:
Grafana: https://grafana.smartdistributionbd.com
PagerDuty: https://smartdistribution.pagerduty.com
Jira: https://smartdistribution.atlassian.net
```

---

## Appendix A: Monthly Checklist Summary

### Daily Checklist Completion Tracking

| Date | Morning | Midday | Evening | EOD | Issues |
|------|---------|--------|---------|-----|--------|
| 1 | ☐ | ☐ | ☐ | ☐ | |
| 2 | ☐ | ☐ | ☐ | ☐ | |
| 3 | ☐ | ☐ | ☐ | ☐ | |
| ... | | | | | |
| 31 | ☐ | ☐ | ☐ | ☐ | |

### Monthly Statistics Summary

| Metric | Target | Actual | Variance |
|--------|--------|--------|----------|
| Average Uptime | 99.9% | | |
| Avg Response Time | < 500ms | | |
| Total Orders | - | | |
| Total Revenue | - | | |
| Support Tickets | - | | |
| Security Incidents | 0 | | |

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026  
**Print Date:** _________________

---
*End of Daily Operational Checklist*
