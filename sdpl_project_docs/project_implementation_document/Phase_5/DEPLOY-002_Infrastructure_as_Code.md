# INFRASTRUCTURE AS CODE (IaC) CONFIGURATION
## Smart Distribution ERP Implementation
### DEPLOY-002 | Phase 5: Deployment & DevOps

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEPLOY-002 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Infrastructure Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Terraform Configuration](#2-terraform-configuration)
3. [Ansible Configuration](#3-ansible-configuration)
4. [Environment-Specific Configurations](#4-environment-specific-configurations)
5. [Secrets Management](#5-secrets-management)
6. [IaC Best Practices](#6-iac-best-practices)
7. [Execution Procedures](#7-execution-procedures)
8. [Appendices](#8-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Infrastructure as Code Strategy

Infrastructure as Code (IaC) is the practice of managing and provisioning infrastructure through machine-readable definition files rather than physical hardware configuration or interactive configuration tools. For the Smart Distribution ERP implementation, IaC ensures:

- **Consistency:** Identical environments across development, staging, and production
- **Version Control:** All infrastructure changes tracked in Git
- **Reproducibility:** Infrastructure can be recreated from scratch in minutes
- **Auditability:** Complete history of infrastructure changes
- **Scalability:** Easy horizontal scaling through configuration changes

### 1.2 Tool Selection

| Tool | Purpose | Version | Rationale |
|------|---------|---------|-----------|
| **Terraform** | Infrastructure Provisioning | 1.6+ | Cloud-agnostic, declarative syntax, strong ecosystem |
| **Ansible** | Configuration Management | 2.15+ | Agentless, YAML-based, idempotent operations |
| **DigitalOcean** | Primary Cloud Provider | - | Cost-effective, managed Kubernetes, predictable pricing |
| **AWS** | DR/Backup Provider | - | Geographic diversity, mature DR services |

### 1.3 Infrastructure Components Managed

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    IaC MANAGEMENT SCOPE                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Terraform Manages:                    Ansible Configures:              │
│  ───────────────────                   ───────────────────              │
│  • VPC and Networking                  • OS-level configuration         │
│  • Kubernetes Clusters                 • Docker installation            │
│  • Managed Databases                   • Kubernetes node setup          │
│  • Load Balancers                      • PostgreSQL configuration       │
│  • Object Storage                      • Odoo application deployment    │
│  • DNS Records                         • Monitoring agents              │
│  • SSL Certificates                    • Security hardening             │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    DEPLOYMENT FLOW                               │   │
│  │                                                                  │   │
│  │   Terraform Apply ──► Infrastructure Created ──► Ansible Run    │   │
│  │        │                                          │              │   │
│  │        ▼                                          ▼              │   │
│  │   VPC, K8s, DB    ──►  Servers Ready    ──►  Odoo Running       │   │
│  │                                                                  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2. TERRAFORM CONFIGURATION

### 2.1 Directory Structure

```
terraform/
├── main.tf                    # Main infrastructure resources
├── variables.tf               # Input variables
├── outputs.tf                 # Output values
├── versions.tf                # Provider version constraints
├── backend.tf                 # Remote state configuration
├── modules/
│   ├── networking/            # VPC, subnets, firewalls
│   ├── kubernetes/            # K8s cluster and node pools
│   ├── database/              # PostgreSQL managed DB
│   ├── storage/               # Object storage
│   └── dns/                   # DNS and SSL
└── environments/
    ├── dev/
    │   ├── main.tf
    │   ├── variables.tf
    │   └── terraform.tfvars
    ├── staging/
    │   ├── main.tf
    │   ├── variables.tf
    │   └── terraform.tfvars
    └── production/
        ├── main.tf
        ├── variables.tf
        └── terraform.tfvars
```

### 2.2 Provider Configuration

```hcl
# terraform/versions.tf
terraform {
  required_version = ">= 1.6.0"

  required_providers {
    digitalocean = {
      source  = "digitalocean/digitalocean"
      version = "~> 2.34"
    }
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.31"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }

  # Remote state configuration
  backend "s3" {
    bucket                      = "smart-distribution-terraform-state"
    key                         = "infrastructure/terraform.tfstate"
    region                      = "us-east-1"
    endpoint                    = "https://nyc3.digitaloceanspaces.com"
    skip_credentials_validation = true
    skip_metadata_api_check     = true
    skip_region_validation      = true
    skip_requesting_account_id  = true
    use_path_style              = true
  }
}
```

### 2.3 Main Infrastructure Configuration

```hcl
# terraform/main.tf

# DigitalOcean Provider
provider "digitalocean" {
  token = var.do_token
}

# AWS Provider (for DR/Backup)
provider "aws" {
  region  = var.aws_region
  profile = var.aws_profile
}

# Generate random suffix for unique resource names
resource "random_id" "suffix" {
  byte_length = 4
}

#───────────────────────────────────────────────────────────────────────────
# MODULE: NETWORKING
#───────────────────────────────────────────────────────────────────────────
module "networking" {
  source = "./modules/networking"

  environment    = var.environment
  project_name   = var.project_name
  region         = var.do_region
  vpc_cidr       = var.vpc_cidr
  
  # Subnet configuration
  public_subnet_cidr  = var.public_subnet_cidr
  private_app_cidr    = var.private_app_cidr
  private_db_cidr     = var.private_db_cidr
  private_cache_cidr  = var.private_cache_cidr
}

#───────────────────────────────────────────────────────────────────────────
# MODULE: KUBERNETES CLUSTER
#───────────────────────────────────────────────────────────────────────────
module "kubernetes" {
  source = "./modules/kubernetes"

  environment     = var.environment
  project_name    = var.project_name
  region          = var.do_region
  vpc_id          = module.networking.vpc_id
  
  # Cluster configuration
  cluster_version = var.k8s_version
  
  # Node pools
  node_pools = {
    worker = {
      size       = var.worker_node_size
      node_count = var.worker_node_count
      min_nodes  = var.worker_min_nodes
      max_nodes  = var.worker_max_nodes
      labels = {
        "node-type" = "worker"
        "workload"  = "general"
      }
      taints = []
    }
    
    database = {
      size       = var.db_node_size
      node_count = var.db_node_count
      min_nodes  = var.db_node_count
      max_nodes  = var.db_node_count
      labels = {
        "node-type" = "database"
        "workload"  = "postgresql"
      }
      taints = [
        {
          key    = "dedicated"
          value  = "database"
          effect = "NoSchedule"
        }
      ]
    }
  }
}

#───────────────────────────────────────────────────────────────────────────
# MODULE: MANAGED DATABASE
#───────────────────────────────────────────────────────────────────────────
module "database" {
  source = "./modules/database"

  environment   = var.environment
  project_name  = var.project_name
  region        = var.do_region
  vpc_id        = module.networking.vpc_id
  
  # PostgreSQL configuration
  postgres_version = "15"
  size            = var.db_size
  storage_size_gb = var.db_storage_size
  
  # High availability
  enable_ha       = var.environment == "production"
  
  # Backup configuration
  backup_hour     = 3  # 3 AM
  backup_day      = "Sunday"
}

#───────────────────────────────────────────────────────────────────────────
# MODULE: OBJECT STORAGE
#───────────────────────────────────────────────────────────────────────────
module "storage" {
  source = "./modules/storage"

  environment   = var.environment
  project_name  = var.project_name
  region        = var.do_region
  
  # Buckets
  buckets = {
    filestore = {
      name          = "${var.project_name}-filestore-${var.environment}"
      acl           = "private"
      force_destroy = var.environment != "production"
      versioning    = var.environment == "production"
    }
    backups = {
      name          = "${var.project_name}-backups-${var.environment}"
      acl           = "private"
      force_destroy = false
      versioning    = true
    }
    documents = {
      name          = "${var.project_name}-documents-${var.environment}"
      acl           = "private"
      force_destroy = var.environment != "production"
      versioning    = true
    }
  }
}

#───────────────────────────────────────────────────────────────────────────
# MODULE: DNS AND SSL
#───────────────────────────────────────────────────────────────────────────
module "dns" {
  source = "./modules/dns"

  environment   = var.environment
  project_name  = var.project_name
  domain        = var.domain
  
  # DNS records
  records = {
    erp = {
      name  = var.environment == "production" ? "erp" : "erp-${var.environment}"
      type  = "A"
      value = module.kubernetes.load_balancer_ip
    }
    www = {
      name  = "www"
      type  = "CNAME"
      value = "@"
    }
  }
}
```

### 2.4 Variables Definition

```hcl
# terraform/variables.tf

#───────────────────────────────────────────────────────────────────────────
# GENERAL VARIABLES
#───────────────────────────────────────────────────────────────────────────
variable "do_token" {
  description = "DigitalOcean API Token"
  type        = string
  sensitive   = true
}

variable "aws_access_key" {
  description = "AWS Access Key for DR/Backup"
  type        = string
  sensitive   = true
  default     = ""
}

variable "aws_secret_key" {
  description = "AWS Secret Key"
  type        = string
  sensitive   = true
  default     = ""
}

variable "environment" {
  description = "Environment name (dev, staging, production)"
  type        = string
  validation {
    condition     = contains(["dev", "staging", "production"], var.environment)
    error_message = "Environment must be dev, staging, or production."
  }
}

variable "project_name" {
  description = "Project name for resource naming"
  type        = string
  default     = "smart-distribution-erp"
}

variable "do_region" {
  description = "DigitalOcean region"
  type        = string
  default     = "sgp1"  # Singapore
}

variable "aws_region" {
  description = "AWS region for DR/Backup"
  type        = string
  default     = "us-east-1"
}

#───────────────────────────────────────────────────────────────────────────
# NETWORKING VARIABLES
#───────────────────────────────────────────────────────────────────────────
variable "vpc_cidr" {
  description = "CIDR block for VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidr" {
  description = "CIDR for public subnet"
  type        = string
  default     = "10.0.1.0/24"
}

variable "private_app_cidr" {
  description = "CIDR for private app subnet"
  type        = string
  default     = "10.0.2.0/24"
}

variable "private_db_cidr" {
  description = "CIDR for private database subnet"
  type        = string
  default     = "10.0.3.0/24"
}

variable "private_cache_cidr" {
  description = "CIDR for private cache subnet"
  type        = string
  default     = "10.0.4.0/24"
}

#───────────────────────────────────────────────────────────────────────────
# KUBERNETES VARIABLES
#───────────────────────────────────────────────────────────────────────────
variable "k8s_version" {
  description = "Kubernetes version"
  type        = string
  default     = "1.28.2-do.0"
}

variable "worker_node_size" {
  description = "Size of worker nodes"
  type        = string
  default     = "s-4vcpu-8gb"
}

variable "worker_node_count" {
  description = "Number of worker nodes"
  type        = number
  default     = 3
}

variable "worker_min_nodes" {
  description = "Minimum number of worker nodes"
  type        = number
  default     = 3
}

variable "worker_max_nodes" {
  description = "Maximum number of worker nodes"
  type        = number
  default     = 5
}

variable "db_node_size" {
  description = "Size of database nodes"
  type        = string
  default     = "s-4vcpu-8gb"
}

variable "db_node_count" {
  description = "Number of database nodes"
  type        = number
  default     = 1
}

#───────────────────────────────────────────────────────────────────────────
# DATABASE VARIABLES
#───────────────────────────────────────────────────────────────────────────
variable "db_size" {
  description = "Database cluster size"
  type        = string
  default     = "db-s-4vcpu-8gb"
}

variable "db_storage_size" {
  description = "Database storage size in GB"
  type        = number
  default     = 200
}

#───────────────────────────────────────────────────────────────────────────
# DNS VARIABLES
#───────────────────────────────────────────────────────────────────────────
variable "domain" {
  description = "Primary domain for the application"
  type        = string
  default     = "smartdistributionbd.com"
}
```

### 2.5 Outputs

```hcl
# terraform/outputs.tf

output "kubernetes_cluster_id" {
  description = "ID of the Kubernetes cluster"
  value       = module.kubernetes.cluster_id
}

output "kubernetes_cluster_endpoint" {
  description = "Endpoint for the Kubernetes cluster"
  value       = module.kubernetes.cluster_endpoint
}

output "kubernetes_cluster_token" {
  description = "Token for cluster authentication"
  value       = module.kubernetes.cluster_token
  sensitive   = true
}

output "database_host" {
  description = "Database cluster host"
  value       = module.database.host
  sensitive   = true
}

output "database_port" {
  description = "Database port"
  value       = module.database.port
}

output "database_user" {
  description = "Database user"
  value       = module.database.user
}

output "database_password" {
  description = "Database password"
  value       = module.database.password
  sensitive   = true
}

output "filestore_bucket_endpoint" {
  description = "Filestore bucket endpoint"
  value       = module.storage.buckets["filestore"].endpoint
}

output "backup_bucket_endpoint" {
  description = "Backup bucket endpoint"
  value       = module.storage.buckets["backups"].endpoint
}

output "load_balancer_ip" {
  description = "Load balancer IP address"
  value       = module.kubernetes.load_balancer_ip
}
```

### 2.6 Networking Module

```hcl
# terraform/modules/networking/main.tf

resource "digitalocean_vpc" "main" {
  name        = "${var.project_name}-${var.environment}-vpc"
  region      = var.region
  ip_range    = var.vpc_cidr
  description = "VPC for ${var.project_name} ${var.environment} environment"
}

# Firewall rules for cluster
resource "digitalocean_firewall" "k8s_cluster" {
  name = "${var.project_name}-${var.environment}-k8s-firewall"

  # Allow inbound from anywhere to load balancer (80, 443)
  inbound_rule {
    protocol         = "tcp"
    port_range       = "80"
    source_addresses = ["0.0.0.0/0", "::/0"]
  }

  inbound_rule {
    protocol         = "tcp"
    port_range       = "443"
    source_addresses = ["0.0.0.0/0", "::/0"]
  }

  # Allow internal VPC traffic
  inbound_rule {
    protocol         = "tcp"
    port_range       = "1-65535"
    source_addresses = [var.vpc_cidr]
  }

  inbound_rule {
    protocol         = "udp"
    port_range       = "1-65535"
    source_addresses = [var.vpc_cidr]
  }

  # Allow all outbound
  outbound_rule {
    protocol              = "tcp"
    port_range            = "1-65535"
    destination_addresses = ["0.0.0.0/0", "::/0"]
  }

  outbound_rule {
    protocol              = "udp"
    port_range            = "1-65535"
    destination_addresses = ["0.0.0.0/0", "::/0"]
  }
}
```

### 2.7 Kubernetes Module

```hcl
# terraform/modules/kubernetes/main.tf

resource "digitalocean_kubernetes_cluster" "main" {
  name    = "${var.project_name}-${var.environment}-k8s"
  region  = var.region
  version = var.cluster_version
  vpc_uuid = var.vpc_id

  # Main node pool (worker nodes)
  node_pool {
    name       = "worker-pool"
    size       = var.node_pools["worker"].size
    node_count = var.node_pools["worker"].node_count
    auto_scale = true
    min_nodes  = var.node_pools["worker"].min_nodes
    max_nodes  = var.node_pools["worker"].max_nodes
    labels     = var.node_pools["worker"].labels
    
    tags = [
      "${var.project_name}",
      "${var.environment}",
      "worker"
    ]
  }
}

# Additional node pools
resource "digitalocean_kubernetes_node_pool" "additional" {
  for_each = { for k, v in var.node_pools : k => v if k != "worker" }

  cluster_id = digitalocean_kubernetes_cluster.main.id
  name       = "${each.key}-pool"
  size       = each.value.size
  node_count = each.value.node_count
  auto_scale = each.value.min_nodes != each.value.max_nodes
  min_nodes  = each.value.min_nodes
  max_nodes  = each.value.max_nodes
  labels     = each.value.labels

  dynamic "taint" {
    for_each = each.value.taints
    content {
      key    = taint.value.key
      value  = taint.value.value
      effect = taint.value.effect
    }
  }
}

# Load balancer for ingress
resource "digitalocean_loadbalancer" "main" {
  name   = "${var.project_name}-${var.environment}-lb"
  region = var.region

  forwarding_rule {
    entry_port     = 80
    entry_protocol = "http"

    target_port     = 80
    target_protocol = "http"
  }

  forwarding_rule {
    entry_port      = 443
    entry_protocol  = "https"
    
    target_port     = 443
    target_protocol = "https"

    tls_passthrough = false
    certificate_id  = digitalocean_certificate.main.id
  }

  healthcheck {
    port     = 80
    protocol = "http"
    path     = "/health"
  }

  droplet_tag = "k8s:${digitalocean_kubernetes_cluster.main.id}"
}

# SSL Certificate
resource "digitalocean_certificate" "main" {
  name              = "${var.project_name}-${var.environment}-cert"
  type              = "lets_encrypt"
  domains           = ["*.${var.domain}", var.domain]
  private_key       = null
  leaf_certificate  = null
  certificate_chain = null
}
```

---

## 3. ANSIBLE CONFIGURATION

### 3.1 Directory Structure

```
ansible/
├── ansible.cfg                # Ansible configuration
├── inventory/
│   ├── hosts                  # Main inventory file
│   ├── group_vars/
│   │   ├── all.yml           # Variables for all hosts
│   │   ├── production.yml    # Production-specific vars
│   │   └── staging.yml       # Staging-specific vars
│   └── host_vars/            # Host-specific variables
├── playbooks/
│   ├── site.yml              # Main site playbook
│   ├── bootstrap.yml         # Initial server setup
│   ├── docker.yml            # Docker installation
│   ├── kubernetes.yml        # K8s node configuration
│   ├── postgresql.yml        # PostgreSQL setup
│   ├── odoo.yml              # Odoo deployment
│   └── monitoring.yml        # Monitoring stack
├── roles/
│   ├── common/               # Base system configuration
│   ├── docker/               # Docker CE installation
│   ├── k8s-node/             # Kubernetes node setup
│   ├── postgresql/           # PostgreSQL configuration
│   ├── odoo/                 # Odoo application
│   ├── nginx/                # Nginx reverse proxy
│   └── monitoring/           # Monitoring agents
└── files/                    # Static files
```

### 3.2 Ansible Configuration

```ini
# ansible/ansible.cfg

[defaults]
inventory = inventory/hosts
remote_user = root
private_key_file = ~/.ssh/smart_distribution_key
host_key_checking = False
retry_files_enabled = False
forks = 20
gathering = smart
fact_caching = jsonfile
fact_caching_connection = /tmp/ansible_facts
timeout = 30

[ssh_connection]
pipelining = True
control_path = /tmp/ansible-ssh-%%h-%%p-%%r
ssh_args = -o ControlMaster=auto -o ControlPersist=60s

[privilege_escalation]
become = True
become_method = sudo
become_user = root
become_ask_pass = False
```

### 3.3 Inventory Configuration

```yaml
# ansible/inventory/hosts

# Development Environment
[dev]
dev-erp-01 ansible_host=10.0.2.10 environment=dev

# Staging Environment
[staging]
staging-erp-01 ansible_host=10.0.2.20 environment=staging
staging-erp-02 ansible_host=10.0.2.21 environment=staging

# Production Environment
[production]
prod-erp-01 ansible_host=10.0.2.30 environment=production node_role=primary
prod-erp-02 ansible_host=10.0.2.31 environment=production node_role=secondary
prod-erp-03 ansible_host=10.0.2.32 environment=production node_role=secondary

# Group definitions
[erp_servers:children]
dev
staging
production

[docker_hosts:children]
dev
staging
production

[k8s_nodes:children]
staging
production

[postgres_servers]
prod-db-01 ansible_host=10.0.3.10 environment=production

[monitoring_servers]
prod-mon-01 ansible_host=10.0.1.50 environment=production
```

### 3.4 Group Variables

```yaml
# ansible/inventory/group_vars/all.yml

---
# Project Settings
project_name: smart-distribution-erp
company_name: "Smart Distribution (Pvt.) Ltd"
timezone: Asia/Dhaka

# User Configuration
deploy_user: odoo
deploy_group: odoo
deploy_home: /opt/odoo

# Odoo Configuration
odoo_version: "19.0"
odoo_port: 8069
odoo_longpolling_port: 8072

# Database Configuration
db_host: localhost
db_port: 5432
db_user: odoo
db_name: smart_distribution_erp

# Docker Configuration
docker_version: "24.0"
docker_compose_version: "2.23"

# Kubernetes Configuration
k8s_version: "1.28"
helm_version: "3.13"

# Backup Configuration
backup_retention_days: 30
backup_schedule: "0 2 * * *"  # 2 AM daily
backup_s3_bucket: "smart-distribution-backups"

# Monitoring
enable_monitoring: true
prometheus_retention: "30d"
grafana_admin_user: admin

# Security
ssh_port: 22
fail2ban_enabled: true
firewall_enabled: true
```

```yaml
# ansible/inventory/group_vars/production.yml

---
# Production-specific variables
environment: production

# High Availability
ha_enabled: true
replica_count: 3

# Resource Limits
odoo_workers: 9
odoo_max_cron_threads: 2
odoo_limit_memory_hard: 8589934592  # 8GB
odoo_limit_memory_soft: 6710886400  # 6.25GB
odoo_limit_time_cpu: 600
odoo_limit_time_real: 1200

# Database
enable_db_replication: true

# Backups
backup_retention_days: 90
backup_encryption: true

# Monitoring
alerting_enabled: true
pagerduty_integration: true

# SSL
ssl_enabled: true
letsencrypt_email: "admin@smartdistributionbd.com"
```

### 3.5 Main Site Playbook

```yaml
# ansible/playbooks/site.yml

---
- name: Smart Distribution ERP - Site Deployment
  hosts: all
  become: yes
  gather_facts: yes

  pre_tasks:
    - name: Update apt cache
      apt:
        update_cache: yes
        cache_valid_time: 3600
      when: ansible_os_family == "Debian"

    - name: Ensure required packages are installed
      apt:
        name:
          - python3-pip
          - python3-venv
          - apt-transport-https
          - ca-certificates
          - curl
          - gnupg
          - lsb-release
          - software-properties-common
        state: present
      when: ansible_os_family == "Debian"

  roles:
    - role: common
      tags: [common, base]
    
    - role: docker
      tags: [docker, containers]
      when: inventory_hostname in groups['docker_hosts']
    
    - role: k8s-node
      tags: [kubernetes, k8s]
      when: inventory_hostname in groups['k8s_nodes']
    
    - role: nginx
      tags: [nginx, proxy]
      when: inventory_hostname in groups['k8s_nodes']
    
    - role: monitoring
      tags: [monitoring, observability]
      when: enable_monitoring | default(false)

# Database Servers
- name: PostgreSQL Configuration
  hosts: postgres_servers
  become: yes
  roles:
    - role: postgresql
      tags: [database, postgres]

# Odoo Application Servers
- name: Odoo Application Deployment
  hosts: erp_servers
  become: yes
  roles:
    - role: odoo
      tags: [odoo, application]
```

### 3.6 Common Role

```yaml
# ansible/roles/common/tasks/main.yml

---
- name: Set hostname
  hostname:
    name: "{{ inventory_hostname }}"
  tags: hostname

- name: Update /etc/hosts
  lineinfile:
    path: /etc/hosts
    line: "{{ ansible_default_ipv4.address }} {{ inventory_hostname }} {{ inventory_hostname_short }}"
    state: present

- name: Set timezone
  timezone:
    name: "{{ timezone }}"
  tags: timezone

- name: Install common packages
  apt:
    name:
      - vim
      - htop
      - curl
      - wget
      - git
      - unzip
      - net-tools
      - tree
      - jq
      - ncdu
      - logrotate
      - ntp
    state: present
    update_cache: yes

- name: Configure NTP
  template:
    src: ntp.conf.j2
    dest: /etc/ntp.conf
  notify: restart ntp

- name: Create deployment user
  user:
    name: "{{ deploy_user }}"
    group: "{{ deploy_group }}"
    home: "{{ deploy_home }}"
    shell: /bin/bash
    system: yes
    create_home: yes

- name: Configure SSH hardening
  lineinfile:
    path: /etc/ssh/sshd_config
    regexp: "{{ item.regexp }}"
    line: "{{ item.line }}"
    state: present
  loop:
    - { regexp: '^#?PermitRootLogin', line: 'PermitRootLogin no' }
    - { regexp: '^#?PasswordAuthentication', line: 'PasswordAuthentication no' }
    - { regexp: '^#?PubkeyAuthentication', line: 'PubkeyAuthentication yes' }
    - { regexp: '^#?MaxAuthTries', line: 'MaxAuthTries 3' }
    - { regexp: '^#?ClientAliveInterval', line: 'ClientAliveInterval 300' }
    - { regexp: '^#?ClientAliveCountMax', line: 'ClientAliveCountMax 2' }
  notify: restart ssh

- name: Configure firewall (ufw)
  ufw:
    rule: "{{ item.rule }}"
    port: "{{ item.port }}"
    proto: "{{ item.proto | default('tcp') }}"
  loop:
    - { rule: 'allow', port: '22', proto: 'tcp' }
    - { rule: 'allow', port: '80', proto: 'tcp' }
    - { rule: 'allow', port: '443', proto: 'tcp' }
    - { rule: 'allow', port: '8069', proto: 'tcp' }
  when: firewall_enabled | default(false)

- name: Enable ufw
  ufw:
    state: enabled
    default_policy: deny
  when: firewall_enabled | default(false)

- name: Install and configure fail2ban
  apt:
    name: fail2ban
    state: present
  when: fail2ban_enabled | default(false)

- name: Configure fail2ban for SSH
  template:
    src: jail.local.j2
    dest: /etc/fail2ban/jail.local
  notify: restart fail2ban
  when: fail2ban_enabled | default(false)
```

### 3.7 Docker Role

```yaml
# ansible/roles/docker/tasks/main.yml

---
- name: Add Docker GPG key
  apt_key:
    url: https://download.docker.com/linux/ubuntu/gpg
    state: present

- name: Add Docker repository
  apt_repository:
    repo: "deb [arch=amd64] https://download.docker.com/linux/ubuntu {{ ansible_distribution_release }} stable"
    state: present
    update_cache: yes

- name: Install Docker CE
  apt:
    name:
      - docker-ce={{ docker_version }}.*
      - docker-ce-cli={{ docker_version }}.*
      - containerd.io
      - docker-buildx-plugin
      - docker-compose-plugin
    state: present

- name: Add deploy user to docker group
  user:
    name: "{{ deploy_user }}"
    groups: docker
    append: yes

- name: Install Docker Compose v2
  get_url:
    url: "https://github.com/docker/compose/releases/download/v{{ docker_compose_version }}/docker-compose-linux-x86_64"
    dest: /usr/local/bin/docker-compose
    mode: '0755'

- name: Configure Docker daemon
  template:
    src: daemon.json.j2
    dest: /etc/docker/daemon.json
  notify: restart docker

- name: Ensure Docker service is running
  service:
    name: docker
    state: started
    enabled: yes
```

```json
// ansible/roles/docker/templates/daemon.json.j2
{
  "exec-opts": ["native.cgroupdriver=systemd"],
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "100m",
    "max-file": "5"
  },
  "storage-driver": "overlay2",
  "live-restore": true,
  "userland-proxy": false,
  "default-ulimits": {
    "nofile": {
      "Name": "nofile",
      "Hard": 64000,
      "Soft": 64000
    }
  }
}
```

### 3.8 Odoo Deployment Role

```yaml
# ansible/roles/odoo/tasks/main.yml

---
- name: Install Odoo dependencies
  apt:
    name:
      - python3-pip
      - python3-dev
      - python3-venv
      - build-essential
      - libxml2-dev
      - libxslt1-dev
      - libevent-dev
      - libsasl2-dev
      - libldap2-dev
      - libpq-dev
      - libpng-dev
      - libjpeg-dev
      - libfreetype6-dev
      - zlib1g-dev
      - libyaml-dev
      - libffi-dev
      - libssl-dev
      - nodejs
      - npm
      - wkhtmltopdf
      - gettext-base
    state: present

- name: Create Odoo directories
  file:
    path: "{{ item }}"
    state: directory
    owner: "{{ deploy_user }}"
    group: "{{ deploy_group }}"
    mode: '0755'
  loop:
    - "{{ deploy_home }}"
    - "{{ deploy_home }}/odoo"
    - "{{ deploy_home }}/odoo/addons"
    - "{{ deploy_home }}/odoo/config"
    - "{{ deploy_home }}/odoo/logs"
    - "{{ deploy_home }}/odoo/filestore"
    - "{{ deploy_home }}/odoo/backups"
    - "{{ deploy_home }}/.local/share/Odoo"

- name: Clone Odoo 19 source
  git:
    repo: https://github.com/odoo/odoo.git
    dest: "{{ deploy_home }}/odoo/odoo-server"
    version: "{{ odoo_version }}"
    depth: 1
  become_user: "{{ deploy_user }}"

- name: Install Python dependencies
  pip:
    requirements: "{{ deploy_home }}/odoo/odoo-server/requirements.txt"
    virtualenv: "{{ deploy_home }}/odoo/venv"
    virtualenv_command: python3 -m venv
  become_user: "{{ deploy_user }}"

- name: Install additional Python packages
  pip:
    name:
      - psycopg2-binary
      - xlwt
      - openpyxl
      - num2words
      - babel
      - decorator
      - docutils
      - feedparser
      - gevent
      - greenlet
      - jinja2
      - lxml
      - markupsafe
      - mock
      - ofxparse
      - passlib
      - pillow
      - psutil
      - pydot
      - python-ldap
      - pyparsing
      - pypdf2
      - pyserial
      - pytz
      - pyusb
      - qrcode
      - reportlab
      - requests
      - suds-jurko
      - vatnumber
      - vobject
      - werkzeug
      - xlsxwriter
      - xlrd
    virtualenv: "{{ deploy_home }}/odoo/venv"
  become_user: "{{ deploy_user }}"

- name: Deploy Odoo configuration
  template:
    src: odoo.conf.j2
    dest: "{{ deploy_home }}/odoo/config/odoo.conf"
    owner: "{{ deploy_user }}"
    group: "{{ deploy_group }}"
    mode: '0640'

- name: Deploy systemd service
  template:
    src: odoo.service.j2
    dest: /etc/systemd/system/odoo.service
  notify:
    - reload systemd
    - restart odoo

- name: Enable and start Odoo service
  systemd:
    name: odoo
    state: started
    enabled: yes
    daemon_reload: yes
```

```jinja2
{# ansible/roles/odoo/templates/odoo.conf.j2 #}
[options]
; Basic Configuration
admin_passwd = {{ odoo_admin_password | default('admin') }}
csv_internal_sep = ,
without_demo = all
; Server Configuration
xmlrpc = True
xmlrpc_interface = 127.0.0.1
xmlrpc_port = {{ odoo_port }}
longpolling_port = {{ odoo_longpolling_port }}
proxy_mode = True
; Database Configuration
db_host = {{ db_host }}
db_port = {{ db_port }}
db_user = {{ db_user }}
db_password = {{ db_password }}
db_name = {{ db_name | default('') }}
; Connection Pool
db_maxconn = 64
; Worker Configuration
workers = {{ odoo_workers | default(4) }}
max_cron_threads = {{ odoo_max_cron_threads | default(2) }}
; Memory Limits
limit_memory_hard = {{ odoo_limit_memory_hard | default(2684354560) }}
limit_memory_soft = {{ odoo_limit_memory_soft | default(2147483648) }}
limit_time_cpu = {{ odoo_limit_time_cpu | default(60) }}
limit_time_real = {{ odoo_limit_time_real | default(120) }}
limit_request = 8192
; Paths
addons_path = {{ deploy_home }}/odoo/odoo-server/addons,{{ deploy_home }}/odoo/addons
data_dir = {{ deploy_home }}/.local/share/Odoo
logfile = {{ deploy_home }}/odoo/logs/odoo-server.log
log_level = info
; Performance
osv_memory_age_limit = 1.0
osv_memory_count_limit = False
; Security
list_db = False
; Localization
default_language = en_US
```

---

## 4. ENVIRONMENT-SPECIFIC CONFIGURATIONS

### 4.1 Development Environment

```hcl
# terraform/environments/dev/terraform.tfvars

environment     = "dev"
project_name    = "smart-distribution-erp"
do_region       = "sgp1"

# Reduced resources for dev
worker_node_size  = "s-2vcpu-4gb"
worker_node_count = 1
worker_min_nodes  = 1
worker_max_nodes  = 2

db_size         = "db-s-2vcpu-4gb"
db_storage_size = 50

# No HA for dev
enable_ha       = false

# DNS
domain          = "smartdistributionbd.com"
```

### 4.2 Production Environment

```hcl
# terraform/environments/production/terraform.tfvars

environment     = "production"
project_name    = "smart-distribution-erp"
do_region       = "sgp1"

# Production resources
worker_node_size  = "s-4vcpu-8gb"
worker_node_count = 3
worker_min_nodes  = 3
worker_max_nodes  = 5

db_node_size    = "s-4vcpu-8gb"
db_node_count   = 1

db_size         = "db-s-4vcpu-8gb"
db_storage_size = 200

# Enable HA
enable_ha       = true

# DNS
domain          = "smartdistributionbd.com"

# Backup retention
backup_retention = 30
```

---

## 5. SECRETS MANAGEMENT

### 5.1 Ansible Vault

```bash
# Create vault file
ansible-vault create ansible/inventory/group_vars/all/vault.yml

# Edit vault file
ansible-vault edit ansible/inventory/group_vars/all/vault.yml

# Encrypt existing file
ansible-vault encrypt ansible/inventory/group_vars/all/secrets.yml
```

```yaml
# ansible/inventory/group_vars/all/vault.yml

vault_db_password: "SecurePassword123!"
vault_odoo_admin_password: "AdminPassword456!"
vault_aws_access_key: "AKIAIOSFODNN7EXAMPLE"
vault_aws_secret_key: "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
vault_smtp_password: "smtp-password"
vault_sentry_token: "sentry-auth-token"
```

### 5.2 Using Vault Variables

```yaml
# ansible/inventory/group_vars/all.yml

# Database password from vault
db_password: "{{ vault_db_password }}"
odoo_admin_password: "{{ vault_odoo_admin_password }}"
```

### 5.3 Running with Vault

```bash
# With password file
ansible-playbook -i inventory/hosts playbooks/site.yml --vault-password-file ~/.vault_pass

# With interactive password
ansible-playbook -i inventory/hosts playbooks/site.yml --ask-vault-pass
```

---

## 6. IaC BEST PRACTICES

### 6.1 Version Control

```bash
# Initialize Git repository
git init

# Add all IaC files
git add terraform/ ansible/
git commit -m "Initial IaC configuration"

# Tag releases
git tag -a v1.0.0 -m "Production infrastructure v1.0.0"
```

### 6.2 State Management

```bash
# Initialize Terraform with remote backend
terraform init

# View current state
terraform state list

# Backup state before changes
terraform state pull > terraform-backup-$(date +%Y%m%d).tfstate
```

### 6.3 Testing Changes

```bash
# Terraform plan
terraform plan -var-file=environments/staging/terraform.tfvars

# Ansible check mode
ansible-playbook -i inventory/hosts playbooks/site.yml --check --diff
```

### 6.4 Modular Design

- Use Terraform modules for reusable components
- Create Ansible roles for specific functions
- Version your modules
- Document module inputs/outputs

---

## 7. EXECUTION PROCEDURES

### 7.1 Terraform Workflow

```bash
# 1. Navigate to environment directory
cd terraform/environments/production

# 2. Initialize Terraform
terraform init

# 3. Validate configuration
terraform validate

# 4. Plan changes
terraform plan -out=tfplan

# 5. Review plan
terraform show tfplan

# 6. Apply changes
terraform apply tfplan

# 7. Verify outputs
terraform output
```

### 7.2 Ansible Workflow

```bash
# 1. Test connectivity
ansible -i inventory/hosts all -m ping

# 2. Run specific playbook
ansible-playbook -i inventory/hosts playbooks/bootstrap.yml

# 3. Run with specific tags
ansible-playbook -i inventory/hosts playbooks/site.yml --tags docker

# 4. Limit to specific hosts
ansible-playbook -i inventory/hosts playbooks/site.yml --limit production

# 5. Run with verbose output
ansible-playbook -i inventory/hosts playbooks/site.yml -vvv
```

### 7.3 Full Deployment Sequence

```bash
#!/bin/bash
# scripts/deploy-infrastructure.sh

set -e

ENVIRONMENT=$1

if [ -z "$ENVIRONMENT" ]; then
    echo "Usage: $0 <environment>"
    exit 1
fi

echo "=== Deploying Infrastructure for $ENVIRONMENT ==="

# 1. Terraform Infrastructure
echo "→ Running Terraform..."
cd terraform/environments/$ENVIRONMENT
terraform init
terraform plan -out=tfplan
terraform apply tfplan

# Capture outputs
K8S_CLUSTER_ID=$(terraform output -raw kubernetes_cluster_id)
DB_HOST=$(terraform output -raw database_host)
cd ../../..

# 2. Update Ansible inventory
echo "→ Updating Ansible inventory..."
echo "$DB_HOST ansible_host=$DB_HOST environment=$ENVIRONMENT" >> ansible/inventory/hosts

# 3. Run Ansible playbooks
echo "→ Running Ansible..."
ansible-playbook -i ansible/inventory/hosts ansible/playbooks/site.yml \
    --limit $ENVIRONMENT \
    --extra-vars "db_host=$DB_HOST"

echo "=== Deployment Complete ==="
echo "Cluster ID: $K8S_CLUSTER_ID"
echo "Database Host: $DB_HOST"
```

### 7.4 Drift Detection

```bash
# Check for Terraform drift
terraform plan -detailed-exitcode
# Exit codes:
# 0 = No changes
# 1 = Error
# 2 = Changes detected

# Check for Ansible drift
ansible-playbook -i inventory/hosts playbooks/site.yml --check --diff
```

---

## 8. APPENDICES

### Appendix A: File Structure Summary

```
iac/
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   ├── versions.tf
│   ├── backend.tf
│   ├── modules/
│   │   ├── networking/
│   │   ├── kubernetes/
│   │   ├── database/
│   │   ├── storage/
│   │   └── dns/
│   └── environments/
│       ├── dev/
│       ├── staging/
│       └── production/
├── ansible/
│   ├── ansible.cfg
│   ├── inventory/
│   │   ├── hosts
│   │   └── group_vars/
│   ├── playbooks/
│   │   ├── site.yml
│   │   ├── bootstrap.yml
│   │   ├── docker.yml
│   │   ├── kubernetes.yml
│   │   ├── postgresql.yml
│   │   ├── odoo.yml
│   │   └── monitoring.yml
│   └── roles/
│       ├── common/
│       ├── docker/
│       ├── k8s-node/
│       ├── postgresql/
│       ├── odoo/
│       ├── nginx/
│       └── monitoring/
└── scripts/
    ├── deploy-infrastructure.sh
    ├── destroy-infrastructure.sh
    └── backup-state.sh
```

### Appendix B: Quick Reference Commands

| Task | Command |
|------|---------|
| Terraform init | `terraform init` |
| Terraform plan | `terraform plan` |
| Terraform apply | `terraform apply` |
| Terraform destroy | `terraform destroy` |
| Ansible ping | `ansible -i inventory/hosts all -m ping` |
| Ansible playbook | `ansible-playbook -i inventory/hosts playbooks/site.yml` |
| Ansible facts | `ansible -i inventory/hosts all -m setup` |
| Encrypt file | `ansible-vault encrypt file.yml` |
| Decrypt file | `ansible-vault decrypt file.yml` |

### Appendix C: Troubleshooting

| Issue | Solution |
|-------|----------|
| Terraform state lock | `terraform force-unlock <LOCK_ID>` |
| Ansible connection refused | Check SSH key and host availability |
| Database connection failed | Verify security group rules |
| Kubectl not working | Run `terraform output` to get kubeconfig |

### Appendix D: Review and Approval

| Version | Date | Author | Changes | Approved By |
|---------|------|--------|---------|-------------|
| 1.0 | 2026-02-03 | Infrastructure Architect | Initial release | |

---

**End of Document - DEPLOY-002 Infrastructure as Code Configuration**
