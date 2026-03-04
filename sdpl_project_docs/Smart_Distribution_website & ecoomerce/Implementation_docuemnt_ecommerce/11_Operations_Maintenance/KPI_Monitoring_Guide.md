# KPI Monitoring Guide
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-020-KPI |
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
| 1.0 | Feb 8, 2026 | Ops Lead | Complete guide | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [KPI Categories](#2-kpi-categories)
3. [Technical KPIs](#3-technical-kpis)
4. [Business KPIs](#4-business-kpis)
5. [Operational KPIs](#5-operational-kpis)
6. [Customer KPIs](#6-customer-kpis)
7. [KPI Dashboards](#7-kpi-dashboards)
8. [Reporting and Reviews](#8-reporting-and-reviews)

---

## 1. Introduction

### 1.1 Purpose

This document defines the Key Performance Indicators (KPIs) for monitoring the health and performance of the Smart Distribution E-Commerce Platform.

### 1.2 KPI Framework

| Category | Purpose | Review Frequency |
|----------|---------|------------------|
| Technical | System health and performance | Real-time |
| Business | Commercial success | Daily |
| Operational | Efficiency and quality | Weekly |
| Customer | User experience | Monthly |

---

## 2. KPI Categories

### 2.1 KPI Hierarchy

```
┌─────────────────────────────────────────────────────────────┐
│                    EXECUTIVE KPIs                           │
│         (Revenue, Growth, Market Share)                     │
└───────────────────────────┬─────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            │               │               │
            ▼               ▼               ▼
    ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
    │   BUSINESS   │ │  TECHNICAL   │ │  OPERATIONAL │
    │    KPIs      │ │    KPIs      │ │    KPIs      │
    └──────────────┘ └──────────────┘ └──────────────┘
```

### 2.2 Target Setting

| KPI Type | Target Basis | Review Cycle |
|----------|--------------|--------------|
| SLO (Service Level Objective) | 99.9% uptime | Quarterly |
| SLA (Service Level Agreement) | Per contract | Annually |
| Internal Targets | Historical + Growth | Monthly |

---

## 3. Technical KPIs

### 3.1 Availability KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Uptime** | 99.9% | Monthly | `(Total time - Downtime) / Total time * 100` |
| **MTBF** | > 720 hours | Rolling 30 days | `Total operational hours / Number of failures` |
| **MTTR** | < 30 minutes | Per incident | `Total repair time / Number of repairs` |
| **Planned Downtime** | < 4 hours/month | Monthly | Scheduled maintenance duration |

### 3.2 Performance KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Response Time (p50)** | < 500ms | Real-time | 50th percentile response time |
| **Response Time (p95)** | < 2s | Real-time | 95th percentile response time |
| **Response Time (p99)** | < 5s | Real-time | 99th percentile response time |
| **Throughput** | > 100 RPS | Real-time | Requests per second |
| **Error Rate** | < 0.1% | Real-time | `(Error responses / Total responses) * 100` |
| **Cache Hit Rate** | > 90% | Real-time | `(Cache hits / Total requests) * 100` |

### 3.3 Resource Utilization KPIs

| KPI | Warning | Critical | Measurement |
|-----|---------|----------|-------------|
| **CPU Usage** | > 70% | > 90% | Average over 5 minutes |
| **Memory Usage** | > 80% | > 95% | Average over 5 minutes |
| **Disk Usage** | > 80% | > 90% | Current usage |
| **Database Connections** | > 70% | > 90% | % of max_connections |
| **Queue Depth** | > 1000 | > 5000 | Pending jobs |

### 3.4 Technical KPI Queries

```promql
# Uptime calculation
avg_over_time(up[30d]) * 100

# Response time percentiles
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))

# Error rate
rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m])

# Cache hit rate
sum(rate(redis_keyspace_hits_total[5m])) / 
(sum(rate(redis_keyspace_hits_total[5m])) + sum(rate(redis_keyspace_misses_total[5m])))
```

---

## 4. Business KPIs

### 4.1 Revenue KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Daily Revenue** | Trend + 5% | Daily | `SUM(order.total)` |
| **Average Order Value** | > BDT 2,500 | Daily | `Total revenue / Number of orders` |
| **Revenue per Visitor** | > BDT 50 | Daily | `Total revenue / Unique visitors` |
| **Gross Merchandise Value** | Growth | Monthly | `Total order value before discounts` |

### 4.2 Order KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Daily Orders** | Trend + 5% | Daily | `COUNT(orders)` |
| **Conversion Rate** | > 2% | Daily | `(Orders / Sessions) * 100` |
| **Abandoned Cart Rate** | < 70% | Daily | `(Abandoned carts / Carts created) * 100` |
| **Order Cancellation Rate** | < 5% | Weekly | `(Cancelled orders / Total orders) * 100` |

### 4.3 Product KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Products per Order** | > 3 | Daily | `Total items / Total orders` |
| **Top Product Sales** | N/A | Daily | Revenue by product |
| **Out of Stock Rate** | < 5% | Weekly | `(Out of stock SKUs / Total SKUs) * 100` |
| **Inventory Turnover** | > 6/year | Quarterly | `Cost of goods sold / Average inventory` |

### 4.4 Business KPI Queries

```sql
-- Daily Revenue
SELECT SUM(amount_total) as daily_revenue
FROM sale_order
WHERE date_order >= CURRENT_DATE
AND state IN ('sale', 'done');

-- Conversion Rate
SELECT 
    (COUNT(DISTINCT so.id)::float / COUNT(DISTINCT s.id)::float) * 100 as conversion_rate
FROM website_session s
LEFT JOIN sale_order so ON s.id = so.session_id
WHERE s.create_date >= CURRENT_DATE;

-- Average Order Value
SELECT AVG(amount_total) as aov
FROM sale_order
WHERE date_order >= CURRENT_DATE
AND state IN ('sale', 'done');
```

---

## 5. Operational KPIs

### 5.1 Support KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **First Response Time** | < 15 min | Average | Time to first response |
| **Resolution Time** | Per SLA | Average | Time to resolution |
| **First Contact Resolution** | > 70% | Monthly | `(Resolved at L1 / Total tickets) * 100` |
| **Customer Satisfaction** | > 4.5/5 | Monthly | Survey responses |
| **Ticket Backlog** | < 20 | Daily | Open tickets count |

### 5.2 Incident KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Incident Count** | Trend | Monthly | Number of incidents |
| **Mean Time to Detect (MTTD)** | < 5 min | Average | Time from occurrence to detection |
| **Mean Time to Resolve (MTTR)** | < 1 hour | Average | Time from detection to resolution |
| **Incident Escalation Rate** | < 20% | Monthly | `(Escalated / Total) * 100` |

### 5.3 Deployment KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Deployment Frequency** | > 1/week | Weekly | Number of deployments |
| **Deployment Success Rate** | > 95% | Monthly | `(Successful / Total) * 100` |
| **Rollback Rate** | < 5% | Monthly | `(Rollbacks / Total) * 100` |
| **Lead Time for Changes** | < 1 day | Average | Time from commit to production |

### 5.4 Operational KPI Dashboard

```
┌─────────────────────────────────────────────────────────────┐
│                    OPERATIONAL DASHBOARD                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  First Response Time    Resolution Time    CSAT Score       │
│  ┌─────────┐            ┌─────────┐        ┌─────────┐     │
│  │ 12 min  │            │ 2.3 hrs │        │  4.7/5  │     │
│  │  ▼ 15%  │            │  ▲ 5%   │        │  ▲ 0.2  │     │
│  └─────────┘            └─────────┘        └─────────┘     │
│                                                             │
│  Tickets Today: 45    Resolved: 38    Backlog: 7           │
│                                                             │
│  Incident Overview:                                         │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ P1: 0  │  P2: 1  │  P3: 3  │  P4: 5               │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 6. Customer KPIs

### 6.1 User Experience KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Page Load Time (avg)** | < 3s | Real-time | Average page load time |
| **Core Web Vitals - LCP** | < 2.5s | Daily | Largest Contentful Paint |
| **Core Web Vitals - FID** | < 100ms | Daily | First Input Delay |
| **Core Web Vitals - CLS** | < 0.1 | Daily | Cumulative Layout Shift |
| **Bounce Rate** | < 40% | Daily | `(Single page sessions / Total sessions) * 100` |

### 6.2 Customer Behavior KPIs

| KPI | Target | Measurement | Formula |
|-----|--------|-------------|---------|
| **Daily Active Users** | Growth | Daily | Unique users with activity |
| **Session Duration** | > 5 min | Daily | Average session length |
| **Pages per Session** | > 4 | Daily | Average pages viewed |
| **Return Visitor Rate** | > 30% | Monthly | `(Returning / Total) * 100` |
| **Registration Rate** | > 5% | Daily | `(Registrations / Visitors) * 100` |

### 6.3 Customer Satisfaction KPIs

| KPI | Target | Measurement | Source |
|-----|--------|-------------|--------|
| **NPS Score** | > 50 | Quarterly | Customer survey |
| **CSAT Score** | > 4.5/5 | Per ticket | Post-resolution survey |
| **Review Rating** | > 4.2/5 | Monthly | Product reviews |
| **Complaint Rate** | < 2% | Monthly | `(Complaints / Orders) * 100` |

---

## 7. KPI Dashboards

### 7.1 Executive Dashboard

| Widget | KPI | Update Frequency |
|--------|-----|------------------|
| Revenue Gauge | Daily Revenue | Real-time |
| Order Counter | Orders Today | Real-time |
| Trend Chart | Revenue Trend (7 days) | Hourly |
| Status Panel | System Health | Real-time |

### 7.2 Operations Dashboard

| Widget | KPI | Update Frequency |
|--------|-----|------------------|
| Uptime Panel | System Uptime | Real-time |
| Latency Chart | Response Times | Real-time |
| Error Panel | Error Rates | Real-time |
| Resource Graphs | CPU/Memory/Disk | 1 minute |

### 7.3 Business Dashboard

| Widget | KPI | Update Frequency |
|--------|-----|------------------|
| Funnel Chart | Conversion Funnel | Hourly |
| Top Products | Product Performance | Hourly |
| Geographic Map | Sales by Region | Daily |
| Channel Breakdown | Sales by Channel | Daily |

### 7.4 Dashboard URLs

| Dashboard | URL | Access |
|-----------|-----|--------|
| Executive | https://grafana.smartdistributionbd.com/d/executive | C-Level |
| Operations | https://grafana.smartdistributionbd.com/d/operations | Operations |
| Business | https://grafana.smartdistributionbd.com/d/business | Sales/Marketing |
| Technical | https://grafana.smartdistributionbd.com/d/technical | Engineering |

---

## 8. Reporting and Reviews

### 8.1 KPI Reporting Schedule

| Report | Frequency | Audience | Distribution |
|--------|-----------|----------|--------------|
| Daily KPI Summary | Daily | Operations | Email |
| Weekly Business Review | Weekly | Management | Meeting + Email |
| Monthly Performance Report | Monthly | Executive | Presentation |
| Quarterly Business Review | Quarterly | Board | Presentation |
| Annual Report | Annually | Stakeholders | Report |

### 8.2 KPI Review Meeting Agenda

**Weekly Operations Review (30 minutes)**
1. System availability (5 min)
2. Performance metrics (5 min)
3. Incident review (10 min)
4. Upcoming changes (5 min)
5. Action items (5 min)

**Monthly Business Review (1 hour)**
1. Revenue performance (10 min)
2. Order metrics (10 min)
3. Customer metrics (10 min)
4. Operational metrics (10 min)
5. Goals vs actual (10 min)
6. Action items (10 min)

### 8.3 KPI Review Checklist

| # | Check | Status |
|---|-------|--------|
| 1 | All KPIs within target? | ☐ |
| 2 | Trends identified? | ☐ |
| 3 | Root causes analyzed? | ☐ |
| 4 | Action items defined? | ☐ |
| 5 | Owners assigned? | ☐ |
| 6 | Deadlines set? | ☐ |
| 7 | Follow-up scheduled? | ☐ |

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026

---
*End of KPI Monitoring Guide*
