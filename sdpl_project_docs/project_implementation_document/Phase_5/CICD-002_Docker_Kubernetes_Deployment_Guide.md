# CICD-002: Docker and Kubernetes Deployment Guide

## Smart Distribution UniERP Ver 19.00 Implementation

---

**Document Information**

| Attribute | Value |
|-----------|-------|
| **Document ID** | CICD-002 |
| **Version** | 1.0.0 |
| **Status** | Draft |
| **Author** | DevOps Team |
| **Created Date** | 2026-02-03 |
| **Last Updated** | 2026-03-01 |
| **Review Cycle** | Quarterly |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy.

**Related Documents**
- FND-001: System Architecture Document
- FND-004: Infrastructure Architecture
- CICD-001: CI/CD Pipeline Configuration

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Docker Configuration](#2-docker-configuration)
3. [Kubernetes Manifests](#3-kubernetes-manifests)
4. [Deployment Strategies](#4-deployment-strategies)
5. [Scaling Configuration](#5-scaling-configuration)
6. [Storage Configuration](#6-storage-configuration)
7. [Deployment Scripts](#7-deployment-scripts)
8. [Operational Procedures](#8-operational-procedures)
9. [Monitoring and Logging](#9-monitoring-and-logging)
10. [Security Hardening](#10-security-hardening)

---

## 1. Executive Summary

### 1.1 Containerization Strategy

The Smart Distribution ERP implementation adopts a **container-first approach** using Docker and Kubernetes to achieve:

| Objective | Target | Strategy |
|-----------|--------|----------|
| **High Availability** | 99.5% uptime | Multi-replica deployment with automatic failover |
| **Scalability** | Support 70+ concurrent users | Horizontal Pod Autoscaling (HPA) |
| **Portability** | Consistent environments | Immutable container images |
| **Deployment Velocity** | Multiple daily deployments | Automated CI/CD pipeline |
| **Resource Efficiency** | Optimized cloud costs | Resource limits and requests |

### 1.2 Orchestration Architecture

```
+-------------------------------------------------------------------------+
|                         Kubernetes Cluster                              |
|  +---------------------------------------------------------------+     |
|  |                    Nginx Ingress Controller                      |     |
|  |           SSL Termination | Rate Limiting | Routing             |     |
|  +---------------------------------------------------------------+     |
|                              |                                          |
|  +---------------------------+-------------------------------------+    |
|  |                           |                                     |    |
|  |  +-----------------------------------------------------------+ |    |
|  |  |              Odoo Web Deployment (3 replicas)             | |    |
|  |  |  +----------+  +----------+  +----------+                 | |    |
|  |  |  |  Odoo-1  |  |  Odoo-2  |  |  Odoo-3  |  <- HPA         | |    |
|  |  |  +----------+  +----------+  +----------+                 | |    |
|  |  +-----------------------------------------------------------+ |    |
|  |                           |                                    |    |
|  |  +------------------------+--------------------------------+   |    |
|  |  |              Odoo Cron Deployment (1 replica)          |   |    |
|  |  |              Scheduled Jobs | Background Tasks         |   |    |
|  |  +--------------------------------------------------------+   |    |
|  |                                                               |    |
|  |  +-----------------------------------------------------------+ |    |
|  |  |              Redis Service (Session Store)                | |    |
|  |  +-----------------------------------------------------------+ |    |
|  |                                                               |    |
|  |  +-----------------------------------------------------------+ |    |
|  |  |              PostgreSQL StatefulSet                       | |    |
|  |  |              (Primary + Standby Replica)                  | |    |
|  |  +-----------------------------------------------------------+ |    |
|  +---------------------------------------------------------------+    |
+-------------------------------------------------------------------------+
```

### 1.3 Environment Matrix

| Environment | Kubernetes Namespace | Purpose | Access |
|-------------|---------------------|---------|--------|
| **Development** | `smart-distribution-dev` | Local development, feature testing | Developers only |
| **Staging** | `smart-distribution-staging` | Integration testing, UAT | QA + Internal users |
| **Production** | `smart-distribution-prod` | Live ERP system | End users (70+) |
| **DR (AWS)** | `smart-distribution-dr` | Disaster recovery | Failover only |

---

## 2. Docker Configuration

### 2.1 Dockerfile for Odoo 19

Create file: `docker/Dockerfile`

```dockerfile
# =============================================================================
# Smart Distribution ERP - Odoo 19 Container Image
# Document: CICD-002
# Purpose: Production-ready Odoo 19 container with custom modules
# =============================================================================

# -----------------------------------------------------------------------------
# Stage 1: Builder Stage
# -----------------------------------------------------------------------------
FROM python:3.11-slim-bookworm AS builder

# Build metadata
LABEL maintainer="Smart Distribution DevOps Team <devops@smartdistributionbd.com>"
LABEL version="19.0.0"
LABEL description="Smart Distribution ERP - Odoo 19 CE with Custom Modules"

# Build arguments
ARG ODOO_VERSION=19.0
ARG ODOO_RELEASE=20260101

# Prevent interactive prompts during build
ENV DEBIAN_FRONTEND=noninteractive

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    g++ \
    libpq-dev \
    libxml2-dev \
    libxslt1-dev \
    libldap2-dev \
    libsasl2-dev \
    libtiff5-dev \
    libjpeg62-turbo-dev \
    libopenjp2-7-dev \
    zlib1g-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    libxcb1-dev \
    libffi-dev \
    cargo \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create virtual environment for Python packages
RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Install Python dependencies
COPY ./requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r /tmp/requirements.txt

# -----------------------------------------------------------------------------
# Stage 2: Final Runtime Stage
# -----------------------------------------------------------------------------
FROM python:3.11-slim-bookworm AS final

# Runtime metadata
LABEL maintainer="Smart Distribution DevOps Team <devops@smartdistributionbd.com>"
LABEL version="19.0.0"
LABEL description="Smart Distribution ERP - Odoo 19 CE Production Runtime"

# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Odoo environment variables
ENV ODOO_VERSION=19.0 \
    ODOO_RC=/etc/odoo/odoo.conf \
    ODOO_DATA_DIR=/var/lib/odoo \
    ODOO_ADDONS_DIR=/mnt/extra-addons \
    ODOO_FILESTORE_DIR=/var/lib/odoo/filestore \
    ODOO_SESSIONS_DIR=/var/lib/odoo/sessions \
    PATH="/opt/venv/bin:$PATH" \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8

# Install runtime dependencies only
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    curl \
    fontconfig \
    fonts-dejavu-core \
    fonts-dejavu-extra \
    fonts-liberation \
    fonts-noto-core \
    fonts-noto-cjk \
    libblas3 \
    libfreetype6 \
    libgomp1 \
    libjpeg62-turbo \
    liblapack3 \
    libldap-2.5-0 \
    liblcms2-2 \
    libopenjp2-7 \
    libpq5 \
    libtiff6 \
    libwebp7 \
    libx11-6 \
    libxcb1 \
    libxext6 \
    libxml2 \
    libxslt1.1 \
    libzip4 \
    nodejs \
    npm \
    poppler-utils \
    postgresql-client \
    unzip \
    xfonts-75dpi \
    xfonts-base \
    xz-utils \
    && rm -rf /var/lib/apt/lists/*

# Install wkhtmltopdf for PDF generation
RUN curl -o wkhtmltopdf.deb -sSL https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltopdf_0.12.6.1-3.bookworm_amd64.deb && \
    apt-get update && \
    apt-get install -y --no-install-recommends ./wkhtmltopdf.deb && \
    rm -rf /var/lib/apt/lists/* wkhtmltopdf.deb

# Copy Python virtual environment from builder
COPY --from=builder /opt/venv /opt/venv

# Create Odoo user and directories
RUN groupadd -g 1000 odoo && \
    useradd -u 1000 -g odoo -d /var/lib/odoo -s /bin/bash odoo && \
    mkdir -p /etc/odoo /var/lib/odoo /mnt/extra-addons \
             /var/lib/odoo/filestore /var/lib/odoo/sessions \
             /var/log/odoo /tmp/odoo-sessions && \
    chown -R odoo:odoo /var/lib/odoo /mnt/extra-addons \
                       /var/log/odoo /tmp/odoo-sessions

# Copy Odoo 19 source code
COPY --chown=odoo:odoo ./odoo-source/odoo /usr/lib/python3/dist-packages/odoo
COPY --chown=odoo:odoo ./odoo-source/addons /usr/lib/python3/dist-packages/odoo/addons

# Copy custom modules
COPY --chown=odoo:odoo ./custom-addons/sd_lc_management /mnt/extra-addons/sd_lc_management
COPY --chown=odoo:odoo ./custom-addons/sd_landing_cost /mnt/extra-addons/sd_landing_cost
COPY --chown=odoo:odoo ./custom-addons/sd_bangladesh_vat /mnt/extra-addons/sd_bangladesh_vat
COPY --chown=odoo:odoo ./custom-addons/sd_mobile_sales /mnt/extra-addons/sd_mobile_sales
COPY --chown=odoo:odoo ./custom-addons/sd_base_customizations /mnt/extra-addons/sd_base_customizations

# Copy OCA modules (v2.0 3-tier module strategy)
COPY --chown=odoo:odoo ./oca-addons/account_credit_control /mnt/extra-addons/account_credit_control
COPY --chown=odoo:odoo ./oca-addons/partner_credit_limit /mnt/extra-addons/partner_credit_limit
COPY --chown=odoo:odoo ./oca-addons/base_tier_validation /mnt/extra-addons/base_tier_validation

# Copy configuration template
COPY --chown=odoo:odoo docker/odoo.conf.template /etc/odoo/odoo.conf.template

# Copy entrypoint script
COPY --chown=odoo:odoo docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Set up volumes
VOLUME ["/var/lib/odoo", "/mnt/extra-addons", "/etc/odoo", "/var/log/odoo"]

# Expose Odoo ports
EXPOSE 8069 8071 8072

# Switch to non-root user
USER odoo

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:8069/web/health || exit 1

# Set entrypoint
ENTRYPOINT ["/entrypoint.sh"]
CMD ["odoo"]
```

### 2.2 Docker Compose for Development

Create file: `docker-compose.yml`

```yaml
# =============================================================================
# Smart Distribution ERP - Docker Compose Development Configuration
# Document: CICD-002
# Purpose: Local development environment with all required services
# =============================================================================

version: '3.8'

x-odoo-environment: &odoo-environment
  DB_HOST: db
  DB_PORT: 5432
  DB_USER: odoo
  DB_PASSWORD: odoo_dev_password_2026
  DB_NAME: smart_distribution_dev
  DB_MAXCONN: 32
  DB_SSLMODE: disable
  ADMIN_PASSWORD: admin_dev_master_key_2026
  HTTP_INTERFACE: 0.0.0.0
  HTTP_PORT: 8069
  LONGPOLLING_PORT: 8072
  PROXY_MODE: "False"
  WORKERS: 0
  MAX_CRON_THREADS: 1
  LIMIT_MEMORY_HARD: 1073741824
  LIMIT_MEMORY_SOFT: 858993459
  LIMIT_TIME_CPU: 600
  LIMIT_TIME_REAL: 1200
  LIMIT_TIME_REAL_CRON: 1200
  LOG_LEVEL: debug
  LOGFILE: ""
  EMAIL_FROM: noreply@smartdistributionbd.local
  SMTP_SERVER: mailhog
  SMTP_PORT: 1025
  SMTP_SSL: "False"
  TIMEZONE: Asia/Dhaka
  WITHOUT_DEMO: "False"
  SD_LC_DEFAULT_BANK: "Eastern Bank Limited"
  SD_LC_DEFAULT_CURRENCY: "USD"
  SD_LANDING_COST_DEFAULT_DUTY_RATE: "25"
  SD_LANDING_COST_VAT_RATE: "15"
  SD_CREDIT_CONTROL_ALERT_THRESHOLD: "80"
  SD_CREDIT_CONTROL_BLOCK_THRESHOLD: "100"
  SD_VAT_MUSHAK_ENABLED: "True"
  SD_VAT_DEFAULT_BIN: "0012345678901"

services:
  web:
    build:
      context: .
      dockerfile: docker/Dockerfile
      target: final
    container_name: sd-erp-web-dev
    hostname: sd-erp-web-dev
    restart: unless-stopped
    environment:
      <<: *odoo-environment
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./custom-addons:/mnt/extra-addons:rw
      - ./docker/odoo.conf:/etc/odoo/odoo.conf:ro
      - ./logs:/var/log/odoo
    ports:
      - "8069:8069"
      - "8072:8072"
      - "8888:8888"
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    networks:
      - sd-erp-network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8069/web/database/selector"]
      interval: 30s
      timeout: 10s
      retries: 5
      start_period: 60s
    command: >
      bash -c "
        odoo --config=/etc/odoo/odoo.conf
             --dev=reload,qweb,werkzeug,xml
             --log-level=debug_sql
      "

  db:
    image: postgres:15.8-alpine
    container_name: sd-erp-db-dev
    hostname: sd-erp-db-dev
    restart: unless-stopped
    environment:
      POSTGRES_DB: postgres
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: odoo_dev_password_2026
      POSTGRES_INITDB_ARGS: "--encoding=UTF-8 --lc-collate=C --lc-ctype=C"
      PGDATA: /var/lib/postgresql/data/pgdata
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
      - ./docker/postgres/init:/docker-entrypoint-initdb.d:ro
      - ./backups:/backups
    ports:
      - "5432:5432"
    networks:
      - sd-erp-network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo -d postgres"]
      interval: 10s
      timeout: 5s
      retries: 5
      start_period: 30s
    command: >
      postgres
        -c max_connections=200
        -c shared_buffers=512MB
        -c effective_cache_size=1536MB
        -c maintenance_work_mem=128MB
        -c checkpoint_completion_target=0.9
        -c wal_buffers=16MB
        -c log_statement=all

  redis:
    image: redis:7.2-alpine
    container_name: sd-erp-redis-dev
    hostname: sd-erp-redis-dev
    restart: unless-stopped
    command: >
      redis-server
        --maxmemory 256mb
        --maxmemory-policy allkeys-lru
        --appendonly yes
        --appendfsync everysec
    volumes:
      - redis-data:/data
    ports:
      - "6379:6379"
    networks:
      - sd-erp-network
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 5

  mailhog:
    image: mailhog/mailhog:latest
    container_name: sd-erp-mailhog-dev
    hostname: sd-erp-mailhog-dev
    restart: unless-stopped
    ports:
      - "1025:1025"
      - "8025:8025"
    networks:
      - sd-erp-network

  pgadmin:
    image: dpage/pgadmin4:8
    container_name: sd-erp-pgadmin-dev
    hostname: sd-erp-pgadmin-dev
    restart: unless-stopped
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@smartdistributionbd.local
      PGADMIN_DEFAULT_PASSWORD: admin123
      PGADMIN_CONFIG_SERVER_MODE: "False"
    volumes:
      - pgadmin-data:/var/lib/pgadmin
    ports:
      - "5050:80"
    networks:
      - sd-erp-network
    depends_on:
      - db

volumes:
  odoo-web-data:
    driver: local
  odoo-db-data:
    driver: local
  redis-data:
    driver: local
  pgadmin-data:
    driver: local

networks:
  sd-erp-network:
    driver: bridge
    ipam:
      config:
        - subnet: 172.28.0.0/16
```

### 2.3 Entrypoint Script

Create file: `docker/entrypoint.sh`

```bash
#!/bin/bash
# Smart Distribution ERP - Odoo 19 Container Entrypoint
set -e

ODOO_RC="${ODOO_RC:-/etc/odoo/odoo.conf}"
ODOO_DATA_DIR="${ODOO_DATA_DIR:-/var/lib/odoo}"

log_info() {
    echo "[INFO] $(date '+%Y-%m-%d %H:%M:%S') - $1"
}

wait_for_postgres() {
    log_info "Waiting for PostgreSQL at ${DB_HOST}:${DB_PORT:-5432}..."
    local max_attempts=30
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        if pg_isready -h "${DB_HOST}" -p "${DB_PORT:-5432}" -U "${DB_USER}" > /dev/null 2>&1; then
            log_info "PostgreSQL is ready!"
            return 0
        fi
        log_info "PostgreSQL not ready, attempt $attempt/$max_attempts. Waiting..."
        sleep 2
        attempt=$((attempt + 1))
    done
    
    log_error "PostgreSQL did not become ready within timeout"
    return 1
}

generate_config() {
    log_info "Generating Odoo configuration..."
    if [ -f /etc/odoo/odoo.conf.template ]; then
        envsubst < /etc/odoo/odoo.conf.template > "$ODOO_RC"
        log_info "Configuration generated at $ODOO_RC"
    else
        log_error "Configuration template not found!"
        exit 1
    fi
}

setup_directories() {
    log_info "Setting up directories..."
    mkdir -p "$ODOO_DATA_DIR/filestore" "$ODOO_DATA_DIR/sessions" /var/log/odoo
    chmod 755 "$ODOO_DATA_DIR/filestore"
    chmod 700 "$ODOO_DATA_DIR/sessions"
}

main() {
    log_info "Starting Smart Distribution ERP - Odoo 19 Container"
    setup_directories
    generate_config
    
    if [ -n "$DB_HOST" ] && [ "$SKIP_DB_CHECK" != "true" ]; then
        wait_for_postgres
    fi
    
    case "${1:-odoo}" in
        odoo|odoo-bin)
            log_info "Starting Odoo server..."
            exec odoo --config="$ODOO_RC" "${@:2}"
            ;;
        shell|scaffold|help)
            exec odoo "$@"
            ;;
        psql)
            exec psql -h "$DB_HOST" -p "${DB_PORT:-5432}" -U "$DB_USER" -d "$DB_NAME"
            ;;
        *)
            exec "$@"
            ;;
    esac
}

main "$@"
```

---

## 3. Kubernetes Manifests

### 3.1 Namespace Configuration

Create file: `k8s/01-namespace.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - Kubernetes Namespace Configuration
# Document: CICD-002
# Purpose: Namespace and resource quotas for Smart Distribution ERP
# =============================================================================

---
# Production Namespace
apiVersion: v1
kind: Namespace
metadata:
  name: smart-distribution-prod
  labels:
    app: smart-distribution-erp
    environment: production
    version: "19.0"
    managed-by: kubernetes
    project: smart-distribution-erp
  annotations:
    description: "Production environment for Smart Distribution UniERP Ver 19.00"
    support-email: "devops@smartdistributionbd.com"
    cost-center: "erp-implementation"

---
# Staging Namespace
apiVersion: v1
kind: Namespace
metadata:
  name: smart-distribution-staging
  labels:
    app: smart-distribution-erp
    environment: staging
    version: "19.0"
    managed-by: kubernetes
    project: smart-distribution-erp
  annotations:
    description: "Staging environment for Smart Distribution UniERP"

---
# Development Namespace
apiVersion: v1
kind: Namespace
metadata:
  name: smart-distribution-dev
  labels:
    app: smart-distribution-erp
    environment: development
    version: "19.0"
    managed-by: kubernetes
    project: smart-distribution-erp

---
# Resource Quota for Production
apiVersion: v1
kind: ResourceQuota
metadata:
  name: sd-erp-resource-quota
  namespace: smart-distribution-prod
spec:
  hard:
    requests.cpu: "20"
    requests.memory: 64Gi
    limits.cpu: "40"
    limits.memory: 128Gi
    pods: "50"
    services: "20"
    persistentvolumeclaims: "20"
    secrets: "50"
    configmaps: "50"

---
# Resource Quota for Staging
apiVersion: v1
kind: ResourceQuota
metadata:
  name: sd-erp-resource-quota
  namespace: smart-distribution-staging
spec:
  hard:
    requests.cpu: "10"
    requests.memory: 32Gi
    limits.cpu: "20"
    limits.memory: 64Gi
    pods: "30"
    services: "15"
    persistentvolumeclaims: "15"

---
# Limit Range for Production
apiVersion: v1
kind: LimitRange
metadata:
  name: sd-erp-limit-range
  namespace: smart-distribution-prod
spec:
  limits:
    - default:
        cpu: "2"
        memory: 4Gi
      defaultRequest:
        cpu: "500m"
        memory: 1Gi
      max:
        cpu: "4"
        memory: 8Gi
      min:
        cpu: "100m"
        memory: 256Mi
      type: Container

---
# Network Policy - Deny All Ingress by Default
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-ingress
  namespace: smart-distribution-prod
spec:
  podSelector: {}
  policyTypes:
    - Ingress

---
# Network Policy - Allow Odoo to PostgreSQL
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-odoo-to-postgres
  namespace: smart-distribution-prod
spec:
  podSelector:
    matchLabels:
      app: postgresql
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: odoo
      ports:
        - protocol: TCP
          port: 5432

---
# Network Policy - Allow Odoo to Redis
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-odoo-to-redis
  namespace: smart-distribution-prod
spec:
  podSelector:
    matchLabels:
      app: redis
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: odoo
      ports:
        - protocol: TCP
          port: 6379

---
# Network Policy - Allow Ingress to Odoo
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-ingress-to-odoo
  namespace: smart-distribution-prod
spec:
  podSelector:
    matchLabels:
      app: odoo
  policyTypes:
    - Ingress
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              app.kubernetes.io/name: ingress-nginx
      ports:
        - protocol: TCP
          port: 8069
        - protocol: TCP
          port: 8072
```

### 3.2 ConfigMaps

Create file: `k8s/02-configmaps.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - Kubernetes ConfigMaps
# Document: CICD-002
# Purpose: Configuration data for Smart Distribution ERP services
# =============================================================================

---
# Odoo Configuration ConfigMap
apiVersion: v1
kind: ConfigMap
metadata:
  name: odoo-config
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: configuration
data:
  odoo.conf: |
    [options]
    ; Core Settings
    admin_passwd = ${ADMIN_PASSWORD}
    addons_path = /usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons
    data_dir = /var/lib/odoo
    
    ; Database Configuration
    db_host = postgresql.smart-distribution-prod.svc.cluster.local
    db_port = 5432
    db_user = odoo
    db_maxconn = 64
    db_sslmode = require
    
    ; Connection Pooling
    db_maxconn_gevent = 128
    max_cron_threads = 2
    workers = 4
    
    ; Network Configuration
    http_interface = 0.0.0.0
    http_port = 8069
    longpolling_port = 8072
    proxy_mode = True
    x_sendfile = False
    
    ; Performance Tuning
    limit_memory_hard = 2684354560
    limit_memory_soft = 2147483648
    limit_request = 8192
    limit_time_cpu = 1200
    limit_time_real = 2400
    limit_time_real_cron = 4800
    
    ; Session Management
    session_gc = 86400
    session_lifetime = 604800
    session_cookie_lifetime = 604800
    
    ; Logging Configuration
    logfile = /var/log/odoo/odoo.log
    log_level = info
    log_handler = :INFO
    log_db = False
    log_db_level = warning
    syslog = False
    
    ; Email Configuration
    email_from = noreply@smartdistributionbd.com
    smtp_server = smtp.sendgrid.net
    smtp_port = 587
    smtp_ssl = True
    
    ; Internationalization
    language = en_US
    timezone = Asia/Dhaka
    
    ; Security Settings
    list_db = False
    secure_proxy_ssl_header = True
    
    ; Module Loading
    without_demo = all
    
    ; Gevent / Long Polling
    gevent_port = 8072
    gevent_path = /longpolling

---
# Odoo Configuration for Staging
apiVersion: v1
kind: ConfigMap
metadata:
  name: odoo-config
  namespace: smart-distribution-staging
  labels:
    app: odoo
    component: configuration
data:
  odoo.conf: |
    [options]
    admin_passwd = ${ADMIN_PASSWORD}
    addons_path = /usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons
    data_dir = /var/lib/odoo
    db_host = postgresql.smart-distribution-staging.svc.cluster.local
    db_port = 5432
    db_user = odoo
    db_maxconn = 32
    db_sslmode = prefer
    max_cron_threads = 1
    workers = 2
    http_interface = 0.0.0.0
    http_port = 8069
    longpolling_port = 8072
    proxy_mode = True
    limit_memory_hard = 2147483648
    limit_memory_soft = 1717986918
    limit_request = 4096
    limit_time_cpu = 600
    limit_time_real = 1200
    limit_time_real_cron = 2400
    logfile = /var/log/odoo/odoo.log
    log_level = debug
    email_from = noreply@staging.smartdistributionbd.com
    timezone = Asia/Dhaka
    list_db = False
    without_demo = all

---
# Custom Module Configuration ConfigMap
apiVersion: v1
kind: ConfigMap
metadata:
  name: odoo-custom-config
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: custom-config
data:
  # LC Management Module Settings
  SD_LC_DEFAULT_BANK: "Eastern Bank Limited"
  SD_LC_DEFAULT_CURRENCY: "USD"
  SD_LC_ALLOW_BACKDATED: "false"
  SD_LC_AUTO_EXPIRE_DAYS: "90"
  
  # Landing Cost Module Settings
  SD_LANDING_COST_DEFAULT_DUTY_RATE: "25"
  SD_LANDING_COST_VAT_RATE: "15"
  SD_LANDING_COST_AIT_RATE: "5"
  SD_LANDING_COST_ATV_RATE: "3"
  SD_LANDING_COST_RD_RATE: "5"
  SD_LANDING_COST_CD_RATE: "25"
  SD_LANDING_COST_SD_RATE: "20"
  SD_LANDING_COST_FREIGHT_FACTOR: "5"
  SD_LANDING_COST_INSURANCE_FACTOR: "1.5"
  
  # Credit Control Module Settings
  SD_CREDIT_CONTROL_ALERT_THRESHOLD: "80"
  SD_CREDIT_CONTROL_BLOCK_THRESHOLD: "100"
  SD_CREDIT_CONTROL_GRACE_DAYS: "7"
  SD_CREDIT_CONTROL_AUTO_HOLD: "true"
  SD_CREDIT_CONTROL_NOTIFY_SALES: "true"
  SD_CREDIT_CONTROL_NOTIFY_FINANCE: "true"
  
  # Bangladesh VAT Module Settings
  SD_VAT_MUSHAK_ENABLED: "true"
  SD_VAT_MUSHAK_VERSION: "19.1"
  SD_VAT_DEFAULT_BIN: "0012345678901"
  SD_VAT_DEFAULT_TAX_CATEGORY: "General"
  SD_VAT_EFILE_ENABLED: "true"
  
  # Mobile Sales API Settings
  SD_MOBILE_API_RATE_LIMIT: "1000"
  SD_MOBILE_API_TIMEOUT: "30"
  SD_MOBILE_SYNC_BATCH_SIZE: "100"
  SD_MOBILE_OFFLINE_LIMIT_HOURS: "24"

---
# Nginx Ingress Configuration ConfigMap
apiVersion: v1
kind: ConfigMap
metadata:
  name: nginx-config
  namespace: smart-distribution-prod
  labels:
    app: nginx
    component: ingress
data:
  # Timeouts
  proxy-connect-timeout: "600"
  proxy-send-timeout: "600"
  proxy-read-timeout: "600"
  
  # Buffer sizes
  proxy-buffer-size: "8k"
  proxy-buffers: "4 8k"
  
  # Rate limiting
  limit-rps: "100"
  limit-connections: "50"
  
  # SSL settings
  ssl-protocols: "TLSv1.2 TLSv1.3"
  ssl-ciphers: "ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384"
  ssl-prefer-server-ciphers: "true"
  
  # Enable compression
  enable-brotli: "true"
  brotli-level: "6"
  brotli-types: "application/json application/javascript text/css text/plain text/xml"
  
  # Custom headers
  proxy-hide-headers: "Server X-Powered-By"
  
  # Logging format
  log-format-escape-json: "true"
  log-format-upstream: '{"timestamp":"$time_iso8601","remote_addr":"$remote_addr","request":"$request","status":$status,"request_time":$request_time,"upstream_response_time":$upstream_response_time,"upstream_addr":"$upstream_addr","http_host":"$http_host","http_referer":"$http_referer","http_user_agent":"$http_user_agent","body_bytes_sent":$body_bytes_sent}'

---
# Redis Configuration ConfigMap
apiVersion: v1
kind: ConfigMap
metadata:
  name: redis-config
  namespace: smart-distribution-prod
  labels:
    app: redis
    component: configuration
data:
  redis.conf: |
    # Memory Management
    maxmemory 512mb
    maxmemory-policy allkeys-lru
    
    # Persistence
    appendonly yes
    appendfsync everysec
    no-appendfsync-on-rewrite yes
    auto-aof-rewrite-percentage 100
    auto-aof-rewrite-min-size 64mb
    
    # Snapshotting
    save 900 1
    save 300 10
    save 60 10000
    
    # Performance
    tcp-keepalive 300
    timeout 0
    tcp-backlog 511
    
    # Security
    protected-mode yes
    
    # Logging
    loglevel notice
    
    # Limits
    maxclients 10000
    
    # Slow log
    slowlog-log-slower-than 10000
    slowlog-max-len 128
```


### 3.3 Secrets

Create file: `k8s/03-secrets.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - Kubernetes Secrets
# Document: CICD-002
# Purpose: Sensitive configuration data for Smart Distribution ERP
# IMPORTANT: This file contains example values - DO NOT USE IN PRODUCTION
#            Use external secret management (Vault, Sealed Secrets, etc.)
# =============================================================================

---
# Database Credentials
apiVersion: v1
kind: Secret
metadata:
  name: database-credentials
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: database
type: Opaque
stringData:
  # PostgreSQL credentials
  DB_PASSWORD: "CHANGE_THIS_TO_SECURE_PASSWORD"
  DB_USER: "odoo_prod"
  DB_NAME: "smart_distribution_prod"
  
  # PostgreSQL admin password (for backups/restores)
  POSTGRES_PASSWORD: "CHANGE_THIS_TO_SECURE_ADMIN_PASSWORD"
  
  # Connection string (for external tools)
  DATABASE_URL: "postgresql://odoo_prod:CHANGE_THIS@postgresql:5432/smart_distribution_prod?sslmode=require"

---
# Odoo Admin Password (Master Password)
apiVersion: v1
kind: Secret
metadata:
  name: admin-password
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: security
type: Opaque
stringData:
  # Master password for database management
  ADMIN_PASSWORD: "CHANGE_THIS_TO_VERY_STRONG_MASTER_PASSWORD"
  
  # Admin user credentials (initial setup)
  ODOO_ADMIN_LOGIN: "admin"
  ODOO_ADMIN_PASSWORD: "CHANGE_THIS_TO_STRONG_ADMIN_PASSWORD"

---
# SMTP Credentials
apiVersion: v1
kind: Secret
metadata:
  name: smtp-credentials
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: email
type: Opaque
stringData:
  SMTP_USER: "apikey"
  SMTP_PASSWORD: "CHANGE_THIS_TO_SENDGRID_API_KEY"
  SMTP_FROM: "noreply@smartdistributionbd.com"

---
# API Keys and External Service Credentials
apiVersion: v1
kind: Secret
metadata:
  name: api-keys
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: external-services
type: Opaque
stringData:
  # Bangladesh Bank API (for exchange rates)
  BB_API_KEY: "CHANGE_THIS_TO_BANGLADESH_BANK_API_KEY"
  BB_API_SECRET: "CHANGE_THIS_TO_BANGLADESH_BANK_API_SECRET"
  
  # NBR API (for tax verification)
  NBR_API_KEY: "CHANGE_THIS_TO_NBR_API_KEY"
  NBR_API_SECRET: "CHANGE_THIS_TO_NBR_API_SECRET"
  
  # SMS Gateway (for notifications)
  SMS_API_KEY: "CHANGE_THIS_TO_SMS_GATEWAY_API_KEY"
  SMS_API_SECRET: "CHANGE_THIS_TO_SMS_GATEWAY_API_SECRET"
  
  # Mobile Sales API
  MOBILE_API_SECRET: "CHANGE_THIS_TO_MOBILE_API_JWT_SECRET"
  MOBILE_API_KEY: "CHANGE_THIS_TO_MOBILE_API_KEY"
  
  # S3/Storage Credentials (for backups)
  AWS_ACCESS_KEY_ID: "CHANGE_THIS_TO_AWS_ACCESS_KEY"
  AWS_SECRET_ACCESS_KEY: "CHANGE_THIS_TO_AWS_SECRET_KEY"
  
  # Redis Password (if authentication enabled)
  REDIS_PASSWORD: "CHANGE_THIS_TO_REDIS_PASSWORD"

---
# TLS Certificate (Example - Use cert-manager in production)
apiVersion: v1
kind: Secret
metadata:
  name: erp-tls-secret
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: tls
type: kubernetes.io/tls
data:
  # Base64 encoded TLS certificate and key
  # Use: cat cert.pem | base64 -w 0
  # Use: cat key.pem | base64 -w 0
  tls.crt: "BASE64_ENCODED_CERTIFICATE"
  tls.key: "BASE64_ENCODED_PRIVATE_KEY"

---
# Staging Secrets
apiVersion: v1
kind: Secret
metadata:
  name: database-credentials
  namespace: smart-distribution-staging
  labels:
    app: odoo
    component: database
type: Opaque
stringData:
  DB_PASSWORD: "CHANGE_THIS_TO_STAGING_DB_PASSWORD"
  DB_USER: "odoo_staging"
  DB_NAME: "smart_distribution_staging"
  POSTGRES_PASSWORD: "CHANGE_THIS_TO_STAGING_ADMIN_PASSWORD"

---
apiVersion: v1
kind: Secret
metadata:
  name: admin-password
  namespace: smart-distribution-staging
  labels:
    app: odoo
    component: security
type: Opaque
stringData:
  ADMIN_PASSWORD: "CHANGE_THIS_TO_STAGING_MASTER_PASSWORD"
  ODOO_ADMIN_LOGIN: "admin"
  ODOO_ADMIN_PASSWORD: "CHANGE_THIS_TO_STAGING_ADMIN_PASSWORD"
```

### 3.4 Deployments

Create file: `k8s/04-deployments.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - Kubernetes Deployments
# Document: CICD-002
# Purpose: Odoo application deployments
# =============================================================================

---
# Odoo Web Workers Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: web
    version: "19.0"
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: odoo
      component: web
  template:
    metadata:
      labels:
        app: odoo
        component: web
        version: "19.0"
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "8069"
        prometheus.io/path: "/metrics"
    spec:
      serviceAccountName: odoo-service-account
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        runAsGroup: 1000
        fsGroup: 1000
      containers:
        - name: odoo
          image: registry.digitalocean.com/smart-distribution/odoo:19.0.0
          imagePullPolicy: Always
          ports:
            - name: http
              containerPort: 8069
              protocol: TCP
            - name: longpolling
              containerPort: 8072
              protocol: TCP
          env:
            # Database Configuration
            - name: DB_HOST
              value: "postgresql.smart-distribution-prod.svc.cluster.local"
            - name: DB_PORT
              value: "5432"
            - name: DB_USER
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_USER
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_PASSWORD
            - name: DB_NAME
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_NAME
            
            # Admin Password
            - name: ADMIN_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: admin-password
                  key: ADMIN_PASSWORD
            
            # SMTP Configuration
            - name: SMTP_USER
              valueFrom:
                secretKeyRef:
                  name: smtp-credentials
                  key: SMTP_USER
            - name: SMTP_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: smtp-credentials
                  key: SMTP_PASSWORD
            
            # Worker Configuration
            - name: WORKERS
              value: "4"
            - name: MAX_CRON_THREADS
              value: "0"
            - name: LIMIT_MEMORY_HARD
              value: "2684354560"
            - name: LIMIT_MEMORY_SOFT
              value: "2147483648"
            - name: LIMIT_TIME_CPU
              value: "1200"
            - name: LIMIT_TIME_REAL
              value: "2400"
            
            # Custom Module Configuration
            - name: SD_LC_DEFAULT_BANK
              valueFrom:
                configMapKeyRef:
                  name: odoo-custom-config
                  key: SD_LC_DEFAULT_BANK
            - name: SD_LANDING_COST_DEFAULT_DUTY_RATE
              valueFrom:
                configMapKeyRef:
                  name: odoo-custom-config
                  key: SD_LANDING_COST_DEFAULT_DUTY_RATE
            - name: SD_CREDIT_CONTROL_ALERT_THRESHOLD
              valueFrom:
                configMapKeyRef:
                  name: odoo-custom-config
                  key: SD_CREDIT_CONTROL_ALERT_THRESHOLD
            - name: SD_VAT_MUSHAK_ENABLED
              valueFrom:
                configMapKeyRef:
                  name: odoo-custom-config
                  key: SD_VAT_MUSHAK_ENABLED
          
          resources:
            requests:
              cpu: "1000m"
              memory: "2Gi"
            limits:
              cpu: "2000m"
              memory: "4Gi"
          
          volumeMounts:
            - name: odoo-config
              mountPath: /etc/odoo
              readOnly: true
            - name: odoo-filestore
              mountPath: /var/lib/odoo/filestore
            - name: odoo-sessions
              mountPath: /var/lib/odoo/sessions
            - name: odoo-logs
              mountPath: /var/log/odoo
          
          livenessProbe:
            httpGet:
              path: /web/health
              port: http
            initialDelaySeconds: 60
            periodSeconds: 30
            timeoutSeconds: 10
            failureThreshold: 3
          
          readinessProbe:
            httpGet:
              path: /web/login
              port: http
            initialDelaySeconds: 30
            periodSeconds: 10
            timeoutSeconds: 5
            failureThreshold: 3
          
          startupProbe:
            httpGet:
              path: /web/health
              port: http
            initialDelaySeconds: 10
            periodSeconds: 10
            timeoutSeconds: 5
            failureThreshold: 30
      
      volumes:
        - name: odoo-config
          configMap:
            name: odoo-config
            items:
              - key: odoo.conf
                path: odoo.conf
        - name: odoo-filestore
          persistentVolumeClaim:
            claimName: odoo-filestore-pvc
        - name: odoo-sessions
          emptyDir:
            medium: Memory
            sizeLimit: 100Mi
        - name: odoo-logs
          emptyDir:
            sizeLimit: 500Mi
      
      affinity:
        podAntiAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
            - weight: 100
              podAffinityTerm:
                labelSelector:
                  matchExpressions:
                    - key: app
                      operator: In
                      values:
                        - odoo
                    - key: component
                      operator: In
                      values:
                        - web
                topologyKey: kubernetes.io/hostname
      
      terminationGracePeriodSeconds: 60

---
# Odoo Cron Workers Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-cron
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: cron
    version: "19.0"
spec:
  replicas: 1
  strategy:
    type: Recreate
  selector:
    matchLabels:
      app: odoo
      component: cron
  template:
    metadata:
      labels:
        app: odoo
        component: cron
        version: "19.0"
    spec:
      serviceAccountName: odoo-service-account
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        runAsGroup: 1000
        fsGroup: 1000
      containers:
        - name: odoo-cron
          image: registry.digitalocean.com/smart-distribution/odoo:19.0.0
          imagePullPolicy: Always
          command:
            - odoo
            - --config=/etc/odoo/odoo.conf
            - --max-cron-threads=4
            - --workers=0
            - --no-http
          env:
            - name: DB_HOST
              value: "postgresql.smart-distribution-prod.svc.cluster.local"
            - name: DB_PORT
              value: "5432"
            - name: DB_USER
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_USER
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_PASSWORD
            - name: DB_NAME
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_NAME
            - name: ADMIN_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: admin-password
                  key: ADMIN_PASSWORD
            - name: LIMIT_TIME_CPU
              value: "3600"
            - name: LIMIT_TIME_REAL
              value: "7200"
            - name: LIMIT_TIME_REAL_CRON
              value: "14400"
          resources:
            requests:
              cpu: "500m"
              memory: "1Gi"
            limits:
              cpu: "2000m"
              memory: "4Gi"
          volumeMounts:
            - name: odoo-config
              mountPath: /etc/odoo
              readOnly: true
            - name: odoo-filestore
              mountPath: /var/lib/odoo/filestore
          volumes:
            - name: odoo-config
              configMap:
                name: odoo-config
            - name: odoo-filestore
              persistentVolumeClaim:
                claimName: odoo-filestore-pvc

---
# Odoo Long Polling Deployment (for live chat/notifications)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-longpolling
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: longpolling
    version: "19.0"
spec:
  replicas: 1
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: odoo
      component: longpolling
  template:
    metadata:
      labels:
        app: odoo
        component: longpolling
        version: "19.0"
    spec:
      serviceAccountName: odoo-service-account
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        runAsGroup: 1000
      containers:
        - name: odoo-gevent
          image: registry.digitalocean.com/smart-distribution/odoo:19.0.0
          imagePullPolicy: Always
          command:
            - odoo
            - --config=/etc/odoo/odoo.conf
            - --gevent
          ports:
            - name: longpolling
              containerPort: 8072
              protocol: TCP
          env:
            - name: DB_HOST
              value: "postgresql.smart-distribution-prod.svc.cluster.local"
            - name: DB_PORT
              value: "5432"
            - name: DB_USER
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_USER
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_PASSWORD
            - name: DB_NAME
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_NAME
            - name: WORKERS
              value: "0"
            - name: LIMIT_MEMORY_HARD
              value: "1073741824"
            - name: LIMIT_MEMORY_SOFT
              value: "858993459"
          resources:
            requests:
              cpu: "250m"
              memory: "512Mi"
            limits:
              cpu: "1000m"
              memory: "1Gi"
          volumeMounts:
            - name: odoo-config
              mountPath: /etc/odoo
              readOnly: true
          volumes:
            - name: odoo-config
              configMap:
                name: odoo-config

---
# Redis Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: redis
  namespace: smart-distribution-prod
  labels:
    app: redis
    component: cache
spec:
  replicas: 1
  selector:
    matchLabels:
      app: redis
      component: cache
  template:
    metadata:
      labels:
        app: redis
        component: cache
    spec:
      securityContext:
        runAsNonRoot: true
        runAsUser: 999
        runAsGroup: 999
      containers:
        - name: redis
          image: redis:7.2-alpine
          command:
            - redis-server
            - /usr/local/etc/redis/redis.conf
          ports:
            - name: redis
              containerPort: 6379
              protocol: TCP
          resources:
            requests:
              cpu: "100m"
              memory: "256Mi"
            limits:
              cpu: "500m"
              memory: "512Mi"
          volumeMounts:
            - name: redis-data
              mountPath: /data
            - name: redis-config
              mountPath: /usr/local/etc/redis
              readOnly: true
          livenessProbe:
            exec:
              command:
                - redis-cli
                - ping
            initialDelaySeconds: 30
            periodSeconds: 10
          readinessProbe:
            exec:
              command:
                - redis-cli
                - ping
            initialDelaySeconds: 5
            periodSeconds: 5
      volumes:
        - name: redis-data
          persistentVolumeClaim:
            claimName: redis-data-pvc
        - name: redis-config
          configMap:
            name: redis-config
            items:
              - key: redis.conf
                path: redis.conf

---
# Horizontal Pod Autoscaler for Odoo Web
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: odoo-web-hpa
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: web
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: odoo-web
  minReplicas: 3
  maxReplicas: 10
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
  behavior:
    scaleUp:
      stabilizationWindowSeconds: 60
      policies:
        - type: Percent
          value: 100
          periodSeconds: 15
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
        - type: Percent
          value: 10
          periodSeconds: 60
```

### 3.5 Services

Create file: `k8s/05-services.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - Kubernetes Services
# Document: CICD-002
# Purpose: Service definitions for internal and external communication
# =============================================================================

---
# Odoo Web Service (Internal ClusterIP)
apiVersion: v1
kind: Service
metadata:
  name: odoo-web
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: web
  annotations:
    description: "Odoo web application service"
spec:
  type: ClusterIP
  selector:
    app: odoo
    component: web
  ports:
    - name: http
      port: 8069
      targetPort: 8069
      protocol: TCP
    - name: longpolling
      port: 8072
      targetPort: 8072
      protocol: TCP
  sessionAffinity: ClientIP
  sessionAffinityConfig:
    clientIP:
      timeoutSeconds: 10800

---
# Odoo Long Polling Service
apiVersion: v1
kind: Service
metadata:
  name: odoo-longpolling
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: longpolling
spec:
  type: ClusterIP
  selector:
    app: odoo
    component: longpolling
  ports:
    - name: longpolling
      port: 8072
      targetPort: 8072
      protocol: TCP

---
# PostgreSQL Service
apiVersion: v1
kind: Service
metadata:
  name: postgresql
  namespace: smart-distribution-prod
  labels:
    app: postgresql
    component: database
  annotations:
    description: "PostgreSQL database service"
spec:
  type: ClusterIP
  selector:
    app: postgresql
    component: database
  ports:
    - name: postgresql
      port: 5432
      targetPort: 5432
      protocol: TCP

---
# PostgreSQL Headless Service (for StatefulSet)
apiVersion: v1
kind: Service
metadata:
  name: postgresql-headless
  namespace: smart-distribution-prod
  labels:
    app: postgresql
    component: database
spec:
  type: ClusterIP
  clusterIP: None
  selector:
    app: postgresql
    component: database
  ports:
    - name: postgresql
      port: 5432
      targetPort: 5432
      protocol: TCP

---
# Redis Service
apiVersion: v1
kind: Service
metadata:
  name: redis
  namespace: smart-distribution-prod
  labels:
    app: redis
    component: cache
  annotations:
    description: "Redis session store service"
spec:
  type: ClusterIP
  selector:
    app: redis
    component: cache
  ports:
    - name: redis
      port: 6379
      targetPort: 6379
      protocol: TCP

---
# Redis Headless Service
apiVersion: v1
kind: Service
metadata:
  name: redis-headless
  namespace: smart-distribution-prod
  labels:
    app: redis
    component: cache
spec:
  type: ClusterIP
  clusterIP: None
  selector:
    app: redis
    component: cache
  ports:
    - name: redis
      port: 6379
      targetPort: 6379
      protocol: TCP

---
# Service Account for Odoo
apiVersion: v1
kind: ServiceAccount
metadata:
  name: odoo-service-account
  namespace: smart-distribution-prod
  labels:
    app: odoo
automountServiceAccountToken: false
```


### 3.6 PersistentVolumeClaims

Create file: `k8s/06-pvc.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - Kubernetes PersistentVolumeClaims
# Document: CICD-002
# Purpose: Storage configuration for persistent data
# =============================================================================

---
# Odoo Filestore PVC
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: odoo-filestore-pvc
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: storage
  annotations:
    description: "Persistent storage for Odoo filestore"
spec:
  accessModes:
    - ReadWriteMany
  storageClassName: do-block-storage-xfs
  resources:
    requests:
      storage: 100Gi

---
# PostgreSQL Data PVC
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgresql-data-pvc
  namespace: smart-distribution-prod
  labels:
    app: postgresql
    component: storage
  annotations:
    description: "Persistent storage for PostgreSQL data"
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: do-block-storage-xfs
  resources:
    requests:
      storage: 200Gi

---
# Redis Data PVC
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: redis-data-pvc
  namespace: smart-distribution-prod
  labels:
    app: redis
    component: storage
  annotations:
    description: "Persistent storage for Redis data"
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: do-block-storage
  resources:
    requests:
      storage: 10Gi

---
# Backup Storage PVC
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: backup-storage-pvc
  namespace: smart-distribution-prod
  labels:
    app: backup
    component: storage
  annotations:
    description: "Storage for database and file backups"
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: do-block-storage
  resources:
    requests:
      storage: 500Gi

---
# Staging PVCs
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: odoo-filestore-pvc
  namespace: smart-distribution-staging
  labels:
    app: odoo
    component: storage
spec:
  accessModes:
    - ReadWriteMany
  storageClassName: do-block-storage-xfs
  resources:
    requests:
      storage: 50Gi

---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgresql-data-pvc
  namespace: smart-distribution-staging
  labels:
    app: postgresql
    component: storage
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: do-block-storage-xfs
  resources:
    requests:
      storage: 100Gi
```

### 3.7 PostgreSQL StatefulSet

Create file: `k8s/07-postgresql.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - PostgreSQL StatefulSet
# Document: CICD-002
# Purpose: PostgreSQL database with persistent storage
# =============================================================================

---
# PostgreSQL StatefulSet
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: postgresql
  namespace: smart-distribution-prod
  labels:
    app: postgresql
    component: database
    version: "15"
spec:
  serviceName: postgresql-headless
  replicas: 1
  selector:
    matchLabels:
      app: postgresql
      component: database
  template:
    metadata:
      labels:
        app: postgresql
        component: database
        version: "15"
    spec:
      serviceAccountName: odoo-service-account
      securityContext:
        runAsNonRoot: true
        runAsUser: 999
        runAsGroup: 999
        fsGroup: 999
      containers:
        - name: postgresql
          image: postgres:15.8-alpine
          ports:
            - name: postgresql
              containerPort: 5432
              protocol: TCP
          env:
            - name: POSTGRES_DB
              value: "postgres"
            - name: POSTGRES_USER
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: DB_USER
            - name: POSTGRES_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: POSTGRES_PASSWORD
            - name: PGDATA
              value: "/var/lib/postgresql/data/pgdata"
            - name: POSTGRES_INITDB_ARGS
              value: "--encoding=UTF-8 --lc-collate=C --lc-ctype=C"
          resources:
            requests:
              cpu: "1000m"
              memory: "2Gi"
            limits:
              cpu: "4000m"
              memory: "8Gi"
          volumeMounts:
            - name: postgresql-data
              mountPath: /var/lib/postgresql/data
            - name: postgresql-config
              mountPath: /etc/postgresql/postgresql.conf
              subPath: postgresql.conf
            - name: postgresql-init
              mountPath: /docker-entrypoint-initdb.d
          livenessProbe:
            exec:
              command:
                - pg_isready
                - -U
                - odoo
                - -d
                - postgres
            initialDelaySeconds: 30
            periodSeconds: 10
            timeoutSeconds: 5
            failureThreshold: 6
          readinessProbe:
            exec:
              command:
                - pg_isready
                - -U
                - odoo
                - -d
                - postgres
            initialDelaySeconds: 5
            periodSeconds: 5
            timeoutSeconds: 3
            failureThreshold: 3
          lifecycle:
            preStop:
              exec:
                command:
                  - /bin/sh
                  - -c
                  - "pg_ctl stop -D /var/lib/postgresql/data/pgdata -m fast"
      volumes:
        - name: postgresql-config
          configMap:
            name: postgresql-config
        - name: postgresql-init
          configMap:
            name: postgresql-init-scripts
  volumeClaimTemplates:
    - metadata:
        name: postgresql-data
      spec:
        accessModes:
          - ReadWriteOnce
        storageClassName: do-block-storage-xfs
        resources:
          requests:
            storage: 200Gi

---
# PostgreSQL Configuration ConfigMap
apiVersion: v1
kind: ConfigMap
metadata:
  name: postgresql-config
  namespace: smart-distribution-prod
  labels:
    app: postgresql
    component: configuration
data:
  postgresql.conf: |
    # Connection Settings
    listen_addresses = '*'
    port = 5432
    max_connections = 200
    superuser_reserved_connections = 3
    
    # Memory Settings
    shared_buffers = 1GB
    effective_cache_size = 3GB
    maintenance_work_mem = 256MB
    work_mem = 10MB
    
    # WAL Settings
    wal_buffers = 16MB
    checkpoint_completion_target = 0.9
    max_wal_size = 2GB
    min_wal_size = 512MB
    checkpoint_timeout = 10min
    
    # Query Planning
    random_page_cost = 1.1
    effective_io_concurrency = 200
    default_statistics_target = 100
    
    # Logging
    logging_collector = on
    log_directory = 'log'
    log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
    log_rotation_age = 1d
    log_rotation_size = 100MB
    log_min_duration_statement = 1000
    log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '
    log_checkpoints = on
    log_connections = on
    log_disconnections = on
    log_lock_waits = on
    
    # Autovacuum
    autovacuum = on
    autovacuum_max_workers = 3
    autovacuum_naptime = 1min
    
    # Locale
    lc_messages = 'C'
    lc_monetary = 'C'
    lc_numeric = 'C'
    lc_time = 'C'
    default_text_search_config = 'pg_catalog.english'
    
    # Performance
    max_worker_processes = 8
    max_parallel_workers_per_gather = 4
    max_parallel_workers = 8
    max_parallel_maintenance_workers = 4

---
# PostgreSQL Initialization Scripts ConfigMap
apiVersion: v1
kind: ConfigMap
metadata:
  name: postgresql-init-scripts
  namespace: smart-distribution-prod
  labels:
    app: postgresql
    component: init
data:
  01-create-database.sh: |
    #!/bin/bash
    set -e
    
    echo "Creating Smart Distribution ERP database..."
    
    psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "postgres" <<-EOSQL
        CREATE DATABASE smart_distribution_prod WITH 
            ENCODING = 'UTF8' 
            LC_COLLATE = 'C' 
            LC_CTYPE = 'C' 
            TEMPLATE = template0;
        GRANT ALL PRIVILEGES ON DATABASE smart_distribution_prod TO $POSTGRES_USER;
    EOSQL
    
    echo "Database created successfully."
  
  02-enable-extensions.sql: |
    -- Enable required PostgreSQL extensions
    \c smart_distribution_prod;
    
    CREATE EXTENSION IF NOT EXISTS pg_trgm;
    CREATE EXTENSION IF NOT EXISTS btree_gist;
    CREATE EXTENSION IF NOT EXISTS unaccent;
    
    -- Create Odoo unaccent function if not exists
    CREATE OR REPLACE FUNCTION unaccent(text)
    RETURNS text
    LANGUAGE plpgsql
    AS $$
    BEGIN
        RETURN translate(
            $1,
            'àáâãäåæçèéêëìíîïðñòóôõöøùúûüýÿÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝ',
            'aaaaaaaceeeeiiiidnoooooouuuuyyAAAAAAACEEEEIIIIDNOOOOOOUUUUY'
        );
    END;
    $$;
```

### 3.8 Ingress Configuration

Create file: `k8s/08-ingress.yaml`

```yaml
# =============================================================================
# Smart Distribution ERP - Kubernetes Ingress Configuration
# Document: CICD-002
# Purpose: External access configuration with SSL/TLS
# =============================================================================

---
# Nginx Ingress for Production
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: odoo-ingress
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: ingress
  annotations:
    # Ingress Controller
    kubernetes.io/ingress.class: "nginx"
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
    nginx.ingress.kubernetes.io/force-ssl-redirect: "true"
    
    # Timeout settings for long-running Odoo requests
    nginx.ingress.kubernetes.io/proxy-connect-timeout: "600"
    nginx.ingress.kubernetes.io/proxy-send-timeout: "600"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "600"
    
    # Body size for file uploads
    nginx.ingress.kubernetes.io/proxy-body-size: "100m"
    
    # Buffer settings
    nginx.ingress.kubernetes.io/proxy-buffering: "on"
    nginx.ingress.kubernetes.io/proxy-buffer-size: "8k"
    nginx.ingress.kubernetes.io/proxy-buffers: "4 8k"
    
    # Rate limiting
    nginx.ingress.kubernetes.io/limit-rps: "100"
    nginx.ingress.kubernetes.io/limit-connections: "50"
    
    # CORS settings
    nginx.ingress.kubernetes.io/enable-cors: "true"
    nginx.ingress.kubernetes.io/cors-allow-origin: "https://erp.smartdistributionbd.com"
    nginx.ingress.kubernetes.io/cors-allow-methods: "GET, PUT, POST, DELETE, PATCH, OPTIONS"
    nginx.ingress.kubernetes.io/cors-allow-headers: "DNT,Keep-Alive,User-Agent,X-Requested-With,If-Modified-Since,Cache-Control,Content-Type,Range,Authorization,X-Debug-Mode"
    nginx.ingress.kubernetes.io/cors-allow-credentials: "true"
    
    # Compression
    nginx.ingress.kubernetes.io/server-snippet: |
      gzip on;
      gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;
    
    # Certificate management (cert-manager)
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
    
    # Session affinity for WebSocket support
    nginx.ingress.kubernetes.io/affinity: "cookie"
    nginx.ingress.kubernetes.io/session-cookie-name: "route"
    nginx.ingress.kubernetes.io/session-cookie-expires: "172800"
    nginx.ingress.kubernetes.io/session-cookie-max-age: "172800"
    
    # Logging
    nginx.ingress.kubernetes.io/log-format-escape-json: "true"
    
    # Security headers
    nginx.ingress.kubernetes.io/configuration-snippet: |
      add_header X-Frame-Options "SAMEORIGIN" always;
      add_header X-Content-Type-Options "nosniff" always;
      add_header X-XSS-Protection "1; mode=block" always;
      add_header Referrer-Policy "strict-origin-when-cross-origin" always;
      add_header Permissions-Policy "geolocation=(), microphone=(), camera=()" always;
spec:
  tls:
    - hosts:
        - erp.smartdistributionbd.com
        - www.erp.smartdistributionbd.com
      secretName: erp-tls-secret
  rules:
    - host: erp.smartdistributionbd.com
      http:
        paths:
          # Long polling paths
          - path: /longpolling
            pathType: Prefix
            backend:
              service:
                name: odoo-longpolling
                port:
                  number: 8072
          - path: /websocket
            pathType: Prefix
            backend:
              service:
                name: odoo-longpolling
                port:
                  number: 8072
          # Health check endpoint (no session affinity)
          - path: /web/health
            pathType: Exact
            backend:
              service:
                name: odoo-web
                port:
                  number: 8069
          # Main application
          - path: /
            pathType: Prefix
            backend:
              service:
                name: odoo-web
                port:
                  number: 8069
    - host: www.erp.smartdistributionbd.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: odoo-web
                port:
                  number: 8069

---
# Staging Ingress
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: odoo-ingress
  namespace: smart-distribution-staging
  labels:
    app: odoo
    component: ingress
  annotations:
    kubernetes.io/ingress.class: "nginx"
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
    nginx.ingress.kubernetes.io/proxy-connect-timeout: "600"
    nginx.ingress.kubernetes.io/proxy-send-timeout: "600"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "600"
    nginx.ingress.kubernetes.io/proxy-body-size: "100m"
    nginx.ingress.kubernetes.io/limit-rps: "200"
    cert-manager.io/cluster-issuer: "letsencrypt-staging"
spec:
  tls:
    - hosts:
        - staging.erp.smartdistributionbd.com
      secretName: staging-erp-tls-secret
  rules:
    - host: staging.erp.smartdistributionbd.com
      http:
        paths:
          - path: /longpolling
            pathType: Prefix
            backend:
              service:
                name: odoo-longpolling
                port:
                  number: 8072
          - path: /
            pathType: Prefix
            backend:
              service:
                name: odoo-web
                port:
                  number: 8069
```

---

## 4. Deployment Strategies

### 4.1 Rolling Updates Configuration

The default Kubernetes RollingUpdate strategy is configured for zero-downtime deployments:

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxSurge: 1          # Add 1 new pod at a time
    maxUnavailable: 0    # Never remove old pods before new ones are ready
```

### 4.2 Blue-Green Deployment

Create file: `k8s/strategies/blue-green.yaml`

```yaml
# =============================================================================
# Blue-Green Deployment Strategy for Smart Distribution ERP
# Document: CICD-002
# Purpose: Zero-downtime deployment with instant rollback capability
# =============================================================================

---
# Blue Deployment (Current Active)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web-blue
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: web
    version: blue
    traffic: active
spec:
  replicas: 3
  selector:
    matchLabels:
      app: odoo
      component: web
      version: blue
  template:
    metadata:
      labels:
        app: odoo
        component: web
        version: blue
    spec:
      containers:
        - name: odoo
          image: registry.digitalocean.com/smart-distribution/odoo:19.0.0-blue
          # ... standard configuration

---
# Green Deployment (New Version - Inactive)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web-green
  namespace: smart-distribution-prod
  labels:
    app: odoo
    component: web
    version: green
    traffic: inactive
spec:
  replicas: 0  # Start with 0 replicas
  selector:
    matchLabels:
      app: odoo
      component: web
      version: green
  template:
    metadata:
      labels:
        app: odoo
        component: web
        version: green
    spec:
      containers:
        - name: odoo
          image: registry.digitalocean.com/smart-distribution/odoo:19.0.0-green
          # ... standard configuration

---
# Active Service - Points to current traffic label
apiVersion: v1
kind: Service
metadata:
  name: odoo-web-active
  namespace: smart-distribution-prod
spec:
  selector:
    app: odoo
    component: web
    traffic: active
  ports:
    - port: 8069
      targetPort: 8069
```

### 4.3 Blue-Green Switch Script

Create file: `scripts/blue-green-switch.sh`

```bash
#!/bin/bash
# =============================================================================
# Blue-Green Deployment Switch Script
# Document: CICD-002
# Purpose: Switch traffic between blue and green deployments
# Usage: ./blue-green-switch.sh [blue|green]
# =============================================================================

set -e

# Configuration
NAMESPACE="smart-distribution-prod"
ACTIVE_VERSION="$1"

if [ -z "$ACTIVE_VERSION" ]; then
    echo "Usage: $0 [blue|green]"
    exit 1
fi

echo "Switching traffic to $ACTIVE_VERSION deployment..."

# Scale up new version
if [ "$ACTIVE_VERSION" == "green" ]; then
    kubectl scale deployment odoo-web-green --replicas=3 -n $NAMESPACE
    kubectl wait --for=condition=available deployment/odoo-web-green -n $NAMESPACE --timeout=300s
    
    # Update labels
    kubectl label deployment odoo-web-green traffic=active -n $NAMESPACE --overwrite
    kubectl label deployment odoo-web-blue traffic=inactive -n $NAMESPACE --overwrite
    
    # Scale down old version
    kubectl scale deployment odoo-web-blue --replicas=0 -n $NAMESPACE
else
    kubectl scale deployment odoo-web-blue --replicas=3 -n $NAMESPACE
    kubectl wait --for=condition=available deployment/odoo-web-blue -n $NAMESPACE --timeout=300s
    
    kubectl label deployment odoo-web-blue traffic=active -n $NAMESPACE --overwrite
    kubectl label deployment odoo-web-green traffic=inactive -n $NAMESPACE --overwrite
    
    kubectl scale deployment odoo-web-green --replicas=0 -n $NAMESPACE
fi

echo "Traffic switched to $ACTIVE_VERSION successfully!"
```

### 4.4 Canary Deployment

Create file: `k8s/strategies/canary.yaml`

```yaml
# =============================================================================
# Canary Deployment Strategy for Smart Distribution ERP
# Document: CICD-002
# Purpose: Gradual rollout with traffic splitting
# =============================================================================

---
# Stable Deployment (90% traffic)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web-stable
  namespace: smart-distribution-prod
spec:
  replicas: 3
  selector:
    matchLabels:
      app: odoo
      component: web
      track: stable
  template:
    metadata:
      labels:
        app: odoo
        component: web
        track: stable
    spec:
      containers:
        - name: odoo
          image: registry.digitalocean.com/smart-distribution/odoo:19.0.0-stable

---
# Canary Deployment (10% traffic)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web-canary
  namespace: smart-distribution-prod
spec:
  replicas: 1
  selector:
    matchLabels:
      app: odoo
      component: web
      track: canary
  template:
    metadata:
      labels:
        app: odoo
        component: web
        track: canary
    spec:
      containers:
        - name: odoo
          image: registry.digitalocean.com/smart-distribution/odoo:19.0.0-canary

---
# Canary Ingress with traffic splitting (requires nginx-canary or Istio)
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: odoo-canary-ingress
  namespace: smart-distribution-prod
  annotations:
    kubernetes.io/ingress.class: "nginx"
    nginx.ingress.kubernetes.io/canary: "true"
    nginx.ingress.kubernetes.io/canary-weight: "10"
    nginx.ingress.kubernetes.io/canary-by-header: "canary"
    nginx.ingress.kubernetes.io/canary-by-header-value: "true"
spec:
  rules:
    - host: erp.smartdistributionbd.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: odoo-web-canary
                port:
                  number: 8069
```

### 4.5 Rollback Procedures

```bash
# =============================================================================
# Rollback Procedures for Smart Distribution ERP
# Document: CICD-002
# =============================================================================

# Option 1: Kubernetes Rollback (for rolling updates)
# Rollback to previous revision
kubectl rollout undo deployment/odoo-web -n smart-distribution-prod

# Rollback to specific revision
kubectl rollout history deployment/odoo-web -n smart-distribution-prod
kubectl rollout undo deployment/odoo-web -n smart-distribution-prod --to-revision=3

# Option 2: Blue-Green Switch (instant rollback)
# Switch back to previous version
./scripts/blue-green-switch.sh blue

# Option 3: Scale down canary
kubectl scale deployment odoo-web-canary --replicas=0 -n smart-distribution-prod

# Option 4: Image rollback
kubectl set image deployment/odoo-web \
    odoo=registry.digitalocean.com/smart-distribution/odoo:19.0.0-previous \
    -n smart-distribution-prod
```


---

## 5. Scaling Configuration

### 5.1 Horizontal Pod Autoscaler (HPA) Configuration

The HPA automatically scales the number of Odoo web pods based on CPU and memory utilization:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: odoo-web-hpa
  namespace: smart-distribution-prod
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: odoo-web
  minReplicas: 3
  maxReplicas: 10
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
  behavior:
    scaleUp:
      stabilizationWindowSeconds: 60
      policies:
        - type: Percent
          value: 100
          periodSeconds: 15
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
        - type: Percent
          value: 10
          periodSeconds: 60
```

### 5.2 Custom Metrics Scaling (Advanced)

Create file: `k8s/scaling/custom-metrics-hpa.yaml`

```yaml
# =============================================================================
# Custom Metrics HPA for Smart Distribution ERP
# Document: CICD-002
# Purpose: Scale based on custom application metrics
# =============================================================================

---
# HPA with Custom Metrics (requires Prometheus Adapter)
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: odoo-web-custom-hpa
  namespace: smart-distribution-prod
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
    # Custom metric: Active sessions per pod
    - type: Pods
      pods:
        metric:
          name: odoo_active_sessions
        target:
          type: AverageValue
          averageValue: "50"
    # Custom metric: Request latency
    - type: Object
      object:
        metric:
          name: odoo_request_latency_p99
        describedObject:
          apiVersion: networking.k8s.io/v1
          kind: Ingress
          name: odoo-ingress
        target:
          type: Value
          value: "500m"

---
# Prometheus Rule for Odoo Metrics
apiVersion: monitoring.coreos.com/v1
kind: PrometheusRule
metadata:
  name: odoo-metrics
  namespace: smart-distribution-prod
spec:
  groups:
    - name: odoo-autoscaling
      rules:
        - record: odoo:active_sessions
          expr: |
            sum by (pod) (
              odoo_session_count{
                namespace="smart-distribution-prod"
              }
            )
        - record: odoo:request_latency_p99
          expr: |
            histogram_quantile(0.99,
              sum by (le) (
                rate(odoo_request_duration_seconds_bucket[5m])
              )
            )
```

### 5.3 Vertical Pod Autoscaler (VPA)

Create file: `k8s/scaling/vpa.yaml`

```yaml
# =============================================================================
# Vertical Pod Autoscaler for Smart Distribution ERP
# Document: CICD-002
# Purpose: Automatic resource request/limits adjustment
# =============================================================================

---
# VPA for Odoo Web
apiVersion: autoscaling.k8s.io/v1
kind: VerticalPodAutoscaler
metadata:
  name: odoo-web-vpa
  namespace: smart-distribution-prod
spec:
  targetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: odoo-web
  updatePolicy:
    updateMode: "Off"  # Change to "Auto" for automatic updates
  resourcePolicy:
    containerPolicies:
      - containerName: odoo
        minAllowed:
          cpu: 500m
          memory: 1Gi
        maxAllowed:
          cpu: 4000m
          memory: 8Gi
        controlledResources:
          - cpu
          - memory
        controlledValues: RequestsAndLimits

---
# VPA for PostgreSQL
apiVersion: autoscaling.k8s.io/v1
kind: VerticalPodAutoscaler
metadata:
  name: postgresql-vpa
  namespace: smart-distribution-prod
spec:
  targetRef:
    apiVersion: apps/v1
    kind: StatefulSet
    name: postgresql
  updatePolicy:
    updateMode: "Off"
  resourcePolicy:
    containerPolicies:
      - containerName: postgresql
        minAllowed:
          cpu: 1000m
          memory: 2Gi
        maxAllowed:
          cpu: 8000m
          memory: 16Gi
        controlledResources:
          - cpu
          - memory
```

### 5.4 Cluster Autoscaler

For DigitalOcean Kubernetes:

```yaml
# =============================================================================
# Cluster Autoscaler Configuration for DigitalOcean
# Document: CICD-002
# Purpose: Automatically adjust cluster node count
# =============================================================================

# Node Pool with Autoscaling enabled (via DOKS API or UI)
# Recommended configuration for Smart Distribution ERP:

apiVersion: doks.digitalocean.com/v1
kind: NodePoolConfig
metadata:
  name: sd-erp-worker-pool
spec:
  name: sd-erp-workers
  size: s-4vcpu-8gb  # 4 vCPU, 8 GB RAM per node
  auto_scale: true
  min_nodes: 3
  max_nodes: 10
  tags:
    - smart-distribution-erp
    - production
  labels:
    workload-type: odoo
  taints: []
```

### 5.5 Resource Guidelines

| Component | Min Replicas | Max Replicas | CPU Request | Memory Request | CPU Limit | Memory Limit |
|-----------|-------------|--------------|-------------|----------------|-----------|--------------|
| **Odoo Web** | 3 | 10 | 1000m | 2Gi | 2000m | 4Gi |
| **Odoo Cron** | 1 | 1 | 500m | 1Gi | 2000m | 4Gi |
| **Odoo Longpolling** | 1 | 2 | 250m | 512Mi | 1000m | 1Gi |
| **PostgreSQL** | 1 | 1 | 1000m | 2Gi | 4000m | 8Gi |
| **Redis** | 1 | 1 | 100m | 256Mi | 500m | 512Mi |

---

## 6. Storage Configuration

### 6.1 Storage Class Configuration

Create file: `k8s/storage/storage-classes.yaml`

```yaml
# =============================================================================
# Storage Class Configuration for Smart Distribution ERP
# Document: CICD-002
# Purpose: Define storage classes for different workload types
# =============================================================================

---
# Standard Block Storage (SSD) - For general workloads
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: do-block-storage
  annotations:
    storageclass.kubernetes.io/is-default-class: "true"
provisioner: dobs.csi.digitalocean.com
parameters:
  fsType: ext4
reclaimPolicy: Retain
allowVolumeExpansion: true
mountOptions:
  - debug
volumeBindingMode: WaitForFirstConsumer

---
# XFS Block Storage - For database workloads (better for large files)
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: do-block-storage-xfs
provisioner: dobs.csi.digitalocean.com
parameters:
  fsType: xfs
reclaimPolicy: Retain
allowVolumeExpansion: true
mountOptions:
  - noatime
  - nodiratime
volumeBindingMode: WaitForFirstConsumer

---
# High-Performance Storage - For critical workloads
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: do-block-storage-fast
provisioner: dobs.csi.digitalocean.com
parameters:
  fsType: xfs
reclaimPolicy: Retain
allowVolumeExpansion: true
volumeBindingMode: WaitForFirstConsumer
```

### 6.2 Filestore Synchronization

Create file: `k8s/storage/filestore-sync.yaml`

```yaml
# =============================================================================
# Filestore Synchronization for Multi-Pod Access
# Document: CICD-002
# Purpose: Synchronize Odoo filestore across pods
# =============================================================================

---
# Rsync Sidecar Container for Filestore Sync
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web-with-sync
  namespace: smart-distribution-prod
spec:
  template:
    spec:
      containers:
        - name: odoo
          # ... standard Odoo container
        - name: filestore-sync
          image: instrumentisto/rsync-ssh:latest
          command:
            - /bin/sh
            - -c
            - |
              while true; do
                rsync -avz --delete /var/lib/odoo/filestore/ filestore-backup:/backup/filestore/
                sleep 60
              done
          volumeMounts:
            - name: odoo-filestore
              mountPath: /var/lib/odoo/filestore
          resources:
            requests:
              cpu: 50m
              memory: 64Mi
            limits:
              cpu: 200m
              memory: 256Mi

---
# NFS Provisioner for Shared Filestore (Alternative)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nfs-provisioner
  namespace: smart-distribution-prod
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nfs-provisioner
  template:
    metadata:
      labels:
        app: nfs-provisioner
    spec:
      containers:
        - name: nfs-provisioner
          image: quay.io/kubernetes_incubator/nfs-provisioner:latest
          ports:
            - name: nfs
              containerPort: 2049
            - name: mountd
              containerPort: 20048
            - name: rpcbind
              containerPort: 111
          securityContext:
            capabilities:
              add:
                - DAC_READ_SEARCH
                - SYS_RESOURCE
          volumeMounts:
            - name: export-volume
              mountPath: /export
      volumes:
        - name: export-volume
          persistentVolumeClaim:
            claimName: nfs-export-pvc

---
# NFS Storage Class
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: nfs
provisioner: example.com/nfs
parameters:
  archiveOnDelete: "false"
reclaimPolicy: Delete
volumeBindingMode: Immediate
```

### 6.3 Backup Volume Setup

```yaml
# =============================================================================
# Backup Volume Configuration
# Document: CICD-002
# Purpose: Persistent storage for database and file backups
# =============================================================================

---
# Backup CronJob
apiVersion: batch/v1
kind: CronJob
metadata:
  name: odoo-backup
  namespace: smart-distribution-prod
spec:
  schedule: "0 2 * * *"  # Daily at 2 AM
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          containers:
            - name: backup
              image: postgres:15-alpine
              command:
                - /bin/sh
                - -c
                - |
                  BACKUP_DATE=$(date +%Y%m%d_%H%M%S)
                  BACKUP_DIR=/backups/$BACKUP_DATE
                  mkdir -p $BACKUP_DIR
                  
                  # Database backup
                  echo "Creating database backup..."
                  pg_dump -h postgresql -U odoo -d smart_distribution_prod -F c -f $BACKUP_DIR/database.dump
                  
                  # Filestore backup
                  echo "Creating filestore backup..."
                  tar -czf $BACKUP_DIR/filestore.tar.gz -C /var/lib/odoo filestore
                  
                  # Upload to S3
                  echo "Uploading to S3..."
                  aws s3 sync $BACKUP_DIR s3://smart-distribution-backups/erp/$BACKUP_DATE/
                  
                  # Cleanup old local backups (keep last 7 days)
                  find /backups -type d -mtime +7 -exec rm -rf {} + || true
                  
                  echo "Backup completed: $BACKUP_DATE"
              env:
                - name: PGHOST
                  value: "postgresql"
                - name: PGUSER
                  value: "odoo"
                - name: PGPASSWORD
                  valueFrom:
                    secretKeyRef:
                      name: database-credentials
                      key: POSTGRES_PASSWORD
                - name: AWS_ACCESS_KEY_ID
                  valueFrom:
                    secretKeyRef:
                      name: api-keys
                      key: AWS_ACCESS_KEY_ID
                - name: AWS_SECRET_ACCESS_KEY
                  valueFrom:
                    secretKeyRef:
                      name: api-keys
                      key: AWS_SECRET_ACCESS_KEY
              volumeMounts:
                - name: backup-storage
                  mountPath: /backups
                - name: odoo-filestore
                  mountPath: /var/lib/odoo/filestore
                  readOnly: true
              resources:
                requests:
                  cpu: 500m
                  memory: 1Gi
                limits:
                  cpu: 2000m
                  memory: 4Gi
          volumes:
            - name: backup-storage
              persistentVolumeClaim:
                claimName: backup-storage-pvc
            - name: odoo-filestore
              persistentVolumeClaim:
                claimName: odoo-filestore-pvc
          restartPolicy: OnFailure
```

---

## 7. Deployment Scripts

### 7.1 Build and Push Script

Create file: `scripts/build-and-push.sh`

```bash
#!/bin/bash
# =============================================================================
# Build and Push Docker Image Script
# Document: CICD-002
# Purpose: Build and push Odoo Docker image to registry
# Usage: ./build-and-push.sh [version] [environment]
# =============================================================================

set -e

# Configuration
VERSION="${1:-latest}"
ENVIRONMENT="${2:-dev}"
REGISTRY="registry.digitalocean.com/smart-distribution"
IMAGE_NAME="odoo"
FULL_IMAGE_NAME="$REGISTRY/$IMAGE_NAME:$VERSION"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Validate inputs
if [ -z "$VERSION" ]; then
    log_error "Version is required"
    exit 1
fi

log_info "Building Odoo Docker image..."
log_info "Version: $VERSION"
log_info "Environment: $ENVIRONMENT"
log_info "Registry: $REGISTRY"

# Check if we're in the right directory
if [ ! -f "docker/Dockerfile" ]; then
    log_error "Dockerfile not found. Please run from project root."
    exit 1
fi

# Login to registry
log_info "Logging into container registry..."
if ! doctl registry login; then
    log_error "Failed to login to registry"
    exit 1
fi

# Build Docker image
log_info "Building Docker image..."
docker build \
    --file docker/Dockerfile \
    --tag "$FULL_IMAGE_NAME" \
    --tag "$REGISTRY/$IMAGE_NAME:latest" \
    --build-arg ODOO_VERSION="19.0" \
    --build-arg BUILD_DATE="$(date -u +'%Y-%m-%dT%H:%M:%SZ')" \
    --build-arg VCS_REF="$(git rev-parse --short HEAD)" \
    --build-arg ENVIRONMENT="$ENVIRONMENT" \
    .

if [ $? -ne 0 ]; then
    log_error "Docker build failed"
    exit 1
fi

log_info "Docker image built successfully"

# Push Docker image
log_info "Pushing Docker image to registry..."
docker push "$FULL_IMAGE_NAME"
docker push "$REGISTRY/$IMAGE_NAME:latest"

if [ $? -ne 0 ]; then
    log_error "Docker push failed"
    exit 1
fi

log_info "Docker image pushed successfully: $FULL_IMAGE_NAME"

# Security scan with Trivy (optional)
if command -v trivy &> /dev/null; then
    log_info "Running security scan..."
    trivy image --severity HIGH,CRITICAL "$FULL_IMAGE_NAME"
fi

# Cleanup old local images
log_info "Cleaning up old images..."
docker image prune -f --filter "until=168h" || true

log_info "Build and push completed successfully!"
```

### 7.2 Deploy Staging Script

Create file: `scripts/deploy-staging.sh`

```bash
#!/bin/bash
# =============================================================================
# Deploy to Staging Script
# Document: CICD-002
# Purpose: Deploy Smart Distribution ERP to staging environment
# Usage: ./deploy-staging.sh [version]
# =============================================================================

set -e

# Configuration
VERSION="${1:-latest}"
NAMESPACE="smart-distribution-staging"
KUBECONFIG="${KUBECONFIG:-$HOME/.kube/config-staging}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }
log_step() { echo -e "${BLUE}[STEP]${NC} $1"; }

log_info "Deploying Smart Distribution ERP to Staging"
log_info "Version: $VERSION"
log_info "Namespace: $NAMESPACE"

# Verify kubectl context
CURRENT_CONTEXT=$(kubectl config current-context)
log_info "Current context: $CURRENT_CONTEXT"

if [[ ! "$CURRENT_CONTEXT" =~ .*staging.* ]]; then
    log_warn "Current context does not appear to be staging!"
    read -p "Continue anyway? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Pre-deployment checks
log_step "Running pre-deployment checks..."

# Check if namespace exists
if ! kubectl get namespace "$NAMESPACE" &> /dev/null; then
    log_info "Creating namespace $NAMESPACE..."
    kubectl apply -f k8s/01-namespace.yaml
fi

# Update image tag in deployment
log_step "Updating deployment image..."
kubectl set image deployment/odoo-web \
    odoo="registry.digitalocean.com/smart-distribution/odoo:$VERSION" \
    -n "$NAMESPACE"

# Apply Kubernetes manifests
log_step "Applying Kubernetes manifests..."
kubectl apply -k k8s/overlays/staging/ 2>/dev/null || {
    # Fallback to individual files if kustomize not used
    kubectl apply -f k8s/01-namespace.yaml
    kubectl apply -f k8s/02-configmaps.yaml
    kubectl apply -f k8s/03-secrets.yaml
    kubectl apply -f k8s/04-deployments.yaml
    kubectl apply -f k8s/05-services.yaml
    kubectl apply -f k8s/06-pvc.yaml
    kubectl apply -f k8s/07-postgresql.yaml
    kubectl apply -f k8s/08-ingress.yaml
}

# Wait for deployment to complete
log_step "Waiting for deployment to complete..."
kubectl rollout status deployment/odoo-web -n "$NAMESPACE" --timeout=300s
kubectl rollout status deployment/odoo-cron -n "$NAMESPACE" --timeout=300s

# Run database migrations
log_step "Running database migrations..."
kubectl exec -it deployment/odoo-web -n "$NAMESPACE" -- \
    odoo --config=/etc/odoo/odoo.conf --update=all --stop-after-init || {
    log_warn "Migration command completed with warnings"
}

# Verify deployment
log_step "Verifying deployment..."
./scripts/verify-deployment.sh staging

log_info "Staging deployment completed successfully!"
log_info "Application URL: https://staging.erp.smartdistributionbd.com"
```


### 7.3 Deploy Production Script

Create file: `scripts/deploy-production.sh`

```bash
#!/bin/bash
# =============================================================================
# Deploy to Production Script
# Document: CICD-002
# Purpose: Deploy Smart Distribution ERP to production environment
# Usage: ./deploy-production.sh [version]
# =============================================================================

set -e

# Configuration
VERSION="${1:-latest}"
NAMESPACE="smart-distribution-prod"
KUBECONFIG="${KUBECONFIG:-$HOME/.kube/config-production}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }
log_step() { echo -e "${BLUE}[STEP]${NC} $1"; }

# Production deployment confirmation
echo "=========================================="
echo "PRODUCTION DEPLOYMENT"
echo "=========================================="
echo ""
echo "Version: $VERSION"
echo "Namespace: $NAMESPACE"
echo "Time: $(date)"
echo ""
echo "WARNING: This will deploy to PRODUCTION!"
echo ""
read -p "Are you sure you want to continue? (yes/no): " CONFIRMATION

if [ "$CONFIRMATION" != "yes" ]; then
    log_error "Deployment cancelled by user"
    exit 1
fi

# Double confirmation
read -p "Please type the version again to confirm [$VERSION]: " VERSION_CONFIRM
if [ "$VERSION_CONFIRM" != "$VERSION" ]; then
    log_error "Version mismatch. Deployment cancelled."
    exit 1
fi

log_info "Starting production deployment..."

# Verify kubectl context
CURRENT_CONTEXT=$(kubectl config current-context)
log_info "Current context: $CURRENT_CONTEXT"

if [[ ! "$CURRENT_CONTEXT" =~ .*prod.* ]]; then
    log_error "Current context does not appear to be production!"
    log_error "Please verify your kubeconfig."
    exit 1
fi

# Check maintenance window (optional - customize as needed)
CURRENT_HOUR=$(date +%H)
if [ "$CURRENT_HOUR" -lt 22 ] && [ "$CURRENT_HOUR" -gt 6 ]; then
    log_warn "Current time is outside recommended maintenance window (22:00 - 06:00)"
    read -p "Continue anyway? (yes/no) " -r
    if [ "$REPLY" != "yes" ]; then
        exit 1
    fi
fi

# Create backup before deployment
log_step "Creating pre-deployment backup..."
kubectl create job pre-deployment-backup-$(date +%s) \
    --from=cronjob/odoo-backup \
    -n "$NAMESPACE" || log_warn "Backup job creation may have failed"

# Store current revision for potential rollback
CURRENT_REVISION=$(kubectl get deployment odoo-web -n "$NAMESPACE" -o jsonpath='{.metadata.annotations.deployment\.kubernetes\.io/revision}')
log_info "Current deployment revision: $CURRENT_REVISION"
echo "$CURRENT_REVISION" > /tmp/sd-erp-previous-revision.txt

# Update image with rolling update
log_step "Updating deployment image..."
kubectl set image deployment/odoo-web \
    odoo="registry.digitalocean.com/smart-distribution/odoo:$VERSION" \
    -n "$NAMESPACE" --record

# Wait for rollout
log_step "Waiting for deployment rollout..."
if kubectl rollout status deployment/odoo-web -n "$NAMESPACE" --timeout=600s; then
    log_info "Deployment rolled out successfully"
else
    log_error "Deployment failed to roll out"
    log_info "Initiating automatic rollback..."
    kubectl rollout undo deployment/odoo-web -n "$NAMESPACE"
    kubectl rollout status deployment/odoo-web -n "$NAMESPACE" --timeout=300s
    exit 1
fi

# Verify deployment
log_step "Verifying deployment health..."
if ./scripts/verify-deployment.sh production; then
    log_info "Deployment verification passed"
else
    log_error "Deployment verification failed"
    log_info "Consider rolling back using: ./scripts/rollback.sh"
    exit 1
fi

# Run smoke tests
log_step "Running smoke tests..."
# Add your smoke test commands here
# ./scripts/smoke-tests.sh production

log_info "=========================================="
log_info "Production deployment completed!"
log_info "Version: $VERSION"
log_info "Time: $(date)"
log_info "Application URL: https://erp.smartdistributionbd.com"
log_info "=========================================="

# Send notification (optional)
# curl -X POST $SLACK_WEBHOOK_URL -d "{\"text\":\"Production deployment successful: $VERSION\"}"
```

### 7.4 Rollback Script

Create file: `scripts/rollback.sh`

```bash
#!/bin/bash
# =============================================================================
# Rollback Deployment Script
# Document: CICD-002
# Purpose: Rollback Odoo deployment to previous version
# Usage: ./rollback.sh [environment] [revision]
# =============================================================================

set -e

# Configuration
ENVIRONMENT="${1:-staging}"
REVISION="${2:-0}"  # 0 means previous revision
NAMESPACE="smart-distribution-$ENVIRONMENT"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }
log_step() { echo -e "${BLUE}[STEP]${NC} $1"; }

# Show current status
log_info "Rollback Request"
log_info "Environment: $ENVIRONMENT"
log_info "Namespace: $NAMESPACE"
log_info "Target Revision: $REVISION (0 = previous)"

# Get deployment history
log_step "Deployment History:"
kubectl rollout history deployment/odoo-web -n "$NAMESPACE"

# Confirm rollback
echo ""
read -p "Proceed with rollback? (yes/no): " CONFIRM
if [ "$CONFIRM" != "yes" ]; then
    log_info "Rollback cancelled"
    exit 0
fi

# Perform rollback
log_step "Performing rollback..."
if [ "$REVISION" = "0" ]; then
    kubectl rollout undo deployment/odoo-web -n "$NAMESPACE"
else
    kubectl rollout undo deployment/odoo-web -n "$NAMESPACE" --to-revision="$REVISION"
fi

# Wait for rollback to complete
log_step "Waiting for rollback to complete..."
kubectl rollout status deployment/odoo-web -n "$NAMESPACE" --timeout=300s

# Verify rollback
log_step "Verifying rollback..."
./scripts/verify-deployment.sh "$ENVIRONMENT"

log_info "Rollback completed successfully!"
```

### 7.5 Verify Deployment Script

Create file: `scripts/verify-deployment.sh`

```bash
#!/bin/bash
# =============================================================================
# Verify Deployment Health Script
# Document: CICD-002
# Purpose: Comprehensive health check for Odoo deployment
# Usage: ./verify-deployment.sh [environment]
# =============================================================================

set -e

# Configuration
ENVIRONMENT="${1:-staging}"
NAMESPACE="smart-distribution-$ENVIRONMENT"

if [ "$ENVIRONMENT" == "production" ]; then
    NAMESPACE="smart-distribution-prod"
    URL="https://erp.smartdistributionbd.com"
else
    URL="https://$ENVIRONMENT.erp.smartdistributionbd.com"
fi

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${GREEN}[PASS]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[FAIL]${NC} $1"; }
log_step() { echo -e "${BLUE}[CHECK]${NC} $1"; }

ERRORS=0
WARNS=0

# Check function
check() {
    if [ $? -eq 0 ]; then
        log_info "$1"
    else
        log_error "$1"
        ((ERRORS++))
    fi
}

warn() {
    if [ $? -eq 0 ]; then
        log_info "$1"
    else
        log_warn "$1"
        ((WARNS++))
    fi
}

echo "=========================================="
echo "Deployment Verification"
echo "Environment: $ENVIRONMENT"
echo "Time: $(date)"
echo "=========================================="
echo ""

# 1. Check if namespace exists
log_step "Checking namespace..."
kubectl get namespace "$NAMESPACE" > /dev/null 2>&1
check "Namespace $NAMESPACE exists"

# 2. Check deployments
log_step "Checking deployments..."
for deployment in odoo-web odoo-cron; do
    kubectl get deployment "$deployment" -n "$NAMESPACE" > /dev/null 2>&1
    check "Deployment $deployment exists"
    
    READY_REPLICAS=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
    DESIRED_REPLICAS=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.spec.replicas}' 2>/dev/null || echo "0")
    
    if [ "$READY_REPLICAS" == "$DESIRED_REPLICAS" ]; then
        log_info "Deployment $deployment: $READY_REPLICAS/$DESIRED_REPLICAS replicas ready"
    else
        log_error "Deployment $deployment: $READY_REPLICAS/$DESIRED_REPLICAS replicas ready"
        ((ERRORS++))
    fi
done

# 3. Check pods
log_step "Checking pods..."
RUNNING_PODS=$(kubectl get pods -n "$NAMESPACE" -l app=odoo --field-selector=status.phase=Running --no-headers 2>/dev/null | wc -l)
TOTAL_PODS=$(kubectl get pods -n "$NAMESPACE" -l app=odoo --no-headers 2>/dev/null | wc -l)

if [ "$RUNNING_PODS" -eq "$TOTAL_PODS" ] && [ "$TOTAL_PODS" -gt 0 ]; then
    log_info "All pods running: $RUNNING_PODS/$TOTAL_PODS"
else
    log_error "Some pods not running: $RUNNING_PODS/$TOTAL_PODS"
    kubectl get pods -n "$NAMESPACE" -l app=odoo
    ((ERRORS++))
fi

# 4. Check services
log_step "Checking services..."
for service in odoo-web postgresql redis; do
    kubectl get service "$service" -n "$NAMESPACE" > /dev/null 2>&1
    check "Service $service exists"
done

# 5. Check ingress
log_step "Checking ingress..."
kubectl get ingress -n "$NAMESPACE" > /dev/null 2>&1
check "Ingress configured"

# 6. Check persistent volumes
log_step "Checking persistent volumes..."
for pvc in odoo-filestore-pvc postgresql-data-pvc; do
    STATUS=$(kubectl get pvc "$pvc" -n "$NAMESPACE" -o jsonpath='{.status.phase}' 2>/dev/null || echo "NotFound")
    if [ "$STATUS" == "Bound" ]; then
        log_info "PVC $pvc is Bound"
    else
        log_error "PVC $pvc status: $STATUS"
        ((ERRORS++))
    fi
done

# 7. HTTP Health Check
log_step "Checking application health via HTTP..."
if command -v curl &> /dev/null; then
    # Get ingress IP/host
    INGRESS_HOST=$(kubectl get ingress -n "$NAMESPACE" -o jsonpath='{.items[0].spec.rules[0].host}' 2>/dev/null || echo "")
    
    if [ -n "$INGRESS_HOST" ]; then
        # Check web/login endpoint
        HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "https://$INGRESS_HOST/web/login" --max-time 30 || echo "000")
        if [ "$HTTP_STATUS" == "200" ] || [ "$HTTP_STATUS" == "303" ]; then
            log_info "HTTP health check passed (status: $HTTP_STATUS)"
        else
            log_error "HTTP health check failed (status: $HTTP_STATUS)"
            ((ERRORS++))
        fi
    else
        log_warn "Could not determine ingress host"
        ((WARNS++))
    fi
else
    log_warn "curl not available, skipping HTTP check"
    ((WARNS++))
fi

# 8. Check resource usage
log_step "Checking resource usage..."
kubectl top pods -n "$NAMESPACE" --containers 2>/dev/null | head -20 || {
    log_warn "Metrics server not available or insufficient permissions"
    ((WARNS++))
}

# 9. Check events
log_step "Checking recent events..."
EVENTS=$(kubectl get events -n "$NAMESPACE" --field-selector type=Warning --sort-by='.lastTimestamp' -o jsonpath='{range .items[*]}{.message}{"\n"}{end}' 2>/dev/null | tail -10)
if [ -n "$EVENTS" ]; then
    log_warn "Recent warning events found:"
    echo "$EVENTS"
    ((WARNS++))
else
    log_info "No recent warning events"
fi

# Summary
echo ""
echo "=========================================="
echo "Verification Summary"
echo "=========================================="
echo "Errors: $ERRORS"
echo "Warnings: $WARNS"
echo ""

if [ $ERRORS -eq 0 ]; then
    log_info "All checks passed!"
    exit 0
else
    log_error "Some checks failed. Please review the output above."
    exit 1
fi
```

---

## 8. Operational Procedures

### 8.1 Startup Procedure

```bash
#!/bin/bash
# =============================================================================
# Smart Distribution ERP Startup Procedure
# Document: CICD-002
# =============================================================================

# 1. Verify Kubernetes cluster access
kubectl cluster-info

# 2. Verify namespace exists
kubectl get namespace smart-distribution-prod

# 3. Start core infrastructure (order matters)
# 3.1. Start PostgreSQL first (data layer)
kubectl scale statefulset postgresql --replicas=1 -n smart-distribution-prod
kubectl wait --for=condition=ready pod -l app=postgresql -n smart-distribution-prod --timeout=120s

# 3.2. Start Redis (session store)
kubectl scale deployment redis --replicas=1 -n smart-distribution-prod
kubectl wait --for=condition=ready pod -l app=redis -n smart-distribution-prod --timeout=60s

# 3.3. Start Odoo cron workers
kubectl scale deployment odoo-cron --replicas=1 -n smart-distribution-prod
kubectl wait --for=condition=ready pod -l component=cron -n smart-distribution-prod --timeout=120s

# 3.4. Start Odoo web workers
kubectl scale deployment odoo-web --replicas=3 -n smart-distribution-prod
kubectl wait --for=condition=ready pod -l component=web -n smart-distribution-prod --timeout=180s

# 3.5. Start long polling
kubectl scale deployment odoo-longpolling --replicas=1 -n smart-distribution-prod

# 4. Verify all services
echo "Verifying startup..."
kubectl get pods -n smart-distribution-prod
kubectl get services -n smart-distribution-prod
kubectl get ingress -n smart-distribution-prod

# 5. Test connectivity
curl -I https://erp.smartdistributionbd.com/web/login

echo "Startup complete!"
```

### 8.2 Shutdown Procedure

```bash
#!/bin/bash
# =============================================================================
# Smart Distribution ERP Shutdown Procedure
# Document: CICD-002
# =============================================================================

# 1. Stop incoming traffic (scale down web)
kubectl scale deployment odoo-web --replicas=0 -n smart-distribution-prod
kubectl scale deployment odoo-longpolling --replicas=0 -n smart-distribution-prod

# 2. Wait for connections to drain
echo "Waiting 60 seconds for connections to drain..."
sleep 60

# 3. Stop cron workers
kubectl scale deployment odoo-cron --replicas=0 -n smart-distribution-prod

# 4. Stop Redis
kubectl scale deployment redis --replicas=0 -n smart-distribution-prod

# 5. Stop PostgreSQL (ensure backups are complete first!)
# kubectl scale statefulset postgresql --replicas=0 -n smart-distribution-prod

echo "Shutdown complete!"
```

### 8.3 Backup Procedure

```bash
#!/bin/bash
# =============================================================================
# Manual Backup Procedure
# Document: CICD-002
# =============================================================================

NAMESPACE="smart-distribution-prod"
BACKUP_DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_NAME="manual-backup-$BACKUP_DATE"

echo "Creating manual backup: $BACKUP_NAME"

# Trigger backup job
kubectl create job "$BACKUP_NAME" \
    --from=cronjob/odoo-backup \
    -n "$NAMESPACE"

# Wait for completion
kubectl wait --for=condition=complete job/"$BACKUP_NAME" -n "$NAMESPACE" --timeout=600s

# Check job status
if kubectl get job "$BACKUP_NAME" -n "$NAMESPACE" -o jsonpath='{.status.succeeded}' | grep -q 1; then
    echo "Backup completed successfully!"
    echo "Backup name: $BACKUP_NAME"
else
    echo "Backup failed!"
    kubectl logs job/"$BACKUP_NAME" -n "$NAMESPACE"
    exit 1
fi
```

### 8.4 Restore Procedure

```bash
#!/bin/bash
# =============================================================================
# Database Restore Procedure
# Document: CICD-002
# WARNING: This will overwrite existing data!
# =============================================================================

NAMESPACE="smart-distribution-prod"
BACKUP_DATE="$1"

if [ -z "$BACKUP_DATE" ]; then
    echo "Usage: $0 <backup_date>"
    echo "Example: $0 20260203_020000"
    exit 1
fi

echo "WARNING: This will restore database from backup: $BACKUP_DATE"
read -p "Are you sure? Type 'RESTORE' to confirm: " CONFIRM

if [ "$CONFIRM" != "RESTORE" ]; then
    echo "Restore cancelled"
    exit 1
fi

# Scale down Odoo to prevent connections during restore
kubectl scale deployment odoo-web --replicas=0 -n "$NAMESPACE"
kubectl scale deployment odoo-cron --replicas=0 -n "$NAMESPACE"

# Wait for pods to terminate
sleep 30

# Create restore job
cat <<EOF | kubectl apply -f -
apiVersion: batch/v1
kind: Job
metadata:
  name: odoo-restore-$BACKUP_DATE
  namespace: $NAMESPACE
spec:
  template:
    spec:
      containers:
        - name: restore
          image: postgres:15-alpine
          command:
            - /bin/sh
            - -c
            - |
              echo "Downloading backup from S3..."
              aws s3 sync s3://smart-distribution-backups/erp/$BACKUP_DATE/ /restore/
              
              echo "Dropping existing database..."
              dropdb -h postgresql -U odoo --if-exists smart_distribution_prod
              
              echo "Creating new database..."
              createdb -h postgresql -U odoo smart_distribution_prod
              
              echo "Restoring database..."
              pg_restore -h postgresql -U odoo -d smart_distribution_prod /restore/database.dump
              
              echo "Restoring filestore..."
              rm -rf /var/lib/odoo/filestore/*
              tar -xzf /restore/filestore.tar.gz -C /var/lib/odoo/
              
              echo "Restore completed!"
          env:
            - name: PGHOST
              value: postgresql
            - name: PGUSER
              value: odoo
            - name: PGPASSWORD
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: POSTGRES_PASSWORD
            - name: AWS_ACCESS_KEY_ID
              valueFrom:
                secretKeyRef:
                  name: api-keys
                  key: AWS_ACCESS_KEY_ID
            - name: AWS_SECRET_ACCESS_KEY
              valueFrom:
                secretKeyRef:
                  name: api-keys
                  key: AWS_SECRET_ACCESS_KEY
          volumeMounts:
            - name: odoo-filestore
              mountPath: /var/lib/odoo/filestore
      volumes:
        - name: odoo-filestore
          persistentVolumeClaim:
            claimName: odoo-filestore-pvc
      restartPolicy: Never
EOF

# Wait for restore
kubectl wait --for=condition=complete job/odoo-restore-$BACKUP_DATE -n "$NAMESPACE" --timeout=1800s

# Scale up Odoo
kubectl scale deployment odoo-web --replicas=3 -n "$NAMESPACE"
kubectl scale deployment odoo-cron --replicas=1 -n "$NAMESPACE"

echo "Restore completed!"
```

---

## 9. Monitoring and Logging

### 9.1 Prometheus ServiceMonitor

```yaml
# =============================================================================
# Prometheus ServiceMonitor Configuration
# Document: CICD-002
# Purpose: Enable Prometheus scraping for Odoo metrics
# =============================================================================

---
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: odoo-metrics
  namespace: smart-distribution-prod
  labels:
    app: odoo
    release: prometheus
spec:
  selector:
    matchLabels:
      app: odoo
      component: web
  namespaceSelector:
    matchNames:
      - smart-distribution-prod
  endpoints:
    - port: http
      path: /metrics
      interval: 30s
      scrapeTimeout: 10s
```

### 9.2 Prometheus Rules (Alerts)

```yaml
# =============================================================================
# Prometheus Alert Rules
# Document: CICD-002
# Purpose: Define alerts for Smart Distribution ERP
# =============================================================================

---
apiVersion: monitoring.coreos.com/v1
kind: PrometheusRule
metadata:
  name: odoo-alerts
  namespace: smart-distribution-prod
  labels:
    app: odoo
    release: prometheus
spec:
  groups:
    - name: odoo
      rules:
        # High Error Rate
        - alert: OdooHighErrorRate
          expr: |
            (
              sum(rate(odoo_http_requests_total{status=~"5.."}[5m]))
              /
              sum(rate(odoo_http_requests_total[5m]))
            ) > 0.05
          for: 5m
          labels:
            severity: critical
          annotations:
            summary: "High error rate in Odoo"
            description: "Error rate is above 5% for more than 5 minutes"

        # High Response Time
        - alert: OdooHighResponseTime
          expr: |
            histogram_quantile(0.95, 
              sum(rate(odoo_request_duration_seconds_bucket[5m])) by (le)
            ) > 5
          for: 5m
          labels:
            severity: warning
          annotations:
            summary: "Odoo response time is high"
            description: "95th percentile response time is above 5 seconds"

        # Pod Restart Loop
        - alert: OdooPodRestartLoop
          expr: |
            rate(kube_pod_container_status_restarts_total{
              namespace="smart-distribution-prod"
            }[15m]) > 0
          for: 5m
          labels:
            severity: warning
          annotations:
            summary: "Odoo pod is restarting frequently"
            description: "Pod {{ $labels.pod }} has restarted multiple times"

        # Database Connection Issues
        - alert: OdooDatabaseConnectionError
          expr: |
            odoo_database_connection_errors_total > 0
          for: 2m
          labels:
            severity: critical
          annotations:
            summary: "Odoo database connection errors"
            description: "Database connection errors detected"

        # High Memory Usage
        - alert: OdooHighMemoryUsage
          expr: |
            (
              container_memory_working_set_bytes{
                container="odoo",
                namespace="smart-distribution-prod"
              }
              /
              container_spec_memory_limit_bytes{
                container="odoo",
                namespace="smart-distribution-prod"
              }
            ) > 0.85
          for: 5m
          labels:
            severity: warning
          annotations:
            summary: "Odoo memory usage is high"
            description: "Memory usage is above 85%"

        # Low Pod Count
        - alert: OdooLowPodCount
          expr: |
            kube_deployment_status_replicas_available{
              deployment="odoo-web",
              namespace="smart-distribution-prod"
            } < 3
          for: 2m
          labels:
            severity: critical
          annotations:
            summary: "Odoo pod count is low"
            description: "Less than 3 Odoo pods are available"

        # Certificate Expiry
        - alert: OdooCertificateExpiry
          expr: |
            (
              ssl_certificate_expiry_seconds{
                namespace="smart-distribution-prod"
              } / 86400
            ) < 30
          for: 1m
          labels:
            severity: warning
          annotations:
            summary: "TLS certificate expiring soon"
            description: "Certificate expires in less than 30 days"
```

### 9.3 Loki Logging Configuration

```yaml
# =============================================================================
# Loki Logging Configuration
# Document: CICD-002
# Purpose: Collect and query Odoo application logs
# =============================================================================

---
# PodMonitor for Loki
apiVersion: monitoring.coreos.com/v1
kind: PodMonitor
metadata:
  name: odoo-logs
  namespace: smart-distribution-prod
  labels:
    app: odoo
    release: loki
spec:
  selector:
    matchLabels:
      app: odoo
  namespaceSelector:
    matchNames:
      - smart-distribution-prod
  podMetricsEndpoints:
    - port: http
      path: /logs

---
# ConfigMap for Promtail (log shipping)
apiVersion: v1
kind: ConfigMap
metadata:
  name: promtail-config
  namespace: smart-distribution-prod
data:
  promtail.yaml: |
    server:
      http_listen_port: 9080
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
              job: odoo
              __path__: /var/log/odoo/*.log
        pipeline_stages:
          - json:
              expressions:
                level: level
                message: message
                timestamp: timestamp
```

### 9.4 Grafana Dashboard ConfigMap

```yaml
# =============================================================================
# Grafana Dashboard Configuration
# Document: CICD-002
# Purpose: Dashboard for monitoring Smart Distribution ERP
# =============================================================================

---
apiVersion: v1
kind: ConfigMap
metadata:
  name: grafana-dashboard-odoo
  namespace: monitoring
  labels:
    grafana_dashboard: "1"
data:
  odoo-dashboard.json: |
    {
      "dashboard": {
        "title": "Smart Distribution ERP - Odoo Overview",
        "tags": ["odoo", "erp", "smart-distribution"],
        "timezone": "Asia/Dhaka",
        "panels": [
          {
            "title": "Request Rate",
            "type": "stat",
            "targets": [
              {
                "expr": "sum(rate(odoo_http_requests_total[5m]))",
                "legendFormat": "Requests/sec"
              }
            ]
          },
          {
            "title": "Error Rate",
            "type": "stat",
            "targets": [
              {
                "expr": "sum(rate(odoo_http_requests_total{status=~\"5..\"}[5m]))",
                "legendFormat": "Errors/sec"
              }
            ]
          },
          {
            "title": "Response Time (p95)",
            "type": "graph",
            "targets": [
              {
                "expr": "histogram_quantile(0.95, sum(rate(odoo_request_duration_seconds_bucket[5m])) by (le))",
                "legendFormat": "p95 Response Time"
              }
            ]
          },
          {
            "title": "Pod CPU Usage",
            "type": "graph",
            "targets": [
              {
                "expr": "rate(container_cpu_usage_seconds_total{container=\"odoo\", namespace=\"smart-distribution-prod\"}[5m])",
                "legendFormat": "{{ pod }}"
              }
            ]
          },
          {
            "title": "Pod Memory Usage",
            "type": "graph",
            "targets": [
              {
                "expr": "container_memory_working_set_bytes{container=\"odoo\", namespace=\"smart-distribution-prod\"}",
                "legendFormat": "{{ pod }}"
              }
            ]
          },
          {
            "title": "Active Sessions",
            "type": "stat",
            "targets": [
              {
                "expr": "sum(odoo_session_count)",
                "legendFormat": "Active Sessions"
              }
            ]
          }
        ]
      }
    }
```


---

## 10. Security Hardening

### 10.1 Pod Security Policy (PSP) / Pod Security Standards

Create file: `k8s/security/pod-security.yaml`

```yaml
# =============================================================================
# Pod Security Standards for Smart Distribution ERP
# Document: CICD-002
# Purpose: Enforce security policies at the pod level
# =============================================================================

---
# Pod Security Policy (for older Kubernetes versions)
apiVersion: policy/v1beta1
kind: PodSecurityPolicy
metadata:
  name: sd-erp-restricted
  annotations:
    seccomp.security.alpha.kubernetes.io/allowedProfileNames: 'docker/default,runtime/default'
    apparmor.security.beta.kubernetes.io/allowedProfileNames: 'runtime/default'
    apparmor.security.beta.kubernetes.io/defaultProfileName: 'runtime/default'
spec:
  privileged: false
  allowPrivilegeEscalation: false
  requiredDropCapabilities:
    - ALL
  volumes:
    - 'configMap'
    - 'emptyDir'
    - 'projected'
    - 'secret'
    - 'downwardAPI'
    - 'persistentVolumeClaim'
  runAsUser:
    rule: 'MustRunAsNonRoot'
  seLinux:
    rule: 'RunAsAny'
  fsGroup:
    rule: 'MustRunAs'
    ranges:
      - min: 1
        max: 65535
  runAsGroup:
    rule: 'MustRunAs'
    ranges:
      - min: 1
        max: 65535
  supplementalGroups:
    rule: 'MustRunAs'
    ranges:
      - min: 1
        max: 65535
  readOnlyRootFilesystem: false

---
# Pod Security Standards (Kubernetes 1.23+)
apiVersion: v1
kind: Namespace
metadata:
  name: smart-distribution-prod
  labels:
    pod-security.kubernetes.io/enforce: restricted
    pod-security.kubernetes.io/enforce-version: latest
    pod-security.kubernetes.io/audit: restricted
    pod-security.kubernetes.io/audit-version: latest
    pod-security.kubernetes.io/warn: restricted
    pod-security.kubernetes.io/warn-version: latest

---
# Network Policy - Default Deny All
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-all
  namespace: smart-distribution-prod
spec:
  podSelector: {}
  policyTypes:
    - Ingress
    - Egress

---
# Network Policy - Allow DNS
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-dns
  namespace: smart-distribution-prod
spec:
  podSelector: {}
  policyTypes:
    - Egress
  egress:
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: kube-system
      ports:
        - protocol: UDP
          port: 53
        - protocol: TCP
          port: 53
```

### 10.2 RBAC Configuration

Create file: `k8s/security/rbac.yaml`

```yaml
# =============================================================================
# RBAC Configuration for Smart Distribution ERP
# Document: CICD-002
# Purpose: Role-based access control for the application
# =============================================================================

---
# Service Account for Odoo
apiVersion: v1
kind: ServiceAccount
metadata:
  name: odoo-service-account
  namespace: smart-distribution-prod
automountServiceAccountToken: false

---
# Role for Odoo (minimal permissions)
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: odoo-role
  namespace: smart-distribution-prod
rules:
  # Read-only access to configmaps
  - apiGroups: [""]
    resources: ["configmaps"]
    verbs: ["get", "list", "watch"]
  # Read-only access to secrets (only specific ones)
  - apiGroups: [""]
    resources: ["secrets"]
    resourceNames: ["database-credentials", "admin-password", "smtp-credentials"]
    verbs: ["get", "list", "watch"]

---
# RoleBinding
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: odoo-role-binding
  namespace: smart-distribution-prod
subjects:
  - kind: ServiceAccount
    name: odoo-service-account
    namespace: smart-distribution-prod
roleRef:
  kind: Role
  name: odoo-role
  apiGroup: rbac.authorization.k8s.io

---
# Role for Developers (Staging only)
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: developer-role
  namespace: smart-distribution-staging
rules:
  # Full access to deployments
  - apiGroups: ["apps"]
    resources: ["deployments"]
    verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
  # Full access to pods
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
  # Access to logs
  - apiGroups: [""]
    resources: ["pods/log"]
    verbs: ["get", "list"]
  # Access to configmaps and secrets
  - apiGroups: [""]
    resources: ["configmaps", "secrets"]
    verbs: ["get", "list", "watch", "create", "update", "patch"]

---
# RoleBinding for Developers
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: developer-binding
  namespace: smart-distribution-staging
subjects:
  - kind: Group
    name: developers
    apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: Role
  name: developer-role
  apiGroup: rbac.authorization.k8s.io

---
# ClusterRole for DevOps (read-only access to cluster resources)
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: devops-readonly
rules:
  - apiGroups: [""]
    resources: ["nodes", "namespaces", "persistentvolumes"]
    verbs: ["get", "list", "watch"]
  - apiGroups: ["storage.k8s.io"]
    resources: ["storageclasses"]
    verbs: ["get", "list", "watch"]

---
# ClusterRoleBinding for DevOps
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: devops-readonly-binding
subjects:
  - kind: Group
    name: devops
    apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: devops-readonly
  apiGroup: rbac.authorization.k8s.io
```

### 10.3 Security Contexts

```yaml
# =============================================================================
# Security Context Examples for Odoo Containers
# Document: CICD-002
# =============================================================================

# Pod-level security context
spec:
  securityContext:
    runAsNonRoot: true
    runAsUser: 1000
    runAsGroup: 1000
    fsGroup: 1000
    seccompProfile:
      type: RuntimeDefault
    sysctls:
      - name: net.ipv4.ip_unprivileged_port_start
        value: "8069"

# Container-level security context
containers:
  - name: odoo
    securityContext:
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: false  # Odoo needs to write to /var/lib/odoo
      capabilities:
        drop:
          - ALL
      privileged: false
      runAsNonRoot: true
      runAsUser: 1000
      runAsGroup: 1000
```

### 10.4 Image Security

```yaml
# =============================================================================
# Image Security Configuration
# Document: CICD-002
# Purpose: Image scanning and verification
# =============================================================================

---
# Kyverno Policy for Image Verification
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: require-image-verification
  annotations:
    policies.kyverno.io/title: Require Image Verification
    policies.kyverno.io/category: Security
spec:
  validationFailureAction: Enforce
  rules:
    - name: verify-image-signature
      match:
        any:
          - resources:
              kinds:
                - Pod
              namespaces:
                - smart-distribution-prod
      verifyImages:
        - imageReferences:
            - "registry.digitalocean.com/smart-distribution/odoo:*"
          attestors:
            - count: 1
              entries:
                - keys:
                    publicKeys: |
                      -----BEGIN PUBLIC KEY-----
                      # Your signing public key here
                      -----END PUBLIC KEY-----

---
# Kyverno Policy for Image Tag Restriction
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: restrict-image-tags
spec:
  validationFailureAction: Enforce
  rules:
    - name: validate-image-tag
      match:
        any:
          - resources:
              kinds:
                - Pod
              namespaces:
                - smart-distribution-prod
      validate:
        message: "Using 'latest' tag is not allowed in production"
        pattern:
          spec:
            containers:
              - image: "!*:latest"
```

### 10.5 Secrets Management

```yaml
# =============================================================================
# Secrets Management Best Practices
# Document: CICD-002
# =============================================================================

# Option 1: Sealed Secrets (Bitnami)
# Install: kubectl apply -f https://github.com/bitnami-labs/sealed-secrets/releases/download/v0.24.0/controller.yaml

# Encrypt secret for Git:
# kubeseal --format=yaml < secret.yaml > sealed-secret.yaml

---
# Option 2: External Secrets Operator
apiVersion: external-secrets.io/v1beta1
kind: ExternalSecret
metadata:
  name: database-credentials
  namespace: smart-distribution-prod
spec:
  refreshInterval: 1h
  secretStoreRef:
    kind: ClusterSecretStore
    name: digitalocean-spaces
  target:
    name: database-credentials
    creationPolicy: Owner
  data:
    - secretKey: DB_PASSWORD
      remoteRef:
        key: /production/database/password
    - secretKey: POSTGRES_PASSWORD
      remoteRef:
        key: /production/database/admin-password

---
# Option 3: HashiCorp Vault Integration
apiVersion: secrets.hashicorp.com/v1beta1
kind: VaultDynamicSecret
metadata:
  name: database-credentials
  namespace: smart-distribution-prod
spec:
  vaultAuthRef: default
  mount: database
  path: creds/postgresql
  destination:
    create: true
    name: database-credentials
  rolloutRestartTargets:
    - kind: Deployment
      name: odoo-web
```

---

## 11. Appendix

### 11.1 File Structure

```
smart-distribution-erp/
├── docker/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── odoo.conf.template
│   └── nginx/
│       └── nginx.conf
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── k8s/
│   ├── 01-namespace.yaml
│   ├── 02-configmaps.yaml
│   ├── 03-secrets.yaml
│   ├── 04-deployments.yaml
│   ├── 05-services.yaml
│   ├── 06-pvc.yaml
│   ├── 07-postgresql.yaml
│   ├── 08-ingress.yaml
│   ├── strategies/
│   │   ├── blue-green.yaml
│   │   └── canary.yaml
│   ├── scaling/
│   │   ├── custom-metrics-hpa.yaml
│   │   └── vpa.yaml
│   ├── storage/
│   │   ├── storage-classes.yaml
│   │   └── filestore-sync.yaml
│   └── security/
│       ├── pod-security.yaml
│       └── rbac.yaml
├── scripts/
│   ├── build-and-push.sh
│   ├── deploy-staging.sh
│   ├── deploy-production.sh
│   ├── rollback.sh
│   ├── verify-deployment.sh
│   └── blue-green-switch.sh
└── .github/
    └── workflows/
        ├── build.yml
        └── deploy.yml
```

### 11.2 Quick Reference Commands

```bash
# =============================================================================
# Kubernetes Quick Reference for Smart Distribution ERP
# Document: CICD-002
# =============================================================================

# Get all resources in namespace
kubectl get all -n smart-distribution-prod

# Get pods with wide output
kubectl get pods -n smart-distribution-prod -o wide

# Get pod logs
kubectl logs -f deployment/odoo-web -n smart-distribution-prod
kubectl logs -f deployment/odoo-web -n smart-distribution-prod --tail=100
kubectl logs -f deployment/odoo-web -n smart-distribution-prod --previous

# Get pod description (for troubleshooting)
kubectl describe pod <pod-name> -n smart-distribution-prod

# Execute command in pod
kubectl exec -it deployment/odoo-web -n smart-distribution-prod -- /bin/bash
kubectl exec -it deployment/odoo-web -n smart-distribution-prod -- odoo shell

# Port forward for local access
kubectl port-forward deployment/odoo-web 8069:8069 -n smart-distribution-prod

# Scale deployment
kubectl scale deployment odoo-web --replicas=5 -n smart-distribution-prod

# Restart deployment
kubectl rollout restart deployment/odoo-web -n smart-distribution-prod

# Check rollout status
kubectl rollout status deployment/odoo-web -n smart-distribution-prod

# View rollout history
kubectl rollout history deployment/odoo-web -n smart-distribution-prod

# Rollback deployment
kubectl rollout undo deployment/odoo-web -n smart-distribution-prod

# Get events
kubectl get events -n smart-distribution-prod --sort-by='.lastTimestamp'
kubectl get events -n smart-distribution-prod --field-selector type=Warning

# Top (resource usage)
kubectl top pods -n smart-distribution-prod
kubectl top nodes

# Apply single file
kubectl apply -f k8s/01-namespace.yaml

# Apply directory
kubectl apply -f k8s/

# Delete and recreate
kubectl replace --force -f k8s/04-deployments.yaml

# Dry run
kubectl apply -f k8s/ --dry-run=client

# Export resource
kubectl get deployment odoo-web -n smart-distribution-prod -o yaml > odoo-web.yaml
```

### 11.3 Troubleshooting Guide

| Issue | Symptoms | Diagnosis | Solution |
|-------|----------|-----------|----------|
| **Pod CrashLoopBackOff** | Pod repeatedly restarting | Check logs: `kubectl logs <pod>` | Check resource limits, environment variables |
| **ImagePullBackOff** | Cannot pull image | `kubectl describe pod <pod>` | Verify image tag, registry credentials |
| **Pending Pods** | Pods stuck in Pending | Check node resources | Scale cluster or reduce resource requests |
| **OOMKilled** | Pod killed for memory | Check memory usage | Increase memory limit or optimize application |
| **Database Connection Failed** | Cannot connect to PostgreSQL | Check service, network policy | Verify DB service, credentials, network connectivity |
| **High Response Time** | Slow application | Check CPU/memory, database queries | Scale pods, optimize queries, add caching |
| **Session Loss** | Users logged out unexpectedly | Check Redis, session affinity | Verify Redis is running, sticky sessions enabled |
| **SSL Certificate Error** | HTTPS not working | Check certificate, ingress | Verify cert-manager, certificate validity |

### 11.4 Environment Variables Reference

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `DB_HOST` | PostgreSQL host | postgresql | Yes |
| `DB_PORT` | PostgreSQL port | 5432 | Yes |
| `DB_USER` | PostgreSQL username | odoo | Yes |
| `DB_PASSWORD` | PostgreSQL password | - | Yes |
| `DB_NAME` | Database name | smart_distribution_prod | Yes |
| `ADMIN_PASSWORD` | Odoo master password | - | Yes |
| `WORKERS` | Number of Odoo workers | 4 | No |
| `MAX_CRON_THREADS` | Cron worker threads | 2 | No |
| `LIMIT_MEMORY_SOFT` | Soft memory limit | 2147483648 | No |
| `LIMIT_MEMORY_HARD` | Hard memory limit | 2684354560 | No |
| `LIMIT_TIME_CPU` | CPU time limit | 1200 | No |
| `LIMIT_TIME_REAL` | Real time limit | 2400 | No |
| `PROXY_MODE` | Enable proxy mode | True | No |
| `LOG_LEVEL` | Logging level | info | No |
| `SMTP_SERVER` | SMTP server | - | No |
| `SMTP_PORT` | SMTP port | 587 | No |
| `SMTP_USER` | SMTP username | - | No |
| `SMTP_PASSWORD` | SMTP password | - | No |
| `REDIS_HOST` | Redis host | redis | No |
| `REDIS_PORT` | Redis port | 6379 | No |
| `REDIS_PASSWORD` | Redis password | - | No |

### 11.5 Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2026-02-03 | DevOps Team | Initial release |

---

## Document Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Technical Lead | | | |
| DevOps Engineer | | | |
| Security Officer | | | |
| Project Manager | | | |

---

*This document is a controlled document. Any changes must be approved by the Technical Lead and DevOps Team.*

*End of Document*
