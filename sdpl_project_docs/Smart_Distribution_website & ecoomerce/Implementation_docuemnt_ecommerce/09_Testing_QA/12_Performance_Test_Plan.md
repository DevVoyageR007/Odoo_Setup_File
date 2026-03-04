# Performance Test Plan
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-012-PTP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Performance Engineer / QA Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Performance Objectives](#2-performance-objectives)
3. [Test Scenarios](#3-test-scenarios)
4. [Test Data Requirements](#4-test-data-requirements)
5. [Test Environment](#5-test-environment)
6. [Test Execution](#6-test-execution)
7. [Monitoring and Metrics](#7-monitoring-and-metrics)
8. [Success Criteria](#8-success-criteria)

---

## 1. Introduction

### 1.1 Purpose

This document outlines the performance testing strategy for the Smart Distribution E-Commerce platform to ensure it meets specified performance requirements under expected and peak load conditions.

### 1.2 Scope

- Page load performance
- API response times
- Database query performance
- Concurrent user handling
- Resource utilization

### 1.3 Performance Testing Types

| Type | Purpose | Frequency |
|------|---------|-----------|
| Load Testing | Expected load validation | Per release |
| Stress Testing | Breaking point identification | Major releases |
| Endurance Testing | Memory leak detection | Monthly |
| Spike Testing | Sudden traffic handling | Pre-campaign |
| Scalability Testing | Capacity planning | Quarterly |

---

## 2. Performance Objectives

### 2.1 Response Time Targets

| Metric | Target (P50) | Target (P95) | Target (P99) |
|--------|--------------|--------------|--------------|
| Homepage Load | <1.5s | <2.5s | <3.0s |
| Product Page Load | <1.5s | <2.5s | <3.0s |
| API Response | <300ms | <800ms | <1.5s |
| Checkout Completion | <3s | <5s | <8s |
| Search Results | <500ms | <1.5s | <2.5s |
| Cart Operations | <200ms | <500ms | <1s |

### 2.2 Throughput Targets

| Metric | Target |
|--------|--------|
| Concurrent Users | 500+ |
| Requests/Second | 1000+ |
| Orders/Hour | 300+ |
| Page Views/Second | 500+ |

### 2.3 Resource Utilization Targets

| Resource | Normal Load | Peak Load |
|----------|-------------|-----------|
| CPU Usage | <60% | <80% |
| Memory Usage | <70% | <85% |
| Database CPU | <50% | <70% |
| Network I/O | <50% capacity | <70% capacity |

---

## 3. Test Scenarios

### 3.1 Homepage Load Test

```javascript
// performance/scenarios/homepage-load.js
import http from 'k6/http';
import { check, group, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '2m', target: 50 },   // Ramp up
    { duration: '5m', target: 50 },   // Steady state
    { duration: '2m', target: 100 },  // Ramp up
    { duration: '5m', target: 100 },  // Steady state
    { duration: '2m', target: 200 },  // Peak load
    { duration: '5m', target: 200 },  // Sustained peak
    { duration: '2m', target: 0 },    // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<2500'],
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  group('Homepage Load', () => {
    const response = http.get('https://shop.smartdistributionbd.com');
    
    check(response, {
      'homepage status is 200': (r) => r.status === 200,
      'homepage loads within 2.5s (P95)': (r) => r.timings.duration < 2500,
      'homepage content is valid': (r) => r.body.includes('Smart Distribution'),
      'TTFP is acceptable': (r) => r.timings.waiting < 800,
    });
  });

  sleep(2); // Think time between requests
}
```

### 3.2 E-Commerce Transaction Flow

```javascript
// performance/scenarios/transaction-flow.js
import http from 'k6/http';
import { check, group, sleep } from 'k6';

export const options = {
  scenarios: {
    browse: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '5m', target: 100 },
        { duration: '10m', target: 100 },
        { duration: '5m', target: 0 },
      ],
      gracefulRampDown: '30s',
      exec: 'browseFlow',
    },
    purchase: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '5m', target: 20 },
        { duration: '10m', target: 20 },
        { duration: '5m', target: 0 },
      ],
      gracefulRampDown: '30s',
      exec: 'purchaseFlow',
    },
  },
};

export function browseFlow() {
  group('Browse Products', () => {
    // Homepage
    let response = http.get('https://shop.smartdistributionbd.com');
    check(response, {
      'homepage loaded': (r) => r.status === 200,
    });
    sleep(2);

    // Category page
    response = http.get('https://shop.smartdistributionbd.com/category/baby-care');
    check(response, {
      'category loaded': (r) => r.status === 200,
    });
    sleep(3);

    // Product detail
    response = http.get('https://shop.smartdistributionbd.com/products/nannys-baby-wipes');
    check(response, {
      'product loaded': (r) => r.status === 200,
    });
    sleep(5);
  });
}

export function purchaseFlow() {
  group('Complete Purchase', () => {
    // Add to cart
    let response = http.post('https://api.smartdistributionbd.com/api/v1/cart/items', {
      product_id: 1,
      quantity: 2,
    });
    check(response, {
      'added to cart': (r) => r.status === 201,
    });

    // View cart
    response = http.get('https://api.smartdistributionbd.com/api/v1/cart');
    check(response, {
      'cart loaded': (r) => r.status === 200,
    });

    // Checkout
    response = http.post('https://api.smartdistributionbd.com/api/v1/orders', {
      customer_phone: '+8801712345678',
      items: [{ product_id: 1, quantity: 2 }],
      shipping_address: { city: 'Dhaka', area: 'Dhanmondi' },
      payment_method: 'cod',
    });
    check(response, {
      'order created': (r) => r.status === 201,
      'order created within 3s': (r) => r.timings.duration < 3000,
    });
  });
}
```

### 3.3 API Load Test

```javascript
// performance/scenarios/api-load.js
import http from 'k6/http';
import { check, group } from 'k6';

export const options = {
  stages: [
    { duration: '2m', target: 100 },   // 100 concurrent API users
    { duration: '5m', target: 200 },   // 200 concurrent API users
    { duration: '5m', target: 300 },   // 300 concurrent API users
    { duration: '2m', target: 0 },
  ],
  thresholds: {
    'http_req_duration{api:products}': ['p(95)<800'],
    'http_req_duration{api:orders}': ['p(95)<1500'],
    'http_req_failed': ['rate<0.005'],
  },
};

export default function () {
  const params = {
    headers: {
      'Content-Type': 'application/json',
    },
    tags: { api: 'products' },
  };

  group('Product API Load', () => {
    // List products
    let response = http.get(
      'https://api.smartdistributionbd.com/api/v1/products?limit=20',
      params
    );
    check(response, {
      'products list status 200': (r) => r.status === 200,
      'products list response time < 800ms': (r) => r.timings.duration < 800,
    });

    // Search products
    response = http.get(
      'https://api.smartdistributionbd.com/api/v1/products?search=baby',
      params
    );
    check(response, {
      'search status 200': (r) => r.status === 200,
      'search response time < 500ms': (r) => r.timings.duration < 500,
    });
  });
}
```

---

## 4. Test Data Requirements

### 4.1 Data Volume

| Test Type | Products | Users | Orders | Cart Items |
|-----------|----------|-------|--------|------------|
| Normal Load | 190 | 10,000 | 50,000 | 5,000 |
| Peak Load | 190 | 50,000 | 200,000 | 20,000 |
| Stress Test | 500 | 100,000 | 500,000 | 50,000 |

### 4.2 Data Generation Script

```python
# performance/data/generate_test_data.py
import json
import random
from faker import Faker

fake = Faker()

def generate_products(count=190):
    """Generate product catalog"""
    categories = ['Baby Care', 'Adult Care', 'Household', 'Food', 'Oral Care']
    products = []
    
    for i in range(count):
        products.append({
            'id': i + 1,
            'name': fake.product_name(),
            'category': random.choice(categories),
            'price': random.randint(50, 5000),
            'stock': random.randint(0, 1000),
        })
    
    return products

def generate_users(count=10000):
    """Generate user accounts"""
    users = []
    
    for i in range(count):
        users.append({
            'id': i + 1,
            'phone': f'+8801{random.randint(100000000, 999999999)}',
            'name': fake.name(),
            'address': fake.address(),
        })
    
    return users

def generate_orders(users, products, count=50000):
    """Generate order history"""
    orders = []
    
    for i in range(count):
        customer = random.choice(users)
        order_products = random.sample(products, random.randint(1, 5))
        
        orders.append({
            'id': f'SO-2026-{i+1:05d}',
            'customer_id': customer['id'],
            'items': [
                {'product_id': p['id'], 'quantity': random.randint(1, 3)}
                for p in order_products
            ],
            'total': sum(p['price'] * random.randint(1, 3) for p in order_products),
            'status': random.choice(['completed', 'processing', 'shipped']),
        })
    
    return orders

if __name__ == '__main__':
    products = generate_products()
    users = generate_users()
    orders = generate_orders(users, products)
    
    with open('performance/data/test_data.json', 'w') as f:
        json.dump({
            'products': products,
            'users': users,
            'orders': orders,
        }, f)
```

---

## 5. Test Environment

### 5.1 Infrastructure

| Component | Specification | Quantity |
|-----------|--------------|----------|
| Application Server | 4 vCPU, 8GB RAM | 2 |
| Database Server | 4 vCPU, 8GB RAM | 1 |
| Load Generator | 4 vCPU, 8GB RAM | 2 |
| Redis Cache | 2 vCPU, 4GB RAM | 1 |

### 5.2 Network Configuration

- Bandwidth: 1 Gbps
- Latency: <10ms (internal)
- Geographic Distribution: Dhaka-based

---

## 6. Test Execution

### 6.1 Execution Schedule

| Phase | Duration | Users | Purpose |
|-------|----------|-------|---------|
| Warm-up | 5 min | 0→50 | System stabilization |
| Steady State | 15 min | 50 | Baseline measurement |
| Ramp-up | 10 min | 50→200 | Capacity testing |
| Peak Load | 15 min | 200 | Peak performance |
| Ramp-down | 5 min | 200→0 | Recovery testing |

### 6.2 Execution Commands

```bash
# Run load test
k6 run --out influxdb=http://localhost:8086/k6 performance/scenarios/homepage-load.js

# Run with custom environment
k6 run -e BASE_URL=https://staging.smartdistributionbd.com performance/scenarios/transaction-flow.js

# Run with specific VUs and duration
k6 run --vus 100 --duration 10m performance/scenarios/api-load.js

# Run with output to JSON
k6 run --out json=results.json performance/scenarios/homepage-load.js
```

---

## 7. Monitoring and Metrics

### 7.1 Key Metrics to Monitor

| Category | Metric | Tool |
|----------|--------|------|
| Application | Response Time | k6, APM |
| Application | Throughput | k6, APM |
| Application | Error Rate | k6, Sentry |
| Infrastructure | CPU Usage | Grafana, CloudWatch |
| Infrastructure | Memory Usage | Grafana, CloudWatch |
| Infrastructure | Disk I/O | Grafana, CloudWatch |
| Database | Query Time | pg_stat_statements |
| Database | Connection Count | PostgreSQL monitoring |
| Network | Bandwidth | Network monitoring |

### 7.2 Dashboard Configuration

```yaml
# grafana/dashboards/performance.json
{
  "dashboard": {
    "title": "Performance Test Dashboard",
    "panels": [
      {
        "title": "Response Time",
        "targets": [
          {
            "expr": "http_req_duration{quantile=\"0.95\"}",
            "legendFormat": "P95"
          }
        ]
      },
      {
        "title": "Requests Per Second",
        "targets": [
          {
            "expr": "rate(http_reqs[1m])",
            "legendFormat": "RPS"
          }
        ]
      },
      {
        "title": "Error Rate",
        "targets": [
          {
            "expr": "rate(http_req_failed[1m])",
            "legendFormat": "Errors/sec"
          }
        ]
      }
    ]
  }
}
```

---

## 8. Success Criteria

### 8.1 Pass Criteria

| Criterion | Threshold | Measurement |
|-----------|-----------|-------------|
| P95 Response Time | <2.5s | k6 metrics |
| Error Rate | <1% | k6 metrics |
| CPU Utilization | <80% | Infrastructure monitoring |
| Memory Utilization | <85% | Infrastructure monitoring |
| Database Connections | <100 | PostgreSQL metrics |
| Cache Hit Rate | >90% | Redis metrics |

### 8.2 Report Template

```markdown
# Performance Test Report

## Test Information
- Date: [Date]
- Scenario: [Scenario Name]
- Duration: [Duration]
- Concurrent Users: [VUs]

## Results Summary
- Total Requests: [Number]
- Failed Requests: [Number]
- Average Response Time: [Time]
- P95 Response Time: [Time]
- Throughput: [RPS]

## Detailed Metrics
### Response Time Distribution
- P50: [Time]
- P75: [Time]
- P95: [Time]
- P99: [Time]

### Resource Utilization
- CPU: [Percentage]
- Memory: [Percentage]
- Database CPU: [Percentage]

## Pass/Fail Status
[PASS/FAIL]

## Recommendations
[If any]
```

---

**End of Performance Test Plan Document**
