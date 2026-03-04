# Test Environment Setup Guide
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-004-TESG |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | DevOps Engineer / QA Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Overview](#1-overview)
2. [Environment Architecture](#2-environment-architecture)
3. [Local Development Environment](#3-local-development-environment)
4. [CI/CD Test Environment](#4-cicd-test-environment)
5. [Staging Environment](#5-staging-environment)
6. [Performance Test Environment](#6-performance-test-environment)
7. [Mock Services Setup](#7-mock-services-setup)
8. [Test Data Setup](#8-test-data-setup)
9. [Environment Validation](#9-environment-validation)
10. [Troubleshooting](#10-troubleshooting)

---

## 1. Overview

### 1.1 Purpose

This guide provides step-by-step instructions for setting up test environments for the Smart Distribution E-Commerce platform. It covers local development, CI/CD, staging, and performance testing environments.

### 1.2 Environment Types

| Environment | Purpose | Data Persistence | External APIs |
|-------------|---------|------------------|---------------|
| **Local/Dev** | Developer unit testing | Ephemeral | Mocked |
| **CI/CD** | Automated test execution | Ephemeral | Mocked/Sandbox |
| **Test/SIT** | Integration testing | Refreshed weekly | Sandbox |
| **Staging** | System/UAT testing | Production-like | Sandbox |
| **Performance** | Load/stress testing | Generated | Simulated |

---

## 2. Environment Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      TEST ENVIRONMENT ARCHITECTURE               │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Frontend (Next.js)                     │  │
│  │                   localhost:3000                          │  │
│  └──────────────────────┬───────────────────────────────────┘  │
│                         │                                        │
│                         ▼                                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              Backend API (Odoo/Python)                    │  │
│  │                   localhost:8069                          │  │
│  └──────────────────────┬───────────────────────────────────┘  │
│                         │                                        │
│          ┌──────────────┼──────────────┐                        │
│          │              │              │                        │
│          ▼              ▼              ▼                        │
│  ┌──────────┐  ┌──────────────┐  ┌──────────┐                  │
│  │PostgreSQL│  │    Redis     │  │  Celery  │                  │
│  │  port    │  │   port       │  │  Worker  │                  │
│  │  5432    │  │   6379       │  │          │                  │
│  └──────────┘  └──────────────┘  └──────────┘                  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                  Mock Services                           │  │
│  │  • SSLCommerz Mock    (port 8081)                        │  │
│  │  • bKash Mock         (port 8082)                        │  │
│  │  • Pathao Mock        (port 8083)                        │  │
│  │  • Foodpanda Mock     (port 8084)                        │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Port Configuration

| Service | Local Port | CI Port | Staging Port |
|---------|-----------|---------|--------------|
| Next.js Frontend | 3000 | 3000 | 80/443 |
| Odoo Backend | 8069 | 8069 | 80/443 |
| PostgreSQL | 5432 | 5432 | 5432 |
| Redis | 6379 | 6379 | 6379 |
| WireMock | 8081-8084 | 8081-8084 | - |
| pgAdmin | 5050 | - | - |

---

## 3. Local Development Environment

### 3.1 Prerequisites

```bash
# Required software versions
Docker >= 24.0
Docker Compose >= 2.20
Node.js >= 18.17
Python >= 3.11
Git >= 2.40
```

### 3.2 Repository Setup

```bash
# Clone repositories
git clone https://github.com/smartdistribution/ecommerce-frontend.git
git clone https://github.com/smartdistribution/ecommerce-backend.git

# Create project structure
mkdir -p smart-distribution-tests
cd smart-distribution-tests
```

### 3.3 Docker Compose Setup

Create `docker-compose.test.yml`:

```yaml
version: '3.8'

services:
  # PostgreSQL Database
  postgres:
    image: postgres:15.6
    container_name: sd-test-postgres
    environment:
      POSTGRES_DB: smart_distribution_test
      POSTGRES_USER: odoo_test
      POSTGRES_PASSWORD: test_password_123
    ports:
      - "5432:5432"
    volumes:
      - postgres_test_data:/var/lib/postgresql/data
      - ./init-scripts:/docker-entrypoint-initdb.d
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo_test"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis Cache & Queue
  redis:
    image: redis:7.2-alpine
    container_name: sd-test-redis
    ports:
      - "6379:6379"
    command: redis-server --appendonly yes
    volumes:
      - redis_test_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Odoo Backend
  odoo:
    image: odoo:19.0
    container_name: sd-test-odoo
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    environment:
      HOST: postgres
      USER: odoo_test
      PASSWORD: test_password_123
      REDIS_HOST: redis
    ports:
      - "8069:8069"
    volumes:
      - ./custom_addons:/mnt/extra-addons
      - ./odoo-test.conf:/etc/odoo/odoo.conf
    command: ["odoo", "--dev", "all", "--test-enable"]

  # Mock Payment Gateway (SSLCommerz)
  mock-sslcommerz:
    image: wiremock/wiremock:3.3.1
    container_name: sd-mock-sslcommerz
    ports:
      - "8081:8080"
    volumes:
      - ./mocks/sslcommerz:/home/wiremock
    command: ["--verbose", "--global-response-templating"]

  # Mock bKash
  mock-bkash:
    image: wiremock/wiremock:3.3.1
    container_name: sd-mock-bkash
    ports:
      - "8082:8080"
    volumes:
      - ./mocks/bkash:/home/wiremock
    command: ["--verbose"]

  # Mock Pathao Courier
  mock-pathao:
    image: wiremock/wiremock:3.3.1
    container_name: sd-mock-pathao
    ports:
      - "8083:8080"
    volumes:
      - ./mocks/pathao:/home/wiremock

  # Mock Foodpanda
  mock-foodpanda:
    image: wiremock/wiremock:3.3.1
    container_name: sd-mock-foodpanda
    ports:
      - "8084:8080"
    volumes:
      - ./mocks/foodpanda:/home/wiremock

  # pgAdmin (optional)
  pgadmin:
    image: dpage/pgadmin4:8.0
    container_name: sd-test-pgadmin
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@test.com
      PGADMIN_DEFAULT_PASSWORD: admin123
    ports:
      - "5050:80"
    depends_on:
      - postgres

volumes:
  postgres_test_data:
  redis_test_data:
```

### 3.4 Starting the Environment

```bash
# Start all services
docker-compose -f docker-compose.test.yml up -d

# Check service status
docker-compose -f docker-compose.test.yml ps

# View logs
docker-compose -f docker-compose.test.yml logs -f odoo

# Stop environment
docker-compose -f docker-compose.test.yml down

# Stop and remove volumes (clean slate)
docker-compose -f docker-compose.test.yml down -v
```

### 3.5 Odoo Configuration

Create `odoo-test.conf`:

```ini
[options]
addons_path = /mnt/extra-addons
data_dir = /var/lib/odoo
; Database configuration
db_host = postgres
db_port = 5432
db_user = odoo_test
db_password = test_password_123
db_name = smart_distribution_test
; Test configuration
test_enable = True
test_tags = /sd_ecommerce_website,/sd_marketplace_integration
; Logging
log_level = debug
logfile = /var/log/odoo/odoo.log
; Performance
workers = 0
max_cron_threads = 1
; Redis for sessions and caching
redis_host = redis
redis_port = 6379
redis_db = 0
```

---

## 4. CI/CD Test Environment

### 4.1 GitHub Actions Configuration

Create `.github/workflows/test.yml`:

```yaml
name: Test Suite

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  # Backend Unit Tests
  backend-unit-tests:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:15.6
        env:
          POSTGRES_DB: smart_distribution_test
          POSTGRES_USER: odoo_test
          POSTGRES_PASSWORD: test_password
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
      redis:
        image: redis:7.2-alpine
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 6379:6379

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov pytest-asyncio

      - name: Run unit tests
        run: |
          pytest tests/unit \
            --cov=custom_addons \
            --cov-report=xml \
            --cov-report=html \
            -v
        env:
          DB_HOST: localhost
          DB_PORT: 5432
          DB_NAME: smart_distribution_test
          DB_USER: odoo_test
          DB_PASSWORD: test_password
          REDIS_HOST: localhost
          REDIS_PORT: 6379

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          files: ./coverage.xml
          flags: backend
          name: backend-coverage

  # Frontend Unit Tests
  frontend-unit-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Run tests
        run: npm test -- --coverage --watchAll=false

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          directory: ./coverage
          flags: frontend
          name: frontend-coverage

  # Integration Tests
  integration-tests:
    runs-on: ubuntu-latest
    needs: [backend-unit-tests, frontend-unit-tests]
    services:
      postgres:
        image: postgres:15.6
        env:
          POSTGRES_DB: smart_distribution_test
          POSTGRES_USER: odoo_test
          POSTGRES_PASSWORD: test_password
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

    steps:
      - uses: actions/checkout@v4

      - name: Start mock services
        run: |
          docker run -d -p 8081:8080 \
            -v $PWD/mocks/sslcommerz:/home/wiremock \
            wiremock/wiremock:3.3.1
          docker run -d -p 8082:8080 \
            -v $PWD/mocks/bkash:/home/wiremock \
            wiremock/wiremock:3.3.1

      - name: Run integration tests
        run: |
          pytest tests/integration -v --tb=short
        env:
          API_BASE_URL: http://localhost:8069
          MOCK_SSLCOMMERZ_URL: http://localhost:8081
          MOCK_BKASH_URL: http://localhost:8082

  # E2E Tests
  e2e-tests:
    runs-on: ubuntu-latest
    needs: integration-tests
    steps:
      - uses: actions/checkout@v4

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'

      - name: Install dependencies
        run: npm ci

      - name: Install Playwright
        run: |
          npx playwright install --with-deps

      - name: Start application
        run: |
          docker-compose -f docker-compose.test.yml up -d
          sleep 30  # Wait for services

      - name: Run E2E tests
        run: npx playwright test
        env:
          BASE_URL: http://localhost:3000
          API_URL: http://localhost:8069

      - name: Upload Playwright report
        uses: actions/upload-artifact@v3
        if: always()
        with:
          name: playwright-report
          path: playwright-report/
          retention-days: 30
```

---

## 5. Staging Environment

### 5.1 Staging Setup

```bash
# Staging environment should mirror production
# but use sandbox APIs

# Create staging namespace (Kubernetes)
kubectl create namespace staging

# Apply staging configurations
kubectl apply -f k8s/staging/ -n staging

# Verify deployment
kubectl get pods -n staging
```

### 5.2 Staging Configuration

```yaml
# k8s/staging/configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: sd-ecommerce-config
data:
  # Use sandbox URLs
  SSLCOMMERZ_BASE_URL: "https://sandbox.sslcommerz.com"
  BKASH_BASE_URL: "https://tokenized.sandbox.bka.sh"
  PATHAO_BASE_URL: "https://api-hermes.pathao.com"
  
  # Feature flags
  ENABLE_PAYMENT: "true"
  ENABLE_SMS: "false"  # Disable in staging
  DEBUG: "true"
  
  # Database
  DB_HOST: "postgres-staging"
  DB_NAME: "smart_distribution_staging"
```

---

## 6. Performance Test Environment

### 6.1 Performance Environment Specs

| Component | Specification | Purpose |
|-----------|--------------|---------|
| Application Server | 4 vCPU, 8GB RAM | Simulate production load |
| Database | 4 vCPU, 8GB RAM | Handle concurrent queries |
| Load Generator | 2 vCPU, 4GB RAM | Run k6 tests |
| Network | 1 Gbps | Simulate real conditions |

### 6.2 k6 Test Setup

```bash
# Install k6
# macOS
brew install k6

# Linux
docker pull grafana/k6

# Run performance test
k6 run --out influxdb=http://localhost:8086/k6 performance/load-test.js
```

### 6.3 Monitoring Stack

```yaml
# docker-compose.monitoring.yml
version: '3.8'
services:
  influxdb:
    image: influxdb:1.8
    ports:
      - "8086:8086"
    environment:
      INFLUXDB_DB: k6

  grafana:
    image: grafana/grafana:10.0
    ports:
      - "3000:3000"
    volumes:
      - ./grafana/dashboards:/var/lib/grafana/dashboards
      - ./grafana/provisioning:/etc/grafana/provisioning
```

---

## 7. Mock Services Setup

### 7.1 WireMock Configuration

#### SSLCommerz Mock

Create `mocks/sslcommerz/mappings/payment-init.json`:

```json
{
  "request": {
    "method": "POST",
    "url": "/gwprocess/v4/api.php",
    "bodyPatterns": [
      {
        "matchesJsonPath": "$..store_id"
      }
    ]
  },
  "response": {
    "status": 200,
    "headers": {
      "Content-Type": "application/json"
    },
    "jsonBody": {
      "status": "SUCCESS",
      "sessionkey": "{{randomValue length=32 type='ALPHANUMERIC'}}",
      "GatewayPageURL": "http://localhost:8081/pay/{{request.requestLine.pathSegments.[2]}}"
    }
  }
}
```

Create `mocks/sslcommerz/mappings/payment-validate.json`:

```json
{
  "request": {
    "method": "GET",
    "urlPattern": "/validator/api/validationserverAPI.php.*"
  },
  "response": {
    "status": 200,
    "jsonBody": {
      "status": "VALID",
      "tran_id": "{{request.query.tran_id}}",
      "val_id": "{{randomValue length=20}}",
      "amount": "2500.00",
      "card_type": "VISA",
      "store_amount": "2425.00",
      "currency": "BDT"
    }
  }
}
```

#### bKash Mock

Create `mocks/bkash/mappings/create-payment.json`:

```json
{
  "request": {
    "method": "POST",
    "url": "/v1.2.0-beta/payment/create",
    "headers": {
      "Authorization": {
        "contains": "Bearer"
      }
    }
  },
  "response": {
    "status": 200,
    "jsonBody": {
      "paymentID": "{{randomValue length=16 type='ALPHANUMERIC'}}",
      "createTime": "{{now format='yyyy-MM-dd HH:mm:ss'}}",
      "transactionStatus": "Initiated",
      "bkashURL": "http://localhost:8082/checkout/{{randomValue length=10}}"
    }
  }
}
```

### 7.2 Mock Service Management

```bash
# Start all mocks
docker-compose up -d mock-sslcommerz mock-bkash mock-pathao mock-foodpanda

# Add new mock endpoint
curl -X POST http://localhost:8081/__admin/mappings \
  -H "Content-Type: application/json" \
  -d '{
    "request": { "urlPattern": "/api/test" },
    "response": { "status": 200, "body": "OK" }
  }'

# Reset mocks to defaults
curl -X POST http://localhost:8081/__admin/reset

# View mock requests
curl http://localhost:8081/__admin/requests
```

---

## 8. Test Data Setup

### 8.1 Database Initialization

Create `init-scripts/01-init-test-data.sql`:

```sql
-- Create test schema
CREATE SCHEMA IF NOT EXISTS test_data;

-- Insert test products
INSERT INTO product_template (id, name, default_code, list_price, type, sale_ok, website_published) VALUES
(1, 'Nannys Baby Wipes 80pcs', 'NANNY-WIPES-80', 250.00, 'product', true, true),
(2, 'SmartCare Adult Diapers L', 'SC-ADULT-L', 450.00, 'product', true, true),
(3, 'Ermani Air Freshener Rose', 'ERMANI-AF-ROSE', 180.00, 'product', true, true),
(4, 'MOUSSY Malt Drink 250ml', 'MOUSSY-250', 120.00, 'product', true, true),
(5, 'Formula Toothpaste 100g', 'FORMULA-TP-100', 95.00, 'product', true, true);

-- Insert test customers
INSERT INTO res_partner (id, name, phone, email, customer_rank) VALUES
(1, 'Test Customer One', '+8801711111111', 'test1@example.com', 1),
(2, 'Test Customer Two', '+8801722222222', 'test2@example.com', 1),
(3, 'VIP Customer', '+8801733333333', 'vip@example.com', 5);

-- Insert test inventory
INSERT INTO stock_quant (product_id, location_id, quantity, reserved_quantity) VALUES
(1, 8, 500, 0),
(2, 8, 200, 0),
(3, 8, 300, 0),
(4, 8, 1000, 0),
(5, 8, 800, 0);

-- Create test user
INSERT INTO res_users (id, login, password, partner_id, active) VALUES
(99, 'test_admin', CRYPT('test123', GEN_SALT('bf')), 1, true);

-- Assign admin group
INSERT INTO res_groups_users_rel (uid, gid) VALUES
(99, 1);  -- Administration/Settings group
```

### 8.2 Test Fixtures

Create `tests/fixtures/products.json`:

```json
{
  "products": [
    {
      "id": 1,
      "name": "Nannys Baby Wipes",
      "sku": "NANNY-WIPES-80",
      "price": 250,
      "stock": 500,
      "categories": ["Baby Care", "Wipes"],
      "images": ["/products/wipes-1.jpg", "/products/wipes-2.jpg"],
      "description": "Premium quality baby wipes",
      "weight": 0.5,
      "active": true
    }
  ],
  "categories": [
    {
      "id": 1,
      "name": "Baby Care",
      "slug": "baby-care",
      "parent_id": null
    }
  ],
  "customers": [
    {
      "id": 1,
      "name": "Test Customer",
      "phone": "+8801712345678",
      "email": "test@example.com",
      "addresses": [
        {
          "type": "shipping",
          "street": "House 12, Road 5",
          "area": "Dhanmondi",
          "city": "Dhaka",
          "postal_code": "1205"
        }
      ]
    }
  ]
}
```

---

## 9. Environment Validation

### 9.1 Health Check Script

Create `scripts/health-check.sh`:

```bash
#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "================================"
echo "Test Environment Health Check"
echo "================================"

# Check PostgreSQL
if pg_isready -h localhost -p 5432 -U odoo_test > /dev/null 2>&1; then
    echo -e "${GREEN}✓${NC} PostgreSQL is running"
else
    echo -e "${RED}✗${NC} PostgreSQL is NOT running"
fi

# Check Redis
if redis-cli -h localhost -p 6379 ping > /dev/null 2>&1; then
    echo -e "${GREEN}✓${NC} Redis is running"
else
    echo -e "${RED}✗${NC} Redis is NOT running"
fi

# Check Odoo
if curl -s http://localhost:8069/web/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓${NC} Odoo is running"
else
    echo -e "${RED}✗${NC} Odoo is NOT running"
fi

# Check Mock Services
check_mock() {
    local name=$1
    local port=$2
    if curl -s http://localhost:$port/__admin/health > /dev/null 2>&1; then
        echo -e "${GREEN}✓${NC} $name mock is running (port $port)"
    else
        echo -e "${RED}✗${NC} $name mock is NOT running (port $port)"
    fi
}

check_mock "SSLCommerz" 8081
check_mock "bKash" 8082
check_mock "Pathao" 8083
check_mock "Foodpanda" 8084

echo "================================"
```

### 9.2 Environment Readiness Checklist

| Check | Command/Method | Expected Result |
|-------|---------------|-----------------|
| Docker running | `docker ps` | All containers up |
| PostgreSQL accessible | `pg_isready` | "accepting connections" |
| Redis accessible | `redis-cli ping` | "PONG" |
| Odoo responding | `curl localhost:8069/web/health` | HTTP 200 |
| API responding | `curl localhost:8069/api/v1/health` | JSON with status |
| Mocks responding | `curl localhost:8081/__admin/health` | HTTP 200 |
| Frontend building | `npm run build` | Build success |
| Tests running | `pytest` | No import errors |

---

## 10. Troubleshooting

### 10.1 Common Issues

#### Issue: PostgreSQL connection refused

```bash
# Check if container is running
docker ps | grep postgres

# Check logs
docker logs sd-test-postgres

# Reset database
docker-compose down -v
docker-compose up -d postgres
```

#### Issue: Odoo fails to start

```bash
# Check logs
docker logs sd-test-odoo

# Common fixes
# 1. Database not initialized
# 2. Missing addons path
# 3. Permission issues

# Rebuild with verbose output
docker-compose up odoo
```

#### Issue: Mock service not responding

```bash
# Check WireMock logs
docker logs sd-mock-sslcommerz

# Verify mappings are loaded
curl http://localhost:8081/__admin/mappings

# Reset and reload
curl -X POST http://localhost:8081/__admin/reset
```

### 10.2 Debug Mode

```bash
# Enable verbose logging
export DEBUG=1
export LOG_LEVEL=debug

# Run tests with verbose output
pytest -vvs --tb=long

# Frontend debug mode
npm run test:debug
```

---

**End of Test Environment Setup Guide**
