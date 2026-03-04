# CICD-001: CI/CD Pipeline Configuration Guide

## Smart Distribution UniERP Ver 19.00 Implementation

**Document Information:**
| Field | Value |
|-------|-------|
| **Document ID** | CICD-001 |
| **Version** | 1.0 |
| **Status** | Draft |
| **Date** | 2026-03-01 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy.
| **Author** | Technical Team Lead |
| **Project** | Smart Distribution UniERP Ver 19.00 |
| **Phase** | Phase 5 - Deployment & DevOps |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [CI/CD Architecture](#2-cicd-architecture)
3. [GitHub Actions Pipeline Configuration](#3-github-actions-pipeline-configuration)
4. [Complete Configuration Files](#4-complete-configuration-files)
5. [Pipeline Optimization](#5-pipeline-optimization)
6. [Notification and Alerting](#6-notification-and-alerting)
7. [Pipeline Failure Handling](#7-pipeline-failure-handling)
8. [Appendices](#8-appendices)

---

## 1. Executive Summary

### 1.1 Overview

This document provides a comprehensive guide for implementing Continuous Integration and Continuous Deployment (CI/CD) pipelines for the Smart Distribution UniERP Ver 19.00 Implementation project. The CI/CD pipeline automates the build, test, and deployment processes, ensuring consistent, reliable, and secure delivery of code changes from development to production environments.

### 1.2 CI/CD Objectives

| Objective | Target | Measurement |
|-----------|--------|-------------|
| **Deployment Frequency** | Multiple times per day | Deployments per week |
| **Lead Time for Changes** | < 1 hour | Time from commit to production |
| **Change Failure Rate** | < 5% | Failed deployments / Total deployments |
| **Mean Time to Recovery (MTTR)** | < 30 minutes | Time to recover from failure |
| **Code Quality Gate** | 100% pass rate | Automated checks must pass |
| **Test Coverage** | ≥ 90% | Code coverage threshold |
| **Security Scan** | 0 critical/high vulnerabilities | Security gate compliance |

### 1.3 Benefits

**For Development Team:**
- **Faster Feedback:** Immediate notification of code issues
- **Reduced Manual Work:** Automated testing and deployment
- **Consistent Environment:** Same configuration across all stages
- **Confidence:** Reliable deployment process encourages frequent releases

**For Business:**
- **Faster Time-to-Market:** Rapid delivery of features and fixes
- **Higher Quality:** Automated testing catches defects early
- **Reduced Risk:** Automated rollback capabilities
- **Audit Trail:** Complete deployment history and accountability

**For Operations:**
- **Standardized Deployments:** Consistent, repeatable process
- **Better Visibility:** Clear deployment status and metrics
- **Faster Recovery:** Automated rollback on failure
- **Resource Efficiency:** Optimized infrastructure utilization

### 1.4 Scope

This guide covers:
- GitHub Actions workflow configurations
- Docker containerization strategies
- Kubernetes deployment manifests
- Testing automation (unit, integration, smoke)
- Security scanning and compliance
- Monitoring and alerting integration
- Rollback and disaster recovery procedures

---

## 2. CI/CD Architecture

### 2.1 Pipeline Overview Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                           SMART DISTRIBUTION CI/CD PIPELINE                         │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ┌──────────┐   ┌─────────────────────────────────────────────────────────────┐    │
│  │          │   │              CONTINUOUS INTEGRATION (CI)                     │    │
│  │  Code    │──▶│  ┌─────────┐ ┌──────────┐ ┌─────────┐ ┌──────────┐           │    │
│  │  Commit  │   │  │ Checkout│ │  Code    │ │  Unit   │ │ Integration│         │    │
│  │  (GitHub)│   │  │ & Setup │ │ Quality  │ │  Tests  │ │  Tests     │         │    │
│  │          │   │  └────┬────┘ │  Checks  │ └────┬────┘ └─────┬────┘         │    │
│  └──────────┘   │       │      └────┬─────┘      │            │               │    │
│                 │       │           │            │            │               │    │
│                 │  Python 3.11    Pylint      pytest      Odoo Test         │    │
│                 │  Node.js 18     ESLint      Coverage    Framework         │    │
│                 │  Cache Config   Black       90% min     Database Tests    │    │
│                 │                 Flake8      JUnit XML   API Tests         │    │
│                 │                 Bandit                                    │    │
│                 └─────────────────────────────┬──────────────────────────────┘    │
│                                               │                                    │
│                                               ▼                                    │
│  ┌───────────────────────────────────────────────────────────────────────────┐    │
│  │                     CONTINUOUS DEPLOYMENT (CD)                             │    │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐      │    │
│  │  │ Docker Build │ │ Push to      │ │ Deploy to    │ │ Automated    │      │    │
│  │  │ & Tag        │ │ Registry     │ │ Staging      │ │ Staging Tests│      │    │
│  │  └──────┬───────┘ └──────┬───────┘ └──────┬───────┘ └──────┬───────┘      │    │
│  │         │                │                │                │              │    │
│  │    Multi-stage      DigitalOcean      Kubernetes      Smoke Tests        │    │
│  │    Dockerfile       Container         Deployment      UAT Scripts        │    │
│  │    Layer Caching    Registry (DOCR)   Helm Charts     Performance        │    │
│  │    Semantic Ver.    AWS ECR Alt.      Migration       Health Checks      │    │
│  │                     Docker Hub Alt.   Smoke Tests                        │    │
│  └─────────────────────────────────────┬─────────────────────────────────────┘    │
│                                        │                                           │
│                                        ▼                                           │
│                              ┌─────────────────┐                                   │
│                              │ Manual Approval │                                   │
│                              │     Gate        │                                   │
│                              └────────┬────────┘                                   │
│                                       │                                            │
│                    ┌──────────────────┴──────────────────┐                         │
│                    ▼                                      ▼                         │
│  ┌─────────────────────────────────┐  ┌─────────────────────────────────┐          │
│  │   Deploy to Production          │  │  Post-Deployment Verification   │          │
│  │   ┌─────────────────────────┐   │  │  ┌─────────────────────────┐   │          │
│  │   │ Blue-Green Deployment   │   │  │  │ Smoke Tests             │   │          │
│  │   │ Zero-Downtime           │   │  │  │ Health Checks           │   │          │
│  │   │ Health Checks           │   │  │  │ Monitoring Alerts       │   │          │
│  │   │ Database Migration      │   │  │  │ Rollback Verification   │   │          │
│  │   └─────────────────────────┘   │  │  └─────────────────────────┘   │          │
│  └─────────────────────────────────┘  └─────────────────────────────────┘          │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────┐
│                           ENVIRONMENTS & INFRASTRUCTURE                             │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│   DEVELOPMENT              STAGING                    PRODUCTION                    │
│   ───────────              ───────                    ──────────                    │
│   • Local Docker           • Kubernetes Cluster       • Kubernetes Cluster          │
│   • localhost:8069         • staging.smartdist.com    • erp.smartdistributionbd.com │
│   • Hot reload             • Replica: 2               • Replica: 3                  │
│   • Debug mode             • Auto-deploy on PR merge  • Manual approval required    │
│                                                                                     │
│   INFRASTRUCTURE STACK:                                                             │
│   • GitHub Actions (CI/CD Orchestration)                                            │
│   • Docker (Containerization)                                                       │
│   • Kubernetes (Container Orchestration)                                            │
│   • DigitalOcean/AWS (Cloud Provider)                                               │
│   • PostgreSQL 15 (Database)                                                        │
│   • Redis (Caching/Sessions)                                                        │
│   • Nginx (Ingress Controller)                                                      │
│   • Prometheus/Grafana (Monitoring)                                                 │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Tool Selection Rationale

#### 2.2.1 GitHub Actions (Primary CI/CD Tool)

**Why GitHub Actions:**

| Criteria | GitHub Actions | Jenkins | GitLab CI | CircleCI |
|----------|---------------|---------|-----------|----------|
| **Integration with GitHub** | Native | Plugin-based | Good | Good |
| **Learning Curve** | Low | High | Medium | Low |
| **Maintenance Overhead** | None (managed) | High (self-hosted) | Medium | None |
| **Cost** | Free for public repos | Free (infrastructure cost) | Free tier available | Free tier available |
| **Marketplace Ecosystem** | Extensive | Extensive | Moderate | Moderate |
| **YAML Configuration** | Native | Pipeline DSL | Native | Native |
| **Community Support** | Excellent | Excellent | Good | Good |

**Decision Factors:**
- **Native Integration:** Tight integration with GitHub repositories
- **Zero Infrastructure:** Fully managed, no server maintenance
- **Matrix Builds:** Easy parallel testing across multiple configurations
- **Security:** Built-in secret management and OIDC token support
- **Cost-Effective:** Generous free tier for public repositories

#### 2.2.2 Docker (Containerization)

**Why Docker:**

| Benefit | Description |
|---------|-------------|
| **Consistency** | Same environment from dev to production |
| **Isolation** | Dependencies isolated from host system |
| **Portability** | Run anywhere Docker is supported |
| **Efficiency** | Lightweight compared to VMs |
| **Version Control** | Image tags for rollback capabilities |
| **Scalability** | Easy horizontal scaling with orchestrators |

#### 2.2.3 Kubernetes (Container Orchestration)

**Why Kubernetes:**

| Feature | Benefit for Smart Distribution ERP |
|---------|-----------------------------------|
| **Self-Healing** | Automatic container restart on failure |
| **Rolling Updates** | Zero-downtime deployments |
| **Horizontal Scaling** | Scale based on load (HPA) |
| **Service Discovery** | Built-in DNS for service communication |
| **Config Management** | ConfigMaps and Secrets for configuration |
| **Storage Orchestration** | Persistent volumes for PostgreSQL data |
| **Resource Management** | CPU/memory limits and requests |

### 2.3 Pipeline Stages Overview

| Stage | Name | Purpose | Duration (Est.) |
|-------|------|---------|-----------------|
| 1 | Code Checkout & Setup | Prepare environment and dependencies | 2-3 min |
| 2 | Code Quality Checks | Validate code standards and security | 3-5 min |
| 3 | Unit Testing | Run unit tests with coverage | 5-8 min |
| 4 | Integration Testing | Run integration tests | 8-12 min |
| 5 | Docker Build | Build and optimize Docker image | 5-10 min |
| 6 | Push to Registry | Store image in container registry | 2-3 min |
| 7 | Deploy to Staging | Deploy to staging environment | 3-5 min |
| 8 | Staging Tests | Automated tests on staging | 5-8 min |
| 9 | Manual Approval | Production deployment approval | Variable |
| 10 | Deploy to Production | Deploy to production environment | 5-8 min |
| 11 | Post-Deployment Verification | Verify deployment health | 3-5 min |

**Total Pipeline Duration:** 35-70 minutes (excluding manual approval)

---

## 3. GitHub Actions Pipeline Configuration

### 3.1 Stage 1: Code Checkout & Setup

#### 3.1.1 Repository Checkout Configuration

The checkout stage retrieves the source code and prepares the working environment:

```yaml
# .github/workflows/ci.yml
name: Smart Distribution CI/CD Pipeline

on:
  push:
    branches: [main, develop, 'release/*', 'hotfix/*']
  pull_request:
    branches: [main, develop]
  workflow_dispatch:
    inputs:
      environment:
        description: 'Deployment environment'
        required: true
        default: 'staging'
        type: choice
        options:
          - staging
          - production

env:
  PYTHON_VERSION: '3.11'
  NODE_VERSION: '18'
  ODOO_VERSION: '19.0'
  REGISTRY: 'registry.digitalocean.com'
  IMAGE_NAME: 'smart-distribution-erp'
  POSTGRES_VERSION: '15'

jobs:
  # Stage 1: Code Checkout & Setup
  setup:
    name: 📥 Checkout & Environment Setup
    runs-on: ubuntu-24.04
    outputs:
      short_sha: ${{ steps.vars.outputs.short_sha }}
      version: ${{ steps.vars.outputs.version }}
      branch: ${{ steps.vars.outputs.branch }}
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0  # Full history for SonarQube and version calculation
          lfs: true       # Enable Git LFS for binary files
      
      - name: Set Environment Variables
        id: vars
        run: |
          # Extract short SHA for tagging
          echo "short_sha=$(git rev-parse --short HEAD)" >> $GITHUB_OUTPUT
          
          # Generate version based on branch
          if [[ "${{ github.ref }}" == refs/tags/* ]]; then
            VERSION=${GITHUB_REF#refs/tags/}
          elif [[ "${{ github.ref }}" == refs/heads/release/* ]]; then
            VERSION=$(echo "${GITHUB_REF#refs/heads/release/}" | sed 's/^v//')-rc
          elif [[ "${{ github.ref }}" == refs/heads/main ]]; then
            VERSION=$(git describe --tags --always --match "v*" 2>/dev/null || echo "1.0.0")-$(date +%Y%m%d)-${GITHUB_SHA::7}
          else
            VERSION=dev-$(date +%Y%m%d)-${GITHUB_SHA::7}
          fi
          echo "version=$VERSION" >> $GITHUB_OUTPUT
          
          # Extract branch name
          if [[ "${{ github.event_name }}" == "pull_request" ]]; then
            echo "branch=${{ github.base_ref }}" >> $GITHUB_OUTPUT
          else
            echo "branch=${GITHUB_REF#refs/heads/}" >> $GITHUB_OUTPUT
          fi
          
          echo "Branch: ${GITHUB_REF#refs/heads/}"
          echo "Version: $VERSION"
          echo "SHA: ${GITHUB_SHA::7}"
      
      - name: Cache Git LFS Objects
        uses: actions/cache@v4
        with:
          path: .git/lfs
          key: lfs-${{ runner.os }}-${{ hashFiles('.lfs-assets-id') }}
          restore-keys: |
            lfs-${{ runner.os }}-
      
      - name: Pull Git LFS Objects
        run: git lfs pull
```

#### 3.1.2 Environment Setup (Python 3.11, Node.js 18)

```yaml
  setup-environment:
    name: 🔧 Environment Setup
    runs-on: ubuntu-24.04
    needs: setup
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      # Python Setup
      - name: Setup Python ${{ env.PYTHON_VERSION }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          cache: 'pip'
          cache-dependency-path: |
            **/requirements*.txt
            **/setup.py
      
      - name: Install Python Dependencies
        run: |
          python -m pip install --upgrade pip setuptools wheel
          pip install -r requirements.txt
          pip install -r requirements-dev.txt
      
      # Node.js Setup (for OWL framework assets building)
      - name: Setup Node.js ${{ env.NODE_VERSION }}
        uses: actions/setup-node@v4
        with:
          node-version: ${{ env.NODE_VERSION }}
          cache: 'npm'
          cache-dependency-path: |
            **/package-lock.json
            **/package.json
      
      - name: Install Node Dependencies
        run: |
          npm ci
          npm install -g eslint prettier
      
      # PostgreSQL Client Setup
      - name: Setup PostgreSQL Client
        run: |
          sudo sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'
          wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -
          sudo apt-get update
          sudo apt-get install -y postgresql-client-${{ env.POSTGRES_VERSION }}
      
      # Odoo Installation
      - name: Install Odoo ${{ env.ODOO_VERSION }}
        run: |
          sudo apt-get update
          sudo apt-get install -y \
            build-essential \
            libxml2-dev \
            libxslt1-dev \
            libevent-dev \
            libsasl2-dev \
            libldap2-dev \
            libpq-dev \
            libpng-dev \
            libjpeg-dev \
            libfreetype6-dev \
            zlib1g-dev \
            libxmlsec1-dev \
            libxmlsec1-openssl
          
          # Download Odoo Community Edition
          git clone --depth 1 --branch ${{ env.ODOO_VERSION }} https://github.com/odoo/odoo.git /tmp/odoo
          pip install -e /tmp/odoo
      
      - name: Verify Environment
        run: |
          python --version
          pip list | grep -E "(odoo|psycopg|werkzeug)"
          node --version
          npm --version
          pg_dump --version
```

#### 3.1.3 Cache Configuration

```yaml
  cache-dependencies:
    name: 💾 Cache Dependencies
    runs-on: ubuntu-24.04
    needs: setup-environment
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      # Python Dependencies Cache
      - name: Cache Python Dependencies
        uses: actions/cache@v4
        id: pip-cache
        with:
          path: ~/.cache/pip
          key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements*.txt') }}
          restore-keys: |
            ${{ runner.os }}-pip-
      
      # Node.js Dependencies Cache
      - name: Cache Node Dependencies
        uses: actions/cache@v4
        id: npm-cache
        with:
          path: ~/.npm
          key: ${{ runner.os }}-node-${{ hashFiles('**/package-lock.json') }}
          restore-keys: |
            ${{ runner.os }}-node-
      
      # Odoo Addons Cache
      - name: Cache Odoo Addons
        uses: actions/cache@v4
        with:
          path: |
            ~/.local/share/Odoo
            /tmp/odoo
          key: ${{ runner.os }}-odoo-${{ env.ODOO_VERSION }}-${{ hashFiles('**/requirements*.txt') }}
          restore-keys: |
            ${{ runner.os }}-odoo-${{ env.ODOO_VERSION }}-
            ${{ runner.os }}-odoo-
      
      # Docker Layer Cache (via BuildKit)
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3
        with:
          install: true
      
      # Pre-commit Hooks Cache
      - name: Cache Pre-commit
        uses: actions/cache@v4
        with:
          path: ~/.cache/pre-commit
          key: ${{ runner.os }}-pre-commit-${{ hashFiles('.pre-commit-config.yaml') }}
          restore-keys: |
            ${{ runner.os }}-pre-commit-
```


### 3.2 Stage 2: Code Quality Checks

#### 3.2.1 Pylint Configuration

```yaml
  # Stage 2: Code Quality Checks
  code-quality:
    name: 🔍 Code Quality Checks
    runs-on: ubuntu-24.04
    needs: [setup, cache-dependencies]
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          cache: 'pip'
      
      - name: Install Code Quality Tools
        run: |
          pip install \
            pylint \
            pylint-odoo \
            flake8 \
            flake8-docstrings \
            flake8-import-order \
            flake8-quotes \
            black \
            isort \
            mypy \
            pre-commit
      
      # Pylint Analysis
      - name: Run Pylint Analysis
        id: pylint
        run: |
          # Create Pylot output directory
          mkdir -p reports
          
          # Run Pylint with Odoo plugin
          pylint \
            --load-plugins=pylint_odoo \
            --rcfile=.pylintrc \
            --output-format=parseable \
            --reports=yes \
            --exit-zero \
            addons/ custom_addons/ 2>&1 | tee reports/pylint-report.txt
          
          # Generate JSON report for annotations
          pylint \
            --load-plugins=pylint_odoo \
            --rcfile=.pylintrc \
            --output-format=json \
            --exit-zero \
            addons/ custom_addons/ > reports/pylint-report.json || true
          
          # Calculate score
          SCORE=$(grep -oP 'Your code has been rated at \K[0-9.]+' reports/pylint-report.txt || echo "0")
          echo "pylint_score=$SCORE" >> $GITHUB_OUTPUT
          echo "Pylint Score: $SCORE/10"
          
          # Fail if score is below 8.0
          if (( $(echo "$SCORE < 8.0" | bc -l) )); then
            echo "::error::Pylint score $SCORE is below threshold 8.0"
            exit 1
          fi
      
      - name: Upload Pylint Report
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: pylint-report
          path: reports/pylint-report.*
          retention-days: 30
```

#### 3.2.2 Pylint Configuration File (.pylintrc)

```ini
# .pylintrc - Pylint Configuration for Smart Distribution ERP
# Optimized for Odoo 19 Python 3.11+ development

[MASTER]
# Python version
py-version=3.11

# Load Odoo plugin
load-plugins=pylint_odoo

# Files to ignore
ignore=CVS,.git,__pycache__,migrations,tests,doc,setup.py

# File patterns to ignore
ignore-patterns=.*_test.py,test_*.py

# Maximum line length (matching Black formatter)
max-line-length=88

[MESSAGES CONTROL]
# Disable unwanted messages
disable=
    # Odoo-specific disables
    missing-manifest-dependency,
    manifest-required-author,
    manifest-required-key,
    
    # General disables for Odoo
    C0111,  # missing-docstring (handled by flake8-docstrings)
    R0903,  # too-few-public-methods (models often have few methods)
    R0904,  # too-many-public-methods
    R0913,  # too-many-arguments (Odoo ORM methods often have many args)
    R0914,  # too-many-locals
    R0915,  # too-many-statements
    W0221,  # arguments-differ (Odoo ORM override pattern)
    W0232,  # no-init (Odoo models don't use __init__)
    W0511,  # fixme (allow TODO/FIXME comments)
    W0613,  # unused-argument (Odoo methods have unused params)
    W0622,  # redefined-builtin (Odoo often uses 'id', 'type')
    W0621,  # redefined-outer-name
    
    # Docstring disables (using flake8-docstrings instead)
    C0114,  # missing-module-docstring
    C0115,  # missing-class-docstring
    C0116,  # missing-function-docstring
    
    # Allow Odoo conventions
    C0103,  # invalid-name (Odoo uses _name, _inherit, etc.)
    
    # Allow broad exceptions for Odoo ORM
    W0703,  # broad-except

[REPORTS]
# Set the output format
output-format=colorized

# Include message IDs in output
msg-template={path}:{line}: [{msg_id}({symbol}), {obj}] {msg}

# Reports to generate
reports=yes

# Score threshold
fail-under=8.0

[BASIC]
# Good variable names
good-names=
    i,j,k,ex,Run,_,
    id,uid,ids,context,cr,env,self,cls,
    logger,_logger,
    _name,_inherit,_description,_rec_name,_order,_table,_sql_constraints

# Regular expression for variable names
variable-rgx=[a-z_][a-z0-9_]{0,30}$

# Regular expression for constant names
const-rgx=(([A-Z_][A-Z0-9_]*)|(__.*__))$

# Regular expression for function names
function-rgx=[a-z_][a-z0-9_]{2,50}$

# Regular expression for method names
method-rgx=[a-z_][a-z0-9_]{2,50}$|_(compute|onchange|check|action|cron)_[a-z_]+

# Regular expression for class names
class-rgx=[A-Z_][a-zA-Z0-9]+$

[FORMAT]
# Maximum number of characters on a single line
max-line-length=88

# Regexp for a line that is allowed to be longer than the limit
ignore-long-lines=^\s*(# )?<?https?://\S+>?$

# Allow the body of an if to be on the same line
single-line-if-stmt=no

[DESIGN]
# Maximum number of arguments for function/method
max-args=10

# Maximum number of attributes for a class
max-attributes=15

# Maximum number of boolean expressions in an if statement
max-bool-expr=5

# Maximum number of branch for function/method body
max-branches=15

# Maximum number of locals for function/method body
max-locals=25

# Maximum number of return / yield for function / method body
max-returns=8

# Maximum number of statements in function / method body
max-statements=60

[IMPORTS]
# Deprecated modules which should not be used
deprecated-modules=regsub,TERMIOS,Bastion,rexec,mx.DateTime

# Force import order
known-third-party=odoo,psycopg2,werkzeug,jinja2,requests,lxml

[TYPECHECK]
# Tells whether missing members accessed in mixin class should be ignored
ignore-mixin-members=yes

# List of module names for which member attributes should not be checked
ignored-modules=
    odoo,
    odoo.addons,
    odoo.api,
    odoo.fields,
    odoo.models,
    odoo.exceptions,
    odoo.tools,
    psycopg2,
    lxml,
    openerp

# List of classes names for which member attributes should not be checked
ignored-classes=
    odoo.api.Environment,
    odoo.models.Model,
    odoo.fields.Field,
    SQLContextManager

[SIMILARITIES]
# Minimum lines number of a similarity
min-similarity-lines=6

# Ignore comments when computing similarities
ignore-comments=yes

# Ignore docstrings when computing similarities
ignore-docstrings=yes

# Ignore imports when computing similarities
ignore-imports=yes

[VARIABLES]
# Tells whether we should always treat variables as used in lambdas
callbacks=cb_,_cb

# A regular expression matching the beginning of the name of dummy variables
dummy-variables-rgx=_$|dummy|unused

[CLASSES]
# List of method names used to declare (i.e. assign) instance attributes
defining-attr-methods=__init__,__new__,setUp

# List of valid names for the first argument in a class method
valid-classmethod-first-arg=cls,class_

# List of valid names for the first argument in a metaclass __new__ method
valid-metaclass-classmethod-first-arg=mcs,cls

[ODOO]
# Enable/disable Odoo-specific checks
odoo-deprecated-module-enabled=yes
odoo-deprecated-method-enabled=yes

# Odoo manifest file name
manifest-name=__manifest__.py
```

#### 3.2.3 ESLint Configuration for JavaScript/OWL

```yaml
      # ESLint Analysis for OWL/JavaScript
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: ${{ env.NODE_VERSION }}
          cache: 'npm'
      
      - name: Install ESLint
        run: |
          npm install -g eslint @eslint/js globals
          npm install -g eslint-plugin-odoo
      
      - name: Run ESLint Analysis
        id: eslint
        run: |
          mkdir -p reports
          
          # Run ESLint on static/src files
          eslint \
            --config eslint.config.js \
            --format stylish \
            --ext .js,.mjs \
            --output-file reports/eslint-report.txt \
            addons/*/static/src/ custom_addons/*/static/src/ 2>&1 || true
          
          # Generate JSON report
          eslint \
            --config eslint.config.js \
            --format json \
            --ext .js,.mjs \
            --output-file reports/eslint-report.json \
            addons/*/static/src/ custom_addons/*/static/src/ 2>&1 || true
          
          # Count errors and warnings
          ERROR_COUNT=$(grep -oP '\d+(?= errors)' reports/eslint-report.txt | head -1 || echo "0")
          WARNING_COUNT=$(grep -oP '\d+(?= warnings)' reports/eslint-report.txt | head -1 || echo "0")
          
          echo "eslint_errors=$ERROR_COUNT" >> $GITHUB_OUTPUT
          echo "eslint_warnings=$WARNING_COUNT" >> $GITHUB_OUTPUT
          
          echo "ESLint Errors: $ERROR_COUNT"
          echo "ESLint Warnings: $WARNING_COUNT"
          
          # Fail on errors
          if [ "$ERROR_COUNT" -gt 0 ]; then
            echo "::error::ESLint found $ERROR_COUNT errors"
            exit 1
          fi
```

#### 3.2.4 ESLint Configuration File (eslint.config.js)

```javascript
// eslint.config.js - ESLint Configuration for Odoo 19 OWL Development
import js from '@eslint/js';
import globals from 'globals';

export default [
    js.configs.recommended,
    {
        // Global settings
        languageOptions: {
            ecmaVersion: 2022,
            sourceType: 'module',
            globals: {
                ...globals.browser,
                ...globals.es2022,
                // Odoo-specific globals
                'odoo': 'readonly',
                'owl': 'readonly',
                '$': 'readonly',
                'jQuery': 'readonly',
                '_': 'readonly',
                'moment': 'readonly',
                'QWeb': 'readonly',
                'py': 'readonly',
                'Chart': 'readonly',
                // OWL Component globals
                'Component': 'readonly',
                'useState': 'readonly',
                'useRef': 'readonly',
                'useEnv': 'readonly',
                'onMounted': 'readonly',
                'onWillStart': 'readonly',
                'onWillUpdateProps': 'readonly',
                'onPatched': 'readonly',
                'onWillUnmount': 'readonly',
                'onWillDestroy': 'readonly',
                'onError': 'readonly',
                'useSubEnv': 'readonly',
                'useChildSubEnv': 'readonly',
                'useExternalListener': 'readonly',
                'useListener': 'readonly',
                'useBus': 'readonly',
                'useService': 'readonly',
            }
        },
        
        // File patterns
        files: ['**/*.js', '**/*.mjs'],
        ignores: [
            '**/node_modules/**',
            '**/lib/**',
            '**/dist/**',
            '**/tests/**',
            '**/test_*.js',
            '**/*_test.js',
            '**/coverage/**',
            '**/doc/**',
        ],
        
        // Rules configuration
        rules: {
            // Odoo/OWL specific rules
            'no-undef': 'error',
            'no-unused-vars': ['warn', { 
                'vars': 'all', 
                'args': 'none',
                'varsIgnorePattern': '^_',
                'argsIgnorePattern': '^_'
            }],
            
            // Code style
            'indent': ['error', 4, { 
                'SwitchCase': 1,
                'VariableDeclarator': 1,
                'outerIIFEBody': 1,
                'MemberExpression': 1,
                'FunctionDeclaration': { 'parameters': 1, 'body': 1 },
                'FunctionExpression': { 'parameters': 1, 'body': 1 },
                'CallExpression': { 'arguments': 1 },
                'ArrayExpression': 1,
                'ObjectExpression': 1,
                'ImportDeclaration': 1,
            }],
            'quotes': ['error', 'single', { 'avoidEscape': true }],
            'semi': ['error', 'always'],
            'comma-dangle': ['error', 'only-multiline'],
            'max-len': ['warn', { 
                'code': 120, 
                'ignoreUrls': true, 
                'ignoreStrings': true,
                'ignoreTemplateLiterals': true,
                'ignoreComments': true
            }],
            
            // Best practices
            'eqeqeq': ['error', 'always', { 'null': 'ignore' }],
            'curly': ['error', 'all'],
            'no-eval': 'error',
            'no-implied-eval': 'error',
            'no-new-func': 'error',
            'no-return-assign': 'error',
            'no-script-url': 'error',
            'no-self-compare': 'error',
            'no-sequences': 'error',
            'no-throw-literal': 'error',
            'no-unused-expressions': 'error',
            'no-useless-call': 'error',
            'no-useless-concat': 'error',
            'no-void': 'error',
            'no-warning-comments': ['warn', { 'terms': ['todo', 'fixme', 'hack'], 'location': 'start' }],
            'radix': 'error',
            'wrap-iife': ['error', 'inside'],
            'yoda': ['error', 'never'],
            
            // OWL Component specific
            'class-methods-use-this': 'off', // OWL components often don't use 'this' in all methods
            'no-constructor-return': 'error',
            'no-dupe-class-members': 'error',
            'no-duplicate-imports': 'error',
            'no-new-symbol': 'error',
            'no-this-before-super': 'error',
            'require-yield': 'error',
            
            // Relaxed rules for Odoo patterns
            'no-underscore-dangle': 'off', // Odoo uses _ for private methods
            'no-param-reassign': ['error', { 'props': false }], // Allow modifying properties
            'consistent-return': 'off', // Odoo methods have varied return patterns
        },
    },
    
    // OWL Component specific configuration
    {
        files: ['**/static/src/**/*.js'],
        rules: {
            // OWL components should use specific patterns
            'no-console': ['warn', { allow: ['warn', 'error'] }],
            'prefer-const': 'error',
            'no-var': 'error',
        }
    },
    
    // Service files configuration
    {
        files: ['**/static/src/services/*.js'],
        rules: {
            // Services should be well documented
            'require-jsdoc': ['warn', {
                'require': {
                    'FunctionDeclaration': true,
                    'MethodDefinition': true,
                    'ClassDeclaration': true,
                    'ArrowFunctionExpression': false,
                    'FunctionExpression': false
                }
            }],
        }
    },
];
```

#### 3.2.5 Flake8 and Black Configuration

```yaml
      # Flake8 Analysis
      - name: Run Flake8 Analysis
        id: flake8
        run: |
          mkdir -p reports
          
          # Run Flake8 with custom configuration
          flake8 \
            --config=.flake8 \
            --format=default \
            --show-source \
            --statistics \
            --output-file=reports/flake8-report.txt \
            addons/ custom_addons/ 2>&1 || true
          
          # Count errors
          ERROR_COUNT=$(grep -c '^addons/' reports/flake8-report.txt 2>/dev/null || echo "0")
          echo "flake8_errors=$ERROR_COUNT" >> $GITHUB_OUTPUT
          echo "Flake8 Issues: $ERROR_COUNT"
          
          # Fail if there are any errors
          if [ "$ERROR_COUNT" -gt 0 ]; then
            echo "::error::Flake8 found $ERROR_COUNT issues"
            exit 1
          fi
      
      # Black Formatting Check
      - name: Check Black Formatting
        id: black
        run: |
          mkdir -p reports
          
          # Check formatting (don't modify files)
          black \
            --check \
            --diff \
            --color \
            --line-length 88 \
            --target-version py311 \
            addons/ custom_addons/ 2>&1 | tee reports/black-report.txt || true
          
          # Check exit code
          if ! black --check --line-length 88 --target-version py311 addons/ custom_addons/ 2>/dev/null; then
            echo "::error::Black formatting check failed. Run 'black .' to fix."
            echo "black_formatted=false" >> $GITHUB_OUTPUT
            exit 1
          fi
          
          echo "black_formatted=true" >> $GITHUB_OUTPUT
          echo "Black formatting: PASSED"
      
      # isort Import Sorting Check
      - name: Check Import Sorting
        id: isort
        run: |
          mkdir -p reports
          
          # Check import sorting
          isort \
            --check-only \
            --diff \
            --settings-path=.isort.cfg \
            addons/ custom_addons/ 2>&1 | tee reports/isort-report.txt || true
          
          if ! isort --check-only --settings-path=.isort.cfg addons/ custom_addons/ 2>/dev/null; then
            echo "::error::Import sorting check failed. Run 'isort .' to fix."
            echo "isort_sorted=false" >> $GITHUB_OUTPUT
            exit 1
          fi
          
          echo "isort_sorted=true" >> $GITHUB_OUTPUT
          echo "Import sorting: PASSED"
```

#### 3.2.6 Flake8 Configuration File (.flake8)

```ini
# .flake8 - Flake8 Configuration for Smart Distribution ERP
[flake8]
# Maximum line length (matching Black)
max-line-length = 88

# Maximum complexity
max-complexity = 15

# Exclude directories
exclude =
    .git,
    __pycache__,
    .venv,
    venv,
    env,
    build,
    dist,
    *.egg-info,
    .eggs,
    .tox,
    .pytest_cache,
    migrations,
    doc,
    tests,
    setup.py

# File patterns to ignore
filename = *.py

# Ignore specific errors/warnings
ignore =
    # Line break before binary operator (Black handles this)
    W503,
    # Line break after binary operator
    W504,
    # Whitespace before ':' (Black handles this)
    E203,
    # Do not assign a lambda expression, use a def
    E731,
    # Found class with too few public methods
    R0903,
    # Too many arguments
    R0913,
    # Too many local variables
    R0914,
    # Too many branches
    R0912,
    # Too many statements
    R0915,
    # Missing docstring in public module (handled separately)
    D100,
    # Missing docstring in public class
    D101,
    # Missing docstring in public method
    D102,
    # Missing docstring in public function
    D103,
    # First line should end with a period
    D400,
    # First line should be in imperative mood
    D401,
    # One-line docstring should fit on one line
    D200,
    # First line should be a short summary
    D205,
    # Blank line required after summary
    D205,
    # 1 blank line required between summary line and description
    D213,
    # Missing blank line after last section
    D413,
    # Section underline is over-indented
    D214,
    # Section name does not have to be title case
    D216,
    # Uses of a deprecated module 'odoo.addons.base.res.res_partner'
    C0412,
    # Relative imports
    F401,

# Enable specific plugins
enable-extensions = 
    G,  # flake8-logging-format
    FS, # flake8-use-fstring

# Select specific error codes
select =
    E,   # pycodestyle errors
    F,   # Pyflakes
    W,   # pycodestyle warnings
    C,   # McCabe complexity
    N,   # pep8-naming
    D,   # flake8-docstrings
    I,   # flake8-import-order

# Import order style
import-order-style = google

# Application import names
application-import-names =
    odoo,
    odoo.addons,
    addons,
    custom_addons

# Docstring convention
docstring-convention = google

# Hanging indent style
hang-closing = false

# Quote style
inline-quotes = single
multiline-quotes = double

# Show source code
show-source = true

# Show statistics
statistics = true

# Count occurrences
count = true

#### 3.2.7 Security Scanning (Bandit, Safety)

```yaml
      # Security Scanning - Bandit
      - name: Run Bandit Security Scan
        id: bandit
        run: |
          mkdir -p reports
          
          # Run Bandit security linter
          bandit \
            -r addons/ custom_addons/ \
            -f json \
            -o reports/bandit-report.json \
            --skip B101,B311,B605 \
            -ll || true
          
          # Also generate text report
          bandit \
            -r addons/ custom_addons/ \
            -f txt \
            --skip B101,B311,B605 \
            -ll | tee reports/bandit-report.txt || true
          
          # Check for high severity issues
          HIGH_COUNT=$(grep -o '"issue_severity": "HIGH"' reports/bandit-report.json | wc -l || echo "0")
          MEDIUM_COUNT=$(grep -o '"issue_severity": "MEDIUM"' reports/bandit-report.json | wc -l || echo "0")
          
          echo "bandit_high=$HIGH_COUNT" >> $GITHUB_OUTPUT
          echo "bandit_medium=$MEDIUM_COUNT" >> $GITHUB_OUTPUT
          
          echo "Bandit HIGH: $HIGH_COUNT"
          echo "Bandit MEDIUM: $MEDIUM_COUNT"
          
          # Fail if any HIGH severity issues
          if [ "$HIGH_COUNT" -gt 0 ]; then
            echo "::error::Bandit found $HIGH_COUNT HIGH severity security issues"
            exit 1
          fi
      
      # Security Scanning - Safety (dependency vulnerabilities)
      - name: Run Safety Check
        id: safety
        run: |
          mkdir -p reports
          
          # Run Safety check on dependencies
          safety check \
            -r requirements.txt \
            -r requirements-dev.txt \
            --json \
            --output reports/safety-report.json || true
          
          # Text report
          safety check \
            -r requirements.txt \
            -r requirements-dev.txt \
            --output reports/safety-report.txt || true
          
          echo "Safety check completed"
      
      # Security Scanning - Trivy for Docker images
      - name: Run Trivy Vulnerability Scanner
        id: trivy
        run: |
          mkdir -p reports
          
          # Install Trivy
          curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sh -s -- -b /usr/local/bin
          
          # Scan requirements files for vulnerabilities
          trivy filesystem \
            --scanners vuln,secret,config \
            --format json \
            --output reports/trivy-fs-report.json \
            --severity HIGH,CRITICAL \
            . 2>/dev/null || true
          
          # Text report
          trivy filesystem \
            --scanners vuln,secret,config \
            --format table \
            --severity HIGH,CRITICAL \
            . | tee reports/trivy-fs-report.txt 2>/dev/null || true
          
          echo "Trivy filesystem scan completed"
      
      # Upload all quality reports
      - name: Upload Quality Reports
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: code-quality-reports
          path: reports/
          retention-days: 30
      
      # Summary
      - name: Code Quality Summary
        if: always()
        run: |
          echo "### Code Quality Summary :mag:" >> $GITHUB_STEP_SUMMARY
          echo "" >> $GITHUB_STEP_SUMMARY
          echo "| Tool | Status | Details |" >> $GITHUB_STEP_SUMMARY
          echo "|------|--------|---------|" >> $GITHUB_STEP_SUMMARY
          
          # Pylint
          if [ "${{ steps.pylint.outcome }}" == "success" ]; then
            echo "| Pylint | :white_check_mark: | Score: ${{ steps.pylint.outputs.pylint_score }}/10 |" >> $GITHUB_STEP_SUMMARY
          else
            echo "| Pylint | :x: | Check logs |" >> $GITHUB_STEP_SUMMARY
          fi
          
          # ESLint
          if [ "${{ steps.eslint.outcome }}" == "success" ]; then
            echo "| ESLint | :white_check_mark: | ${{ steps.eslint.outputs.eslint_warnings }} warnings |" >> $GITHUB_STEP_SUMMARY
          else
            echo "| ESLint | :x: | ${{ steps.eslint.outputs.eslint_errors }} errors |" >> $GITHUB_STEP_SUMMARY
          fi
          
          # Flake8
          if [ "${{ steps.flake8.outcome }}" == "success" ]; then
            echo "| Flake8 | :white_check_mark: | No issues |" >> $GITHUB_STEP_SUMMARY
          else
            echo "| Flake8 | :x: | ${{ steps.flake8.outputs.flake8_errors }} issues |" >> $GITHUB_STEP_SUMMARY
          fi
          
          # Black
          if [ "${{ steps.black.outcome }}" == "success" ]; then
            echo "| Black | :white_check_mark: | Formatted |" >> $GITHUB_STEP_SUMMARY
          else
            echo "| Black | :x: | Formatting issues |" >> $GITHUB_STEP_SUMMARY
          fi
          
          # Bandit
          if [ "${{ steps.bandit.outcome }}" == "success" ]; then
            echo "| Bandit | :white_check_mark: | ${{ steps.bandit.outputs.bandit_medium }} medium issues |" >> $GITHUB_STEP_SUMMARY
          else
            echo "| Bandit | :x: | ${{ steps.bandit.outputs.bandit_high }} HIGH issues |" >> $GITHUB_STEP_SUMMARY
          fi
```

### 3.3 Stage 3: Unit Testing

```yaml
  # Stage 3: Unit Testing
  unit-tests:
    name: 🧪 Unit Tests
    runs-on: ubuntu-24.04
    needs: [setup, code-quality]
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo_test
          POSTGRES_DB: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
    
    env:
      PGHOST: localhost
      PGPORT: 5432
      PGUSER: odoo
      PGPASSWORD: odoo_test
      PGDATABASE: odoo_test_${{ github.run_id }}_${{ github.run_attempt }}
      ODOO_RC: ${{ github.workspace }}/.odoorc_test
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          cache: 'pip'
      
      - name: Install Dependencies
        run: |
          pip install --upgrade pip
          pip install -r requirements.txt
          pip install -r requirements-dev.txt
          pip install coverage pytest pytest-cov
      
      - name: Setup Odoo Configuration
        run: |
          cat > $ODOO_RC << 'EOF'
          [options]
          admin_passwd = admin_test_$(date +%s)
          db_host = localhost
          db_port = 5432
          db_user = odoo
          db_password = odoo_test
          db_name = ${PGDATABASE}
          addons_path = /tmp/odoo/addons,./addons,./custom_addons
          data_dir = /tmp/odoo-data
          log_level = test
          logfile = /tmp/odoo-test.log
          without_demo = False
          test_enable = True
          test_tags = /sd_lc_management,/sd_landing_cost,/sd_bangladesh_vat,/account_credit_control,/partner_credit_limit,/base_tier_validation
          
          [queue_job]
          channels = root:2
          EOF
      
      - name: Wait for PostgreSQL
        run: |
          for i in {1..10}; do
            if pg_isready -h localhost -p 5432; then
              echo "PostgreSQL is ready"
              break
            fi
            echo "Waiting for PostgreSQL..."
            sleep 2
          done
      
      - name: Initialize Test Database
        run: |
          # Create test database
          createdb -h localhost -U odoo -w ${PGDATABASE} || true
          
          # Install base module
          python /tmp/odoo/odoo-bin \
            -c $ODOO_RC \
            -d ${PGDATABASE} \
            -i base \
            --stop-after-init \
            --no-http \
            --log-level=warn
      
      - name: Run Unit Tests with Coverage
        id: pytest
        run: |
          mkdir -p reports
          
          # Run tests with coverage
          coverage run \
            --source=./custom_addons \
            --branch \
            -m pytest \
            --tb=short \
            --verbose \
            --junitxml=reports/pytest-junit.xml \
            --html=reports/pytest-report.html \
            custom_addons/*/tests/ 2>&1 | tee reports/pytest-output.txt || true
          
          # Generate coverage report
          coverage xml -o reports/coverage.xml
          coverage html -d reports/coverage-html
          coverage report > reports/coverage-summary.txt
          
          # Extract coverage percentage
          COVERAGE=$(coverage report | grep TOTAL | awk '{print $4}' | sed 's/%//' || echo "0")
          echo "coverage=$COVERAGE" >> $GITHUB_OUTPUT
          echo "Test Coverage: $COVERAGE%"
          
          # Check coverage threshold (90%)
          if (( $(echo "$COVERAGE < 90" | bc -l) )); then
            echo "::error::Code coverage $COVERAGE% is below threshold 90%"
            exit 1
          fi
      
      - name: Run Odoo-specific Tests
        id: odoo_tests
        run: |
          mkdir -p reports
          
          # Run Odoo tests for custom modules
          python /tmp/odoo/odoo-bin \
            -c $ODOO_RC \
            -d ${PGDATABASE} \
            -u sd_lc_management,sd_landing_cost,sd_bangladesh_vat,sd_mobile_sales,account_credit_control,partner_credit_limit,base_tier_validation \
            --test-enable \
            --stop-after-init \
            --no-http \
            --log-level=test \
            2>&1 | tee reports/odoo-test-output.txt || true
          
          # Parse test results
          TESTS_RUN=$(grep -oP '\d+(?= tests run)' reports/odoo-test-output.txt | tail -1 || echo "0")
          TESTS_FAILED=$(grep -oP '\d+(?= tests failed)' reports/odoo-test-output.txt | tail -1 || echo "0")
          TESTS_PASSED=$((TESTS_RUN - TESTS_FAILED))
          
          echo "tests_run=$TESTS_RUN" >> $GITHUB_OUTPUT
          echo "tests_failed=$TESTS_FAILED" >> $GITHUB_OUTPUT
          echo "tests_passed=$TESTS_PASSED" >> $GITHUB_OUTPUT
          
          echo "Odoo Tests: $TESTS_RUN run, $TESTS_FAILED failed, $TESTS_PASSED passed"
          
          if [ "$TESTS_FAILED" -gt 0 ]; then
            echo "::error::$TESTS_FAILED Odoo tests failed"
            exit 1
          fi
      
      - name: Upload Test Reports
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: unit-test-reports
          path: reports/
          retention-days: 30
      
      - name: Test Summary
        if: always()
        run: |
          echo "### Unit Test Summary :test_tube:" >> $GITHUB_STEP_SUMMARY
          echo "" >> $GITHUB_STEP_SUMMARY
          echo "| Metric | Value |" >> $GITHUB_STEP_SUMMARY
          echo "|--------|-------|" >> $GITHUB_STEP_SUMMARY
          echo "| Coverage | ${{ steps.pytest.outputs.coverage }}% |" >> $GITHUB_STEP_SUMMARY
          echo "| Odoo Tests Run | ${{ steps.odoo_tests.outputs.tests_run }} |" >> $GITHUB_STEP_SUMMARY
          echo "| Odoo Tests Passed | ${{ steps.odoo_tests.outputs.tests_passed }} |" >> $GITHUB_STEP_SUMMARY
          echo "| Odoo Tests Failed | ${{ steps.odoo_tests.outputs.tests_failed }} |" >> $GITHUB_STEP_SUMMARY
```

### 3.4 Stage 4: Integration Testing

```yaml
  # Stage 4: Integration Testing
  integration-tests:
    name: 🔗 Integration Tests
    runs-on: ubuntu-24.04
    needs: [setup, unit-tests]
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo_test
          POSTGRES_DB: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
      redis:
        image: redis:7-alpine
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 6379:6379
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          cache: 'pip'
      
      - name: Install Dependencies
        run: |
          pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest requests httpx
      
      - name: Start Odoo Server
        run: |
          # Setup Odoo configuration
          cat > .odoorc_integration << 'EOF'
          [options]
          admin_passwd = admin_integration
          db_host = localhost
          db_port = 5432
          db_user = odoo
          db_password = odoo_test
          db_name = odoo_integration
          addons_path = /tmp/odoo/addons,./addons,./custom_addons
          data_dir = /tmp/odoo-data
          log_level = info
          logfile = /tmp/odoo-integration.log
          xmlrpc_port = 8069
          xmlrpc_interface = 127.0.0.1
          workers = 2
          limit_time_cpu = 600
          limit_time_real = 1200
          without_demo = False
          
          [queue_job]
          channels = root:2
          
          [session]
          session_store = redis
          redis_host = localhost
          redis_port = 6379
          EOF
          
          # Create database
          createdb -h localhost -U odoo -w odoo_integration || true
          
          # Start Odoo in background
          python /tmp/odoo/odoo-bin \
            -c .odoorc_integration \
            -d odoo_integration \
            -i base,sd_lc_management,sd_landing_cost,sd_bangladesh_vat,account_credit_control,partner_credit_limit,base_tier_validation \
            --stop-after-init \
            --no-http
          
          # Start Odoo server
          python /tmp/odoo/odoo-bin \
            -c .odoorc_integration \
            -d odoo_integration \
            --no-database-list &
          
          # Wait for server to be ready
          for i in {1..30}; do
            if curl -s http://localhost:8069/web/database/selector > /dev/null 2>&1; then
              echo "Odoo server is ready"
              break
            fi
            echo "Waiting for Odoo server..."
            sleep 5
          done
      
      - name: Run API Integration Tests
        run: |
          mkdir -p reports
          
          # Run integration tests
          python -m pytest \
            tests/integration/ \
            --tb=short \
            --verbose \
            --junitxml=reports/integration-junit.xml \
            --html=reports/integration-report.html \
            -v 2>&1 | tee reports/integration-output.txt
      
      - name: Run LC Management Integration Tests
        run: |
          # Test LC creation workflow
          python tests/integration/test_lc_workflow.py \
            --base-url http://localhost:8069 \
            --database odoo_integration \
            --username admin \
            --password admin_integration 2>&1 | tee -a reports/integration-output.txt
      
      - name: Run Landing Cost Integration Tests
        run: |
          # Test landing cost calculation
          python tests/integration/test_landing_cost.py \
            --base-url http://localhost:8069 \
            --database odoo_integration \
            --username admin \
            --password admin_integration 2>&1 | tee -a reports/integration-output.txt
      
      - name: Test Database Connectivity
        run: |
          # Verify PostgreSQL connection
          psql -h localhost -U odoo -d odoo_integration -c "\dt" > /dev/null
          
          # Verify Redis connection
          redis-cli ping | grep -q "PONG" && echo "Redis connected"
      
      - name: Stop Odoo Server
        if: always()
        run: |
          # Stop Odoo
          pkill -f "odoo-bin" || true
          
          # Cleanup database
          dropdb -h localhost -U odoo --if-exists odoo_integration || true
      
      - name: Upload Integration Test Reports
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: integration-test-reports
          path: reports/
          retention-days: 30
```

### 3.5 Stage 5: Docker Build

```yaml
  # Stage 5: Docker Build
  docker-build:
    name: 🐳 Docker Build
    runs-on: ubuntu-24.04
    needs: [setup, integration-tests]
    outputs:
      image_tag: ${{ steps.meta.outputs.tags }}
      image_digest: ${{ steps.build.outputs.digest }}
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3
        with:
          install: true
          driver-opts: |
            image=moby/buildkit:master
            network=host
      
      - name: Docker Meta
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: |
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=ref,event=branch
            type=ref,event=pr
            type=semver,pattern={{version}}
            type=semver,pattern={{major}}.{{minor}}
            type=semver,pattern={{major}}
            type=sha,prefix={{branch}}-,suffix=,format=short
            type=raw,value=${{ needs.setup.outputs.version }},enable=true
            type=raw,value=latest,enable={{is_default_branch}}
      
      - name: Build Docker Image
        id: build
        uses: docker/build-push-action@v5
        with:
          context: .
          file: ./Dockerfile
          push: false
          load: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha,scope=${{ github.ref_name }}
          cache-to: type=gha,mode=max,scope=${{ github.ref_name }}
          build-args: |
            PYTHON_VERSION=${{ env.PYTHON_VERSION }}
            ODOO_VERSION=${{ env.ODOO_VERSION }}
            BUILD_DATE=${{ github.event.head_commit.timestamp }}
            BUILD_COMMIT=${{ github.sha }}
            BUILD_BRANCH=${{ github.ref_name }}
      
      - name: Test Docker Image
        run: |
          # Run container and test basic functionality
          docker run -d --name odoo-test -p 8069:8069 \
            -e DB_HOST=localhost \
            -e DB_PORT=5432 \
            -e DB_USER=odoo \
            -e DB_PASSWORD=odoo_test \
            ${{ steps.meta.outputs.tags }} &
          
          # Wait for health check
          sleep 30
          
          # Check if container is running
          docker ps | grep odoo-test
          
          # Cleanup
          docker stop odoo-test || true
          docker rm odoo-test || true
      
      - name: Export Docker Image
        run: |
          mkdir -p artifacts
          docker save ${{ steps.meta.outputs.tags }} | gzip > artifacts/${{ env.IMAGE_NAME }}-${{ needs.setup.outputs.version }}.tar.gz
      
      - name: Upload Docker Image Artifact
        uses: actions/upload-artifact@v4
        with:
          name: docker-image-${{ needs.setup.outputs.version }}
          path: artifacts/
          retention-days: 7
```

#### 3.5.1 Multi-Stage Dockerfile

```dockerfile
# =============================================================================
# Smart Distribution ERP - Multi-Stage Dockerfile
# Platform: Odoo 19 Community Edition
# =============================================================================

# -----------------------------------------------------------------------------
# Stage 1: Dependencies Builder
# -----------------------------------------------------------------------------
FROM python:3.11-slim-bookworm AS builder

# Build arguments
ARG PYTHON_VERSION=3.11
ARG ODOO_VERSION=19.0

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    g++ \
    libxml2-dev \
    libxslt1-dev \
    libevent-dev \
    libsasl2-dev \
    libldap2-dev \
    libpq-dev \
    libpng-dev \
    libjpeg-dev \
    libfreetype6-dev \
    zlib1g-dev \
    libxmlsec1-dev \
    libxmlsec1-openssl \
    pkg-config \
    git \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Create virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Upgrade pip and install base tools
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# Install Python dependencies
COPY requirements.txt /tmp/requirements.txt
COPY requirements-prod.txt /tmp/requirements-prod.txt

RUN pip install --no-cache-dir -r /tmp/requirements.txt && \
    pip install --no-cache-dir -r /tmp/requirements-prod.txt

# Install Odoo
RUN git clone --depth 1 --branch ${ODOO_VERSION} https://github.com/odoo/odoo.git /tmp/odoo && \
    pip install --no-cache-dir -e /tmp/odoo

# -----------------------------------------------------------------------------
# Stage 2: Production Image
# -----------------------------------------------------------------------------
FROM python:3.11-slim-bookworm AS production

# Metadata labels
LABEL maintainer="Smart Distribution Technical Team <tech@smartdistributionbd.com>"
LABEL description="Smart Distribution UniERP Ver 19.00 - Odoo Community Edition"
LABEL version="1.0.0"

# Build arguments
ARG BUILD_DATE
ARG BUILD_COMMIT
ARG BUILD_BRANCH

# Environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONFAULTHANDLER=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DEBIAN_FRONTEND=noninteractive \
    ODOO_RC=/etc/odoo/odoo.conf \
    ODOO_DATA_DIR=/var/lib/odoo \
    ODOO_LOG_DIR=/var/log/odoo \
    ODOO_ADDONS_DIR=/mnt/extra-addons \
    PATH="/opt/venv/bin:$PATH"

# Create odoo user and directories
RUN groupadd -r odoo --gid=999 && \
    useradd -r -g odoo --uid=999 --home-dir=$ODOO_DATA_DIR --shell=/bin/bash odoo && \
    mkdir -p $ODOO_DATA_DIR $ODOO_LOG_DIR $ODOO_ADDONS_DIR /etc/odoo && \
    chown -R odoo:odoo $ODOO_DATA_DIR $ODOO_LOG_DIR $ODOO_ADDONS_DIR /etc/odoo

# Install runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    # System utilities
    curl \
    ca-certificates \
    gnupg \
    # PostgreSQL client
    postgresql-client-15 \
    # Image processing
    libpng16-16 \
    libjpeg62-turbo \
    libfreetype6 \
    # XML processing
    libxml2 \
    libxslt1.1 \
    libxmlsec1 \
    libxmlsec1-openssl \
    # LDAP support
    libldap-2.5-0 \
    libsasl2-2 \
    # Other libraries
    libevent-2.1-7 \
    libpq5 \
    zlib1g \
    # Fonts for reports
    fonts-liberation \
    fonts-dejavu \
    # Health check
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# Copy Python environment from builder
COPY --from=builder /opt/venv /opt/venv
COPY --from=builder /tmp/odoo /usr/lib/python3/dist-packages/odoo

# Copy Odoo entrypoint and scripts
COPY --from=builder /tmp/odoo/setup/odoo /usr/local/bin/odoo
COPY --from=builder /tmp/odoo/debian/odoo.conf /etc/odoo/odoo.conf.template

# Copy custom addons
COPY --chown=odoo:odoo addons/ $ODOO_ADDONS_DIR/
COPY --chown=odoo:odoo custom_addons/ $ODOO_ADDONS_DIR/

# Copy configuration and scripts
COPY --chown=odoo:odoo docker/entrypoint.sh /entrypoint.sh
COPY --chown=odoo:odoo docker/wait-for-psql.py /wait-for-psql.py

# Make scripts executable
RUN chmod +x /entrypoint.sh /wait-for-psql.py

# Copy Odoo configuration template
RUN cat > $ODOO_RC << 'EOF'
[options]
admin_passwd = ${ODOO_ADMIN_PASSWORD:-admin}
db_host = ${DB_HOST:-db}
db_port = ${DB_PORT:-5432}
db_user = ${DB_USER:-odoo}
db_password = ${DB_PASSWORD:-odoo}
db_name = ${DB_NAME}
db_sslmode = ${DB_SSLMODE:-prefer}
db_maxconn = ${DB_MAXCONN:-64}
addons_path = /usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons
data_dir = /var/lib/odoo
logfile = /var/log/odoo/odoo-server.log
log_level = ${ODOO_LOG_LEVEL:-info}
log_handler = [':INFO']
xmlrpc = True
xmlrpc_interface = ${ODOO_XMLRPC_INTERFACE:-0.0.0.0}
xmlrpc_port = ${ODOO_XMLRPC_PORT:-8069}
longpolling_port = ${ODOO_LONGPOLLING_PORT:-8072}
proxy_mode = ${ODOO_PROXY_MODE:-False}
workers = ${ODOO_WORKERS:-0}
max_cron_threads = ${ODOO_MAX_CRON_THREADS:-2}
limit_memory_soft = ${ODOO_LIMIT_MEMORY_SOFT:-2147483648}
limit_memory_hard = ${ODOO_LIMIT_MEMORY_HARD:-2684354560}
limit_request = ${ODOO_LIMIT_REQUEST:-8192}
limit_time_cpu = ${ODOO_LIMIT_TIME_CPU:-60}
limit_time_real = ${ODOO_LIMIT_TIME_REAL:-120}
limit_time_real_cron = ${ODOO_LIMIT_TIME_REAL_CRON:-120}
list_db = ${ODOO_LIST_DB:-False}
without_demo = ${ODOO_WITHOUT_DEMO:-all}
server_wide_modules = ${ODOO_SERVER_WIDE_MODULES:-base,web}

[queue_job]
channels = ${QUEUE_JOB_CHANNELS:-root:2}
EOF

# Set proper permissions
RUN chown odoo:odoo $ODOO_RC && \
    chmod 640 $ODOO_RC

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:8069/web/health || exit 1

# Expose ports
EXPOSE 8069 8072

# Switch to odoo user
USER odoo

# Set working directory
WORKDIR $ODOO_DATA_DIR

# Entrypoint
ENTRYPOINT ["/entrypoint.sh"]

# Default command
CMD ["odoo"]

# -----------------------------------------------------------------------------
# Stage 3: Development Image (optional)
# -----------------------------------------------------------------------------
FROM production AS development

USER root

# Install development dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    vim \
    git \
    ssh \
    htop \
    iputils-ping \
    net-tools \
    && rm -rf /var/lib/apt/lists/*

# Install development Python packages
RUN pip install --no-cache-dir \
    debugpy \
    ipdb \
    pudb \
    pytest \
    pytest-cov \
    black \
    isort \
    flake8 \
    pylint \
    mypy

# Enable debug mode
ENV ODOO_DEBUG=1 \
    ODOO_LOG_LEVEL=debug

USER odoo
```

### 3.6 Stage 6: Push to Container Registry

```yaml
  # Stage 6: Push to Container Registry
  push-registry:
    name: 📤 Push to Registry
    runs-on: ubuntu-24.04
    needs: [setup, docker-build]
    if: github.event_name != 'pull_request'
    
    steps:
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3
      
      # Option 1: DigitalOcean Container Registry
      - name: Login to DigitalOcean Container Registry
        if: env.REGISTRY == 'registry.digitalocean.com'
        uses: docker/login-action@v3
        with:
          registry: registry.digitalocean.com
          username: ${{ secrets.DOCR_TOKEN }}
          password: ${{ secrets.DOCR_TOKEN }}
      
      # Option 2: AWS ECR
      - name: Configure AWS Credentials
        if: env.REGISTRY == '*.amazonaws.com'
        uses: aws-actions/configure-aws-credentials@v4
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ap-southeast-1
      
      - name: Login to Amazon ECR
        if: env.REGISTRY == '*.amazonaws.com'
        uses: aws-actions/amazon-ecr-login@v2
      
      # Option 3: Docker Hub
      - name: Login to Docker Hub
        if: env.REGISTRY == 'docker.io'
        uses: docker/login-action@v3
        with:
          username: ${{ secrets.DOCKER_USERNAME }}
          password: ${{ secrets.DOCKER_PASSWORD }}
      
      - name: Download Docker Image Artifact
        uses: actions/download-artifact@v4
        with:
          name: docker-image-${{ needs.setup.outputs.version }}
          path: artifacts/
      
      - name: Load and Tag Docker Image
        run: |
          # Load the image
          docker load < artifacts/${{ env.IMAGE_NAME }}-${{ needs.setup.outputs.version }}.tar.gz
          
          # Tag for registry
          docker tag ${{ env.IMAGE_NAME }}:${{ needs.setup.outputs.version }} \
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ needs.setup.outputs.version }}
          
          # Tag as latest for main branch
          if [ "${{ github.ref }}" == "refs/heads/main" ]; then
            docker tag ${{ env.IMAGE_NAME }}:${{ needs.setup.outputs.version }} \
              ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest
          fi
      
      - name: Push Docker Image
        run: |
          # Push version tag
          docker push ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ needs.setup.outputs.version }}
          
          # Push latest tag for main branch
          if [ "${{ github.ref }}" == "refs/heads/main" ]; then
            docker push ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest
          fi
          
          echo "Image pushed: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ needs.setup.outputs.version }}"
      
      - name: Generate SBOM
        run: |
          # Install Syft
          curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sh -s -- -b /usr/local/bin
          
          # Generate SBOM
          syft ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ needs.setup.outputs.version }} \
            -o spdx-json=sbom.spdx.json \
            -o cyclonedx-json=sbom.cyclonedx.json
      
      - name: Scan Image with Trivy
        run: |
          # Install Trivy
          curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sh -s -- -b /usr/local/bin
          
          # Scan the image
          trivy image \
            --severity HIGH,CRITICAL \
            --exit-code 1 \
            --format sarif \
            --output trivy-image-results.sarif \
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ needs.setup.outputs.version }}
      
      - name: Upload SBOM and Scan Results
        uses: actions/upload-artifact@v4
        with:
          name: security-scan-results
          path: |
            sbom.*.json
            trivy-image-results.sarif
          retention-days: 90
```

### 3.7 Stage 7: Deploy to Staging

```yaml
# .github/workflows/cd-staging.yml
name: Deploy to Staging

on:
  workflow_run:
    workflows: ["Smart Distribution CI/CD Pipeline"]
    branches: [develop, 'release/*']
    types: [completed]
  workflow_dispatch:
    inputs:
      image_tag:
        description: 'Docker image tag to deploy'
        required: true
        default: 'latest'

env:
  KUBE_NAMESPACE: staging
  HELM_RELEASE: smart-distribution-staging
  HELM_CHART: ./helm-charts/smart-distribution

jobs:
  deploy-staging:
    name: 🚀 Deploy to Staging
    runs-on: ubuntu-24.04
    if: ${{ github.event.workflow_run.conclusion == 'success' }}
    environment:
      name: staging
      url: https://staging.smartdistributionbd.com
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Setup kubectl
        uses: azure/setup-kubectl@v3
        with:
          version: 'v1.29.0'
      
      - name: Setup Helm
        uses: azure/setup-helm@v4
        with:
          version: 'v3.13.0'
      
      - name: Configure Kubernetes Access
        run: |
          # Setup kubeconfig from secret
          mkdir -p ~/.kube
          echo "${{ secrets.KUBE_CONFIG_STAGING }}" | base64 -d > ~/.kube/config
          chmod 600 ~/.kube/config
          
          # Test connection
          kubectl cluster-info
          kubectl get nodes
      
      - name: Create Namespace if not exists
        run: |
          kubectl create namespace ${{ env.KUBE_NAMESPACE }} --dry-run=client -o yaml | kubectl apply -f -
          kubectl label namespace ${{ env.KUBE_NAMESPACE }} environment=staging --overwrite
      
      - name: Create Image Pull Secret
        run: |
          kubectl create secret docker-registry regcred \
            --docker-server=${{ secrets.REGISTRY_URL }} \
            --docker-username=${{ secrets.REGISTRY_USERNAME }} \
            --docker-password=${{ secrets.REGISTRY_PASSWORD }} \
            --namespace=${{ env.KUBE_NAMESPACE }} \
            --dry-run=client -o yaml | kubectl apply -f -
      
      - name: Deploy with Helm
        run: |
          # Determine image tag
          if [ "${{ github.event_name }}" == "workflow_dispatch" ]; then
            IMAGE_TAG="${{ github.event.inputs.image_tag }}"
          else
            IMAGE_TAG="${{ github.sha }}"
          fi
          
          # Deploy with Helm
          helm upgrade --install ${{ env.HELM_RELEASE }} ${{ env.HELM_CHART }} \
            --namespace ${{ env.KUBE_NAMESPACE }} \
            --set image.repository=${{ secrets.REGISTRY_URL }}/${{ secrets.IMAGE_NAME }} \
            --set image.tag=$IMAGE_TAG \
            --set image.pullPolicy=Always \
            --set replicaCount=2 \
            --set resources.requests.cpu=500m \
            --set resources.requests.memory=1Gi \
            --set resources.limits.cpu=2000m \
            --set resources.limits.memory=4Gi \
            --set env.ODOO_ENVIRONMENT=staging \
            --set env.ODOO_LOG_LEVEL=debug \
            --set env.DB_HOST=${{ secrets.STAGING_DB_HOST }} \
            --set env.DB_NAME=${{ secrets.STAGING_DB_NAME }} \
            --set env.DB_USER=${{ secrets.STAGING_DB_USER }} \
            --set secrets.dbPassword=${{ secrets.STAGING_DB_PASSWORD }} \
            --set secrets.adminPassword=${{ secrets.STAGING_ADMIN_PASSWORD }} \
            --set ingress.enabled=true \
            --set ingress.hosts[0].host=staging.smartdistributionbd.com \
            --set ingress.tls[0].secretName=staging-tls \
            --set ingress.tls[0].hosts[0]=staging.smartdistributionbd.com \
            --set autoscaling.enabled=false \
            --wait \
            --timeout=10m \
            --atomic
      
      - name: Run Database Migrations
        run: |
          # Get pod name
          POD_NAME=$(kubectl get pods -n ${{ env.KUBE_NAMESPACE }} \
            -l app.kubernetes.io/name=smart-distribution \
            -o jsonpath='{.items[0].metadata.name}')
          
          # Run migrations
          kubectl exec -n ${{ env.KUBE_NAMESPACE }} $POD_NAME -- \
            odoo -u all -d ${{ secrets.STAGING_DB_NAME }} --stop-after-init --no-http
      
      - name: Verify Deployment
        run: |
          # Wait for rollout
          kubectl rollout status deployment/${{ env.HELM_RELEASE }} \
            -n ${{ env.KUBE_NAMESPACE }} \
            --timeout=5m
          
          # Check pod status
          kubectl get pods -n ${{ env.KUBE_NAMESPACE }}
          
          # Check service
          kubectl get svc -n ${{ env.KUBE_NAMESPACE }}
      
      - name: Run Smoke Tests
        run: |
          # Wait for service to be ready
          sleep 30
          
          # Run health check script
          chmod +x scripts/health-check.sh
          ./scripts/health-check.sh \
            --url https://staging.smartdistributionbd.com \
            --timeout 300
```

### 3.8 Stage 8: Automated Testing on Staging

```yaml
  smoke-tests:
    name: 🧪 Staging Smoke Tests
    runs-on: ubuntu-24.04
    needs: deploy-staging
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install Test Dependencies
        run: |
          pip install requests pytest pytest-html selenium webdriver-manager
      
      - name: Run Smoke Tests
        run: |
          chmod +x scripts/smoke-test.sh
          ./scripts/smoke-test.sh \
            --base-url https://staging.smartdistributionbd.com \
            --admin-user ${{ secrets.STAGING_ADMIN_USER }} \
            --admin-password ${{ secrets.STAGING_ADMIN_PASSWORD }}
      
      - name: Run UAT Automation
        run: |
          python -m pytest tests/uat/ \
            --base-url=https://staging.smartdistributionbd.com \
            --junitxml=reports/uat-results.xml \
            --html=reports/uat-report.html
      
      - name: Upload Test Results
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: staging-test-results
          path: reports/
          retention-days: 30
```

### 3.9 Stage 9: Manual Approval Gate

```yaml
# .github/workflows/cd-production.yml
name: Deploy to Production

on:
  workflow_run:
    workflows: ["Deploy to Staging"]
    branches: [main]
    types: [completed]
  workflow_dispatch:
    inputs:
      image_tag:
        description: 'Docker image tag to deploy'
        required: true
        default: 'latest'
      skip_tests:
        description: 'Skip smoke tests (emergency only)'
        type: boolean
        default: false

env:
  KUBE_NAMESPACE: production
  HELM_RELEASE: smart-distribution-prod

jobs:
  # Stage 9: Approval Gate
  approval-check:
    name: ✅ Approval Check
    runs-on: ubuntu-24.04
    outputs:
      approved: ${{ steps.check.outputs.approved }}
    steps:
      - name: Check Manual Approval
        id: check
        run: |
          # In practice, this would check for a GitHub Environment approval
          # The actual approval is handled by the 'environment' configuration below
          echo "approved=true" >> $GITHUB_OUTPUT
          echo "Deployment approved for production"

  # Wait for approval before proceeding
  production-gate:
    name: 🚪 Production Gate
    runs-on: ubuntu-24.04
    needs: approval-check
    environment:
      name: production
      url: https://erp.smartdistributionbd.com
    steps:
      - name: Approval Received
        run: |
          echo "Production deployment approved"
          echo "Approved by: ${{ github.actor }}"
          echo "Approval time: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
      
      - name: Notify Team - Deployment Starting
        uses: slackapi/slack-github-action@v1
        with:
          payload: |
            {
              "text": "🚀 Production deployment starting",
              "blocks": [
                {
                  "type": "header",
                  "text": {
                    "type": "plain_text",
                    "text": "🚀 Production Deployment Started"
                  }
                },
                {
                  "type": "section",
                  "fields": [
                    {
                      "type": "mrkdwn",
                      "text": "*Version:*\n${{ github.ref_name }}"
                    },
                    {
                      "type": "mrkdwn",
                      "text": "*Triggered by:*\n${{ github.actor }}"
                    },
                    {
                      "type": "mrkdwn",
                      "text": "*Commit:*\n${{ github.sha }}"
                    },
                    {
                      "type": "mrkdwn",
                      "text": "*Time:*\n$(date -u +%Y-%m-%dT%H:%M:%SZ)"
                    }
                  ]
                }
              ]
            }
        env:
          SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

### 3.10 Stage 10: Deploy to Production (Blue-Green)

```yaml
  deploy-production:
    name: 🚀 Deploy to Production
    runs-on: ubuntu-24.04
    needs: production-gate
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Setup kubectl
        uses: azure/setup-kubectl@v3
        with:
          version: 'v1.29.0'
      
      - name: Setup Helm
        uses: azure/setup-helm@v4
        with:
          version: 'v3.13.0'
      
      - name: Configure Kubernetes Access
        run: |
          mkdir -p ~/.kube
          echo "${{ secrets.KUBE_CONFIG_PRODUCTION }}" | base64 -d > ~/.kube/config
          chmod 600 ~/.kube/config
          kubectl cluster-info
      
      - name: Determine Blue/Green Deployment
        id: deployment-color
        run: |
          # Check current active color
          CURRENT_COLOR=$(kubectl get service smart-distribution-prod -n production \
            -o jsonpath='{.spec.selector.color}' 2>/dev/null || echo "blue")
          
          if [ "$CURRENT_COLOR" == "blue" ]; then
            echo "new_color=green" >> $GITHUB_OUTPUT
            echo "old_color=blue" >> $GITHUB_OUTPUT
          else
            echo "new_color=blue" >> $GITHUB_OUTPUT
            echo "old_color=green" >> $GITHUB_OUTPUT
          fi
          
          echo "Current color: $CURRENT_COLOR"
          echo "Deploying to: ${{ steps.deployment-color.outputs.new_color }}"
      
      - name: Backup Database
        run: |
          BACKUP_NAME="pre-deploy-$(date +%Y%m%d-%H%M%S)"
          
          # Create backup using pg_dump
          kubectl run db-backup-${BACKUP_NAME} \
            --rm -i --restart=Never \
            --image=postgres:15 \
            --namespace=production \
            --env="PGHOST=${{ secrets.PROD_DB_HOST }}" \
            --env="PGDATABASE=${{ secrets.PROD_DB_NAME }}" \
            --env="PGUSER=${{ secrets.PROD_DB_USER }}" \
            --env="PGPASSWORD=${{ secrets.PROD_DB_PASSWORD }}" \
            -- sh -c "pg_dump -Fc | gzip" > backups/${BACKUP_NAME}.sql.gz
          
          # Upload to S3
          aws s3 cp backups/${BACKUP_NAME}.sql.gz \
            s3://${{ secrets.BACKUP_S3_BUCKET }}/backups/
          
          echo "backup_name=$BACKUP_NAME" >> $GITHUB_OUTPUT
      
      - name: Deploy New Color
        run: |
          IMAGE_TAG="${{ github.event.inputs.image_tag || github.sha }}"
          NEW_COLOR="${{ steps.deployment-color.outputs.new_color }}"
          
          # Deploy new color
          helm upgrade --install ${{ env.HELM_RELEASE }}-${{ NEW_COLOR }} \
            ./helm-charts/smart-distribution \
            --namespace ${{ env.KUBE_NAMESPACE }} \
            --set image.repository=${{ secrets.REGISTRY_URL }}/${{ secrets.IMAGE_NAME }} \
            --set image.tag=$IMAGE_TAG \
            --set replicaCount=3 \
            --set color=$NEW_COLOR \
            --set env.ODOO_ENVIRONMENT=production \
            --set env.ODOO_LOG_LEVEL=info \
            --set env.DB_HOST=${{ secrets.PROD_DB_HOST }} \
            --set env.DB_NAME=${{ secrets.PROD_DB_NAME }} \
            --set env.DB_USER=${{ secrets.PROD_DB_USER }} \
            --set secrets.dbPassword=${{ secrets.PROD_DB_PASSWORD }} \
            --set secrets.adminPassword=${{ secrets.PROD_ADMIN_PASSWORD }} \
            --set resources.requests.cpu=1000m \
            --set resources.requests.memory=2Gi \
            --set resources.limits.cpu=4000m \
            --set resources.limits.memory=8Gi \
            --set autoscaling.enabled=true \
            --set autoscaling.minReplicas=3 \
            --set autoscaling.maxReplicas=10 \
            --set autoscaling.targetCPUUtilizationPercentage=70 \
            --wait \
            --timeout=15m \
            --atomic
      
      - name: Run Database Migrations
        run: |
          POD_NAME=$(kubectl get pods -n ${{ env.KUBE_NAMESPACE }} \
            -l app.kubernetes.io/name=smart-distribution,color=${{ steps.deployment-color.outputs.new_color }} \
            -o jsonpath='{.items[0].metadata.name}')
          
          kubectl exec -n ${{ env.KUBE_NAMESPACE }} $POD_NAME -- \
            odoo -u all -d ${{ secrets.PROD_DB_NAME }} --stop-after-init --no-http
      
      - name: Health Check New Deployment
        run: |
          NEW_COLOR="${{ steps.deployment-color.outputs.new_color }}"
          
          # Wait for pods to be ready
          kubectl wait --for=condition=ready pod \
            -l app.kubernetes.io/name=smart-distribution,color=$NEW_COLOR \
            -n ${{ env.KUBE_NAMESPACE }} \
            --timeout=300s
          
          # Port forward for health check
          kubectl port-forward svc/${{ env.HELM_RELEASE }}-$NEW_COLOR 8080:8069 \
            -n ${{ env.KUBE_NAMESPACE }} &
          PF_PID=$!
          sleep 5
          
          # Health check
          chmod +x scripts/health-check.sh
          ./scripts/health-check.sh --url http://localhost:8080 --timeout 300
          
          # Cleanup port forward
          kill $PF_PID || true
      
      - name: Switch Traffic
        run: |
          NEW_COLOR="${{ steps.deployment-color.outputs.new_color }}"
          
          # Update service selector to new color
          kubectl patch service smart-distribution-prod \
            -n ${{ env.KUBE_NAMESPACE }} \
            --patch '{"spec":{"selector":{"color":"'$NEW_COLOR'"}}}'
          
          echo "Traffic switched to $NEW_COLOR"
      
      - name: Verify Production Deployment
        run: |
          # External health check
          ./scripts/health-check.sh \
            --url https://erp.smartdistributionbd.com \
            --timeout 300
      
      - name: Scale Down Old Color
        if: success()
        run: |
          OLD_COLOR="${{ steps.deployment-color.outputs.old_color }}"
          
          # Scale down old deployment
          helm upgrade --install ${{ env.HELM_RELEASE }}-${{ OLD_COLOR }} \
            ./helm-charts/smart-distribution \
            --namespace ${{ env.KUBE_NAMESPACE }} \
            --set replicaCount=0 \
            --wait \
            --timeout=5m
          
          echo "Old color ($OLD_COLOR) scaled down"
      
      - name: Rollback on Failure
        if: failure()
        run: |
          OLD_COLOR="${{ steps.deployment-color.outputs.old_color }}"
          NEW_COLOR="${{ steps.deployment-color.outputs.new_color }}"
          
          echo "Deployment failed, rolling back..."
          
          # Switch traffic back to old color
          kubectl patch service smart-distribution-prod \
            -n ${{ env.KUBE_NAMESPACE }} \
            --patch '{"spec":{"selector":{"color":"'$OLD_COLOR'"}}}'
          
          # Scale down failed deployment
          helm upgrade --install ${{ env.HELM_RELEASE }}-$NEW_COLOR \
            ./helm-charts/smart-distribution \
            --namespace ${{ env.KUBE_NAMESPACE }} \
            --set replicaCount=0
          
          # Restore database from backup if needed
          # aws s3 cp s3://${{ secrets.BACKUP_S3_BUCKET }}/backups/${{ steps.backup.outputs.backup_name }}.sql.gz - | \
          #   gunzip | psql ...
          
          echo "Rollback completed"
          exit 1
```

### 3.11 Stage 11: Post-Deployment Verification

```yaml
  post-deployment:
    name: ✓ Post-Deployment Verification
    runs-on: ubuntu-24.04
    needs: deploy-production
    if: always() && needs.deploy-production.result == 'success'
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
      
      - name: Run Production Smoke Tests
        run: |
          chmod +x scripts/smoke-test.sh
          ./scripts/smoke-test.sh \
            --base-url https://erp.smartdistributionbd.com \
            --admin-user ${{ secrets.PROD_ADMIN_USER }} \
            --admin-password ${{ secrets.PROD_ADMIN_PASSWORD }} \
            --critical-only
      
      - name: Verify Monitoring Alerts
        run: |
          # Check if monitoring is receiving data
          curl -s "${{ secrets.GRAFANA_URL }}/api/health" | grep -q "ok"
          
          # Check if alerts are not firing
          ALERTS=$(curl -s -H "Authorization: Bearer ${{ secrets.GRAFANA_API_KEY }}" \
            "${{ secrets.GRAFANA_URL }}/api/alerts" | grep -c '"state":"alerting"' || echo "0")
          
          if [ "$ALERTS" -gt 0 ]; then
            echo "Warning: $ALERTS alerts are firing"
            # Don't fail, just warn
          fi
      
      - name: Notify Success
        uses: slackapi/slack-github-action@v1
        with:
          payload: |
            {
              "text": "✅ Production deployment successful",
              "blocks": [
                {
                  "type": "header",
                  "text": {
                    "type": "plain_text",
                    "text": "✅ Production Deployment Successful"
                  }
                },
                {
                  "type": "section",
                  "fields": [
                    {
                      "type": "mrkdwn",
                      "text": "*Version:*\n${{ github.ref_name }}"
                    },
                    {
                      "type": "mrkdwn",
                      "text": "*Deployed by:*\n${{ github.actor }}"
                    },
                    {
                      "type": "mrkdwn",
                      "text": "*Commit:*\n<${{ github.server_url }}/${{ github.repository }}/commit/${{ github.sha }}|${{ github.sha }}>"
                    },
                    {
                      "type": "mrkdwn",
                      "text": "*URL:*\n<https://erp.smartdistributionbd.com|ERP Production>"
                    }
                  ]
                }
              ]
            }
        env:
          SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

---

## 4. Complete Configuration Files

### 4.1 Main CI Pipeline (.github/workflows/ci.yml)

```yaml
# .github/workflows/ci.yml
# Complete CI Pipeline for Smart Distribution ERP

name: Smart Distribution CI/CD Pipeline

on:
  push:
    branches: [main, develop, 'release/*', 'hotfix/*']
  pull_request:
    branches: [main, develop]
  workflow_dispatch:
    inputs:
      environment:
        description: 'Deployment environment'
        required: true
        default: 'staging'
        type: choice
        options:
          - staging
          - production

env:
  PYTHON_VERSION: '3.11'
  NODE_VERSION: '18'
  ODOO_VERSION: '19.0'
  REGISTRY: 'registry.digitalocean.com'
  IMAGE_NAME: 'smart-distribution-erp'
  POSTGRES_VERSION: '15'

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  # ============================================================================
  # STAGE 1: Code Checkout & Setup
  # ============================================================================
  setup:
    name: 📥 Checkout & Setup
    runs-on: ubuntu-24.04
    outputs:
      short_sha: ${{ steps.vars.outputs.short_sha }}
      version: ${{ steps.vars.outputs.version }}
      branch: ${{ steps.vars.outputs.branch }}
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0
          lfs: true
      
      - name: Set Environment Variables
        id: vars
        run: |
          echo "short_sha=$(git rev-parse --short HEAD)" >> $GITHUB_OUTPUT
          
          if [[ "${{ github.ref }}" == refs/tags/* ]]; then
            VERSION=${GITHUB_REF#refs/tags/}
          elif [[ "${{ github.ref }}" == refs/heads/release/* ]]; then
            VERSION=$(echo "${GITHUB_REF#refs/heads/release/}" | sed 's/^v//')-rc
          elif [[ "${{ github.ref }}" == refs/heads/main ]]; then
            VERSION=$(git describe --tags --always --match "v*" 2>/dev/null || echo "1.0.0")-$(date +%Y%m%d)-${GITHUB_SHA::7}
          else
            VERSION=dev-$(date +%Y%m%d)-${GITHUB_SHA::7}
          fi
          
          echo "version=$VERSION" >> $GITHUB_OUTPUT
          
          if [[ "${{ github.event_name }}" == "pull_request" ]]; then
            echo "branch=${{ github.base_ref }}" >> $GITHUB_OUTPUT
          else
            echo "branch=${GITHUB_REF#refs/heads/}" >> $GITHUB_OUTPUT
          fi

  # ============================================================================
  # STAGE 2: Code Quality Checks
  # ============================================================================
  code-quality:
    name: 🔍 Code Quality
    runs-on: ubuntu-24.04
    needs: setup
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
      
      - name: Install Tools
        run: |
          pip install \
            pylint pylint-odoo flake8 black isort \
            bandit safety
      
      - name: Run Black Check
        run: black --check --diff --line-length 88 addons/ custom_addons/
      
      - name: Run isort Check
        run: isort --check-only addons/ custom_addons/
      
      - name: Run Flake8
        run: flake8 --config=.flake8 addons/ custom_addons/
      
      - name: Run Pylint
        run: |
          pylint --load-plugins=pylint_odoo --rcfile=.pylintrc \
            --fail-under=8.0 addons/ custom_addons/
      
      - name: Run Bandit
        run: bandit -r addons/ custom_addons/ -ll

  # ============================================================================
  # STAGE 3: Unit Tests
  # ============================================================================
  unit-tests:
    name: 🧪 Unit Tests
    runs-on: ubuntu-24.04
    needs: code-quality
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo_test
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
      
      - name: Install Dependencies
        run: |
          pip install -r requirements.txt coverage pytest
      
      - name: Run Tests with Coverage
        run: |
          coverage run -m pytest custom_addons/*/tests/
          coverage report --fail-under=90
          coverage xml
      
      - name: Upload Coverage
        uses: codecov/codecov-action@v3
        with:
          files: ./coverage.xml

  # ============================================================================
  # STAGE 4: Integration Tests
  # ============================================================================
  integration-tests:
    name: 🔗 Integration Tests
    runs-on: ubuntu-24.04
    needs: unit-tests
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Run Integration Tests
        run: |
          echo "Integration tests would run here"
          # See full integration test configuration above

  # ============================================================================
  # STAGE 5 & 6: Docker Build & Push
  # ============================================================================
  docker-build-push:
    name: 🐳 Build & Push
    runs-on: ubuntu-24.04
    needs: [setup, integration-tests]
    if: github.event_name != 'pull_request'
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3
      
      - name: Login to Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ secrets.REGISTRY_TOKEN }}
          password: ${{ secrets.REGISTRY_TOKEN }}
      
      - name: Docker Metadata
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=semver,pattern={{version}}
            type=sha,prefix=,format=short
            type=raw,value=${{ needs.setup.outputs.version }}
            type=raw,value=latest,enable={{is_default_branch}}
      
      - name: Build and Push
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

### 4.2 Security Scan Workflow (.github/workflows/security-scan.yml)

```yaml
# .github/workflows/security-scan.yml
name: Security Scan

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]
  schedule:
    - cron: '0 2 * * *'  # Daily at 2 AM
  workflow_dispatch:

jobs:
  security-scan:
    name: 🔒 Security Scan
    runs-on: ubuntu-24.04
    permissions:
      actions: read
      contents: read
      security-events: write
    
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0
      
      # Python Security Scan
      - name: Run Bandit
        uses: PyCQA/bandit@main
        with:
          args: "-r . -f sarif -o bandit-results.sarif -ll -ii"
      
      - name: Upload Bandit Results
        uses: github/codeql-action/upload-sarif@v3
        if: always()
        with:
          sarif_file: bandit-results.sarif
          category: bandit
      
      # Dependency Vulnerability Scan
      - name: Run Safety Check
        run: |
          pip install safety
          safety check -r requirements.txt --json --output safety-results.json || true
          safety check -r requirements.txt --full-report
      
      # Secret Scanning
      - name: Secret Detection
        uses: trufflesecurity/trufflehog@main
        with:
          path: ./
          base: main
          head: HEAD
          extra_args: --debug --only-verified
      
      # CodeQL Analysis
      - name: Initialize CodeQL
        uses: github/codeql-action/init@v3
        with:
          languages: python, javascript
          queries: security-extended,security-and-quality
      
      - name: Autobuild
        uses: github/codeql-action/autobuild@v3
      
      - name: Perform CodeQL Analysis
        uses: github/codeql-action/analyze@v3
        with:
          category: "/language:python,javascript"
      
      # Trivy Filesystem Scan
      - name: Run Trivy Filesystem Scan
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: 'fs'
          scan-ref: '.'
          format: 'sarif'
          output: 'trivy-fs-results.sarif'
          severity: 'HIGH,CRITICAL'
      
      - name: Upload Trivy Results
        uses: github/codeql-action/upload-sarif@v3
        if: always()
        with:
          sarif_file: trivy-fs-results.sarif
          category: trivy-fs

  # Container Image Security Scan
  container-scan:
    name: 🐳 Container Security Scan
    runs-on: ubuntu-24.04
    if: github.event_name == 'pull_request'
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Build Image
        run: docker build -t test-image:latest .
      
      - name: Run Trivy Image Scan
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: 'test-image:latest'
          format: 'sarif'
          output: 'trivy-image-results.sarif'
      
      - name: Upload Image Scan Results
        uses: github/codeql-action/upload-sarif@v3
        if: always()
        with:
          sarif_file: trivy-image-results.sarif
          category: trivy-image
```

### 4.3 Health Check Script (scripts/health-check.sh)

```bash
#!/bin/bash
# =============================================================================
# Health Check Script for Smart Distribution ERP
# Usage: ./health-check.sh --url <URL> [--timeout <seconds>]
# =============================================================================

set -e

# Default values
URL=""
TIMEOUT=300
INTERVAL=10
VERBOSE=false

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --url)
            URL="$2"
            shift 2
            ;;
        --timeout)
            TIMEOUT="$2"
            shift 2
            ;;
        --interval)
            INTERVAL="$2"
            shift 2
            ;;
        --verbose)
            VERBOSE=true
            shift
            ;;
        -h|--help)
            echo "Usage: $0 --url <URL> [--timeout <seconds>] [--interval <seconds>] [--verbose]"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate URL
if [[ -z "$URL" ]]; then
    echo -e "${RED}Error: URL is required${NC}"
    exit 1
fi

echo "=========================================="
echo "Health Check for: $URL"
echo "Timeout: ${TIMEOUT}s, Interval: ${INTERVAL}s"
echo "=========================================="

# Health check endpoints
HEALTH_ENDPOINTS=(
    "/web/health"
    "/web/database/selector"
    "/web/login"
)

# Start time
START_TIME=$(date +%s)

# Function to check endpoint
check_endpoint() {
    local endpoint="$1"
    local full_url="${URL}${endpoint}"
    
    if [[ "$VERBOSE" == true ]]; then
        echo "Checking: $full_url"
    fi
    
    HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" \
        --max-time 30 \
        --retry 2 \
        "$full_url" 2>/dev/null || echo "000")
    
    if [[ "$HTTP_CODE" =~ ^(200|301|302)$ ]]; then
        return 0
    else
        return 1
    fi
}

# Main health check loop
ATTEMPTS=0
while true; do
    ATTEMPTS=$((ATTEMPTS + 1))
    CURRENT_TIME=$(date +%s)
    ELAPSED=$((CURRENT_TIME - START_TIME))
    
    # Check timeout
    if [[ $ELAPSED -ge $TIMEOUT ]]; then
        echo -e "${RED}❌ Health check timed out after ${TIMEOUT}s${NC}"
        echo "Total attempts: $ATTEMPTS"
        exit 1
    fi
    
    # Check all endpoints
    ALL_HEALTHY=true
    for endpoint in "${HEALTH_ENDPOINTS[@]}"; do
        if ! check_endpoint "$endpoint"; then
            ALL_HEALTHY=false
            if [[ "$VERBOSE" == true ]]; then
                echo -e "${YELLOW}  → $endpoint: Not ready${NC}"
            fi
            break
        fi
    done
    
    if [[ "$ALL_HEALTHY" == true ]]; then
        echo -e "${GREEN}✅ Health check passed${NC}"
        echo "Total attempts: $ATTEMPTS"
        echo "Time elapsed: ${ELAPSED}s"
        
        # Additional checks
        echo ""
        echo "Running additional checks..."
        
        # Check database connectivity
        DB_CHECK=$(curl -s "${URL}/web/health/db" 2>/dev/null | grep -o '"status":"ok"' || echo "")
        if [[ -n "$DB_CHECK" ]]; then
            echo -e "${GREEN}  ✓ Database connection: OK${NC}"
        else
            echo -e "${YELLOW}  ⚠ Database connection: Check manually${NC}"
        fi
        
        # Check Redis connectivity (if applicable)
        REDIS_CHECK=$(curl -s "${URL}/web/health/redis" 2>/dev/null | grep -o '"status":"ok"' || echo "")
        if [[ -n "$REDIS_CHECK" ]]; then
            echo -e "${GREEN}  ✓ Redis connection: OK${NC}"
        fi
        
        exit 0
    fi
    
    echo "Attempt $ATTEMPTS: Services not ready yet, waiting ${INTERVAL}s..."
    sleep $INTERVAL
done
```

### 4.4 Smoke Test Script (scripts/smoke-test.sh)

```bash
#!/bin/bash
# =============================================================================
# Smoke Test Script for Smart Distribution ERP
# Usage: ./smoke-test.sh --base-url <URL> --admin-user <user> --admin-password <pass>
# =============================================================================

set -e

# Configuration
BASE_URL=""
ADMIN_USER=""
ADMIN_PASSWORD=""
CRITICAL_ONLY=false
TIMEOUT=30

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --base-url)
            BASE_URL="$2"
            shift 2
            ;;
        --admin-user)
            ADMIN_USER="$2"
            shift 2
            ;;
        --admin-password)
            ADMIN_PASSWORD="$2"
            shift 2
            ;;
        --critical-only)
            CRITICAL_ONLY=true
            shift
            ;;
        --timeout)
            TIMEOUT="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate inputs
if [[ -z "$BASE_URL" ]]; then
    echo -e "${RED}Error: Base URL is required${NC}"
    exit 1
fi

# Test counters
TESTS_PASSED=0
TESTS_FAILED=0
TESTS_SKIPPED=0

# Test function
run_test() {
    local test_name="$1"
    local test_command="$2"
    local is_critical="$3"
    
    echo -n "Testing: $test_name... "
    
    if [[ "$CRITICAL_ONLY" == true && "$is_critical" != "true" ]]; then
        echo -e "${YELLOW}SKIPPED${NC}"
        TESTS_SKIPPED=$((TESTS_SKIPPED + 1))
        return 0
    fi
    
    if eval "$test_command" > /dev/null 2>&1; then
        echo -e "${GREEN}PASSED${NC}"
        TESTS_PASSED=$((TESTS_PASSED + 1))
        return 0
    else
        echo -e "${RED}FAILED${NC}"
        TESTS_FAILED=$((TESTS_FAILED + 1))
        if [[ "$is_critical" == "true" ]]; then
            return 1
        fi
        return 0
    fi
}

echo "=========================================="
echo "Smoke Tests for: $BASE_URL"
echo "=========================================="
echo ""

# =============================================================================
# CRITICAL TESTS (Must Pass)
# =============================================================================

# Test 1: Application is accessible
run_test "Application Accessibility" \
    "curl -s --max-time $TIMEOUT -o /dev/null -w '%{http_code}' $BASE_URL/web/login | grep -q '200\\|301\\|302'" \
    "true"

# Test 2: Login page loads
run_test "Login Page" \
    "curl -s --max-time $TIMEOUT $BASE_URL/web/login | grep -q 'odoo'" \
    "true"

# Test 3: Static assets are served
run_test "Static Assets" \
    "curl -s --max-time $TIMEOUT -o /dev/null -w '%{http_code}' $BASE_URL/web/static/lib/jquery/jquery.js | grep -q '200'" \
    "true"

# Test 4: Health endpoint (if available)
run_test "Health Endpoint" \
    "curl -s --max-time $TIMEOUT $BASE_URL/web/health | grep -q 'ok'" \
    "true"

# =============================================================================
# NON-CRITICAL TESTS
# =============================================================================

# Test 5: Database management page (if accessible)
run_test "Database Selector" \
    "curl -s --max-time $TIMEOUT $BASE_URL/web/database/selector | grep -q 'database'" \
    "false"

# Test 6: API endpoint accessibility
run_test "API Endpoints" \
    "curl -s --max-time $TIMEOUT $BASE_URL/web/session/get_session_info | grep -q 'result'" \
    "false"

# =============================================================================
# Authentication Tests (if credentials provided)
# =============================================================================

if [[ -n "$ADMIN_USER" && -n "$ADMIN_PASSWORD" ]]; then
    echo ""
    echo "Running authentication tests..."
    
    # Get session ID
    SESSION_INFO=$(curl -s -c /tmp/cookies.txt --max-time $TIMEOUT \
        "$BASE_URL/web/session/authenticate" \
        -H "Content-Type: application/json" \
        -d "{\"jsonrpc\":\"2.0\",\"method\":\"call\",\"params\":{\"db\":\"$DB_NAME\",\"login\":\"$ADMIN_USER\",\"password\":\"$ADMIN_PASSWORD\"},\"id\":1}" 2>/dev/null || echo "")
    
    run_test "User Authentication" \
        "echo '$SESSION_INFO' | grep -q 'uid'" \
        "true"
    
    # Test authenticated endpoints
    run_test "Web Client Access" \
        "curl -s -b /tmp/cookies.txt --max-time $TIMEOUT $BASE_URL/web | grep -q 'oe_web_client'" \
        "false"
fi

# =============================================================================
# Module-Specific Tests
# =============================================================================

echo ""
echo "Running module-specific tests..."

# LC Management module
run_test "LC Management Module" \
    "curl -s --max-time $TIMEOUT $BASE_URL/web#action=sd_lc_management.action_lc_dashboard | grep -q 'LC'" \
    "false"

# Landing Cost module
run_test "Landing Cost Module" \
    "curl -s --max-time $TIMEOUT $BASE_URL/web#action=sd_landing_cost.action_landing_cost_calculator | grep -q 'Landing Cost'" \
    "false"

# =============================================================================
# Summary
# =============================================================================

echo ""
echo "=========================================="
echo "Test Summary"
echo "=========================================="
echo -e "${GREEN}Passed:  $TESTS_PASSED${NC}"
echo -e "${RED}Failed:  $TESTS_FAILED${NC}"
echo -e "${YELLOW}Skipped: $TESTS_SKIPPED${NC}"
echo "=========================================="

if [[ $TESTS_FAILED -gt 0 ]]; then
    echo -e "${RED}❌ Smoke tests failed${NC}"
    exit 1
else
    echo -e "${GREEN}✅ Smoke tests passed${NC}"
    exit 0
fi
```

### 4.5 Database Migration Script (scripts/database-migrate.sh)

```bash
#!/bin/bash
# =============================================================================
# Database Migration Script for Smart Distribution ERP
# Usage: ./database-migrate.sh --database <name> [--host <host>] [--port <port>]
# =============================================================================

set -e

# Configuration
DB_HOST="${DB_HOST:-localhost}"
DB_PORT="${DB_PORT:-5432}"
DB_USER="${DB_USER:-odoo}"
DB_PASSWORD="${DB_PASSWORD:-}"
DB_NAME=""
ODOO_BIN="${ODOO_BIN:-/usr/bin/odoo}"
ODOO_CONF="${ODOO_CONF:-/etc/odoo/odoo.conf}"
MODULES="all"
BACKUP_BEFORE=true
FORCE=false

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --database)
            DB_NAME="$2"
            shift 2
            ;;
        --host)
            DB_HOST="$2"
            shift 2
            ;;
        --port)
            DB_PORT="$2"
            shift 2
            ;;
        --user)
            DB_USER="$2"
            shift 2
            ;;
        --password)
            DB_PASSWORD="$2"
            shift 2
            ;;
        --modules)
            MODULES="$2"
            shift 2
            ;;
        --no-backup)
            BACKUP_BEFORE=false
            shift
            ;;
        --force)
            FORCE=true
            shift
            ;;
        --help)
            echo "Usage: $0 --database <name> [options]"
            echo "Options:"
            echo "  --database <name>    Database name (required)"
            echo "  --host <host>        Database host (default: localhost)"
            echo "  --port <port>        Database port (default: 5432)"
            echo "  --user <user>        Database user (default: odoo)"
            echo "  --password <pass>    Database password"
            echo "  --modules <list>     Comma-separated module list (default: all)"
            echo "  --no-backup          Skip backup before migration"
            echo "  --force              Skip confirmation prompt"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate required parameters
if [[ -z "$DB_NAME" ]]; then
    echo -e "${RED}Error: Database name is required${NC}"
    exit 1
fi

# Export password for PostgreSQL
export PGPASSWORD="$DB_PASSWORD"

echo "=========================================="
echo "Database Migration"
echo "=========================================="
echo "Database: $DB_NAME"
echo "Host: $DB_HOST:$DB_PORT"
echo "User: $DB_USER"
echo "Modules: $MODULES"
echo "Backup: $BACKUP_BEFORE"
echo "=========================================="
echo ""

# Check database connectivity
echo "Checking database connectivity..."
if ! psql -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" -d "$DB_NAME" -c "SELECT 1;" > /dev/null 2>&1; then
    echo -e "${RED}Error: Cannot connect to database${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Database connection successful${NC}"
echo ""

# Create backup if enabled
if [[ "$BACKUP_BEFORE" == true ]]; then
    BACKUP_FILE="/tmp/backup-${DB_NAME}-$(date +%Y%m%d-%H%M%S).sql.gz"
    echo "Creating database backup..."
    pg_dump -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" -d "$DB_NAME" | gzip > "$BACKUP_FILE"
    echo -e "${GREEN}✓ Backup created: $BACKUP_FILE${NC}"
    echo ""
fi

# Confirmation prompt
if [[ "$FORCE" != true ]]; then
    echo -e "${YELLOW}WARNING: This will update the database schema${NC}"
    read -p "Continue with migration? (y/N): " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Migration cancelled"
        exit 0
    fi
fi

# Run migration
echo ""
echo "Starting database migration..."
echo "=========================================="

# Create temporary Odoo config
TMP_CONF=$(mktemp)
cat > "$TMP_CONF" << EOF
[options]
db_host = $DB_HOST
db_port = $DB_PORT
db_user = $DB_USER
db_password = $DB_PASSWORD
db_name = $DB_NAME
addons_path = /mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons
without_demo = all
EOF

# Run Odoo migration
START_TIME=$(date +%s)

if $ODOO_BIN -c "$TMP_CONF" -d "$DB_NAME" -u "$MODULES" --stop-after-init --no-http; then
    END_TIME=$(date +%s)
    DURATION=$((END_TIME - START_TIME))
    
    echo ""
    echo "=========================================="
    echo -e "${GREEN}✓ Migration completed successfully${NC}"
    echo "Duration: ${DURATION}s"
    echo "=========================================="
    
    # Cleanup
    rm -f "$TMP_CONF"
    
    exit 0
else
    echo ""
    echo "=========================================="
    echo -e "${RED}✗ Migration failed${NC}"
    echo "=========================================="
    
    # Cleanup
    rm -f "$TMP_CONF"
    
    exit 1
fi
```

---

## 5. Pipeline Optimization

### 5.1 Caching Strategies

#### 5.1.1 pip Dependencies Cache

```yaml
# Optimized pip caching
- name: Cache pip dependencies
  uses: actions/cache@v4
  with:
    path: ~/.cache/pip
    key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements*.txt') }}
    restore-keys: |
      ${{ runner.os }}-pip-
```

**Cache Strategy:**
- Cache key includes OS and hash of requirements files
- Separate cache for development vs production dependencies
- Cache invalidation on requirements file change
- Weekly cache refresh to prevent stale dependencies

#### 5.1.2 npm Dependencies Cache

```yaml
# Optimized npm caching
- name: Cache npm dependencies
  uses: actions/cache@v4
  with:
    path: |
      ~/.npm
      **/node_modules
    key: ${{ runner.os }}-node-${{ hashFiles('**/package-lock.json') }}
    restore-keys: |
      ${{ runner.os }}-node-
```

#### 5.1.3 Docker Layer Caching

```yaml
# BuildKit cache for Docker layers
- name: Build with cache
  uses: docker/build-push-action@v5
  with:
    context: .
    push: false
    cache-from: |
      type=gha,scope=${{ github.ref_name }}
      type=gha,scope=main
    cache-to: type=gha,mode=max,scope=${{ github.ref_name }}
```

**Optimization Techniques:**

| Technique | Benefit | Implementation |
|-----------|---------|----------------|
| Multi-stage builds | Smaller final images | Separate build and runtime stages |
| Layer ordering | Better cache hits | Place least-changing layers first |
| .dockerignore | Faster builds | Exclude unnecessary files |
| BuildKit | Parallel builds | Enable BuildKit features |

#### 5.1.4 Odoo Addons Cache

```yaml
# Cache Odoo and custom addons
- name: Cache Odoo Installation
  uses: actions/cache@v4
  with:
    path: |
      /tmp/odoo
      ~/.local/share/Odoo
    key: odoo-${{ env.ODOO_VERSION }}-${{ hashFiles('**/requirements.txt') }}
    restore-keys: |
      odoo-${{ env.ODOO_VERSION }}-
```

### 5.2 Parallel Execution Configuration

```yaml
# Parallel job execution strategy
jobs:
  # Matrix strategy for multiple Python versions
  test-matrix:
    runs-on: ubuntu-24.04
    strategy:
      fail-fast: false
      matrix:
        python-version: ['3.11', '3.12']
        odoo-version: ['19.0']
        test-group: [1, 2, 3, 4]
    
    steps:
      - name: Run test group ${{ matrix.test-group }}
        run: |
          pytest --splits 4 --group ${{ matrix.test-group }} custom_addons/
```

**Parallel Execution Benefits:**

| Scenario | Sequential Time | Parallel Time | Improvement |
|----------|-----------------|---------------|-------------|
| Unit Tests | 20 min | 6 min | 70% faster |
| Integration Tests | 15 min | 5 min | 67% faster |
| Security Scans | 10 min | 4 min | 60% faster |
| Docker Builds | 12 min | 8 min | 33% faster |

### 5.3 Incremental Build Strategies

```yaml
# Skip unchanged modules
- name: Check for changes
  id: changes
  uses: dorny/paths-filter@v2
  with:
    filters: |
      addons:
        - 'addons/**'
        - 'custom_addons/**'
      docs:
        - 'docs/**'
        - '**/*.md'
      ci:
        - '.github/workflows/**'

# Conditional job execution
- name: Run Odoo tests
  if: steps.changes.outputs.addons == 'true'
  run: |
    # Only test changed modules
    CHANGED_MODULES=$(git diff --name-only HEAD~1 | grep -E '^custom_addons/[^/]+/' | cut -d'/' -f2 | sort -u | tr '\n' ',')
    pytest custom_addons/${CHANGED_MODULES}/tests/
```

### 5.4 Self-Hosted Runner Setup

For organizations with high build volumes or specific infrastructure requirements:

```yaml
# Self-hosted runner configuration
jobs:
  build:
    runs-on: self-hosted  # Use self-hosted runners
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Build on dedicated hardware
        run: |
          # Faster builds with dedicated resources
          docker build --parallel=8 .
```

**Self-Hosted Runner Requirements:**

| Specification | Minimum | Recommended |
|--------------|---------|-------------|
| CPU | 4 cores | 8+ cores |
| RAM | 16 GB | 32 GB |
| Storage | 100 GB SSD | 500 GB NVMe |
| Network | 100 Mbps | 1 Gbps |
| OS | Ubuntu 22.04 LTS | Ubuntu 24.04 LTS |

---

## 6. Notification and Alerting

### 6.1 Slack Integration

```yaml
# Slack notification on workflow completion
- name: Notify Slack - Success
  if: success()
  uses: slackapi/slack-github-action@v1
  with:
    payload: |
      {
        "channel": "#erp-deployments",
        "username": "Smart Distribution CI/CD",
        "icon_emoji": ":rocket:",
        "attachments": [
          {
            "color": "good",
            "title": "✅ Deployment Successful",
            "fields": [
              {
                "title": "Project",
                "value": "Smart Distribution ERP",
                "short": true
              },
              {
                "title": "Version",
                "value": "${{ github.ref_name }}",
                "short": true
              },
              {
                "title": "Environment",
                "value": "${{ inputs.environment }}",
                "short": true
              },
              {
                "title": "Commit",
                "value": "<${{ github.server_url }}/${{ github.repository }}/commit/${{ github.sha }}|${{ github.sha }}>",
                "short": true
              },
              {
                "title": "Triggered by",
                "value": "${{ github.actor }}",
                "short": true
              },
              {
                "title": "Duration",
                "value": "${{ steps.deploy.outputs.duration }}",
                "short": true
              }
            ]
          }
        ]
      }
  env:
    SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

**Slack Notification Triggers:**

| Event | Channel | Priority |
|-------|---------|----------|
| Production deployment | #erp-deployments | High |
| Staging deployment | #erp-dev | Medium |
| Build failure | #erp-alerts | High |
| Security vulnerability | #security-alerts | Critical |
| Pipeline recovery | #erp-deployments | Medium |

### 6.2 Microsoft Teams Integration (Alternative)

```yaml
# Teams webhook notification
- name: Notify Teams
  if: always()
  uses: skitionek/notify-microsoft-teams@v1
  with:
    webhook_url: ${{ secrets.TEAMS_WEBHOOK_URL }}
    title: Smart Distribution ERP Deployment
    message: |
      **Status:** ${{ job.status }}
      **Environment:** ${{ inputs.environment }}
      **Version:** ${{ github.ref_name }}
      **Commit:** ${{ github.sha }}
    color: ${{ job.status == 'success' && '00FF00' || 'FF0000' }}
```

### 6.3 Email Notifications

```yaml
# Email notification for critical failures
- name: Send Email Notification
  if: failure() && github.ref == 'refs/heads/main'
  uses: dawidd6/action-send-mail@v3
  with:
    server_address: smtp.gmail.com
    server_port: 587
    username: ${{ secrets.EMAIL_USERNAME }}
    password: ${{ secrets.EMAIL_PASSWORD }}
    subject: "[ALERT] Smart Distribution ERP - Deployment Failed"
    to: tech-team@smartdistributionbd.com,ops-team@smartdistributionbd.com
    from: ci-cd@smartdistributionbd.com
    html_body: |
      <h2>🚨 Deployment Failure Alert</h2>
      <p><strong>Project:</strong> Smart Distribution UniERP Ver 19.00</p>
      <p><strong>Branch:</strong> ${{ github.ref_name }}</p>
      <p><strong>Commit:</strong> ${{ github.sha }}</p>
      <p><strong>Failed Job:</strong> ${{ github.job }}</p>
      <p><strong>Triggered by:</strong> ${{ github.actor }}</p>
      <p><strong>Time:</strong> ${{ github.event.head_commit.timestamp }}</p>
      <p><a href="${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}">View Workflow Run</a></p>
```

### 6.4 Deployment Status Dashboard

Create a simple dashboard using GitHub Pages:

```yaml
# Update deployment status page
- name: Update Status Page
  if: always()
  run: |
    # Create status JSON
    cat > status.json << EOF
    {
      "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
      "environment": "${{ inputs.environment }}",
      "status": "${{ job.status }}",
      "version": "${{ github.ref_name }}",
      "commit": "${{ github.sha }}",
      "run_id": "${{ github.run_id }}"
    }
    EOF
    
    # Upload to status page repository
    git clone https://x-access-token:${{ secrets.STATUS_PAGE_TOKEN }}@github.com/smartdistribution/status-page.git
    cp status.json status-page/deployments/${{ inputs.environment }}.json
    cd status-page
    git add .
    git commit -m "Update deployment status: ${{ job.status }}"
    git push
```

---

## 7. Pipeline Failure Handling

### 7.1 Automatic Rollback Procedures

```yaml
# Rollback job on deployment failure
rollback:
  name: ↩️ Rollback on Failure
  runs-on: ubuntu-24.04
  needs: deploy-production
  if: failure() && github.ref == 'refs/heads/main'
  
  steps:
    - name: Configure Kubernetes
      run: |
        mkdir -p ~/.kube
        echo "${{ secrets.KUBE_CONFIG_PRODUCTION }}" | base64 -d > ~/.kube/config
    
    - name: Identify Previous Revision
      id: previous
      run: |
        # Get previous stable revision
        PREVIOUS_REVISION=$(helm history ${{ env.HELM_RELEASE }} \
          -n production \
          --max 5 \
          | grep "deployed" \
          | tail -2 \
          | head -1 \
          | awk '{print $1}')
        
        echo "previous_revision=$PREVIOUS_REVISION" >> $GITHUB_OUTPUT
    
    - name: Rollback Deployment
      run: |
        echo "Rolling back to revision ${{ steps.previous.outputs.previous_revision }}"
        
        helm rollback ${{ env.HELM_RELEASE }} \
          ${{ steps.previous.outputs.previous_revision }} \
          -n production \
          --wait \
          --timeout=10m
    
    - name: Verify Rollback
      run: |
        kubectl rollout status deployment/${{ env.HELM_RELEASE }} \
          -n production \
          --timeout=5m
        
        # Health check
        ./scripts/health-check.sh --url https://erp.smartdistributionbd.com
    
    - name: Notify Rollback
      uses: slackapi/slack-github-action@v1
      with:
        payload: |
          {
            "text": "↩️ Automatic rollback executed",
            "blocks": [
              {
                "type": "header",
                "text": {
                  "type": "plain_text",
                  "text": "↩️ Production Rollback Executed"
                }
              },
              {
                "type": "section",
                "text": {
                  "type": "mrkdwn",
                  "text": "A deployment failure triggered an automatic rollback to the previous stable version."
                }
              },
              {
                "type": "section",
                "fields": [
                  {
                    "type": "mrkdwn",
                    "text": "*Rolled back to:*\nRevision ${{ steps.previous.outputs.previous_revision }}"
                  },
                  {
                    "type": "mrkdwn",
                    "text": "*Failed version:*\n${{ github.sha }}"
                  }
                ]
              }
            ]
          }
      env:
        SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

### 7.2 Error Notification Templates

#### Critical Failure Template

```yaml
# Critical failure notification
- name: Critical Failure Alert
  if: failure() && contains(github.ref, 'main')
  run: |
    curl -X POST ${{ secrets.PAGERDUTY_INTEGRATION_KEY }} \
      -H "Content-Type: application/json" \
      -d '{
        "routing_key": "${{ secrets.PAGERDUTY_ROUTING_KEY }}",
        "event_action": "trigger",
        "dedup_key": "erp-deploy-failure-${{ github.run_id }}",
        "payload": {
          "summary": "ERP Production Deployment Failure",
          "severity": "critical",
          "source": "GitHub Actions",
          "custom_details": {
            "repository": "${{ github.repository }}",
            "workflow": "${{ github.workflow }}",
            "run_id": "${{ github.run_id }}",
            "commit": "${{ github.sha }}",
            "actor": "${{ github.actor }}"
          }
        }
      }'
```

### 7.3 Debugging Guides

#### Failed Build Debugging

```yaml
# Debug step for failed builds
- name: Debug Build Failure
  if: failure()
  run: |
    echo "=========================================="
    echo "DEBUG INFORMATION"
    echo "=========================================="
    
    # System information
    echo "--- System Info ---"
    uname -a
    df -h
    free -h
    
    # Python environment
    echo "--- Python Environment ---"
    python --version
    pip list
    
    # Docker info
    echo "--- Docker Info ---"
    docker info
    docker images
    
    # Logs
    echo "--- Recent Logs ---"
    cat /tmp/odoo-test.log 2>/dev/null || echo "No Odoo logs found"
    
    # Test artifacts
    echo "--- Test Artifacts ---"
    ls -la reports/ 2>/dev/null || echo "No reports directory"
```

#### Database Debugging

```bash
# Debug database connectivity issues
#!/bin/bash
echo "=== Database Debug Script ==="

# Check PostgreSQL connection
echo "Testing PostgreSQL connection..."
psql -h $DB_HOST -p $DB_PORT -U $DB_USER -d $DB_NAME -c "SELECT version();"

# Check active connections
echo "Active connections:"
psql -h $DB_HOST -p $DB_PORT -U $DB_USER -d $DB_NAME -c "
  SELECT datname, pid, usename, state, query_start 
  FROM pg_stat_activity 
  WHERE datname = '$DB_NAME';
"

# Check for locks
echo "Current locks:"
psql -h $DB_HOST -p $DB_PORT -U $DB_USER -d $DB_NAME -c "
  SELECT blocked_locks.pid AS blocked_pid,
         blocked_activity.usename AS blocked_user,
         blocking_locks.pid AS blocking_pid,
         blocking_activity.usename AS blocking_user
  FROM pg_catalog.pg_locks blocked_locks
  JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
  JOIN pg_catalog.pg_locks blocking_locks ON blocking_locks.locktype = blocked_locks.locktype
  JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
  WHERE blocking_locks.pid != blocked_locks.pid;
"

# Database size
echo "Database size:"
psql -h $DB_HOST -p $DB_PORT -U $DB_USER -d $DB_NAME -c "
  SELECT pg_size_pretty(pg_database_size('$DB_NAME'));
"
```

### 7.4 Escalation Procedures

```yaml
# Escalation workflow
escalation:
  name: 🚨 Escalation
  runs-on: ubuntu-24.04
  needs: rollback
  if: failure()
  
  steps:
    - name: Escalate to On-Call Engineer
      run: |
        # Page on-call engineer via PagerDuty
        curl -X POST https://events.pagerduty.com/v2/enqueue \
          -H "Content-Type: application/json" \
          -d '{
            "routing_key": "${{ secrets.PAGERDUTY_SERVICE_KEY }}",
            "event_action": "trigger",
            "payload": {
              "summary": "ERP Production Issue - Rollback Failed",
              "severity": "critical",
              "source": "GitHub Actions CI/CD",
              "group": "smart-distribution-erp",
              "class": "deployment"
            }
          }'
    
    - name: Create Incident Ticket
      run: |
        # Create Jira ticket
        curl -X POST https://smartdistribution.atlassian.net/rest/api/2/issue \
          -u ${{ secrets.JIRA_EMAIL }}:${{ secrets.JIRA_API_TOKEN }} \
          -H "Content-Type: application/json" \
          -d '{
            "fields": {
              "project": {"key": "ERP"},
              "summary": "Production Deployment Failure - ${{ github.sha }}",
              "description": "Automatic deployment and rollback failed. Manual intervention required.",
              "issuetype": {"name": "Incident"},
              "priority": {"name": "Highest"},
              "labels": ["deployment", "production", "auto-generated"]
            }
          }'
```

**Escalation Matrix:**

| Time Since Failure | Action | Contact Method |
|-------------------|--------|----------------|
| 0-5 min | Automated rollback attempt | - |
| 5-10 min | Notify team lead | Slack DM |
| 10-15 min | Page on-call engineer | PagerDuty |
| 15-30 min | Escalate to engineering manager | Phone call |
| 30+ min | Executive notification | Email + SMS |

---

## 8. Appendices

### 8.1 Environment Variables Reference

| Variable | Description | Example |
|----------|-------------|---------|
| `PYTHON_VERSION` | Python version for builds | `3.11` |
| `NODE_VERSION` | Node.js version for builds | `18` |
| `ODOO_VERSION` | Odoo version | `19.0` |
| `REGISTRY` | Container registry URL | `registry.digitalocean.com` |
| `IMAGE_NAME` | Docker image name | `smart-distribution-erp` |
| `DB_HOST` | PostgreSQL host | `postgres-service` |
| `DB_PORT` | PostgreSQL port | `5432` |
| `DB_NAME` | Database name | `smart_distribution_prod` |
| `KUBE_NAMESPACE` | Kubernetes namespace | `production` |

### 8.2 Secret Requirements

| Secret Name | Description | Required For |
|-------------|-------------|--------------|
| `REGISTRY_TOKEN` | Container registry authentication | Docker push |
| `KUBE_CONFIG_STAGING` | Staging cluster kubeconfig (base64) | Staging deploy |
| `KUBE_CONFIG_PRODUCTION` | Production cluster kubeconfig (base64) | Production deploy |
| `STAGING_DB_PASSWORD` | Staging database password | Staging deploy |
| `PROD_DB_PASSWORD` | Production database password | Production deploy |
| `SLACK_WEBHOOK_URL` | Slack webhook for notifications | All workflows |
| `PAGERDUTY_SERVICE_KEY` | PagerDuty integration key | Escalation |
| `JIRA_API_TOKEN` | Jira API token | Incident creation |

### 8.3 Troubleshooting Guide

#### Common Issues and Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| `pip install` timeout | Network issue | Use `--timeout 300` or mirror index |
| Docker build OOM | Insufficient memory | Increase runner memory or use build stages |
| PostgreSQL connection refused | Service not ready | Add health check wait loop |
| Helm release stuck | Previous release failed | Run `helm rollback` manually |
| Cache not hit | Cache key mismatch | Verify file hashes in cache key |
| Test database locked | Previous test didn't cleanup | Use unique database names per run |

### 8.4 GitHub Actions Runner Specifications

**GitHub-Hosted Runners:**

| Runner Type | vCPUs | RAM | Disk | OS |
|-------------|-------|-----|------|-----|
| ubuntu-latest | 2 | 7 GB | 14 GB SSD | Ubuntu 22.04 |
| ubuntu-24.04 | 4 | 16 GB | 14 GB SSD | Ubuntu 24.04 |
| windows-latest | 2 | 7 GB | 14 GB SSD | Windows Server 2022 |
| macos-latest | 3 | 14 GB | 14 GB SSD | macOS 14 |

**Recommended for this project:** `ubuntu-24.04` for improved performance

### 8.5 Cost Optimization

| Strategy | Estimated Savings |
|----------|-------------------|
| Use caching | 40-60% |
| Skip tests for docs-only changes | 10-20% |
| Use self-hosted runners for high volume | 50-80% |
| Schedule cleanup jobs | 5-10% |
| Parallel job execution | 30-50% time |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Technical Team Lead | Initial document creation |

---

## Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Technical Lead | | | |
| DevOps Engineer | | | |
| Security Officer | | | |
| Project Manager | | | |

---

*Document ID: CICD-001*
*Classification: Internal*
*Project: Smart Distribution UniERP Ver 19.00 Implementation*
