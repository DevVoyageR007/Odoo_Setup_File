# DEPLOY-005: Monitoring and Alerting Setup Guide

**Document Control:**
- **Document ID:** DEPLOY-005
- **Version:** 1.0
- **Date:** 2026-02-03
- **Status:** Draft
- **Author:** Unisoft Solutions DevOps Team
- **Reviewers:** Technical Lead, Infrastructure Team, Security Team

**Related Documents:**
- DEPLOY-001: Infrastructure Architecture Document
- DEPLOY-002: Kubernetes Deployment Guide
- DEPLOY-003: Database Deployment and Configuration Guide
- DEPLOY-004: Backup and Disaster Recovery Guide
- FND-001: System Architecture Document
- FND-005: Performance Optimization Guide

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Monitoring Architecture](#2-monitoring-architecture)
3. [Prometheus Configuration](#3-prometheus-configuration)
4. [Grafana Configuration](#4-grafana-configuration)
5. [Loki Configuration](#5-loki-configuration)
6. [AlertManager Configuration](#6-alertmanager-configuration)
7. [Alerting Rules](#7-alerting-rules)
8. [Sentry Error Tracking](#8-sentry-error-tracking)
9. [Kubernetes Monitoring](#9-kubernetes-monitoring)
10. [Custom Metrics for Smart Distribution](#10-custom-metrics-for-smart-distribution)
11. [Configuration Files](#11-configuration-files)
12. [Runbooks for Common Alerts](#12-runbooks-for-common-alerts)
13. [Dashboard URLs and Access](#13-dashboard-urls-and-access)

---

## 1. Executive Summary

### 1.1 Monitoring Strategy

The Smart Distribution UniERP implementation employs a comprehensive monitoring strategy based on the **Three Pillars of Observability**: Metrics, Logs, and Traces. This approach ensures complete visibility into the health and performance of all system components.

**Core Principles:**
- **Proactive Monitoring:** Detect issues before they impact users
- **Business-Centric Metrics:** Monitor what matters for business operations
- **Layered Observability:** From infrastructure to application to business logic
- **Actionable Alerting:** Every alert must have a clear resolution path
- **Self-Service Dashboards:** Empower teams with accessible insights

### 1.2 Observability Goals

| Goal | Target | Measurement |
|------|--------|-------------|
| System Uptime | 99.5% | Prometheus uptime metrics |
| Mean Time to Detection (MTTD) | < 2 minutes | AlertManager metrics |
| Mean Time to Resolution (MTTR) | < 30 minutes | Incident tracking |
| Data Retention | 30 days metrics, 90 days logs | Storage monitoring |
| Dashboard Refresh | Real-time (5s) | Grafana configuration |
| Alert Coverage | 100% critical paths | Alert rule audits |

### 1.3 Alert Philosophy

**Alert Severity Levels:**

| Level | Response Time | Channel | Examples |
|-------|---------------|---------|----------|
| **P1 - Critical** | Immediate (24/7) | Phone + SMS + Slack + Email | System down, data loss risk |
| **P2 - Warning** | 15 minutes (business hours) | Slack + Email | High resource usage, performance degradation |
| **P3 - Info** | Next business day | Slack | Capacity planning, non-urgent issues |

**Alert Quality Standards:**
- **Actionable:** Every alert includes a runbook link
- **Relevant:** No alert fatigue from false positives
- **Prioritized:** Clear severity classification
- **Contextual:** Includes relevant metrics and logs
- **Routed:** Goes to the right team/escalation path

---

## 2. Monitoring Architecture

### 2.1 Monitoring Stack Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         MONITORING ARCHITECTURE                             │
│                    Smart Distribution UniERP v19.00                         │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                           DATA COLLECTION LAYER                              │
├─────────────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │ Node         │  │ PostgreSQL   │  │ Redis        │  │ Custom       │    │
│  │ Exporter     │  │ Exporter     │  │ Exporter     │  │ Odoo Exporter│    │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘    │
│         │                 │                 │                 │             │
│  ┌──────▼───────┐  ┌──────▼───────┐  ┌──────▼───────┐  ┌──────▼───────┐    │
│  │ cAdvisor     │  │ kube-state-  │  │ Nginx        │  │ Promtail     │    │
│  │              │  │ metrics      │  │ Exporter     │  │ (Log Shipper)│    │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           STORAGE & PROCESSING LAYER                         │
├─────────────────────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────┐  ┌──────────────────────────────────────┐  │
│  │                            │  │                                      │  │
│  │       PROMETHEUS           │  │            LOKI                      │  │
│  │    (Metrics Storage)       │  │      (Log Aggregation)               │  │
│  │                            │  │                                      │  │
│  │  • Time-series data        │  │  • Centralized logging               │  │
│  │  • Retention: 30 days      │  │  • Label-based indexing              │  │
│  │  • Recording rules         │  │  • LogQL queries                     │  │
│  │  • Alert rules             │  │  • Retention: 90 days                │  │
│  │                            │  │                                      │  │
│  └─────────────┬──────────────┘  └──────────────────────────────────────┘  │
│                │                                                             │
│                ▼                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                         ALERTMANAGER                                 │  │
│  │  • Alert routing    • Inhibition rules    • Notification channels    │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          VISUALIZATION & ALERTING                            │
├─────────────────────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────┐  ┌────────────────────────────────────┐  │
│  │                              │  │                                    │  │
│  │          GRAFANA             │  │           SENTRY                   │  │
│  │    (Visualization & Alert    │  │     (Error Tracking & APM)         │  │
│  │            UI)               │  │                                    │  │
│  │                              │  │  • Application errors              │  │
│  │  • System Dashboards         │  │  • Performance traces              │  │
│  │  • Business Metrics          │  │  • Release tracking                │  │
│  │  • Kubernetes Monitoring     │  │  • Issue grouping                  │  │
│  │  • Database Performance      │  │  • Custom alerts                   │  │
│  │                              │  │                                    │  │
│  └──────────────┬───────────────┘  └────────────────────────────────────┘  │
│                 │                                                            │
│                 ▼                                                            │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    NOTIFICATION CHANNELS                             │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────────┐    │  │
│  │  │  Slack   │  │  Email   │  │   SMS    │  │  PagerDuty       │    │  │
│  │  │ (Primary)│  │(Fallback)│  │(Critical)│  │  (Enterprise)    │    │  │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────────────┘    │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Data Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              DATA FLOW DIAGRAM                               │
└─────────────────────────────────────────────────────────────────────────────┘

METRICS FLOW:
┌──────────────┐    scrape     ┌──────────────┐    query      ┌──────────────┐
│  Exporters   │ ─────────────▶│  Prometheus  │──────────────▶│    Grafana   │
│  (9090)      │   15s interval│  (9090)      │               │  (3000)      │
└──────────────┘               └──────┬───────┘               └──────────────┘
                                      │
                                      │ evaluate
                                      │ rules
                                      ▼
                               ┌──────────────┐
                               │ AlertManager │
                               │  (9093)      │
                               └──────┬───────┘
                                      │
                                      │ route
                                      ▼
                               ┌──────────────┐
                               │ Notifications│
                               │ Slack/Email  │
                               └──────────────┘

LOGS FLOW:
┌──────────────┐    push      ┌──────────────┐    query      ┌──────────────┐
│  Promtail    │ ────────────▶│    Loki      │──────────────▶│    Grafana   │
│  (3101)      │              │  (3100)      │               │  (LogQL)     │
└──────────────┘              └──────────────┘               └──────────────┘

TRACES/ERRORS FLOW:
┌──────────────┐    send      ┌──────────────┐    query      ┌──────────────┐
│  Odoo App    │ ────────────▶│    Sentry    │──────────────▶│ Sentry UI    │
│  (SDK)       │              │  (SaaS)      │               │              │
└──────────────┘              └──────────────┘               └──────────────┘
```

### 2.3 Component Interaction

| Component | Version | Port | Resource Request | Resource Limit |
|-----------|---------|------|------------------|----------------|
| Prometheus | v2.47.0 | 9090 | 2 CPU, 4Gi | 4 CPU, 8Gi |
| Grafana | 10.1.0 | 3000 | 500m, 512Mi | 1 CPU, 1Gi |
| Loki | 2.9.0 | 3100 | 1 CPU, 2Gi | 2 CPU, 4Gi |
| Promtail | 2.9.0 | 3101 | 100m, 128Mi | 200m, 256Mi |
| AlertManager | v0.26.0 | 9093 | 100m, 256Mi | 200m, 512Mi |
| Node Exporter | v1.6.1 | 9100 | 100m, 128Mi | 200m, 256Mi |
| PostgreSQL Exporter | v0.14.0 | 9187 | 100m, 128Mi | 200m, 256Mi |

### 2.4 High Availability Considerations

**Prometheus HA:**
```yaml
# Deploy multiple Prometheus instances with Thanos for long-term storage
# or use Cortex for horizontal scaling

prometheus:
  replicas: 2
  retention: 30d
  retentionSize: "50GB"
  
  # Remote write for long-term storage (optional)
  remoteWrite:
    - url: "http://thanos-receive:19291/api/v1/receive"
      queueConfig:
        maxSamplesPerSend: 1000
        maxShards: 200
        capacity: 2500
```

**Grafana HA:**
```yaml
# Multiple Grafana instances with shared database
grafana:
  replicas: 2
  persistence:
    enabled: true
    size: 10Gi
    storageClassName: standard
```

**AlertManager HA:**
```yaml
# Clustered AlertManager for high availability
alertmanager:
  replicas: 2
  config:
    global:
      # Cluster configuration for deduplication
      cluster:
        name: sd-alertmanager
        peers: 
          - alertmanager-0:9094
          - alertmanager-1:9094
```

---

## 3. Prometheus Configuration

### 3.1 Prometheus Installation

**Using Helm (Recommended):**

```bash
# Add Prometheus Helm repository
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# Create monitoring namespace
kubectl create namespace monitoring

# Install Prometheus with custom values
helm install prometheus prometheus-community/prometheus \
  --namespace monitoring \
  --values monitoring/prometheus-values.yml

# Verify installation
kubectl get pods -n monitoring
kubectl get svc -n monitoring
```

**Manual Deployment (Alternative):**

```yaml
# monitoring/prometheus-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: prometheus
  namespace: monitoring
  labels:
    app: prometheus
spec:
  replicas: 1
  selector:
    matchLabels:
      app: prometheus
  template:
    metadata:
      labels:
        app: prometheus
    spec:
      serviceAccountName: prometheus
      containers:
        - name: prometheus
          image: prom/prometheus:v2.47.0
          args:
            - '--config.file=/etc/prometheus/prometheus.yml'
            - '--storage.tsdb.path=/prometheus/'
            - '--storage.tsdb.retention.time=30d'
            - '--storage.tsdb.retention.size=50GB'
            - '--web.console.libraries=/usr/share/prometheus/console_libraries'
            - '--web.console.templates=/usr/share/prometheus/consoles'
            - '--web.enable-lifecycle'
            - '--web.enable-admin-api'
          ports:
            - containerPort: 9090
          resources:
            requests:
              cpu: 2000m
              memory: 4Gi
            limits:
              cpu: 4000m
              memory: 8Gi
          volumeMounts:
            - name: prometheus-config
              mountPath: /etc/prometheus
            - name: prometheus-storage
              mountPath: /prometheus
          livenessProbe:
            httpGet:
              path: /-/healthy
              port: 9090
            initialDelaySeconds: 30
            periodSeconds: 15
          readinessProbe:
            httpGet:
              path: /-/ready
              port: 9090
            initialDelaySeconds: 30
            periodSeconds: 5
      volumes:
        - name: prometheus-config
          configMap:
            name: prometheus-config
        - name: prometheus-storage
          persistentVolumeClaim:
            claimName: prometheus-pvc
---
apiVersion: v1
kind: Service
metadata:
  name: prometheus
  namespace: monitoring
  labels:
    app: prometheus
spec:
  type: ClusterIP
  ports:
    - port: 9090
      targetPort: 9090
      protocol: TCP
      name: http
  selector:
    app: prometheus
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prometheus-pvc
  namespace: monitoring
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 100Gi
  storageClassName: standard
```

### 3.2 Prometheus Configuration File

```yaml
# monitoring/prometheus.yml
global:
  scrape_interval: 15s
  evaluation_interval: 15s
  external_labels:
    cluster: 'smart-distribution-erp'
    replica: '{{.ExternalURL}}'

# Alertmanager configuration
alerting:
  alertmanagers:
    - static_configs:
        - targets:
            - alertmanager:9093
      timeout: 10s
      api_version: v2

# Rule files
rule_files:
  - '/etc/prometheus/rules/*.yml'

# Scrape configurations
scrape_configs:
  # Prometheus self-monitoring
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']
    metrics_path: /metrics
    scrape_interval: 15s

  # Kubernetes API server
  - job_name: 'kubernetes-apiservers'
    kubernetes_sd_configs:
      - role: endpoints
    scheme: https
    tls_config:
      ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
    bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
    relabel_configs:
      - source_labels: [__meta_kubernetes_namespace, __meta_kubernetes_service_name, __meta_kubernetes_endpoint_port_name]
        action: keep
        regex: default;kubernetes;https

  # Kubernetes nodes (kubelet)
  - job_name: 'kubernetes-nodes'
    kubernetes_sd_configs:
      - role: node
    scheme: https
    tls_config:
      ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
    bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
    relabel_configs:
      - action: labelmap
        regex: __meta_kubernetes_node_label_(.+)

  # Kubernetes pods
  - job_name: 'kubernetes-pods'
    kubernetes_sd_configs:
      - role: pod
    relabel_configs:
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
        action: keep
        regex: true
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_path]
        action: replace
        target_label: __metrics_path__
        regex: (.+)
      - source_labels: [__address__, __meta_kubernetes_pod_annotation_prometheus_io_port]
        action: replace
        regex: ([^:]+)(?::\d+)?;(\d+)
        replacement: $1:$2
        target_label: __address__
      - action: labelmap
        regex: __meta_kubernetes_pod_label_(.+)
      - source_labels: [__meta_kubernetes_namespace]
        action: replace
        target_label: kubernetes_namespace
      - source_labels: [__meta_kubernetes_pod_name]
        action: replace
        target_label: kubernetes_pod_name

  # Kubernetes services
  - job_name: 'kubernetes-services'
    kubernetes_sd_configs:
      - role: service
    metrics_path: /probe
    params:
      module: [http_2xx]
    relabel_configs:
      - source_labels: [__meta_kubernetes_service_annotation_prometheus_io_probe]
        action: keep
        regex: true
      - source_labels: [__address__]
        target_label: __param_target
      - target_label: __address__
        replacement: blackbox-exporter:9115
      - source_labels: [__param_target]
        target_label: instance
      - action: labelmap
        regex: __meta_kubernetes_service_label_(.+)
      - source_labels: [__meta_kubernetes_namespace]
        target_label: kubernetes_namespace
      - source_labels: [__meta_kubernetes_service_name]
        target_label: kubernetes_name

  # Node Exporter - System metrics
  - job_name: 'node-exporter'
    kubernetes_sd_configs:
      - role: pod
    relabel_configs:
      - source_labels: [__meta_kubernetes_pod_label_app]
        action: keep
        regex: node-exporter
      - source_labels: [__meta_kubernetes_pod_node_name]
        action: replace
        target_label: instance
    scrape_interval: 15s
    scrape_timeout: 10s

  # PostgreSQL Exporter
  - job_name: 'postgres-exporter'
    static_configs:
      - targets: ['postgres-exporter:9187']
        labels:
          instance: 'postgresql-primary'
          database: 'smart_distribution'
    scrape_interval: 15s
    scrape_timeout: 10s

  # Redis Exporter
  - job_name: 'redis-exporter'
    static_configs:
      - targets: ['redis-exporter:9121']
        labels:
          instance: 'redis-cache'
    scrape_interval: 15s
    scrape_timeout: 10s

  # Odoo Application Exporter
  - job_name: 'odoo-exporter'
    static_configs:
      - targets: ['odoo-exporter:8000']
        labels:
          instance: 'odoo-app'
          environment: 'production'
    scrape_interval: 30s
    scrape_timeout: 15s
    metrics_path: /metrics

  # Nginx Ingress Controller
  - job_name: 'nginx-ingress'
    kubernetes_sd_configs:
      - role: pod
        namespaces:
          names:
            - ingress-nginx
    relabel_configs:
      - source_labels: [__meta_kubernetes_pod_label_app_kubernetes_io_name]
        action: keep
        regex: ingress-nginx
      - source_labels: [__meta_kubernetes_pod_label_app_kubernetes_io_component]
        action: keep
        regex: controller
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
        action: keep
        regex: true
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_port]
        action: replace
        target_label: __address__
        regex: ([^:]+)(?::\d+)?;(\d+)
        replacement: ${1}:10254

  # cAdvisor - Container metrics
  - job_name: 'kubernetes-cadvisor'
    scheme: https
    tls_config:
      ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
    bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
    kubernetes_sd_configs:
      - role: node
    relabel_configs:
      - action: labelmap
        regex: __meta_kubernetes_node_label_(.+)
      - target_label: __address__
        replacement: kubernetes.default.svc:443
      - source_labels: [__meta_kubernetes_node_name]
        regex: (.+)
        target_label: __metrics_path__
        replacement: /api/v1/nodes/${1}/proxy/metrics/cadvisor
    scrape_interval: 15s

  # kube-state-metrics
  - job_name: 'kube-state-metrics'
    kubernetes_sd_configs:
      - role: pod
        namespaces:
          names:
            - monitoring
    relabel_configs:
      - source_labels: [__meta_kubernetes_pod_label_app]
        action: keep
        regex: kube-state-metrics

  # Blackbox Exporter - Endpoint monitoring
  - job_name: 'blackbox-http'
    metrics_path: /probe
    params:
      module: [http_2xx]
    static_configs:
      - targets:
          - https://erp.smartdistributionbd.com
          - https://staging.smartdistributionbd.com
    relabel_configs:
      - source_labels: [__address__]
        target_label: __param_target
      - target_label: __address__
        replacement: blackbox-exporter:9115
      - source_labels: [__param_target]
        target_label: instance
      - target_label: job
        replacement: http_health_check

  # DNS monitoring
  - job_name: 'blackbox-dns'
    metrics_path: /probe
    params:
      module: [dns_udp]
    static_configs:
      - targets:
          - erp.smartdistributionbd.com
    relabel_configs:
      - source_labels: [__address__]
        target_label: __param_target
      - target_label: __address__
        replacement: blackbox-exporter:9115
      - source_labels: [__param_target]
        target_label: instance


### 3.3 Recording Rules

```yaml
# monitoring/recording-rules.yml
groups:
  - name: node_rules
    interval: 30s
    rules:
      # CPU usage percentage
      - record: node:cpu_utilization:rate5m
        expr: 100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

      # Memory usage percentage
      - record: node:memory_utilization:ratio
        expr: |
          (
            node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes
          ) / node_memory_MemTotal_bytes

      # Disk usage percentage
      - record: node:disk_utilization:ratio
        expr: |
          (
            node_filesystem_size_bytes{mountpoint="/"} - node_filesystem_avail_bytes{mountpoint="/"}
          ) / node_filesystem_size_bytes{mountpoint="/"}

      # Network receive rate
      - record: node:network_receive_bytes:rate5m
        expr: sum by (instance) (rate(node_network_receive_bytes_total[5m]))

      # Network transmit rate
      - record: node:network_transmit_bytes:rate5m
        expr: sum by (instance) (rate(node_network_transmit_bytes_total[5m]))

  - name: odoo_rules
    interval: 30s
    rules:
      # Average request latency
      - record: odoo:http_request_duration_seconds:avg
        expr: avg(odoo_http_request_duration_seconds_sum) / avg(odoo_http_request_duration_seconds_count)

      # Requests per second
      - record: odoo:http_requests_per_second:rate5m
        expr: sum(rate(odoo_http_requests_total[5m]))

      # Error rate percentage
      - record: odoo:error_rate:percentage
        expr: |
          (
            sum(rate(odoo_http_requests_total{status=~"5.."}[5m]))
            /
            sum(rate(odoo_http_requests_total[5m]))
          ) * 100

      # Active database connections
      - record: odoo:database_connections:active
        expr: sum(odoo_db_connections_active)

  - name: postgresql_rules
    interval: 30s
    rules:
      # Connection utilization
      - record: postgresql:connections_utilization:ratio
        expr: |
          pg_stat_activity_count / pg_settings_max_connections

      # Transaction rate
      - record: postgresql:transactions:rate5m
        expr: |
          rate(pg_stat_database_xact_commit[5m]) + 
          rate(pg_stat_database_xact_rollback[5m])

      # Cache hit ratio
      - record: postgresql:cache_hit_ratio:percentage
        expr: |
          (
            sum(pg_stat_database_blks_hit) /
            (sum(pg_stat_database_blks_hit) + sum(pg_stat_database_blks_read))
          ) * 100

      # Replication lag
      - record: postgresql:replication_lag_seconds
        expr: |
          pg_replication_lag / 1000

  - name: kubernetes_rules
    interval: 30s
    rules:
      # Container CPU utilization
      - record: container:cpu_utilization:ratio
        expr: |
          rate(container_cpu_usage_seconds_total[5m]) / 
          container_spec_cpu_quota / container_spec_cpu_period

      # Container memory utilization
      - record: container:memory_utilization:ratio
        expr: |
          container_memory_working_set_bytes / 
          container_spec_memory_limit_bytes

      # Pod restart rate
      - record: pod:restart_rate:rate5m
        expr: |
          rate(kube_pod_container_status_restarts_total[5m])

      # Persistent volume utilization
      - record: persistentvolume:utilization:ratio
        expr: |
          kubelet_volume_stats_used_bytes / 
          kubelet_volume_stats_capacity_bytes

  - name: business_rules
    interval: 60s
    rules:
      # Daily sales order count
      - record: business:sales_orders_daily:count
        expr: odoo_sales_orders_created_today

      # Pending LC count
      - record: business:lc_pending:count
        expr: odoo_lc_pending_count

      # Low inventory items
      - record: business:inventory_low:count
        expr: odoo_inventory_low_stock_count

      # Overdue invoices value
      - record: business:invoices_overdue:sum
        expr: odoo_invoices_overdue_amount
```

### 3.4 Service Discovery Configuration

```yaml
# Additional scrape configurations for service discovery
scrape_configs:
  # File-based service discovery for static targets
  - job_name: 'file-sd'
    file_sd_configs:
      - files:
          - '/etc/prometheus/file-sd/*.json'
          - '/etc/prometheus/file-sd/*.yml'
        refresh_interval: 5m

  # Consul service discovery (if using Consul)
  - job_name: 'consul-sd'
    consul_sd_configs:
      - server: 'consul:8500'
        datacenter: 'dc1'
        scheme: http
        services:
          - odoo
          - postgresql
          - redis
        tags:
          - production
    relabel_configs:
      - source_labels: [__meta_consul_service]
        target_label: job
      - source_labels: [__meta_consul_node]
        target_label: instance
      - source_labels: [__meta_consul_tags]
        target_label: tags

  # DNS service discovery for headless services
  - job_name: 'dns-sd'
    dns_sd_configs:
      - names:
          - odoo-headless.default.svc.cluster.local
        type: A
        port: 8069
      - names:
          - postgres-headless.default.svc.cluster.local
        type: A
        port: 5432
```

### 3.5 Retention and Storage Configuration

```yaml
# Prometheus storage configuration
storage:
  tsdb:
    # Time retention
    retention.time: 30d
    
    # Size retention (whichever triggers first)
    retention.size: 50GB
    
    # Minimum block duration
    min-block-duration: 2h
    
    # Maximum block duration
    max-block-duration: 2h
    
    # Enable out-of-order samples (for backfill scenarios)
    out-of-order-time-window: 0s
    
    # Head chunks write timeout
    head-chunks-write-timeout: 1m

  # Exemplar storage (for OpenTelemetry integration)
  exemplars:
    max-size: 5000000
```

---

## 4. Grafana Configuration

### 4.1 Grafana Installation

**Using Helm:**

```bash
# Add Grafana Helm repository
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update

# Install Grafana
helm install grafana grafana/grafana \
  --namespace monitoring \
  --values monitoring/grafana-values.yml

# Get admin password
kubectl get secret --namespace monitoring grafana -o jsonpath="{.data.admin-password}" | base64 --decode ; echo

# Port forward for local access
kubectl port-forward --namespace monitoring svc/grafana 3000:80
```

**Grafana Values Configuration:**

```yaml
# monitoring/grafana-values.yml
replicas: 2

deploymentStrategy:
  type: RollingUpdate
  rollingUpdate:
    maxSurge: 1
    maxUnavailable: 0

image:
  repository: grafana/grafana
  tag: 10.1.0
  pullPolicy: IfNotPresent

# Admin credentials (use Kubernetes secrets in production)
admin:
  existingSecret: "grafana-admin-credentials"
  userKey: admin-user
  passwordKey: admin-password

# Security settings
securityContext:
  runAsUser: 472
  runAsGroup: 472
  fsGroup: 472

# Persistence
persistence:
  enabled: true
  type: pvc
  size: 10Gi
  storageClassName: standard
  accessModes:
    - ReadWriteOnce

# Resource limits
resources:
  requests:
    cpu: 500m
    memory: 512Mi
  limits:
    cpu: 1000m
    memory: 1Gi

# Service configuration
service:
  type: ClusterIP
  port: 80
  targetPort: 3000

# Ingress configuration
ingress:
  enabled: true
  ingressClassName: nginx
  hosts:
    - grafana.smartdistributionbd.com
  tls:
    - secretName: grafana-tls
      hosts:
        - grafana.smartdistributionbd.com
  annotations:
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
    nginx.ingress.kubernetes.io/proxy-body-size: "10m"

# Data sources configuration
datasources:
  datasources.yaml:
    apiVersion: 1
    datasources:
      - name: Prometheus
        type: prometheus
        access: proxy
        url: http://prometheus:9090
        isDefault: true
        editable: false
        jsonData:
          httpMethod: POST
          manageAlerts: true
          prometheusType: Prometheus
          cacheLevel: 'High'
          incrementalQuerying: true
          
      - name: Loki
        type: loki
        access: proxy
        url: http://loki:3100
        editable: false
        jsonData:
          manageAlerts: true
          alertmanagerUid: alertmanager
          derivedFields:
            - name: TraceID
              matcherRegex: "traceID=(\\w+)"
              url: "$$${__value.raw}"

      - name: AlertManager
        type: alertmanager
        uid: alertmanager
        access: proxy
        url: http://alertmanager:9093
        editable: false
        jsonData:
          implementation: prometheus

# Dashboard providers
dashboardProviders:
  dashboardproviders.yaml:
    apiVersion: 1
    providers:
      - name: 'default'
        orgId: 1
        folder: ''
        type: file
        disableDeletion: false
        editable: true
        options:
          path: /var/lib/grafana/dashboards/default
      - name: 'system'
        orgId: 1
        folder: 'System'
        type: file
        disableDeletion: false
        editable: true
        options:
          path: /var/lib/grafana/dashboards/system
      - name: 'application'
        orgId: 1
        folder: 'Application'
        type: file
        disableDeletion: false
        editable: true
        options:
          path: /var/lib/grafana/dashboards/application
      - name: 'business'
        orgId: 1
        folder: 'Business'
        type: file
        disableDeletion: false
        editable: true
        options:
          path: /var/lib/grafana/dashboards/business

# Dashboards to import
dashboards:
  default:
    system-overview:
      url: https://raw.githubusercontent.com/smart-distribution/erp-monitoring/main/dashboards/system-overview.json
    application-performance:
      url: https://raw.githubusercontent.com/smart-distribution/erp-monitoring/main/dashboards/application-performance.json
    database-performance:
      url: https://raw.githubusercontent.com/smart-distribution/erp-monitoring/main/dashboards/database-performance.json
    kubernetes-cluster:
      url: https://raw.githubusercontent.com/smart-distribution/erp-monitoring/main/dashboards/kubernetes-cluster.json

# Authentication configuration
grafana.ini:
  server:
    root_url: https://grafana.smartdistributionbd.com
  auth:
    disable_login_form: false
    disable_signout_menu: false
  auth.generic_oauth:
    enabled: true
    name: OAuth
    allow_sign_up: true
    client_id: ${GF_AUTH_GENERIC_OAUTH_CLIENT_ID}
    client_secret: ${GF_AUTH_GENERIC_OAUTH_CLIENT_SECRET}
    scopes: openid email profile
    auth_url: https://auth.smartdistributionbd.com/oauth/authorize
    token_url: https://auth.smartdistributionbd.com/oauth/token
    api_url: https://auth.smartdistributionbd.com/oauth/userinfo
    role_attribute_path: contains(groups[*], 'admin') && 'Admin' || contains(groups[*], 'editor') && 'Editor' || 'Viewer'
  smtp:
    enabled: true
    host: smtp.gmail.com:587
    user: alerts@smartdistributionbd.com
    password: ${SMTP_PASSWORD}
    from_address: alerts@smartdistributionbd.com
    from_name: "Smart Distribution ERP Monitoring"
  unified_alerting:
    enabled: true
    execute_alerts: true

# Environment variables from secrets
envFromSecrets:
  - name: grafana-admin-credentials
  - name: grafana-oauth-credentials
  - name: grafana-smtp-credentials
```

### 4.2 Data Source Configuration

```yaml
# monitoring/grafana-datasources.yml
apiVersion: 1

datasources:
  # Prometheus - Primary metrics source
  - name: Prometheus
    type: prometheus
    access: proxy
    url: http://prometheus:9090
    isDefault: true
    editable: false
    jsonData:
      httpMethod: POST
      manageAlerts: true
      prometheusType: Prometheus
      cacheLevel: 'High'
      incrementalQuerying: true
      incrementalQueryOverlapWindow: 10m
      queryTimeout: 60s

  # Loki - Log aggregation
  - name: Loki
    type: loki
    access: proxy
    url: http://loki:3100
    editable: false
    jsonData:
      manageAlerts: true
      alertmanagerUid: alertmanager
      derivedFields:
        - name: 'TraceID'
          matcherRegex: 'traceID=(\\w+)'
          url: '$$${__value.raw}'
        - name: 'RequestID'
          matcherRegex: 'request_id=(\\w+)'
          url: '$$${__value.raw}'

  # AlertManager
  - name: AlertManager
    type: alertmanager
    uid: alertmanager
    access: proxy
    url: http://alertmanager:9093
    editable: false
    jsonData:
      implementation: prometheus

  # PostgreSQL - Direct database queries for business metrics
  - name: PostgreSQL-Business
    type: postgres
    url: postgres-primary:5432
    database: smart_distribution
    user: grafana_reader
    secureJsonData:
      password: ${POSTGRES_GRAFANA_PASSWORD}
    jsonData:
      sslmode: require
      maxOpenConns: 100
      maxIdleConns: 100
      maxIdleConnsAuto: true
      connMaxLifetime: 14400
      postgresVersion: 1500
      timescaledb: false
```

### 4.3 Dashboard Provisioning

#### 4.3.1 System Overview Dashboard

```json
{
  "dashboard": {
    "id": null,
    "title": "System Overview - Smart Distribution ERP",
    "tags": ["system", "infrastructure"],
    "timezone": "Asia/Dhaka",
    "refresh": "5s",
    "schemaVersion": 36,
    "version": 1,
    "panels": [
      {
        "id": 1,
        "title": "CPU Usage",
        "type": "timeseries",
        "targets": [
          {
            "expr": "node:cpu_utilization:rate5m",
            "legendFormat": "{{instance}}",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent",
            "min": 0,
            "max": 100,
            "thresholds": {
              "mode": "absolute",
              "steps": [
                {"color": "green", "value": null},
                {"color": "yellow", "value": 70},
                {"color": "orange", "value": 80},
                {"color": "red", "value": 90}
              ]
            }
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 0}
      },
      {
        "id": 2,
        "title": "Memory Usage",
        "type": "timeseries",
        "targets": [
          {
            "expr": "node:memory_utilization:ratio * 100",
            "legendFormat": "{{instance}}",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent",
            "min": 0,
            "max": 100,
            "thresholds": {
              "mode": "absolute",
              "steps": [
                {"color": "green", "value": null},
                {"color": "yellow", "value": 70},
                {"color": "orange", "value": 85},
                {"color": "red", "value": 95}
              ]
            }
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 0}
      },
      {
        "id": 3,
        "title": "Disk Usage",
        "type": "gauge",
        "targets": [
          {
            "expr": "node:disk_utilization:ratio * 100",
            "legendFormat": "{{instance}}",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent",
            "min": 0,
            "max": 100,
            "thresholds": {
              "mode": "absolute",
              "steps": [
                {"color": "green", "value": null},
                {"color": "yellow", "value": 70},
                {"color": "orange", "value": 80},
                {"color": "red", "value": 90}
              ]
            }
          }
        },
        "gridPos": {"h": 8, "w": 8, "x": 0, "y": 8}
      },
      {
        "id": 4,
        "title": "Network I/O",
        "type": "timeseries",
        "targets": [
          {
            "expr": "node:network_receive_bytes:rate5m",
            "legendFormat": "Receive {{instance}}",
            "refId": "A"
          },
          {
            "expr": "node:network_transmit_bytes:rate5m",
            "legendFormat": "Transmit {{instance}}",
            "refId": "B"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "Bps"
          }
        },
        "gridPos": {"h": 8, "w": 16, "x": 8, "y": 8}
      },
      {
        "id": 5,
        "title": "Node Status",
        "type": "table",
        "targets": [
          {
            "expr": "up{job=\"node-exporter\"}",
            "format": "table",
            "instant": true,
            "refId": "A"
          }
        ],
        "transformations": [
          {
            "id": "organize",
            "options": {
              "excludeByName": {
                "Time": true,
                "__name__": true,
                "job": true
              },
              "renameByName": {
                "Value": "Status",
                "instance": "Node"
              }
            }
          }
        ],
        "fieldConfig": {
          "overrides": [
            {
              "matcher": {"id": "byName", "options": "Status"},
              "properties": [
                {
                  "id": "mappings",
                  "value": [
                    {"options": {"0": {"text": "Down", "color": "red"}}, "type": "value"},
                    {"options": {"1": {"text": "Up", "color": "green"}}, "type": "value"}
                  ]
                }
              ]
            }
          ]
        },
        "gridPos": {"h": 8, "w": 24, "x": 0, "y": 16}
      }
    ]
  }
}
```

#### 4.3.2 Application Performance Dashboard

```json
{
  "dashboard": {
    "id": null,
    "title": "Application Performance - Smart Distribution ERP",
    "tags": ["application", "odoo", "performance"],
    "timezone": "Asia/Dhaka",
    "refresh": "5s",
    "schemaVersion": 36,
    "version": 1,
    "panels": [
      {
        "id": 1,
        "title": "Request Rate",
        "type": "stat",
        "targets": [
          {
            "expr": "odoo:http_requests_per_second:rate5m",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "reqps"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 0, "y": 0}
      },
      {
        "id": 2,
        "title": "Average Response Time",
        "type": "stat",
        "targets": [
          {
            "expr": "odoo:http_request_duration_seconds:avg",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "s"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 6, "y": 0}
      },
      {
        "id": 3,
        "title": "Error Rate",
        "type": "stat",
        "targets": [
          {
            "expr": "odoo:error_rate:percentage",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 12, "y": 0}
      },
      {
        "id": 4,
        "title": "Active Users",
        "type": "stat",
        "targets": [
          {
            "expr": "odoo_active_users",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 18, "y": 0}
      },
      {
        "id": 5,
        "title": "Response Time Distribution",
        "type": "timeseries",
        "targets": [
          {
            "expr": "histogram_quantile(0.50, sum(rate(odoo_http_request_duration_seconds_bucket[5m])) by (le))",
            "legendFormat": "50th percentile",
            "refId": "A"
          },
          {
            "expr": "histogram_quantile(0.95, sum(rate(odoo_http_request_duration_seconds_bucket[5m])) by (le))",
            "legendFormat": "95th percentile",
            "refId": "B"
          },
          {
            "expr": "histogram_quantile(0.99, sum(rate(odoo_http_request_duration_seconds_bucket[5m])) by (le))",
            "legendFormat": "99th percentile",
            "refId": "C"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "s"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 4}
      },
      {
        "id": 6,
        "title": "Request Rate by Endpoint",
        "type": "timeseries",
        "targets": [
          {
            "expr": "sum by (handler) (rate(odoo_http_requests_total[5m]))",
            "legendFormat": "{{handler}}",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "reqps"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 4}
      },
      {
        "id": 7,
        "title": "Worker Status",
        "type": "table",
        "targets": [
          {
            "expr": "odoo_worker_status",
            "format": "table",
            "instant": true,
            "refId": "A"
          }
        ],
        "transformations": [
          {
            "id": "organize",
            "options": {
              "excludeByName": {
                "Time": true
              },
              "renameByName": {
                "worker_id": "Worker ID",
                "Value": "Status"
              }
            }
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 12}
      },
      {
        "id": 8,
        "title": "Database Connections",
        "type": "timeseries",
        "targets": [
          {
            "expr": "odoo:database_connections:active",
            "legendFormat": "Active Connections",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 12}
      }
    ]
  }
}
```


#### 4.3.3 Database Performance Dashboard

```json
{
  "dashboard": {
    "id": null,
    "title": "Database Performance - Smart Distribution ERP",
    "tags": ["database", "postgresql", "performance"],
    "timezone": "Asia/Dhaka",
    "refresh": "5s",
    "schemaVersion": 36,
    "version": 1,
    "panels": [
      {
        "id": 1,
        "title": "Active Connections",
        "type": "stat",
        "targets": [
          {
            "expr": "pg_stat_activity_count",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 0, "y": 0}
      },
      {
        "id": 2,
        "title": "Connection Utilization",
        "type": "gauge",
        "targets": [
          {
            "expr": "postgresql:connections_utilization:ratio * 100",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent",
            "min": 0,
            "max": 100,
            "thresholds": {
              "mode": "absolute",
              "steps": [
                {"color": "green", "value": null},
                {"color": "yellow", "value": 70},
                {"color": "red", "value": 90}
              ]
            }
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 6, "y": 0}
      },
      {
        "id": 3,
        "title": "Cache Hit Ratio",
        "type": "gauge",
        "targets": [
          {
            "expr": "postgresql:cache_hit_ratio:percentage",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent",
            "min": 0,
            "max": 100,
            "thresholds": {
              "mode": "absolute",
              "steps": [
                {"color": "red", "value": null},
                {"color": "yellow", "value": 95},
                {"color": "green", "value": 99}
              ]
            }
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 12, "y": 0}
      },
      {
        "id": 4,
        "title": "Database Size",
        "type": "stat",
        "targets": [
          {
            "expr": "pg_database_size_bytes{datname=\"smart_distribution\"}",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "bytes"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 18, "y": 0}
      },
      {
        "id": 5,
        "title": "Query Rate",
        "type": "timeseries",
        "targets": [
          {
            "expr": "rate(pg_stat_database_xact_commit[5m])",
            "legendFormat": "Commits/sec",
            "refId": "A"
          },
          {
            "expr": "rate(pg_stat_database_xact_rollback[5m])",
            "legendFormat": "Rollbacks/sec",
            "refId": "B"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "ops"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 4}
      },
      {
        "id": 6,
        "title": "Replication Lag",
        "type": "timeseries",
        "targets": [
          {
            "expr": "postgresql:replication_lag_seconds",
            "legendFormat": "Lag (seconds)",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "s"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 4}
      },
      {
        "id": 7,
        "title": "Slow Queries (>3s)",
        "type": "table",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT query, calls, mean_time, max_time, rows FROM pg_stat_statements WHERE mean_time > 3000 ORDER BY mean_time DESC LIMIT 10",
            "refId": "A"
          }
        ],
        "gridPos": {"h": 8, "w": 24, "x": 0, "y": 12}
      },
      {
        "id": 8,
        "title": "Top Tables by Size",
        "type": "table",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT schemaname, tablename, pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size FROM pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema') ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC LIMIT 10",
            "refId": "A"
          }
        ],
        "gridPos": {"h": 8, "w": 24, "x": 0, "y": 20}
      }
    ]
  }
}
```

#### 4.3.4 Business Metrics Dashboard

```json
{
  "dashboard": {
    "id": null,
    "title": "Business Metrics - Smart Distribution ERP",
    "tags": ["business", "kpi", "operations"],
    "timezone": "Asia/Dhaka",
    "refresh": "1m",
    "schemaVersion": 36,
    "version": 1,
    "panels": [
      {
        "id": 1,
        "title": "Daily Sales Orders",
        "type": "stat",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT COUNT(*) FROM sale_order WHERE date_order::date = CURRENT_DATE",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 0, "y": 0}
      },
      {
        "id": 2,
        "title": "Today's Revenue",
        "type": "stat",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT COALESCE(SUM(amount_total), 0) FROM sale_order WHERE date_order::date = CURRENT_DATE AND state IN ('sale', 'done')",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "currencyBDT"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 6, "y": 0}
      },
      {
        "id": 3,
        "title": "Active LCs",
        "type": "stat",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT COUNT(*) FROM lc_management WHERE state = 'active'",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 12, "y": 0}
      },
      {
        "id": 4,
        "title": "Pending Deliveries",
        "type": "stat",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT COUNT(*) FROM stock_picking WHERE picking_type_id IN (SELECT id FROM stock_picking_type WHERE code = 'outgoing') AND state NOT IN ('done', 'cancel')",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 18, "y": 0}
      },
      {
        "id": 5,
        "title": "Sales Trend (Last 30 Days)",
        "type": "timeseries",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT date_order::date as time, COUNT(*) as orders FROM sale_order WHERE date_order >= CURRENT_DATE - INTERVAL '30 days' GROUP BY date_order::date ORDER BY date_order::date",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 4}
      },
      {
        "id": 6,
        "title": "Inventory Alerts",
        "type": "table",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT pt.name, sq.quantity, pt.reorder_point FROM stock_quant sq JOIN product_product pp ON sq.product_id = pp.id JOIN product_template pt ON pp.product_tmpl_id = pt.id WHERE sq.quantity < pt.reorder_point AND sq.quantity > 0 LIMIT 20",
            "refId": "A"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 4}
      },
      {
        "id": 7,
        "title": "Manufacturing Orders Status",
        "type": "piechart",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT state, COUNT(*) FROM mrp_production GROUP BY state",
            "refId": "A"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 12}
      },
      {
        "id": 8,
        "title": "LC Expiring Soon (<7 Days)",
        "type": "table",
        "datasource": {
          "type": "postgres",
          "uid": "PostgreSQL-Business"
        },
        "targets": [
          {
            "rawSql": "SELECT name, partner_id, expiry_date, amount FROM lc_management WHERE expiry_date <= CURRENT_DATE + INTERVAL '7 days' AND state = 'active' ORDER BY expiry_date",
            "refId": "A"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 12}
      }
    ]
  }
}
```

#### 4.3.5 Kubernetes Dashboard

```json
{
  "dashboard": {
    "id": null,
    "title": "Kubernetes Cluster - Smart Distribution ERP",
    "tags": ["kubernetes", "k8s", "infrastructure"],
    "timezone": "Asia/Dhaka",
    "refresh": "5s",
    "schemaVersion": 36,
    "version": 1,
    "panels": [
      {
        "id": 1,
        "title": "Cluster CPU Usage",
        "type": "stat",
        "targets": [
          {
            "expr": "sum(rate(container_cpu_usage_seconds_total{namespace=\"default\"}[5m]))",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 0, "y": 0}
      },
      {
        "id": 2,
        "title": "Cluster Memory Usage",
        "type": "stat",
        "targets": [
          {
            "expr": "sum(container_memory_working_set_bytes{namespace=\"default\"}) / 1024 / 1024 / 1024",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "gbytes"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 6, "y": 0}
      },
      {
        "id": 3,
        "title": "Running Pods",
        "type": "stat",
        "targets": [
          {
            "expr": "sum(kube_pod_status_phase{phase=\"Running\"})",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none"
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 12, "y": 0}
      },
      {
        "id": 4,
        "title": "Failed Pods",
        "type": "stat",
        "targets": [
          {
            "expr": "sum(kube_pod_status_phase{phase=\"Failed\"})",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "none",
            "thresholds": {
              "mode": "absolute",
              "steps": [
                {"color": "green", "value": null},
                {"color": "red", "value": 1}
              ]
            }
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 18, "y": 0}
      },
      {
        "id": 5,
        "title": "Pod Status",
        "type": "table",
        "targets": [
          {
            "expr": "kube_pod_status_phase{namespace=\"default\"}",
            "format": "table",
            "instant": true,
            "refId": "A"
          }
        ],
        "transformations": [
          {
            "id": "organize",
            "options": {
              "excludeByName": {
                "Time": true,
                "__name__": true,
                "endpoint": true,
                "service": true
              },
              "renameByName": {
                "pod": "Pod",
                "phase": "Phase",
                "namespace": "Namespace"
              }
            }
          }
        ],
        "gridPos": {"h": 12, "w": 24, "x": 0, "y": 4}
      },
      {
        "id": 6,
        "title": "Container CPU by Pod",
        "type": "timeseries",
        "targets": [
          {
            "expr": "sum by (pod) (rate(container_cpu_usage_seconds_total{namespace=\"default\"}[5m]))",
            "legendFormat": "{{pod}}",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "percent"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 16}
      },
      {
        "id": 7,
        "title": "Container Memory by Pod",
        "type": "timeseries",
        "targets": [
          {
            "expr": "sum by (pod) (container_memory_working_set_bytes{namespace=\"default\"}) / 1024 / 1024",
            "legendFormat": "{{pod}}",
            "refId": "A"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "unit": "mbytes"
          }
        },
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 16}
      },
      {
        "id": 8,
        "title": "Pod Restarts",
        "type": "table",
        "targets": [
          {
            "expr": "kube_pod_container_status_restarts_total{namespace=\"default\"}",
            "format": "table",
            "instant": true,
            "refId": "A"
          }
        ],
        "transformations": [
          {
            "id": "organize",
            "options": {
              "excludeByName": {
                "Time": true,
                "__name__": true
              },
              "renameByName": {
                "pod": "Pod",
                "container": "Container",
                "Value": "Restarts"
              }
            }
          }
        ],
        "gridPos": {"h": 8, "w": 24, "x": 0, "y": 24}
      }
    ]
  }
}
```

### 4.4 Alert Panel Configuration

```yaml
# Grafana unified alerting configuration
apiVersion: 1

alerting:
  rules:
    - orgId: 1
      name: 'Smart Distribution Alerts'
      folder: 'System Alerts'
      interval: 30s
      rules:
        - uid: 'server-down-alert'
          title: 'Server Down'
          condition: 'B'
          data:
            - refId: 'A'
              relativeTimeRange:
                from: 300
                to: 0
              datasourceUid: 'Prometheus'
              model:
                expr: 'up{job="node-exporter"} == 0'
                refId: 'A'
            - refId: 'B'
              relativeTimeRange:
                from: 0
                to: 0
              datasourceUid: '__expr__'
              model:
                type: 'reduce'
                reducer: 'last'
                expression: 'A'
                refId: 'B'
          noDataState: 'Alerting'
          execErrState: 'Alerting'
          for: 2m
          annotations:
            summary: 'Server {{ $labels.instance }} is down'
            description: 'The server has been down for more than 2 minutes'
            runbook_url: 'https://wiki.smartdistributionbd.com/runbooks/server-down'
          labels:
            severity: 'critical'
            team: 'infrastructure'
```

### 4.5 User Authentication (OAuth)

```yaml
# Grafana OAuth configuration (Keycloak integration)
auth.generic_oauth:
  enabled: true
  name: Keycloak
  allow_sign_up: true
  client_id: ${GF_AUTH_GENERIC_OAUTH_CLIENT_ID}
  client_secret: ${GF_AUTH_GENERIC_OAUTH_CLIENT_SECRET}
  scopes: openid email profile groups
  auth_url: https://auth.smartdistributionbd.com/realms/smart-distribution/protocol/openid-connect/auth
  token_url: https://auth.smartdistributionbd.com/realms/smart-distribution/protocol/openid-connect/token
  api_url: https://auth.smartdistributionbd.com/realms/smart-distribution/protocol/openid-connect/userinfo
  role_attribute_path: contains(groups[*], 'grafana-admin') && 'Admin' || contains(groups[*], 'grafana-editor') && 'Editor' || 'Viewer'
  role_attribute_strict: true
  allow_assign_grafana_admin: true
  skip_org_role_sync: false

# Team mapping
team_ids: ''
allowed_organizations: ''
allowed_domains: smartdistributionbd.com
```

### 4.6 Dashboard Sharing

```yaml
# Grafana dashboard sharing configuration
dashboard:
  # Allow embedding
  allow_embedding: false
  
  # Snapshot sharing
  snapshot:
    external_enabled: false
    
  # Annotations
  annotations:
    list:
      - name: Deployments
        datasource: Prometheus
        expr: 'changes(kube_deployment_status_replicas{deployment="odoo"}[1m]) > 0'
        tag_keys: deployment
        text_format: 'Deployment: {{ deployment }}'

# API for automated dashboard provisioning
api:
  # Enable API key authentication
  key:
    enabled: true
```

---

## 5. Loki Configuration

### 5.1 Loki Installation

```bash
# Add Loki Helm repository
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update

# Install Loki in simple scalable mode
helm install loki grafana/loki \
  --namespace monitoring \
  --values monitoring/loki-values.yml

# Verify installation
kubectl get pods -n monitoring -l app=loki
```

### 5.2 Loki Configuration

```yaml
# monitoring/loki-values.yml
loki:
  auth_enabled: false
  
  commonConfig:
    replication_factor: 1
  
  storage:
    type: 'filesystem'
  
  # Schema configuration
  schemaConfig:
    configs:
      - from: "2024-01-01"
        store: boltdb-shipper
        object_store: filesystem
        schema: v11
        index:
          prefix: index_
          period: 24h
  
  # Storage configuration
  storage_config:
    boltdb_shipper:
      active_index_directory: /data/loki/boltdb-shipper-active
      cache_location: /data/loki/boltdb-shipper-cache
      cache_ttl: 24h
      shared_store: filesystem
    filesystem:
      directory: /data/loki/chunks
  
  # Compactor configuration
  compactor:
    working_directory: /data/loki/boltdb-shipper-compactor
    shared_store: filesystem
    compaction_interval: 10m
    retention_enabled: true
    retention_delete_delay: 2h
    retention_delete_worker_count: 150
  
  # Limits configuration
  limits_config:
    enforce_metric_name: false
    reject_old_samples: true
    reject_old_samples_max_age: 168h
    retention_period: 2160h  # 90 days
    ingestion_rate_mb: 10
    ingestion_burst_size_mb: 20
    per_stream_rate_limit: 3MB
    per_stream_rate_limit_burst: 15MB
    max_entries_limit_per_query: 50000
    max_query_series: 500
    max_query_parallelism: 32
  
  # Chunk store configuration
  chunk_store_config:
    max_look_back_period: 2160h
  
  # Table manager
  table_manager:
    retention_deletes_enabled: true
    retention_period: 2160h
  
  # Query configuration
  query_range:
    align_queries_with_step: true
    max_retries: 5
    cache_results: true
    results_cache:
      cache:
        enable_fifocache: true
        fifocache:
          max_size_bytes: 1073741824
          validity: 24h

# Single binary deployment for small clusters
deploymentMode: SingleBinary

# Persistence
persistence:
  enabled: true
  size: 100Gi
  storageClassName: standard

# Resource configuration
resources:
  requests:
    cpu: 1000m
    memory: 2Gi
  limits:
    cpu: 2000m
    memory: 4Gi

# Service configuration
service:
  type: ClusterIP
  port: 3100

# Monitoring
monitoring:
  serviceMonitor:
    enabled: true
    namespace: monitoring
```

### 5.3 Log Retention Configuration

```yaml
# Loki retention configuration
limits_config:
  # Retention period for logs (90 days)
  retention_period: 2160h
  
  # Maximum age of samples to accept
  reject_old_samples_max_age: 168h
  
  # Enable retention
  retention_stream:
    - selector: '{namespace="default"}'
      priority: 1
      period: 2160h
    - selector: '{namespace="monitoring"}'
      priority: 2
      period: 720h  # 30 days for monitoring logs
    - selector: '{app="odoo", level="debug"}'
      priority: 3
      period: 168h  # 7 days for debug logs

# Compactor for retention
compactor:
  working_directory: /data/loki/compactor
  shared_store: filesystem
  compaction_interval: 10m
  retention_enabled: true
  retention_delete_delay: 2h
  retention_delete_worker_count: 150
  delete_request_cancel_period: 24h
```

### 5.4 Promtail Configuration

```yaml
# monitoring/promtail-values.yml
config:
  serverPort: 3101
  
  clients:
    - url: http://loki:3100/loki/api/v1/push
      batchwait: 1s
      batchsize: 102400
      timeout: 10s
      backoff_config:
        min_period: 100ms
        max_period: 5s
        max_retries: 10
  
  positions:
    filename: /run/promtail/positions.yaml
  
  scrape_configs:
    # Odoo application logs
    - job_name: odoo-logs
      static_configs:
        - targets:
            - localhost
          labels:
            job: odoo-logs
            app: odoo
            namespace: default
            __path__: /var/log/odoo/*.log
      pipeline_stages:
        - json:
            expressions:
              level: level
              message: message
              timestamp: timestamp
              request_id: request_id
              user_id: user_id
              db: db
        - timestamp:
            source: timestamp
            format: RFC3339
        - labels:
            level:
            db:
        - output:
            source: message
    
    # PostgreSQL logs
    - job_name: postgresql-logs
      static_configs:
        - targets:
            - localhost
          labels:
            job: postgresql-logs
            app: postgresql
            namespace: default
            __path__: /var/log/postgresql/*.log
      pipeline_stages:
        - regex:
            expression: '^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}) \w+ (?P<level>\w+):  (?P<message>.*)$'
        - timestamp:
            source: timestamp
            format: '2006-01-02 15:04:05.000'
        - labels:
            level:
        - output:
            source: message
    
    # Nginx logs
    - job_name: nginx-logs
      static_configs:
        - targets:
            - localhost
          labels:
            job: nginx-logs
            app: nginx
            namespace: ingress-nginx
            __path__: /var/log/nginx/*.log
      pipeline_stages:
        - json:
            expressions:
              remote_addr: remote_addr
              request: request
              status: status
              body_bytes_sent: body_bytes_sent
              request_time: request_time
              http_referer: http_referer
              http_user_agent: http_user_agent
        - labels:
            status:
        - output:
            source: message
    
    # System logs
    - job_name: syslog
      static_configs:
        - targets:
            - localhost
          labels:
            job: syslog
            __path__: /var/log/syslog
      pipeline_stages:
        - regex:
            expression: '^(?P<timestamp>\w{3}  \d{1,2} \d{2}:\d{2}:\d{2}) (?P<hostname>\S+) (?P<service>\S+): (?P<message>.*)$'
        - timestamp:
            source: timestamp
            format: 'Jan  _2 15:04:05'
        - labels:
            service:
            hostname:
        - output:
            source: message
    
    # Kubernetes pod logs
    - job_name: kubernetes-pods
      kubernetes_sd_configs:
        - role: pod
          namespaces:
            names:
              - default
              - monitoring
              - ingress-nginx
      pipeline_stages:
        - cri: {}
        - match:
            selector: '{app="odoo"}'
            stages:
              - json:
                  expressions:
                    level: level
                    request_id: request_id
                    user_id: user_id
              - labels:
                  level:
                  request_id:
        - match:
            selector: '{app="postgresql"}'
            stages:
              - regex:
                  expression: '^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}) \w+ (?P<level>\w+):'
              - labels:
                  level:
      relabel_configs:
        - source_labels:
            - __meta_kubernetes_pod_node_name
          target_label: __host__
        - action: labelmap
          regex: __meta_kubernetes_pod_label_(.+)
        - source_labels:
            - __meta_kubernetes_namespace
          target_label: namespace
        - source_labels:
            - __meta_kubernetes_pod_name
          target_label: pod
        - source_labels:
            - __meta_kubernetes_pod_container_name
          target_label: container
        - replacement: /var/log/pods/*$1/*.log
          source_labels:
            - __meta_kubernetes_pod_uid
            - __meta_kubernetes_pod_container_name
          target_label: __path__

# Resource configuration
resources:
  requests:
    cpu: 100m
    memory: 128Mi
  limits:
    cpu: 200m
    memory: 256Mi

# Volume mounts for log access
volumeMounts:
  - name: odoo-logs
    mountPath: /var/log/odoo
  - name: postgresql-logs
    mountPath: /var/log/postgresql
  - name: nginx-logs
    mountPath: /var/log/nginx
  - name: varlog
    mountPath: /var/log

volumes:
  - name: odoo-logs
    hostPath:
      path: /var/log/odoo
  - name: postgresql-logs
    hostPath:
      path: /var/log/postgresql
  - name: nginx-logs
    hostPath:
      path: /var/log/nginx
  - name: varlog
    hostPath:
      path: /var/log
```

### 5.5 Log Parsing and Labeling

```yaml
# Advanced pipeline stages for log parsing
pipeline_stages:
  # Odoo structured logging
  - match:
      selector: '{job="odoo-logs"}'
      stages:
        - json:
            expressions:
              timestamp: timestamp
              level: level
              logger: name
              message: message
              request_id: request_id
              user_id: user_id
              db: db
              model: model
              method: method
        - timestamp:
            source: timestamp
            format: RFC3339Nano
        - labels:
            level:
            logger:
            db:
            model:
        - template:
            source: new_message
            template: '[{{ .level }}] [{{ .logger }}] {{ .message }}'
        - output:
            source: new_message
  
  # PostgreSQL slow query detection
  - match:
      selector: '{job="postgresql-logs"}'
      stages:
        - regex:
            expression: 'duration: (?P<duration>\d+\.?\d*) ms.*statement: (?P<query>.*)'
        - metrics:
            slow_query_duration:
              type: Histogram
              description: "Duration of slow queries"
              prefix: "pg_"
              source: duration
              config:
                buckets: [1, 5, 10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000]
  
  # Nginx access log parsing
  - match:
      selector: '{job="nginx-logs",file=~".*access.*"}'
      stages:
        - regex:
            expression: '^(?P<remote_addr>\S+) - (?P<remote_user>\S+) \[(?P<timestamp>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) (?P<protocol>\S+)" (?P<status>\d{3}) (?P<body_bytes_sent>\d+) "(?P<http_referer>[^"]+)" "(?P<http_user_agent>[^"]+)" (?P<request_time>\d+\.?\d*)'
        - timestamp:
            source: timestamp
            format: '02/Jan/2006:15:04:05 -0700'
        - labels:
            method:
            status:
        - metrics:
            nginx_request_duration:
              type: Histogram
              description: "Nginx request duration"
              prefix: "nginx_"
              source: request_time
              config:
                buckets: [0.1, 0.25, 0.5, 1, 2.5, 5, 10, 25]
            nginx_request_size:
              type: Histogram
              description: "Nginx response size"
              prefix: "nginx_"
              source: body_bytes_sent
              config:
                buckets: [100, 1000, 10000, 100000, 1000000]
```

### 5.6 LogQL Query Examples

```logql
# Basic queries
# All Odoo logs
{job="odoo-logs"}

# Error logs only
{job="odoo-logs", level="ERROR"}

# Logs from specific database
{job="odoo-logs", db="smart_distribution_production"}

# Advanced queries
# Error logs with stack traces
{job="odoo-logs", level="ERROR"} |= "Traceback"

# Slow queries (>3 seconds)
{job="postgresql-logs"} |= "duration:" |~ "[3-9][0-9]{3,} ms|[0-9]{5,} ms"

# Failed login attempts
{job="odoo-logs"} |= "Authentication failed"

# Specific user activity
{job="odoo-logs", user_id="42"}

# Search with pattern
{job="odoo-logs"} |~ "sale\.order|purchase\.order"

# Count errors per hour
sum by (level) (rate({job="odoo-logs", level=~"ERROR|CRITICAL"}[1h]))

# Extract fields and filter
{job="odoo-logs"} 
  | json 
  | model = "sale.order" 
  | method = "create"

# Join with metrics (Loki 2.0+)
sum by (request_id) (
  rate({job="odoo-logs"} | json | request_id != "" [1m])
)
```

---

## 6. AlertManager Configuration

### 6.1 AlertManager Installation

```bash
# Install AlertManager using Helm
helm install alertmanager prometheus-community/alertmanager \
  --namespace monitoring \
  --values monitoring/alertmanager-values.yml

# Verify installation
kubectl get pods -n monitoring -l app=alertmanager
```

### 6.2 AlertManager Configuration

```yaml
# monitoring/alertmanager-values.yml
# Global configuration
global:
  smtp_smarthost: 'smtp.gmail.com:587'
  smtp_from: 'alerts@smartdistributionbd.com'
  smtp_auth_username: 'alerts@smartdistributionbd.com'
  smtp_auth_password: '${SMTP_PASSWORD}'
  smtp_require_tls: true
  
  slack_api_url: '${SLACK_WEBHOOK_URL}'
  
  pagerduty_url: 'https://events.pagerduty.com/v2/enqueue'
  opsgenie_api_url: 'https://api.opsgenie.com/'
  
  # Resolve timeout
  resolve_timeout: 5m

# Templates
templates:
  - '/etc/alertmanager/templates/*.tmpl'

# Routing tree
route:
  # Root receiver
  receiver: 'default'
  
  # Grouping
  group_by: ['alertname', 'cluster', 'service', 'severity']
  group_wait: 30s
  group_interval: 5m
  repeat_interval: 4h
  
  # Child routes
  routes:
    # Critical alerts - immediate notification
    - match:
        severity: critical
      receiver: 'critical-alerts'
      group_wait: 0s
      group_interval: 1m
      repeat_interval: 15m
      continue: true
    
    # Warning alerts - standard notification
    - match:
        severity: warning
      receiver: 'warning-alerts'
      group_wait: 30s
      group_interval: 5m
      repeat_interval: 2h
    
    # Business alerts - business team
    - match:
        category: business
      receiver: 'business-team'
      group_wait: 1m
      group_interval: 10m
      repeat_interval: 24h
    
    # Database alerts - DBA team
    - match_re:
        job: postgresql|postgres-exporter
      receiver: 'dba-team'
      group_wait: 30s
      group_interval: 5m
      repeat_interval: 2h
    
    # Kubernetes alerts - platform team
    - match_re:
        job: kubernetes.*|kube-.*
      receiver: 'platform-team'
      group_wait: 30s
      group_interval: 5m
      repeat_interval: 2h
    
    # Odoo application alerts
    - match:
        job: odoo-exporter
      receiver: 'application-team'
      group_wait: 30s
      group_interval: 5m
      repeat_interval: 2h

# Inhibition rules
inhibit_rules:
  # Inhibit warning if critical is firing
  - source_match:
      severity: 'critical'
    target_match:
      severity: 'warning'
    equal: ['alertname', 'cluster', 'service']
  
  # Inhibit info if warning is firing
  - source_match:
      severity: 'warning'
    target_match:
      severity: 'info'
    equal: ['alertname', 'cluster', 'service']
  
  # Inhibit disk alerts if node is down
  - source_match:
      alertname: 'ServerDown'
    target_match_re:
      alertname: 'DiskFull|DiskSpaceLow|HighCPU|HighMemory'
    equal: ['instance']
  
  # Inhibit PostgreSQL alerts if database is down
  - source_match:
      alertname: 'DatabaseDown'
    target_match_re:
      alertname: 'SlowQueries|HighConnectionCount'

# Receivers
receivers:
  - name: 'default'
    email_configs:
      - to: 'ops@smartdistributionbd.com'
        subject: '[Alert] {{ .GroupLabels.alertname }}'
        body: |
          {{ range .Alerts }}
          Alert: {{ .Annotations.summary }}
          Description: {{ .Annotations.description }}
          {{ end }}

  # Critical alerts receiver
  - name: 'critical-alerts'
    slack_configs:
      - channel: '#alerts-critical'
        send_resolved: true
        title: ':fire: CRITICAL: {{ .GroupLabels.alertname }}'
        text: |
          {{ range .Alerts }}
          *Alert:* {{ .Annotations.summary }}
          *Description:* {{ .Annotations.description }}
          *Severity:* {{ .Labels.severity }}
          *Instance:* {{ .Labels.instance }}
          *Runbook:* {{ .Annotations.runbook_url }}
          {{ end }}
        actions:
          - type: button
            text: 'Runbook'
            url: '{{ .CommonAnnotations.runbook_url }}'
          - type: button
            text: 'Dashboard'
            url: 'https://grafana.smartdistributionbd.com/d/alert-dashboard'
    
    email_configs:
      - to: 'oncall@smartdistributionbd.com'
        subject: '[CRITICAL] {{ .GroupLabels.alertname }}'
        body: |
          CRITICAL ALERT
          
          {{ range .Alerts }}
          Alert: {{ .Annotations.summary }}
          Description: {{ .Annotations.description }}
          Severity: {{ .Labels.severity }}
          Instance: {{ .Labels.instance }}
          Started: {{ .StartsAt }}
          Runbook: {{ .Annotations.runbook_url }}
          {{ end }}
    
    webhook_configs:
      - url: 'https://api.twilio.com/2010-04-01/Accounts/ACxxx/Calls.json'
        send_resolved: false
        http_config:
          basic_auth:
            username: 'ACxxx'
            password: '${TWILIO_AUTH_TOKEN}'

  # Warning alerts receiver
  - name: 'warning-alerts'
    slack_configs:
      - channel: '#alerts-warning'
        send_resolved: true
        title: ':warning: WARNING: {{ .GroupLabels.alertname }}'
        text: |
          {{ range .Alerts }}
          *Alert:* {{ .Annotations.summary }}
          *Description:* {{ .Annotations.description }}
          *Instance:* {{ .Labels.instance }}
          {{ end }}
    
    email_configs:
      - to: 'team@smartdistributionbd.com'
        subject: '[WARNING] {{ .GroupLabels.alertname }}'

  # Business team receiver
  - name: 'business-team'
    slack_configs:
      - channel: '#business-alerts'
        send_resolved: true
        title: ':chart_with_upwards_trend: Business Alert: {{ .GroupLabels.alertname }}'
        text: |
          {{ range .Alerts }}
          *Alert:* {{ .Annotations.summary }}
          *Description:* {{ .Annotations.description }}
          {{ end }}
    
    email_configs:
      - to: 'business-ops@smartdistributionbd.com'
        subject: '[Business Alert] {{ .GroupLabels.alertname }}'

  # DBA team receiver
  - name: 'dba-team'
    slack_configs:
      - channel: '#dba-alerts'
        send_resolved: true
        title: ':database: Database Alert: {{ .GroupLabels.alertname }}'
        text: |
          {{ range .Alerts }}
          *Alert:* {{ .Annotations.summary }}
          *Description:* {{ .Annotations.description }}
          *Instance:* {{ .Labels.instance }}
          {{ end }}
    
    email_configs:
      - to: 'dba@smartdistributionbd.com'
        subject: '[DB Alert] {{ .GroupLabels.alertname }}'

  # Platform team receiver
  - name: 'platform-team'
    slack_configs:
      - channel: '#platform-alerts'
        send_resolved: true
        title: ':k8s: Platform Alert: {{ .GroupLabels.alertname }}'
        text: |
          {{ range .Alerts }}
          *Alert:* {{ .Annotations.summary }}
          *Description:* {{ .Annotations.description }}
          *Namespace:* {{ .Labels.namespace }}
          *Pod:* {{ .Labels.pod }}
          {{ end }}
    
    email_configs:
      - to: 'platform@smartdistributionbd.com'
        subject: '[Platform] {{ .GroupLabels.alertname }}'

  # Application team receiver
  - name: 'application-team'
    slack_configs:
      - channel: '#app-alerts'
        send_resolved: true
        title: ':odoo: Application Alert: {{ .GroupLabels.alertname }}'
        text: |
          {{ range .Alerts }}
          *Alert:* {{ .Annotations.summary }}
          *Description:* {{ .Annotations.description }}
          *Instance:* {{ .Labels.instance }}
          {{ end }}
    
    email_configs:
      - to: 'dev-team@smartdistributionbd.com'
        subject: '[Odoo] {{ .GroupLabels.alertname }}'

# Persistence
persistence:
  enabled: true
  size: 5Gi
  storageClassName: standard

# Resource configuration
resources:
  requests:
    cpu: 100m
    memory: 256Mi
  limits:
    cpu: 200m
    memory: 512Mi
```

### 6.3 Silencing Configuration

```yaml
# Silence configuration via AlertManager API
# Create silence via API call:
# curl -X POST http://alertmanager:9093/api/v2/silences -d '{
#   "matchers": [
#     {"name": "alertname", "value": "HighCPU", "isRegex": false},
#     {"name": "instance", "value": "server-01", "isRegex": false}
#   ],
#   "startsAt": "2024-01-01T00:00:00Z",
#   "endsAt": "2024-01-02T00:00:00Z",
#   "createdBy": "admin@smartdistributionbd.com",
#   "comment": "Planned maintenance window"
# }'

# Predefined silence configurations for maintenance windows
silences:
  - name: "Weekly Maintenance"
    matchers:
      - name: "severity"
        value: "warning"
        isRegex: false
    schedule:
      start: "0 2 * * 0"  # Every Sunday at 2 AM
      duration: "2h"
    comment: "Weekly maintenance window"
  
  - name: "Database Backup"
    matchers:
      - name: "alertname"
        value: "SlowQueries|HighConnectionCount"
        isRegex: true
      - name: "job"
        value: "postgresql|postgres-exporter"
        isRegex: true
    schedule:
      start: "0 3 * * *"  # Daily at 3 AM
      duration: "30m"
    comment: "Database backup window"
```

---

## 7. Alerting Rules

### 7.1 Critical Alerts (P1)

```yaml
# monitoring/prometheus-rules-critical.yml
groups:
  - name: critical_alerts
    rules:
      # Server Down
      - alert: ServerDown
        expr: up{job="node-exporter"} == 0
        for: 2m
        labels:
          severity: critical
          priority: P1
        annotations:
          summary: "Server {{ $labels.instance }} is down"
          description: "Server {{ $labels.instance }} has been down for more than 2 minutes."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/server-down"
          action: "Check server status immediately. Verify network connectivity and system logs."

      # Database Down
      - alert: DatabaseDown
        expr: pg_up == 0
        for: 1m
        labels:
          severity: critical
          priority: P1
          job: postgresql
        annotations:
          summary: "PostgreSQL database is down"
          description: "PostgreSQL on {{ $labels.instance }} is not responding."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/database-down"
          action: "Check PostgreSQL service status. Review logs for errors."

      # High Error Rate
      - alert: HighErrorRate
        expr: |
          (
            sum(rate(odoo_http_requests_total{status=~"5.."}[5m]))
            /
            sum(rate(odoo_http_requests_total[5m]))
          ) > 0.05
        for: 5m
        labels:
          severity: critical
          priority: P1
          job: odoo-exporter
        annotations:
          summary: "High error rate detected"
          description: "Error rate is {{ $value | humanizePercentage }} over the last 5 minutes."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/high-error-rate"
          action: "Check application logs for errors. Identify failing endpoints."

      # Disk Full
      - alert: DiskFull
        expr: |
          (
            node_filesystem_avail_bytes{mountpoint="/"} 
            / 
            node_filesystem_size_bytes{mountpoint="/"}
          ) < 0.10
        for: 1m
        labels:
          severity: critical
          priority: P1
        annotations:
          summary: "Disk is nearly full on {{ $labels.instance }}"
          description: "Disk usage is above 90% on {{ $labels.instance }}. Available space: {{ $value | humanize }}%."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/disk-full"
          action: "Free up disk space immediately. Check log files and temporary files."

      # Out Of Memory
      - alert: OutOfMemory
        expr: |
          (
            node_memory_MemAvailable_bytes 
            / 
            node_memory_MemTotal_bytes
          ) < 0.05
        for: 2m
        labels:
          severity: critical
          priority: P1
        annotations:
          summary: "Out of memory on {{ $labels.instance }}"
          description: "Memory usage is above 95% on {{ $labels.instance }}. Available: {{ $value | humanize }}%."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/out-of-memory"
          action: "Investigate high memory processes. Consider restarting services."

      # Odoo Application Down
      - alert: OdooApplicationDown
        expr: up{job="odoo-exporter"} == 0
        for: 2m
        labels:
          severity: critical
          priority: P1
          job: odoo-exporter
        annotations:
          summary: "Odoo application is down"
          description: "Odoo application on {{ $labels.instance }} has been down for more than 2 minutes."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/odoo-down"
          action: "Check Odoo service status. Review application logs."

      # Redis Down
      - alert: RedisDown
        expr: redis_up == 0
        for: 2m
        labels:
          severity: critical
          priority: P1
        annotations:
          summary: "Redis is down"
          description: "Redis instance on {{ $labels.instance }} is not responding."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/redis-down"
          action: "Check Redis service status. Verify memory and connection limits."

      # SSL Certificate Expiring
      - alert: SSLCertificateExpiringSoon
        expr: |
          (
            probe_ssl_earliest_cert_expiry - time()
          ) < 86400 * 3
        for: 0m
        labels:
          severity: critical
          priority: P1
        annotations:
          summary: "SSL certificate expiring soon"
          description: "SSL certificate for {{ $labels.instance }} expires in less than 3 days."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/ssl-expiry"
          action: "Renew SSL certificate immediately."

      # Kubernetes Pod Crash Looping
      - alert: KubernetesPodCrashLooping
        expr: |
          rate(kube_pod_container_status_restarts_total[15m]) > 0
        for: 5m
        labels:
          severity: critical
          priority: P1
        annotations:
          summary: "Pod {{ $labels.pod }} is crash looping"
          description: "Pod {{ $labels.pod }} in namespace {{ $labels.namespace }} is restarting frequently."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/pod-crashloop"
          action: "Check pod logs for errors. Verify resource limits and health checks."
```

### 7.2 Warning Alerts (P2)

```yaml
# monitoring/prometheus-rules-warning.yml
groups:
  - name: warning_alerts
    rules:
      # High CPU
      - alert: HighCPU
        expr: 100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80
        for: 5m
        labels:
          severity: warning
          priority: P2
        annotations:
          summary: "High CPU usage on {{ $labels.instance }}"
          description: "CPU usage is above 80% for more than 5 minutes on {{ $labels.instance }}."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/high-cpu"
          action: "Investigate high CPU processes. Consider scaling resources."

      # High Memory
      - alert: HighMemory
        expr: |
          (
            node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes
          ) / node_memory_MemTotal_bytes > 0.85
        for: 5m
        labels:
          severity: warning
          priority: P2
        annotations:
          summary: "High memory usage on {{ $labels.instance }}"
          description: "Memory usage is above 85% for more than 5 minutes on {{ $labels.instance }}."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/high-memory"
          action: "Investigate memory usage patterns. Consider adding more memory."

      # Slow Queries
      - alert: SlowQueries
        expr: |
          pg_stat_statements_mean_time > 3000
        for: 5m
        labels:
          severity: warning
          priority: P2
          job: postgresql
        annotations:
          summary: "Slow queries detected"
          description: "Query execution time exceeds 3 seconds."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/slow-queries"
          action: "Review slow query log. Optimize queries or add indexes."

      # Disk Space Low
      - alert: DiskSpaceLow
        expr: |
          (
            node_filesystem_avail_bytes{mountpoint="/"} 
            / 
            node_filesystem_size_bytes{mountpoint="/"}
          ) < 0.25
        for: 10m
        labels:
          severity: warning
          priority: P2
        annotations:
          summary: "Low disk space on {{ $labels.instance }}"
          description: "Disk usage is above 75% on {{ $labels.instance }}. Available space: {{ $value | humanize }}%."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/disk-space-low"
          action: "Plan disk cleanup or expansion. Monitor closely."

      # Pod Crash Loop (Warning)
      - alert: PodCrashLoop
        expr: |
          rate(kube_pod_container_status_restarts_total[10m]) > 0
        for: 10m
        labels:
          severity: warning
          priority: P2
        annotations:
          summary: "Pod {{ $labels.pod }} restart detected"
          description: "Pod {{ $labels.pod }} in namespace {{ $labels.namespace }} has restarted."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/pod-restart"
          action: "Monitor pod stability. Check logs if restarts continue."

      # High Connection Count
      - alert: HighConnectionCount
        expr: |
          pg_stat_activity_count / pg_settings_max_connections > 0.8
        for: 5m
        labels:
          severity: warning
          priority: P2
          job: postgresql
        annotations:
          summary: "High database connection count"
          description: "Database connection utilization is above 80%."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/high-connections"
          action: "Investigate connection pooling. Check for connection leaks."

      # High Response Time
      - alert: HighResponseTime
        expr: |
          histogram_quantile(0.95, sum(rate(odoo_http_request_duration_seconds_bucket[5m])) by (le)) > 2
        for: 5m
        labels:
          severity: warning
          priority: P2
          job: odoo-exporter
        annotations:
          summary: "High response time detected"
          description: "95th percentile response time is above 2 seconds."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/high-response-time"
          action: "Investigate slow endpoints. Check database and cache performance."

      # Cache Hit Ratio Low
      - alert: CacheHitRatioLow
        expr: |
          (
            pg_stat_database_blks_hit 
            / 
            (pg_stat_database_blks_hit + pg_stat_database_blks_read)
          ) < 0.95
        for: 10m
        labels:
          severity: warning
          priority: P2
          job: postgresql
        annotations:
          summary: "PostgreSQL cache hit ratio is low"
          description: "Cache hit ratio is below 95%. Consider increasing shared_buffers."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/cache-hit-ratio"
          action: "Review database memory configuration."

      # Replication Lag
      - alert: ReplicationLag
        expr: |
          pg_replication_lag > 10000
        for: 5m
        labels:
          severity: warning
          priority: P2
          job: postgresql
        annotations:
          summary: "PostgreSQL replication lag detected"
          description: "Replication lag is {{ $value }} ms."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/replication-lag"
          action: "Check replica status. Investigate network or disk issues."

      # Kubernetes Node Not Ready
      - alert: KubernetesNodeNotReady
        expr: |
          kube_node_status_condition{condition="Ready",status="false"} == 1
        for: 5m
        labels:
          severity: warning
          priority: P2
        annotations:
          summary: "Kubernetes node {{ $labels.node }} not ready"
          description: "Node {{ $labels.node }} has been not ready for more than 5 minutes."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/k8s-node-not-ready"
          action: "Check node status. Review kubelet logs."
```

### 7.3 Information Alerts (P3)

```yaml
# monitoring/prometheus-rules-info.yml
groups:
  - name: info_alerts
    rules:
      # High Load Average
      - alert: HighLoad
        expr: node_load1 > on (instance) 2 * count by (instance) (node_cpu_seconds_total{mode="idle"})
        for: 15m
        labels:
          severity: info
          priority: P3
        annotations:
          summary: "High load average on {{ $labels.instance }}"
          description: "Load average is above threshold on {{ $labels.instance }}."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/high-load"

      # Certificate Expiry (30 days)
      - alert: CertificateExpiry
        expr: |
          (
            probe_ssl_earliest_cert_expiry - time()
          ) < 86400 * 30
        for: 0m
        labels:
          severity: info
          priority: P3
        annotations:
          summary: "SSL certificate expires in less than 30 days"
          description: "SSL certificate for {{ $labels.instance }} expires in less than 30 days."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/ssl-expiry"

      # Backup Failed
      - alert: BackupFailed
        expr: time() - pg_last_xact_replay_timestamp > 86400
        for: 0m
        labels:
          severity: info
          priority: P3
          job: postgresql
        annotations:
          summary: "Database backup may have failed"
          description: "No recent transaction replay detected. Backup may have failed."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/backup-failed"

      # High Latency (Informational)
      - alert: HighLatencyInfo
        expr: |
          histogram_quantile(0.95, sum(rate(odoo_http_request_duration_seconds_bucket[5m])) by (le)) > 1
        for: 15m
        labels:
          severity: info
          priority: P3
          job: odoo-exporter
        annotations:
          summary: "Response time elevated"
          description: "Response time is above 1 second."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/high-latency"

      # Pod Resource Usage High
      - alert: PodResourceUsageHigh
        expr: |
          container_memory_working_set_bytes / container_spec_memory_limit_bytes > 0.8
        for: 15m
        labels:
          severity: info
          priority: P3
        annotations:
          summary: "Pod {{ $labels.pod }} memory usage high"
          description: "Memory usage is above 80% of limit."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/pod-resources"

      # Predictive Disk Full
      - alert: PredictiveDiskFull
        expr: |
          predict_linear(node_filesystem_avail_bytes{mountpoint="/"}[6h], 24*3600) < 0
        for: 1h
        labels:
          severity: info
          priority: P3
        annotations:
          summary: "Disk predicted to fill within 24 hours"
          description: "Based on current usage, disk will be full in less than 24 hours."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/disk-predictive"
```

### 7.4 Business Alerts

```yaml
# monitoring/prometheus-rules-business.yml
groups:
  - name: business_alerts
    rules:
      # Low Inventory
      - alert: LowInventory
        expr: odoo_inventory_low_stock_count > 0
        for: 1h
        labels:
          severity: warning
          priority: P2
          category: business
        annotations:
          summary: "Low inventory items detected"
          description: "{{ $value }} products are below reorder point."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/low-inventory"
          action: "Review inventory levels and initiate purchase orders."

      # LC Expiring Soon
      - alert: LCExpiry
        expr: odoo_lc_expiring_soon_count > 0
        for: 1h
        labels:
          severity: warning
          priority: P2
          category: business
        annotations:
          summary: "LCs expiring soon"
          description: "{{ $value }} LCs are expiring within 7 days."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/lc-expiry"
          action: "Review LC expiry dates and take necessary actions."

      # Expired Products
      - alert: ExpiredProducts
        expr: odoo_expired_products_count > 0
        for: 1h
        labels:
          severity: critical
          priority: P1
          category: business
        annotations:
          summary: "Expired products in inventory"
          description: "{{ $value }} products have passed their expiry date."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/expired-products"
          action: "Remove expired products from inventory immediately."

      # Payment Overdue
      - alert: PaymentOverdue
        expr: odoo_invoices_overdue_amount > 1000000
        for: 1h
        labels:
          severity: warning
          priority: P2
          category: business
        annotations:
          summary: "Significant overdue payments"
          description: "Total overdue amount is BDT {{ $value | humanize }}."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/payment-overdue"
          action: "Follow up on overdue invoices."

      # Sales Drop
      - alert: SalesDrop
        expr: |
          (
            sum(odoo_sales_orders_created_today) 
            / 
            sum(odoo_sales_orders_created_yesterday)
          ) < 0.5
        for: 4h
        labels:
          severity: info
          priority: P3
          category: business
        annotations:
          summary: "Sales drop detected"
          description: "Today's sales are less than 50% of yesterday."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/sales-drop"
          action: "Review sales activity and identify issues."

      # Manufacturing Order Delay
      - alert: ManufacturingOrderDelay
        expr: odoo_mrp_delayed_count > 5
        for: 2h
        labels:
          severity: warning
          priority: P2
          category: business
        annotations:
          summary: "Manufacturing orders delayed"
          description: "{{ $value }} manufacturing orders are delayed."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/mrp-delay"
          action: "Review production schedule and resource allocation."

      # Purchase Order Pending Approval
      - alert: PurchaseOrderPendingApproval
        expr: odoo_po_pending_approval_count > 10
        for: 4h
        labels:
          severity: info
          priority: P3
          category: business
        annotations:
          summary: "Purchase orders pending approval"
          description: "{{ $value }} purchase orders are waiting for approval."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/po-pending"
          action: "Review and approve pending purchase orders."

      # Credit Limit Exceeded
      - alert: CreditLimitExceeded
        expr: odoo_credit_limit_exceeded_count > 0
        for: 0m
        labels:
          severity: warning
          priority: P2
          category: business
        annotations:
          summary: "Customers exceeding credit limits"
          description: "{{ $value }} customers have exceeded their credit limits."
          runbook_url: "https://wiki.smartdistributionbd.com/runbooks/credit-limit"
          action: "Review credit holds and customer accounts."
```


---

## 8. Sentry Error Tracking

### 8.1 Sentry Project Setup

```bash
# Create Sentry organization and project
# 1. Sign up at https://sentry.io or deploy self-hosted Sentry
# 2. Create organization: "Smart Distribution"
# 3. Create project: "unierp-odoo"
# 4. Get DSN from project settings

# Self-hosted Sentry deployment (alternative)
docker run -d --name sentry-redis redis
docker run -d --name sentry-postgres -e POSTGRES_PASSWORD=sentry -e POSTGRES_USER=sentry postgres

docker run --rm sentry install

docker run -d -p 9000:9000 --name sentry \
  -e SENTRY_SECRET_KEY='<secret-key>' \
  -e SENTRY_REDIS_HOST=sentry-redis \
  -e SENTRY_POSTGRES_HOST=sentry-postgres \
  -e SENTRY_POSTGRES_PASSWORD=sentry \
  -e SENTRY_POSTGRES_USER=sentry \
  --link sentry-redis:redis \
  --link sentry-postgres:postgres \
  sentry

docker run -d --name sentry-cron \
  -e SENTRY_SECRET_KEY='<secret-key>' \
  -e SENTRY_REDIS_HOST=sentry-redis \
  -e SENTRY_POSTGRES_HOST=sentry-postgres \
  --link sentry-redis:redis \
  --link sentry-postgres:postgres \
  sentry run cron

docker run -d --name sentry-worker \
  -e SENTRY_SECRET_KEY='<secret-key>' \
  -e SENTRY_REDIS_HOST=sentry-redis \
  -e SENTRY_POSTGRES_HOST=sentry-postgres \
  --link sentry-redis:redis \
  --link sentry-postgres:postgres \
  sentry run worker
```

### 8.2 Odoo Integration

```python
# Add to Odoo configuration or custom module
# custom_addons/sd_monitoring/models/sentry_integration.py

import os
import logging
from odoo import models, api

_logger = logging.getLogger(__name__)

SENTRY_DSN = os.environ.get('SENTRY_DSN')
SENTRY_ENVIRONMENT = os.environ.get('SENTRY_ENVIRONMENT', 'production')

if SENTRY_DSN:
    try:
        import sentry_sdk
        from sentry_sdk.integrations.logging import LoggingIntegration
        from sentry_sdk.integrations.wsgi import SentryWsgiMiddleware
        
        # Configure Sentry
        sentry_logging = LoggingIntegration(
            level=logging.INFO,
            event_level=logging.ERROR
        )
        
        sentry_sdk.init(
            dsn=SENTRY_DSN,
            environment=SENTRY_ENVIRONMENT,
            integrations=[sentry_logging],
            traces_sample_rate=0.1,  # 10% of requests for performance monitoring
            profiles_sample_rate=0.1,
            release=os.environ.get('ODOO_VERSION', '19.0.0'),
            # Customize before_send to filter sensitive data
            before_send=lambda event, hint: filter_sensitive_data(event, hint),
            # Add custom tags
            default_tags={
                'server_name': os.environ.get('HOSTNAME', 'unknown'),
                'database': os.environ.get('DB_NAME', 'unknown'),
            }
        )
        
        _logger.info("Sentry initialized successfully")
        
    except ImportError:
        _logger.warning("sentry-sdk not installed. Sentry integration disabled.")
    except Exception as e:
        _logger.error(f"Failed to initialize Sentry: {e}")


def filter_sensitive_data(event, hint):
    """Filter sensitive data before sending to Sentry."""
    if 'extra' in event:
        # Remove password fields
        if 'password' in event['extra']:
            event['extra']['password'] = '[FILTERED]'
        if 'db_password' in event['extra']:
            event['extra']['db_password'] = '[FILTERED]'
    
    # Filter user context
    if 'user' in event:
        if 'password' in event['user']:
            event['user']['password'] = '[FILTERED]'
    
    return event


class SentryMixin(models.AbstractModel):
    """Mixin to add Sentry context to models."""
    _name = 'sentry.mixin'
    
    def sentry_capture_message(self, message, level='info', extra=None):
        """Capture a message in Sentry."""
        if SENTRY_DSN and 'sentry_sdk' in globals():
            with sentry_sdk.push_scope() as scope:
                scope.set_tag('model', self._name)
                scope.set_tag('record_id', self.id)
                if extra:
                    for key, value in extra.items():
                        scope.set_extra(key, value)
                sentry_sdk.capture_message(message, level=level)
    
    def sentry_capture_exception(self, exception, extra=None):
        """Capture an exception in Sentry."""
        if SENTRY_DSN and 'sentry_sdk' in globals():
            with sentry_sdk.push_scope() as scope:
                scope.set_tag('model', self._name)
                scope.set_tag('record_id', self.id)
                if extra:
                    for key, value in extra.items():
                        scope.set_extra(key, value)
                sentry_sdk.capture_exception(exception)
```

### 8.3 Error Grouping and Alerting

```yaml
# Sentry alert rules configuration
alert_rules:
  - name: "Critical Errors"
    conditions:
      - event_frequency:
          interval: 5m
          count: 10
      - event_level:
          levels: [error, fatal]
    actions:
      - slack:
          channel: "#sentry-alerts"
      - email:
          to: ["dev-team@smartdistributionbd.com"]
      - pagerduty:
          service_key: "${PAGERDUTY_SERVICE_KEY}"
    filters:
      environments: [production]
    
  - name: "Database Errors"
    conditions:
      - event_frequency:
          interval: 5m
          count: 5
    filters:
      error_type: ["psycopg2.Error", "odoo.exceptions.ValidationError"]
    actions:
      - slack:
          channel: "#dba-alerts"
      - email:
          to: ["dba@smartdistributionbd.com"]
  
  - name: "Performance Regression"
    conditions:
      - performance_duration:
          threshold: 5000  # 5 seconds
          duration_type: transaction
    actions:
      - slack:
          channel: "#performance-alerts"
```

### 8.4 Release Tracking

```python
# In deployment pipeline, create Sentry release
def create_sentry_release(version, commits=None):
    """Create a Sentry release for deployment tracking."""
    import requests
    
    org_slug = "smart-distribution"
    project_slug = "unierp-odoo"
    auth_token = os.environ.get('SENTRY_AUTH_TOKEN')
    
    url = f"https://sentry.io/api/0/organizations/{org_slug}/releases/"
    
    headers = {
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json"
    }
    
    data = {
        "version": version,
        "projects": [project_slug],
        "refs": [{
            "repository": "smart-distribution/erp",
            "commit": commits[0] if commits else None
        }] if commits else []
    }
    
    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()
    
    return response.json()

# Deployment script integration
if __name__ == "__main__":
    import sys
    version = sys.argv[1] if len(sys.argv) > 1 else "19.0.0"
    create_sentry_release(version)
```

### 8.5 Performance Monitoring

```python
# Performance monitoring in Odoo controllers
from odoo import http
import sentry_sdk
from sentry_sdk import start_transaction

class SentryPerformance(http.Controller):
    
    @http.route('/api/orders', type='json', auth='user')
    def get_orders(self, **kwargs):
        with start_transaction(op="http", name="/api/orders"):
            # Add transaction tags
            sentry_sdk.set_tag("endpoint", "/api/orders")
            sentry_sdk.set_tag("user_id", http.request.uid)
            
            # Add breadcrumb
            sentry_sdk.add_breadcrumb(
                category="api",
                message="Fetching orders",
                level="info"
            )
            
            # Your business logic
            orders = http.request.env['sale.order'].search([])
            
            # Set metric
            sentry_sdk.set_measurement("orders.count", len(orders), "")
            
            return orders.read(['name', 'partner_id', 'amount_total'])


# Database query monitoring
class IrSentry(models.Model):
    _inherit = 'ir.model'
    
    def search(self, *args, **kwargs):
        with sentry_sdk.start_span(op="db", description=f"search {self._name}"):
            return super().search(*args, **kwargs)
```

---

## 9. Kubernetes Monitoring

### 9.1 kube-state-metrics Deployment

```yaml
# monitoring/kube-state-metrics-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: kube-state-metrics
  namespace: monitoring
  labels:
    app: kube-state-metrics
spec:
  replicas: 1
  selector:
    matchLabels:
      app: kube-state-metrics
  template:
    metadata:
      labels:
        app: kube-state-metrics
    spec:
      serviceAccountName: kube-state-metrics
      containers:
        - name: kube-state-metrics
          image: registry.k8s.io/kube-state-metrics/kube-state-metrics:v2.10.0
          ports:
            - name: http-metrics
              containerPort: 8080
            - name: telemetry
              containerPort: 8081
          livenessProbe:
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 5
            timeoutSeconds: 5
          readinessProbe:
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 5
            timeoutSeconds: 5
          resources:
            requests:
              cpu: 100m
              memory: 128Mi
            limits:
              cpu: 200m
              memory: 256Mi
---
apiVersion: v1
kind: Service
metadata:
  name: kube-state-metrics
  namespace: monitoring
  labels:
    app: kube-state-metrics
spec:
  ports:
    - name: http-metrics
      port: 8080
      targetPort: http-metrics
    - name: telemetry
      port: 8081
      targetPort: telemetry
  selector:
    app: kube-state-metrics
---
apiVersion: v1
kind: ServiceAccount
metadata:
  name: kube-state-metrics
  namespace: monitoring
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: kube-state-metrics
rules:
  - apiGroups: [""]
    resources:
      - configmaps
      - secrets
      - nodes
      - pods
      - services
      - resourcequotas
      - replicationcontrollers
      - limitranges
      - persistentvolumeclaims
      - persistentvolumes
      - namespaces
      - endpoints
    verbs: ["list", "watch"]
  - apiGroups: ["apps"]
    resources:
      - statefulsets
      - daemonsets
      - deployments
      - replicasets
    verbs: ["list", "watch"]
  - apiGroups: ["batch"]
    resources:
      - cronjobs
      - jobs
    verbs: ["list", "watch"]
  - apiGroups: ["autoscaling"]
    resources:
      - horizontalpodautoscalers
    verbs: ["list", "watch"]
  - apiGroups: ["policy"]
    resources:
      - poddisruptionbudgets
    verbs: ["list", "watch"]
  - apiGroups: ["certificates.k8s.io"]
    resources:
      - certificatesigningrequests
    verbs: ["list", "watch"]
  - apiGroups: ["storage.k8s.io"]
    resources:
      - storageclasses
      - volumeattachments
    verbs: ["list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: kube-state-metrics
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: kube-state-metrics
subjects:
  - kind: ServiceAccount
    name: kube-state-metrics
    namespace: monitoring
```

### 9.2 cAdvisor Metrics

```yaml
# Prometheus scrape configuration for cAdvisor is included in prometheus.yml
# Additional configuration for detailed container metrics:

additional_scrape_configs:
  - job_name: 'kubernetes-cadvisor-detailed'
    scheme: https
    tls_config:
      ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
    bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
    kubernetes_sd_configs:
      - role: node
    relabel_configs:
      - action: labelmap
        regex: __meta_kubernetes_node_label_(.+)
      - target_label: __address__
        replacement: kubernetes.default.svc:443
      - source_labels: [__meta_kubernetes_node_name]
        regex: (.+)
        target_label: __metrics_path__
        replacement: /api/v1/nodes/${1}/proxy/metrics/cadvisor
    metric_relabel_configs:
      - source_labels: [__name__]
        regex: 'container_.*'
        action: keep
      - source_labels: [container]
        regex: '^$'
        action: drop  # Drop pod-level aggregates
```

### 9.3 HPA Metrics

```yaml
# monitoring/hpa-configuration.yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: odoo-hpa
  namespace: default
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: odoo
  minReplicas: 3
  maxReplicas: 20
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
    - type: Pods
      pods:
        metric:
          name: odoo_active_users
        target:
          type: AverageValue
          averageValue: "50"
  behavior:
    scaleUp:
      stabilizationWindowSeconds: 60
      policies:
        - type: Percent
          value: 100
          periodSeconds: 60
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
        - type: Percent
          value: 10
          periodSeconds: 60
```

### 9.4 Pod Restart Alerts

```yaml
# Additional alert rules for Kubernetes
- alert: KubernetesPodRestartRate
  expr: rate(kube_pod_container_status_restarts_total[1h]) > 0
  for: 5m
  labels:
    severity: warning
  annotations:
    summary: "Pod {{ $labels.pod }} is restarting frequently"
    description: "Pod {{ $labels.pod }} in namespace {{ $labels.namespace }} has restarted {{ $value }} times per hour."

- alert: KubernetesPodNotReady
  expr: |
    sum by (namespace, pod) (
      max by(namespace, pod) (
        kube_pod_status_phase{phase=~"Pending|Unknown|Failed"}
      ) * on(namespace, pod) group_left(owner_kind) topk by(namespace, pod) (
        1, max by(namespace, pod, owner_kind) (kube_pod_owner{owner_kind!="Job"})
      )
    ) > 0
  for: 15m
  labels:
    severity: warning
  annotations:
    summary: "Pod {{ $labels.pod }} not ready"
    description: "Pod {{ $labels.pod }} in namespace {{ $labels.namespace }} has been not ready for more than 15 minutes."

- alert: KubernetesDeploymentReplicasMismatch
  expr: |
    kube_deployment_spec_replicas != kube_deployment_status_replicas_available
  for: 15m
  labels:
    severity: warning
  annotations:
    summary: "Deployment {{ $labels.deployment }} replica mismatch"
    description: "Deployment {{ $labels.deployment }} in namespace {{ $labels.namespace }} has not matched the expected number of replicas for longer than 15 minutes."
```

### 9.5 Resource Quota Monitoring

```yaml
# Alert rules for resource quotas
- alert: KubernetesResourceQuotaNearLimit
  expr: |
    (
      kube_resourcequota{resource="limits.cpu", type="used"}
      / 
      kube_resourcequota{resource="limits.cpu", type="hard"}
    ) > 0.8
  for: 15m
  labels:
    severity: warning
  annotations:
    summary: "Resource quota near limit for {{ $labels.resourcequota }}"
    description: "Resource quota {{ $labels.resourcequota }} in namespace {{ $labels.namespace }} is above 80% of limit."

- alert: KubernetesPersistentVolumeFillingUp
  expr: |
    (
      kubelet_volume_stats_available_bytes 
      / 
      kubelet_volume_stats_capacity_bytes
    ) < 0.15
  for: 1m
  labels:
    severity: critical
  annotations:
    summary: "PersistentVolume {{ $labels.persistentvolumeclaim }} is filling up"
    description: "PersistentVolume {{ $labels.persistentvolumeclaim }} in namespace {{ $labels.namespace }} has less than 15% space remaining."
```

---

## 10. Custom Metrics for Smart Distribution

### 10.1 Custom Odoo Metrics Exporter

```python
# custom_addons/sd_monitoring/models/metrics_exporter.py

import prometheus_client
from prometheus_client import Counter, Histogram, Gauge, Info, generate_latest
from odoo import models, api, http
from odoo.http import request
import time
import functools

# Define metrics
ODOO_REQUESTS_TOTAL = Counter(
    'odoo_http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status', 'database']
)

ODOO_REQUEST_DURATION = Histogram(
    'odoo_http_request_duration_seconds',
    'HTTP request duration in seconds',
    ['method', 'endpoint'],
    buckets=[0.1, 0.25, 0.5, 1, 2.5, 5, 10, 25, 50]
)

ODOO_ACTIVE_USERS = Gauge(
    'odoo_active_users',
    'Number of currently active users',
    ['database']
)

ODOO_WORKER_STATUS = Gauge(
    'odoo_worker_status',
    'Worker process status',
    ['worker_id', 'pid']
)

ODOO_DB_CONNECTIONS = Gauge(
    'odoo_db_connections_active',
    'Active database connections',
    ['database']
)

# Business metrics
ODOO_SALES_ORDERS_DAILY = Gauge(
    'odoo_sales_orders_created_today',
    'Number of sales orders created today',
    ['database']
)

ODOO_LC_PENDING = Gauge(
    'odoo_lc_pending_count',
    'Number of pending LCs',
    ['database']
)

ODOO_INVENTORY_LOW = Gauge(
    'odoo_inventory_low_stock_count',
    'Number of items below reorder point',
    ['database']
)

ODOO_INVOICES_OVERDUE = Gauge(
    'odoo_invoices_overdue_amount',
    'Total amount of overdue invoices',
    ['database']
)

ODOO_LC_EXPIRING = Gauge(
    'odoo_lc_expiring_soon_count',
    'Number of LCs expiring within 7 days',
    ['database']
)

ODOO_EXPIRED_PRODUCTS = Gauge(
    'odoo_expired_products_count',
    'Number of expired products',
    ['database']
)

ODOO_LC_PROCESSING_TIME = Histogram(
    'odoo_lc_processing_duration_seconds',
    'LC processing time in seconds',
    ['operation'],
    buckets=[0.5, 1, 2.5, 5, 10, 30, 60, 120]
)

ODOO_LANDING_COST_CALCULATION_TIME = Histogram(
    'odoo_landing_cost_calculation_duration_seconds',
    'Landing cost calculation time',
    buckets=[0.5, 1, 2.5, 5, 10, 30]
)

ODOO_CREDIT_CONTROL_HOLDS = Gauge(
    'odoo_credit_control_hold_count',
    'Number of orders on credit hold',
    ['database']
)

ODOO_VAT_REPORT_TIME = Histogram(
    'odoo_vat_report_generation_duration_seconds',
    'VAT report generation time',
    buckets=[1, 5, 10, 30, 60, 120, 300]
)

ODOO_INFO = Info(
    'odoo',
    'Odoo version information'
)


def monitor_performance(func):
    """Decorator to monitor function performance."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = func(*args, **kwargs)
            status = 'success'
            return result
        except Exception as e:
            status = 'error'
            raise
        finally:
            duration = time.time() - start_time
            ODOO_REQUEST_DURATION.labels(
                method=func.__name__,
                endpoint='internal'
            ).observe(duration)
    return wrapper


class MetricsCollector(models.AbstractModel):
    """Collect and expose metrics for Prometheus."""
    _name = 'sd.metrics.collector'
    _description = 'Metrics Collector'
    
    @api.model
    def collect_business_metrics(self):
        """Collect business metrics - called by cron job every 5 minutes."""
        db_name = self.env.cr.dbname
        
        # Active users
        active_users = self.env['res.users'].search_count([
            ('log_ids.create_date', '>=', fields.Datetime.now() - timedelta(minutes=15))
        ])
        ODOO_ACTIVE_USERS.labels(database=db_name).set(active_users)
        
        # Daily sales orders
        today = fields.Date.today()
        sales_orders = self.env['sale.order'].search_count([
            ('date_order', '>=', today)
        ])
        ODOO_SALES_ORDERS_DAILY.labels(database=db_name).set(sales_orders)
        
        # Pending LCs
        pending_lcs = self.env['lc.management'].search_count([
            ('state', '=', 'pending')
        ])
        ODOO_LC_PENDING.labels(database=db_name).set(pending_lcs)
        
        # Low inventory
        low_inventory = self.env['product.product'].search_count([
            ('qty_available', '<', 'reorder_point'),
            ('qty_available', '>', 0)
        ])
        ODOO_INVENTORY_LOW.labels(database=db_name).set(low_inventory)
        
        # Overdue invoices
        overdue_invoices = self.env['account.move'].read_group(
            [
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'posted'),
                ('invoice_date_due', '<', today),
                ('payment_state', '!=', 'paid')
            ],
            ['amount_residual:sum'],
            []
        )
        overdue_amount = overdue_invoices[0]['amount_residual'] if overdue_invoices else 0
        ODOO_INVOICES_OVERDUE.labels(database=db_name).set(overdue_amount)
        
        # LCs expiring soon
        expiring_lcs = self.env['lc.management'].search_count([
            ('expiry_date', '<=', today + timedelta(days=7)),
            ('state', '=', 'active')
        ])
        ODOO_LC_EXPIRING.labels(database=db_name).set(expiring_lcs)
        
        # Expired products
        expired_products = self.env['stock.lot'].search_count([
            ('expiration_date', '<', today)
        ])
        ODOO_EXPIRED_PRODUCTS.labels(database=db_name).set(expired_products)
        
        # Credit control holds
        credit_holds = self.env['sale.order'].search_count([
            ('credit_hold', '=', True)
        ])
        ODOO_CREDIT_CONTROL_HOLDS.labels(database=db_name).set(credit_holds)
        
        # Database connections
        self.env.cr.execute("SELECT count(*) FROM pg_stat_activity")
        connections = self.env.cr.fetchone()[0]
        ODOO_DB_CONNECTIONS.labels(database=db_name).set(connections)
        
        _logger.info(f"Business metrics collected for {db_name}")
    
    @api.model
    def update_odoo_info(self):
        """Update Odoo version info."""
        ODOO_INFO.info({
            'version': release.version,
            'server_version': release.server_version,
            'series': release.major_version,
        })


class MetricsController(http.Controller):
    """HTTP endpoint for metrics."""
    
    @http.route('/metrics', type='http', auth='none', methods=['GET'], csrf=False)
    def metrics(self):
        """Expose Prometheus metrics."""
        # Collect latest metrics before serving
        registry = prometheus_client.REGISTRY
        return request.make_response(
            generate_latest(registry),
            headers=[('Content-Type', prometheus_client.CONTENT_TYPE_LATEST)]
        )
```

### 10.2 LC Processing Time Metric

```python
# In LC Management module
from odoo import models, api
import time
from ..models.metrics_exporter import ODOO_LC_PROCESSING_TIME

class LcManagement(models.Model):
    _inherit = 'lc.management'
    
    def action_process_lc(self):
        """Process LC with timing metric."""
        start_time = time.time()
        try:
            result = super().action_process_lc()
            return result
        finally:
            duration = time.time() - start_time
            ODOO_LC_PROCESSING_TIME.labels(operation='process').observe(duration)
    
    def action_amend(self):
        """Amend LC with timing metric."""
        start_time = time.time()
        try:
            result = super().action_amend()
            return result
        finally:
            duration = time.time() - start_time
            ODOO_LC_PROCESSING_TIME.labels(operation='amend').observe(duration)
```

### 10.3 Landing Cost Calculation Metric

```python
# In Landing Cost module
from odoo import models, api
import time
from ..models.metrics_exporter import ODOO_LANDING_COST_CALCULATION_TIME

class LandingCost(models.Model):
    _inherit = 'landing.cost'
    
    def calculate_landed_cost(self):
        """Calculate landed cost with timing metric."""
        start_time = time.time()
        try:
            result = super().calculate_landed_cost()
            return result
        finally:
            duration = time.time() - start_time
            ODOO_LANDING_COST_CALCULATION_TIME.observe(duration)
```

### 10.4 VAT Report Generation Metric

```python
# In VAT module
from odoo import models, api
import time
from ..models.metrics_exporter import ODOO_VAT_REPORT_TIME

class VatReport(models.TransientModel):
    _inherit = 'vat.report.wizard'
    
    def generate_report(self):
        """Generate VAT report with timing metric."""
        start_time = time.time()
        try:
            result = super().generate_report()
            return result
        finally:
            duration = time.time() - start_time
            ODOO_VAT_REPORT_TIME.observe(duration)
```

---

## 11. Configuration Files

### 11.1 prometheus-values.yml

```yaml
# monitoring/prometheus-values.yml
server:
  enabled: true
  image:
    repository: quay.io/prometheus/prometheus
    tag: v2.47.0
    pullPolicy: IfNotPresent
  
  retention: "30d"
  retentionSize: "50GB"
  
  persistentVolume:
    enabled: true
    size: 100Gi
    storageClass: standard
  
  resources:
    requests:
      cpu: 2000m
      memory: 4Gi
    limits:
      cpu: 4000m
      memory: 8Gi
  
  service:
    type: ClusterIP
    port: 9090
  
  ingress:
    enabled: true
    ingressClassName: nginx
    hosts:
      - prometheus.smartdistributionbd.com
    tls:
      - secretName: prometheus-tls
        hosts:
          - prometheus.smartdistributionbd.com
  
  extraFlags:
    - --web.enable-lifecycle
    - --web.enable-admin-api
  
  ## Prometheus server configuration
  configPath: /etc/prometheus/prometheus.yml
  configMapOverrideName: prometheus-config

# AlertManager
alertmanager:
  enabled: false  # Managed separately

# Node Exporter
nodeExporter:
  enabled: true
  image:
    repository: quay.io/prometheus/node-exporter
    tag: v1.6.1
  resources:
    requests:
      cpu: 100m
      memory: 128Mi
    limits:
      cpu: 200m
      memory: 256Mi

# PushGateway
pushgateway:
  enabled: false

# Server Files
serverFiles:
  prometheus.yml:
    # Refer to section 3.2 for complete configuration
    global:
      scrape_interval: 15s
      evaluation_interval: 15s
    # ... rest of config

# Service Monitors
serviceMonitors:
  enabled: true
  labels:
    release: prometheus

# Pod Monitors
podMonitors:
  enabled: true
  labels:
    release: prometheus
```

### 11.2 grafana-values.yml

```yaml
# monitoring/grafana-values.yml
# Refer to section 4.1 for complete configuration
replicas: 2

image:
  repository: grafana/grafana
  tag: 10.1.0

admin:
  existingSecret: grafana-admin-credentials
  userKey: admin-user
  passwordKey: admin-password

persistence:
  enabled: true
  size: 10Gi
  storageClassName: standard

resources:
  requests:
    cpu: 500m
    memory: 512Mi
  limits:
    cpu: 1000m
    memory: 1Gi

service:
  type: ClusterIP
  port: 80

ingress:
  enabled: true
  ingressClassName: nginx
  hosts:
    - grafana.smartdistributionbd.com
  tls:
    - secretName: grafana-tls
      hosts:
        - grafana.smartdistributionbd.com

datasources:
  datasources.yaml:
    apiVersion: 1
    datasources:
      - name: Prometheus
        type: prometheus
        url: http://prometheus:9090
        isDefault: true
      - name: Loki
        type: loki
        url: http://loki:3100

dashboardProviders:
  dashboardproviders.yaml:
    apiVersion: 1
    providers:
      - name: default
        orgId: 1
        folder: ''
        type: file
        disableDeletion: false
        editable: true
        options:
          path: /var/lib/grafana/dashboards/default

dashboards:
  default:
    system-overview:
      url: https://raw.githubusercontent.com/smart-distribution/erp-monitoring/main/dashboards/system-overview.json
```

### 11.3 loki-values.yml

```yaml
# monitoring/loki-values.yml
# Refer to section 5.2 for complete configuration
loki:
  auth_enabled: false
  commonConfig:
    replication_factor: 1
  storage:
    type: 'filesystem'
  schemaConfig:
    configs:
      - from: "2024-01-01"
        store: boltdb-shipper
        object_store: filesystem
        schema: v11
        index:
          prefix: index_
          period: 24h
  limits_config:
    retention_period: 2160h
    ingestion_rate_mb: 10
    ingestion_burst_size_mb: 20
  compactor:
    working_directory: /data/loki/compactor
    shared_store: filesystem
    retention_enabled: true

deploymentMode: SingleBinary

persistence:
  enabled: true
  size: 100Gi
  storageClassName: standard

resources:
  requests:
    cpu: 1000m
    memory: 2Gi
  limits:
    cpu: 2000m
    memory: 4Gi
```

### 11.4 alertmanager-values.yml

```yaml
# monitoring/alertmanager-values.yml
# Refer to section 6.2 for complete configuration
global:
  smtp_smarthost: 'smtp.gmail.com:587'
  smtp_from: 'alerts@smartdistributionbd.com'
  smtp_auth_username: 'alerts@smartdistributionbd.com'
  smtp_auth_password: '${SMTP_PASSWORD}'
  slack_api_url: '${SLACK_WEBHOOK_URL}'
  resolve_timeout: 5m

templates:
  - '/etc/alertmanager/templates/*.tmpl'

route:
  receiver: 'default'
  group_by: ['alertname', 'cluster', 'service', 'severity']
  group_wait: 30s
  group_interval: 5m
  repeat_interval: 4h
  routes:
    - match:
        severity: critical
      receiver: 'critical-alerts'
      group_wait: 0s
      repeat_interval: 15m
      continue: true
    - match:
        severity: warning
      receiver: 'warning-alerts'
      group_wait: 30s
      repeat_interval: 2h

inhibit_rules:
  - source_match:
      severity: 'critical'
    target_match:
      severity: 'warning'
    equal: ['alertname', 'cluster', 'service']

receivers:
  - name: 'default'
    email_configs:
      - to: 'ops@smartdistributionbd.com'
  - name: 'critical-alerts'
    slack_configs:
      - channel: '#alerts-critical'
        send_resolved: true
    email_configs:
      - to: 'oncall@smartdistributionbd.com'

persistence:
  enabled: true
  size: 5Gi
  storageClassName: standard

resources:
  requests:
    cpu: 100m
    memory: 256Mi
  limits:
    cpu: 200m
    memory: 512Mi
```

### 11.5 prometheus-rules.yml

```yaml
# monitoring/prometheus-rules.yml
apiVersion: monitoring.coreos.com/v1
kind: PrometheusRule
metadata:
  name: smart-distribution-rules
  namespace: monitoring
  labels:
    release: prometheus
spec:
  groups:
    # Critical alerts
    - name: critical_alerts
      rules:
        - alert: ServerDown
          expr: up{job="node-exporter"} == 0
          for: 2m
          labels:
            severity: critical
          annotations:
            summary: "Server {{ $labels.instance }} is down"
            description: "Server {{ $labels.instance }} has been down for more than 2 minutes."
            runbook_url: "https://wiki.smartdistributionbd.com/runbooks/server-down"
        
        - alert: DatabaseDown
          expr: pg_up == 0
          for: 1m
          labels:
            severity: critical
          annotations:
            summary: "PostgreSQL database is down"
            description: "PostgreSQL on {{ $labels.instance }} is not responding."
            runbook_url: "https://wiki.smartdistributionbd.com/runbooks/database-down"
    
    # Warning alerts
    - name: warning_alerts
      rules:
        - alert: HighCPU
          expr: 100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80
          for: 5m
          labels:
            severity: warning
          annotations:
            summary: "High CPU usage on {{ $labels.instance }}"
            description: "CPU usage is above 80% for more than 5 minutes."
    
    # Recording rules
    - name: recording_rules
      rules:
        - record: node:cpu_utilization:rate5m
          expr: 100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
        
        - record: node:memory_utilization:ratio
          expr: (node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes
```

### 11.6 grafana-dashboards.json

```json
{
  "apiVersion": 1,
  "providers": [
    {
      "name": "System Overview",
      "folder": "System",
      "type": "file",
      "options": {
        "path": "/var/lib/grafana/dashboards/system-overview.json"
      }
    },
    {
      "name": "Application Performance",
      "folder": "Application",
      "type": "file",
      "options": {
        "path": "/var/lib/grafana/dashboards/application-performance.json"
      }
    },
    {
      "name": "Database Performance",
      "folder": "Database",
      "type": "file",
      "options": {
        "path": "/var/lib/grafana/dashboards/database-performance.json"
      }
    },
    {
      "name": "Business Metrics",
      "folder": "Business",
      "type": "file",
      "options": {
        "path": "/var/lib/grafana/dashboards/business-metrics.json"
      }
    },
    {
      "name": "Kubernetes Cluster",
      "folder": "Kubernetes",
      "type": "file",
      "options": {
        "path": "/var/lib/grafana/dashboards/kubernetes-cluster.json"
      }
    }
  ]
}
```

### 11.7 promtail-config.yml

```yaml
# monitoring/promtail-config.yml
server:
  http_listen_port: 3101
  grpc_listen_port: 0

positions:
  filename: /tmp/positions.yaml

clients:
  - url: http://loki:3100/loki/api/v1/push

scrape_configs:
  - job_name: odoo-logs
    static_configs:
      - targets:
          - localhost
        labels:
          job: odoo-logs
          app: odoo
          __path__: /var/log/odoo/*.log
    pipeline_stages:
      - json:
          expressions:
            level: level
            message: message
            timestamp: timestamp
      - timestamp:
          source: timestamp
          format: RFC3339
      - labels:
          level:
      - output:
          source: message

  - job_name: postgresql-logs
    static_configs:
      - targets:
          - localhost
        labels:
          job: postgresql-logs
          app: postgresql
          __path__: /var/log/postgresql/*.log

  - job_name: kubernetes-pods
    kubernetes_sd_configs:
      - role: pod
        namespaces:
          names:
            - default
            - monitoring
    pipeline_stages:
      - cri: {}
      - match:
          selector: '{app="odoo"}'
          stages:
            - json:
                expressions:
                  level: level
            - labels:
                level:
    relabel_configs:
      - source_labels:
          - __meta_kubernetes_pod_node_name
        target_label: __host__
      - action: labelmap
        regex: __meta_kubernetes_pod_label_(.+)
      - source_labels:
          - __meta_kubernetes_namespace
        target_label: namespace
      - source_labels:
          - __meta_kubernetes_pod_name
        target_label: pod
```

---

## 12. Runbooks for Common Alerts

### 12.1 ServerDown Runbook

```markdown
# Runbook: ServerDown

## Alert
ServerDown: Instance down for >2 minutes

## Severity
P1 - Critical

## Impact
- Application unavailable for users
- Potential data loss if not resolved quickly

## Immediate Actions
1. Verify instance status in cloud console
2. Check if instance is stopped or terminated
3. If stopped, attempt to start the instance
4. If unresponsive, check system logs via console

## Diagnostic Steps

### Check Instance Status
```bash
# SSH to the server (if possible)
ssh user@server-ip

# Check system status
systemctl status
uptime
free -h
df -h
```

### Check Logs
```bash
# System logs
journalctl -xe

# Kernel logs
dmesg | tail -100

# Check for OOM
journalctl | grep -i "killed process"
```

### Network Connectivity
```bash
# Test connectivity
ping server-ip

# Check security groups/firewall
# Verify port 22 (SSH) and 8069 (Odoo) are open
```

## Resolution Steps

1. **If system is stuck:**
   - Attempt graceful reboot: `sudo reboot`
   - If unresponsive, force reboot from console

2. **If disk is full:**
   - Identify large files: `du -sh /var/log/*`
   - Clear old logs: `journalctl --vacuum-time=1d`
   - Remove temporary files

3. **If out of memory:**
   - Identify memory-hungry processes: `ps aux --sort=-%mem | head`
   - Restart Odoo service if necessary
   - Consider upgrading instance type

4. **If kernel panic:**
   - Capture screenshot from console
   - Force restart
   - Check for hardware issues

## Escalation
- If issue not resolved in 15 minutes, escalate to Infrastructure Lead
- If multiple servers affected, declare incident

## Post-Incident
- Document root cause
- Update monitoring thresholds if needed
- Implement preventive measures
```

### 12.2 HighCPU Runbook

```markdown
# Runbook: HighCPU

## Alert
HighCPU: CPU usage >80% for 5 minutes

## Severity
P2 - Warning

## Impact
- Application performance degradation
- Slower response times

## Immediate Actions
1. Identify high CPU processes
2. Determine if expected (batch job, report generation)
3. Check for runaway processes

## Diagnostic Steps

### Identify Processes
```bash
# Top processes by CPU
top -o %CPU

# Process tree with CPU usage
ps aux --sort=-%cpu | head -20

# Per-core CPU usage
mpstat -P ALL 1
```

### Odoo Specific
```bash
# Check Odoo worker processes
ps aux | grep odoo

# Check active database connections
psql -c "SELECT pid, state, query_start, query FROM pg_stat_activity WHERE state = 'active';"
```

### Application Logs
```bash
# Check Odoo logs for errors
tail -f /var/log/odoo/odoo.log | grep -i error

# Check for long-running requests
grep "longpolling" /var/log/odoo/odoo.log
```

## Resolution Steps

1. **Expected high load:**
   - Document in alert as "expected"
   - Monitor until completion
   - Consider scheduling during off-hours

2. **Runaway process:**
   - Identify process: `pidof process-name`
   - Kill if necessary: `kill -9 <pid>`
   - Investigate root cause

3. **Database issue:**
   - Identify slow queries in PostgreSQL
   - Kill long-running queries if needed
   - Optimize queries or add indexes

4. **Scale resources:**
   - Temporarily increase instance size
   - Add more workers
   - Consider horizontal scaling

## Escalation
- If CPU remains high for >30 minutes, escalate to DevOps Team
- If affecting production users, escalate immediately

## Prevention
- Implement resource limits
- Set up auto-scaling policies
- Optimize heavy operations
```

### 12.3 DatabaseSlow Runbook

```markdown
# Runbook: DatabaseSlow

## Alert
SlowQueries: Query duration >3 seconds

## Severity
P2 - Warning

## Impact
- Slow application response
- User experience degradation
- Potential timeouts

## Immediate Actions
1. Check database server status
2. Identify slow queries
3. Check for locks/blocking queries

## Diagnostic Steps

### Check Database Status
```bash
# Connect to PostgreSQL
psql -U odoo -d smart_distribution

# Check active connections
SELECT count(*), state FROM pg_stat_activity GROUP BY state;

# Check for locks
SELECT * FROM pg_locks WHERE NOT granted;
```

### Identify Slow Queries
```sql
-- Top 10 slowest queries
SELECT query, calls, mean_time, max_time, rows
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;

-- Currently running queries
SELECT pid, now() - query_start AS duration, query
FROM pg_stat_activity
WHERE state = 'active' AND query NOT LIKE '%pg_stat_activity%'
ORDER BY duration DESC;
```

### Check Replication (if replica exists)
```sql
-- Check replication lag
SELECT EXTRACT(EPOCH FROM (now() - pg_last_xact_replay_timestamp())) AS lag_seconds;
```

## Resolution Steps

1. **Kill blocking queries:**
   ```sql
   SELECT pg_terminate_backend(<pid>);
   ```

2. **Analyze and vacuum:**
   ```sql
   ANALYZE;
   VACUUM ANALYZE;
   ```

3. **Add missing indexes:**
   - Review slow queries
   - Create appropriate indexes
   - Test performance impact

4. **Optimize configuration:**
   - Check shared_buffers
   - Review effective_cache_size
   - Adjust work_mem if needed

5. **Scale resources:**
   - Increase database instance size
   - Add read replicas
   - Optimize connection pooling

## Escalation
- If queries cannot be identified, escalate to DBA
- If database becomes unresponsive, escalate immediately

## Prevention
- Regular query performance review
- Automated query analysis
- Index maintenance schedule
```

### 12.4 DiskSpace Runbook

```markdown
# Runbook: DiskSpace

## Alert
DiskFull/DiskSpaceLow: Disk usage >90% or >75%

## Severity
P1 - Critical (if >90%), P2 - Warning (if >75%)

## Impact
- Application crashes
- Database corruption risk
- Service unavailability

## Immediate Actions
1. Check disk usage by directory
2. Identify large files
3. Clear temporary/log files

## Diagnostic Steps

### Check Disk Usage
```bash
# Overall usage
df -h

# Directory sizes
du -sh /* 2>/dev/null | sort -hr | head -20
du -sh /var/* 2>/dev/null | sort -hr | head -20
du -sh /opt/* 2>/dev/null | sort -hr | head -20

# Large files
find /var -type f -size +100M -exec ls -lh {} \;
```

### Database Size
```bash
# PostgreSQL database sizes
psql -c "SELECT pg_database.datname, pg_database_size(pg_database.datname) FROM pg_database ORDER BY pg_database_size DESC;"

# Table sizes
psql -d smart_distribution -c "SELECT schemaname, tablename, pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) FROM pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema') ORDER BY pg_total_relation_size DESC LIMIT 20;"
```

## Resolution Steps

1. **Clear logs:**
   ```bash
   # Journal logs
   journalctl --vacuum-time=1d
   
   # Old Odoo logs
   find /var/log/odoo -name "*.log.*" -mtime +7 -delete
   
   # Nginx logs
   find /var/log/nginx -name "*.log.*" -mtime +7 -delete
   ```

2. **Clear temporary files:**
   ```bash
   rm -rf /tmp/*
   rm -rf /var/tmp/*
   ```

3. **Clear Docker (if applicable):**
   ```bash
   docker system prune -a
   ```

4. **Database maintenance:**
   ```sql
   -- Clear old logs
   DELETE FROM ir_logging WHERE create_date < NOW() - INTERVAL '30 days';
   
   -- Vacuum to reclaim space
   VACUUM FULL;
   ```

5. **Expand storage:**
   - Add additional volume
   - Resize existing volume
   - Migrate to larger instance

## Escalation
- If disk cannot be cleared, escalate to Infrastructure Team
- If data loss risk, escalate immediately

## Prevention
- Implement log rotation
- Set up automated cleanup
- Monitor disk usage trends
- Predictive alerting
```

### 12.5 PodCrashLoop Runbook

```markdown
# Runbook: PodCrashLoop

## Alert
PodCrashLoop: Container crash looping

## Severity
P1 - Critical

## Impact
- Service unavailability
- Data inconsistency
- Resource waste

## Immediate Actions
1. Check pod status
2. View pod logs
3. Check events

## Diagnostic Steps

### Check Pod Status
```bash
# Get pod details
kubectl describe pod <pod-name> -n <namespace>

# Check events
kubectl get events -n <namespace> --sort-by='.lastTimestamp'
```

### View Logs
```bash
# Current logs
kubectl logs <pod-name> -n <namespace> --tail=100

# Previous container logs
kubectl logs <pod-name> -n <namespace> --previous --tail=100

# All containers
kubectl logs <pod-name> -n <namespace> --all-containers --previous
```

### Check Resources
```bash
# Resource usage
kubectl top pod <pod-name> -n <namespace>

# Resource limits
kubectl get pod <pod-name> -n <namespace> -o yaml | grep -A 5 resources
```

## Common Causes and Resolution

1. **Out of Memory:**
   - Check: `kubectl describe pod` for OOMKilled
   - Resolution: Increase memory limit
   ```yaml
   resources:
     limits:
       memory: "2Gi"
   ```

2. **Liveness/Readiness probe failures:**
   - Check probe configuration
   - Resolution: Adjust probe thresholds or fix application

3. **Application error:**
   - Check application logs
   - Resolution: Fix application code or configuration

4. **Missing secrets/config:**
   - Check: `kubectl get secrets -n <namespace>`
   - Resolution: Create missing secrets

5. **Image pull error:**
   - Check image tag exists
   - Resolution: Fix image reference or registry access

## Resolution Steps

1. **Delete pod (forces restart):**
   ```bash
   kubectl delete pod <pod-name> -n <namespace>
   ```

2. **Scale deployment to 0 and back:**
   ```bash
   kubectl scale deployment <deployment-name> --replicas=0 -n <namespace>
   kubectl scale deployment <deployment-name> --replicas=3 -n <namespace>
   ```

3. **Rollback to previous version:**
   ```bash
   kubectl rollout undo deployment/<deployment-name> -n <namespace>
   ```

4. **Debug with debug container:**
   ```bash
   kubectl debug <pod-name> -n <namespace> -it --image=busybox --target=<container-name>
   ```

## Escalation
- If pod keeps crashing, escalate to DevOps Team
- If affecting production, escalate immediately

## Prevention
- Implement proper health checks
- Set appropriate resource limits
- Use graceful shutdown handlers
- Test deployments in staging
```

---

## 13. Dashboard URLs and Access

### 13.1 Dashboard URLs

| Service | URL | Purpose |
|---------|-----|---------|
| **Grafana** | https://grafana.smartdistributionbd.com | Primary monitoring dashboards |
| **Prometheus** | https://prometheus.smartdistributionbd.com | Metrics storage and query |
| **AlertManager** | https://alertmanager.smartdistributionbd.com | Alert management UI |
| **Sentry** | https://sentry.io/organizations/smart-distribution | Error tracking |
| **Loki** | http://loki:3100 (internal) | Log aggregation |

### 13.2 Access Control Configuration

#### Grafana RBAC

```yaml
# Grafana organization and role mapping
organizations:
  - name: "Smart Distribution"
    id: 1
    
    # Teams
    teams:
      - name: "Infrastructure"
        members: ["infra@smartdistributionbd.com"]
        role: Admin
        
      - name: "Developers"
        members: ["dev@smartdistributionbd.com"]
        role: Editor
        
      - name: "Business Users"
        members: ["business@smartdistributionbd.com"]
        role: Viewer
        
      - name: "ReadOnly"
        members: ["audit@smartdistributionbd.com"]
        role: Viewer

# Folder permissions
folders:
  - name: "System"
    permissions:
      - team: Infrastructure
        permission: Admin
      - team: Developers
        permission: View
        
  - name: "Business"
    permissions:
      - team: Infrastructure
        permission: Admin
      - team: Business Users
        permission: View
      - team: Developers
        permission: View
```

#### Prometheus Access Control

```yaml
# Basic authentication for Prometheus
basic_auth_users:
  admin: $2y$10$...  # bcrypt hash
  readonly: $2y$10$...

# IP allowlist
web:
  listen-address: "0.0.0.0:9090"
  external-url: "https://prometheus.smartdistributionbd.com"
  
# Remote write authentication (if using Thanos/Cortex)
remote_write:
  - url: http://thanos-receive:19291/api/v1/receive
    basic_auth:
      username: prometheus
      password: ${REMOTE_WRITE_PASSWORD}
```

### 13.3 API Access

```bash
# Grafana API Key generation
curl -X POST \
  https://grafana.smartdistributionbd.com/api/auth/keys \
  -H "Content-Type: application/json" \
  -u admin:password \
  -d '{
    "name": "automation",
    "role": "Admin",
    "secondsToLive": 86400
  }'

# Prometheus query API
curl -G \
  https://prometheus.smartdistributionbd.com/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  -u admin:password

# AlertManager silence API
curl -X POST \
  https://alertmanager.smartdistributionbd.com/api/v2/silences \
  -H "Content-Type: application/json" \
  -d '{
    "matchers": [{"name": "alertname", "value": "HighCPU", "isRegex": false}],
    "startsAt": "2024-01-01T00:00:00Z",
    "endsAt": "2024-01-01T02:00:00Z",
    "createdBy": "admin",
    "comment": "Maintenance window"
  }'
```

### 13.4 On-Call Rotation

```yaml
# On-call schedule
on_call:
  primary:
    schedule:
      - week: 1
        engineer: "engineer1@smartdistributionbd.com"
      - week: 2
        engineer: "engineer2@smartdistributionbd.com"
      - week: 3
        engineer: "engineer3@smartdistributionbd.com"
      - week: 4
        engineer: "engineer1@smartdistributionbd.com"
    
  escalation:
    level_1:
      wait_minutes: 5
      contacts: ["tech-lead@smartdistributionbd.com"]
    level_2:
      wait_minutes: 15
      contacts: ["cto@smartdistributionbd.com"]
```

---

## Document Control

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | 2026-02-03 | Unisoft Solutions DevOps Team | Initial document creation |

## Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Technical Lead | | | |
| Infrastructure Lead | | | |
| Security Officer | | | |

---

**END OF DOCUMENT DEPLOY-005**
