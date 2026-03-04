# DEPLOY-001: Deployment Runbook

## Smart Distribution UniERP Ver 19.00 Implementation

**Document Information:**
| Attribute | Value |
|-----------|-------|
| **Document ID** | DEPLOY-001 |
| **Version** | 1.0 |
| **Status** | Draft |
| **Last Updated** | 2026-03-01 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy.
| **Author** | Technical Team Lead |
| **Reviewer** | Project Manager, DevOps Engineer |
| **Approver** | Project Director |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Pre-Deployment Checklist](#2-pre-deployment-checklist)
3. [Deployment to Development Environment](#3-deployment-to-development-environment)
4. [Deployment to Staging Environment](#4-deployment-to-staging-environment)
5. [Deployment to Production Environment](#5-deployment-to-production-environment)
6. [Rollback Procedures](#6-rollback-procedures)
7. [Post-Deployment Activities](#7-post-deployment-activities)
8. [Deployment Troubleshooting Guide](#8-deployment-troubleshooting-guide)
9. [Emergency Contacts and Escalation](#9-emergency-contacts-and-escalation)
10. [Deployment Templates](#10-deployment-templates)

---

## 1. Executive Summary

### 1.1 Runbook Purpose

This Deployment Runbook (DEPLOY-001) provides comprehensive, step-by-step procedures for deploying the Smart Distribution UniERP Ver 19.00 system across all environments (Development, Staging, and Production). It serves as the authoritative reference for all deployment activities and ensures consistent, repeatable, and safe deployment processes.

**Primary Objectives:**
- Ensure zero-downtime deployments through blue-green deployment strategy
- Maintain data integrity across all deployment stages
- Provide clear rollback procedures for emergency situations
- Establish standardized deployment processes across all environments
- Minimize deployment risks through comprehensive pre-flight checks

### 1.2 Deployment Philosophy

**Core Principles:**

| Principle | Description |
|-----------|-------------|
| **Zero-Downtime** | Blue-green deployment ensures continuous availability |
| **Immutable Infrastructure** | Docker containers ensure consistent deployments |
| **Infrastructure as Code** | All configurations version-controlled and automated |
| **Rollback-Ready** | Every deployment has a tested rollback plan |
| **Observable** | Comprehensive monitoring and logging throughout deployment |
| **Verified** | Automated and manual verification at each stage |

### 1.3 Deployment Scope

**Custom Modules Covered:**
1. **LC Management Module** - Letter of Credit lifecycle automation
2. **Landing Cost Calculator** - Bangladesh customs duty calculation
3. **Credit Control Workflow** - Advanced customer credit management
4. **Bangladesh VAT/AIT Compliance** - Tax compliance automation
5. **Mobile Sales Application** - Field sales force automation

**Core Odoo Modules:**
- Sales & CRM, Purchase, Inventory, Manufacturing (MRP)
- Accounting, HR & Payroll, Project Management, Quality Control

### 1.4 Emergency Contacts

**Primary Response Team:**

| Role | Name | Phone | Email | Escalation Time |
|------|------|-------|-------|-----------------|
| **Project Director** | TBD | +880-XXXX-XXXXXX | director@unisoftbd.com | Immediate |
| **Technical Lead** | TBD | +880-XXXX-XXXXXX | techlead@unisoftbd.com | 15 minutes |
| **DevOps Engineer** | TBD | +880-XXXX-XXXXXX | devops@unisoftbd.com | 5 minutes |
| **Backend Developer** | TBD | +880-XXXX-XXXXXX | backend@unisoftbd.com | 10 minutes |
| **Frontend Developer** | TBD | +880-XXXX-XXXXXX | frontend@unisoftbd.com | 10 minutes |
| **Database Admin** | TBD | +880-XXXX-XXXXXX | dba@unisoftbd.com | 5 minutes |

**Client Emergency Contacts:**

| Role | Name | Phone | Email |
|------|------|-------|-------|
| **IT Manager (Smart Distribution)** | TBD | +880-XXXX-XXXXXX | it.manager@smartdistributionbd.com |
| **Finance Manager** | TBD | +880-XXXX-XXXXXX | finance@smartdistributionbd.com |
| **Operations Manager** | TBD | +880-XXXX-XXXXXX | operations@smartdistributionbd.com |

**Vendor/Service Provider Contacts:**

| Service | Provider | Contact | Emergency Number |
|---------|----------|---------|------------------|
| **Cloud Hosting** | AWS/DigitalOcean | TBD | +1-XXX-XXX-XXXX |
| **Domain/DNS** | Cloudflare | TBD | +1-XXX-XXX-XXXX |
| **SSL Certificates** | Let's Encrypt | N/A | community support |
| **Monitoring** | Datadog/New Relic | TBD | +1-XXX-XXX-XXXX |

---

## 2. Pre-Deployment Checklist

### 2.1 Code Freeze Verification

**Checklist:**

- [ ] **Feature Freeze Date** confirmed and communicated (D-7 days)
- [ ] **Code Freeze Date** confirmed and communicated (D-3 days)
- [ ] All feature branches merged to `develop` branch
- [ ] No commits allowed to `develop` branch without approval
- [ ] Version tag created: `v1.x.x-rc1` (release candidate)
- [ ] Docker images tagged with version

**Verification Commands:**

```bash
# Check current branch status
git branch -a | grep -E "(develop|main|release)"

# Verify no unmerged feature branches
git branch --no-merged develop | grep feature

# Confirm version tag exists
git tag -l "v1.*-rc*"

# Check recent commits
git log --oneline -20
```

### 2.2 Test Completion Verification

**Required Test Results:**

| Test Type | Target Coverage | Status | Evidence |
|-----------|-----------------|--------|----------|
| **Unit Tests** | ≥ 90% | ☐ | `coverage_report.html` |
| **Integration Tests** | ≥ 80% | ☐ | `integration_test_report.xml` |
| **E2E Tests** | Critical paths | ☐ | `e2e_test_report.html` |
| **Security Scan** | 0 Critical/High | ☐ | `security_scan_report.pdf` |
| **Performance Tests** | Within SLA | ☐ | `perf_test_results.json` |
| **UAT** | All scenarios passed | ☐ | `uat_signoff.pdf` |

**Automated Test Execution:**

```bash
# Run all tests
./scripts/run_all_tests.sh

# Generate coverage report
pytest --cov=addons --cov-report=html --cov-report=xml

# Run security scan
bandit -r addons/ -f json -o security_report.json
safety check --json --output safety_report.json

# Verify test results
python scripts/verify_test_results.py --threshold 90
```

### 2.3 Stakeholder Approvals Checklist

**Required Approvals:**

| Stakeholder | Approval Required | Status | Date | Signature |
|-------------|-------------------|--------|------|-----------|
| **Project Manager** | Deployment Plan | ☐ | | |
| **Technical Lead** | Code Quality | ☐ | | |
| **QA Lead** | Test Completion | ☐ | | |
| **Client IT Manager** | UAT Completion | ☐ | | |
| **Client Finance Manager** | Financial Module Testing | ☐ | | |
| **Client Operations Manager** | Operations Module Testing | ☐ | | |
| **Security Officer** | Security Review | ☐ | | |
| **Project Director** | Final Go-Live | ☐ | | |

### 2.4 Backup Completion Verification

**Pre-Deployment Backup Requirements:**

- [ ] **Database Backup**: Full PostgreSQL dump completed
- [ ] **File Store Backup**: Odoo filestore backed up
- [ ] **Configuration Backup**: All config files backed up
- [ ] **Docker Images**: Current production images exported
- [ ] **Backup Verification**: Test restore performed
- [ ] **Backup Location**: Multiple locations verified (local + S3)

**Backup Commands:**

```bash
# Create database backup
docker exec -t odoo_postgres pg_dump -U odoo -h localhost smart_distribution_prod > \
  /backups/db_backup_$(date +%Y%m%d_%H%M%S).sql

# Backup filestore
tar -czf /backups/filestore_backup_$(date +%Y%m%d_%H%M%S).tar.gz \
  /var/lib/odoo/filestore/

# Export Docker images
docker save odoo-app:latest > /backups/odoo-app_$(date +%Y%m%d_%H%M%S).tar
docker save odoo-nginx:latest > /backups/odoo-nginx_$(date +%Y%m%d_%H%M%S).tar

# Verify backup integrity
gzip -t /backups/filestore_backup_*.tar.gz
pg_restore --list /backups/db_backup_*.sql > /dev/null && echo "Backup valid"

# Upload to S3
aws s3 sync /backups/ s3://smart-distribution-backups/pre-deployment/
```

### 2.5 Communication Plan Execution

**Communication Timeline:**

| Timing | Action | Audience | Channel | Owner |
|--------|--------|----------|---------|-------|
| **D-7** | Deployment announcement | All users | Email + Teams | PM |
| **D-3** | Maintenance window reminder | All users | Email + Teams | PM |
| **D-1** | Final reminder | All users | Email + SMS | PM |
| **D-Day** | System down notification | All users | Email + SMS | PM |
| **Post-Deploy** | System restored notification | All users | Email + Teams | PM |
| **+24hrs** | Deployment success confirmation | All users | Email | PM |

**Communication Templates:** See Section 5.2 for detailed templates

### 2.6 Maintenance Window Scheduling

**Production Deployment Window:**

- [ ] **Scheduled Date**: ___________
- [ ] **Start Time**: ___________ (Bangladesh Time, UTC+6)
- [ ] **Estimated Duration**: ___________
- [ ] **End Time**: ___________
- [ ] **Business Impact**: Minimal (weekend/holiday preferred)
- [ ] **User Notification Sent**: ☐
- [ ] **Support Team Available**: ☐

**Maintenance Window Checklist:**

```bash
# Verify no active user sessions (30 min before)
docker exec odoo_postgres psql -U odoo -d smart_distribution_prod -c \
  "SELECT COUNT(*) FROM ir_sessions WHERE state='active';"

# Check scheduled jobs
docker exec odoo_postgres psql -U odoo -d smart_distribution_prod -c \
  "SELECT name, nextcall FROM ir_cron WHERE active=true ORDER BY nextcall LIMIT 10;"

# Disable non-essential cron jobs
UPDATE ir_cron SET active=false WHERE name NOT IN ('Backup Scheduler', 'Monitoring');
```

### 2.7 Rollback Plan Review

**Rollback Verification:**

- [ ] Previous version Docker images available in registry
- [ ] Database backup from pre-deployment verified restorable
- [ ] Rollback procedures tested in staging environment
- [ ] Rollback time estimated: ___________ minutes
- [ ] Rollback decision criteria documented
- [ ] Rollback communication plan ready

**Rollback Decision Criteria:**

| Issue | Severity | Action | Decision Maker |
|-------|----------|--------|----------------|
| Complete system unavailability | Critical | Immediate rollback | Tech Lead |
| Database corruption | Critical | Immediate rollback | DBA |
| Security breach | Critical | Immediate rollback | Security Officer |
| >50% users cannot login | High | 30-min fix window, then rollback | Tech Lead |
| Critical business flow broken | High | 1-hour fix window, then rollback | Project Manager |
| Performance degradation >200% | Medium | 2-hour fix window | Tech Lead |
| Minor UI issues | Low | Fix in next patch | Frontend Dev |

---

## 3. Deployment to Development Environment

### 3.1 Pre-Deployment Steps

**Prerequisites:**

```bash
# Verify Docker is running
docker info

# Check available disk space (minimum 10GB required)
df -h | grep -E "(Filesystem|/dev/)"

# Verify network connectivity
ping -c 3 github.com
ping -c 3 registry.hub.docker.com

# Check current environment
echo "Current Environment: $ENVIRONMENT"
echo "Current Branch: $(git branch --show-current)"
```

### 3.2 Git Pull and Branch Management

**Step-by-Step Procedure:**

```bash
# 1. Navigate to project directory
cd /opt/smart-distribution-erp

# 2. Stash any local changes (if applicable)
git stash push -m "auto-stash-$(date +%Y%m%d)"

# 3. Fetch all remote branches
git fetch --all --prune

# 4. Checkout develop branch
git checkout develop

# 5. Pull latest changes
git pull origin develop

# 6. Verify current commit
git log --oneline -5

# 7. Tag the deployment (optional for dev)
git tag -a dev-deploy-$(date +%Y%m%d-%H%M) -m "Development deployment $(date)"

# 8. Push tag to remote (optional)
git push origin dev-deploy-$(date +%Y%m%d-%H%M)
```

### 3.3 Docker Image Build Commands

**Development Environment Build:**

```bash
# 1. Stop current containers
docker-compose -f docker-compose.dev.yml down

# 2. Remove old images (optional - for clean build)
docker images | grep smart-distribution | awk '{print $3}' | xargs docker rmi -f

# 3. Build new images
docker-compose -f docker-compose.dev.yml build --no-cache

# Alternative: Build specific services
docker-compose -f docker-compose.dev.yml build odoo
docker-compose -f docker-compose.dev.yml build nginx

# 4. Verify image creation
docker images | grep smart-distribution
```

**Docker Compose Development Configuration:**

```yaml
# docker-compose.dev.yml
version: '3.8'

services:
  odoo:
    build:
      context: ./docker/odoo
      dockerfile: Dockerfile.dev
    container_name: odoo_dev
    ports:
      - "8069:8069"
    environment:
      - HOST=db
      - PORT=5432
      - USER=odoo
      - PASSWORD=${DB_PASSWORD}
      - DB_NAME=smart_distribution_dev
    volumes:
      - ./addons:/mnt/extra-addons:ro
      - ./config/odoo.dev.conf:/etc/odoo/odoo.conf:ro
      - odoo_dev_data:/var/lib/odoo
    depends_on:
      - db
    networks:
      - odoo_dev_network
    command: ["odoo", "--update=all", "--workers=0"]

  db:
    image: postgres:15
    container_name: odoo_postgres_dev
    environment:
      - POSTGRES_DB=smart_distribution_dev
      - POSTGRES_PASSWORD=${DB_PASSWORD}
      - POSTGRES_USER=odoo
    volumes:
      - postgres_dev_data:/var/lib/postgresql/data
    networks:
      - odoo_dev_network

  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: odoo_pgadmin_dev
    environment:
      - PGADMIN_DEFAULT_EMAIL=admin@smartdistributionbd.com
      - PGADMIN_DEFAULT_PASSWORD=${PGADMIN_PASSWORD}
    ports:
      - "5050:80"
    networks:
      - odoo_dev_network

volumes:
  odoo_dev_data:
  postgres_dev_data:

networks:
  odoo_dev_network:
    driver: bridge
```

### 3.4 Database Migration Steps

**Development Migration Procedure:**

```bash
# 1. Start database container only
docker-compose -f docker-compose.dev.yml up -d db

# 2. Wait for database to be ready
docker-compose -f docker-compose.dev.yml exec db pg_isready -U odoo

# 3. Start Odoo with update flag
docker-compose -f docker-compose.dev.yml up -d odoo

# 4. Monitor migration logs
docker-compose -f docker-compose.dev.yml logs -f odoo | grep -E "(ERROR|WARNING|migration|module)"

# 5. Check migration status
docker-compose -f docker-compose.dev.yml exec odoo cat /var/lib/odoo/logs/odoo.log | grep -i "module loaded"

# 6. Verify custom module installations
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state, latest_version FROM ir_module_module WHERE name LIKE 'sd_%' ORDER BY name;"
```

**Module-Specific Migration Verification:**

```bash
# Verify LC Management Module
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE name='sd_lc_management';"

# Verify Landing Cost Module
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE name='sd_landing_cost';"

# Verify OCA Credit Control Modules
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE name='account_credit_control';"
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE name='partner_credit_limit';"

# Verify OCA Approval Workflow Module
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE name='base_tier_validation';"

# Verify Bangladesh VAT Module
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE name='sd_bd_vat';"

# Verify Mobile Sales Module
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE name='sd_mobile_sales';"
```

### 3.5 Verification Checklist

**Post-Deployment Verification:**

- [ ] All containers running: `docker-compose ps`
- [ ] Odoo web interface accessible at http://localhost:8069
- [ ] Database connection successful
- [ ] All custom modules installed and up-to-date
- [ ] No ERROR entries in Odoo logs
- [ ] Admin login successful
- [ ] Basic CRUD operations working
- [ ] Custom module menus visible

**Automated Verification Script:**

```bash
#!/bin/bash
# verify_deployment.sh - Development Environment

ENVIRONMENT="development"
BASE_URL="http://localhost:8069"
EXIT_CODE=0

echo "=== Smart Distribution ERP Deployment Verification ==="
echo "Environment: $ENVIRONMENT"
echo "Timestamp: $(date)"
echo ""

# 1. Check container status
echo "[1/8] Checking container status..."
if docker-compose -f docker-compose.dev.yml ps | grep -q "Up"; then
    echo "✓ Containers are running"
else
    echo "✗ Containers not running"
    EXIT_CODE=1
fi

# 2. Check HTTP response
echo "[2/8] Checking web interface..."
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" $BASE_URL/web/login)
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Web interface responding (HTTP 200)"
else
    echo "✗ Web interface not responding (HTTP $HTTP_CODE)"
    EXIT_CODE=1
fi

# 3. Check database connection
echo "[3/8] Checking database connection..."
if docker-compose -f docker-compose.dev.yml exec -T db pg_isready -U odoo > /dev/null 2>&1; then
    echo "✓ Database is ready"
else
    echo "✗ Database not ready"
    EXIT_CODE=1
fi

# 4. Check module status
echo "[4/8] Checking custom modules..."
MODULES=("sd_lc_management" "sd_landing_cost" "sd_bd_vat" "sd_mobile_sales" "account_credit_control" "partner_credit_limit" "base_tier_validation")
for module in "${MODULES[@]}"; do
    STATE=$(docker-compose -f docker-compose.dev.yml exec -T db psql -U odoo -d smart_distribution_dev -t -c \
        "SELECT state FROM ir_module_module WHERE name='$module';" 2>/dev/null | xargs)
    if [ "$STATE" = "installed" ]; then
        echo "  ✓ $module: installed"
    else
        echo "  ✗ $module: $STATE"
        EXIT_CODE=1
    fi
done

# 5. Check for errors in logs
echo "[5/8] Checking for errors in logs..."
ERROR_COUNT=$(docker-compose -f docker-compose.dev.yml logs odoo 2>&1 | grep -c "ERROR" || true)
if [ "$ERROR_COUNT" -eq 0 ]; then
    echo "✓ No errors found in logs"
else
    echo "⚠ Found $ERROR_COUNT error(s) in logs"
fi

# 6. Check disk space
echo "[6/8] Checking disk space..."
DISK_USAGE=$(df -h / | awk 'NR==2 {print $5}' | sed 's/%//')
if [ "$DISK_USAGE" -lt 80 ]; then
    echo "✓ Disk usage: ${DISK_USAGE}%"
else
    echo "⚠ High disk usage: ${DISK_USAGE}%"
fi

# 7. Check memory usage
echo "[7/8] Checking memory usage..."
MEMORY_USAGE=$(free | grep Mem | awk '{printf "%.0f", $3/$2 * 100.0}')
if [ "$MEMORY_USAGE" -lt 90 ]; then
    echo "✓ Memory usage: ${MEMORY_USAGE}%"
else
    echo "⚠ High memory usage: ${MEMORY_USAGE}%"
fi

# 8. Test login API
echo "[8/8] Testing login functionality..."
LOGIN_RESPONSE=$(curl -s -X POST "$BASE_URL/web/session/authenticate" \
    -H "Content-Type: application/json" \
    -d '{
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "db": "smart_distribution_dev",
            "login": "admin",
            "password": "admin"
        },
        "id": 1
    }')
if echo "$LOGIN_RESPONSE" | grep -q "session_id"; then
    echo "✓ Login API responding"
else
    echo "✗ Login API failed"
    EXIT_CODE=1
fi

echo ""
echo "=== Verification Complete ==="
if [ $EXIT_CODE -eq 0 ]; then
    echo "✓ All checks passed"
else
    echo "✗ Some checks failed"
fi

exit $EXIT_CODE
```

### 3.6 Troubleshooting Common Issues

**Issue 1: Port Already in Use**

```bash
# Error: bind: address already in use

# Find process using port 8069
sudo netstat -tulpn | grep 8069

# Kill the process
sudo kill -9 <PID>

# Or use different port in docker-compose
# Edit docker-compose.dev.yml and change ports to "8070:8069"
```

**Issue 2: Database Connection Failed**

```bash
# Check if PostgreSQL is running
docker-compose -f docker-compose.dev.yml ps db

# Check PostgreSQL logs
docker-compose -f docker-compose.dev.yml logs db

# Reset database (WARNING: Destroys all data)
docker-compose -f docker-compose.dev.yml down -v
docker-compose -f docker-compose.dev.yml up -d db

# Wait for DB, then initialize Odoo
docker-compose -f docker-compose.dev.yml up -d odoo
```

**Issue 3: Module Installation Errors**

```bash
# Check specific module error
docker-compose -f docker-compose.dev.yml logs odoo | grep -A 10 "ERROR.*sd_"

# Update specific module
docker-compose -f docker-compose.dev.yml exec odoo odoo -u sd_lc_management -d smart_distribution_dev --stop-after-init

# Check module dependencies
docker-compose -f docker-compose.dev.yml exec db psql -U odoo -d smart_distribution_dev -c \
  "SELECT name, state FROM ir_module_module WHERE state != 'installed';"
```

**Issue 4: Permission Denied Errors**

```bash
# Fix file permissions
sudo chown -R $USER:$USER ./addons
sudo chmod -R 755 ./addons

# Fix Docker volume permissions
docker-compose -f docker-compose.dev.yml exec odoo chown -R odoo:odoo /var/lib/odoo
```

---

## 4. Deployment to Staging Environment

### 4.1 Staging Branch Merge Procedures

**Pre-Merge Checklist:**

- [ ] All tests passing on `develop` branch
- [ ] Code review completed for all changes
- [ ] No merge conflicts with `staging` branch
- [ ] Version number updated in `__manifest__.py` files
- [ ] CHANGELOG.md updated

**Merge Procedure:**

```bash
# 1. Checkout staging branch
git checkout staging

# 2. Pull latest staging changes
git pull origin staging

# 3. Merge develop into staging
git merge develop --no-ff -m "Merge develop into staging for release $(date +%Y-%m-%d)"

# 4. Resolve any conflicts (if applicable)
# git mergetool

# 5. Tag the staging release
VERSION=$(cat VERSION)
git tag -a "v${VERSION}-staging" -m "Staging release v${VERSION}"

# 6. Push to remote
git push origin staging
git push origin "v${VERSION}-staging"

# 7. Verify merge
git log --oneline --graph -10
```

### 4.2 CI/CD Pipeline Execution Steps

**GitHub Actions Workflow:**

```yaml
# .github/workflows/deploy-staging.yml
name: Deploy to Staging

on:
  push:
    branches:
      - staging

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: smart-distribution-erp

jobs:
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Build and push Docker images
        uses: docker/build-push-action@v5
        with:
          context: .
          file: ./docker/Dockerfile.staging
          push: true
          tags: |
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:staging
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}
          cache-from: type=gha
          cache-to: type=gha,mode=max

      - name: Run security scan
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:staging
          format: 'sarif'
          output: 'trivy-results.sarif'

      - name: Upload scan results
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: 'trivy-results.sarif'

  deploy:
    needs: build-and-test
    runs-on: ubuntu-latest
    environment: staging
    steps:
      - name: Deploy to staging server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.STAGING_HOST }}
          username: ${{ secrets.STAGING_USER }}
          key: ${{ secrets.STAGING_SSH_KEY }}
          script: |
            cd /opt/smart-distribution-erp
            ./scripts/deploy-staging.sh ${{ github.sha }}
```

**Staging Deployment Script:**

```bash
#!/bin/bash
# deploy-staging.sh

VERSION=$1
REGISTRY="ghcr.io"
IMAGE_NAME="smart-distribution-erp"

echo "=== Starting Staging Deployment ==="
echo "Version: $VERSION"
echo "Timestamp: $(date)"

# 1. Pull latest code
cd /opt/smart-distribution-erp
git fetch origin staging
git checkout staging
git pull origin staging

# 2. Update image tags in docker-compose
sed -i "s|image:.*odoo:.*|image: ${REGISTRY}/${IMAGE_NAME}:${VERSION}|g" docker-compose.staging.yml

# 3. Database backup before deployment
echo "Creating pre-deployment backup..."
./scripts/backup-database.sh staging

# 4. Pull new images
docker-compose -f docker-compose.staging.yml pull

# 5. Start deployment
echo "Starting deployment..."
docker-compose -f docker-compose.staging.yml up -d

# 6. Run database migrations
echo "Running database migrations..."
docker-compose -f docker-compose.staging.yml exec -T odoo odoo -u all -d smart_distribution_staging --stop-after-init

# 7. Health check
echo "Running health checks..."
sleep 30
./scripts/health-check.sh staging

# 8. Run smoke tests
echo "Running smoke tests..."
./scripts/smoke-tests.sh staging

echo "=== Staging Deployment Complete ==="
```

### 4.3 Database Migration Procedures

**Staging Migration Steps:**

```bash
# 1. Pre-migration backup
docker exec -t odoo_postgres_staging pg_dump -U odoo -h localhost smart_distribution_staging | gzip > \
  /backups/staging_pre_migration_$(date +%Y%m%d_%H%M%S).sql.gz

# 2. Stop Odoo (keep DB running)
docker-compose -f docker-compose.staging.yml stop odoo

# 3. Start Odoo with update flag
docker-compose -f docker-compose.staging.yml run --rm odoo odoo -u all -d smart_distribution_staging --stop-after-init

# 4. Monitor migration progress
docker-compose -f docker-compose.staging.yml logs -f odoo | grep -E "(Loading|Updating|module|ERROR)"

# 5. Verify migration completion
docker-compose -f docker-compose.staging.yml exec db psql -U odoo -d smart_distribution_staging -c \
  "SELECT name, state, latest_version FROM ir_module_module WHERE state != 'installed';"

# 6. Start Odoo normally
docker-compose -f docker-compose.staging.yml up -d odoo
```

**Module Update Verification:**

```bash
# Check for modules requiring update
UPDATE_NEEDED=$(docker-compose -f docker-compose.staging.yml exec -T db psql -U odoo -d smart_distribution_staging -t -c \
  "SELECT COUNT(*) FROM ir_module_module WHERE state IN ('to upgrade', 'to install', 'to remove');" | xargs)

echo "Modules requiring update: $UPDATE_NEEDED"

# Update all modules if needed
if [ "$UPDATE_NEEDED" -gt 0 ]; then
    docker-compose -f docker-compose.staging.yml exec -T odoo odoo -u all -d smart_distribution_staging --stop-after-init
fi
```

### 4.4 Test Data Refresh Process

**Refresh Test Data:**

```bash
# 1. Create test data snapshot (if not exists)
if [ ! -f /backups/test_data_snapshot.sql ]; then
    echo "Creating test data snapshot..."
    docker exec -t odoo_postgres_staging pg_dump -U odoo -h localhost smart_distribution_staging > \
      /backups/test_data_snapshot.sql
fi

# 2. Restore test data (optional - for clean testing)
echo "Restoring test data..."
docker-compose -f docker-compose.staging.yml stop odoo
docker exec -i odoo_postgres_staging psql -U odoo -d smart_distribution_staging < /backups/test_data_snapshot.sql
docker-compose -f docker-compose.staging.yml start odoo

# 3. Generate fresh test data using Odoo's demo data
# Enable demo data loading (use with caution - creates sample records)
# docker-compose -f docker-compose.staging.yml exec -T odoo odoo -i base -d smart_distribution_staging --load-demo-data --stop-after-init
```

### 4.5 Smoke Test Execution

**Smoke Test Script:**

```bash
#!/bin/bash
# smoke-tests.sh

ENVIRONMENT=$1
BASE_URL="https://staging.erp.smartdistributionbd.com"
FAILED=0

echo "=== Running Smoke Tests for $ENVIRONMENT ==="

# Test 1: Homepage accessible
echo "[1/10] Testing homepage..."
if curl -sf "$BASE_URL/web/login" > /dev/null; then
    echo "✓ Homepage accessible"
else
    echo "✗ Homepage not accessible"
    FAILED=$((FAILED+1))
fi

# Test 2: API health check
echo "[2/10] Testing API health..."
HEALTH=$(curl -sf "$BASE_URL/health" || echo "{}")
if echo "$HEALTH" | grep -q "ok"; then
    echo "✓ API healthy"
else
    echo "✗ API health check failed"
    FAILED=$((FAILED+1))
fi

# Test 3: Login functionality
echo "[3/10] Testing login..."
LOGIN_RESULT=$(curl -sf -X POST "$BASE_URL/web/session/authenticate" \
    -H "Content-Type: application/json" \
    -d '{
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "db": "smart_distribution_staging",
            "login": "admin",
            "password": "'$STAGING_ADMIN_PASSWORD'"
        },
        "id": 1
    }')
if echo "$LOGIN_RESULT" | grep -q "session_id"; then
    echo "✓ Login working"
else
    echo "✗ Login failed"
    FAILED=$((FAILED+1))
fi

# Test 4: Module menu accessibility
echo "[4/10] Testing LC Management module..."
LC_MENU=$(curl -sf -X POST "$BASE_URL/web/dataset/call_kw/ir.ui.menu/load_menus" \
    -H "Content-Type: application/json" \
    -H "Cookie: session_id=$SESSION_ID" \
    -d '{
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "model": "ir.ui.menu",
            "method": "load_menus",
            "args": [100],
            "kwargs": {}
        },
        "id": 2
    }')
if echo "$LC_MENU" | grep -q "LC Management"; then
    echo "✓ LC Management module accessible"
else
    echo "✗ LC Management module not accessible"
    FAILED=$((FAILED+1))
fi

# Test 5: Database connectivity
echo "[5/10] Testing database connectivity..."
docker-compose -f docker-compose.staging.yml exec -T db pg_isready -U odoo > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✓ Database connected"
else
    echo "✗ Database connection failed"
    FAILED=$((FAILED+1))
fi

# Test 6: Landing Cost Calculator
echo "[6/10] Testing Landing Cost Calculator..."
LANDING_COST=$(curl -sf "$BASE_URL/web#action=sd_landing_cost.action_landing_cost_dashboard" \
    -H "Cookie: session_id=$SESSION_ID")
if echo "$LANDING_COST" | grep -q "Landing Cost"; then
    echo "✓ Landing Cost Calculator accessible"
else
    echo "✗ Landing Cost Calculator not accessible"
    FAILED=$((FAILED+1))
fi

# Test 7: OCA Credit Control module
echo "[7/10] Testing OCA Credit Control module..."
CREDIT_CHECK=$(curl -sf "$BASE_URL/web#action=account_credit_control.action_credit_control_run" \
    -H "Cookie: session_id=$SESSION_ID")
if echo "$CREDIT_CHECK" | grep -q "Credit Control"; then
    echo "✓ OCA Credit Control module accessible"
else
    echo "✗ OCA Credit Control module not accessible"
    FAILED=$((FAILED+1))
fi

# Test 8: Bangladesh VAT module
echo "[8/10] Testing Bangladesh VAT module..."
VAT_CHECK=$(curl -sf "$BASE_URL/web#action=sd_bd_vat.action_vat_dashboard" \
    -H "Cookie: session_id=$SESSION_ID")
if echo "$VAT_CHECK" | grep -q "VAT"; then
    echo "✓ Bangladesh VAT module accessible"
else
    echo "✗ Bangladesh VAT module not accessible"
    FAILED=$((FAILED+1))
fi

# Test 9: Mobile Sales API
echo "[9/10] Testing Mobile Sales API..."
MOBILE_API=$(curl -sf "$BASE_URL/api/sd_mobile_sales/v1/health")
if echo "$MOBILE_API" | grep -q "ok"; then
    echo "✓ Mobile Sales API accessible"
else
    echo "✗ Mobile Sales API not accessible"
    FAILED=$((FAILED+1))
fi

# Test 10: SSL Certificate
echo "[10/10] Testing SSL certificate..."
SSL_DAYS=$(echo | openssl s_client -servername staging.erp.smartdistributionbd.com \
    -connect staging.erp.smartdistributionbd.com:443 2>/dev/null | \
    openssl x509 -noout -dates | grep notAfter | cut -d= -f2)
echo "✓ SSL certificate valid until: $SSL_DAYS"

echo ""
echo "=== Smoke Tests Complete ==="
echo "Passed: $((10-FAILED))/10"

if [ $FAILED -gt 0 ]; then
    echo "FAILED: $FAILED test(s) failed"
    exit 1
else
    echo "SUCCESS: All smoke tests passed"
    exit 0
fi
```

### 4.6 UAT Readiness Verification

**UAT Checklist:**

- [ ] All smoke tests passing
- [ ] Performance within acceptable limits (< 3s page load)
- [ ] All custom modules functional
- [ ] Integration points tested (payment gateways, SMS)
- [ ] Data import/export working
- [ ] Reports generating correctly
- [ ] Email notifications sending
- [ ] File uploads/downloads working
- [ ] Mobile responsiveness verified
- [ ] Browser compatibility verified (Chrome, Firefox, Edge)

**Performance Test Execution:**

```bash
# Run load test using k6
docker run --rm -i loadimpact/k6 run --vus 10 --duration 5m - <<EOF
import http from 'k6/http';
import { check, sleep } from 'k6';

export default function() {
  let res = http.get('https://staging.erp.smartdistributionbd.com/web/login');
  check(res, {
    'status is 200': (r) => r.status === 200,
    'response time < 3s': (r) => r.timings.duration < 3000,
  });
  sleep(1);
}
EOF
```

### 4.7 Stakeholder Sign-Off Process

**UAT Sign-Off Form:**

```
SMART DISTRIBUTION ERP - UAT SIGN-OFF
=====================================

Deployment Version: ___________
UAT Completion Date: ___________

FUNCTIONAL AREAS TESTED:

☐ Sales & CRM Module
  - Lead management
  - Quotation creation
  - Sales order processing
  - Customer portal

☐ Purchase Module
  - Purchase orders
  - Vendor management
  - Receipt processing

☐ Inventory Module
  - Stock movements
  - Batch/lot tracking
  - Warehouse transfers
  - Inventory adjustments

☐ Manufacturing Module
  - BOM management
  - Work orders
  - Production planning

☐ Accounting Module
  - Invoicing
  - Payments
  - Reconciliation
  - Financial reports

☐ LC Management (Custom)
  - LC creation
  - Amendment workflow
  - Document tracking
  - LC closure

☐ Landing Cost Calculator (Custom)
  - Cost calculation
  - Bangladesh customs rates
  - Cost allocation

☐ Credit Control (Custom)
  - Credit limit checking
  - Overdue alerts
  - Hold/release workflow

☐ Bangladesh VAT (Custom)
  - Mushak 6.3 generation
  - Mushak 6.10 generation
  - AIT calculations

☐ Mobile Sales (Custom)
  - Order taking
  - Route planning
  - Offline sync

TEST RESULTS:
- Total Test Cases: ______
- Passed: ______
- Failed: ______
- Blocked: ______

KNOWN ISSUES (if any):
_______________________________________________
_______________________________________________

SIGN-OFF:

Client Representative: _________________ Date: _________ Signature: ___________

Project Manager: _____________________ Date: _________ Signature: ___________

QA Lead: _____________________________ Date: _________ Signature: ___________

Technical Lead: ______________________ Date: _________ Signature: ___________
```

---

## 5. Deployment to Production Environment

### 5.1 Maintenance Window Scheduling

**Production Deployment Schedule:**

| Activity | Start Time | Duration | End Time |
|----------|------------|----------|----------|
| **Pre-deployment checks** | T-0:30 | 30 min | T+0:00 |
| **User notification** | T-0:15 | 5 min | T-0:10 |
| **System backup** | T-0:10 | 10 min | T+0:00 |
| **Maintenance window starts** | T+0:00 | - | - |
| **Blue-green switch preparation** | T+0:00 | 5 min | T+0:05 |
| **Database migration** | T+0:05 | 15-30 min | T+0:20-35 |
| **Application deployment** | T+0:20-35 | 5 min | T+0:25-40 |
| **Health checks** | T+0:25-40 | 10 min | T+0:35-50 |
| **Smoke tests** | T+0:35-50 | 10 min | T+0:45-60 |
| **User access verification** | T+0:45-60 | 5 min | T+0:50-65 |
| **Maintenance window ends** | T+0:60 | - | - |
| **Post-deployment monitoring** | T+1:00 | 24 hours | T+25:00 |

**Recommended Deployment Windows (Bangladesh Time, UTC+6):**

- **Option 1**: Friday 20:00 - 22:00 (weekend start, minimal business impact)
- **Option 2**: Saturday 06:00 - 08:00 (early weekend morning)
- **Option 3**: Public holiday 06:00 - 08:00 (if applicable)

### 5.2 User Communication Templates

**Template 1: Pre-Deployment Notification (D-3)**

```
Subject: IMPORTANT: ERP System Maintenance - Scheduled for [DATE]

Dear Smart Distribution Team,

We would like to inform you about a scheduled maintenance window for the Smart Distribution ERP system.

**Maintenance Details:**
- Date: [DAY], [DATE]
- Start Time: [TIME] Bangladesh Time
- Expected Duration: 2 hours
- End Time: [TIME] Bangladesh Time

**Impact:**
- The ERP system will be unavailable during the maintenance window
- Please save all your work and log out before the maintenance starts
- Any unsaved data may be lost

**What to Expect:**
- New features and improvements will be available after the maintenance
- Enhanced performance and stability
- Updated modules for better productivity

**Support:**
If you have any urgent requirements during the maintenance window, please contact:
- IT Helpdesk: [PHONE]
- Email: support@smartdistributionbd.com

We apologize for any inconvenience caused and appreciate your cooperation.

Best regards,
Smart Distribution ERP Project Team
```

**Template 2: 24-Hour Reminder (D-1)**

```
Subject: REMINDER: ERP System Maintenance Tomorrow at [TIME]

Dear Smart Distribution Team,

This is a friendly reminder that the ERP system maintenance is scheduled for tomorrow.

**Maintenance Window:**
- Tomorrow, [DATE]
- From [TIME] to [TIME] Bangladesh Time

**Action Required:**
- Please complete all critical tasks before [TIME] today
- Save and back up any important data
- Log out of the system before leaving today

Thank you for your cooperation.

Smart Distribution ERP Project Team
```

**Template 3: Maintenance Start Notification**

```
Subject: ERP System Maintenance Started

Dear Smart Distribution Team,

The scheduled ERP system maintenance has begun.

**Status:** System is currently under maintenance
**Started at:** [TIME] Bangladesh Time
**Expected completion:** [TIME] Bangladesh Time

The system will be unavailable until the maintenance is complete.

We will send another notification once the system is back online.

Thank you for your patience.

Smart Distribution ERP Project Team
```

**Template 4: Go-Live Notification**

```
Subject: ✅ ERP System Back Online - New Features Available!

Dear Smart Distribution Team,

We are pleased to inform you that the ERP system maintenance has been completed successfully, and the system is now back online.

**Status:** System is operational
**Completed at:** [TIME] Bangladesh Time
**Downtime:** [X] minutes

**New Features & Improvements:**
- Enhanced LC Management module
- Improved Landing Cost calculations
- Updated Credit Control workflows
- New Mobile Sales application features
- Performance optimizations
- Bug fixes and stability improvements

**Important Notes:**
- Please clear your browser cache if you experience any display issues
- Report any issues to the IT Helpdesk immediately
- Updated user guides are available at: [LINK]

**Training Sessions:**
We will be conducting brief training sessions on the new features. Schedule details will be shared separately.

Thank you for your patience during the maintenance window.

Best regards,
Smart Distribution ERP Project Team

---
If you encounter any issues, please contact:
- IT Helpdesk: [PHONE]
- Email: support@smartdistributionbd.com
```

### 5.3 Database Backup Procedures (Pre-Deployment)

**Critical Backup Steps:**

```bash
#!/bin/bash
# pre-deployment-backup.sh

BACKUP_DIR="/backups/production/$(date +%Y%m%d)"
DB_NAME="smart_distribution_prod"
RETENTION_DAYS=30

echo "=== Pre-Deployment Backup Started ==="
echo "Timestamp: $(date)"
echo "Backup Directory: $BACKUP_DIR"

# Create backup directory
mkdir -p "$BACKUP_DIR"

# 1. Database Backup
echo "[1/5] Creating database backup..."
docker exec -t odoo_postgres_prod pg_dump -U odoo -h localhost "$DB_NAME" | gzip > \
  "$BACKUP_DIR/db_backup_$(date +%H%M%S).sql.gz"

# Verify backup
if [ -f "$BACKUP_DIR"/db_backup_*.sql.gz ]; then
    echo "✓ Database backup created"
    ls -lh "$BACKUP_DIR"/db_backup_*.sql.gz
else
    echo "✗ Database backup failed!"
    exit 1
fi

# 2. Filestore Backup
echo "[2/5] Creating filestore backup..."
tar -czf "$BACKUP_DIR/filestore_backup_$(date +%H%M%S).tar.gz" \
  /var/lib/odoo/filestore/"$DB_NAME"

echo "✓ Filestore backup created"

# 3. Configuration Backup
echo "[3/5] Creating configuration backup..."
tar -czf "$BACKUP_DIR/config_backup_$(date +%H%M%S).tar.gz" \
  /opt/smart-distribution-erp/config/

echo "✓ Configuration backup created"

# 4. Docker Images Backup
echo "[4/5] Exporting current Docker images..."
docker save odoo-app:current > "$BACKUP_DIR/odoo-app_$(date +%H%M%S).tar"
docker save odoo-nginx:current > "$BACKUP_DIR/odoo-nginx_$(date +%H%M%S).tar"

echo "✓ Docker images exported"

# 5. Upload to S3
echo "[5/5] Uploading backups to S3..."
aws s3 sync "$BACKUP_DIR" s3://smart-distribution-backups/production/$(date +%Y%m%d)/ \
  --storage-class STANDARD_IA

# Verify S3 upload
if aws s3 ls s3://smart-distribution-backups/production/$(date +%Y%m%d)/ | grep -q "db_backup"; then
    echo "✓ Backups uploaded to S3"
else
    echo "⚠ S3 upload verification failed"
fi

# Cleanup old backups
echo "Cleaning up backups older than $RETENTION_DAYS days..."
find /backups/production -type d -mtime +$RETENTION_DAYS -exec rm -rf {} \; 2>/dev/null || true

# Generate backup report
cat > "$BACKUP_DIR/backup_report.txt" << EOF
Smart Distribution ERP - Pre-Deployment Backup Report
======================================================
Backup Date: $(date)
Deployment Version: $(cat /opt/smart-distribution-erp/VERSION)

Backup Contents:
$(ls -lh "$BACKUP_DIR")

Database Size:
$(docker exec odoo_postgres_prod psql -U odoo -d "$DB_NAME" -c "SELECT pg_size_pretty(pg_database_size('$DB_NAME'));" 2>/dev/null | head -3)

Verification Status: COMPLETE
EOF

echo ""
echo "=== Backup Complete ==="
echo "Report saved to: $BACKUP_DIR/backup_report.txt"
cat "$BACKUP_DIR/backup_report.txt"
```

### 5.4 Production Deployment Steps

#### 5.4.1 Blue-Green Deployment Switch

**Architecture:**

```
Production Environment - Blue-Green Deployment
==============================================

                   ┌─────────────┐
                   │   Nginx     │
                   │   (Proxy)   │
                   └──────┬──────┘
                          │
              ┌───────────┴───────────┐
              │                       │
              ▼                       ▼
      ┌──────────────┐        ┌──────────────┐
      │   BLUE       │        │   GREEN      │
      │  (Current)   │◄──────►│  (New)       │
      │  Version N   │        │  Version N+1 │
      └──────┬───────┘        └──────┬───────┘
             │                       │
             └───────────┬───────────┘
                         │
                   ┌─────┴─────┐
                   │ PostgreSQL│
                   │  (Shared) │
                   └───────────┘
```

**Deployment Procedure:**

```bash
#!/bin/bash
# deploy-production.sh

VERSION=$1
BLUE_STACK="odoo-blue"
GREEN_STACK="odoo-green"
CURRENT_STACK=$(docker-compose -f docker-compose.prod.yml ps | grep -q "$BLUE_STACK" && echo "blue" || echo "green")
NEW_STACK=$([ "$CURRENT_STACK" = "blue" ] && echo "green" || echo "blue")

echo "=== Production Deployment Started ==="
echo "Version: $VERSION"
echo "Current Stack: $CURRENT_STACK"
echo "New Stack: $NEW_STACK"
echo "Timestamp: $(date)"

# 1. Pre-deployment checks
echo "[1/8] Running pre-deployment checks..."
./scripts/pre-deployment-checks.sh || exit 1

# 2. Start new (green) environment
echo "[2/8] Starting $NEW_STACK environment..."
docker-compose -f docker-compose.prod.yml -p "$NEW_STACK" up -d

# 3. Run database migrations on new stack
echo "[3/8] Running database migrations..."
docker-compose -f docker-compose.prod.yml -p "$NEW_STACK" exec -T odoo \
  odoo -u all -d smart_distribution_prod --stop-after-init

# 4. Health check on new stack
echo "[4/8] Health checking $NEW_STACK..."
for i in {1..12}; do
  if curl -sf "http://localhost:$([ "$NEW_STACK" = "green" ] && echo "8070" || echo "8069")/web/login" > /dev/null; then
    echo "✓ $NEW_STACK is healthy"
    break
  fi
  echo "Waiting for $NEW_STACK to be ready... ($i/12)"
  sleep 10
done

# 5. Smoke tests on new stack
echo "[5/8] Running smoke tests on $NEW_STACK..."
./scripts/smoke-tests.sh production "$NEW_STACK" || {
  echo "✗ Smoke tests failed! Aborting deployment."
  docker-compose -f docker-compose.prod.yml -p "$NEW_STACK" down
  exit 1
}

# 6. Switch traffic (nginx reload)
echo "[6/8] Switching traffic to $NEW_STACK..."
if [ "$NEW_STACK" = "green" ]; then
  sed -i 's/localhost:8069/localhost:8070/g' /etc/nginx/conf.d/odoo-upstream.conf
else
  sed -i 's/localhost:8070/localhost:8069/g' /etc/nginx/conf.d/odoo-upstream.conf
fi
nginx -s reload

# 7. Verify traffic switch
echo "[7/8] Verifying traffic switch..."
sleep 5
NEW_VERSION=$(curl -sf https://erp.smartdistributionbd.com/api/version | grep -o '"version":"[^"]*"' | cut -d'"' -f4)
echo "Current serving version: $NEW_VERSION"

# 8. Scale down old stack (after 5 min grace period)
echo "[8/8] Scheduling old stack shutdown..."
(
  sleep 300
  echo "Shutting down $CURRENT_STACK..."
  docker-compose -f docker-compose.prod.yml -p "$CURRENT_STACK" down
  echo "Old stack shutdown complete"
) &

echo "=== Deployment Complete ==="
echo "New version is live: $VERSION"
echo "Old stack ($CURRENT_STACK) will shutdown in 5 minutes"
```

#### 5.4.2 Database Migration Execution

**Safe Migration Strategy:**

```bash
# Migration script with rollback capability
#!/bin/bash
# migrate-database.sh

BACKUP_DIR="/backups/production/$(date +%Y%m%d)/pre-migration"
DB_NAME="smart_distribution_prod"

echo "=== Database Migration Started ==="

# 1. Create pre-migration snapshot
echo "[1/4] Creating pre-migration snapshot..."
docker exec -t odoo_postgres_prod pg_dump -U odoo -h localhost "$DB_NAME" | gzip > \
  "$BACKUP_DIR/pre_migration_snapshot.sql.gz"

# 2. Test migration in dry-run mode (if supported)
echo "[2/4] Checking migration status..."
docker-compose -f docker-compose.prod.yml exec -T odoo odoo \
  -u all -d "$DB_NAME" --stop-after-init --test-enable 2>&1 | tee /tmp/migration-dry-run.log

# Check for critical errors
if grep -q "CRITICAL\|FATAL" /tmp/migration-dry-run.log; then
  echo "✗ Critical errors found in dry-run. Aborting."
  exit 1
fi

# 3. Execute actual migration
echo "[3/4] Executing database migration..."
docker-compose -f docker-compose.prod.yml exec -T odoo odoo \
  -u all -d "$DB_NAME" --stop-after-init 2>&1 | tee /tmp/migration.log

# 4. Verify migration
if grep -q "ERROR" /tmp/migration.log; then
  echo "⚠ Errors found in migration log. Review required."
  grep "ERROR" /tmp/migration.log
else
  echo "✓ Migration completed successfully"
fi

# Check module status
INSTALLED_MODULES=$(docker exec odoo_postgres_prod psql -U odoo -d "$DB_NAME" -t -c \
  "SELECT COUNT(*) FROM ir_module_module WHERE state='installed';" | xargs)
echo "Installed modules: $INSTALLED_MODULES"
```

#### 5.4.3 Health Check Verification

**Comprehensive Health Check:**

```bash
#!/bin/bash
# health-check.sh - Production

HEALTH_CHECK_URL="https://erp.smartdistributionbd.com/health"
ALERT_WEBHOOK="$SLACK_WEBHOOK_URL"
FAILED=0

echo "=== Production Health Check ==="
echo "Timestamp: $(date)"

# 1. HTTP Health Endpoint
echo "[1/10] Checking HTTP health endpoint..."
HEALTH_STATUS=$(curl -sf "$HEALTH_CHECK_URL" || echo "{\"status\":\"down\"}")
if echo "$HEALTH_STATUS" | grep -q "ok"; then
  echo "✓ Health endpoint responding"
else
  echo "✗ Health endpoint failed"
  FAILED=$((FAILED+1))
fi

# 2. SSL Certificate
echo "[2/10] Checking SSL certificate..."
SSL_EXPIRY=$(echo | openssl s_client -servername erp.smartdistributionbd.com \
  -connect erp.smartdistributionbd.com:443 2>/dev/null | \
  openssl x509 -noout -enddate | cut -d= -f2)
SSL_EXPIRY_EPOCH=$(date -d "$SSL_EXPIRY" +%s)
CURRENT_EPOCH=$(date +%s)
DAYS_UNTIL_EXPIRY=$(( (SSL_EXPIRY_EPOCH - CURRENT_EPOCH) / 86400 ))

if [ $DAYS_UNTIL_EXPIRY -gt 30 ]; then
  echo "✓ SSL valid for $DAYS_UNTIL_EXPIRY days"
else
  echo "⚠ SSL expires in $DAYS_UNTIL_EXPIRY days"
fi

# 3. Database connectivity
echo "[3/10] Checking database connectivity..."
DB_STATUS=$(docker exec odoo_postgres_prod pg_isready -U odoo > /dev/null 2>&1 && echo "ready" || echo "down")
if [ "$DB_STATUS" = "ready" ]; then
  echo "✓ Database is ready"
else
  echo "✗ Database is not ready"
  FAILED=$((FAILED+1))
fi

# 4. Disk space
echo "[4/10] Checking disk space..."
DISK_USAGE=$(df -h / | awk 'NR==2 {print $5}' | sed 's/%//')
if [ "$DISK_USAGE" -lt 80 ]; then
  echo "✓ Disk usage: ${DISK_USAGE}%"
else
  echo "⚠ High disk usage: ${DISK_USAGE}%"
fi

# 5. Memory usage
echo "[5/10] Checking memory usage..."
MEMORY_INFO=$(free | grep Mem)
MEMORY_USED=$(echo $MEMORY_INFO | awk '{print $3}')
MEMORY_TOTAL=$(echo $MEMORY_INFO | awk '{print $2}')
MEMORY_USAGE=$((MEMORY_USED * 100 / MEMORY_TOTAL))
if [ "$MEMORY_USAGE" -lt 85 ]; then
  echo "✓ Memory usage: ${MEMORY_USAGE}%"
else
  echo "⚠ High memory usage: ${MEMORY_USAGE}%"
fi

# 6. Load average
echo "[6/10] Checking system load..."
LOAD_AVG=$(uptime | awk -F'load average:' '{print $2}' | awk '{print $1}' | sed 's/,//')
CPU_CORES=$(nproc)
LOAD_PERCENTAGE=$(echo "$LOAD_AVG * 100 / $CPU_CORES" | bc)
if [ "$LOAD_PERCENTAGE" -lt 80 ]; then
  echo "✓ Load average: $LOAD_AVG (acceptable)"
else
  echo "⚠ High load average: $LOAD_AVG"
fi

# 7. Response time
echo "[7/10] Checking response time..."
RESPONSE_TIME=$(curl -o /dev/null -s -w "%{time_total}" https://erp.smartdistributionbd.com/web/login)
RESPONSE_MS=$(echo "$RESPONSE_TIME * 1000" | bc | cut -d. -f1)
if [ "$RESPONSE_MS" -lt 3000 ]; then
  echo "✓ Response time: ${RESPONSE_MS}ms"
else
  echo "⚠ Slow response time: ${RESPONSE_MS}ms"
fi

# 8. Custom modules status
echo "[8/10] Checking custom modules..."
MODULES=("sd_lc_management" "sd_landing_cost" "sd_bd_vat" "sd_mobile_sales" "account_credit_control" "partner_credit_limit" "base_tier_validation")
for module in "${MODULES[@]}"; do
  STATE=$(docker exec odoo_postgres_prod psql -U odoo -d smart_distribution_prod -t -c \
    "SELECT state FROM ir_module_module WHERE name='$module';" 2>/dev/null | xargs)
  if [ "$STATE" = "installed" ]; then
    echo "  ✓ $module: installed"
  else
    echo "  ✗ $module: $STATE"
    FAILED=$((FAILED+1))
  fi
done

# 9. Error log check
echo "[9/10] Checking for recent errors..."
ERROR_COUNT=$(docker logs --since="1h" odoo-app 2>&1 | grep -c "ERROR" || true)
if [ "$ERROR_COUNT" -eq 0 ]; then
  echo "✓ No errors in last hour"
else
  echo "⚠ $ERROR_COUNT errors in last hour"
fi

# 10. Backup status
echo "[10/10] Checking backup status..."
LATEST_BACKUP=$(ls -t /backups/production/*/db_backup_*.sql.gz 2>/dev/null | head -1)
if [ -n "$LATEST_BACKUP" ]; then
  BACKUP_AGE=$(( ($(date +%s) - $(stat -c %Y "$LATEST_BACKUP")) / 3600 ))
  if [ "$BACKUP_AGE" -lt 24 ]; then
    echo "✓ Latest backup: $BACKUP_AGE hours ago"
  else
    echo "⚠ Latest backup is $BACKUP_AGE hours old"
  fi
else
  echo "✗ No recent backups found"
  FAILED=$((FAILED+1))
fi

echo ""
echo "=== Health Check Complete ==="
if [ $FAILED -eq 0 ]; then
  echo "✓ All health checks passed"
  exit 0
else
  echo "✗ $FAILED health check(s) failed"
  # Send alert
  curl -X POST -H 'Content-type: application/json' \
    --data "{\"text\":\"⚠️ Production Health Check: $FAILED failure(s) detected\"}" \
    "$ALERT_WEBHOOK" 2>/dev/null || true
  exit 1
fi
```

### 5.5 Post-Deployment Verification

#### 5.5.1 System Health Monitoring

**Continuous Monitoring Setup:**

```bash
#!/bin/bash
# post-deployment-monitoring.sh

DEPLOYMENT_TIME=$(date +%s)
MONITOR_DURATION=86400  # 24 hours
INTERVAL=300            # 5 minutes
ALERT_WEBHOOK="$SLACK_WEBHOOK_URL"

echo "=== Starting 24-Hour Post-Deployment Monitoring ==="
echo "Started at: $(date)"
echo "Will run until: $(date -d "+$MONITOR_DURATION seconds")"

while [ $(($(date +%s) - DEPLOYMENT_TIME)) -lt $MONITOR_DURATION ]; do
  echo ""
  echo "[$(date)] Running health check cycle..."
  
  # Run health check
  if ! ./scripts/health-check.sh > /tmp/health-check.log 2>&1; then
    echo "⚠ Health check failed!"
    cat /tmp/health-check.log
    
    # Send alert
    curl -X POST -H 'Content-type: application/json' \
      --data "{\"text\":\"🚨 Post-Deployment Alert: Health check failed at $(date)\"}" \
      "$ALERT_WEBHOOK"
    
    # Increment failure counter
    echo $(($(cat /tmp/failure_count 2>/dev/null || echo 0) + 1)) > /tmp/failure_count
  else
    echo "✓ Health check passed"
    echo 0 > /tmp/failure_count
  fi
  
  # Check failure threshold
  FAILURE_COUNT=$(cat /tmp/failure_count 2>/dev/null || echo 0)
  if [ "$FAILURE_COUNT" -ge 3 ]; then
    echo "🚨 CRITICAL: 3 consecutive health check failures!"
    curl -X POST -H 'Content-type: application/json' \
      --data "{\"text\":\"🚨 CRITICAL: 3 consecutive health check failures! Consider rollback.\"}" \
      "$ALERT_WEBHOOK"
  fi
  
  # Log metrics
  echo "$(date +%Y-%m-%d_%H:%M:%S),$(docker stats --no-stream odoo-app --format '{{.CPUPerc}},{{.MemUsage}}'),$(free | grep Mem | awk '{print $3/$2}')" \
    >> /var/log/odoo/post-deployment-metrics.csv
  
  sleep $INTERVAL
done

echo "=== 24-Hour Monitoring Complete ==="
```

#### 5.5.2 User Access Verification

**User Login Test:**

```bash
#!/bin/bash
# verify-user-access.sh

USERS=("admin" "sales_manager" "finance_user" "warehouse_user")
BASE_URL="https://erp.smartdistributionbd.com"
FAILED=0

echo "=== User Access Verification ==="

for user in "${USERS[@]}"; do
  echo "Testing login for: $user"
  
  # Get password from environment or secure vault
  PASSWORD=$(get_user_password "$user")
  
  LOGIN_RESULT=$(curl -sf -X POST "$BASE_URL/web/session/authenticate" \
    -H "Content-Type: application/json" \
    -d "{
        \"jsonrpc\": \"2.0\",
        \"method\": \"call\",
        \"params\": {
            \"db\": \"smart_distribution_prod\",
            \"login\": \"$user\",
            \"password\": \"$PASSWORD\"
        },
        \"id\": 1
    }")
  
  if echo "$LOGIN_RESULT" | grep -q "session_id"; then
    echo "  ✓ $user: login successful"
  else
    echo "  ✗ $user: login failed"
    FAILED=$((FAILED+1))
  fi
done

if [ $FAILED -gt 0 ]; then
  echo "⚠ $FAILED user(s) cannot login"
  exit 1
else
  echo "✓ All users can login"
  exit 0
fi
```

#### 5.5.3 Critical Business Function Tests

**Business Function Verification:**

```bash
#!/bin/bash
# verify-business-functions.sh

BASE_URL="https://erp.smartdistributionbd.com"
API_URL="$BASE_URL/api"
FAILED=0

echo "=== Critical Business Function Verification ==="

# 1. Sales Order Creation
echo "[1/10] Testing Sales Order creation..."
SO_RESULT=$(curl -sf -X POST "$API_URL/sale.order" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "partner_id": 1,
    "order_line": [[0, 0, {"product_id": 1, "product_uom_qty": 10}]]
  }')
if echo "$SO_RESULT" | grep -q "id"; then
  echo "  ✓ Sales Order creation working"
else
  echo "  ✗ Sales Order creation failed"
  FAILED=$((FAILED+1))
fi

# 2. Purchase Order Creation
echo "[2/10] Testing Purchase Order creation..."
PO_RESULT=$(curl -sf -X POST "$API_URL/purchase.order" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "partner_id": 2,
    "order_line": [[0, 0, {"product_id": 1, "product_qty": 100}]]
  }')
if echo "$PO_RESULT" | grep -q "id"; then
  echo "  ✓ Purchase Order creation working"
else
  echo "  ✗ Purchase Order creation failed"
  FAILED=$((FAILED+1))
fi

# 3. Inventory Adjustment
echo "[3/10] Testing Inventory adjustment..."
INV_RESULT=$(curl -sf -X POST "$API_URL/stock.inventory" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "name": "Test Inventory",
    "line_ids": [[0, 0, {"product_id": 1, "product_qty": 50}]]
  }')
if echo "$INV_RESULT" | grep -q "id"; then
  echo "  ✓ Inventory adjustment working"
else
  echo "  ✗ Inventory adjustment failed"
  FAILED=$((FAILED+1))
fi

# 4. LC Creation (Custom Module)
echo "[4/10] Testing LC Management - LC creation..."
LC_RESULT=$(curl -sf -X POST "$API_URL/sd_lc_management.lc" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "name": "LC-TEST-001",
    "partner_id": 1,
    "amount": 50000,
    "currency_id": 2,
    "lc_type": "irrevocable"
  }')
if echo "$LC_RESULT" | grep -q "id"; then
  echo "  ✓ LC creation working"
else
  echo "  ✗ LC creation failed"
  FAILED=$((FAILED+1))
fi

# 5. Landing Cost Calculation (Custom Module)
echo "[5/10] Testing Landing Cost Calculator..."
LANDING_COST=$(curl -sf "$API_URL/sd_landing_cost/calculate" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "cif_value": 100000,
    "currency_id": 2,
    "product_category": "cosmetics"
  }')
if echo "$LANDING_COST" | grep -q "total_landed_cost"; then
  echo "  ✓ Landing Cost calculation working"
else
  echo "  ✗ Landing Cost calculation failed"
  FAILED=$((FAILED+1))
fi

# 6. OCA Credit Control Check
echo "[6/10] Testing OCA Credit Control..."
CREDIT_CHECK=$(curl -sf "$API_URL/api/account_credit_control/check_credit" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "partner_id": 1,
    "amount": 10000
  }')
if echo "$CREDIT_CHECK" | grep -q "credit_status"; then
  echo "  ✓ OCA Credit Control working"
else
  echo "  ✗ OCA Credit Control failed"
  FAILED=$((FAILED+1))
fi

# 7. VAT Report Generation (Custom Module)
echo "[7/10] Testing Bangladesh VAT - Mushak 6.3 generation..."
VAT_REPORT=$(curl -sf "$API_URL/sd_bd_vat/generate_mushak_6_3" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "date_from": "2026-01-01",
    "date_to": "2026-01-31"
  }')
if echo "$VAT_REPORT" | grep -q "report_generated"; then
  echo "  ✓ VAT report generation working"
else
  echo "  ✗ VAT report generation failed"
  FAILED=$((FAILED+1))
fi

# 8. Mobile Sales API (Custom Module)
echo "[8/10] Testing Mobile Sales API..."
MOBILE_API=$(curl -sf "$API_URL/sd_mobile_sales/v1/sync" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $MOBILE_API_KEY")
if echo "$MOBILE_API" | grep -q "status"; then
  echo "  ✓ Mobile Sales API working"
else
  echo "  ✗ Mobile Sales API failed"
  FAILED=$((FAILED+1))
fi

# 9. Accounting Entry Posting
echo "[9/10] Testing Accounting entry posting..."
ACCOUNT_ENTRY=$(curl -sf -X POST "$API_URL/account.move" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "journal_id": 1,
    "line_ids": [
      [0, 0, {"account_id": 1, "debit": 1000}],
      [0, 0, {"account_id": 2, "credit": 1000}]
    ]
  }')
if echo "$ACCOUNT_ENTRY" | grep -q "id"; then
  echo "  ✓ Accounting entry posting working"
else
  echo "  ✗ Accounting entry posting failed"
  FAILED=$((FAILED+1))
fi

# 10. Report Generation
echo "[10/10] Testing Report generation..."
REPORT_RESULT=$(curl -sf "$BASE_URL/report/pdf/account.report_invoice/1")
if [ -n "$REPORT_RESULT" ]; then
  echo "  ✓ Report generation working"
else
  echo "  ✗ Report generation failed"
  FAILED=$((FAILED+1))
fi

echo ""
if [ $FAILED -eq 0 ]; then
  echo "✓ All critical business functions verified"
  exit 0
else
  echo "✗ $FAILED business function(s) failed"
  exit 1
fi
```

#### 5.5.4 Performance Verification

**Performance Benchmarks:**

```bash
#!/bin/bash
# verify-performance.sh

BASE_URL="https://erp.smartdistributionbd.com"
FAILED=0

echo "=== Performance Verification ==="

# Define thresholds
LOGIN_THRESHOLD=2000      # 2 seconds
DASHBOARD_THRESHOLD=3000  # 3 seconds
REPORT_THRESHOLD=10000    # 10 seconds

# Test 1: Login page load time
echo "[1/5] Testing login page load time..."
LOGIN_TIME=$(curl -o /dev/null -s -w "%{time_total}" "$BASE_URL/web/login")
LOGIN_MS=$(echo "$LOGIN_TIME * 1000" | bc | cut -d. -f1)
if [ "$LOGIN_MS" -lt "$LOGIN_THRESHOLD" ]; then
  echo "  ✓ Login page: ${LOGIN_MS}ms (threshold: ${LOGIN_THRESHOLD}ms)"
else
  echo "  ✗ Login page: ${LOGIN_MS}ms (threshold: ${LOGIN_THRESHOLD}ms)"
  FAILED=$((FAILED+1))
fi

# Test 2: Dashboard load time
echo "[2/5] Testing dashboard load time..."
DASHBOARD_TIME=$(curl -o /dev/null -s -w "%{time_total}" \
  -H "Cookie: session_id=$SESSION_ID" \
  "$BASE_URL/web")
DASHBOARD_MS=$(echo "$DASHBOARD_TIME * 1000" | bc | cut -d. -f1)
if [ "$DASHBOARD_MS" -lt "$DASHBOARD_THRESHOLD" ]; then
  echo "  ✓ Dashboard: ${DASHBOARD_MS}ms (threshold: ${DASHBOARD_THRESHOLD}ms)"
else
  echo "  ✗ Dashboard: ${DASHBOARD_MS}ms (threshold: ${DASHBOARD_THRESHOLD}ms)"
  FAILED=$((FAILED+1))
fi

# Test 3: List view load time
echo "[3/5] Testing list view load time..."
LIST_TIME=$(curl -o /dev/null -s -w "%{time_total}" \
  -H "Cookie: session_id=$SESSION_ID" \
  "$BASE_URL/web#action=sale.action_orders")
LIST_MS=$(echo "$LIST_TIME * 1000" | bc | cut -d. -f1)
if [ "$LIST_MS" -lt "$DASHBOARD_THRESHOLD" ]; then
  echo "  ✓ List view: ${LIST_MS}ms (threshold: ${DASHBOARD_THRESHOLD}ms)"
else
  echo "  ✗ List view: ${LIST_MS}ms (threshold: ${DASHBOARD_THRESHOLD}ms)"
  FAILED=$((FAILED+1))
fi

# Test 4: Report generation time
echo "[4/5] Testing report generation time..."
REPORT_START=$(date +%s%N)
curl -sf -o /dev/null \
  -H "Cookie: session_id=$SESSION_ID" \
  "$BASE_URL/report/pdf/sale.report_saleorder/1"
REPORT_END=$(date +%s%N)
REPORT_MS=$(( (REPORT_END - REPORT_START) / 1000000 ))
if [ "$REPORT_MS" -lt "$REPORT_THRESHOLD" ]; then
  echo "  ✓ Report generation: ${REPORT_MS}ms (threshold: ${REPORT_THRESHOLD}ms)"
else
  echo "  ✗ Report generation: ${REPORT_MS}ms (threshold: ${REPORT_THRESHOLD}ms)"
  FAILED=$((FAILED+1))
fi

# Test 5: API response time
echo "[5/5] Testing API response time..."
API_TIME=$(curl -o /dev/null -s -w "%{time_total}" \
  -H "X-API-Key: $API_KEY" \
  "$BASE_URL/api/health")
API_MS=$(echo "$API_TIME * 1000" | bc | cut -d. -f1)
if [ "$API_MS" -lt "$LOGIN_THRESHOLD" ]; then
  echo "  ✓ API response: ${API_MS}ms (threshold: ${LOGIN_THRESHOLD}ms)"
else
  echo "  ✗ API response: ${API_MS}ms (threshold: ${LOGIN_THRESHOLD}ms)"
  FAILED=$((FAILED+1))
fi

echo ""
if [ $FAILED -eq 0 ]; then
  echo "✓ All performance benchmarks met"
  exit 0
else
  echo "✗ $FAILED performance benchmark(s) failed"
  exit 1
fi
```

---

## 6. Rollback Procedures

### 6.1 Rollback Trigger Conditions

**Immediate Rollback Required:**

| Condition | Severity | Rollback Timeline |
|-----------|----------|-------------------|
| Complete system unavailability | Critical | Immediate |
| Database corruption detected | Critical | Immediate |
| Security breach/vulnerability | Critical | Immediate |
| Data loss or integrity issues | Critical | Immediate |
| >50% users unable to login | High | Within 30 minutes |
| Critical business flow broken | High | Within 1 hour |
| Performance degraded >300% | High | Within 1 hour |
| Major payment processing failure | Critical | Immediate |
| LC processing system down | Critical | Within 30 minutes |

**Rollback Decision Authority:**

| Scenario | Decision Maker |
|----------|----------------|
| Technical failures | Technical Lead |
| Business impact issues | Project Manager |
| Security issues | Security Officer |
| Client-requested rollback | Project Director |

### 6.2 Immediate Rollback Steps

#### 6.2.1 Docker Image Rollback

```bash
#!/bin/bash
# rollback-production.sh

ALERT_WEBHOOK="$SLACK_WEBHOOK_URL"
ROLLBACK_VERSION=$1

echo "🚨 PRODUCTION ROLLBACK INITIATED 🚨"
echo "Timestamp: $(date)"
echo "Rollback Version: $ROLLBACK_VERSION"

# Send immediate alert
curl -X POST -H 'Content-type: application/json' \
  --data "{\"text\":\"🚨 ROLLBACK INITIATED: Rolling back to version $ROLLBACK_VERSION at $(date)\"}" \
  "$ALERT_WEBHOOK"

# 1. Stop current containers
echo "[1/5] Stopping current containers..."
docker-compose -f docker-compose.prod.yml down

# 2. Restore previous images
echo "[2/5] Restoring previous Docker images..."
docker tag odoo-app:$ROLLBACK_VERSION odoo-app:current
docker tag odoo-nginx:$ROLLBACK_VERSION odoo-nginx:current

# 3. Start with previous images
echo "[3/5] Starting previous version..."
docker-compose -f docker-compose.prod.yml up -d

# 4. Verify rollback
echo "[4/5] Verifying rollback..."
sleep 30
if curl -sf https://erp.smartdistributionbd.com/web/login > /dev/null; then
  echo "✓ Rollback successful - system is accessible"
  
  # Send success alert
  curl -X POST -H 'Content-type: application/json' \
    --data "{\"text\":\"✅ ROLLBACK COMPLETE: System successfully rolled back to $ROLLBACK_VERSION\"}" \
    "$ALERT_WEBHOOK"
else
  echo "✗ Rollback verification failed!"
  
  # Send failure alert
  curl -X POST -H 'Content-type: application/json' \
    --data "{\"text\":\"🆘 ROLLBACK FAILED: System still inaccessible after rollback attempt!\"}" \
    "$ALERT_WEBHOOK"
  
  exit 1
fi

# 5. Verify critical functions
echo "[5/5] Verifying critical business functions..."
if ./scripts/verify-business-functions.sh; then
  echo "✓ All critical functions operational"
else
  echo "⚠ Some business functions may not be fully operational"
fi

echo ""
echo "=== Rollback Complete ==="
echo "System rolled back to: $ROLLBACK_VERSION"
echo "Current status: $(curl -s https://erp.smartdistributionbd.com/health || echo 'unavailable')"
```

#### 6.2.2 Database Restore Procedures

**Database Rollback:**

```bash
#!/bin/bash
# rollback-database.sh

BACKUP_FILE=$1
DB_NAME="smart_distribution_prod"

echo "=== Database Rollback ==="
echo "Timestamp: $(date)"
echo "Backup File: $BACKUP_FILE"

# Verify backup exists
if [ ! -f "$BACKUP_FILE" ]; then
  echo "✗ Backup file not found: $BACKUP_FILE"
  exit 1
fi

# 1. Stop Odoo
echo "[1/5] Stopping Odoo..."
docker-compose -f docker-compose.prod.yml stop odoo

# 2. Create emergency backup of current state
echo "[2/5] Creating emergency backup of current state..."
docker exec -t odoo_postgres_prod pg_dump -U odoo -h localhost "$DB_NAME" | gzip > \
  "/backups/emergency_$(date +%Y%m%d_%H%M%S).sql.gz"

# 3. Terminate active connections
echo "[3/5] Terminating active database connections..."
docker exec odoo_postgres_prod psql -U odoo -c \
  "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname='$DB_NAME' AND pid <> pg_backend_pid();"

# 4. Restore database
echo "[4/5] Restoring database from backup..."
docker exec -i odoo_postgres_prod psql -U odoo -c "DROP DATABASE IF EXISTS ${DB_NAME}_temp;"
docker exec -i odoo_postgres_prod psql -U odoo -c "CREATE DATABASE ${DB_NAME}_temp OWNER odoo;"

gunzip < "$BACKUP_FILE" | docker exec -i odoo_postgres_prod psql -U odoo -d "${DB_NAME}_temp"

# 5. Swap databases
echo "[5/5] Swapping databases..."
docker exec odoo_postgres_prod psql -U odoo -c \
  "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname='$DB_NAME';"
docker exec odoo_postgres_prod psql -U odoo -c "DROP DATABASE IF EXISTS ${DB_NAME}_old;"
docker exec odoo_postgres_prod psql -U odoo -c "ALTER DATABASE $DB_NAME RENAME TO ${DB_NAME}_old;"
docker exec odoo_postgres_prod psql -U odoo -c "ALTER DATABASE ${DB_NAME}_temp RENAME TO $DB_NAME;"

# 6. Restart Odoo
echo "[6/6] Restarting Odoo..."
docker-compose -f docker-compose.prod.yml start odoo

echo "=== Database Rollback Complete ==="
```

#### 6.2.3 Configuration Rollback

```bash
#!/bin/bash
# rollback-configuration.sh

CONFIG_BACKUP=$1

echo "=== Configuration Rollback ==="

# Restore configuration files
if [ -f "$CONFIG_BACKUP" ]; then
  tar -xzf "$CONFIG_BACKUP" -C /opt/smart-distribution-erp/
  echo "✓ Configuration restored"
  
  # Restart services
  docker-compose -f docker-compose.prod.yml restart
  echo "✓ Services restarted"
else
  echo "✗ Configuration backup not found"
  exit 1
fi
```

### 6.3 Verification After Rollback

**Post-Rollback Verification:**

```bash
#!/bin/bash
# verify-rollback.sh

echo "=== Post-Rollback Verification ==="

FAILED=0

# 1. System accessibility
echo "[1/5] Checking system accessibility..."
if curl -sf https://erp.smartdistributionbd.com/web/login > /dev/null; then
  echo "✓ System is accessible"
else
  echo "✗ System is not accessible"
  FAILED=$((FAILED+1))
fi

# 2. Database connectivity
echo "[2/5] Checking database connectivity..."
if docker exec odoo_postgres_prod pg_isready -U odoo > /dev/null 2>&1; then
  echo "✓ Database is connected"
else
  echo "✗ Database connection failed"
  FAILED=$((FAILED+1))
fi

# 3. Module status
echo "[3/5] Checking module status..."
INSTALLED_COUNT=$(docker exec odoo_postgres_prod psql -U odoo -d smart_distribution_prod -t -c \
  "SELECT COUNT(*) FROM ir_module_module WHERE state='installed';" | xargs)
if [ "$INSTALLED_COUNT" -gt 0 ]; then
  echo "✓ $INSTALLED_COUNT modules installed"
else
  echo "✗ No modules found installed"
  FAILED=$((FAILED+1))
fi

# 4. User login
echo "[4/5] Testing admin login..."
LOGIN_TEST=$(curl -sf -X POST "https://erp.smartdistributionbd.com/web/session/authenticate" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
      "db": "smart_distribution_prod",
      "login": "admin",
      "password": "'$ADMIN_PASSWORD'"
    },
    "id": 1
  }')
if echo "$LOGIN_TEST" | grep -q "session_id"; then
  echo "✓ Admin login working"
else
  echo "✗ Admin login failed"
  FAILED=$((FAILED+1))
fi

# 5. Data integrity
echo "[5/5] Checking data integrity..."
RECORD_COUNT=$(docker exec odoo_postgres_prod psql -U odoo -d smart_distribution_prod -t -c \
  "SELECT COUNT(*) FROM res_partner;" | xargs)
if [ "$RECORD_COUNT" -gt 0 ]; then
  echo "✓ Data present ($RECORD_COUNT partners)"
else
  echo "⚠ No partner data found"
fi

if [ $FAILED -eq 0 ]; then
  echo ""
  echo "✓ Rollback verification passed"
  exit 0
else
  echo ""
  echo "✗ $FAILED verification(s) failed"
  exit 1
fi
```

### 6.4 Communication During Rollback

**Rollback Communication Timeline:**

| Time | Action | Channel | Message |
|------|--------|---------|---------|
| T+0 | Alert technical team | Slack/Teams | "🚨 Rollback initiated" |
| T+2 | Notify stakeholders | Email | "Emergency maintenance in progress" |
| T+5 | Progress update | Slack | "Rollback 50% complete" |
| T+10 | Completion notice | All channels | "Rollback complete, verifying" |
| T+15 | All-clear or escalate | All channels | "Systems restored" or "Escalating" |

**Rollback Communication Template:**

```
Subject: 🚨 URGENT: ERP System Emergency Maintenance

Dear Smart Distribution Team,

We are currently performing emergency maintenance on the ERP system due to [REASON].

**Current Status:** System temporarily unavailable
**Started at:** [TIME]
**Expected resolution:** [TIME]

We are working to restore full functionality as quickly as possible.

**Updates:**
We will provide updates every 15 minutes until the issue is resolved.

**For urgent matters:**
Please contact: [EMERGENCY CONTACT]

We apologize for the inconvenience and appreciate your patience.

Smart Distribution ERP Support Team
```

### 6.5 Post-Rollback Investigation

**Investigation Checklist:**

- [ ] Capture logs from failed deployment
- [ ] Document root cause analysis
- [ ] Identify preventive measures
- [ ] Update deployment procedures
- [ ] Schedule post-mortem meeting
- [ ] Update test cases to catch similar issues
- [ ] Review and update monitoring alerts

**Root Cause Analysis Template:**

```
ROLLBACK ROOT CAUSE ANALYSIS
============================

Incident Date: ___________
Incident ID: ___________
Affected Version: ___________
Rolled Back To: ___________

1. INCIDENT SUMMARY:
_______________________________________________

2. TIMELINE:
- Deployment started: ___________
- Issue detected: ___________
- Rollback initiated: ___________
- Rollback completed: ___________

3. ROOT CAUSE:
_______________________________________________
_______________________________________________

4. IMPACT ASSESSMENT:
- Users affected: ___________
- Business transactions affected: ___________
- Data integrity: ___________
- Downtime: ___________

5. RESOLUTION:
_______________________________________________

6. PREVENTIVE ACTIONS:
- [ ] _______________________________________
- [ ] _______________________________________
- [ ] _______________________________________

7. LESSONS LEARNED:
_______________________________________________

Reported by: ___________
Date: ___________
```

---

## 7. Post-Deployment Activities

### 7.1 24-Hour Monitoring Checklist

**Hourly Checks (First 4 Hours):**

| Time | Check | Command/Method | Expected Result |
|------|-------|----------------|-----------------|
| H+1 | System accessibility | curl health endpoint | HTTP 200 |
| H+1 | Error log scan | docker logs --since=1h | No critical errors |
| H+1 | Active users | Query ir_sessions | Normal count |
| H+2 | Database connections | pg_stat_activity | < 80% max |
| H+2 | Response time | curl -w time_total | < 3 seconds |
| H+3 | Disk usage | df -h | < 80% |
| H+3 | Memory usage | free | < 85% |
| H+4 | CPU load | uptime | < 80% |
| H+4 | Queue depth | Check job queue | Empty or normal |

**4-Hour Interval Checks (Next 20 Hours):**

- System resource utilization trends
- Application performance metrics
- User-reported issues
- Error rates and patterns
- Business transaction volumes
- Backup verification

**24-Hour Monitoring Script:**

```bash
#!/bin/bash
# 24hr-monitoring.sh

echo "=== Starting 24-Hour Post-Deployment Monitoring ==="
START_TIME=$(date +%s)
DURATION=86400  # 24 hours
INTERVAL=3600   # 1 hour

while [ $(($(date +%s) - START_TIME)) -lt $DURATION ]; do
  HOUR=$(( ($(date +%s) - START_TIME) / 3600 ))
  echo ""
  echo "=== Hour $HOUR Check ($(date)) ==="
  
  # Run full health check
  ./scripts/health-check.sh 2>&1 | tee -a /var/log/odoo/24hr-monitoring.log
  
  # Check for trends
  if [ $HOUR -ge 4 ]; then
    ERROR_TREND=$(tail -n $((HOUR * 24)) /var/log/odoo/odoo.log | grep -c "ERROR" || echo 0)
    echo "Error trend (last $HOUR hours): $ERROR_TREND errors"
    
    if [ "$ERROR_TREND" -gt 50 ]; then
      echo "⚠ High error rate detected!"
      curl -X POST -H 'Content-type: application/json' \
        --data "{\"text\":\"⚠️ 24hr Monitoring: High error rate detected ($ERROR_TREND in last $HOUR hours)\"}" \
        "$SLACK_WEBHOOK_URL"
    fi
  fi
  
  sleep $INTERVAL
done

echo "=== 24-Hour Monitoring Complete ==="
```

### 7.2 Hyper-Care Support Procedures

**Hyper-Care Period: 7 Days Post-Deployment**

**Support Structure:**

| Day | Support Level | On-Call Team | Response Time |
|-----|---------------|--------------|---------------|
| Day 1-2 | Critical | Full team + Client IT | 15 minutes |
| Day 3-4 | High | Technical Lead + Backend | 30 minutes |
| Day 5-7 | Standard | Rotating support | 1 hour |

**Hyper-Care Activities:**

- Daily standup calls with client
- Real-time issue tracking and resolution
- Performance monitoring and tuning
- User feedback collection
- Quick-win improvements
- Documentation updates

**Daily Hyper-Care Checklist:**

```
HYPER-CARE DAILY CHECKLIST - Day [N]
=====================================

Date: ___________
On-Call Engineer: ___________

MORNING CHECKS (09:00):
☐ Review overnight alerts
☐ Check system health dashboard
☐ Review error logs
☐ Verify backup completion
☐ Check scheduled job status

USER SUPPORT (09:00-18:00):
☐ Monitor support tickets
☐ Respond to user queries
☐ Document new issues
☐ Escalate critical issues
☐ Update knowledge base

EVENING CHECKS (18:00):
☐ Day-end health check
☐ Review day's issues
☐ Update issue tracker
☐ Prepare handover notes
☐ Schedule next day activities

ISSUES LOG:
| Time | Issue | Severity | Status | Resolution |
|------|-------|----------|--------|------------|
| | | | | |

NOTES:
_______________________________________________

SIGN-OFF:
On-Call Engineer: ___________
```

### 7.3 Issue Tracking and Escalation

**Issue Severity Levels:**

| Level | Description | Examples | Response Time | Resolution Time |
|-------|-------------|----------|---------------|-----------------|
| **P1** | Critical | System down, data corruption | 15 min | 2 hours |
| **P2** | High | Major feature broken | 30 min | 4 hours |
| **P3** | Medium | Feature partially working | 2 hours | 24 hours |
| **P4** | Low | Cosmetic issues | 4 hours | Next release |

**Escalation Matrix:**

| Issue Level | First Response | Escalate To | Time to Escalate |
|-------------|----------------|-------------|------------------|
| P1 | On-Call Engineer | Technical Lead + PM | Immediate |
| P1 | Technical Lead | Project Director | 30 minutes |
| P2 | On-Call Engineer | Technical Lead | 1 hour |
| P2 | Technical Lead | PM + Client | 2 hours |
| P3 | Support Team | Technical Lead | 4 hours |

**Issue Tracking Template:**

```
ISSUE TRACKING FORM
===================

Issue ID: DEP-2026-XXX
Reported Date: ___________
Reported By: ___________

Issue Details:
- Module: ___________
- Description: ___________
- Steps to Reproduce:
  1. ___________
  2. ___________
  3. ___________

Severity: ☐ P1 ☐ P2 ☐ P3 ☐ P4
Impact: ___________

Assigned To: ___________
Status: ☐ New ☐ In Progress ☐ Testing ☐ Resolved ☐ Closed

Resolution:
_______________________________________________

Root Cause:
_______________________________________________

Verified By: ___________
Date: ___________
```

### 7.4 Retrospective Meeting Template

**Post-Deployment Retrospective:**

```
DEPLOYMENT RETROSPECTIVE MEETING
================================

Deployment Version: ___________
Deployment Date: ___________
Meeting Date: ___________
Attendees: ___________

1. DEPLOYMENT METRICS:
- Planned Duration: ___________
- Actual Duration: ___________
- Downtime: ___________
- Issues Encountered: ___________
- Rollbacks Required: ___________

2. WHAT WENT WELL:
- _______________________________________________
- _______________________________________________
- _______________________________________________

3. WHAT COULD BE IMPROVED:
- _______________________________________________
- _______________________________________________
- _______________________________________________

4. ISSUES FACED:
| Issue | Impact | Resolution | Prevention |
|-------|--------|------------|------------|
| | | | |

5. ACTION ITEMS:
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| | | | |

6. PROCESS IMPROVEMENTS:
- _______________________________________________
- _______________________________________________

7. LESSONS LEARNED:
_______________________________________________

Next Deployment Date: ___________
```

### 7.5 Lessons Learned Documentation

**Lessons Learned Template:**

```
LESSONS LEARNED DOCUMENT
========================

Project: Smart Distribution UniERP Ver 19.00
Deployment: ___________
Document Date: ___________

POSITIVE LESSONS (What to Keep):
================================

1. Area: ___________
   Lesson: ___________
   Impact: ___________

2. Area: ___________
   Lesson: ___________
   Impact: ___________

NEGATIVE LESSONS (What to Change):
==================================

1. Area: ___________
   Lesson: ___________
   Impact: ___________
   Recommendation: ___________

2. Area: ___________
   Lesson: ___________
   Impact: ___________
   Recommendation: ___________

PROCESS IMPROVEMENTS:
====================

1. _______________________________________________
2. _______________________________________________
3. _______________________________________________

UPDATES TO DOCUMENTATION:
========================

- [ ] Update Deployment Runbook
- [ ] Update Troubleshooting Guide
- [ ] Update Checklists
- [ ] Update Scripts

APPROVAL:
Documented by: ___________
Reviewed by: ___________
Approved by: ___________
```

---

## 8. Deployment Troubleshooting Guide

### 8.1 Common Deployment Issues and Solutions

#### 8.1.1 Database Migration Failures

**Symptom:** Migration fails with error message
**Error Example:**
```
ERROR: column "new_field" does not exist
ERROR: relation "ir_model_data" already exists
```

**Troubleshooting Steps:**

```bash
# 1. Check migration logs
docker-compose logs odoo | grep -A 10 "ERROR.*migration"

# 2. Identify failing module
ERROR_MODULE=$(docker-compose logs odoo | grep -oP 'module \K\w+' | tail -1)
echo "Failing module: $ERROR_MODULE"

# 3. Check module dependencies
docker exec odoo_postgres psql -U odoo -d smart_distribution_prod -c \
  "SELECT name, state, latest_version FROM ir_module_module WHERE name='$ERROR_MODULE';"

# 4. Fix options:

# Option A: Force update module
docker-compose exec odoo odoo -u $ERROR_MODULE -d smart_distribution_prod --stop-after-init

# Option B: Mark module as uninstalled and reinstall
docker exec odoo_postgres psql -U odoo -d smart_distribution_prod -c \
  "UPDATE ir_module_module SET state='uninstalled' WHERE name='$ERROR_MODULE';"
docker-compose exec odoo odoo -i $ERROR_MODULE -d smart_distribution_prod --stop-after-init

# Option C: Manual SQL fix (advanced)
# Review the specific error and apply targeted SQL fix

# 5. Retry migration
docker-compose exec odoo odoo -u all -d smart_distribution_prod --stop-after-init
```

**Prevention:**
- Always test migrations in staging
- Use `--test-enable` flag before actual migration
- Keep migration scripts idempotent

#### 8.1.2 Container Startup Failures

**Symptom:** Container exits immediately or keeps restarting

**Troubleshooting Steps:**

```bash
# 1. Check container logs
docker-compose logs --tail=100 odoo

# 2. Check for common issues:

# Issue: Port conflict
sudo netstat -tulpn | grep 8069
# Solution: Change port mapping in docker-compose.yml

# Issue: Permission denied
docker-compose exec odoo ls -la /var/lib/odoo
# Solution: Fix permissions
docker-compose exec odoo chown -R odoo:odoo /var/lib/odoo

# Issue: Configuration error
docker-compose exec odoo cat /etc/odoo/odoo.conf
# Solution: Fix configuration and restart

# Issue: Database not ready
docker-compose logs db
# Solution: Wait for database or check connection settings

# 3. Start container in debug mode
docker-compose run --rm odoo bash
# Then manually start Odoo to see errors:
odoo --init=base -d smart_distribution_prod
```

#### 8.1.3 Configuration Errors

**Common Configuration Issues:**

```bash
# Issue: Wrong database connection
# Error: FATAL: database "smart_distribution_prod" does not exist

# Solution: Verify database exists
docker exec odoo_postgres psql -U odoo -l | grep smart_distribution

# Create if missing:
docker exec odoo_postgres createdb -U odoo smart_distribution_prod

# Issue: Redis connection failed
# Error: Error 111 connecting to localhost:6379. Connection refused.

# Solution: Check Redis container
docker-compose ps redis
docker-compose logs redis

# Issue: Wrong Odoo addons path
# Error: Module not found: sd_lc_management

# Solution: Verify volume mounts
docker-compose exec odoo ls -la /mnt/extra-addons/
# Ensure custom modules are in the mounted directory
```

#### 8.1.4 Network Connectivity Issues

**Troubleshooting Network Issues:**

```bash
# 1. Check container network
docker network ls
docker network inspect <network_name>

# 2. Test connectivity between containers
docker-compose exec odoo ping -c 3 db
docker-compose exec odoo ping -c 3 redis

# 3. Check DNS resolution
docker-compose exec odoo nslookup db
docker-compose exec odoo cat /etc/resolv.conf

# 4. Verify exposed ports
docker-compose ps
sudo netstat -tulpn | grep docker

# 5. Check firewall rules
sudo iptables -L -n | grep 8069
sudo ufw status

# 6. Test external connectivity
docker-compose exec odoo curl -I https://www.google.com
```

#### 8.1.5 Resource Exhaustion

**Symptom:** System slow or unresponsive, out of memory errors

**Troubleshooting Steps:**

```bash
# 1. Check resource usage
docker stats --no-stream
free -h
df -h
top -bn1 | head -20

# 2. Check for memory leaks
docker-compose logs odoo | grep -i "memory\|oom\|killed"

# 3. Check PostgreSQL connections
docker exec odoo_postgres psql -U odoo -c \
  "SELECT count(*), state FROM pg_stat_activity GROUP BY state;"

# 4. Solutions:

# Restart containers to free memory
docker-compose restart

# Increase memory limits in docker-compose.yml:
# services:
#   odoo:
#     deploy:
#       resources:
#         limits:
#           memory: 4G

# Clear Odoo caches
docker-compose exec odoo ps aux | grep worker | awk '{print $2}' | xargs kill -HUP

# Vacuum PostgreSQL
docker exec odoo_postgres psql -U odoo -c "VACUUM ANALYZE;"
```

### 8.2 Debug Command Reference

**Essential Debug Commands:**

```bash
# Container Management
# ====================
docker-compose ps                    # List running containers
docker-compose logs -f odoo          # Follow Odoo logs
docker-compose logs --tail=100 db    # Last 100 DB logs
docker-compose exec odoo bash        # Access Odoo container shell
docker-compose top                   # Show running processes

# Database Debug
# ==============
docker exec odoo_postgres psql -U odoo -d smart_distribution_prod
docker exec odoo_postgres psql -U odoo -c "SELECT * FROM ir_module_module WHERE state != 'installed';"
docker exec odoo_postgres psql -U odoo -c "SELECT name, state FROM ir_cron WHERE active=true;"
docker exec odoo_postgres psql -U odoo -c "SELECT pg_size_pretty(pg_database_size('smart_distribution_prod'));"

# Odoo Debug
# ==========
docker-compose exec odoo odoo shell -d smart_distribution_prod  # Interactive shell
docker-compose exec odoo odoo -u all -d smart_distribution_prod --stop-after-init --log-level=debug
docker-compose exec odoo cat /var/lib/odoo/logs/odoo.log
docker-compose exec odoo ps aux | grep odoo

# Network Debug
# =============
docker network ls
docker network inspect <network_id>
docker-compose exec odoo netstat -tulpn
docker-compose exec odoo ss -tulpn
curl -v http://localhost:8069/web/login

# Resource Debug
# ==============
docker stats --no-stream
docker system df
docker volume ls
docker-compose exec odoo free -h
docker-compose exec odoo df -h
```

### 8.3 Log Analysis Procedures

**Log Locations:**

| Service | Log Location | Access Command |
|---------|-------------|----------------|
| Odoo | `/var/lib/odoo/logs/odoo.log` | `docker-compose logs odoo` |
| PostgreSQL | `/var/lib/postgresql/data/log/` | `docker-compose logs db` |
| Nginx | `/var/log/nginx/` | `docker-compose logs nginx` |
| System | `/var/log/syslog` | `journalctl -u docker` |

**Log Analysis Commands:**

```bash
# Search for errors in last hour
docker-compose logs --since=1h odoo | grep -i error

# Count errors by type
docker-compose logs odoo | grep -oP 'ERROR[^:]*' | sort | uniq -c | sort -rn

# Find slow queries (PostgreSQL)
docker exec odoo_postgres cat /var/lib/postgresql/data/log/postgresql-*.log | \
  grep "duration:" | sort -k3 -rn | head -20

# Analyze Odoo performance
docker-compose logs odoo | grep -E "(Loading|Modules loaded)" | tail -20

# Monitor real-time logs
tail -f /var/lib/odoo/logs/odoo.log | grep -E "(ERROR|WARNING|CRITICAL)"

# Export logs for analysis
docker-compose logs --since=24h odoo > /tmp/odoo-logs-$(date +%Y%m%d).txt
gzip /tmp/odoo-logs-$(date +%Y%m%d).txt
```

### 8.4 Escalation Matrix

**Issue Escalation:**

```
┌─────────────────────────────────────────────────────────────┐
│                    ESCALATION MATRIX                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Level 1: On-Call Engineer (0-15 minutes)                   │
│  ├── Initial triage and diagnosis                           │
│  ├── Execute standard troubleshooting procedures            │
│  └── Document issue in ticketing system                     │
│                                                             │
│  Level 2: Technical Lead (15-30 minutes)                    │
│  ├── Complex technical issues                               │
│  ├── Decision to rollback                                   │
│  └── Code-level investigation                               │
│                                                             │
│  Level 3: Project Manager + Client (30-60 minutes)          │
│  ├── Business impact assessment                             │
│  ├── Client communication                                   │
│  └── Resource coordination                                  │
│                                                             │
│  Level 4: Project Director + Client Management (>1 hour)    │
│  ├── Major incidents                                        │
│  ├── Contract/service level discussions                     │
│  └── Strategic decisions                                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Escalation Criteria:**

| From | To | Criteria | Time Limit |
|------|-----|----------|------------|
| User | L1 | Issue reported | Immediate |
| L1 | L2 | Cannot resolve in 15 min | 15 min |
| L2 | L3 | Business impact or needs client coordination | 30 min |
| L3 | L4 | Major incident or contractual issue | 1 hour |

---

## 9. Emergency Contacts and Escalation

### 9.1 Team Contact Information

**Internal Team:**

| Role | Name | Phone | Email | Slack |
|------|------|-------|-------|-------|
| **Project Director** | TBD | +880-XXXX-XXXXXX | director@unisoftbd.com | @director |
| **Project Manager** | TBD | +880-XXXX-XXXXXX | pm@unisoftbd.com | @pm |
| **Technical Lead** | TBD | +880-XXXX-XXXXXX | techlead@unisoftbd.com | @techlead |
| **DevOps Engineer** | TBD | +880-XXXX-XXXXXX | devops@unisoftbd.com | @devops |
| **Backend Developer** | TBD | +880-XXXX-XXXXXX | backend@unisoftbd.com | @backend |
| **Frontend Developer** | TBD | +880-XXXX-XXXXXX | frontend@unisoftbd.com | @frontend |
| **Database Admin** | TBD | +880-XXXX-XXXXXX | dba@unisoftbd.com | @dba |
| **QA Lead** | TBD | +880-XXXX-XXXXXX | qa@unisoftbd.com | @qa |

**Client Team:**

| Role | Name | Phone | Email |
|------|------|-------|-------|
| **IT Manager** | TBD | +880-XXXX-XXXXXX | it.manager@smartdistributionbd.com |
| **Finance Manager** | TBD | +880-XXXX-XXXXXX | finance@smartdistributionbd.com |
| **Operations Manager** | TBD | +880-XXXX-XXXXXX | operations@smartdistributionbd.com |
| **Sales Manager** | TBD | +880-XXXX-XXXXXX | sales@smartdistributionbd.com |
| **Warehouse Manager** | TBD | +880-XXXX-XXXXXX | warehouse@smartdistributionbd.com |

### 9.2 Escalation Procedures

**Escalation Process:**

```
1. ISSUE DETECTED
        ↓
2. ON-CALL ENGINEER NOTIFIED (Immediate)
   - Assess severity
   - Attempt resolution
        ↓
3. IF NOT RESOLVED IN 15 MINUTES
   - Escalate to Technical Lead
   - Notify Project Manager
        ↓
4. IF NOT RESOLVED IN 30 MINUTES
   - Escalate to Project Director
   - Notify Client IT Manager
   - Consider rollback
        ↓
5. IF MAJOR INCIDENT (>1 HOUR)
   - Client management notification
   - Emergency war room
   - Post-incident review scheduled
```

### 9.3 Vendor Contacts

**Infrastructure & Services:**

| Service | Provider | Contact | Emergency | Support Portal |
|---------|----------|---------|-----------|----------------|
| **Cloud Hosting** | AWS/DigitalOcean | TBD | +1-XXX-XXX-XXXX | aws.amazon.com/support |
| **Domain/DNS** | Cloudflare | TBD | +1-XXX-XXX-XXXX | dash.cloudflare.com |
| **SSL Certificates** | Let's Encrypt | Community | N/A | community.letsencrypt.org |
| **Monitoring** | Datadog | TBD | +1-XXX-XXX-XXXX | app.datadoghq.com |
| **Email Service** | SendGrid/AWS SES | TBD | +1-XXX-XXX-XXXX | sendgrid.com/support |
| **SMS Gateway** | Twilio/Local | TBD | +1-XXX-XXX-XXXX | twilio.com/help |

**Software Vendors:**

| Product | Vendor | Support Contact | Documentation |
|---------|--------|-----------------|---------------|
| **Odoo** | Odoo SA | odoo.com/help | odoo.com/documentation |
| **PostgreSQL** | Community | postgresql.org/community | postgresql.org/docs |
| **Docker** | Docker Inc | docker.com/support | docs.docker.com |
| **Nginx** | Nginx Inc | nginx.com/support | nginx.org/docs |

---

## 10. Deployment Templates

### 10.1 Pre-Deployment Checklist Template

```markdown
# Pre-Deployment Checklist

**Deployment ID:** DEP-2026-XXX  
**Version:** vX.X.X  
**Environment:** ☐ Dev ☐ Staging ☐ Production  
**Scheduled Date:** ___________  
**Scheduled Time:** ___________  

## Code Verification

- [ ] Feature freeze completed (D-7)
- [ ] Code freeze completed (D-3)
- [ ] All branches merged to target
- [ ] Version tag created
- [ ] Docker images built and tagged
- [ ] CHANGELOG.md updated

## Testing Verification

- [ ] Unit tests: __% (Target: ≥90%)
- [ ] Integration tests: __% (Target: ≥80%)
- [ ] E2E tests: PASSED/FAILED
- [ ] Security scan: PASSED/FAILED
- [ ] Performance tests: PASSED/FAILED
- [ ] UAT sign-off received

## Approval Verification

- [ ] Technical Lead approval
- [ ] QA Lead approval
- [ ] Security Officer approval
- [ ] Project Manager approval
- [ ] Client IT Manager approval (Prod only)
- [ ] Project Director approval (Prod only)

## Backup Verification

- [ ] Database backup completed
- [ ] Filestore backup completed
- [ ] Configuration backup completed
- [ ] Docker images exported
- [ ] Backup uploaded to S3
- [ ] Backup restore tested

## Communication Verification

- [ ] Maintenance window scheduled
- [ ] User notifications sent (D-7, D-3, D-1)
- [ ] Support team on standby
- [ ] Emergency contacts available

## Rollback Verification

- [ ] Rollback plan reviewed
- [ ] Previous version images available
- [ ] Database restore tested
- [ ] Rollback decision criteria confirmed

## Sign-Off

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Prepared by | | | |
| Reviewed by | | | |
| Approved by | | | |
```

### 10.2 Post-Deployment Verification Template

```markdown
# Post-Deployment Verification

**Deployment ID:** DEP-2026-XXX  
**Version:** vX.X.X  
**Deployment Date:** ___________  
**Deployment Time:** ___________  

## System Status

| Check | Expected | Actual | Status |
|-------|----------|--------|--------|
| Web interface accessible | Yes | | ☐ |
| Database connected | Yes | | ☐ |
| SSL certificate valid | Yes | | ☐ |
| Response time < 3s | Yes | __ms | ☐ |

## Module Status

| Module | Status | Notes |
|--------|--------|-------|
| sd_lc_management | ☐ Installed ☐ Error | |
| sd_landing_cost | ☐ Installed ☐ Error | |
| account_credit_control | ☐ Installed ☐ Error | OCA module |
| partner_credit_limit | ☐ Installed ☐ Error | OCA module |
| base_tier_validation | ☐ Installed ☐ Error | OCA module |
| sd_bd_vat | ☐ Installed ☐ Error | |
| sd_mobile_sales | ☐ Installed ☐ Error | |

## Business Function Tests

| Function | Status | Notes |
|----------|--------|-------|
| Sales Order creation | ☐ Pass ☐ Fail | |
| Purchase Order creation | ☐ Pass ☐ Fail | |
| Inventory adjustment | ☐ Pass ☐ Fail | |
| LC creation | ☐ Pass ☐ Fail | |
| Landing cost calculation | ☐ Pass ☐ Fail | |
| Credit check | ☐ Pass ☐ Fail | |
| VAT report generation | ☐ Pass ☐ Fail | |
| Mobile Sales API | ☐ Pass ☐ Fail | |

## User Verification

| User Type | Can Login? | Notes |
|-----------|------------|-------|
| Admin | ☐ Yes ☐ No | |
| Sales Manager | ☐ Yes ☐ No | |
| Finance User | ☐ Yes ☐ No | |
| Warehouse User | ☐ Yes ☐ No | |

## Post-Deployment Actions

- [ ] 24-hour monitoring activated
- [ ] Hyper-care support scheduled
- [ ] Issue tracking configured
- [ ] Retrospective meeting scheduled
- [ ] Go-live communication sent

## Issues Identified

| ID | Description | Severity | Status | Assigned To |
|----|-------------|----------|--------|-------------|
| | | | | |

## Sign-Off

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Verified by | | | |
| Approved by | | | |
```

### 10.3 Incident Report Template

```markdown
# INCIDENT REPORT

**Incident ID:** INC-2026-XXX  
**Date/Time:** ___________  
**Severity:** ☐ Critical ☐ High ☐ Medium ☐ Low  
**Status:** ☐ Open ☐ In Progress ☐ Resolved ☐ Closed  

## Summary

**Title:** ___________  
**Description:** ___________  

## Timeline

| Time | Event | Person |
|------|-------|--------|
| | | |

## Impact

- **Users Affected:** 
- **Business Functions Affected:** 
- **Data Impact:** 
- **Downtime:** 

## Root Cause

**Category:** ☐ Hardware ☐ Software ☐ Network ☐ Database ☐ Configuration ☐ Human Error ☐ External  
**Description:** ___________  

## Resolution

**Actions Taken:** ___________  
**Resolution Time:** ___________  

## Lessons Learned

**What Went Well:** ___________  
**What Could Be Improved:** ___________  
**Preventive Actions:** ___________  

## Sign-Off

| Role | Name | Date |
|------|------|------|
| Reported by | | |
| Resolved by | | |
| Reviewed by | | |
```

### 10.4 Change Request Template

```markdown
# CHANGE REQUEST

**CR ID:** CR-2026-XXX  
**Date:** ___________  
**Requested By:** ___________  
**Priority:** ☐ Critical ☐ High ☐ Medium ☐ Low  

## Change Details

**Title:** ___________  
**Type:** ☐ Feature ☐ Bugfix ☐ Enhancement ☐ Configuration  
**Description:** ___________  

## Business Justification

**Reason:** ___________  
**Expected Benefit:** ___________  
**Risk if Not Implemented:** ___________  

## Technical Details

**Modules Affected:** ___________  
**Database Changes:** ☐ Yes ☐ No  
**API Changes:** ☐ Yes ☐ No  
**Dependencies:** ___________  

## Implementation Plan

**Estimated Effort:** ___________  
**Target Release:** ___________  
**Testing Required:** ___________  
**Rollback Plan:** ___________  

## Approvals

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Requested by | | | |
| Technical Review | | | |
| Business Approval | | | |
| Final Approval | | | |

## Implementation Tracking

| Phase | Planned Date | Actual Date | Status |
|-------|--------------|-------------|--------|
| Development | | | |
| Testing | | | |
| Deployment | | | |
| Verification | | | |
```

---

## Appendix A: Quick Reference

### A.1 Essential Commands Cheat Sheet

```bash
# Quick Deployment Commands
# =========================

# Development
cd /opt/smart-distribution-erp && git pull && docker-compose -f docker-compose.dev.yml up --build -d

# Staging
./scripts/deploy-staging.sh $(git rev-parse --short HEAD)

# Production (WARNING: Use with caution)
./scripts/deploy-production.sh $VERSION

# Emergency Rollback
./scripts/rollback-production.sh $PREVIOUS_VERSION

# Database Backup
docker exec -t odoo_postgres pg_dump -U odoo -h localhost smart_distribution_prod | gzip > backup.sql.gz

# Database Restore
gunzip < backup.sql.gz | docker exec -i odoo_postgres psql -U odoo -d smart_distribution_prod

# Health Check
./scripts/health-check.sh production

# View Logs
docker-compose logs -f --tail=100 odoo

# Restart Services
docker-compose restart odoo

# Clean Docker System
docker system prune -f
docker volume prune -f
```

### A.2 Environment URLs

| Environment | URL | Notes |
|-------------|-----|-------|
| Development | http://localhost:8069 | Local development |
| Staging | https://staging.erp.smartdistributionbd.com | Pre-production testing |
| Production | https://erp.smartdistributionbd.com | Live system |
| Monitoring | https://monitoring.smartdistributionbd.com | Grafana dashboards |
| Logs | https://logs.smartdistributionbd.com | Centralized logging |

### A.3 Document Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Technical Team | Initial version |

---

**Document Control:**
- **Classification:** Internal - Confidential
- **Review Cycle:** Quarterly or after each major deployment
- **Next Review Date:** 2026-05-03
- **Owner:** Technical Team Lead

---

*End of Deployment Runbook (DEPLOY-001)*
