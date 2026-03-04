# Load Testing Specification
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-013-LTS |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Performance Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Load Profiles](#2-load-profiles)
3. [Test Scenarios](#3-test-scenarios)
4. [Test Scripts](#4-test-scripts)
5. [Execution Plan](#5-execution-plan)
6. [Expected Results](#6-expected-results)

---

## 1. Introduction

### 1.1 Purpose

This document specifies load testing requirements to validate system performance under expected and peak load conditions.

### 1.2 Load Testing Objectives

- Validate system handles expected concurrent users
- Identify performance bottlenecks
- Establish baseline performance metrics
- Verify scaling capabilities

---

## 2. Load Profiles

### 2.1 User Load Profiles

| Profile | Users | Think Time | Transaction Mix |
|---------|-------|------------|-----------------|
| Browser | 70% | 5-15s | Browse: 80%, Purchase: 20% |
| Shopper | 20% | 3-8s | Browse: 50%, Purchase: 50% |
| API Consumer | 10% | 1-3s | API calls: 100% |

### 2.2 Load Levels

| Level | Concurrent Users | Target RPS | Duration |
|-------|------------------|------------|----------|
| Normal | 100 | 200 | 30 min |
| Expected | 250 | 500 | 30 min |
| Peak | 500 | 1000 | 15 min |
| Stress | 1000 | 2000 | 10 min |

---

## 3. Test Scenarios

### 3.1 Homepage Load Test

```javascript
// load-tests/homepage-load.js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '5m', target: 100 },   // Normal load
    { duration: '10m', target: 250 },  // Expected load
    { duration: '10m', target: 500 },  // Peak load
    { duration: '5m', target: 0 },     // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<2500'],
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  const response = http.get('https://shop.smartdistributionbd.com');
  
  check(response, {
    'status is 200': (r) => r.status === 200,
    'response time < 2.5s': (r) => r.timings.duration < 2500,
  });

  sleep(Math.random() * 10 + 5); // 5-15s think time
}
```

### 3.2 Shopping Journey Load Test

```javascript
// load-tests/shopping-journey.js
import http from 'k6/http';
import { check, group, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '5m', target: 50 },
    { duration: '15m', target: 100 },
    { duration: '5m', target: 0 },
  ],
};

export default function () {
  group('Browse Category', () => {
    const res = http.get('https://shop.smartdistributionbd.com/category/baby-care');
    check(res, { 'category loaded': (r) => r.status === 200 });
    sleep(3);
  });

  group('View Product', () => {
    const res = http.get('https://shop.smartdistributionbd.com/products/nannys-baby-wipes');
    check(res, { 'product loaded': (r) => r.status === 200 });
    sleep(5);
  });

  group('Add to Cart', () => {
    const res = http.post('https://api.smartdistributionbd.com/api/v1/cart/items', {
      product_id: 1,
      quantity: 1,
    });
    check(res, { 'added to cart': (r) => r.status === 201 });
    sleep(2);
  });
}
```

---

## 4. Test Scripts

### 4.1 Mixed Workload Script

```javascript
// load-tests/mixed-workload.js
import http from 'k6/http';
import { check, group } from 'k6';
import { Rate } from 'k6/metrics';

const errorRate = new Rate('errors');

export const options = {
  scenarios: {
    browsing: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '5m', target: 70 },
        { duration: '15m', target: 70 },
        { duration: '5m', target: 0 },
      ],
      exec: 'browsingScenario',
    },
    purchasing: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '5m', target: 20 },
        { duration: '15m', target: 20 },
        { duration: '5m', target: 0 },
      ],
      exec: 'purchasingScenario',
    },
  },
};

export function browsingScenario() {
  group('Homepage', () => {
    const res = http.get('https://shop.smartdistributionbd.com');
    check(res, { 'homepage ok': (r) => r.status === 200 }) || errorRate.add(1);
  });

  group('Category Browse', () => {
    const res = http.get('https://shop.smartdistributionbd.com/category/all');
    check(res, { 'category ok': (r) => r.status === 200 }) || errorRate.add(1);
  });
}

export function purchasingScenario() {
  group('Complete Purchase', () => {
    // Add to cart
    let res = http.post('https://api.smartdistributionbd.com/api/v1/cart/items', {
      product_id: 1,
      quantity: 2,
    });
    check(res, { 'cart ok': (r) => r.status === 201 }) || errorRate.add(1);

    // Checkout
    res = http.post('https://api.smartdistributionbd.com/api/v1/orders', {
      customer_phone: '+8801712345678',
      items: [{ product_id: 1, quantity: 2 }],
      payment_method: 'cod',
    });
    check(res, { 'order ok': (r) => r.status === 201 }) || errorRate.add(1);
  });
}
```

---

## 5. Execution Plan

### 5.1 Schedule

| Test | Date | Time | Duration |
|------|------|------|----------|
| Baseline | Week 1 | 02:00 AM | 1 hour |
| Normal Load | Week 2 | 02:00 AM | 1.5 hours |
| Peak Load | Week 2 | 10:00 PM | 1 hour |
| Stress Test | Week 3 | 02:00 AM | 45 min |

### 5.2 Execution Checklist

- [ ] Database seeded with test data
- [ ] Monitoring dashboards ready
- [ ] Load generators configured
- [ ] Stakeholders notified
- [ ] Rollback plan prepared

---

## 6. Expected Results

### 6.1 Success Criteria

| Metric | Normal Load | Peak Load |
|--------|-------------|-----------|
| P95 Response | <2s | <3s |
| Error Rate | <0.5% | <1% |
| CPU Usage | <60% | <80% |
| Throughput | >200 RPS | >500 RPS |

---

**End of Load Testing Specification Document**
