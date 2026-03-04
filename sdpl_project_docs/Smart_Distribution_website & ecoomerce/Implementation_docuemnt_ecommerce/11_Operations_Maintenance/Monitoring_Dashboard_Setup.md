# Monitoring Dashboard Setup
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-018-MDS |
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
| 1.0 | Feb 8, 2026 | Ops Lead | Complete setup guide | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Monitoring Architecture](#2-monitoring-architecture)
3. [Grafana Setup](#3-grafana-setup)
4. [Dashboard Configuration](#4-dashboard-configuration)
5. [Prometheus Integration](#5-prometheus-integration)
6. [Custom Dashboards](#6-custom-dashboards)
7. [Log Aggregation](#7-log-aggregation)
8. [Mobile Access](#8-mobile-access)

---

## 1. Introduction

### 1.1 Purpose

This document provides procedures for setting up and configuring monitoring dashboards for the Smart Distribution E-Commerce Platform.

### 1.2 Dashboard Overview

| Dashboard | Purpose | URL |
|-----------|---------|-----|
| System Overview | High-level system health | https://grafana.smartdistributionbd.com/d/system-overview |
| Application Metrics | Odoo/Next.js performance | https://grafana.smartdistributionbd.com/d/app-metrics |
| Database Metrics | PostgreSQL performance | https://grafana.smartdistributionbd.com/d/db-metrics |
| Business Metrics | Orders, revenue, users | https://grafana.smartdistributionbd.com/d/business-metrics |
| Infrastructure | Server health | https://grafana.smartdistributionbd.com/d/infrastructure |

---

## 2. Monitoring Architecture

### 2.1 Monitoring Stack

```
┌─────────────────────────────────────────────────────────────┐
│                        GRAFANA                               │
│                    (Visualization)                           │
└───────────────────────────┬─────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────▼──────┐   ┌────────▼────────┐  ┌──────▼──────┐
│  PROMETHEUS  │   │    LOKI         │  │  INFLUXDB   │
│   (Metrics)  │   │    (Logs)       │  │   (Custom)  │
└───────┬──────┘   └────────┬────────┘  └──────┬──────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
    ┌───────────────────────┼───────────────────────┐
    │                       │                       │
┌───▼────┐  ┌──────────────▼────────┐  ┌──────────▼──────────┐
│ Node   │  │  Application          │  │  Database           │
│Exporter│  │  Exporters            │  │  Exporter           │
└────────┘  └───────────────────────┘  └─────────────────────┘
```

### 2.2 Data Sources

| Source | Type | Collection Interval | Retention |
|--------|------|---------------------|-----------|
| Node Exporter | Metrics | 15s | 15 days |
| PostgreSQL Exporter | Metrics | 15s | 15 days |
| Redis Exporter | Metrics | 15s | 15 days |
| Nginx Exporter | Metrics | 15s | 15 days |
| Odoo Metrics | Metrics | 60s | 30 days |
| Loki | Logs | Real-time | 7 days |
| Custom Business | Metrics | 5m | 1 year |

---

## 3. Grafana Setup

### 3.1 Installation

```bash
# Install Grafana
sudo apt-get install -y software-properties-common
sudo add-apt-repository "deb https://packages.grafana.com/oss/deb stable main"
wget -q -O - https://packages.grafana.com/gpg.key | sudo apt-key add -
sudo apt-get update
sudo apt-get install -y grafana

# Start Grafana
sudo systemctl enable grafana-server
sudo systemctl start grafana-server

# Verify
sudo systemctl status grafana-server
```

### 3.2 Initial Configuration

```ini
# /etc/grafana/grafana.ini
[server]
protocol = http
http_port = 3000
domain = grafana.smartdistributionbd.com
root_url = https://grafana.smartdistributionbd.com

[security]
admin_user = admin
admin_password = [strong_password]
secret_key = [random_32_char_string]

[auth]
disable_login_form = false
disable_signout_menu = false

[auth.google]
enabled = true
client_id = [google_oauth_client_id]
client_secret = [google_oauth_secret]
allowed_domains = smartdistributionbd.com

[users]
allow_sign_up = false
auto_assign_org = true
auto_assign_org_role = Viewer

[smtp]
enabled = true
host = smtp.gmail.com:587
user = alerts@smartdistributionbd.com
password = [app_password]
from_address = alerts@smartdistributionbd.com
```

### 3.3 Data Source Configuration

#### Prometheus Data Source

```yaml
# Configuration via UI or provisioning
apiVersion: 1
datasources:
  - name: Prometheus
    type: prometheus
    access: proxy
    url: http://localhost:9090
    isDefault: true
    editable: false
    jsonData:
      timeInterval: "15s"
      httpMethod: POST
```

#### PostgreSQL Data Source

```yaml
  - name: PostgreSQL
    type: postgres
    url: localhost:5432
    database: smart_dist
    user: grafana_reader
    secureJsonData:
      password: [password]
    jsonData:
      sslmode: disable
      maxOpenConns: 10
      maxIdleConns: 5
```

---

## 4. Dashboard Configuration

### 4.1 System Overview Dashboard

```json
{
  "dashboard": {
    "title": "System Overview",
    "tags": ["overview", "system"],
    "timezone": "Asia/Dhaka",
    "panels": [
      {
        "title": "System Status",
        "type": "stat",
        "targets": [
          {
            "expr": "up{job=\"node\"}",
            "legendFormat": "{{instance}}"
          }
        ]
      },
      {
        "title": "CPU Usage",
        "type": "graph",
        "targets": [
          {
            "expr": "100 - (avg by (instance) (irate(node_cpu_seconds_total{mode=\"idle\"}[5m])) * 100)",
            "legendFormat": "{{instance}}"
          }
        ]
      },
      {
        "title": "Memory Usage",
        "type": "graph",
        "targets": [
          {
            "expr": "(node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes * 100",
            "legendFormat": "{{instance}}"
          }
        ]
      },
      {
        "title": "Disk Usage",
        "type": "gauge",
        "targets": [
          {
            "expr": "100 - ((node_filesystem_avail_bytes{mountpoint=\"/\"} * 100) / node_filesystem_size_bytes{mountpoint=\"/\"})"
          }
        ]
      }
    ]
  }
}
```

### 4.2 Application Metrics Dashboard

```json
{
  "dashboard": {
    "title": "Application Metrics",
    "panels": [
      {
        "title": "Request Rate",
        "type": "graph",
        "targets": [
          {
            "expr": "rate(odoo_http_requests_total[5m])",
            "legendFormat": "{{method}} {{endpoint}}"
          }
        ]
      },
      {
        "title": "Response Time (p95)",
        "type": "graph",
        "targets": [
          {
            "expr": "histogram_quantile(0.95, rate(odoo_http_request_duration_seconds_bucket[5m]))",
            "legendFormat": "{{handler}}"
          }
        ]
      },
      {
        "title": "Error Rate",
        "type": "stat",
        "targets": [
          {
            "expr": "rate(odoo_http_requests_total{status=~\"5..\"}[5m])",
            "legendFormat": "Errors/sec"
          }
        ]
      },
      {
        "title": "Active Users",
        "type": "stat",
        "targets": [
          {
            "expr": "odoo_active_users",
            "legendFormat": "Users"
          }
        ]
      }
    ]
  }
}
```

### 4.3 Database Metrics Dashboard

```json
{
  "dashboard": {
    "title": "Database Metrics",
    "panels": [
      {
        "title": "Active Connections",
        "type": "graph",
        "targets": [
          {
            "expr": "pg_stat_activity_count",
            "legendFormat": "Connections"
          }
        ]
      },
      {
        "title": "Replication Lag",
        "type": "graph",
        "targets": [
          {
            "expr": "pg_stat_replication_lag_seconds",
            "legendFormat": "{{client_addr}}"
          }
        ]
      },
      {
        "title": "Cache Hit Ratio",
        "type": "gauge",
        "targets": [
          {
            "expr": "sum(pg_stat_database_blks_hit) / (sum(pg_stat_database_blks_hit) + sum(pg_stat_database_blks_read))",
            "legendFormat": "Hit Ratio"
          }
        ]
      },
      {
        "title": "Slow Queries",
        "type": "table",
        "targets": [
          {
            "expr": "pg_stat_statements_mean_time",
            "format": "table",
            "instant": true
          }
        ]
      }
    ]
  }
}
```

### 4.4 Business Metrics Dashboard

```json
{
  "dashboard": {
    "title": "Business Metrics",
    "panels": [
      {
        "title": "Orders Today",
        "type": "stat",
        "targets": [
          {
            "expr": "increase(odoo_orders_total[1d])",
            "legendFormat": "Orders"
          }
        ]
      },
      {
        "title": "Revenue Today",
        "type": "stat",
        "targets": [
          {
            "expr": "increase(odoo_revenue_total[1d])",
            "legendFormat": "BDT"
          }
        ]
      },
      {
        "title": "Conversion Rate",
        "type": "stat",
        "targets": [
          {
            "expr": "rate(odoo_orders_total[1h]) / rate(odoo_sessions_total[1h]) * 100",
            "legendFormat": "Conversion %"
          }
        ]
      },
      {
        "title": "Top Products",
        "type": "table",
        "targets": [
          {
            "expr": "topk(10, odoo_product_sales)",
            "format": "table"
          }
        ]
      }
    ]
  }
}
```

---

## 5. Prometheus Integration

### 5.1 Prometheus Configuration

```yaml
# /etc/prometheus/prometheus.yml
global:
  scrape_interval: 15s
  evaluation_interval: 15s
  external_labels:
    cluster: production
    replica: '{{.ExternalURL}}'

alerting:
  alertmanagers:
    - static_configs:
        - targets: ['localhost:9093']

rule_files:
  - /etc/prometheus/rules/*.yml

scrape_configs:
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']

  - job_name: 'node'
    static_configs:
      - targets:
        - '10.0.1.10:9100'
        - '10.0.1.11:9100'
        - '10.0.1.12:9100'
        - '10.0.1.20:9100'
        - '10.0.2.10:9100'
        - '10.0.2.11:9100'

  - job_name: 'postgres'
    static_configs:
      - targets: ['10.0.2.10:9187', '10.0.2.11:9187']

  - job_name: 'redis'
    static_configs:
      - targets: ['10.0.2.20:9121', '10.0.2.21:9121']

  - job_name: 'nginx'
    static_configs:
      - targets: ['10.0.1.10:9113', '10.0.1.11:9113']

  - job_name: 'odoo'
    static_configs:
      - targets: ['10.0.1.20:8069']
    metrics_path: '/metrics'
```

### 5.2 Recording Rules

```yaml
# /etc/prometheus/rules/odoo.yml
groups:
  - name: odoo.rules
    rules:
      - record: odoo:request_rate_5m
        expr: rate(odoo_http_requests_total[5m])
      
      - record: odoo:error_rate_5m
        expr: rate(odoo_http_requests_total{status=~"5.."}[5m])
      
      - record: odoo:latency_p95
        expr: histogram_quantile(0.95, rate(odoo_http_request_duration_seconds_bucket[5m]))
      
      - record: node:cpu_usage
        expr: 100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
```

---

## 6. Custom Dashboards

### 6.1 Creating Custom Panels

```javascript
// Custom panel using Grafana's query editor
// Example: Order Status Breakdown

// Query A: Total Orders
SELECT count(*) as total
FROM sale_order
WHERE date_order >= $__timeFrom()
  AND date_order <= $__timeTo()

// Query B: By Status
SELECT state, count(*) as count
FROM sale_order
WHERE date_order >= $__timeFrom()
  AND date_order <= $__timeTo()
GROUP BY state

// Visualization: Pie Chart
```

### 6.2 Template Variables

```json
{
  "templating": {
    "list": [
      {
        "name": "server",
        "type": "query",
        "query": "label_values(node_uname_info, instance)",
        "multi": true,
        "includeAll": true
      },
      {
        "name": "interval",
        "type": "interval",
        "query": "1m,5m,10m,30m,1h,6h,12h,1d",
        "current": {"text": "5m", "value": "5m"}
      }
    ]
  }
}
```

---

## 7. Log Aggregation

### 7.1 Loki Setup

```yaml
# /etc/loki/loki.yml
auth_enabled: false

server:
  http_listen_port: 3100
  grpc_listen_port: 9096

common:
  path_prefix: /tmp/loki
  storage:
    filesystem:
      chunks_directory: /tmp/loki/chunks
      rules_directory: /tmp/loki/rules
  replication_factor: 1
  ring:
    instance_addr: 127.0.0.1
    kvstore:
      store: inmemory

query_range:
  results_cache:
    cache:
      embedded_cache:
        enabled: true
        max_size_mb: 100

schema_config:
  configs:
    - from: 2020-10-24
      store: boltdb-shipper
      object_store: filesystem
      schema: v11
      index:
        prefix: index_
        period: 24h
```

### 7.2 Promtail Configuration

```yaml
# /etc/promtail/promtail.yml
server:
  http_listen_port: 9080
  grpc_listen_port: 0

positions:
  filename: /tmp/positions.yaml

clients:
  - url: http://localhost:3100/loki/api/v1/push

scrape_configs:
  - job_name: odoo
    static_configs:
      - targets:
          - localhost
        labels:
          job: odoo
          __path__: /var/log/odoo/*.log

  - job_name: nginx
    static_configs:
      - targets:
          - localhost
        labels:
          job: nginx
          __path__: /var/log/nginx/*.log

  - job_name: postgres
    static_configs:
      - targets:
          - localhost
        labels:
          job: postgres
          __path__: /var/log/postgresql/*.log
```

---

## 8. Mobile Access

### 8.1 Grafana Mobile App

| Platform | App | Features |
|----------|-----|----------|
| iOS | Grafana | View dashboards, receive alerts |
| Android | Grafana | View dashboards, receive alerts |

### 8.2 Mobile-Optimized Dashboards

```json
{
  "dashboard": {
    "title": "Mobile Overview",
    "tags": ["mobile"],
    "panels": [
      {
        "title": "Status",
        "type": "stat",
        "gridPos": {"h": 4, "w": 12, "x": 0, "y": 0}
      }
    ]
  }
}
```

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026

---
*End of Monitoring Dashboard Setup*
