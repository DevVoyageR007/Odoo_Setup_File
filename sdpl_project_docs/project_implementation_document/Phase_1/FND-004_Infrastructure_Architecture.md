# INFRASTRUCTURE ARCHITECTURE DOCUMENT
## Smart Distribution ERP Implementation
### FND-004 | Phase 1: Foundation Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | FND-004 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Infrastructure Architect |
| Date | February 03, 2026 |

---

## TABLE OF CONTENTS

1. Executive Summary
2. Infrastructure Overview
3. Server Specifications
4. Network Architecture
5. Environment Strategy
6. Database Infrastructure
7. Docker and Kubernetes Architecture
8. Storage Architecture
9. Monitoring and Logging Infrastructure
10. Disaster Recovery Infrastructure
11. Security Infrastructure
12. Capacity Planning
13. Implementation Roadmap
14. Appendices

---

## 1. EXECUTIVE SUMMARY

### 1.1 Infrastructure Vision

The Smart Distribution ERP infrastructure is designed as a **cloud-native, scalable, and resilient platform** that delivers enterprise-grade reliability while maintaining cost efficiency appropriate for a growing distribution business. The architecture embraces modern DevOps practices, containerization, and Infrastructure-as-Code (IaC) principles to ensure consistent, repeatable, and auditable infrastructure deployments.

**Core Design Principles:**
- **High Availability**: Multi-zone deployment with automatic failover capabilities
- **Scalability**: Horizontal and vertical scaling to accommodate 60→100+ users
- **Security**: Defense-in-depth with multiple security layers
- **Observability**: Comprehensive monitoring, logging, and alerting
- **Disaster Recovery**: 4-hour RTO and 24-hour RPO compliance
- **Cost Optimization**: Right-sized resources with auto-scaling capabilities

### 1.2 Key Infrastructure Decisions

| Decision | Selected Option | Rationale |
|----------|-----------------|-----------|
| **Primary Cloud Provider** | DigitalOcean | Cost-effective for SME workloads, excellent PostgreSQL managed service, predictable pricing |
| **Secondary/DR Provider** | AWS (us-east-1) | Geographic diversity, mature disaster recovery services, cross-cloud resilience |
| **Container Orchestration** | Kubernetes (K8s) | Industry standard, excellent Odoo support, auto-scaling capabilities |
| **Database** | PostgreSQL 15 Managed | Proven Odoo compatibility, streaming replication, point-in-time recovery |
| **Load Balancer** | Nginx Ingress Controller | Kubernetes-native, SSL termination, rate limiting |
| **Monitoring Stack** | Prometheus + Grafana + Loki | Cloud-native monitoring, excellent K8s integration, cost-effective |
| **Object Storage** | DigitalOcean Spaces / AWS S3 | S3-compatible API, CDN integration, cost-effective storage |
| **Secrets Management** | HashiCorp Vault | Enterprise-grade secret management, dynamic credentials |

### 1.3 Infrastructure Investment

**Initial Setup Costs (One-Time):**
| Item | Cost (USD) |
|------|------------|
| Architecture Design & Planning | $5,000 |
| Infrastructure Setup (IaC Development) | $8,000 |
| Security Hardening & Compliance | $4,000 |
| Monitoring & Alerting Setup | $3,000 |
| Disaster Recovery Implementation | $4,000 |
| **Total Initial Investment** | **$24,000** |

**Monthly Recurring Costs:**
| Environment | Monthly Cost (USD) |
|-------------|-------------------|
| Production | $850 - $1,200 |
| Staging | $280 - $400 |
| Development | $150 - $220 |
| Monitoring & Logging | $120 - $180 |
| Backup Storage | $80 - $150 |
| **Total Monthly (Avg)** | **$1,480 - $2,150** |

**Annual Infrastructure Budget:** $18,000 - $26,000

---

## 2. INFRASTRUCTURE OVERVIEW

### 2.1 Infrastructure Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                    INTERNET / CDN                                       │
│                              (CloudFlare DDoS Protection)                               │
└─────────────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              LOAD BALANCER TIER                                         │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐                     │
│  │   Nginx LB      │◄──►│  Nginx LB (HA)  │◄──►│   Nginx LB      │                     │
│  │   (Primary)     │    │   (Secondary)   │    │   (Health)      │                     │
│  └─────────────────┘    └─────────────────┘    └─────────────────┘                     │
└─────────────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                         KUBERNETES CLUSTER (Production)                                 │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                         INGRESS CONTROLLER (Nginx)                              │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                           │                                            │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────────┐             │
│  │   Odoo Pod (web)    │  │   Odoo Pod (web)    │  │   Odoo Pod (web)    │             │
│  │   Replicas: 3       │  │   Replicas: 3       │  │   Replicas: 3       │             │
│  │   CPU: 2 cores      │  │   CPU: 2 cores      │  │   CPU: 2 cores      │             │
│  │   RAM: 4 GB         │  │   RAM: 4 GB         │  │   RAM: 4 GB         │             │
│  └─────────────────────┘  └─────────────────────┘  └─────────────────────┘             │
│                                           │                                            │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────────┐             │
│  │   Odoo Pod (cron)   │  │   Odoo Pod (long    │  │   Odoo Pod (queue   │             │
│  │   Replicas: 1       │  │   polling)          │  │   jobs)             │             │
│  │   CPU: 1 core       │  │   Replicas: 2       │  │   Replicas: 2       │             │
│  │   RAM: 2 GB         │  │   CPU: 2 cores      │  │   CPU: 2 cores      │             │
│  └─────────────────────┘  │   RAM: 4 GB         │  │   RAM: 4 GB         │             │
│                           └─────────────────────┘  └─────────────────────┘             │
│                                           │                                            │
└─────────────────────────────────────────────────────────────────────────────────────────┘
                                           │
                    ┌──────────────────────┼──────────────────────┐
                    │                      │                      │
                    ▼                      ▼                      ▼
┌─────────────────────────┐  ┌─────────────────────────┐  ┌─────────────────────────┐
│   DATABASE TIER         │  │   CACHE TIER            │  │   STORAGE TIER          │
│  ┌─────────────────┐    │  │  ┌─────────────────┐    │  │  ┌─────────────────┐    │
│  │  PostgreSQL     │    │  │  │   Redis Cluster │    │  │  │   MinIO/S3      │    │
│  │  Primary        │◄───┤  │  │   (3 nodes)     │    │  │  │   Object Store  │    │
│  │  (Managed DB)   │    │  │  │                 │    │  │  │                 │    │
│  └─────────────────┘    │  │  │  Session Store  │    │  │  │  Attachments    │    │
│          │              │  │  │  Cache          │    │  │  │  Backups        │    │
│          ▼              │  │  │  Rate Limiting  │    │  │  │  Static Assets  │    │
│  ┌─────────────────┐    │  │  └─────────────────┘    │  │  └─────────────────┘    │
│  │  PostgreSQL     │    │  └─────────────────────────┘  └─────────────────────────┘
│  │  Replica (Hot)  │    │
│  │  (Standby)      │    │
│  └─────────────────┘    │
└─────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                         MONITORING & LOGGING STACK                                      │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐   │
│  │ Prometheus  │  │   Grafana   │  │    Loki     │  │ AlertManager│  │   Sentry    │   │
│  │  (Metrics)  │  │(Dashboards) │  │   (Logs)    │  │  (Alerts)   │  │   (Errors)  │   │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Component Inventory

#### 2.2.1 Compute Resources

| Component | Type | Specification | Quantity | Purpose |
|-----------|------|---------------|----------|---------|
| Kubernetes Control Plane | Managed | 2 vCPU, 4 GB RAM | 3 nodes | Cluster management |
| Kubernetes Worker Node | Droplet | 4 vCPU, 8 GB RAM | 3-5 nodes | Application workloads |
| Database Server | Managed | 4 vCPU, 8 GB RAM | 1 primary | PostgreSQL primary |
| Database Replica | Managed | 4 vCPU, 8 GB RAM | 1 replica | Hot standby |
| Redis Cache | Managed | 2 vCPU, 4 GB RAM | 3 nodes | Session/cache cluster |
| Bastion/Jump Host | Droplet | 1 vCPU, 2 GB RAM | 1 | Secure admin access |
| CI/CD Runner | Droplet | 2 vCPU, 4 GB RAM | 2 | Build automation |
| Monitoring Stack | Droplet | 2 vCPU, 4 GB RAM | 2 | Prometheus/Grafana |

#### 2.2.2 Storage Resources

| Component | Type | Size | IOPS | Purpose |
|-----------|------|------|------|---------|
| Database Storage | SSD Block | 200 GB | 7,500 | PostgreSQL data |
| Database Replica | SSD Block | 200 GB | 7,500 | Replica data |
| Application Storage | SSD Block | 100 GB | 3,000 | Container images, logs |
| Object Storage | Spaces/S3 | 500 GB | - | Filestore, backups |
| Backup Storage | Spaces/S3 | 1 TB | - | Cross-region backups |

#### 2.2.3 Network Resources

| Component | Specification | Purpose |
|-----------|---------------|---------|
| Virtual Private Cloud (VPC) | 10.0.0.0/16 | Network isolation |
| Public Subnet | 10.0.1.0/24 | Load balancers, bastion |
| Private Subnet - App | 10.0.2.0/24 | Application servers |
| Private Subnet - DB | 10.0.3.0/24 | Database servers |
| Private Subnet - Cache | 10.0.4.0/24 | Redis cluster |
| Load Balancer | 10,000 concurrent | Traffic distribution |

### 2.3 Technology Stack

#### 2.3.1 Cloud Infrastructure

| Layer | Technology | Version | Purpose |
|-------|------------|---------|---------|
| **Cloud Provider (Primary)** | DigitalOcean | Current | Primary hosting |
| **Cloud Provider (DR)** | AWS | Current | Disaster recovery |
| **Operating System** | Ubuntu Server LTS | 22.04/24.04 | Server OS |
| **Container Runtime** | containerd | 1.7.x | Container execution |
| **Container Orchestration** | Kubernetes | 1.28+ | Container management |
| **Service Mesh** | Istio (optional) | 1.19+ | Advanced networking |

#### 2.3.2 Database and Storage

| Component | Technology | Version | Purpose |
|-----------|------------|---------|---------|
| **Primary Database** | PostgreSQL | 15.x | Main Odoo database |
| **Connection Pooler** | PgBouncer | 1.20+ | Database connection management |
| **Distributed Cache** | Redis | 7.x | Session storage, caching |
| **Object Storage** | MinIO / DO Spaces | Latest | File attachments |
| **Backup Solution** | pgBackRest / WAL-G | Latest | Database backups |

#### 2.3.3 DevOps and CI/CD

| Component | Technology | Version | Purpose |
|-----------|------------|---------|---------|
| **Infrastructure as Code** | Terraform | 1.6+ | Infrastructure provisioning |
| **Configuration Management** | Ansible | 2.15+ | Server configuration |
| **CI/CD Platform** | GitHub Actions / Jenkins | Latest | Build and deployment |
| **Container Registry** | DigitalOcean Registry / ECR | Latest | Image storage |
| **GitOps** | ArgoCD (optional) | 2.9+ | Kubernetes deployments |

#### 2.3.4 Monitoring and Observability

| Component | Technology | Version | Purpose |
|-----------|------------|---------|---------|
| **Metrics Collection** | Prometheus | 2.47+ | Time-series metrics |
| **Visualization** | Grafana | 10.x | Dashboards and alerting |
| **Log Aggregation** | Loki | 2.9+ | Log collection and search |
| **Log Agent** | Promtail | 2.9+ | Log shipping |
| **Error Tracking** | Sentry | Latest | Application errors |
| **Uptime Monitoring** | UptimeRobot / Pingdom | SaaS | External health checks |
| **Alerting** | AlertManager | 0.26+ | Alert routing |

---

## 3. SERVER SPECIFICATIONS

### 3.1 Database Server Specifications

#### 3.1.1 Production PostgreSQL Primary Server

**DigitalOcean Managed Database Configuration:**

| Attribute | Specification |
|-----------|---------------|
| **Node Type** | db-s-4vcpu-8gb (4 vCPU, 8 GB RAM) |
| **Storage Type** | SSD Block Storage |
| **Storage Size** | 200 GB (expandable to 500 GB) |
| **IOPS** | 7,500 (provisioned) |
| **PostgreSQL Version** | 15.x |
| **Standby Nodes** | 1 hot standby |
| **Connection Limit** | 200 concurrent |
| **Region** | SGP1 (Singapore) - Primary |
| **High Availability** | Enabled (auto-failover) |

**AWS RDS Alternative Configuration:**

| Attribute | Specification |
|-----------|---------------|
| **Instance Class** | db.t3.large (2 vCPU, 8 GB RAM) |
| **Storage Type** | gp3 SSD |
| **Storage Size** | 200 GB |
| **IOPS** | 3,000 (baseline) |
| **Multi-AZ** | Enabled |
| **Backup Retention** | 7 days |
| **Region** | ap-southeast-1 (Singapore) |

**PostgreSQL Configuration Parameters:**

```ini
# Memory Settings
shared_buffers = 2GB                    # 25% of RAM
effective_cache_size = 6GB              # 75% of RAM
work_mem = 16MB                         # Per connection
maintenance_work_mem = 512MB            # Maintenance operations

# Connection Settings
max_connections = 200
max_parallel_workers_per_gather = 2
max_parallel_workers = 4
max_worker_processes = 8

# WAL Settings
wal_level = replica
max_wal_size = 2GB
min_wal_size = 512MB
wal_keep_size = 1GB
hot_standby = on

# Query Planning
random_page_cost = 1.1                  # SSD storage
effective_io_concurrency = 200

# Logging
log_min_duration_statement = 1000       # Log slow queries (>1s)
log_connections = on
log_disconnections = on
log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '
```

#### 3.1.2 Database Replica Server

| Attribute | Specification |
|-----------|---------------|
| **Node Type** | db-s-4vcpu-8gb (identical to primary) |
| **Replication Type** | Streaming replication (asynchronous) |
| **Replication Lag Target** | < 5 seconds |
| **Purpose** | Read replica, failover target, backup source |
| **Region** | SGP1 (same region, different node) |

**Streaming Replication Configuration:**

```ini
# Primary server postgresql.conf
wal_level = replica
max_wal_senders = 10
max_replication_slots = 10
wal_keep_size = 1GB
hot_standby = on

# Primary server pg_hba.conf
host replication replicator 10.0.3.0/24 scram-sha-256

# Replica server postgresql.conf
hot_standby = on
hot_standby_feedback = on
```

#### 3.1.3 Database Sizing Calculations

**Initial Database Size Estimation:**

| Data Category | Records/Volume | Avg Size | Total Size |
|---------------|----------------|----------|------------|
| Base Odoo Schema | - | - | 500 MB |
| Products (50,000) | 50,000 | 2 KB | 100 MB |
| Customers/Vendors (10,000) | 10,000 | 5 KB | 50 MB |
| Sales Orders (500K) | 500,000 | 10 KB | 5 GB |
| Purchase Orders (300K) | 300,000 | 8 KB | 2.4 GB |
| Invoices (600K) | 600,000 | 12 KB | 7.2 GB |
| Inventory Moves (2M) | 2,000,000 | 2 KB | 4 GB |
| Accounting Entries (3M) | 3,000,000 | 1 KB | 3 GB |
| Attachments (100K) | 100,000 | 50 KB | 5 GB |
| Audit Logs | 5 years | - | 10 GB |
| **Total Initial Size** | | | **~37 GB** |

**Growth Projections:**

| Year | Transaction Volume | Database Size | Storage Required |
|------|-------------------|---------------|------------------|
| Year 1 | 500K transactions | 40 GB | 100 GB |
| Year 2 | 600K transactions | 60 GB | 150 GB |
| Year 3 | 750K transactions | 85 GB | 200 GB |
| Year 4 | 900K transactions | 115 GB | 250 GB |
| Year 5 | 1M+ transactions | 150 GB | 300 GB |

### 3.2 Application Server Specifications

#### 3.2.1 Odoo Worker Calculation

**Worker Formula:**
```
Workers = ((CPU_cores × 2) + 1)
For 4 vCPU: (4 × 2) + 1 = 9 workers
Memory required = Workers × 1.5 GB = 13.5 GB (with multiple pods)
```

**Recommended Configuration:**

| Component | Count | CPU | RAM | Workers per Pod | Purpose |
|-----------|-------|-----|-----|-----------------|---------|
| Web Workers | 3 pods | 2 cores | 4 GB | 5 | HTTP requests |
| Cron Workers | 1 pod | 1 core | 2 GB | 2 | Scheduled jobs |
| Long Polling | 2 pods | 2 cores | 4 GB | 2 | Real-time updates |
| Queue Workers | 2 pods | 2 cores | 4 GB | 4 | Background jobs |
| **Total** | **8 pods** | **16 cores** | **32 GB** | **13** | |

#### 3.2.2 Kubernetes Node Specifications

**Worker Node Pool:**

| Attribute | Specification |
|-----------|---------------|
| **Node Type** | s-4vcpu-8gb (4 vCPU, 8 GB RAM) |
| **Node Count** | 3-5 nodes (auto-scaling) |
| **Disk Type** | SSD Block Storage |
| **Disk Size** | 100 GB per node |
| **Operating System** | Ubuntu 22.04 LTS |
| **Container Runtime** | containerd 1.7.x |
| **Kubernetes Version** | 1.28.x |

**Auto-scaling Configuration:**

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
```

### 3.3 Development Server

#### 3.3.1 Shared Development Environment

| Attribute | Specification |
|-----------|---------------|
| **Server Type** | DigitalOcean Droplet |
| **Plan** | s-4vcpu-8gb |
| **vCPUs** | 4 |
| **RAM** | 8 GB |
| **Storage** | 160 GB SSD |
| **Operating System** | Ubuntu 22.04 LTS |
| **Purpose** | Multi-developer shared environment |

**Docker Compose Setup:**

```yaml
version: '3.8'
services:
  odoo:
    image: odoo:19.0
    depends_on:
      - db
    ports:
      - "8069-8075:8069"  # Multiple ports for different dev instances
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=myodoo
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 4G
        reservations:
          cpus: '1.0'
          memory: 2G

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=myodoo
      - POSTGRES_USER=odoo
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 4G
```

**Development Environment Features:**
- Multi-instance support (up to 5 developers simultaneously)
- Port range: 8069-8075 for individual developer instances
- Shared database with separate schemas per developer
- Hot-reload for code changes
- Debug mode enabled

### 3.4 Staging Server

#### 3.4.1 Staging Environment Specifications

| Attribute | Specification |
|-----------|---------------|
| **Infrastructure** | Kubernetes Cluster (single node) |
| **Node Type** | s-4vcpu-8gb |
| **Node Count** | 2 (for HA testing) |
| **Database** | Managed PostgreSQL (db-s-2vcpu-4gb) |
| **Storage** | 100 GB SSD |
| **Redis** | 1 GB managed Redis |

**Staging Environment Purpose:**
- Production-like testing environment
- Integration testing with production data snapshots
- Performance testing with realistic load
- UAT (User Acceptance Testing)
- Pre-deployment validation

**Data Refresh Strategy:**
- Weekly refresh from production (anonymized)
- Manual refresh on demand for major releases
- Retention: 2 weeks of staging data

### 3.5 Production Server

#### 3.5.1 Production Kubernetes Cluster

| Attribute | Specification |
|-----------|---------------|
| **Cluster Type** | DigitalOcean Kubernetes (DOKS) |
| **Kubernetes Version** | 1.28.x |
| **Node Pool** | Production |
| **Node Size** | s-4vcpu-8gb |
| **Initial Nodes** | 3 |
| **Auto-scaling** | Enabled (3-8 nodes) |
| **High Availability** | Multi-node control plane |
| **Region** | SGP1 (Singapore) |
| **Availability Zones** | 3 |

**Production Pod Distribution:**

```
Node 1 (SGP1-1):
├── odoo-web-1 (2 CPU, 4 GB)
├── odoo-web-2 (2 CPU, 4 GB)
├── odoo-longpolling-1 (2 CPU, 4 GB)
└── redis-1 (1 CPU, 2 GB)

Node 2 (SGP1-2):
├── odoo-web-3 (2 CPU, 4 GB)
├── odoo-cron-1 (1 CPU, 2 GB)
├── odoo-queue-1 (2 CPU, 4 GB)
└── redis-2 (1 CPU, 2 GB)

Node 3 (SGP1-3):
├── odoo-longpolling-2 (2 CPU, 4 GB)
├── odoo-queue-2 (2 CPU, 4 GB)
├── monitoring-stack (1 CPU, 2 GB)
└── redis-3 (1 CPU, 2 GB)
```

#### 3.5.2 High Availability Configuration

| Component | HA Strategy | RTO | Notes |
|-----------|-------------|-----|-------|
| Application Pods | Multi-replica deployment | < 2 min | Self-healing via K8s |
| Database | Hot standby + auto-failover | < 5 min | Managed DB HA |
| Redis | Cluster mode (3 nodes) | < 1 min | Data replication |
| Load Balancer | Multiple Nginx instances | < 30 sec | Health-checked |
| Object Storage | Built-in redundancy | 0 | S3/Spaces HA |

### 3.6 Build Server (CI/CD)

#### 3.6.1 CI/CD Infrastructure

**GitHub Actions Self-Hosted Runners:**

| Attribute | Specification |
|-----------|---------------|
| **Runner Type** | Self-hosted on DigitalOcean |
| **Plan** | s-4vcpu-8gb |
| **Quantity** | 2 runners |
| **Operating System** | Ubuntu 22.04 LTS |
| **Docker** | Installed and configured |
| **Tools** | kubectl, helm, terraform, ansible |

**Jenkins Alternative (if selected):**

| Attribute | Specification |
|-----------|---------------|
| **Master Node** | s-2vcpu-4gb |
| **Agent Nodes** | 2 × s-4vcpu-8gb (auto-scaling) |
| **Storage** | 100 GB for artifacts |
| **Plugins** | Pipeline, Kubernetes, Docker, Git |

**CI/CD Pipeline Stages:**

```
1. Code Checkout & Lint
   └── Duration: 2-3 minutes

2. Build & Test
   ├── Build Docker image
   ├── Run unit tests
   └── Duration: 10-15 minutes

3. Security Scan
   ├── SAST (Static Analysis)
   ├── Dependency check
   └── Duration: 5-10 minutes

4. Deploy to Staging
   ├── Push to registry
   ├── Deploy to K8s
   └── Integration tests
   └── Duration: 5-8 minutes

5. Deploy to Production
   ├── Approval gate
   ├── Blue-green deployment
   └── Smoke tests
   └── Duration: 5-10 minutes

Total Pipeline Time: 25-45 minutes
```

---

## 4. NETWORK ARCHITECTURE

### 4.1 Network Topology

#### 4.1.1 VPC Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           VPC: 10.0.0.0/16                                  │
│                         (Smart Distribution ERP)                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                      Public Subnet: 10.0.1.0/24                     │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                 │   │
│  │  │   Nginx LB  │  │   Nginx LB  │  │   Bastion   │                 │   │
│  │  │   (Active)  │  │  (Standby)  │  │    Host     │                 │   │
│  │  │  10.0.1.10  │  │  10.0.1.11  │  │  10.0.1.20  │                 │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                 │   │
│  │        │                │                                           │   │
│  │        └────────────────┘                                           │   │
│  │                 │                                                   │   │
│  │                 ▼                                                   │   │
│  │         [Internet Gateway]                                          │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                              │                                              │
│                              ▼                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                   Application Subnet: 10.0.2.0/24                   │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                 │   │
│  │  │  K8s Node 1 │  │  K8s Node 2 │  │  K8s Node 3 │                 │   │
│  │  │  10.0.2.10  │  │  10.0.2.11  │  │  10.0.2.12  │                 │   │
│  │  │  (Odoo Pods)│  │  (Odoo Pods)│  │  (Odoo Pods)│                 │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                 │   │
│  │                                                                     │   │
│  │  ┌─────────────┐  ┌─────────────┐                                   │   │
│  │  │   CI/CD     │  │  Monitoring │                                   │   │
│  │  │   Runner 1  │  │   Stack     │                                   │   │
│  │  │  10.0.2.20  │  │  10.0.2.30  │                                   │   │
│  │  └─────────────┘  └─────────────┘                                   │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                              │                                              │
│                              ▼                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                     Database Subnet: 10.0.3.0/24                    │   │
│  │                    (Private, No Internet Access)                    │   │
│  │  ┌─────────────┐  ┌─────────────┐                                   │   │
│  │  │  PostgreSQL │  │  PostgreSQL │                                   │   │
│  │  │   Primary   │  │   Replica   │                                   │   │
│  │  │  10.0.3.10  │  │  10.0.3.11  │                                   │   │
│  │  └─────────────┘  └─────────────┘                                   │   │
│  │                                                                     │   │
│  │  ┌─────────────┐                                                    │   │
│  │  │  PgBouncer  │                                                    │   │
│  │  │  10.0.3.20  │                                                    │   │
│  │  │ (Connection │                                                    │   │
│  │  │   Pooling)  │                                                    │   │
│  │  └─────────────┘                                                    │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                              │                                              │
│                              ▼                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                      Cache Subnet: 10.0.4.0/24                      │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                 │   │
│  │  │   Redis     │  │   Redis     │  │   Redis     │                 │   │
│  │  │   Node 1    │  │   Node 2    │  │   Node 3    │                 │   │
│  │  │  10.0.4.10  │  │  10.0.4.11  │  │  10.0.4.12  │                 │   │
│  │  │  (Master)   │  │  (Replica)  │  │  (Replica)  │                 │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                 │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 4.1.2 Subnet Allocation

| Subnet | CIDR | Purpose | Available IPs |
|--------|------|---------|---------------|
| Public | 10.0.1.0/24 | Load balancers, bastion | 251 |
| Application | 10.0.2.0/24 | Kubernetes nodes, CI/CD | 251 |
| Database | 10.0.3.0/24 | PostgreSQL, PgBouncer | 251 |
| Cache | 10.0.4.0/24 | Redis cluster | 251 |
| Reserved | 10.0.5.0/24 | Future expansion | 251 |
| Reserved | 10.0.6.0/24 | Future expansion | 251 |

### 4.2 Firewall Rules

#### 4.2.1 DigitalOcean Cloud Firewall Configuration

**Firewall: odoo-web-firewall**

| Direction | Protocol | Port | Source/Dest | Action | Description |
|-----------|----------|------|-------------|--------|-------------|
| Inbound | TCP | 80 | 0.0.0.0/0 | Allow | HTTP traffic |
| Inbound | TCP | 443 | 0.0.0.0/0 | Allow | HTTPS traffic |
| Inbound | TCP | 22 | 10.0.1.20/32 | Allow | SSH from bastion only |
| Outbound | TCP | 5432 | 10.0.3.0/24 | Allow | PostgreSQL access |
| Outbound | TCP | 6379 | 10.0.4.0/24 | Allow | Redis access |
| Outbound | TCP | 443 | 0.0.0.0/0 | Allow | HTTPS outbound |
| Outbound | UDP | 53 | 0.0.0.0/0 | Allow | DNS |

**Firewall: odoo-db-firewall**

| Direction | Protocol | Port | Source/Dest | Action | Description |
|-----------|----------|------|-------------|--------|-------------|
| Inbound | TCP | 5432 | 10.0.2.0/24 | Allow | PostgreSQL from app subnet |
| Inbound | TCP | 5432 | 10.0.3.0/24 | Allow | Replication traffic |
| Inbound | TCP | 6432 | 10.0.2.0/24 | Allow | PgBouncer from app subnet |
| Inbound | TCP | 22 | 10.0.1.20/32 | Allow | SSH from bastion |
| Outbound | TCP | 5432 | 10.0.3.0/24 | Allow | Replication to standby |
| Outbound | TCP | 443 | 0.0.0.0/0 | Allow | Backup to S3 |

**Firewall: odoo-cache-firewall**

| Direction | Protocol | Port | Source/Dest | Action | Description |
|-----------|----------|------|-------------|--------|-------------|
| Inbound | TCP | 6379 | 10.0.2.0/24 | Allow | Redis from app subnet |
| Inbound | TCP | 16379-16381 | 10.0.4.0/24 | Allow | Cluster bus |
| Inbound | TCP | 22 | 10.0.1.20/32 | Allow | SSH from bastion |
| Outbound | All | All | 10.0.4.0/24 | Allow | Inter-cluster communication |

**Firewall: bastion-firewall**

| Direction | Protocol | Port | Source/Dest | Action | Description |
|-----------|----------|------|-------------|--------|-------------|
| Inbound | TCP | 22 | Admin IPs* | Allow | SSH from admin offices |
| Inbound | TCP | 1194 | Admin IPs* | Allow | OpenVPN access |
| Inbound | TCP | 943 | Admin IPs* | Allow | OpenVPN web UI |
| Outbound | TCP | 22 | 10.0.0.0/16 | Allow | SSH to all internal |
| Outbound | TCP | 5432 | 10.0.3.0/24 | Allow | DB admin access |
| Outbound | TCP | 6443 | 10.0.2.0/24 | Allow | K8s API access |

*Admin IPs to be specified: Office IP ranges, VPN client IPs

#### 4.2.2 UFW Configuration (Server-Level)

```bash
#!/bin/bash
# UFW Setup Script for Odoo Application Servers

# Reset UFW
ufw --force reset

# Default policies
ufw default deny incoming
ufw default allow outgoing

# Allow SSH (only from internal)
ufw allow from 10.0.1.0/24 to any port 22 proto tcp

# Allow HTTP/HTTPS from anywhere
ufw allow 80/tcp
ufw allow 443/tcp

# Allow Odoo longpolling (internal only)
ufw allow from 10.0.2.0/24 to any port 8072 proto tcp

# Allow Prometheus scraping (monitoring subnet)
ufw allow from 10.0.2.30/32 to any port 9100 proto tcp

# Enable UFW
ufw --force enable

# Show status
ufw status verbose
```

### 4.3 Load Balancer Configuration

#### 4.3.1 Nginx Load Balancer Setup

**Nginx Configuration (nginx.conf):**

```nginx
# Upstream configuration for Odoo web workers
upstream odoo_web {
    least_conn;
    server 10.0.2.10:8069 weight=5 max_fails=3 fail_timeout=30s;
    server 10.0.2.11:8069 weight=5 max_fails=3 fail_timeout=30s;
    server 10.0.2.12:8069 weight=5 max_fails=3 fail_timeout=30s;
    keepalive 64;
}

# Upstream for longpolling
upstream odoo_longpolling {
    least_conn;
    server 10.0.2.10:8072 weight=5 max_fails=3 fail_timeout=30s;
    server 10.0.2.11:8072 weight=5 max_fails=3 fail_timeout=30s;
    keepalive 64;
}

# HTTP to HTTPS redirect
server {
    listen 80;
    server_name erp.smartdistribution.lk;
    return 301 https://$server_name$request_uri;
}

# Main HTTPS server
server {
    listen 443 ssl http2;
    server_name erp.smartdistribution.lk;

    # SSL certificates
    ssl_certificate /etc/nginx/ssl/erp.smartdistribution.lk.crt;
    ssl_certificate_key /etc/nginx/ssl/erp.smartdistribution.lk.key;
    ssl_session_timeout 30m;
    ssl_session_cache shared:SSL:10m;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # Proxy settings
    proxy_read_timeout 720s;
    proxy_connect_timeout 720s;
    proxy_send_timeout 720s;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Real-IP $remote_addr;

    # Gzip compression
    gzip on;
    gzip_min_length 10240;
    gzip_types text/plain text/css text/xml text/javascript application/javascript application/xml+rss application/json;

    # Static files
    location ~* /web/static/ {
        proxy_pass http://odoo_web;
        proxy_cache_valid 200 60m;
        proxy_buffering on;
        expires 864000;
        proxy_cache_use_stale error timeout invalid_header updating;
    }

    # Longpolling
    location /longpolling {
        proxy_pass http://odoo_longpolling;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    # Main application
    location / {
        proxy_pass http://odoo_web;
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_redirect off;
    }

    # Health check endpoint
    location /health {
        access_log off;
        return 200 "healthy\n";
        add_header Content-Type text/plain;
    }
}

# Rate limiting zone
limit_req_zone $binary_remote_addr zone=odoo_limit:10m rate=10r/s;
limit_conn_zone $binary_remote_addr zone=addr:10m;
```

#### 4.3.2 Health Check Configuration

```nginx
# Health check for upstream servers
upstream odoo_web {
    zone upstream_odoo 64k;
    
    server 10.0.2.10:8069 weight=5;
    server 10.0.2.11:8069 weight=5;
    server 10.0.2.12:8069 weight=5;
    
    check interval=5000 rise=2 fall=3 timeout=3000 type=http;
    check_http_send "GET /health HTTP/1.0\r\n\r\n";
    check_http_expect_alive http_2xx http_3xx;
}
```

### 4.4 VPN Access

#### 4.4.1 OpenVPN Server Configuration

**Bastion Host Specifications:**

| Attribute | Specification |
|-----------|---------------|
| **Server Type** | DigitalOcean Droplet |
| **Plan** | s-2vcpu-4gb |
| **Role** | VPN Server + Jump Host |
| **Operating System** | Ubuntu 22.04 LTS |
| **VPN Software** | OpenVPN Access Server |
| **Max Clients** | 25 simultaneous |

**OpenVPN Configuration:**

```
# Server Configuration (/etc/openvpn/server.conf)

port 1194
proto udp
dev tun
ca ca.crt
cert server.crt
key server.key
dh dh.pem

topology subnet
server 10.8.0.0 255.255.255.0

# Push routes to internal network
push "route 10.0.0.0 255.255.0.0"

# DNS
push "dhcp-option DNS 8.8.8.8"
push "dhcp-option DNS 8.8.4.4"

# Client configuration directory
client-config-dir /etc/openvpn/ccd

# Security
tls-auth ta.key 0
cipher AES-256-GCM
auth SHA256

# Keepalive
keepalive 10 120

# Logging
status /var/log/openvpn/openvpn-status.log
verb 3

# Client-to-client (for admin collaboration)
client-to-client
```

**VPN Client Access Matrix:**

| User Role | Network Access | Allowed Ports | Purpose |
|-----------|---------------|---------------|---------|
| Infrastructure Admin | 10.0.0.0/16 | All | Full infrastructure access |
| Database Admin | 10.0.3.0/24 | 5432, 6432, 22 | Database management |
| Application Admin | 10.0.2.0/24 | 8069, 22, 6443 | Application management |
| Developer | 10.0.2.0/24 | 8069-8075 | Development access |
| Auditor | 10.0.2.0/24, 10.0.3.0/24 | Read-only DB | Audit access |

### 4.5 DDoS Protection

#### 4.5.1 CloudFlare Configuration

**DNS Configuration:**

| Record Type | Name | Value | Proxy Status |
|-------------|------|-------|--------------|
| A | erp | <LB_IP> | Proxied |
| A | api | <LB_IP> | Proxied |
| CNAME | www | erp.smartdistribution.lk | Proxied |

**CloudFlare Security Settings:**

| Setting | Value | Purpose |
|---------|-------|---------|
| Security Level | High | Challenge suspicious visitors |
| DDoS Protection | Standard | Automatic DDoS mitigation |
| Bot Fight Mode | On | Challenge automated traffic |
| Challenge Passage | 30 minutes | How long to trust visitors |
| Browser Integrity Check | On | Block malicious browsers |
| Rate Limiting | 100 req/min | Per-IP rate limiting |

**WAF Rules:**

```
# Rule 1: Block SQL Injection attempts
(http.request.uri.query contains "union select") or
(http.request.uri.query contains "drop table") or
(http.request.uri.query contains "--")
Action: Block

# Rule 2: Rate limit API endpoints
(http.request.uri.path contains "/api/") and
(http.request.uri.path contains "/json/")
Action: Rate limit (50 req/min)

# Rule 3: Block known bad bots
(http.user_agent contains "scrapy") or
(http.user_agent contains "nikto") or
(http.user_agent contains "sqlmap")
Action: Block
```

#### 4.5.2 Rate Limiting at Load Balancer

```nginx
# Rate limiting configuration
limit_req_zone $binary_remote_addr zone=api_limit:10m rate=50r/m;
limit_req_zone $binary_remote_addr zone=general_limit:10m rate=100r/m;

server {
    # General traffic
    location / {
        limit_req zone=general_limit burst=20 nodelay;
        proxy_pass http://odoo_web;
    }
    
    # API endpoints (stricter)
    location /api/ {
        limit_req zone=api_limit burst=10 nodelay;
        proxy_pass http://odoo_web;
    }
    
    # Webhook endpoints (allow higher)
    location /webhook/ {
        limit_req zone=general_limit burst=50 nodelay;
        proxy_pass http://odoo_web;
    }
}
```

---

## 5. ENVIRONMENT STRATEGY

### 5.1 Environment Overview

| Environment | Purpose | Data Source | Access Level | SLA |
|-------------|---------|-------------|--------------|-----|
| **Local** | Individual developer testing | Generated seed data | Developers only | Best effort |
| **Development** | Shared development, integration | Weekly prod snapshot | Development team | Business hours |
| **Staging** | Pre-production validation | Weekly prod snapshot | Dev + QA + Product | 99% uptime |
| **Pre-Production** | Final validation, training | Prod copy (go-live) | All stakeholders | 99.5% uptime |
| **Production** | Live business operations | Real transaction data | End users only | 99.5% uptime |

### 5.2 Local Development Environment

#### 5.2.1 Docker Compose Configuration

**Prerequisites:**
- Docker Engine 24.0+
- Docker Compose 2.20+
- 8 GB RAM minimum, 16 GB recommended
- 50 GB free disk space

**docker-compose.dev.yml:**

```yaml
version: '3.8'

services:
  odoo:
    image: odoo:19.0
    container_name: odoo_dev
    depends_on:
      - db
      - redis
    ports:
      - "8069:8069"
      - "8072:8072"  # Longpolling
    environment:
      - HOST=db
      - PORT=5432
      - USER=odoo
      - PASSWORD=myodoo
      - REDIS_HOST=redis
      - REDIS_PORT=6379
      - ODOO_RC=/etc/odoo/odoo.conf
    volumes:
      - ./odoo-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons
      - ./enterprise:/mnt/enterprise  # If applicable
    command: ["odoo", "--dev", "all"]
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 4G
        reservations:
          cpus: '1.0'
          memory: 2G
    networks:
      - odoo_network

  db:
    image: postgres:15-alpine
    container_name: odoo_db_dev
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=myodoo
      - POSTGRES_USER=odoo
      - PGDATA=/var/lib/postgresql/data/pgdata
    volumes:
      - ./postgres-data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 4G
    networks:
      - odoo_network

  redis:
    image: redis:7-alpine
    container_name: odoo_redis_dev
    ports:
      - "6379:6379"
    volumes:
      - ./redis-data:/data
    command: redis-server --appendonly yes
    networks:
      - odoo_network

  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: odoo_pgadmin
    environment:
      - PGADMIN_DEFAULT_EMAIL=admin@smartdistribution.lk
      - PGADMIN_DEFAULT_PASSWORD=admin
    ports:
      - "5050:80"
    depends_on:
      - db
    networks:
      - odoo_network

networks:
  odoo_network:
    driver: bridge
```

**Odoo Development Configuration (config/odoo.conf):**

```ini
[options]
; Basic settings
admin_passwd = admin
 db_host = db
 db_port = 5432
 db_user = odoo
 db_password = myodoo

; Development settings
 dev_mode = all
 log_level = debug
 log_handler = [':DEBUG']

; Performance
 workers = 0  ; Disable workers for development
 max_cron_threads = 1
 limit_time_cpu = 600
 limit_time_real = 1200

; Addons path
 addons_path = /mnt/extra-addons,/mnt/enterprise

; Session settings
 session_redis = true
 session_redis_host = redis
 session_redis_port = 6379

; Longpolling
 longpolling_port = 8072

; Debug
 debug_mode = True
```

#### 5.2.2 Development Environment Features

| Feature | Configuration | Purpose |
|---------|---------------|---------|
| Hot Reload | `--dev=all` | Auto-restart on code changes |
| Debug Mode | `debug_mode = True` | Detailed error pages |
| Database Manager | `list_db = True` | Web-based DB management |
| Log Level | `debug` | Verbose logging |
| No Workers | `workers = 0` | Single-process for debugging |
| pgAdmin | Port 5050 | Database GUI tool |

### 5.3 Shared Development Server

#### 5.3.1 Multi-Developer Setup

**Server Configuration:**
- DigitalOcean Droplet: s-4vcpu-8gb
- Docker Compose with multiple Odoo instances
- Port allocation per developer

**Port Allocation:**

| Developer | Odoo Port | DB Port | Instance Name |
|-----------|-----------|---------|---------------|
| Dev 1 | 8069 | 5432 | odoo_dev1 |
| Dev 2 | 8070 | 5433 | odoo_dev2 |
| Dev 3 | 8071 | 5434 | odoo_dev3 |
| Dev 4 | 8072 | 5435 | odoo_dev4 |
| Dev 5 | 8073 | 5436 | odoo_dev5 |

**Multi-Instance Docker Compose:**

```yaml
version: '3.8'

# Base configuration for all instances
x-odoo-base: &odoo-base
  image: odoo:19.0
  environment: &odoo-env
    - USER=odoo
    - PASSWORD=myodoo
  volumes:
    - /shared/addons:/mnt/extra-addons:ro
  command: ["odoo", "--dev", "all"]

x-db-base: &db-base
  image: postgres:15-alpine
  environment:
    - POSTGRES_USER=odoo
    - POSTGRES_PASSWORD=myodoo

services:
  # Developer 1 Instance
  odoo-dev1:
    <<: *odoo-base
    container_name: odoo-dev1
    ports:
      - "8069:8069"
    environment:
      <<: *odoo-env
      - HOST=db-dev1
      - PORT=5432
    depends_on:
      - db-dev1

  db-dev1:
    <<: *db-base
    container_name: db-dev1
    volumes:
      - db-data-dev1:/var/lib/postgresql/data

  # Developer 2 Instance
  odoo-dev2:
    <<: *odoo-base
    container_name: odoo-dev2
    ports:
      - "8070:8069"
    environment:
      <<: *odoo-env
      - HOST=db-dev2
      - PORT=5432
    depends_on:
      - db-dev2

  db-dev2:
    <<: *db-base
    container_name: db-dev2
    volumes:
      - db-data-dev2:/var/lib/postgresql/data

  # Continue pattern for dev3, dev4, dev5...

volumes:
  db-data-dev1:
  db-data-dev2:
```

### 5.4 Staging Environment

#### 5.4.1 Staging Infrastructure

**Kubernetes Configuration:**

```yaml
# staging-namespace.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: odoo-staging
  labels:
    environment: staging
    tier: pre-production
```

**Staging Odoo Deployment:**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-staging
  namespace: odoo-staging
spec:
  replicas: 2
  selector:
    matchLabels:
      app: odoo-staging
  template:
    metadata:
      labels:
        app: odoo-staging
    spec:
      containers:
      - name: odoo
        image: odoo:19.0
        ports:
        - containerPort: 8069
        env:
        - name: HOST
          value: "postgres-staging"
        - name: PORT
          value: "5432"
        - name: USER
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: username
        - name: PASSWORD
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: password
        resources:
          requests:
            memory: "2Gi"
            cpu: "1000m"
          limits:
            memory: "4Gi"
            cpu: "2000m"
```

**Staging Specifications:**

| Component | Specification | Notes |
|-----------|---------------|-------|
| Kubernetes Nodes | 2 × s-4vcpu-8gb | Production-like |
| Database | Managed DB, 2 vCPU, 4 GB RAM | Weekly refresh from prod |
| Redis | 1 GB managed instance | Session/cache |
| Object Storage | Separate bucket/container | Isolated from prod |
| Domain | staging.erp.smartdistribution.lk | SSL enabled |

### 5.5 Pre-Production Environment

#### 5.5.1 Pre-Production Purpose

The Pre-Production environment serves as:
- **Final Validation**: Last testing before production deployment
- **Training Environment**: End-user training with production-like data
- **Migration Testing**: Data migration validation
- **Disaster Recovery Testing**: DR procedure validation
- **Performance Baseline**: Establish performance benchmarks

#### 5.5.2 Pre-Production Specifications

| Component | Specification |
|-----------|---------------|
| Infrastructure | Identical to Production |
| Database | Copy of production (refreshed on demand) |
| Data Masking | PII anonymization applied |
| Access | Restricted to core team + trainers |
| Uptime SLA | 99.5% (same as production) |

### 5.6 Production Environment

#### 5.6.1 Production Architecture

**High-Availability Setup:**

| Component | Redundancy | Failover |
|-----------|------------|----------|
| Load Balancer | 2 Nginx instances | Automatic (keepalived) |
| Application Pods | 3+ replicas | Kubernetes self-healing |
| Database | 1 hot standby | Auto-failover (< 5 min) |
| Redis | 3-node cluster | Automatic promotion |
| Object Storage | Built-in (S3/Spaces) | N/A (managed) |

**Production Configuration Values:**

```yaml
# Production values
replicaCount: 5

resources:
  requests:
    memory: "2Gi"
    cpu: "1000m"
  limits:
    memory: "4Gi"
    cpu: "2000m"

autoscaling:
  enabled: true
  minReplicas: 5
  maxReplicas: 15
  targetCPUUtilizationPercentage: 70
  targetMemoryUtilizationPercentage: 80

podDisruptionBudget:
  enabled: true
  minAvailable: 3
```

### 5.7 Environment Promotion Strategy

#### 5.7.1 Promotion Pipeline

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│    Local    │────►│     Dev     │────►│   Staging   │────►│   Pre-Prod  │────►│  Production │
│  (Docker)   │     │  (Shared)   │     │  (K8s)      │     │  (K8s)      │     │  (K8s-HA)   │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
      │                   │                   │                   │                   │
      │                   │                   │                   │                   │
   Developer         Pull Request        Release           Final             Go-Live
   Testing           Review & Merge      Candidate         Validation        Deployment
```

#### 5.7.2 Promotion Gates

| From | To | Required Checks | Approvers |
|------|----|-----------------|-----------|
| Local | Dev | Code commit, lint pass | Developer |
| Dev | Staging | PR review, tests pass | Tech Lead |
| Staging | Pre-Prod | UAT sign-off, security scan | Product Owner |
| Pre-Prod | Production | Final approval, deployment window | Project Manager |

#### 5.7.3 Deployment Windows

| Environment | Deployment Window | Rollback Time |
|-------------|-------------------|---------------|
| Development | Any time | Immediate |
| Staging | Any time (business hours preferred) | Immediate |
| Pre-Production | Business hours | 30 minutes |
| Production | Maintenance window (Sat 2-6 AM) | 1 hour |

---

## 6. DATABASE INFRASTRUCTURE


### 6.1 PostgreSQL Master Server

#### 6.1.1 Primary Database Configuration

**DigitalOcean Managed Database Setup:**

```bash
# Create managed database cluster
doctl databases create smart-distribution-erp \
  --engine pg \
  --version 15 \
  --size db-s-4vcpu-8gb \
  --region sgp1 \
  --num-nodes 2 \
  --private-network-uuid <vpc-uuid>
```

**AWS RDS Alternative Setup:**

```bash
# Create RDS PostgreSQL instance
aws rds create-db-instance \
  --db-instance-identifier smart-distribution-erp \
  --db-instance-class db.t3.large \
  --engine postgres \
  --engine-version 15.4 \
  --allocated-storage 200 \
  --storage-type gp3 \
  --storage-encrypted \
  --master-username odoo_admin \
  --master-user-password <secure-password> \
  --vpc-security-group-ids <sg-id> \
  --db-subnet-group-name <subnet-group> \
  --multi-az \
  --backup-retention-period 7 \
  --preferred-backup-window "03:00-04:00" \
  --enable-performance-insights \
  --performance-insights-retention-period 7 \
  --enable-cloudwatch-logs-exports 'postgresql' \
  --region ap-southeast-1
```

#### 6.1.2 Performance Tuning

**PostgreSQL Configuration for Odoo:**

```sql
-- Memory settings (for 8GB RAM server)
ALTER SYSTEM SET shared_buffers = '2GB';
ALTER SYSTEM SET effective_cache_size = '6GB';
ALTER SYSTEM SET work_mem = '16MB';
ALTER SYSTEM SET maintenance_work_mem = '512MB';

-- Connection settings
ALTER SYSTEM SET max_connections = 200;
ALTER SYSTEM SET max_parallel_workers_per_gather = 2;
ALTER SYSTEM SET max_parallel_workers = 4;
ALTER SYSTEM SET max_worker_processes = 8;

-- WAL settings
ALTER SYSTEM SET wal_level = 'replica';
ALTER SYSTEM SET max_wal_size = '2GB';
ALTER SYSTEM SET min_wal_size = '512MB';
ALTER SYSTEM SET wal_keep_size = '1GB';
ALTER SYSTEM SET checkpoint_completion_target = 0.9;

-- Query planning
ALTER SYSTEM SET random_page_cost = 1.1;  -- SSD storage
ALTER SYSTEM SET effective_io_concurrency = 200;
ALTER SYSTEM SET default_statistics_target = 100;

-- Autovacuum tuning
ALTER SYSTEM SET autovacuum_max_workers = 4;
ALTER SYSTEM SET autovacuum_naptime = '30s';
ALTER SYSTEM SET autovacuum_vacuum_scale_factor = 0.1;
ALTER SYSTEM SET autovacuum_analyze_scale_factor = 0.05;

-- Logging
ALTER SYSTEM SET log_min_duration_statement = 1000;
ALTER SYSTEM SET log_checkpoints = on;
ALTER SYSTEM SET log_connections = on;
ALTER SYSTEM SET log_disconnections = on;
ALTER SYSTEM SET log_lock_waits = on;
ALTER SYSTEM SET log_temp_files = 0;
ALTER SYSTEM SET log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h ';
ALTER SYSTEM SET log_rotation_age = '1d';
ALTER SYSTEM SET log_rotation_size = '100MB';

-- Apply changes
SELECT pg_reload_conf();
```

#### 6.1.3 Odoo-Specific Database Configuration

**Database Creation Script:**

```sql
-- Create Odoo database user
CREATE USER odoo WITH PASSWORD 'secure_password' CREATEDB;

-- Grant privileges
ALTER USER odoo WITH SUPERUSER;

-- Create database with proper encoding
CREATE DATABASE smart_distribution_erp
    WITH OWNER = odoo
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.UTF-8'
    LC_CTYPE = 'en_US.UTF-8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

-- Enable required extensions
\c smart_distribution_erp;

CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS unaccent;

-- Create unaccent function for Odoo
CREATE OR REPLACE FUNCTION immutable_unaccent(text)
RETURNS text AS $$
    SELECT unaccent($1)
$$ LANGUAGE SQL IMMUTABLE;

-- Optimize for Odoo workload
ALTER DATABASE smart_distribution_erp SET standard_conforming_strings = off;
```

### 6.2 Replication Setup

#### 6.2.1 Streaming Replication Configuration

**Primary Server Configuration:**

```ini
# postgresql.conf on primary
wal_level = replica
max_wal_senders = 10
max_replication_slots = 10
wal_keep_size = 1GB
hot_standby = on
wal_log_hints = on

# Connection settings
listen_addresses = '*'
max_connections = 200
```

```bash
# pg_hba.conf on primary
# TYPE  DATABASE        USER            ADDRESS                 METHOD

# Local connections
local   all             all                                     scram-sha-256
host    all             all             127.0.0.1/32            scram-sha-256
host    all             all             ::1/128                 scram-sha-256

# Replication connections
host    replication     replicator      10.0.3.0/24             scram-sha-256

# Application connections
host    all             odoo            10.0.2.0/24             scram-sha-256
host    all             odoo            10.0.3.0/24             scram-sha-256
```

**Replica Server Configuration:**

```bash
# Recovery configuration (PostgreSQL 15+)
# postgresql.auto.conf on replica
cat >> /var/lib/postgresql/data/postgresql.auto.conf << EOF
primary_conninfo = 'host=10.0.3.10 port=5432 user=replicator password=<password> application_name=replica1'
restore_command = 'cp /var/lib/postgresql/wal/%f %p'
recovery_target_timeline = 'latest'
hot_standby = on
EOF

# Create standby signal file
touch /var/lib/postgresql/data/standby.signal
```

#### 6.2.2 Replication Monitoring

```sql
-- On primary: Check replication status
SELECT 
    client_addr,
    state,
    sent_lsn,
    write_lsn,
    flush_lsn,
    replay_lsn,
    pg_size_pretty(pg_wal_lsn_diff(sent_lsn, replay_lsn)) as replication_lag
FROM pg_stat_replication;

-- On replica: Check replication lag
SELECT 
    extract(epoch from (now() - pg_last_xact_replay_timestamp())) as lag_seconds,
    pg_last_wal_receive_lsn() as receive_lsn,
    pg_last_wal_replay_lsn() as replay_lsn,
    pg_is_wal_replay_paused() as is_paused;
```

**Replication Health Check Script:**

```bash
#!/bin/bash
# replication-check.sh

PRIMARY_HOST="10.0.3.10"
REPLICA_HOST="10.0.3.11"
LAG_THRESHOLD=300  # 5 minutes in seconds

# Check replication lag
LAG=$(psql -h $REPLICA_HOST -U postgres -t -c "
    SELECT EXTRACT(EPOCH FROM (NOW() - pg_last_xact_replay_timestamp()))::INTEGER;
")

if [ "$LAG" -gt "$LAG_THRESHOLD" ]; then
    echo "WARNING: Replication lag is ${LAG} seconds (threshold: ${LAG_THRESHOLD})"
    # Send alert
    exit 1
else
    echo "OK: Replication lag is ${LAG} seconds"
    exit 0
fi
```

### 6.3 Backup Server

#### 6.3.1 pgBackRest Configuration

**Installation:**

```bash
# Install pgBackRest
sudo apt-get update
sudo apt-get install -y pgbackrest

# Create backup directories
sudo mkdir -p /var/lib/pgbackrest
sudo mkdir -p /var/log/pgbackrest
sudo mkdir -p /var/spool/pgbackrest

# Set permissions
sudo chown -R postgres:postgres /var/lib/pgbackrest
sudo chown -R postgres:postgres /var/log/pgbackrest
sudo chmod 750 /var/lib/pgbackrest
```

**pgBackRest Configuration (pgbackrest.conf):**

```ini
[global]
repo1-path=/var/lib/pgbackrest
repo1-retention-full=4
repo1-retention-diff=7
repo1-retention-archive-type=diff
repo1-retention-archive=2

# S3 backup repository (cross-region)
repo2-type=s3
repo2-s3-region=ap-southeast-1
repo2-s3-bucket=smart-distribution-backups
repo2-s3-key=<access-key>
repo2-s3-key-secret=<secret-key>
repo2-path=/pgbackrest
repo2-retention-full=12

# General settings
process-max=4
log-level-console=info
log-level-file=debug
start-fast=y
delta=y

# Compression
compress-type=zst
compress-level=6

[smart-distribution-erp]
pg1-path=/var/lib/postgresql/15/main
pg1-host=10.0.3.10
pg1-host-user=postgres
pg2-path=/var/lib/postgresql/15/main
pg2-host=10.0.3.11
pg2-host-user=postgres
```

#### 6.3.2 Backup Strategy

| Backup Type | Frequency | Retention | Storage Location |
|-------------|-----------|-----------|------------------|
| Full Backup | Weekly (Sunday 2 AM) | 4 weeks | Local + S3 |
| Differential | Daily (2 AM) | 7 days | Local + S3 |
| WAL Archiving | Continuous | 2 diff cycles | Local + S3 |
| Transaction Log | Continuous | 7 days | Local |

**Backup Automation (Crontab):**

```bash
# /etc/cron.d/pgbackrest
# Full backup every Sunday at 2 AM
0 2 * * 0 postgres pgbackrest --stanza=smart-distribution-erp backup --type=full

# Differential backup daily at 2 AM (except Sunday)
0 2 * * 1-6 postgres pgbackrest --stanza=smart-distribution-erp backup --type=diff

# Check backup integrity daily at 6 AM
0 6 * * * postgres pgbackrest --stanza=smart-distribution-erp check

# Sync to S3 every 4 hours
0 */4 * * * postgres pgbackrest --stanza=smart-distribution-erp archive-push-async
```

#### 6.3.3 Point-in-Time Recovery (PITR)

**Recovery Procedure:**

```bash
#!/bin/bash
# pitr-recovery.sh

RECOVERY_TIME="$1"  # Format: "2026-02-03 14:30:00"
TARGET_DB="$2"      # Target database name

# Stop PostgreSQL
sudo systemctl stop postgresql

# Clear data directory
sudo rm -rf /var/lib/postgresql/15/main/*

# Restore from backup
sudo -u postgres pgbackrest --stanza=smart-distribution-erp \
    --delta \
    --target="${RECOVERY_TIME}" \
    --target-action=promote \
    restore

# Start PostgreSQL
sudo systemctl start postgresql

# Verify recovery
psql -c "SELECT pg_is_in_recovery();"
```

### 6.4 Database Sizing and Capacity Planning

#### 6.4.1 Current Sizing

**Initial Database Size:**

| Component | Size | Growth Rate/Year |
|-----------|------|------------------|
| Base Schema | 500 MB | +50 MB |
| Transaction Data | 20 GB | +15 GB |
| Attachment Metadata | 2 GB | +1 GB |
| Audit Logs | 10 GB | +5 GB |
| Indexes | 8 GB | +5 GB |
| **Total Initial** | **~40 GB** | **+26 GB/year** |

#### 6.4.2 Five-Year Projection

| Year | Database Size | Storage Required | IOPS Required |
|------|---------------|------------------|---------------|
| Year 1 | 40 GB | 100 GB | 3,000 |
| Year 2 | 66 GB | 150 GB | 4,000 |
| Year 3 | 92 GB | 200 GB | 5,000 |
| Year 4 | 118 GB | 250 GB | 6,000 |
| Year 5 | 144 GB | 300 GB | 7,500 |

#### 6.4.3 Connection Pool Sizing

**Connection Requirements:**

| Source | Connections | Notes |
|--------|-------------|-------|
| Odoo Web Workers | 60 | 5 workers × 3 pods × 4 connections each |
| Odoo Cron Jobs | 8 | 4 concurrent cron workers |
| Odoo Queue Jobs | 16 | 4 queue workers × 4 connections |
| Administrative | 8 | PgBouncer, monitoring, backups |
| Buffer | 20 | Peak load handling |
| **Total** | **112** | Rounded to **150** for safety |

### 6.5 Connection Pooling

#### 6.5.1 PgBouncer Configuration

**Installation:**

```bash
sudo apt-get update
sudo apt-get install -y pgbouncer
```

**pgbouncer.ini:**

```ini
[databases]
smart_distribution_erp = host=10.0.3.10 port=5432 dbname=smart_distribution_erp

[pgbouncer]
listen_port = 6432
listen_addr = 0.0.0.0
auth_type = hba
auth_file = /etc/pgbouncer/userlist.txt
auth_hba_file = /etc/pgbouncer/pg_hba.conf

# Pool settings
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 50
min_pool_size = 10
reserve_pool_size = 10
reserve_pool_timeout = 3

# Connection limits
max_db_connections = 150
max_user_connections = 150

# Timeouts
server_idle_timeout = 600
server_lifetime = 3600
server_connect_timeout = 15
query_wait_timeout = 120
client_idle_timeout = 0
client_login_timeout = 60

# Logging
logfile = /var/log/pgbouncer/pgbouncer.log
pidfile = /var/run/pgbouncer/pgbouncer.pid
verbose = 0

# Admin console
admin_users = odoo_admin
stats_users = odoo_stats
```

**User List (userlist.txt):**

```
"odoo" "SCRAM-SHA-256$<hash>"
"odoo_admin" "SCRAM-SHA-256$<hash>"
"replicator" "SCRAM-SHA-256$<hash>"
```

#### 6.5.2 Odoo Configuration for PgBouncer

```ini
[options]
; Use PgBouncer port
db_port = 6432

; Connection pooling settings
db_maxconn = 64

; Disable prepared statements (required for transaction pooling)
db_sslmode = disable
```

### 6.6 Database Monitoring

#### 6.6.1 Query Performance Monitoring

**Slow Query Log Analysis:**

```sql
-- Enable slow query logging
ALTER SYSTEM SET log_min_duration_statement = 1000;  -- 1 second
SELECT pg_reload_conf();

-- Query to find slow queries
SELECT 
    query,
    calls,
    total_exec_time,
    mean_exec_time,
    max_exec_time,
    rows,
    100.0 * shared_blks_hit / nullif(shared_blks_hit + shared_blks_read, 0) AS hit_percent
FROM pg_stat_statements
WHERE mean_exec_time > 1000  -- queries taking > 1 second on average
ORDER BY mean_exec_time DESC
LIMIT 20;
```

**Query Performance Dashboard Query:**

```sql
-- Top queries by total time
SELECT 
    substring(query, 1, 100) as query_preview,
    calls,
    round(total_exec_time::numeric, 2) as total_time_ms,
    round(mean_exec_time::numeric, 2) as avg_time_ms,
    round(stddev_exec_time::numeric, 2) as stddev_time_ms,
    rows as total_rows
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 10;
```

#### 6.6.2 Database Health Checks

```bash
#!/bin/bash
# db-health-check.sh

DB_HOST="10.0.3.10"
DB_NAME="smart_distribution_erp"
DB_USER="odoo"

# Check connection
echo "Checking database connection..."
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "SELECT 1;" > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✓ Database connection OK"
else
    echo "✗ Database connection FAILED"
    exit 1
fi

# Check replication lag (if replica exists)
echo "Checking replication lag..."
LAG=$(psql -h $DB_HOST -U $DB_USER -d $DB_NAME -t -c "
    SELECT CASE 
        WHEN pg_last_xact_replay_timestamp() IS NULL THEN 0
        ELSE EXTRACT(EPOCH FROM (NOW() - pg_last_xact_replay_timestamp()))::INTEGER
    END;
" 2>/dev/null)

if [ -n "$LAG" ] && [ "$LAG" -lt 300 ]; then
    echo "✓ Replication lag OK (${LAG}s)"
else
    echo "⚠ Replication lag HIGH (${LAG}s)"
fi

# Check connection count
echo "Checking connection count..."
CONNECTIONS=$(psql -h $DB_HOST -U $DB_USER -d $DB_NAME -t -c "
    SELECT count(*) FROM pg_stat_activity;
")
echo "  Active connections: $CONNECTIONS"

# Check database size
echo "Checking database size..."
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "
    SELECT pg_size_pretty(pg_database_size('$DB_NAME'));
"

# Check table bloat
echo "Checking table bloat..."
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "
    SELECT schemaname, tablename, 
           pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
    FROM pg_tables 
    WHERE schemaname NOT IN ('pg_catalog', 'information_schema')
    ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC
    LIMIT 10;
"
```

---

## 7. DOCKER AND KUBERNETES ARCHITECTURE

### 7.1 Docker Container Strategy

#### 7.1.1 Container Image Design

**Odoo Container Structure:**

```dockerfile
# Dockerfile.odoo
FROM odoo:19.0

LABEL maintainer="Smart Distribution IT Team"
LABEL version="1.0"

# Switch to root for system modifications
USER root

# Install additional dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    python3-dev \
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
    libpq-dev \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages
COPY requirements.txt /tmp/
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt

# Create custom addons directory
RUN mkdir -p /mnt/extra-addons && chown -R odoo:odoo /mnt/extra-addons

# Copy custom configuration
COPY ./config/odoo.conf /etc/odoo/

# Copy entrypoint script
COPY ./entrypoint.sh /
RUN chmod +x /entrypoint.sh

# Switch back to odoo user
USER odoo

# Set volumes
VOLUME ["/var/lib/odoo", "/mnt/extra-addons"]

# Expose Odoo services
EXPOSE 8069 8072

# Set entrypoint
ENTRYPOINT ["/entrypoint.sh"]
CMD ["odoo"]
```

**requirements.txt:**

```
# Additional Python packages for Odoo
redis==5.0.1
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
requests==2.31.0
urllib3==2.1.0

# Performance
psycopg2-binary==2.9.9
gevent==23.9.1
greenlet==3.0.1

# Monitoring
prometheus-client==0.19.0
```

#### 7.1.2 Custom Entrypoint Script

```bash
#!/bin/bash
# entrypoint.sh

set -e

# Wait for PostgreSQL
echo "Waiting for PostgreSQL..."
while ! nc -z $HOST $PORT; do
  sleep 0.1
done
echo "PostgreSQL started"

# Wait for Redis (if configured)
if [ -n "$REDIS_HOST" ]; then
    echo "Waiting for Redis..."
    while ! nc -z $REDIS_HOST $REDIS_PORT; do
      sleep 0.1
    done
    echo "Redis started"
fi

# Perform database migrations (optional)
if [ "$RUN_MIGRATIONS" = "true" ]; then
    echo "Running database migrations..."
    odoo -u all -d $DB_NAME --stop-after-init
fi

# Execute main command
exec "$@"
```

### 7.2 Docker Compose for Development

#### 7.2.1 Complete Development Stack

```yaml
version: '3.8'

services:
  odoo:
    build:
      context: .
      dockerfile: Dockerfile.odoo
    container_name: odoo_dev
    depends_on:
      - db
      - redis
    ports:
      - "8069:8069"
      - "8072:8072"
    environment:
      - HOST=db
      - PORT=5432
      - USER=odoo
      - PASSWORD=myodoo
      - REDIS_HOST=redis
      - REDIS_PORT=6379
      - DB_NAME=smart_distribution_dev
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo:ro
      - ./addons:/mnt/extra-addons:rw
      - ./enterprise:/mnt/enterprise:ro
    command: ["odoo", "--dev", "all", "-d", "smart_distribution_dev"]
    networks:
      - odoo_network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8069/web/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  db:
    image: postgres:15-alpine
    container_name: odoo_db_dev
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=myodoo
      - POSTGRES_USER=odoo
      - PGDATA=/var/lib/postgresql/data/pgdata
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    networks:
      - odoo_network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    container_name: odoo_redis_dev
    command: redis-server --appendonly yes --maxmemory 256mb --maxmemory-policy allkeys-lru
    volumes:
      - redis-data:/data
    ports:
      - "6379:6379"
    networks:
      - odoo_network
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 5

  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: odoo_pgadmin
    environment:
      - PGADMIN_DEFAULT_EMAIL=admin@smartdistribution.lk
      - PGADMIN_DEFAULT_PASSWORD=admin
      - PGADMIN_CONFIG_SERVER_MODE=False
    ports:
      - "5050:80"
    depends_on:
      - db
    networks:
      - odoo_network

  mailhog:
    image: mailhog/mailhog:latest
    container_name: odoo_mailhog
    ports:
      - "1025:1025"  # SMTP
      - "8025:8025"  # Web UI
    networks:
      - odoo_network

networks:
  odoo_network:
    driver: bridge

volumes:
  odoo-web-data:
  odoo-db-data:
  redis-data:
```

### 7.3 Kubernetes Cluster Setup

#### 7.3.1 DigitalOcean Kubernetes (DOKS) Creation

```bash
# Create Kubernetes cluster
doctl kubernetes cluster create smart-distribution-erp \
  --version 1.28.2-do.0 \
  --region sgp1 \
  --node-pool "name=primary;size=s-4vcpu-8gb;count=3;auto-scale=true;min-nodes=3;max-nodes=8" \
  --maintenance-window "saturday=02:00" \
  --ha=true \
  --vpc-uuid <vpc-uuid>

# Save kubeconfig
doctl kubernetes cluster kubeconfig save smart-distribution-erp

# Verify cluster
kubectl get nodes
```

#### 7.3.2 Cluster Configuration

**Namespaces:**

```yaml
# namespaces.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: odoo-production
  labels:
    environment: production
    app: odoo
---
apiVersion: v1
kind: Namespace
metadata:
  name: odoo-staging
  labels:
    environment: staging
    app: odoo
---
apiVersion: v1
kind: Namespace
metadata:
  name: monitoring
  labels:
    purpose: monitoring
---
apiVersion: v1
kind: Namespace
metadata:
  name: ingress-nginx
  labels:
    purpose: ingress
```

**Resource Quotas:**

```yaml
# resource-quotas.yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: odoo-production-quota
  namespace: odoo-production
spec:
  hard:
    requests.cpu: "20"
    requests.memory: 40Gi
    limits.cpu: "40"
    limits.memory: 80Gi
    persistentvolumeclaims: "10"
    services.loadbalancers: "2"
---
apiVersion: v1
kind: LimitRange
metadata:
  name: odoo-production-limits
  namespace: odoo-production
spec:
  limits:
  - default:
      cpu: "1000m"
      memory: "2Gi"
    defaultRequest:
      cpu: "500m"
      memory: "1Gi"
    type: Container
```

### 7.4 Pod Configuration

#### 7.4.1 Odoo Web Deployment

```yaml
# odoo-web-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web
  namespace: odoo-production
  labels:
    app: odoo
    component: web
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 2
      maxUnavailable: 1
  selector:
    matchLabels:
      app: odoo
      component: web
  template:
    metadata:
      labels:
        app: odoo
        component: web
    spec:
      affinity:
        podAntiAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
          - weight: 100
            podAffinityTerm:
              labelSelector:
                matchExpressions:
                - key: component
                  operator: In
                  values:
                  - web
              topologyKey: kubernetes.io/hostname
      containers:
      - name: odoo
        image: registry.digitalocean.com/smart-distribution/odoo:19.0-latest
        imagePullPolicy: Always
        ports:
        - containerPort: 8069
          name: http
          protocol: TCP
        env:
        - name: HOST
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: host
        - name: PORT
          value: "6432"  # PgBouncer port
        - name: USER
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: username
        - name: PASSWORD
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: password
        - name: DB_NAME
          value: "smart_distribution_erp"
        - name: REDIS_HOST
          value: "redis-cluster"
        - name: REDIS_PORT
          value: "6379"
        resources:
          requests:
            memory: "2Gi"
            cpu: "1000m"
          limits:
            memory: "4Gi"
            cpu: "2000m"
        livenessProbe:
          httpGet:
            path: /web/health
            port: 8069
          initialDelaySeconds: 60
          periodSeconds: 30
          timeoutSeconds: 5
          failureThreshold: 3
        readinessProbe:
          httpGet:
            path: /web/health
            port: 8069
          initialDelaySeconds: 30
          periodSeconds: 10
          timeoutSeconds: 5
          failureThreshold: 3
        volumeMounts:
        - name: odoo-data
          mountPath: /var/lib/odoo
        - name: odoo-config
          mountPath: /etc/odoo
          readOnly: true
        - name: extra-addons
          mountPath: /mnt/extra-addons
          readOnly: true
      volumes:
      - name: odoo-data
        persistentVolumeClaim:
          claimName: odoo-data-pvc
      - name: odoo-config
        configMap:
          name: odoo-config
      - name: extra-addons
        persistentVolumeClaim:
          claimName: odoo-addons-pvc
      imagePullSecrets:
      - name: registry-credentials
```

#### 7.4.2 Horizontal Pod Autoscaler

```yaml
# odoo-hpa.yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: odoo-web-hpa
  namespace: odoo-production
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: odoo-web
  minReplicas: 5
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
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
      - type: Percent
        value: 10
        periodSeconds: 60
    scaleUp:
      stabilizationWindowSeconds: 0
      policies:
      - type: Percent
        value: 100
        periodSeconds: 15
      - type: Pods
        value: 4
        periodSeconds: 15
      selectPolicy: Max
```

### 7.5 Service Mesh

#### 7.5.1 Istio Installation (Optional)

```bash
# Install Istio
istioctl install --set profile=default -y

# Enable sidecar injection for namespace
kubectl label namespace odoo-production istio-injection=enabled

# Deploy Istio gateway
kubectl apply -f - <<EOF
apiVersion: networking.istio.io/v1beta1
kind: Gateway
metadata:
  name: odoo-gateway
  namespace: odoo-production
spec:
  selector:
    istio: ingressgateway
  servers:
  - port:
      number: 80
      name: http
      protocol: HTTP
    hosts:
    - "erp.smartdistribution.lk"
    tls:
      httpsRedirect: true
  - port:
      number: 443
      name: https
      protocol: HTTPS
    tls:
      mode: SIMPLE
      credentialName: odoo-tls-secret
    hosts:
    - "erp.smartdistribution.lk"
EOF
```

### 7.6 Ingress Configuration

#### 7.6.1 Nginx Ingress Controller

```bash
# Install Nginx Ingress Controller
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.8.2/deploy/static/provider/do/deploy.yaml

# Wait for ingress controller
kubectl wait --namespace ingress-nginx \
  --for=condition=ready pod \
  --selector=app.kubernetes.io/component=controller \
  --timeout=120s
```

#### 7.6.2 Ingress Resource

```yaml
# odoo-ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: odoo-ingress
  namespace: odoo-production
  annotations:
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
    nginx.ingress.kubernetes.io/proxy-body-size: "100m"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "600"
    nginx.ingress.kubernetes.io/proxy-send-timeout: "600"
    nginx.ingress.kubernetes.io/proxy-connect-timeout: "600"
    nginx.ingress.kubernetes.io/rewrite-target: /
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
    nginx.ingress.kubernetes.io/rate-limit: "100"
    nginx.ingress.kubernetes.io/rate-limit-window: "1m"
spec:
  ingressClassName: nginx
  tls:
  - hosts:
    - erp.smartdistribution.lk
    secretName: odoo-tls-secret
  rules:
  - host: erp.smartdistribution.lk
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

## 8. STORAGE ARCHITECTURE

### 8.1 File Storage

#### 8.1.1 Object Storage Configuration

**DigitalOcean Spaces:**

```bash
# Create Spaces bucket
doctl spaces create smart-distribution-erp-filestore \
  --region sgp1 \
  --acl private

# Create API keys for application access
doctl spaces keys create odoo-filestore-access \
  --name "Odoo Filestore Access"
```

**AWS S3 Alternative:**

```bash
# Create S3 bucket
aws s3 mb s3://smart-distribution-erp-filestore \
  --region ap-southeast-1

# Enable versioning
aws s3api put-bucket-versioning \
  --bucket smart-distribution-erp-filestore \
  --versioning-configuration Status=Enabled

# Enable encryption
aws s3api put-bucket-encryption \
  --bucket smart-distribution-erp-filestore \
  --server-side-encryption-configuration '{
    "Rules": [{
      "ApplyServerSideEncryptionByDefault": {
        "SSEAlgorithm": "AES256"
      }
    }]
  }'
```

#### 8.1.2 Odoo Filestore Integration

**Odoo Configuration for S3:**

```python
# addons/base_attachment_object_storage/models/ir_attachment.py
# Using ir_attachment_url or similar module

import boto3
from odoo import models, fields, api

class IrAttachment(models.Model):
    _inherit = 'ir.attachment'
    
    def _get_s3_client(self):
        return boto3.client(
            's3',
            endpoint_url='https://sgp1.digitaloceanspaces.com',
            aws_access_key_id=os.environ.get('SPACES_ACCESS_KEY'),
            aws_secret_access_key=os.environ.get('SPACES_SECRET_KEY'),
            region_name='sgp1'
        )
    
    def _file_write(self, value, checksum):
        # Store large files in S3
        if len(value) > 10 * 1024 * 1024:  # 10MB threshold
            return self._store_in_s3(value, checksum)
        return super()._file_write(value, checksum)
```

**Environment Variables:**

```bash
# S3/Spaces Configuration
export SPACES_ACCESS_KEY=<your-access-key>
export SPACES_SECRET_KEY=<your-secret-key>
export SPACES_BUCKET=smart-distribution-erp-filestore
export SPACES_ENDPOINT=https://sgp1.digitaloceanspaces.com
export SPACES_REGION=sgp1

# Filestore threshold (store files > 10MB in S3)
export IR_ATTACHMENT_STORAGE_THRESHOLD=10485760
```

### 8.2 Database Storage

#### 8.2.1 Volume Configuration

**DigitalOcean Block Storage:**

| Volume | Size | Type | Mounted On | Purpose |
|--------|------|------|------------|---------|
| pg-data-primary | 200 GB | SSD | /var/lib/postgresql | Primary database |
| pg-data-replica | 200 GB | SSD | /var/lib/postgresql | Replica database |
| pg-wal | 100 GB | SSD | /var/lib/postgresql/wal | WAL archives |
| k8s-pvc-data | 500 GB | SSD | /mnt/k8s-pvc | Kubernetes PVCs |

**Kubernetes Persistent Volume:**

```yaml
# odoo-pv.yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: odoo-data-pv
spec:
  capacity:
    storage: 100Gi
  accessModes:
    - ReadWriteMany
  persistentVolumeReclaimPolicy: Retain
  storageClassName: do-block-storage
  csi:
    driver: dobs.csi.digitalocean.com
    fsType: ext4
    volumeHandle: <volume-id>
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: odoo-data-pvc
  namespace: odoo-production
spec:
  accessModes:
    - ReadWriteMany
  resources:
    requests:
      storage: 100Gi
  storageClassName: do-block-storage
```

### 8.3 Backup Storage

#### 8.3.1 Backup Retention Policy

| Backup Type | Local Retention | S3 Retention | Compression |
|-------------|-----------------|--------------|-------------|
| Full Weekly | 4 weeks | 12 weeks | zstd |
| Differential Daily | 7 days | 30 days | zstd |
| WAL Archives | 2 days | 7 days | zstd |
| Filestore | 7 days | 30 days | gzip |

#### 8.3.2 Cross-Region Replication

```bash
# Configure cross-region replication for S3
aws s3api put-bucket-replication \
  --bucket smart-distribution-erp-filestore \
  --replication-configuration '{
    "Rules": [{
      "ID": "FilestoreReplication",
      "Status": "Enabled",
      "Priority": 1,
      "DeleteMarkerReplication": { "Status": "Disabled" },
      "Filter": { "Prefix": "" },
      "Destination": {
        "Bucket": "arn:aws:s3:::smart-distribution-erp-filestore-dr",
        "StorageClass": "STANDARD_IA"
      }
    }]
  }'
```

### 8.4 Log Storage

#### 8.4.1 Log Retention Configuration

| Log Type | Retention | Storage | Total Size |
|----------|-----------|---------|------------|
| Application Logs | 30 days | Loki | 50 GB |
| Database Logs | 90 days | S3 | 20 GB |
| Access Logs | 90 days | S3 | 30 GB |
| Audit Logs | 7 years | S3 ( Glacier) | 100 GB |
| System Logs | 30 days | Loki | 20 GB |

**Loki Retention Configuration:**

```yaml
# loki-config.yaml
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

schema_config:
  configs:
    - from: 2020-10-24
      store: boltdb-shipper
      object_store: filesystem
      schema: v11
      index:
        prefix: index_
        period: 24h

storage_config:
  boltdb_shipper:
    active_index_directory: /tmp/loki/boltdb-shipper-active
    cache_location: /tmp/loki/boltdb-shipper-cache
    cache_ttl: 24h
    shared_store: filesystem
  filesystem:
    directory: /tmp/loki/chunks

compactor:
  working_directory: /tmp/loki/boltdb-shipper-compactor
  shared_store: filesystem
  retention_enabled: true
  retention_delete_delay: 2h
  retention_delete_worker_count: 150

limits_config:
  retention_period: 720h  # 30 days
  reject_old_samples: true
  reject_old_samples_max_age: 168h
  ingestion_rate_mb: 10
  ingestion_burst_size_mb: 20
```

### 8.5 Storage Growth Projections

#### 8.5.1 Five-Year Capacity Planning

| Year | Database | Filestore | Backups | Logs | Total |
|------|----------|-----------|---------|------|-------|
| Year 1 | 100 GB | 100 GB | 200 GB | 50 GB | 450 GB |
| Year 2 | 150 GB | 200 GB | 300 GB | 80 GB | 730 GB |
| Year 3 | 200 GB | 350 GB | 400 GB | 120 GB | 1.07 TB |
| Year 4 | 250 GB | 550 GB | 500 GB | 170 GB | 1.47 TB |
| Year 5 | 300 GB | 800 GB | 600 GB | 230 GB | 1.93 TB |

#### 8.5.2 Cost Projections

| Year | Storage Cost (Monthly) | Growth |
|------|------------------------|--------|
| Year 1 | $50 | Baseline |
| Year 2 | $85 | +70% |
| Year 3 | $130 | +53% |
| Year 4 | $180 | +38% |
| Year 5 | $240 | +33% |

---

## 9. MONITORING AND LOGGING INFRASTRUCTURE

### 9.1 Application Monitoring

#### 9.1.1 Prometheus Configuration

**Installation via Helm:**

```bash
# Add Prometheus Helm repository
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# Install Prometheus
helm install prometheus prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  --create-namespace \
  --set prometheus.prometheusSpec.retention=30d \
  --set prometheus.prometheusSpec.storageSpec.volumeClaimTemplate.spec.resources.requests.storage=100Gi
```

**Custom Prometheus Rules:**

```yaml
# odoo-prometheus-rules.yaml
apiVersion: monitoring.coreos.com/v1
kind: PrometheusRule
metadata:
  name: odoo-alerts
  namespace: monitoring
spec:
  groups:
  - name: odoo.rules
    rules:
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
        summary: "High error rate detected in Odoo"
        description: "Error rate is {{ $value | humanizePercentage }} for the last 5 minutes"
    
    - alert: OdooHighResponseTime
      expr: |
        histogram_quantile(0.95, 
          sum(rate(odoo_http_request_duration_seconds_bucket[5m])) by (le)
        ) > 2
      for: 5m
      labels:
        severity: warning
      annotations:
        summary: "Odoo response time is high"
        description: "95th percentile response time is {{ $value }}s"
    
    - alert: OdooDatabaseConnectionsHigh
      expr: |
        odoo_database_connections / odoo_database_max_connections > 0.8
      for: 5m
      labels:
        severity: warning
      annotations:
        summary: "Database connection pool near limit"
        description: "{{ $value | humanizePercentage }} of database connections are in use"
```

#### 9.1.2 Odoo Metrics Export

**Prometheus Metrics Endpoint:**

```python
# addons/prometheus_metrics/controllers/main.py
from odoo import http
from odoo.http import request
from prometheus_client import generate_latest, Counter, Histogram, Gauge

# Define metrics
HTTP_REQUESTS = Counter(
    'odoo_http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status']
)

HTTP_DURATION = Histogram(
    'odoo_http_request_duration_seconds',
    'HTTP request duration',
    ['method', 'endpoint']
)

DB_CONNECTIONS = Gauge(
    'odoo_database_connections',
    'Current database connections'
)

class PrometheusController(http.Controller):
    @http.route('/metrics', type='http', auth='none', methods=['GET'])
    def metrics(self):
        # Update dynamic metrics
        self._update_db_metrics()
        
        # Generate Prometheus format output
        data = generate_latest()
        return request.make_response(
            data,
            headers=[('Content-Type', 'text/plain')]
        )
    
    def _update_db_metrics(self):
        # Get current database connections
        request.cr.execute("""
            SELECT count(*) FROM pg_stat_activity 
            WHERE datname = current_database()
        """)
        count = request.cr.fetchone()[0]
        DB_CONNECTIONS.set(count)
```

### 9.2 Log Aggregation

#### 9.2.1 Loki Installation

```bash
# Install Loki via Helm
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update

helm install loki grafana/loki-stack \
  --namespace monitoring \
  --set promtail.enabled=true \
  --set grafana.enabled=false \
  --set prometheus.enabled=false \
  --set loki.persistence.enabled=true \
  --set loki.persistence.size=100Gi
```

#### 9.2.2 Promtail Configuration

```yaml
# promtail-config.yaml
server:
  http_listen_port: 9080
  grpc_listen_port: 0

positions:
  filename: /tmp/positions.yaml

clients:
  - url: http://loki:3100/loki/api/v1/push

scrape_configs:
  # Odoo application logs
  - job_name: odoo-logs
    static_configs:
      - targets:
          - localhost
        labels:
          job: odoo
          __path__: /var/log/odoo/*.log
    pipeline_stages:
      - regex:
          expression: '^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3}) (?P<level>\w+) (?P<module>\S+) (?P<message>.*)$'
      - timestamp:
          source: timestamp
          format: "2006-01-02 15:04:05,000"
      - labels:
          level:
          module:

  # PostgreSQL logs
  - job_name: postgres-logs
    static_configs:
      - targets:
          - localhost
        labels:
          job: postgresql
          __path__: /var/log/postgresql/*.log

  # System logs
  - job_name: system-logs
    static_configs:
      - targets:
          - localhost
        labels:
          job: system
          __path__: /var/log/syslog
```

### 9.3 Alerting Infrastructure

#### 9.3.1 AlertManager Configuration

```yaml
# alertmanager-config.yaml
global:
  smtp_smarthost: 'smtp.gmail.com:587'
  smtp_from: 'alerts@smartdistribution.lk'
  smtp_auth_username: 'alerts@smartdistribution.lk'
  smtp_auth_password: '<app-password>'
  slack_api_url: '<slack-webhook-url>'

templates:
- '/etc/alertmanager/templates/*.tmpl'

route:
  receiver: 'default-receiver'
  group_by: ['alertname', 'severity']
  group_wait: 10s
  group_interval: 5m
  repeat_interval: 4h
  routes:
  - match:
      severity: critical
    receiver: 'critical-alerts'
    continue: true
  - match:
      severity: warning
    receiver: 'warning-alerts'
    continue: true

receivers:
- name: 'default-receiver'
  email_configs:
  - to: 'it-team@smartdistribution.lk'
    subject: '[Odoo Alert] {{ .GroupLabels.alertname }}'
    body: |
      {{ range .Alerts }}
      Alert: {{ .Annotations.summary }}
      Description: {{ .Annotations.description }}
      {{ end }}

- name: 'critical-alerts'
  email_configs:
  - to: 'it-manager@smartdistribution.lk'
    subject: '[CRITICAL] Odoo Alert - Immediate Attention Required'
  slack_configs:
  - channel: '#critical-alerts'
    title: 'Critical Odoo Alert'
    text: '{{ range .Alerts }}{{ .Annotations.summary }}{{ end }}'
  pagerduty_configs:
  - service_key: '<pagerduty-key>'
    description: '{{ .GroupLabels.alertname }}'

- name: 'warning-alerts'
  email_configs:
  - to: 'it-team@smartdistribution.lk'
  slack_configs:
  - channel: '#monitoring-alerts'
    title: 'Odoo Warning'
```

#### 9.3.2 Critical Alerts

| Alert Name | Condition | Severity | Response Time |
|------------|-----------|----------|---------------|
| OdooDown | No response for 2 min | Critical | 5 minutes |
| DatabaseDown | PostgreSQL unreachable | Critical | 5 minutes |
| HighErrorRate | > 5% error rate | Critical | 15 minutes |
| DiskSpaceLow | < 10% free space | Warning | 30 minutes |
| HighMemoryUsage | > 90% memory | Warning | 30 minutes |
| HighCPUUsage | > 85% CPU for 10 min | Warning | 30 minutes |
| BackupFailed | No backup in 25 hours | Critical | 1 hour |
| ReplicationLag | > 5 minutes lag | Warning | 30 minutes |

### 9.4 Error Tracking

#### 9.4.1 Sentry Integration

```bash
# Install Sentry via Helm
helm repo add sentry https://sentry-kubernetes.github.io/charts
helm install sentry sentry/sentry \
  --namespace monitoring \
  --set postgresql.enabled=false \
  --set externalPostgresql.host=postgres.monitoring.svc.cluster.local \
  --set externalPostgresql.port=5432 \
  --set externalPostgresql.database=sentry \
  --set externalPostgresql.username=sentry \
  --set externalPostgresql.password=<password>
```

**Odoo Sentry Integration:**

```python
# addons/sentry_integration/models/ir_http.py
import sentry_sdk
from sentry_sdk.integrations.wsgi import SentryWsgiMiddleware
from odoo import models

class IrHttp(models.AbstractModel):
    _inherit = 'ir.http'
    
    @classmethod
    def _dispatch(cls, endpoint):
        # Initialize Sentry on first request
        if not sentry_sdk.hub.Hub.current.client:
            sentry_sdk.init(
                dsn="<sentry-dsn>",
                environment="production",
                release="odoo-19.0-1.0.0",
                traces_sample_rate=0.1,
                profiles_sample_rate=0.1,
            )
        
        try:
            return super()._dispatch(endpoint)
        except Exception as e:
            sentry_sdk.capture_exception(e)
            raise
```

### 9.5 Uptime Monitoring

#### 9.5.1 External Monitoring

**UptimeRobot Configuration:**

| Monitor | URL | Interval | Alert Contacts |
|---------|-----|----------|----------------|
| ERP Main | https://erp.smartdistribution.lk | 60 seconds | Email, SMS |
| API Health | https://erp.smartdistribution.lk/api/health | 60 seconds | Email |
| Database Health | https://erp.smartdistribution.lk/web/database/selector | 5 minutes | Email |
| File Upload | Custom probe | 5 minutes | Email |

**Pingdom Alternative:**

```bash
# Pingdom API setup
curl -X POST https://api.pingdom.com/api/3.1/checks \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Odoo ERP",
    "type": "http",
    "host": "erp.smartdistribution.lk",
    "url": "/web/login",
    "port": 443,
    "encryption": true,
    "resolution": 1,
    "sendtoemail": true,
    "sendtosms": true
  }'
```

### 9.6 Dashboard Configuration

#### 9.6.1 Grafana Dashboards

**Key Dashboards:**

| Dashboard | Panels | Refresh Rate |
|-----------|--------|--------------|
| Odoo Overview | Requests, errors, response time | 30s |
| Database Performance | Connections, queries, locks | 30s |
| Infrastructure | CPU, memory, disk, network | 10s |
| Business Metrics | Orders, invoices, users online | 1m |
| Error Analysis | Sentry errors, logs | 1m |

**Odoo Overview Dashboard JSON (excerpt):**

```json
{
  "dashboard": {
    "title": "Odoo ERP Overview",
    "panels": [
      {
        "title": "Requests per Second",
        "type": "graph",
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
            "expr": "sum(rate(odoo_http_requests_total{status=~\"5..\"}[5m])) / sum(rate(odoo_http_requests_total[5m]))",
            "legendFormat": "Error Rate"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "thresholds": {
              "steps": [
                {"color": "green", "value": 0},
                {"color": "yellow", "value": 0.01},
                {"color": "red", "value": 0.05}
              ]
            }
          }
        }
      },
      {
        "title": "Response Time (95th percentile)",
        "type": "graph",
        "targets": [
          {
            "expr": "histogram_quantile(0.95, sum(rate(odoo_http_request_duration_seconds_bucket[5m])) by (le))",
            "legendFormat": "p95 Response Time"
          }
        ]
      },
      {
        "title": "Active Users",
        "type": "stat",
        "targets": [
          {
            "expr": "odoo_active_users",
            "legendFormat": "Active Users"
          }
        ]
      }
    ]
  }
}
```

---

## 10. DISASTER RECOVERY INFRASTRUCTURE

### 10.1 Backup Sites

#### 10.1.1 Disaster Recovery Region

| Component | Primary Region | DR Region | Failover Type |
|-----------|---------------|-----------|---------------|
| Application | DO SGP1 | AWS ap-southeast-1 | Active-Passive |
| Database | DO SGP1 | AWS ap-southeast-1 | Hot Standby |
| File Storage | DO Spaces | AWS S3 | Cross-region replication |
| Backups | DO SGP1 | AWS S3 | Automated sync |

#### 10.1.2 DR Infrastructure in AWS

```bash
# Create VPC in DR region
aws ec2 create-vpc \
  --cidr-block 172.16.0.0/16 \
  --region ap-southeast-1 \
  --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=odoo-dr-vpc}]'

# Create subnets
aws ec2 create-subnet \
  --vpc-id <vpc-id> \
  --cidr-block 172.16.1.0/24 \
  --availability-zone ap-southeast-1a \
  --region ap-southeast-1

# Create RDS read replica in DR region
aws rds create-db-instance-read-replica \
  --db-instance-identifier smart-distribution-erp-dr \
  --source-db-instance-identifier arn:aws:rds:ap-southeast-1:<account>:db:smart-distribution-erp \
  --region ap-southeast-1
```

### 10.2 Data Replication

#### 10.2.1 Database Replication

**Streaming Replication to DR:**

```bash
# Configure WAL shipping to S3 for cross-region recovery
# pgbackrest archive-push configuration
cat >> /etc/pgbackrest/pgbackrest.conf << EOF
[global:archive-push]
compress-type=zst
process-max=4

[global:archive-get]
process-max=4
EOF

# Set up continuous WAL archiving to S3
archive_command = 'pgbackrest --stanza=smart-distribution-erp archive-push %p'
```

#### 10.2.2 Filestore Replication

```bash
# Sync filestore to DR bucket
aws s3 sync \
  s3://smart-distribution-erp-filestore \
  s3://smart-distribution-erp-filestore-dr \
  --region ap-southeast-1

# Set up S3 event notification for real-time sync
aws s3api put-bucket-notification-configuration \
  --bucket smart-distribution-erp-filestore \
  --notification-configuration '{
    "LambdaFunctionConfigurations": [{
      "Id": "FilestoreReplication",
      "LambdaFunctionArn": "arn:aws:lambda:...",
      "Events": ["s3:ObjectCreated:*", "s3:ObjectRemoved:*"]
    }]
  }'
```

### 10.3 Failover Procedures

#### 10.3.1 Automated Failover (Database)

```bash
#!/bin/bash
# automated-failover.sh

PRIMARY_HOST="10.0.3.10"
REPLICA_HOST="10.0.3.11"
HEALTH_CHECK_URL="https://erp.smartdistribution.lk/health"

# Check primary health
if ! curl -sf $HEALTH_CHECK_URL > /dev/null; then
    echo "Primary appears unhealthy, checking database..."
    
    # Check database connectivity
    if ! pg_isready -h $PRIMARY_HOST -p 5432 > /dev/null 2>&1; then
        echo "Primary database is down! Initiating failover..."
        
        # Promote replica
        ssh postgres@$REPLICA_HOST "pg_ctl promote -D /var/lib/postgresql/15/main"
        
        # Update load balancer configuration
        sed -i "s/$PRIMARY_HOST/$REPLICA_HOST/g" /etc/nginx/upstream.conf
        nginx -s reload
        
        # Send alerts
        curl -X POST <slack-webhook> -d '{"text":"Database failover initiated!"}'
        
        echo "Failover complete. Replica is now primary."
    fi
fi
```

#### 10.3.2 Manual DR Activation

```bash
#!/bin/bash
# dr-activation.sh

DR_REGION="ap-southeast-1"
DATE_SUFFIX=$(date +%Y%m%d-%H%M%S)

echo "=== DISASTER RECOVERY ACTIVATION ==="
echo "Timestamp: $DATE_SUFFIX"
echo ""

# 1. Promote RDS read replica to standalone
echo "Step 1: Promoting RDS read replica..."
aws rds promote-read-replica \
  --db-instance-identifier smart-distribution-erp-dr \
  --region $DR_REGION

# Wait for promotion
aws rds wait db-instance-available \
  --db-instance-identifier smart-distribution-erp-dr \
  --region $DR_REGION

# 2. Update Route53 DNS
echo "Step 2: Updating DNS..."
aws route53 change-resource-record-sets \
  --hosted-zone-id <zone-id> \
  --change-batch '{
    "Changes": [{
      "Action": "UPSERT",
      "ResourceRecordSet": {
        "Name": "erp.smartdistribution.lk",
        "Type": "A",
        "TTL": 60,
        "ResourceRecords": [{"Value": "<dr-load-balancer-ip>"}]
      }
    }]
  }'

# 3. Deploy application to DR region
echo "Step 3: Deploying application..."
kubectl config use-context dr-cluster
helm upgrade --install odoo ./odoo-chart \
  --namespace odoo-production \
  --values values-dr.yaml

# 4. Verify DR deployment
echo "Step 4: Verifying deployment..."
kubectl rollout status deployment/odoo-web -n odoo-production

echo "=== DR ACTIVATION COMPLETE ==="
echo "Update DNS TTL back to normal after stabilization"
```

### 10.4 Recovery Time Objective (RTO)

#### 10.4.1 RTO Breakdown

| Phase | Automated | Manual | Target |
|-------|-----------|--------|--------|
| Detection | 2 min | 5 min | 2 min |
| Decision | 1 min | 5 min | 1 min |
| Database Failover | 3 min | 10 min | 3 min |
| Application Startup | 2 min | 5 min | 2 min |
| DNS Propagation | 5 min | 5 min | 5 min |
| Verification | 2 min | 5 min | 2 min |
| **Total** | **15 min** | **35 min** | **15 min (Target: 4 hours)** |

**RTO Achievement:** The 15-minute automated failover is well within the 4-hour RTO requirement, providing significant buffer time for complex scenarios.

### 10.5 Recovery Point Objective (RPO)

#### 10.5.1 RPO Strategy

| Data Type | Backup Frequency | RPO Achieved |
|-----------|-----------------|--------------|
| Database Transactions | Continuous (WAL) | < 5 minutes |
| Filestore Changes | Real-time replication | < 1 minute |
| Configuration | On-change (Git) | < 1 minute |
| Application Code | On-deployment | < 1 day |

**RPO Achievement:** The continuous WAL archiving and real-time filestore replication achieve an effective RPO of < 5 minutes, significantly better than the 24-hour requirement.

#### 10.5.2 Backup Verification

```bash
#!/bin/bash
# backup-verification.sh

# Run weekly backup verification
BACKUP_STANZA="smart-distribution-erp"
VERIFY_DATE=$(date +%Y%m%d)

# 1. Verify backup integrity
echo "Verifying backup integrity..."
pgbackrest --stanza=$BACKUP_STANZA verify

# 2. Test restore to temporary instance
echo "Testing restore procedure..."
pgbackrest --stanza=$BACKUP_STANZA \
  --delta \
  --target="$(date -d '1 day ago' '+%Y-%m-%d %H:%M:%S')" \
  --target-action=promote \
  --pg1-path=/tmp/verify-restore \
  restore

# 3. Verify data consistency
echo "Verifying restored data..."
psql -h /tmp -U postgres -d smart_distribution_erp -c "SELECT COUNT(*) FROM res_users;"

# 4. Cleanup
rm -rf /tmp/verify-restore

echo "Backup verification complete for $VERIFY_DATE"
```

---

## 11. SECURITY INFRASTRUCTURE

### 11.1 Network Security

#### 11.1.1 VPC Security Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         VPC: 10.0.0.0/16                                │
│                      (Network ACL: Default Deny)                        │
├─────────────────────────────────────────────────────────────────────────┤
│  Public Subnet (10.0.1.0/24)                                            │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                                  │
│  │  NACL   │  │  NACL   │  │  NACL   │                                  │
│  │Allow:   │  │Allow:   │  │Allow:   │                                  │
│  │80,443   │  │80,443   │  │22 (VPN) │                                  │
│  │Deny: All│  │Deny: All│  │Deny: All│                                  │
│  └────┬────┘  └────┬────┘  └────┬────┘                                  │
│       │            │            │                                       │
│  ┌────▼────┐  ┌────▼────┐  ┌────▼────┐                                  │
│  │Load Bal │  │Load Bal │  │ Bastion │                                  │
│  │  SecGrp │  │  SecGrp │  │  Host   │                                  │
│  └─────────┘  └─────────┘  └─────────┘                                  │
├─────────────────────────────────────────────────────────────────────────┤
│  Private Subnet - App (10.0.2.0/24)                                     │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                                  │
│  │  NACL   │  │  NACL   │  │  NACL   │                                  │
│  │Allow:   │  │Allow:   │  │Allow:   │                                  │
│  │Intra-VPC│  │Intra-VPC│  │Intra-VPC│                                  │
│  │Deny: In │  │Deny: In │  │Deny: In │                                  │
│  │ternet   │  │ternet   │  │ternet   │                                  │
│  └────┬────┘  └────┬────┘  └────┬────┘                                  │
│       │            │            │                                       │
│  ┌────▼────┐  ┌────▼────┐  ┌────▼────┐                                  │
│  │  K8s    │  │  K8s    │  │  K8s    │                                  │
│  │  Node   │  │  Node   │  │  Node   │                                  │
│  │  SecGrp │  │  SecGrp │  │  SecGrp │                                  │
│  └─────────┘  └─────────┘  └─────────┘                                  │
├─────────────────────────────────────────────────────────────────────────┤
│  Private Subnet - DB (10.0.3.0/24)                                      │
│  ┌─────────┐  ┌─────────┐                                               │
│  │  NACL   │  │  NACL   │                                               │
│  │Allow:   │  │Allow:   │                                               │
│  │DB Port  │  │DB Port  │                                               │
│  │(App sub)│  │(Repl)   │                                               │
│  │Deny: All│  │Deny: All│                                               │
│  │other    │  │other    │                                               │
│  └────┬────┘  └────┬────┘                                               │
│       │            │                                                    │
│  ┌────▼────┐  ┌────▼────┐                                               │
│  │Primary  │  │Replica  │                                               │
│  │   DB    │  │   DB    │                                               │
│  │ SecGrp  │  │ SecGrp  │                                               │
│  └─────────┘  └─────────┘                                               │
└─────────────────────────────────────────────────────────────────────────┘
```

#### 11.1.2 Security Groups Configuration

**Load Balancer Security Group:**

| Type | Protocol | Port Range | Source | Description |
|------|----------|------------|--------|-------------|
| Inbound | TCP | 80 | 0.0.0.0/0 | HTTP traffic |
| Inbound | TCP | 443 | 0.0.0.0/0 | HTTPS traffic |
| Outbound | All | All | 10.0.2.0/24 | To application servers |

**Application Server Security Group:**

| Type | Protocol | Port Range | Source | Description |
|------|----------|------------|--------|-------------|
| Inbound | TCP | 8069 | 10.0.1.0/24 | From load balancers |
| Inbound | TCP | 22 | 10.0.1.20/32 | SSH from bastion |
| Outbound | TCP | 5432 | 10.0.3.0/24 | To database |
| Outbound | TCP | 6379 | 10.0.4.0/24 | To Redis |
| Outbound | TCP | 443 | 0.0.0.0/0 | HTTPS outbound |

**Database Security Group:**

| Type | Protocol | Port Range | Source | Description |
|------|----------|------------|--------|-------------|
| Inbound | TCP | 5432 | 10.0.2.0/24 | From application servers |
| Inbound | TCP | 5432 | 10.0.3.0/24 | Replication traffic |
| Inbound | TCP | 22 | 10.0.1.20/32 | SSH from bastion |
| Outbound | TCP | 443 | 0.0.0.0/0 | Backup to S3 |

### 11.2 Identity and Access Management

#### 11.2.1 DigitalOcean IAM

**Team Structure:**

| Role | Permissions | Members |
|------|-------------|---------|
| Owner | Full access | 1 (CTO) |
| Admin | Manage all resources | 2 (IT Manager, Lead Dev) |
| Developer | Manage dev/staging | 5 (Dev team) |
| Billing | View only + billing | 1 (Finance) |
| Read Only | View resources | 2 (Auditors) |

**API Token Management:**

```bash
# Create scoped API tokens
doctl auth init

# Token for CI/CD (limited scope)
doctl account api-key create \
  --name "cicd-deployment" \
  --scopes "kubernetes:read,kubernetes:write,registry:read,registry:write"

# Token for monitoring (read-only)
doctl account api-key create \
  --name "monitoring-readonly" \
  --scopes "droplet:read,kubernetes:read,database:read"
```

#### 11.2.2 Server Access Control

**SSH Key Management:**

```bash
# Create user accounts
for user in admin1 admin2 developer1 developer2; do
    sudo useradd -m -s /bin/bash $user
    sudo mkdir -p /home/$user/.ssh
    sudo chmod 700 /home/$user/.ssh
done

# Add authorized keys from vault
sudo cat /vault/ssh/admin1.pub >> /home/admin1/.ssh/authorized_keys
sudo cat /vault/ssh/admin2.pub >> /home/admin2/.ssh/authorized_keys

# Set permissions
for user in admin1 admin2 developer1 developer2; do
    sudo chmod 600 /home/$user/.ssh/authorized_keys
    sudo chown -R $user:$user /home/$user/.ssh
done

# Configure sudo access
echo "admin1 ALL=(ALL) NOPASSWD:ALL" | sudo tee /etc/sudoers.d/admin1
echo "admin2 ALL=(ALL) NOPASSWD:ALL" | sudo tee /etc/sudoers.d/admin2
echo "developer1 ALL=(ALL) /usr/bin/systemctl restart odoo" | sudo tee /etc/sudoers.d/developer1
```

### 11.3 Secrets Management

#### 11.3.1 HashiCorp Vault Setup

```bash
# Install Vault
helm repo add hashicorp https://helm.releases.hashicorp.com
helm install vault hashicorp/vault \
  --namespace vault \
  --create-namespace \
  --set "server.dev.enabled=true"

# Initialize Vault
kubectl exec -it vault-0 -n vault -- vault operator init

# Enable KV secrets engine
kubectl exec -it vault-0 -n vault -- vault secrets enable -path=secret kv-v2

# Store Odoo secrets
kubectl exec -it vault-0 -n vault -- vault kv put secret/odoo/production \
  db_password="<secure-password>" \
  admin_password="<admin-password>" \
  smtp_password="<smtp-password>" \
  spaces_access_key="<access-key>" \
  spaces_secret_key="<secret-key>"
```

#### 11.3.2 Kubernetes Secrets Integration

```yaml
# External Secrets Operator configuration
apiVersion: external-secrets.io/v1beta1
kind: ExternalSecret
metadata:
  name: odoo-db-credentials
  namespace: odoo-production
spec:
  refreshInterval: 1h
  secretStoreRef:
    kind: ClusterSecretStore
    name: vault-backend
  target:
    name: db-credentials
    creationPolicy: Owner
  data:
  - secretKey: username
    remoteRef:
      key: secret/odoo/production
      property: db_username
  - secretKey: password
    remoteRef:
      key: secret/odoo/production
      property: db_password
  - secretKey: host
    remoteRef:
      key: secret/odoo/production
      property: db_host
```

### 11.4 Encryption Infrastructure

#### 11.4.1 Data at Rest Encryption

| Component | Encryption Method | Key Management |
|-----------|-------------------|----------------|
| Database | AES-256 | Managed by DigitalOcean/AWS |
| File Storage | AES-256 | S3-managed keys |
| Backups | AES-256 | Customer-managed keys |
| Kubernetes Secrets | AES-256 (etcd) | Kubernetes native |
| Application Logs | None (Loki) | - |

#### 11.4.2 Data in Transit Encryption

**TLS Configuration:**

```bash
# Install cert-manager
helm install cert-manager jetstack/cert-manager \
  --namespace cert-manager \
  --create-namespace \
  --set installCRDs=true

# Create Let's Encrypt issuer
cat <<EOF | kubectl apply -f -
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    server: https://acme-v02.api.letsencrypt.org/directory
    email: admin@smartdistribution.lk
    privateKeySecretRef:
      name: letsencrypt-prod
    solvers:
    - http01:
        ingress:
          class: nginx
EOF
```

**Certificate Configuration:**

```yaml
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: odoo-tls
  namespace: odoo-production
spec:
  secretName: odoo-tls-secret
  issuerRef:
    name: letsencrypt-prod
    kind: ClusterIssuer
  dnsNames:
  - erp.smartdistribution.lk
  - www.erp.smartdistribution.lk
  - api.smartdistribution.lk
```

#### 11.4.3 Internal Service Encryption

**Istio mTLS (if deployed):**

```yaml
apiVersion: security.istio.io/v1beta1
kind: PeerAuthentication
metadata:
  name: odoo-mtls
  namespace: odoo-production
spec:
  mtls:
    mode: STRICT
---
apiVersion: networking.istio.io/v1beta1
kind: DestinationRule
metadata:
  name: odoo-mtls
  namespace: odoo-production
spec:
  host: "*.odoo-production.svc.cluster.local"
  trafficPolicy:
    tls:
      mode: ISTIO_MUTUAL
```

---

## 12. CAPACITY PLANNING

### 12.1 Current Capacity Requirements

#### 12.1.1 User Load Analysis

| Metric | Current | Peak | Notes |
|--------|---------|------|-------|
| Total Users | 60 | - | Initial rollout |
| Concurrent Users | 30 | 45 | 50% of total |
| Average Session Duration | 4 hours | - | Business hours |
| Requests/User/Hour | 120 | 200 | Average browsing |
| Peak Hours | 9 AM - 5 PM | - | Business hours |

#### 12.1.2 Transaction Volume

| Transaction Type | Daily | Monthly | Yearly |
|------------------|-------|---------|--------|
| Sales Orders | 150 | 3,300 | 40,000 |
| Purchase Orders | 80 | 1,800 | 22,000 |
| Invoices | 180 | 4,000 | 48,000 |
| Inventory Moves | 400 | 9,000 | 108,000 |
| Accounting Entries | 600 | 13,000 | 156,000 |
| **Total** | **1,410** | **31,100** | **374,000** |

### 12.2 Growth Projections

#### 12.2.1 Three-Year Growth Plan

| Year | Users | Concurrent | Transactions/Day | Infrastructure Scale |
|------|-------|------------|------------------|---------------------|
| Year 1 | 60 | 30 | 1,410 | Baseline (3 nodes) |
| Year 2 | 80 | 45 | 2,000 | Scale up (4 nodes) |
| Year 3 | 100 | 60 | 2,800 | Scale out (6 nodes) |

#### 12.2.2 Resource Growth Requirements

| Resource | Year 1 | Year 2 | Year 3 |
|----------|--------|--------|--------|
| Kubernetes Nodes | 3 | 4 | 6 |
| vCPUs | 12 | 16 | 24 |
| RAM (GB) | 24 | 32 | 48 |
| Database (GB) | 100 | 150 | 200 |
| Filestore (GB) | 100 | 250 | 500 |
| Bandwidth (TB/mo) | 0.5 | 1.0 | 2.0 |

### 12.3 Scaling Triggers

#### 12.3.1 Horizontal Pod Autoscaler Triggers

| Metric | Scale Up | Scale Down | Target |
|--------|----------|------------|--------|
| CPU Utilization | > 70% for 5 min | < 30% for 10 min | 70% |
| Memory Utilization | > 80% for 5 min | < 40% for 10 min | 80% |
| Request Rate | > 100 req/s | < 50 req/s | 5 pods minimum |
| Error Rate | > 1% | - | Alert only |

#### 12.3.2 Node Scaling Triggers

| Condition | Action | Timeline |
|-----------|--------|----------|
| Pod scheduling failures | Add 1 node | Immediate |
| Node CPU > 80% average | Add 2 nodes | 1 week |
| Node memory > 85% average | Add 2 nodes | 1 week |
| Disk usage > 80% | Add storage | 1 week |

### 12.4 Cost Projections

#### 12.4.1 Monthly Infrastructure Costs

**Production Environment:**

| Component | Specification | Monthly Cost (USD) |
|-----------|---------------|-------------------|
| Kubernetes Nodes | 3 × s-4vcpu-8gb | $144 |
| Load Balancer | 1 LB | $12 |
| Managed Database | db-s-4vcpu-8gb | $120 |
| Database Standby | db-s-4vcpu-8gb | $60 |
| Managed Redis | 2 GB | $30 |
| Block Storage | 300 GB | $30 |
| Object Storage | 200 GB | $10 |
| Bandwidth | 1 TB | $10 |
| **Production Total** | | **$416** |

**Staging Environment:**

| Component | Specification | Monthly Cost (USD) |
|-----------|---------------|-------------------|
| Kubernetes Nodes | 2 × s-4vcpu-8gb | $96 |
| Load Balancer | Shared | $0 |
| Managed Database | db-s-2vcpu-4gb | $60 |
| Block Storage | 150 GB | $15 |
| Object Storage | 50 GB | $2.50 |
| **Staging Total** | | **$173.50** |

**Development Environment:**

| Component | Specification | Monthly Cost (USD) |
|-----------|---------------|-------------------|
| Shared Server | s-4vcpu-8gb | $48 |
| Managed Database | db-s-1vcpu-1gb | $15 |
| Object Storage | 20 GB | $1 |
| **Development Total** | | **$64** |

**Monitoring & Tools:**

| Component | Monthly Cost (USD) |
|-----------|-------------------|
| Monitoring Server | $24 |
| Sentry (SaaS) | $26 |
| UptimeRobot | $15 |
| Vault/Secrets | $15 |
| **Monitoring Total** | **$80** |

**Total Monthly Cost: $733.50**

#### 12.4.2 Annual Cost Projection

| Year | Users | Monthly Cost | Annual Cost |
|------|-------|--------------|-------------|
| Year 1 | 60 | $734 | $8,808 |
| Year 2 | 80 | $1,100 | $13,200 |
| Year 3 | 100 | $1,500 | $18,000 |

---

## 13. IMPLEMENTATION ROADMAP

### 13.1 Phase 1: Foundation (Weeks 1-4)

#### Week 1-2: Infrastructure Design and Setup

| Task | Owner | Deliverable |
|------|-------|-------------|
| Finalize architecture design | Lead Architect | Approved architecture document |
| Set up cloud accounts | Cloud Admin | Configured DO and AWS accounts |
| Create VPC and networking | Network Engineer | VPC, subnets, security groups |
| Deploy bastion host | Security Engineer | Secure jump host |
| Set up VPN | Security Engineer | OpenVPN server |

#### Week 3-4: Core Infrastructure Deployment

| Task | Owner | Deliverable |
|------|-------|-------------|
| Deploy Kubernetes cluster | DevOps Engineer | DOKS cluster ready |
| Set up managed database | Database Admin | PostgreSQL cluster |
| Configure backup infrastructure | DevOps Engineer | pgBackRest, S3 replication |
| Deploy monitoring stack | DevOps Engineer | Prometheus, Grafana, Loki |
| Set up secrets management | Security Engineer | Vault deployment |

**Phase 1 Deliverables:**
- Network infrastructure operational
- Kubernetes cluster ready
- Database infrastructure ready
- Monitoring stack operational
- Security baseline established

### 13.2 Phase 2: Development Environment (Weeks 5-6)

#### Week 5: Development Infrastructure

| Task | Owner | Deliverable |
|------|-------|-------------|
| Deploy shared dev server | DevOps Engineer | Docker-based dev environment |
| Set up CI/CD pipeline | DevOps Engineer | GitHub Actions workflows |
| Configure container registry | DevOps Engineer | DO Registry setup |
| Create development databases | Database Admin | Dev database ready |
| Deploy to development | Dev Team | Odoo running in dev |

#### Week 6: CI/CD and Automation

| Task | Owner | Deliverable |
|------|-------|-------------|
| Complete CI/CD pipelines | DevOps Engineer | Automated build and deploy |
| Set up code quality gates | DevOps Engineer | SonarQube, linting |
| Configure automated testing | QA Lead | Test automation framework |
| Create deployment scripts | DevOps Engineer | Helm charts, Terraform |
| Document deployment process | Tech Lead | Deployment runbook |

**Phase 2 Deliverables:**
- Development environment ready
- CI/CD pipeline operational
- Automated testing configured
- Deployment automation complete

### 13.3 Phase 3: Staging Environment (Week 7)

| Task | Owner | Deliverable |
|------|-------|-------------|
| Deploy staging Kubernetes | DevOps Engineer | Staging namespace ready |
| Set up staging database | Database Admin | Staging database |
| Configure staging ingress | DevOps Engineer | Staging URL accessible |
| Set up data refresh automation | Database Admin | Weekly prod refresh |
| Deploy to staging | Dev Team | Odoo running in staging |
| Performance testing | QA Lead | Baseline performance metrics |

**Phase 3 Deliverables:**
- Staging environment ready
- Data refresh process established
- Performance baseline established

### 13.4 Phase 4: Production Environment (Week 27)

#### Pre-Production (Weeks 25-26)

| Task | Owner | Deliverable |
|------|-------|-------------|
| Deploy production infrastructure | DevOps Engineer | Production cluster ready |
| Final security hardening | Security Engineer | Security audit passed |
| Load testing | QA Lead | Performance validation |
| DR testing | DevOps Engineer | DR procedures validated |
| Go-live rehearsal | Project Manager | Dry run completed |

#### Go-Live (Week 27)

| Task | Owner | Deliverable |
|------|-------|-------------|
| Final data migration | Database Admin | Production data migrated |
| Deploy to production | DevOps Engineer | Odoo live |
| DNS cutover | Network Engineer | Traffic to production |
| Post-go-live monitoring | DevOps Engineer | 24/7 monitoring |
| User training | Training Team | Users trained |

**Phase 4 Deliverables:**
- Production environment live
- All environments operational
- Monitoring and alerting active
- DR capabilities validated

---

## 14. APPENDICES

### Appendix A: Infrastructure Diagrams

#### A.1 High-Level Architecture Diagram

```
                                    ┌─────────────────┐
                                    │     Users       │
                                    │   (60-100+)     │
                                    └────────┬────────┘
                                             │
                                             ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                              CloudFlare CDN                               │
│                    (DDoS Protection, SSL, Caching)                        │
└──────────────────────────────────────────────────────────────────────────┘
                                             │
                                             ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                              Load Balancer                                │
│                        (Nginx with SSL Termination)                       │
└──────────────────────────────────────────────────────────────────────────┘
                                             │
                                             ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                         Kubernetes Cluster (DOKS)                         │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐         │
│  │  Odoo Web   │ │  Odoo Web   │ │  Odoo Cron  │ │ Odoo Queue  │         │
│  │   Pods x5   │ │   Pods x5   │ │    Pod x1   │ │  Pods x2    │         │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘         │
└──────────────────────────────────────────────────────────────────────────┘
        │                    │                    │
        ▼                    ▼                    ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│  PostgreSQL  │   │    Redis     │   │ Object Store │
│   Primary    │   │   Cluster    │   │   (S3/DO)    │
│  + Replica   │   │  (Sessions)  │   │ (Filestore)  │
└──────────────┘   └──────────────┘   └──────────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                         Monitoring & Logging Stack                        │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐        │
│  │Prometheus│ │  Grafana │ │   Loki   │ │  Sentry  │ │AlertMgr  │        │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘        │
└──────────────────────────────────────────────────────────────────────────┘
```

#### A.2 Network Flow Diagram

```
Internet User
     │
     ▼
┌─────────────────┐
│  CloudFlare     │ ◄── DDoS Protection, WAF
│  (DNS + Proxy)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Nginx LB       │ ◄── SSL Termination, Rate Limiting
│  (Active/HA)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐     ┌─────────────────┐
│  K8s Ingress    │────►│  K8s Service    │
│  Controller     │     │  (ClusterIP)    │
└─────────────────┘     └────────┬────────┘
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼            ▼
              ┌─────────┐  ┌─────────┐  ┌─────────┐
              │ Pod 1   │  │ Pod 2   │  │ Pod N   │
              │ (Odoo)  │  │ (Odoo)  │  │ (Odoo)  │
              └────┬────┘  └────┬────┘  └────┬────┘
                   │            │            │
                   └────────────┼────────────┘
                                ▼
                    ┌───────────────────────┐
                    │    PgBouncer Pool     │
                    │    (10 connections)   │
                    └───────────┬───────────┘
                                │
                    ┌───────────┴───────────┐
                    ▼                       ▼
              ┌─────────────┐         ┌─────────────┐
              │  PostgreSQL │◄───────►│  PostgreSQL │
              │   Primary   │         │   Replica   │
              └─────────────┘         └─────────────┘
```

### Appendix B: Server Configuration Scripts

#### B.1 Server Hardening Script

```bash
#!/bin/bash
# server-hardening.sh

echo "Starting server hardening..."

# Update system
apt-get update
apt-get upgrade -y
apt-get install -y fail2ban ufw unattended-upgrades

# Configure automatic updates
cat > /etc/apt/apt.conf.d/50unattended-upgrades << 'EOF'
Unattended-Upgrade::Allowed-Origins {
    "${distro_id}:${distro_codename}-security";
};
Unattended-Upgrade::AutoFixInterruptedDpkg "true";
Unattended-Upgrade::MinimalSteps "true";
Unattended-Upgrade::InstallOnShutdown "false";
Unattended-Upgrade::Remove-Unused-Dependencies "true";
Unattended-Upgrade::Remove-New-Unused-Dependencies "true";
EOF

# Configure fail2ban
cat > /etc/fail2ban/jail.local << 'EOF'
[DEFAULT]
bantime = 3600
findtime = 600
maxretry = 3

[sshd]
enabled = true
port = ssh
filter = sshd
logpath = /var/log/auth.log
maxretry = 3
EOF

systemctl enable fail2ban
systemctl start fail2ban

# SSH hardening
sed -i 's/#PermitRootLogin yes/PermitRootLogin no/' /etc/ssh/sshd_config
sed -i 's/#PasswordAuthentication yes/PasswordAuthentication no/' /etc/ssh/sshd_config
sed -i 's/X11Forwarding yes/X11Forwarding no/' /etc/ssh/sshd_config
systemctl restart sshd

echo "Server hardening complete!"
```

#### B.2 Database Maintenance Script

```bash
#!/bin/bash
# database-maintenance.sh

DB_NAME="smart_distribution_erp"
LOG_FILE="/var/log/odoo/db-maintenance.log"

echo "$(date): Starting database maintenance" >> $LOG_FILE

# Vacuum and analyze
psql -d $DB_NAME -c "VACUUM ANALYZE;" >> $LOG_FILE 2>&1

# Reindex tables with high bloat
psql -d $DB_NAME << EOF >> $LOG_FILE 2>&1
SELECT 'REINDEX INDEX CONCURRENTLY ' || indexrelname || ';'
FROM pg_stat_user_indexes 
WHERE idx_scan = 0 
AND indexrelname NOT LIKE 'pg_toast%' 
AND schemaname = 'public';
EOF

# Update statistics
psql -d $DB_NAME -c "ANALYZE;" >> $LOG_FILE 2>&1

echo "$(date): Database maintenance complete" >> $LOG_FILE
```

### Appendix C: Cost Estimates

#### C.1 Detailed Monthly Cost Breakdown

| Category | Service | Unit | Quantity | Unit Price | Monthly Cost |
|----------|---------|------|----------|------------|--------------|
| **Compute** | | | | | |
| | K8s Worker Nodes | s-4vcpu-8gb | 3 | $48 | $144 |
| | Bastion Host | s-1vcpu-2gb | 1 | $12 | $12 |
| | CI/CD Runners | s-4vcpu-8gb | 2 | $48 | $96 |
| | Monitoring Server | s-2vcpu-4gb | 1 | $24 | $24 |
| **Database** | | | | | |
| | PostgreSQL Primary | db-s-4vcpu-8gb | 1 | $120 | $120 |
| | PostgreSQL Replica | db-s-4vcpu-8gb | 1 | $60 | $60 |
| | Redis Cluster | 2 GB | 1 | $30 | $30 |
| **Storage** | | | | | |
| | Block Storage | 100 GB | 3 | $10 | $30 |
| | Block Storage (DB) | 200 GB | 2 | $20 | $40 |
| | Object Storage | 200 GB | 1 | $5 | $10 |
| | Backup Storage | 500 GB | 1 | $5 | $25 |
| **Network** | | | | | |
| | Load Balancer | - | 1 | $12 | $12 |
| | Bandwidth | 1 TB | 1 | $10 | $10 |
| | VPC | - | 1 | $0 | $0 |
| **Monitoring** | | | | | |
| | Sentry | - | 1 | $26 | $26 |
| | UptimeRobot | - | 1 | $15 | $15 |
| | Pingdom | - | 1 | $10 | $10 |
| **Total** | | | | | **$664** |

#### C.2 Three-Year Cost Projection

| Year | Users | Compute | Database | Storage | Network | Monitoring | Total |
|------|-------|---------|----------|---------|---------|------------|-------|
| Year 1 | 60 | $276 | $210 | $105 | $22 | $51 | $664 |
| Year 2 | 80 | $414 | $300 | $180 | $40 | $66 | $1,000 |
| Year 3 | 100 | $552 | $420 | $300 | $70 | $81 | $1,423 |

### Appendix D: Vendor Comparison

#### D.1 Cloud Provider Comparison

| Criteria | DigitalOcean | AWS | Azure | GCP |
|----------|--------------|-----|-------|-----|
| **Cost (Monthly)** | $664 | $1,200 | $1,100 | $1,050 |
| **Ease of Use** | ★★★★★ | ★★★☆☆ | ★★★☆☆ | ★★★★☆ |
| **PostgreSQL Managed** | Yes | Yes (RDS) | Yes | Yes |
| **Kubernetes** | Yes (DOKS) | Yes (EKS) | Yes (AKS) | Yes (GKE) |
| **S3-Compatible Storage** | Yes (Spaces) | Yes (S3) | Yes (Blob) | Yes (GCS) |
| **SLA Uptime** | 99.99% | 99.99% | 99.95% | 99.95% |
| **Sri Lanka Region** | No | No | No | No |
| **Nearest Region** | Singapore | Singapore | Singapore | Singapore |
| **Support Quality** | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★★★☆ |
| **Learning Curve** | Low | High | High | Medium |

#### D.2 Recommendation Matrix

| Scenario | Recommended Provider | Rationale |
|----------|---------------------|-----------|
| Budget-conscious | DigitalOcean | 40-50% cost savings |
| Enterprise features | AWS | Most comprehensive services |
| Windows integration | Azure | Best Microsoft integration |
| AI/ML workloads | GCP | Superior ML infrastructure |
| Hybrid cloud | Azure/AWS | Better on-premise integration |

#### D.3 Migration Path

Should migration to another cloud provider be required:

1. **Export Data**: Use pg_dump for database, s3 sync for filestore
2. **Containerize**: Kubernetes workloads are portable
3. **Infrastructure as Code**: Terraform configurations can target multiple providers
4. **Estimated Migration Time**: 2-4 weeks for full migration
5. **Rollback Plan**: Keep original infrastructure running during transition

---

**Document End**

*This document is a living document and will be updated as the infrastructure evolves. All changes must be reviewed and approved by the Lead Infrastructure Architect and Project Manager.*

**Approval:**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Lead Infrastructure Architect | | | |
| Project Manager | | | |
| CTO | | | |
