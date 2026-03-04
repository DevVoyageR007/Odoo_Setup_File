# Alert Configuration Rules
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-019-ACR |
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
| 1.0 | Feb 8, 2026 | Ops Lead | Complete rules | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Alert Architecture](#2-alert-architecture)
3. [Severity Levels](#3-severity-levels)
4. [Alert Rules](#4-alert-rules)
5. [Notification Channels](#5-notification-channels)
6. [Escalation Policies](#6-escalation-policies)
7. [Alert Management](#7-alert-management)
8. [Runbook References](#8-runbook-references)

---

## 1. Introduction

### 1.1 Purpose

This document defines the alert configuration rules for the Smart Distribution E-Commerce Platform monitoring system.

### 1.2 Alert Objectives

| Objective | Target |
|-----------|--------|
| Detection Time | < 1 minute |
| Notification Time | < 2 minutes |
| False Positive Rate | < 5% |
| Alert Coverage | 100% critical paths |

---

## 2. Alert Architecture

### 2.1 Alert Flow

```
Metric/Log Data
      │
      ▼
┌─────────────┐
│  Prometheus │◀── Alert Rules
│   / Loki    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ AlertManager│── Grouping ──▶ Silencing
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Routing    │
└──────┬──────┘
       │
   ┌───┴───┐
   ▼       ▼
Slack   PagerDuty
```

### 2.2 Alert Components

| Component | Purpose | Configuration |
|-----------|---------|---------------|
| Prometheus | Metric collection | scrape configs |
| Alert Rules | Trigger conditions | YAML rules |
| AlertManager | Routing & grouping | routing tree |
| Notification | Delivery channels | Slack, PagerDuty |

---

## 3. Severity Levels

### 3.1 Severity Definitions

| Level | Color | Response Time | Routing |
|-------|-------|---------------|---------|
| **Critical** | Red | Immediate | PagerDuty + SMS |
| **Warning** | Yellow | 15 minutes | Slack #alerts |
| **Info** | Blue | 1 hour | Slack #ops-info |

### 3.2 Severity Mapping

| Metric State | Critical | Warning | Info |
|--------------|----------|---------|------|
| Service Down | > 1 min | - | - |
| High CPU | > 90% | > 70% | > 50% |
| High Memory | > 95% | > 80% | > 70% |
| Disk Full | > 90% | > 80% | > 70% |
| Response Time | > 5s | > 3s | > 2s |
| Error Rate | > 5% | > 1% | > 0.5% |

---

## 4. Alert Rules

### 4.1 System Alerts

```yaml
# system_alerts.yml
groups:
  - name: system
    rules:
      # Instance Down
      - alert: InstanceDown
        expr: up == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Instance {{ $labels.instance }} down"
          description: "{{ $labels.instance }} has been down for more than 1 minute."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/instance-down"

      # High CPU Usage
      - alert: HighCPUUsage
        expr: 100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 70
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High CPU usage on {{ $labels.instance }}"
          description: "CPU usage is above 70% (current value: {{ $value }}%)"

      # Critical CPU Usage
      - alert: CriticalCPUUsage
        expr: 100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 90
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Critical CPU usage on {{ $labels.instance }}"
          description: "CPU usage is above 90% (current value: {{ $value }}%)"

      # High Memory Usage
      - alert: HighMemoryUsage
        expr: (node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes * 100 > 80
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High memory usage on {{ $labels.instance }}"
          description: "Memory usage is above 80% (current value: {{ $value }}%)"

      # Disk Space Warning
      - alert: DiskSpaceWarning
        expr: (node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"} * 100) < 20
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Low disk space on {{ $labels.instance }}"
          description: "Disk space is below 20% (current value: {{ $value }}%)"

      # Disk Space Critical
      - alert: DiskSpaceCritical
        expr: (node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"} * 100) < 10
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Critical disk space on {{ $labels.instance }}"
          description: "Disk space is below 10% (current value: {{ $value }}%)"
```

### 4.2 Application Alerts

```yaml
# application_alerts.yml
groups:
  - name: application
    rules:
      # Service Down
      - alert: OdooDown
        expr: up{job="odoo"} == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Odoo service is down"
          description: "Odoo service has been down for more than 1 minute"

      # High Response Time
      - alert: HighResponseTime
        expr: histogram_quantile(0.95, rate(odoo_http_request_duration_seconds_bucket[5m])) > 3
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High response time detected"
          description: "95th percentile response time is {{ $value }}s"

      # Critical Response Time
      - alert: CriticalResponseTime
        expr: histogram_quantile(0.95, rate(odoo_http_request_duration_seconds_bucket[5m])) > 5
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Critical response time detected"
          description: "95th percentile response time is {{ $value }}s"

      # High Error Rate
      - alert: HighErrorRate
        expr: rate(odoo_http_requests_total{status=~"5.."}[5m]) / rate(odoo_http_requests_total[5m]) > 0.01
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High error rate detected"
          description: "Error rate is {{ $value | humanizePercentage }}"

      # Critical Error Rate
      - alert: CriticalErrorRate
        expr: rate(odoo_http_requests_total{status=~"5.."}[5m]) / rate(odoo_http_requests_total[5m]) > 0.05
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Critical error rate detected"
          description: "Error rate is {{ $value | humanizePercentage }}"

      # Low Request Rate (possible outage)
      - alert: LowRequestRate
        expr: rate(odoo_http_requests_total[5m]) < 0.1
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "Unusually low request rate"
          description: "Request rate is {{ $value }}/s, expected > 10/s"
```

### 4.3 Database Alerts

```yaml
# database_alerts.yml
groups:
  - name: database
    rules:
      # PostgreSQL Down
      - alert: PostgreSQLDown
        expr: up{job="postgres"} == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "PostgreSQL is down"
          description: "PostgreSQL server {{ $labels.instance }} is down"

      # High Connection Count
      - alert: PostgreSQLHighConnections
        expr: pg_stat_activity_count / pg_settings_max_connections * 100 > 80
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "PostgreSQL high connection count"
          description: "{{ $value }}% of connections in use"

      # Replication Lag
      - alert: PostgreSQLReplicationLag
        expr: pg_stat_replication_lag_seconds > 10
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "PostgreSQL replication lag"
          description: "Replication lag is {{ $value }}s"

      # Low Cache Hit Ratio
      - alert: PostgreSQLLowCacheHitRatio
        expr: sum(pg_stat_database_blks_hit) / (sum(pg_stat_database_blks_hit) + sum(pg_stat_database_blks_read)) < 0.95
        for: 15m
        labels:
          severity: warning
        annotations:
          summary: "PostgreSQL low cache hit ratio"
          description: "Cache hit ratio is {{ $value | humanizePercentage }}"

      # Slow Queries
      - alert: PostgreSQLSlowQueries
        expr: rate(pg_stat_statements_total_time_sum[5m]) > 1000
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "PostgreSQL slow queries detected"
          description: "High query execution time detected"
```

### 4.4 Business Alerts

```yaml
# business_alerts.yml
groups:
  - name: business
    rules:
      # No Orders in Last Hour
      - alert: NoOrdersLastHour
        expr: increase(odoo_orders_total[1h]) == 0
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "No orders in the last hour"
          description: "No new orders have been placed in the last hour"

      # Payment Failures Spike
      - alert: PaymentFailureSpike
        expr: rate(odoo_payment_failures_total[15m]) > 10
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Payment failure spike"
          description: "{{ $value }} payment failures per minute"

      # Low Conversion Rate
      - alert: LowConversionRate
        expr: rate(odoo_orders_total[1h]) / rate(odoo_sessions_total[1h]) < 0.01
        for: 30m
        labels:
          severity: info
        annotations:
          summary: "Low conversion rate"
          description: "Conversion rate is {{ $value | humanizePercentage }}"
```

---

## 5. Notification Channels

### 5.1 Slack Integration

```yaml
# alertmanager.yml
receivers:
  - name: 'slack-notifications'
    slack_configs:
      - api_url: 'https://hooks.slack.com/services/XXX/YYY/ZZZ'
        channel: '#alerts'
        title: '{{ range .Alerts }}{{ .Annotations.summary }}{{ end }}'
        text: |
          {{ range .Alerts }}
          *Alert:* {{ .Annotations.summary }}
          *Description:* {{ .Annotations.description }}
          *Severity:* {{ .Labels.severity }}
          *Runbook:* {{ .Annotations.runbook_url }}
          {{ end }}
        send_resolved: true
```

### 5.2 PagerDuty Integration

```yaml
  - name: 'pagerduty-critical'
    pagerduty_configs:
      - service_key: '<pagerduty-service-key>'
        description: '{{ .GroupLabels.alertname }}'
        severity: '{{ .Labels.severity }}'
        details:
          summary: '{{ .Annotations.summary }}'
          description: '{{ .Annotations.description }}'
```

### 5.3 Email Notifications

```yaml
  - name: 'email-notifications'
    email_configs:
      - to: 'ops-team@smartdistributionbd.com'
        from: 'alerts@smartdistributionbd.com'
        smarthost: 'smtp.gmail.com:587'
        auth_username: 'alerts@smartdistributionbd.com'
        auth_password: '<password>'
        headers:
          Subject: '[ALERT] {{ .GroupLabels.alertname }}'
```

---

## 6. Escalation Policies

### 6.1 AlertManager Routing

```yaml
# alertmanager.yml
route:
  receiver: 'default'
  group_by: ['alertname', 'severity']
  group_wait: 30s
  group_interval: 5m
  repeat_interval: 4h
  routes:
    # Critical alerts
    - match:
        severity: critical
      receiver: 'pagerduty-critical'
      continue: true
      routes:
        - match:
            alertname: InstanceDown
          receiver: 'pagerduty-critical'
          group_wait: 0s

    # Warning alerts
    - match:
        severity: warning
      receiver: 'slack-notifications'
      group_wait: 1m

    # Info alerts
    - match:
        severity: info
      receiver: 'email-notifications'
      group_wait: 5m
```

### 6.2 Inhibition Rules

```yaml
inhibit_rules:
  # Don't alert about high CPU if instance is down
  - source_match:
      severity: critical
    target_match:
      severity: warning
    equal: ['instance']

  # Don't alert about slow queries if DB is down
  - source_match:
      alertname: PostgreSQLDown
    target_match_re:
      alertname: PostgreSQL.*
    equal: ['instance']
```

---

## 7. Alert Management

### 7.1 Silencing Rules

```yaml
# Silence during maintenance
# Use AlertManager UI or API

# Example API call:
curl -X POST http://alertmanager:9093/api/v1/silences \
  -H 'Content-Type: application/json' \
  -d '{
    "matchers": [
      {"name": "alertname", "value": "InstanceDown"},
      {"name": "instance", "value": "10.0.1.10:9100"}
    ],
    "startsAt": "2026-02-08T14:00:00Z",
    "endsAt": "2026-02-08T16:00:00Z",
    "createdBy": "ops-team",
    "comment": "Scheduled maintenance"
  }'
```

### 7.2 Alert Lifecycle

| State | Description | Action |
|-------|-------------|--------|
| **Firing** | Condition met | Notify, page if critical |
| **Pending** | Condition not yet for duration | Wait |
| **Resolved** | Condition cleared | Send resolution notice |
| **Silenced** | Manually suppressed | No notification |
| **Inhibited** | Suppressed by another alert | No notification |

---

## 8. Runbook References

### 8.1 Alert Runbook Mapping

| Alert | Runbook | SLA |
|-------|---------|-----|
| InstanceDown | RB-001 | 15 min |
| OdooDown | RB-002 | 15 min |
| PostgreSQLDown | RB-003 | 15 min |
| HighCPUUsage | RB-004 | 30 min |
| HighMemoryUsage | RB-005 | 30 min |
| DiskSpaceCritical | RB-006 | 1 hour |
| HighResponseTime | RB-007 | 30 min |
| HighErrorRate | RB-008 | 30 min |

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026

---
*End of Alert Configuration Rules*
