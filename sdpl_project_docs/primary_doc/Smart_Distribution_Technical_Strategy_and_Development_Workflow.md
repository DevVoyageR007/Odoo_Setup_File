# TECHNICAL STRATEGY AND DEVELOPMENT WORKFLOW
## Smart Distribution ERP Implementation
### Odoo 19 Community Edition with Custom Module Extensions

---

**Document Information**

| Attribute | Details |
|-----------|---------|
| **Document Title** | Technical Strategy and Development Workflow |
| **Project Name** | Smart Distribution UniERP Ver 19.00 Implementation |
| **Client** | Smart Distribution (Pvt.) Ltd |
| **Platform** | Odoo 19 Community Edition |
| **Version** | 1.0 |
| **Date** | February 03, 2026 |
| **Status** | Final for Implementation |
| **Classification** | Technical Reference Document |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Development Team Structure](#2-development-team-structure)
3. [Development Environment Setup](#3-development-environment-setup)
4. [Infrastructure Architecture](#4-infrastructure-architecture)
5. [Version Control Strategy](#5-version-control-strategy)
6. [CI/CD Pipeline Architecture](#6-cicd-pipeline-architecture)
7. [Build System Configuration](#7-build-system-configuration)
8. [Debugging and Testing Protocols](#8-debugging-and-testing-protocols)
9. [Monitoring and Error Tracking](#9-monitoring-and-error-tracking)
10. [Security Implementation](#10-security-implementation)
11. [Development Workflow](#11-development-workflow)
12. [Deployment Strategy](#12-deployment-strategy)
13. [Documentation Standards](#13-documentation-standards)
14. [Appendices](#14-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Project Overview

This document outlines the comprehensive technical strategy and development workflow for implementing Smart Distribution's ERP system built on Odoo 19 Community Edition. The implementation addresses critical business operations including import/distribution (70% revenue), in-house manufacturing (20% revenue), and retail/e-commerce (10% revenue) for an FMCG company with BDT 500+ million annual revenue.

### 1.2 Technical Objectives

| Objective | Target | Measurement |
|-----------|--------|-------------|
| **Development Efficiency** | 40% faster iteration | Sprint velocity metrics |
| **Code Quality** | 90%+ test coverage | Automated coverage reports |
| **Deployment Reliability** | Zero-downtime releases | Deployment success rate |
| **System Performance** | <3 second page loads | APM monitoring |
| **Security Compliance** | OWASP Top 10 adherence | Security audit reports |

### 1.3 Key Custom Modules

| Module | Complexity | Development Time |
|--------|------------|------------------|
| **LC Management Module** | High | 8 weeks |
| **Landing Cost Calculator** | High | 6 weeks |
| **Credit Control Workflow** | Medium | 3 weeks |
| **Bangladesh VAT/AIT Compliance** | Medium | 3 weeks |
| **Mobile Sales Application** | High | 6 weeks |

### 1.4 Success Criteria Alignment

This technical strategy directly supports the RFP/BRD requirements:

- **60% reduction** in LC processing time (7 days → 3 days)
- **95%+ accuracy** in landed cost calculations
- **99% inventory accuracy** across all warehouses
- **Same-day financial reporting** capabilities
- **Annual cost savings:** BDT 6-8 Million

---

## 2. DEVELOPMENT TEAM STRUCTURE

### 2.1 Team Composition

**Team Size:** 3 Members (1 Team Lead + 2 Full-Stack Developers)

```
┌─────────────────────────────────────────────────────────┐
│                    TEAM LEAD                             │
│                  (Senior Developer)                      │
│     Architecture | Code Review | Sprint Planning         │
└────────────────────────┬────────────────────────────────┘
                         │
          ┌──────────────┴──────────────┐
          │                             │
┌─────────┴─────────┐       ┌──────────┴──────────┐
│   DEVELOPER 1     │       │    DEVELOPER 2       │
│  (Backend Focus)  │       │  (Frontend Focus)    │
│  Python/Odoo ORM  │       │  OWL/QWeb/JS         │
│  PostgreSQL       │       │  UI/UX               │
│  API Development  │       │  Report Templates    │
└───────────────────┘       └──────────────────────┘
```

### 2.2 Role Definitions

#### Team Lead Responsibilities

| Area | Responsibilities |
|------|-----------------|
| **Technical Leadership** | Architecture decisions, technology selection, design patterns |
| **Code Quality** | Code reviews, pair programming sessions, technical debt management |
| **Sprint Management** | Sprint planning, daily standups, retrospectives |
| **Stakeholder Communication** | Technical discussions with Smart Distribution IT team |
| **Risk Management** | Technical risk identification and mitigation |
| **Development** | 50% hands-on coding, complex module development |

#### Developer 1 (Backend Focus) Responsibilities

| Area | Responsibilities |
|------|-----------------|
| **Backend Development** | Odoo model development, business logic implementation |
| **Database** | PostgreSQL schema design, query optimization |
| **API Development** | XML-RPC/JSON-RPC endpoints, external integrations |
| **Custom Modules** | LC Management, Landing Cost Calculator core logic |
| **Testing** | Unit tests, integration tests for backend |

#### Developer 2 (Frontend Focus) Responsibilities

| Area | Responsibilities |
|------|-----------------|
| **Frontend Development** | OWL components, QWeb templates, JavaScript widgets |
| **UI/UX Implementation** | Form views, list views, kanban boards, dashboards |
| **Report Design** | PDF report templates, Excel exports |
| **Mobile Interface** | Responsive design, mobile-optimized views |
| **Testing** | UI tests, browser compatibility testing |

### 2.3 Skills Matrix

| Skill | Team Lead | Developer 1 | Developer 2 | Priority |
|-------|-----------|-------------|-------------|----------|
| Python 3.10+ | Expert | Expert | Intermediate | Critical |
| Odoo Framework | Expert | Advanced | Advanced | Critical |
| PostgreSQL | Expert | Advanced | Intermediate | Critical |
| JavaScript/OWL | Advanced | Intermediate | Expert | Critical |
| Docker/K8s | Advanced | Intermediate | Intermediate | High |
| Git/GitHub | Expert | Advanced | Advanced | Critical |
| Linux Administration | Advanced | Intermediate | Intermediate | High |
| Bangladesh Tax/Customs | Intermediate | Intermediate | Basic | High |

### 2.4 Productivity Optimization

**Pair Programming Schedule:**
- Complex features: Team Lead + Developer (rotating)
- Code reviews: Mandatory before merge
- Knowledge sharing: Weekly tech sessions (1 hour)

**Communication Channels:**
- Daily Standup: 15 minutes (9:30 AM BST)
- Sprint Planning: Every 2 weeks (Monday, 2 hours)
- Retrospective: End of sprint (Friday, 1 hour)
- Slack/Teams: Real-time communication

---

## 3. DEVELOPMENT ENVIRONMENT SETUP

### 3.1 Hardware Requirements

#### Developer Workstation Specifications

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **CPU** | Intel i5 / AMD Ryzen 5 (8 cores) | Intel i7 / AMD Ryzen 7 (12+ cores) |
| **RAM** | 16 GB | 32 GB |
| **Storage** | 256 GB SSD | 512 GB NVMe SSD |
| **Display** | Full HD (1920x1080) | 4K or Dual Monitor |
| **Network** | 100 Mbps | Gigabit Ethernet |

### 3.2 Operating System Configuration

**Primary OS:** Ubuntu 24.04 LTS (Noble Numbat)

```bash
# System Update
sudo apt update && sudo apt upgrade -y

# Essential Development Tools
sudo apt install -y \
    build-essential \
    git \
    curl \
    wget \
    vim \
    htop \
    net-tools \
    software-properties-common \
    apt-transport-https

# Python 3.11 Installation
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt install -y python3.11 python3.11-venv python3.11-dev python3-pip

# PostgreSQL 15 Installation
sudo sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'
wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -
sudo apt update
sudo apt install -y postgresql-15 postgresql-contrib-15

# Node.js 20 LTS
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

# Docker Installation
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Essential Libraries for Odoo
sudo apt install -y \
    libxml2-dev \
    libxslt1-dev \
    libevent-dev \
    libsasl2-dev \
    libldap2-dev \
    libpq-dev \
    libjpeg-dev \
    zlib1g-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    wkhtmltopdf
```

### 3.3 VS Code Configuration

#### Essential Extensions

| Extension | Purpose | Publisher |
|-----------|---------|-----------|
| **Python** | Python language support | Microsoft |
| **Pylance** | Python language server | Microsoft |
| **Python Debugger** | Debug Python applications | Microsoft |
| **GitLens** | Git supercharged | GitKraken |
| **Docker** | Docker container management | Microsoft |
| **PostgreSQL** | Database management | Chris Kolkman |
| **Remote - SSH** | Remote development | Microsoft |
| **ESLint** | JavaScript linting | Microsoft |
| **Prettier** | Code formatting | Prettier |
| **XML Tools** | XML formatting and validation | Josh Johnson |
| **YAML** | YAML support | Red Hat |
| **Markdown All in One** | Markdown editing | Yu Zhang |
| **Thunder Client** | REST API testing | Ranga Vadhineni |
| **Error Lens** | Inline error display | Alexander |
| **Todo Tree** | TODO/FIXME tracking | Gruntfuggly |
| **Odoo Snippets** | Odoo code snippets | mstuttgart |
| **Better Comments** | Comment annotations | Aaron Bond |

#### VS Code Settings (settings.json)

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
    "python.analysis.typeCheckingMode": "basic",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.linting.pylintArgs": [
        "--load-plugins=pylint_odoo",
        "--disable=C0114,C0115,C0116"
    ],
    "python.formatting.provider": "black",
    "python.formatting.blackArgs": ["--line-length", "120"],
    "editor.formatOnSave": true,
    "editor.rulers": [120],
    "editor.tabSize": 4,
    "editor.insertSpaces": true,
    "files.trimTrailingWhitespace": true,
    "files.insertFinalNewline": true,
    "files.associations": {
        "*.xml": "xml"
    },
    "emmet.includeLanguages": {
        "xml": "html"
    },
    "git.autofetch": true,
    "gitlens.codeLens.enabled": true,
    "terminal.integrated.defaultProfile.linux": "bash",
    "[python]": {
        "editor.defaultFormatter": "ms-python.black-formatter",
        "editor.formatOnSave": true
    },
    "[javascript]": {
        "editor.defaultFormatter": "esbenp.prettier-vscode",
        "editor.formatOnSave": true
    },
    "[xml]": {
        "editor.defaultFormatter": "redhat.vscode-xml",
        "editor.formatOnSave": true
    }
}
```

#### Launch Configuration (launch.json)

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Odoo: Debug Server",
            "type": "debugpy",
            "request": "launch",
            "program": "${workspaceFolder}/odoo/odoo-bin",
            "args": [
                "-c", "${workspaceFolder}/config/odoo.conf",
                "--dev=reload,xml"
            ],
            "cwd": "${workspaceFolder}",
            "env": {
                "PYTHONPATH": "${workspaceFolder}"
            },
            "console": "integratedTerminal",
            "justMyCode": false
        },
        {
            "name": "Odoo: Debug Tests",
            "type": "debugpy",
            "request": "launch",
            "program": "${workspaceFolder}/odoo/odoo-bin",
            "args": [
                "-c", "${workspaceFolder}/config/odoo.conf",
                "--test-enable",
                "--stop-after-init",
                "-i", "sd_lc_management"
            ],
            "cwd": "${workspaceFolder}",
            "console": "integratedTerminal"
        },
        {
            "name": "Odoo: Update Module",
            "type": "debugpy",
            "request": "launch",
            "program": "${workspaceFolder}/odoo/odoo-bin",
            "args": [
                "-c", "${workspaceFolder}/config/odoo.conf",
                "-u", "${input:moduleName}",
                "--stop-after-init"
            ],
            "cwd": "${workspaceFolder}",
            "console": "integratedTerminal"
        }
    ],
    "inputs": [
        {
            "id": "moduleName",
            "description": "Module name to update",
            "type": "promptString",
            "default": "sd_lc_management"
        }
    ]
}
```

### 3.4 Odoo Development Setup

#### Directory Structure

```
/home/developer/smart-distribution-erp/
├── odoo/                          # Odoo 19 CE source
│   ├── addons/                    # Core addons
│   └── odoo-bin                   # Odoo executable
├── enterprise/                    # (Not used - CE only)
├── custom_addons/                 # Smart Distribution modules
│   ├── sd_lc_management/          # LC Management module
│   ├── sd_landing_cost/           # Landing Cost Calculator
│   ├── sd_bangladesh_vat/         # VAT/AIT compliance
│   ├── sd_mobile_sales/           # Mobile sales app
│   ├── sd_reports/                # Reports & dashboards
│   └── sd_theme/                  # Custom theme
│   # v2.0: sd_credit_control removed → OCA account_credit_control + partner_credit_limit
├── config/
│   ├── odoo.conf                  # Development config
│   ├── odoo-staging.conf          # Staging config
│   └── odoo-production.conf       # Production config
├── data/
│   ├── hs_codes/                  # HS code database
│   └── exchange_rates/            # Exchange rate data
├── scripts/
│   ├── setup.sh                   # Development setup
│   ├── backup.sh                  # Database backup
│   └── deploy.sh                  # Deployment script
├── docker/
│   ├── Dockerfile                 # Odoo Docker image
│   ├── docker-compose.yml         # Development compose
│   └── docker-compose.prod.yml    # Production compose
├── tests/
│   ├── unit/                      # Unit tests
│   ├── integration/               # Integration tests
│   └── e2e/                       # End-to-end tests
├── docs/
│   ├── api/                       # API documentation
│   └── user/                      # User manuals
├── venv/                          # Python virtual environment
├── requirements.txt               # Python dependencies
├── .gitignore
├── .gitlab-ci.yml                 # CI/CD configuration
└── README.md
```

#### Odoo Configuration File (odoo.conf)

```ini
[options]
; Admin password for database management
admin_passwd = $tr0ng_@dm1n_p@ss!

; Database configuration
db_host = localhost
db_port = 5432
db_user = odoo
db_password = odoo_dev_password
db_name = smart_distribution_dev
db_template = template1
db_maxconn = 64

; Server configuration
http_port = 8069
longpolling_port = 8072
proxy_mode = False

; Addons path
addons_path = /home/developer/smart-distribution-erp/odoo/addons,/home/developer/smart-distribution-erp/custom_addons

; Logging
log_level = debug
log_handler = :DEBUG
logfile = /var/log/odoo/odoo-server.log
logrotate = True

; Performance
workers = 0
max_cron_threads = 1
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_time_cpu = 600
limit_time_real = 1200

; Development options
dev_mode = reload,xml
```

---

## 4. INFRASTRUCTURE ARCHITECTURE

### 4.1 Environment Overview

```
┌──────────────────────────────────────────────────────────────────────────┐
│                        INFRASTRUCTURE ARCHITECTURE                         │
└──────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │   DEVELOPERS    │
                              │  (3 Workstations)│
                              └────────┬────────┘
                                       │
                              ┌────────▼────────┐
                              │   GitHub        │
                              │   Repository    │
                              └────────┬────────┘
                                       │
              ┌────────────────────────┼────────────────────────┐
              │                        │                        │
     ┌────────▼────────┐      ┌────────▼────────┐      ┌────────▼────────┐
     │   BUILD SERVER  │      │ STAGING SERVER  │      │ PRODUCTION      │
     │   (CI/CD)       │      │                 │      │ SERVER          │
     │                 │      │                 │      │                 │
     │ Docker Registry │      │ UAT Testing     │      │ Live System     │
     │ Jenkins/GitLab  │      │ Performance     │      │ User Access     │
     │ Test Runners    │      │ Testing         │      │                 │
     └─────────────────┘      └────────┬────────┘      └────────┬────────┘
                                       │                        │
                              ┌────────▼────────┐      ┌────────▼────────┐
                              │ STAGING DB      │      │ PRODUCTION DB   │
                              │ PostgreSQL 15   │      │ PostgreSQL 15   │
                              │ (Replica)       │      │ (Master)        │
                              └─────────────────┘      └─────────────────┘
```

### 4.2 Server Specifications

#### Local Database Server

**Purpose:** Shared development database for team collaboration

| Specification | Value |
|---------------|-------|
| **Role** | Development database server |
| **OS** | Ubuntu 24.04 LTS Server |
| **CPU** | 4 vCPU |
| **RAM** | 8 GB |
| **Storage** | 100 GB SSD |
| **Database** | PostgreSQL 15 |
| **Network** | Local network only |

**PostgreSQL Configuration:**

```ini
# postgresql.conf optimized for development
shared_buffers = 2GB
effective_cache_size = 4GB
work_mem = 64MB
maintenance_work_mem = 512MB
max_connections = 50
wal_level = replica
max_wal_senders = 3
```

#### Development Server

**Purpose:** Local Odoo instance for feature development

| Specification | Value |
|---------------|-------|
| **Role** | Development Odoo server |
| **Location** | Developer workstation (Docker) |
| **Resources** | Docker container (4GB RAM, 2 CPU) |
| **Database** | Connects to local DB server |
| **Access** | localhost:8069 |

#### Staging Server

**Purpose:** Pre-production testing environment, UAT validation

| Specification | Value |
|---------------|-------|
| **Role** | Staging/UAT environment |
| **Provider** | DigitalOcean / AWS / Linode |
| **OS** | Ubuntu 24.04 LTS Server |
| **CPU** | 4 vCPU |
| **RAM** | 16 GB |
| **Storage** | 200 GB SSD |
| **Network** | Public IP with firewall |

**Services:**
- Odoo 19 CE (staging instance)
- PostgreSQL 15 (staging database)
- Nginx (reverse proxy)
- Redis (session caching)

#### Build Server

**Purpose:** CI/CD pipeline execution, automated testing, Docker image building

| Specification | Value |
|---------------|-------|
| **Role** | CI/CD build server |
| **Provider** | Self-hosted / GitHub Actions / GitLab CI |
| **OS** | Ubuntu 24.04 LTS Server |
| **CPU** | 8 vCPU |
| **RAM** | 16 GB |
| **Storage** | 500 GB SSD |
| **Tools** | Docker, Jenkins/GitLab Runner, npm, Python |

**Key Capabilities:**
- Docker image building and registry
- Automated test execution
- Static code analysis
- Security scanning
- Artifact generation

#### Production Server

**Purpose:** Live system for Smart Distribution operations

| Specification | Minimum | Recommended |
|---------------|---------|-------------|
| **Provider** | DigitalOcean / AWS | AWS / Azure |
| **OS** | Ubuntu 24.04 LTS | Ubuntu 24.04 LTS |
| **CPU** | 8 vCPU | 16 vCPU |
| **RAM** | 32 GB | 64 GB |
| **Storage** | 500 GB NVMe SSD | 1 TB NVMe SSD |
| **Backup Storage** | 1 TB | 2 TB |
| **Network** | 1 Gbps | 10 Gbps |

### 4.3 Network Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                    NETWORK TOPOLOGY                             │
└────────────────────────────────────────────────────────────────┘

    Internet
        │
        ▼
┌───────────────────┐
│   CloudFlare      │  DDoS Protection, CDN
│   (WAF + CDN)     │
└────────┬──────────┘
         │
         ▼
┌───────────────────┐
│   Load Balancer   │  SSL Termination
│   (Nginx/HAProxy) │  Port 443 (HTTPS)
└────────┬──────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌───────┐ ┌───────┐
│Odoo 1 │ │Odoo 2 │  Application Servers
│Worker │ │Worker │  (Horizontal Scaling)
└───┬───┘ └───┬───┘
    │         │
    └────┬────┘
         │
         ▼
┌───────────────────┐
│    Redis          │  Session Store
│    (Cache)        │  Long Polling
└────────┬──────────┘
         │
         ▼
┌───────────────────┐
│   PostgreSQL      │  Primary Database
│   (Primary)       │
└────────┬──────────┘
         │
         ▼
┌───────────────────┐
│   PostgreSQL      │  Read Replica
│   (Replica)       │  Reporting Queries
└───────────────────┘
```

---

## 5. VERSION CONTROL STRATEGY

### 5.1 Git Workflow

**Branching Model:** GitFlow (Modified for Odoo development)

```
┌─────────────────────────────────────────────────────────────────────┐
│                        GITFLOW BRANCHING MODEL                       │
└─────────────────────────────────────────────────────────────────────┘

main (production)
  │
  │ ◄──────────────────────────────────────── hotfix/critical-bug
  │                                                    │
  ├──────────────────────────────────────────────────►│
  │                                                    │
staging (pre-production)
  │
  │ ◄──────────────────────────────────────── release/v1.0.0
  │                                                    │
  ├──────────────────────────────────────────────────►│
  │                                                    │
develop (integration)
  │
  │ ◄── feature/sd-001-lc-management
  │ ◄── feature/sd-002-landing-cost
  │ ◄── feature/sd-003-credit-control
  │ ◄── bugfix/sd-100-lc-validation
  │
  └───────────────────────────────────────────────────►
```

### 5.2 Branch Naming Convention

| Branch Type | Pattern | Example |
|-------------|---------|---------|
| **Feature** | `feature/sd-{ticket}-{description}` | `feature/sd-001-lc-management` |
| **Bugfix** | `bugfix/sd-{ticket}-{description}` | `bugfix/sd-100-lc-validation-error` |
| **Hotfix** | `hotfix/sd-{ticket}-{description}` | `hotfix/sd-200-payment-calculation` |
| **Release** | `release/v{major}.{minor}.{patch}` | `release/v1.0.0` |

### 5.3 Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting, missing semicolons, etc.
- `refactor`: Code change that neither fixes a bug nor adds a feature
- `perf`: Performance improvement
- `test`: Adding tests
- `chore`: Build process or auxiliary tool changes

**Example:**

```
feat(lc-management): implement LC creation workflow

- Add LC model with all required fields
- Implement state machine for LC lifecycle
- Add form and list views
- Create approval workflow for LC opening

Closes #SD-001
```

### 5.4 GitHub Repository Structure

```
smart-distribution-erp/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml              # CI pipeline
│   │   ├── cd-staging.yml      # Staging deployment
│   │   ├── cd-production.yml   # Production deployment
│   │   └── security-scan.yml   # Security scanning
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── CODEOWNERS
├── custom_addons/
│   ├── sd_lc_management/
│   ├── sd_landing_cost/
│   └── ...
├── docker/
├── scripts/
├── tests/
├── docs/
├── .gitignore
├── .pre-commit-config.yaml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

### 5.5 Code Review Process

```
┌─────────────────────────────────────────────────────────────────────┐
│                      CODE REVIEW WORKFLOW                            │
└─────────────────────────────────────────────────────────────────────┘

Developer creates branch
         │
         ▼
┌─────────────────┐
│ Local Development│
│ & Testing        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Push to GitHub   │
│ Open PR          │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Automated CI     │  ◄── Lint, Test, Build
│ Checks           │
└────────┬────────┘
         │
    Pass │ Fail?
         │
         ▼
┌─────────────────┐
│ Code Review by   │  ◄── Team Lead / Senior Dev
│ Reviewer         │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
  Approve   Request
    │       Changes
    │         │
    │         ▼
    │    ┌─────────┐
    │    │ Update  │
    │    │ Code    │
    │    └────┬────┘
    │         │
    └─────────┘
         │
         ▼
┌─────────────────┐
│ Merge to develop │
└─────────────────┘
```

**Review Checklist:**
- [ ] Code follows Odoo coding standards
- [ ] Unit tests added/updated
- [ ] No hardcoded values
- [ ] Security rules implemented
- [ ] Documentation updated
- [ ] No debug code
- [ ] Migrations tested

---

## 6. CI/CD PIPELINE ARCHITECTURE

### 6.1 Pipeline Overview

```yaml
# .github/workflows/ci.yml
name: Smart Distribution ERP CI/CD

on:
  push:
    branches: [develop, staging, main]
  pull_request:
    branches: [develop]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: smart-distribution/erp

jobs:
  # Stage 1: Code Quality
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          pip install flake8 pylint pylint-odoo black isort
      - name: Run linters
        run: |
          flake8 custom_addons/ --max-line-length=120
          pylint custom_addons/ --load-plugins=pylint_odoo
          black --check custom_addons/
          isort --check-only custom_addons/

  # Stage 2: Security Scan
  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run Trivy vulnerability scanner
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: 'fs'
          scan-ref: '.'
          severity: 'CRITICAL,HIGH'
      - name: Run Bandit security linter
        run: |
          pip install bandit
          bandit -r custom_addons/ -ll

  # Stage 3: Unit Tests
  test:
    runs-on: ubuntu-latest
    needs: [lint]
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install Odoo dependencies
        run: |
          pip install -r requirements.txt
          pip install coverage pytest pytest-odoo
      - name: Run unit tests
        run: |
          coverage run --source=custom_addons -m pytest tests/unit/
          coverage report --fail-under=80
          coverage xml
      - name: Upload coverage report
        uses: codecov/codecov-action@v4

  # Stage 4: Integration Tests
  integration-test:
    runs-on: ubuntu-latest
    needs: [test]
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: test_db
        ports:
          - 5432:5432
    steps:
      - uses: actions/checkout@v4
      - name: Run integration tests
        run: |
          python odoo/odoo-bin -c config/odoo-test.conf \
            --test-enable --stop-after-init \
            -i sd_lc_management,sd_landing_cost

  # Stage 5: Build Docker Image
  build:
    runs-on: ubuntu-latest
    needs: [test, security]
    steps:
      - uses: actions/checkout@v4
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3
      - name: Login to GitHub Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - name: Build and push Docker image
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: |
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest
          cache-from: type=gha
          cache-to: type=gha,mode=max

  # Stage 6: Deploy to Staging
  deploy-staging:
    runs-on: ubuntu-latest
    needs: [build, integration-test]
    if: github.ref == 'refs/heads/staging'
    environment: staging
    steps:
      - name: Deploy to Staging Server
        uses: appleboy/ssh-action@v1.0.0
        with:
          host: ${{ secrets.STAGING_HOST }}
          username: ${{ secrets.STAGING_USER }}
          key: ${{ secrets.STAGING_SSH_KEY }}
          script: |
            cd /opt/smart-distribution-erp
            docker-compose pull
            docker-compose up -d
            docker-compose exec -T web odoo -u all --stop-after-init

  # Stage 7: Deploy to Production
  deploy-production:
    runs-on: ubuntu-latest
    needs: [deploy-staging]
    if: github.ref == 'refs/heads/main'
    environment: production
    steps:
      - name: Deploy to Production
        uses: appleboy/ssh-action@v1.0.0
        with:
          host: ${{ secrets.PRODUCTION_HOST }}
          username: ${{ secrets.PRODUCTION_USER }}
          key: ${{ secrets.PRODUCTION_SSH_KEY }}
          script: |
            cd /opt/smart-distribution-erp
            ./scripts/backup.sh pre-deploy
            docker-compose pull
            docker-compose up -d --no-deps web
            docker-compose exec -T web odoo -u all --stop-after-init
```

### 6.2 Docker Configuration

#### Dockerfile

```dockerfile
# Dockerfile for Smart Distribution ERP
FROM odoo:19.0

USER root

# Install additional dependencies
RUN apt-get update && apt-get install -y \
    wkhtmltopdf \
    python3-dev \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt

# Copy custom addons
COPY custom_addons /mnt/extra-addons

# Set permissions
RUN chown -R odoo:odoo /mnt/extra-addons

USER odoo

# Expose ports
EXPOSE 8069 8072

# Set entrypoint
ENTRYPOINT ["/entrypoint.sh"]
CMD ["odoo"]
```

#### Docker Compose (Development)

```yaml
# docker-compose.yml
version: '3.8'

services:
  web:
    build:
      context: .
      dockerfile: docker/Dockerfile
    depends_on:
      - db
      - redis
    ports:
      - "8069:8069"
      - "8072:8072"
    volumes:
      - odoo-data:/var/lib/odoo
      - ./custom_addons:/mnt/extra-addons
      - ./config/odoo.conf:/etc/odoo/odoo.conf
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=odoo
    command: odoo --dev=reload,xml

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_USER=odoo
      - POSTGRES_PASSWORD=odoo
    volumes:
      - postgres-data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis-data:/data

  pgadmin:
    image: dpage/pgadmin4
    environment:
      - PGADMIN_DEFAULT_EMAIL=admin@smartdistribution.com
      - PGADMIN_DEFAULT_PASSWORD=admin
    ports:
      - "5050:80"
    depends_on:
      - db

volumes:
  odoo-data:
  postgres-data:
  redis-data:
```

### 6.3 Kubernetes Configuration (Production)

```yaml
# k8s/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-web
  labels:
    app: odoo
spec:
  replicas: 2
  selector:
    matchLabels:
      app: odoo
  template:
    metadata:
      labels:
        app: odoo
    spec:
      containers:
      - name: odoo
        image: ghcr.io/smart-distribution/erp:latest
        ports:
        - containerPort: 8069
        - containerPort: 8072
        env:
        - name: HOST
          valueFrom:
            secretKeyRef:
              name: odoo-secrets
              key: db-host
        - name: USER
          valueFrom:
            secretKeyRef:
              name: odoo-secrets
              key: db-user
        - name: PASSWORD
          valueFrom:
            secretKeyRef:
              name: odoo-secrets
              key: db-password
        resources:
          requests:
            memory: "2Gi"
            cpu: "500m"
          limits:
            memory: "4Gi"
            cpu: "2000m"
        livenessProbe:
          httpGet:
            path: /web/health
            port: 8069
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /web/health
            port: 8069
          initialDelaySeconds: 5
          periodSeconds: 5
        volumeMounts:
        - name: odoo-data
          mountPath: /var/lib/odoo
      volumes:
      - name: odoo-data
        persistentVolumeClaim:
          claimName: odoo-pvc

---
apiVersion: v1
kind: Service
metadata:
  name: odoo-service
spec:
  selector:
    app: odoo
  ports:
  - name: http
    port: 8069
    targetPort: 8069
  - name: longpolling
    port: 8072
    targetPort: 8072
  type: ClusterIP

---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: odoo-ingress
  annotations:
    kubernetes.io/ingress.class: nginx
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  tls:
  - hosts:
    - erp.smartdistributionbd.com
    secretName: odoo-tls
  rules:
  - host: erp.smartdistributionbd.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: odoo-service
            port:
              number: 8069
```

---

## 7. BUILD SYSTEM CONFIGURATION

### 7.1 Build Tool Evaluation

| Tool | Use Case | Pros | Cons | Recommendation |
|------|----------|------|------|----------------|
| **Vite** | Frontend asset bundling | Fast HMR, ES modules | Limited Odoo integration | ⭐ Use for custom JS widgets |
| **Webpack** | Complex bundling | Mature ecosystem | Slower than Vite | Use if needed |
| **Odoo Asset Pipeline** | Default Odoo assets | Native integration | Limited optimization | ✅ Primary for Odoo |
| **esbuild** | Fast JS bundling | Extremely fast | Less features | Use via Vite |

### 7.2 Vite Configuration for Custom Components

```javascript
// vite.config.js
import { defineConfig } from 'vite'

export default defineConfig({
  build: {
    outDir: 'custom_addons/sd_theme/static/dist',
    lib: {
      entry: 'src/main.js',
      name: 'SDWidgets',
      fileName: 'sd-widgets'
    },
    rollupOptions: {
      external: ['owl'],
      output: {
        globals: {
          owl: 'owl'
        }
      }
    }
  },
  server: {
    proxy: {
      '/web': 'http://localhost:8069'
    }
  }
})
```

### 7.3 Asset Compilation Pipeline

```bash
#!/bin/bash
# scripts/build-assets.sh

echo "Building Smart Distribution custom assets..."

# Install Node dependencies
npm ci

# Build custom widgets with Vite
npm run build

# Compile SCSS
sass custom_addons/sd_theme/static/src/scss:custom_addons/sd_theme/static/dist/css

# Run Odoo asset compilation
python3 odoo/odoo-bin -c config/odoo.conf \
  --stop-after-init \
  -u sd_theme

echo "Asset build complete!"
```

---

## 8. DEBUGGING AND TESTING PROTOCOLS

### 8.1 Chrome DevTools Integration

#### Odoo Debugging Setup

```javascript
// Enable Odoo debug mode in browser console
odoo.define('sd_debug.tools', function (require) {
    "use strict";

    const core = require('web.core');
    const session = require('web.session');

    // Enable debug assets
    if (session.debug) {
        console.log('Smart Distribution Debug Mode Active');
        
        // Custom debug toolbar
        const debugInfo = {
            user: session.uid,
            company: session.company_id,
            modules: odoo.remaining_modules,
        };
        console.table(debugInfo);
    }
});
```

#### Chrome DevTools Configuration

| Feature | Usage |
|---------|-------|
| **Network Tab** | Monitor XML-RPC calls, analyze API performance |
| **Sources Tab** | Debug OWL components, set breakpoints |
| **Console** | Execute `odoo.debug = true`, access Odoo internals |
| **Performance Tab** | Profile page load, identify bottlenecks |
| **Application Tab** | Inspect session storage, cookies |

### 8.2 Python Debugging

#### VS Code Debug Configuration

```json
{
    "name": "Odoo: Attach to Process",
    "type": "debugpy",
    "request": "attach",
    "connect": {
        "host": "localhost",
        "port": 5678
    },
    "pathMappings": [
        {
            "localRoot": "${workspaceFolder}",
            "remoteRoot": "/opt/odoo"
        }
    ]
}
```

#### Debug Decorators

```python
# custom_addons/sd_core/utils/debug.py
import functools
import logging
import time

_logger = logging.getLogger(__name__)

def debug_method(func):
    """Decorator to log method execution for debugging"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        _logger.debug(f"[DEBUG] Entering {func.__name__}")
        _logger.debug(f"[DEBUG] Args: {args}, Kwargs: {kwargs}")
        
        try:
            result = func(*args, **kwargs)
            _logger.debug(f"[DEBUG] {func.__name__} returned: {result}")
            return result
        except Exception as e:
            _logger.error(f"[DEBUG] {func.__name__} raised: {e}")
            raise
        finally:
            elapsed = time.time() - start_time
            _logger.debug(f"[DEBUG] {func.__name__} took {elapsed:.3f}s")
    
    return wrapper

# Usage in models
class LCManagement(models.Model):
    _name = 'lc.management'
    
    @debug_method
    def calculate_landed_cost(self):
        # Method implementation
        pass
```

### 8.3 Testing Framework

#### Test Structure

```
tests/
├── unit/
│   ├── test_lc_management.py
│   ├── test_landing_cost.py
│   └── test_credit_control.py
├── integration/
│   ├── test_lc_to_landing_cost.py
│   └── test_full_import_workflow.py
├── e2e/
│   ├── test_browser_lc_creation.py
│   └── test_mobile_sales.py
├── fixtures/
│   ├── lc_data.json
│   └── product_data.json
├── conftest.py
└── pytest.ini
```

#### Unit Test Example

```python
# tests/unit/test_lc_management.py
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError

class TestLCManagement(TransactionCase):
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.LCModel = cls.env['lc.management']
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Supplier',
            'supplier_rank': 1,
        })
        cls.currency = cls.env.ref('base.USD')
    
    def test_lc_creation(self):
        """Test LC record creation with valid data"""
        lc = self.LCModel.create({
            'name': 'LC-TEST-001',
            'supplier_id': self.partner.id,
            'lc_value': 50000.00,
            'currency_id': self.currency.id,
            'lc_type': 'sight',
            'expiry_date': '2026-06-30',
        })
        self.assertEqual(lc.state, 'draft')
        self.assertEqual(lc.lc_value, 50000.00)
    
    def test_lc_state_transition(self):
        """Test LC state machine transitions"""
        lc = self.LCModel.create({
            'name': 'LC-TEST-002',
            'supplier_id': self.partner.id,
            'lc_value': 25000.00,
            'currency_id': self.currency.id,
        })
        
        # Draft -> Submitted
        lc.action_submit_to_bank()
        self.assertEqual(lc.state, 'submitted')
        
        # Submitted -> Opened
        lc.action_lc_opened()
        self.assertEqual(lc.state, 'opened')
    
    def test_lc_validation(self):
        """Test LC validation constraints"""
        with self.assertRaises(ValidationError):
            self.LCModel.create({
                'name': 'LC-INVALID',
                'supplier_id': self.partner.id,
                'lc_value': -100.00,  # Invalid negative value
                'currency_id': self.currency.id,
            })
```

#### Integration Test Example

```python
# tests/integration/test_lc_to_landing_cost.py
from odoo.tests.common import TransactionCase

class TestLCToLandingCost(TransactionCase):
    
    def test_full_import_workflow(self):
        """Test complete workflow from PO -> LC -> Landing Cost -> Inventory"""
        # Create Purchase Order
        po = self.env['purchase.order'].create({
            'partner_id': self.supplier.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_qty': 1000,
                'price_unit': 5.00,
            })]
        })
        po.button_confirm()
        
        # Create LC from PO
        lc = self.env['lc.management'].create_from_po(po)
        self.assertEqual(lc.purchase_order_id, po)
        
        # Open LC
        lc.action_lc_opened()
        
        # Receive goods
        picking = po.picking_ids[0]
        picking.action_confirm()
        picking.action_assign()
        picking.button_validate()
        
        # Create Landing Cost
        landing_cost = self.env['sd.landing.cost'].create({
            'lc_id': lc.id,
            'cif_value': 5500.00,
            'customs_duty': 825.00,
            'supplementary_duty': 316.25,
            'vat': 994.69,
        })
        landing_cost.action_calculate()
        landing_cost.action_validate()
        
        # Verify product cost updated
        self.assertGreater(self.product.standard_price, 5.00)
```

### 8.4 Browser Preview Setup

```bash
# Install browser-sync for live preview
npm install -g browser-sync

# Start browser-sync proxy
browser-sync start \
  --proxy "localhost:8069" \
  --files "custom_addons/**/*.xml,custom_addons/**/*.js,custom_addons/**/*.css" \
  --no-notify
```

---

## 9. MONITORING AND ERROR TRACKING

### 9.1 Application Performance Monitoring (APM)

#### Sentry Integration

```python
# custom_addons/sd_core/__init__.py
import sentry_sdk
from sentry_sdk.integrations.logging import LoggingIntegration

sentry_sdk.init(
    dsn="https://your-sentry-dsn@sentry.io/project",
    environment="production",
    traces_sample_rate=0.1,
    integrations=[
        LoggingIntegration(
            level=logging.INFO,
            event_level=logging.ERROR
        ),
    ],
)
```

### 9.2 Logging Configuration

```python
# config/logging.conf
[loggers]
keys=root,odoo,smart_distribution

[handlers]
keys=consoleHandler,fileHandler,jsonHandler

[formatters]
keys=standardFormatter,jsonFormatter

[logger_root]
level=WARNING
handlers=consoleHandler

[logger_odoo]
level=INFO
handlers=fileHandler
qualname=odoo
propagate=0

[logger_smart_distribution]
level=DEBUG
handlers=fileHandler,jsonHandler
qualname=odoo.addons.sd_
propagate=0

[handler_consoleHandler]
class=StreamHandler
level=INFO
formatter=standardFormatter
args=(sys.stdout,)

[handler_fileHandler]
class=handlers.RotatingFileHandler
level=DEBUG
formatter=standardFormatter
args=('/var/log/odoo/odoo.log', 'a', 10485760, 5)

[handler_jsonHandler]
class=handlers.RotatingFileHandler
level=INFO
formatter=jsonFormatter
args=('/var/log/odoo/odoo.json.log', 'a', 10485760, 5)

[formatter_standardFormatter]
format=%(asctime)s %(levelname)s %(name)s: %(message)s
datefmt=%Y-%m-%d %H:%M:%S

[formatter_jsonFormatter]
class=pythonjsonlogger.jsonlogger.JsonFormatter
format=%(asctime)s %(levelname)s %(name)s %(message)s
```

### 9.3 Monitoring Stack

```yaml
# docker-compose.monitoring.yml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:v2.45.0
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus-data:/prometheus
    ports:
      - "9090:9090"

  grafana:
    image: grafana/grafana:10.0.0
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana-data:/var/lib/grafana
      - ./grafana/dashboards:/var/lib/grafana/dashboards
    ports:
      - "3000:3000"

  loki:
    image: grafana/loki:2.8.0
    ports:
      - "3100:3100"
    volumes:
      - loki-data:/loki

  promtail:
    image: grafana/promtail:2.8.0
    volumes:
      - /var/log/odoo:/var/log/odoo
      - ./promtail.yml:/etc/promtail/config.yml

volumes:
  prometheus-data:
  grafana-data:
  loki-data:
```

### 9.4 Health Check Endpoints

```python
# custom_addons/sd_core/controllers/health.py
from odoo import http
from odoo.http import request
import psutil

class HealthController(http.Controller):
    
    @http.route('/web/health', auth='none', type='json')
    def health_check(self):
        """Health check endpoint for load balancer"""
        return {
            'status': 'healthy',
            'timestamp': fields.Datetime.now(),
            'version': request.env['ir.module.module'].sudo().search([
                ('name', '=', 'sd_core')
            ]).installed_version,
        }
    
    @http.route('/web/health/detailed', auth='user', type='json')
    def detailed_health(self):
        """Detailed health metrics for monitoring"""
        return {
            'status': 'healthy',
            'database': self._check_database(),
            'memory': {
                'used': psutil.virtual_memory().percent,
                'available': psutil.virtual_memory().available,
            },
            'cpu': psutil.cpu_percent(),
            'disk': psutil.disk_usage('/').percent,
        }
    
    def _check_database(self):
        try:
            request.env.cr.execute("SELECT 1")
            return {'status': 'connected'}
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
```

---

## 10. SECURITY IMPLEMENTATION

### 10.1 Security Checklist

| Category | Requirement | Implementation |
|----------|-------------|----------------|
| **Authentication** | Password complexity | Odoo password policy module |
| **Authentication** | 2FA for admin | OCA two_factor_auth module |
| **Authorization** | RBAC | Odoo groups and record rules |
| **Data Protection** | Encryption at rest | PostgreSQL encryption |
| **Data Protection** | Encryption in transit | SSL/TLS via Nginx |
| **Audit** | Activity logging | Odoo audit trail |
| **Input Validation** | SQL injection prevention | ORM parameterized queries |
| **Input Validation** | XSS prevention | QWeb auto-escaping |

### 10.2 Security Configuration

```python
# custom_addons/sd_core/security/security.xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Security Groups -->
    <record id="group_sd_lc_user" model="res.groups">
        <field name="name">LC User</field>
        <field name="category_id" ref="base.module_category_operations"/>
    </record>
    
    <record id="group_sd_lc_manager" model="res.groups">
        <field name="name">LC Manager</field>
        <field name="category_id" ref="base.module_category_operations"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_lc_user'))]"/>
    </record>
    
    <!-- Record Rules -->
    <record id="rule_lc_user_own_company" model="ir.rule">
        <field name="name">LC: User can see own company LCs</field>
        <field name="model_id" ref="model_lc_management"/>
        <field name="domain_force">[('company_id', '=', user.company_id.id)]</field>
        <field name="groups" eval="[(4, ref('group_sd_lc_user'))]"/>
    </record>
</odoo>
```

### 10.3 SSL/TLS Configuration

```nginx
# nginx/ssl.conf
server {
    listen 443 ssl http2;
    server_name erp.smartdistributionbd.com;
    
    ssl_certificate /etc/letsencrypt/live/erp.smartdistributionbd.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/erp.smartdistributionbd.com/privkey.pem;
    
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
    
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 1d;
    ssl_session_tickets off;
    
    # HSTS
    add_header Strict-Transport-Security "max-age=63072000" always;
    
    # Security headers
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header X-XSS-Protection "1; mode=block";
    add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline';";
    
    location / {
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

---

## 11. DEVELOPMENT WORKFLOW

### 11.1 Sprint Cycle

```
┌─────────────────────────────────────────────────────────────────────┐
│                    2-WEEK SPRINT CYCLE                               │
└─────────────────────────────────────────────────────────────────────┘

Week 1:
┌──────────┬──────────┬──────────┬──────────┬──────────┐
│ Monday   │ Tuesday  │ Wednesday│ Thursday │ Friday   │
├──────────┼──────────┼──────────┼──────────┼──────────┤
│ Sprint   │ Dev      │ Dev      │ Dev      │ Dev      │
│ Planning │          │          │          │ Code     │
│ (2 hrs)  │          │          │          │ Review   │
│          │          │          │          │ (PM)     │
└──────────┴──────────┴──────────┴──────────┴──────────┘

Week 2:
┌──────────┬──────────┬──────────┬──────────┬──────────┐
│ Monday   │ Tuesday  │ Wednesday│ Thursday │ Friday   │
├──────────┼──────────┼──────────┼──────────┼──────────┤
│ Dev      │ Dev      │ Testing  │ Staging  │ Sprint   │
│          │          │ & Bug    │ Deploy   │ Review   │
│          │          │ Fixes    │          │ & Retro  │
│          │          │          │          │ (2 hrs)  │
└──────────┴──────────┴──────────┴──────────┴──────────┘
```

### 11.2 Daily Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│                     DAILY DEVELOPMENT WORKFLOW                       │
└─────────────────────────────────────────────────────────────────────┘

09:00 - 09:15  │  Daily Standup (What I did, What I'll do, Blockers)
09:15 - 12:00  │  Focused Development (No meetings)
12:00 - 13:00  │  Lunch Break
13:00 - 17:00  │  Development, Code Reviews, Testing
17:00 - 17:30  │  Documentation, Commit, Push
```

### 11.3 Feature Development Process

```
┌─────────────────────────────────────────────────────────────────────┐
│                   FEATURE DEVELOPMENT LIFECYCLE                      │
└─────────────────────────────────────────────────────────────────────┘

1. PLANNING
   ├── Review ticket/user story
   ├── Discuss with Team Lead
   ├── Create technical design (if complex)
   └── Estimate effort

2. DEVELOPMENT
   ├── Create feature branch
   ├── Write code (TDD approach)
   ├── Write unit tests
   ├── Run local tests
   └── Self-review code

3. REVIEW
   ├── Push to GitHub
   ├── Create Pull Request
   ├── CI checks pass
   ├── Code review by peer
   └── Address feedback

4. TESTING
   ├── Deploy to staging
   ├── Integration testing
   ├── UAT (if applicable)
   └── Sign-off

5. DEPLOYMENT
   ├── Merge to develop/main
   ├── Automated deployment
   ├── Smoke testing
   └── Close ticket
```

---

## 12. DEPLOYMENT STRATEGY

### 12.1 Deployment Checklist

```markdown
## Pre-Deployment Checklist

### Code Readiness
- [ ] All PRs merged and reviewed
- [ ] All tests passing (90%+ coverage)
- [ ] No critical security issues
- [ ] Documentation updated

### Database
- [ ] Migrations tested on staging
- [ ] Backup taken
- [ ] Rollback plan ready

### Infrastructure
- [ ] Server resources adequate
- [ ] SSL certificates valid
- [ ] Load balancer configured
- [ ] CDN cache cleared

### Communication
- [ ] Stakeholders notified
- [ ] Support team briefed
- [ ] Maintenance window announced
```

### 12.2 Blue-Green Deployment

```
┌─────────────────────────────────────────────────────────────────────┐
│                   BLUE-GREEN DEPLOYMENT                              │
└─────────────────────────────────────────────────────────────────────┘

                    Load Balancer
                         │
            ┌────────────┴────────────┐
            │                         │
            ▼                         ▼
    ┌───────────────┐         ┌───────────────┐
    │  BLUE (Live)  │         │ GREEN (Idle)  │
    │  v1.0.0       │         │  v1.1.0       │
    └───────────────┘         └───────────────┘
            │                         │
            └──────────┬──────────────┘
                       │
                       ▼
               ┌───────────────┐
               │   Database    │
               │   (Shared)    │
               └───────────────┘

Deployment Steps:
1. Deploy new version to GREEN
2. Run smoke tests on GREEN
3. Switch load balancer to GREEN
4. BLUE becomes standby
5. If issues, instant rollback to BLUE
```

### 12.3 Rollback Procedure

```bash
#!/bin/bash
# scripts/rollback.sh

set -e

PREVIOUS_VERSION=$1
BACKUP_FILE=$2

echo "Starting rollback to version $PREVIOUS_VERSION"

# 1. Stop Odoo service
docker-compose stop web

# 2. Restore database
pg_restore -h localhost -U odoo -d smart_distribution -c $BACKUP_FILE

# 3. Deploy previous version
docker-compose pull web:$PREVIOUS_VERSION
docker-compose up -d web

# 4. Verify
curl -f http://localhost:8069/web/health || exit 1

echo "Rollback complete!"
```

---

## 13. DOCUMENTATION STANDARDS

### 13.1 Code Documentation

```python
# Example of documented code
class LCManagement(models.Model):
    """Letter of Credit Management Model.
    
    This model handles the complete lifecycle of Letter of Credit (LC)
    for import operations including creation, amendment, document management,
    and settlement tracking.
    
    Attributes:
        name (str): Unique LC reference number
        lc_type (Selection): Type of LC (sight, usance, etc.)
        state (Selection): Current state in LC lifecycle
        
    States:
        draft -> submitted -> opened -> goods_received -> settled -> closed
        
    Example:
        >>> lc = self.env['lc.management'].create({
        ...     'name': 'LC-2026-001',
        ...     'supplier_id': supplier.id,
        ...     'lc_value': 50000.00,
        ... })
        >>> lc.action_submit_to_bank()
    
    Note:
        All LC values are stored in the LC currency and converted
        to BDT using the exchange rate at different stages.
    """
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    def calculate_landed_cost(self):
        """Calculate the total landed cost for this LC.
        
        This method computes the landed cost by summing:
        - CIF value (FOB + Freight + Insurance)
        - Customs duties (CD, SD, VAT, AIT)
        - Bank charges
        - Local handling charges
        
        Returns:
            float: Total landed cost in BDT
            
        Raises:
            ValidationError: If CIF value is not set
            
        See Also:
            :meth:`_calculate_customs_duty`: Customs duty calculation
            :meth:`_get_exchange_rate`: Exchange rate retrieval
        """
        self.ensure_one()
        # Implementation
```

### 13.2 API Documentation

```python
# custom_addons/sd_api/controllers/api_docs.py
"""
Smart Distribution ERP API Documentation

Base URL: https://erp.smartdistributionbd.com/api/v1

Authentication:
    - API Key: Include in header as `X-API-Key: your-api-key`
    - Session: Use Odoo session authentication

Endpoints:
    
    GET /api/v1/lc
        List all LCs
        Query params:
            - state: Filter by state (draft, opened, etc.)
            - supplier_id: Filter by supplier
            - limit: Number of results (default: 80)
            - offset: Pagination offset
        Response: 200 OK
            {
                "count": 150,
                "results": [
                    {"id": 1, "name": "LC-2026-001", ...}
                ]
            }
    
    POST /api/v1/lc
        Create new LC
        Body:
            {
                "supplier_id": 1,
                "lc_value": 50000.00,
                "currency_id": 2,
                ...
            }
        Response: 201 Created
            {"id": 10, "name": "LC-2026-010", ...}
    
    PUT /api/v1/lc/{id}/submit
        Submit LC to bank
        Response: 200 OK
            {"status": "submitted", "message": "LC submitted successfully"}
"""
```

---

## 14. APPENDICES

### Appendix A: Tool Reference

| Category | Tool | Version | Purpose |
|----------|------|---------|---------|
| **Language** | Python | 3.11 | Backend development |
| **Framework** | Odoo | 19.0 | ERP platform |
| **Database** | PostgreSQL | 15 | Data storage |
| **Web Server** | Nginx | 1.24 | Reverse proxy |
| **Caching** | Redis | 7.0 | Session, cache |
| **Containerization** | Docker | 24.0 | Application containers |
| **Orchestration** | Kubernetes | 1.28 | Container orchestration |
| **CI/CD** | GitHub Actions | Latest | Automation |
| **IDE** | VS Code | Latest | Development |
| **Version Control** | Git | 2.42 | Source control |
| **Monitoring** | Grafana | 10.0 | Dashboards |
| **Logging** | Loki | 2.8 | Log aggregation |
| **APM** | Sentry | Latest | Error tracking |

### Appendix B: Environment Variables

```bash
# .env.example
# Database
DB_HOST=localhost
DB_PORT=5432
DB_USER=odoo
DB_PASSWORD=secure_password
DB_NAME=smart_distribution

# Odoo
ODOO_ADMIN_PASSWORD=admin_secure_password
ODOO_HTTP_PORT=8069
ODOO_LONGPOLLING_PORT=8072

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379

# Monitoring
SENTRY_DSN=https://...@sentry.io/project
GRAFANA_PASSWORD=admin_password

# SSL
SSL_CERT_PATH=/etc/letsencrypt/live/domain/fullchain.pem
SSL_KEY_PATH=/etc/letsencrypt/live/domain/privkey.pem
```

### Appendix C: Contact Information

| Role | Name | Email | Phone |
|------|------|-------|-------|
| **Team Lead** | [TBD] | lead@unisoftbd.com | +880-XXXXXXXXXX |
| **Developer 1** | [TBD] | dev1@unisoftbd.com | +880-XXXXXXXXXX |
| **Developer 2** | [TBD] | dev2@unisoftbd.com | +880-XXXXXXXXXX |
| **Project Manager** | [TBD] | pm@unisoftbd.com | +880-XXXXXXXXXX |

---

**DOCUMENT END**

*This Technical Strategy and Development Workflow document is confidential and proprietary to Smart Distribution (Pvt.) Ltd and Unisoft Solutions.*

**Prepared by:** Technical Architecture Team  
**Date:** February 03, 2026  
**Version:** 1.0 - Final
