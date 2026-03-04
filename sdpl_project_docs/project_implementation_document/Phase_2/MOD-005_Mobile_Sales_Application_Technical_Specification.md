                'error': {'code': 'ORDER_CREATION_FAILED', 'message': str(e)}
            }
        
    def _format_customer(self, customer):
        """Format customer data for API response"""
        return {
            'id': customer.id,
            'name': customer.name,
            'area_id': customer.area_id.id if customer.area_id else None,
            'area_name': customer.area_id.name if customer.area_id else None,
            'block_id': customer.block_id.id if customer.block_id else None,
            'block_name': customer.block_id.name if customer.block_id else None,
            'phone': customer.phone,
            'mobile': customer.mobile,
            'email': customer.email,
            'address': customer.street,
            'credit_limit': customer.credit_limit,
            'current_outstanding': customer.total_due,
            'payment_terms': customer.property_payment_term_id.name if customer.property_payment_term_id else None,
            'lat': customer.partner_latitude,
            'lng': customer.partner_longitude,
            'is_active': customer.active,
        }
```

### 11.4 External Integrations

#### 11.4.1 SMS Gateway Integration

```python
# integrations/sms_gateway.py
import requests
from odoo import models, fields

class SMSGateway(models.Model):
    _name = 'sms.gateway'
    _description = 'SMS Gateway Configuration'
    
    name = fields.Char('Name', required=True)
    provider = fields.Selection([
        ('twilio', 'Twilio'),
        ('bulksmsbd', 'BulkSMSBD'),
        ('sslwireless', 'SSL Wireless'),
    ], required=True)
    api_key = fields.Char('API Key', required=True)
    api_secret = fields.Char('API Secret')
    sender_id = fields.Char('Sender ID')
    api_url = fields.Char('API URL', required=True)
    is_active = fields.Boolean('Active', default=True)
    
    def send_sms(self, phone, message):
        """Send SMS notification"""
        if self.provider == 'bulksmsbd':
            return self._send_bulksmsbd(phone, message)
        elif self.provider == 'sslwireless':
            return self._send_sslwireless(phone, message)
        return False
    
    def _send_bulksmsbd(self, phone, message):
        """Send via BulkSMSBD"""
        url = self.api_url
        params = {
            'api_key': self.api_key,
            'senderid': self.sender_id,
            'number': phone,
            'message': message,
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            return response.status_code == 200
        except Exception as e:
            _logger.error('SMS sending failed: %s', str(e))
            return False
```

#### 11.4.2 Bangladesh Bank Exchange Rate Integration

```python
# integrations/exchange_rate.py
import requests
from odoo import models, fields, api
from datetime import datetime

class ExchangeRateService(models.Model):
    _name = 'exchange.rate.service'
    _description = 'Exchange Rate Service'
    
    @api.model
    def fetch_bangladesh_bank_rates(self):
        """Fetch daily exchange rates from Bangladesh Bank"""
        url = 'https://www.bb.org.bd/en/index.php/econdata/exchangerate'
        
        try:
            response = requests.get(url, timeout=30)
            rates = self._parse_bb_rates(response.text)
            
            for currency, rate in rates.items():
                self.env['res.currency.rate'].create({
                    'currency_id': self.env['res.currency'].search([('name', '=', currency)], limit=1).id,
                    'rate': 1.0 / rate,  # Convert to Odoo format
                    'name': datetime.now().date(),
                })
            
            return True
        except Exception as e:
            _logger.error('Exchange rate fetch failed: %s', str(e))
            return False
```

---

## 12. PERFORMANCE OPTIMIZATION

### 12.1 Frontend Performance

#### 12.1.1 Code Splitting

```typescript
// Lazy load route components
const CustomerList = lazy(() => import('./pages/customers/CustomerList'));
const OrderCreate = lazy(() => import('./pages/orders/OrderCreate'));
const ProductCatalog = lazy(() => import('./pages/products/ProductCatalog'));

// Route configuration with code splitting
const routes = [
  {
    path: '/customers',
    component: CustomerList,
    preload: true, // Preload on idle
  },
  {
    path: '/orders/new',
    component: OrderCreate,
  },
  {
    path: '/products',
    component: ProductCatalog,
    preload: true,
  },
];
```

#### 12.1.2 Virtual Scrolling

```typescript
// For large lists (customers, products)
import { FixedSizeList as List } from 'react-window';

const VirtualCustomerList = ({ customers }) => {
  const Row = ({ index, style }) => (
    <div style={style}>
      <CustomerCard customer={customers[index]} />
    </div>
  );

  return (
    <List
      height={window.innerHeight - 100}
      itemCount={customers.length}
      itemSize={80}
      width="100%"
    >
      {Row}
    </List>
  );
};
```

#### 12.1.3 Image Optimization

```typescript
// Responsive images with lazy loading
const OptimizedImage = ({ src, alt, sizes }) => {
  return (
    <img
      src={src}
      alt={alt}
      loading="lazy"
      decoding="async"
      srcSet={`
        ${src}?w=320 320w,
        ${src}?w=640 640w,
        ${src}?w=960 960w
      `}
      sizes={sizes}
      style={{ maxWidth: '100%', height: 'auto' }}
    />
  );
};
```

### 12.2 Backend Performance

#### 12.2.1 Database Optimization

```python
# Add indexes for frequently queried fields
class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    _sql_constraints = [
        # Existing constraints
    ]
    
    def init(self):
        # Create indexes for mobile API queries
        self._cr.execute('''
            CREATE INDEX IF NOT EXISTS res_partner_mobile_search_idx 
            ON res_partner (is_customer, active, area_id, user_id);
            
            CREATE INDEX IF NOT EXISTS res_partner_name_phone_idx 
            ON res_partner USING gin (name gin_trgm_ops, phone gin_trgm_ops);
        ''')
```

#### 12.2.2 Caching Strategy

```python
# Cache frequently accessed data
from odoo.tools import cache

class MobileCustomerService(models.Model):
    _name = 'mobile.customer.service'
    
    @cache(timeout=300)  # 5 minutes
    def get_customer_summary(self, customer_id):
        """Cached customer summary for mobile API"""
        customer = self.env['res.partner'].browse(customer_id)
        return {
            'outstanding': customer.total_due,
            'credit_limit': customer.credit_limit,
            'available_credit': max(0, customer.credit_limit - customer.total_due),
            'last_order_date': customer.last_order_date,
        }
    
    def invalidate_customer_cache(self, customer_id):
        """Invalidate cache when customer data changes"""
        self.get_customer_summary.clear_cache()
```

### 12.3 Network Optimization

#### 12.3.1 Request Batching

```typescript
// Batch multiple requests into single API call
class RequestBatcher {
  private batch: PendingRequest[] = [];
  private timeout: NodeJS.Timeout | null = null;
  private readonly BATCH_DELAY = 50; // ms

  add(request: PendingRequest): Promise<any> {
    return new Promise((resolve, reject) => {
      this.batch.push({ ...request, resolve, reject });
      
      if (this.timeout) {
        clearTimeout(this.timeout);
      }
      
      this.timeout = setTimeout(() => this.flush(), this.BATCH_DELAY);
    });
  }

  private async flush(): Promise<void> {
    const batch = [...this.batch];
    this.batch = [];
    
    const response = await api.post('/batch', {
      requests: batch.map(r => ({ url: r.url, method: r.method, data: r.data }))
    });
    
    // Distribute responses
    response.data.results.forEach((result, index) => {
      if (result.error) {
        batch[index].reject(result.error);
      } else {
        batch[index].resolve(result.data);
      }
    });
  }
}
```

#### 12.3.2 Data Compression

```python
# Enable gzip compression for API responses
from odoo.http import Response
import gzip
import json

class CompressedJSONResponse(Response):
    def __init__(self, data, **kwargs):
        content = json.dumps(data)
        
        # Compress if content is large enough
        if len(content) > 1024:
            content = gzip.compress(content.encode('utf-8'))
            headers = [
                ('Content-Type', 'application/json'),
                ('Content-Encoding', 'gzip'),
                ('Content-Length', len(content)),
            ]
        else:
            headers = [('Content-Type', 'application/json')]
        
        super().__init__(content, headers=headers, **kwargs)
```

### 12.4 Performance Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| App Launch Time | < 3 seconds | From tap to interactive |
| API Response Time | < 500ms | 95th percentile |
| Page Load Time | < 2 seconds | After initial load |
| Sync Speed | < 30 seconds | For 100 records |
| Offline Query | < 100ms | IndexedDB query |
| Battery Usage | < 5%/hour | Active GPS tracking |
| Memory Usage | < 150MB | Heap size on mobile |

---

## 13. TESTING STRATEGY

### 13.1 Testing Pyramid

```
                    ┌─────────┐
                    │   E2E   │  10%  (User flows)
                    │  Tests  │
                   ┌┴─────────┴┐
                   │ Integration│  20%  (API, Sync)
                   │   Tests    │
                  ┌┴────────────┴┐
                  │    Unit       │  70%  (Components, Utils)
                  │    Tests      │
                  └───────────────┘
```

### 13.2 Unit Testing

```typescript
// tests/unit/OrderCalculator.test.ts
import { describe, it, expect } from 'vitest';
import { calculateOrderTotals } from '@/utils/orderCalculator';

describe('OrderCalculator', () => {
  it('should calculate totals with discount', () => {
    const lines = [
      { quantity: 10, unitPrice: 100, discountPct: 10 },
    ];
    
    const result = calculateOrderTotals(lines, { vatRate: 15 });
    
    expect(result.subtotal).toBe(1000);
    expect(result.discount).toBe(100);
    expect(result.vat).toBe(135); // 15% of 900
    expect(result.total).toBe(1035);
  });

  it('should handle zero quantity lines', () => {
    const lines = [
      { quantity: 0, unitPrice: 100, discountPct: 0 },
    ];
    
    const result = calculateOrderTotals(lines);
    expect(result.subtotal).toBe(0);
  });
});

// tests/unit/SyncQueue.test.ts
describe('SyncQueue', () => {
  it('should add operation to queue', async () => {
    const queue = new SyncQueue();
    const operation = {
      entityType: 'order',
      operation: 'create',
      data: { customerId: '123' },
    };
    
    const id = await queue.add(operation);
    
    const pending = await queue.getPending();
    expect(pending).toHaveLength(1);
    expect(pending[0].id).toBe(id);
  });
});
```

### 13.3 Integration Testing

```typescript
// tests/integration/api.test.ts
import { describe, it, expect, beforeAll } from 'vitest';
import { setupTestServer } from './helpers';

describe('Orders API', () => {
  let server: TestServer;
  let authToken: string;

  beforeAll(async () => {
    server = await setupTestServer();
    authToken = await server.login('testuser', 'testpass');
  });

  it('should create order and sync to Odoo', async () => {
    const order = {
      customerId: 'cust-123',
      lines: [{ productId: 'prod-1', quantity: 10, unitPrice: 100 }],
    };

    const response = await server.post('/api/v1/orders', order, {
      headers: { Authorization: `Bearer ${authToken}` },
    });

    expect(response.status).toBe(201);
    expect(response.data.orderNumber).toMatch(/^SO\/\d{4}\/\d{4}$/);

    // Verify in Odoo
    const odooOrder = await server.odoo.find('sale.order', {
      name: response.data.orderNumber,
    });
    expect(odooOrder).toBeDefined();
  });

  it('should handle offline sync queue', async () => {
    // Simulate offline
    server.simulateOffline();

    const order = { /* ... */ };
    const localId = await server.createOfflineOrder(order);

    // Verify queued
    const queue = await server.getSyncQueue();
    expect(queue).toContainEqual(expect.objectContaining({
      entityId: localId,
      status: 'pending',
    }));

    // Go online and sync
    server.simulateOnline();
    await server.triggerSync();

    // Verify synced
    const syncedOrder = await server.getOrder(localId);
    expect(syncedOrder.syncStatus).toBe('synced');
  });
});
```

### 13.4 E2E Testing

```typescript
// tests/e2e/salesFlow.spec.ts
import { test, expect } from '@playwright/test';

test('complete sales flow', async ({ page }) => {
  // Login
  await page.goto('/login');
  await page.fill('[name="username"]', 'sales1');
  await page.fill('[name="password"]', 'password');
  await page.click('button[type="submit"]');
  
  // Wait for dashboard
  await expect(page.locator('text=Dashboard')).toBeVisible();
  
  // Navigate to customers
  await page.click('text=Customers');
  await expect(page.locator('text=Customer List')).toBeVisible();
  
  // Select customer
  await page.click('text=ABC Store');
  await expect(page.locator('text=Customer Details')).toBeVisible();
  
  // Create order
  await page.click('text=New Order');
  
  // Add products
  await page.click('text=Add Product');
  await page.fill('[placeholder="Search products"]', 'diaper');
  await page.click('text=Baby Diaper L 30pcs');
  await page.fill('[name="quantity"]', '10');
  await page.click('text=Add to Order');
  
  // Submit order
  await page.click('text=Submit Order');
  await expect(page.locator('text=Order Created')).toBeVisible();
  
  // Verify order in list
  await page.click('text=Orders');
  await expect(page.locator('text=ABC Store')).toBeVisible();
});

test('offline order creation', async ({ page, context }) => {
  await page.goto('/');
  await login(page);
  
  // Go offline
  await context.setOffline(true);
  
  // Create order while offline
  await page.click('text=New Order');
  await selectCustomer(page, 'ABC Store');
  await addProduct(page, 'Baby Diaper', 10);
  await page.click('text=Submit Order');
  
  // Verify offline indicator
  await expect(page.locator('[data-testid="offline-indicator"]')).toBeVisible();
  await expect(page.locator('text=Order saved offline')).toBeVisible();
  
  // Go online
  await context.setOffline(false);
  
  // Wait for sync
  await expect(page.locator('text=Sync complete')).toBeVisible({ timeout: 10000 });
  
  // Verify order synced
  await page.click('text=Orders');
  await expect(page.locator('text=ABC Store')).toBeVisible();
});
```

### 13.5 Performance Testing

```typescript
// tests/performance/loadTest.ts
import { check, sleep } from 'k6';
import http from 'k6/http';

export const options = {
  stages: [
    { duration: '2m', target: 50 },   // Ramp up
    { duration: '5m', target: 50 },   // Stay at 50 users
    { duration: '2m', target: 100 },  // Ramp to 100
    { duration: '5m', target: 100 },  // Stay at 100
    { duration: '2m', target: 0 },    // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'], // 95% under 500ms
    http_req_failed: ['rate<0.01'],   // <1% errors
  },
};

export default function () {
  const BASE_URL = __ENV.BASE_URL || 'https://api.smartdistribution.com';
  
  // Authenticate
  const authRes = http.post(`${BASE_URL}/api/v1/auth/login`, {
    username: `user${__VU}@test.com`,
    password: 'testpass',
    device_id: `device-${__VU}`,
  });
  
  check(authRes, {
    'login success': (r) => r.status === 200,
  });
  
  const token = authRes.json('data.access_token');
  
  // Get customers
  const customersRes = http.get(`${BASE_URL}/api/v1/customers`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  
  check(customersRes, {
    'customers loaded': (r) => r.status === 200,
    'has customers': (r) => r.json('data.items').length > 0,
  });
  
  sleep(1);
  
  // Create order
  const orderRes = http.post(
    `${BASE_URL}/api/v1/orders`,
    {
      customer_id: '123',
      order_lines: [
        { product_id: '1', quantity: 10, unit_price: 100 },
      ],
    },
    {
      headers: { Authorization: `Bearer ${token}` },
    }
  );
  
  check(orderRes, {
    'order created': (r) => r.status === 201,
  });
  
  sleep(2);
}
```

### 13.6 Device Testing Matrix

| Device | OS Version | Screen Size | Priority |
|--------|------------|-------------|----------|
| Samsung Galaxy S23 | Android 14 | 6.1" | Critical |
| Samsung Galaxy A54 | Android 14 | 6.4" | Critical |
| Xiaomi Redmi Note 12 | Android 13 | 6.67" | High |
| Google Pixel 7 | Android 14 | 6.3" | High |
| Samsung Galaxy Tab A8 | Android 13 | 10.5" | Medium |
| Realme C55 | Android 13 | 6.72" | Medium |
| Tecno Spark 10 | Android 13 | 6.6" | Low |

---

## 14. DEPLOYMENT ARCHITECTURE

### 14.1 Infrastructure Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         PRODUCTION INFRASTRUCTURE                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                         CDN (Cloudflare)                            │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │  Static      │  │  DDoS        │  │  SSL/TLS     │              │   │
│  │  │  Assets      │  │  Protection  │  │  Termination │              │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘              │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                    │                                        │
│                                    ▼                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                      LOAD BALANCER (HAProxy)                        │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                    │                                        │
│              ┌─────────────────────┼─────────────────────┐                  │
│              ▼                     ▼                     ▼                  │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐          │
│  │   APP SERVER 1   │  │   APP SERVER 2   │  │   APP SERVER N   │          │
│  │  ┌────────────┐  │  │  ┌────────────┐  │  │  ┌────────────┐  │          │
│  │  │   Odoo     │  │  │  │   Odoo     │  │  │  │   Odoo     │  │          │
│  │  │  (Workers) │  │  │  │  (Workers) │  │  │  │  (Workers) │  │          │
│  │  └────────────┘  │  │  └────────────┘  │  │  └────────────┘  │          │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘          │
│           │                   │                   │                         │
│           └───────────────────┼───────────────────┘                         │
│                               ▼                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    DATABASE CLUSTER (PostgreSQL)                    │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │   Primary    │  │   Replica 1  │  │   Replica 2  │              │   │
│  │  │  (Read/Write)│  │  (Read Only) │  │  (Read Only) │              │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘              │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                               │                                             │
│                               ▼                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    SUPPORTING SERVICES                              │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │    Redis     │  │    MinIO     │  │   RabbitMQ   │              │   │
│  │  │   (Cache)    │  │   (Storage)  │  │  (Message Q) │              │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘              │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 14.2 Deployment Pipeline

```yaml
# .github/workflows/deploy.yml
name: Deploy Mobile Sales App

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          cache: 'npm'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Run linting
        run: npm run lint
      
      - name: Run unit tests
        run: npm run test:unit -- --coverage
      
      - name: Run integration tests
        run: npm run test:integration
      
      - name: Build
        run: npm run build

  build-android:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Java
        uses: actions/setup-java@v3
        with:
          java-version: '17'
          distribution: 'temurin'
      
      - name: Setup Android SDK
        uses: android-actions/setup-android@v2
      
      - name: Build APK
        run: ./gradlew assembleRelease
      
      - name: Sign APK
        uses: r0adkll/sign-android-release@v1
        with:
          releaseDirectory: app/build/outputs/apk/release
          signingKeyBase64: ${{ secrets.SIGNING_KEY }}
          alias: ${{ secrets.ALIAS }}
          keyStorePassword: ${{ secrets.KEY_STORE_PASSWORD }}
      
      - name: Upload to Play Console
        uses: r0adkll/upload-google-play@v1
        with:
          serviceAccountJsonPlainText: ${{ secrets.SERVICE_ACCOUNT_JSON }}
          packageName: com.smartdistribution.sales
          releaseFiles: app/build/outputs/apk/release/*.apk
          track: internal

  deploy-backend:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Deploy to Production
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USERNAME }}
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd /opt/odoo
            git pull origin main
            source venv/bin/activate
            pip install -r requirements.txt
            ./odoo-bin -u mobile_sales -d production --stop-after-init
            sudo systemctl restart odoo
```

### 14.3 Environment Configuration

| Environment | URL | Database | Features |
|-------------|-----|----------|----------|
| Development | http://localhost:3000 | local | Debug enabled, Hot reload |
| Staging | https://staging-mobile.smartdistribution.com | staging | Test data, Feature flags |
| UAT | https://uat-mobile.smartdistribution.com | uat | Production-like data |
| Production | https://mobile.smartdistribution.com | production | Full security |

### 14.4 Monitoring and Logging

```typescript
// monitoring/sentryConfig.ts
import * as Sentry from '@sentry/react';
import { BrowserTracing } from '@sentry/tracing';

Sentry.init({
  dsn: process.env.REACT_APP_SENTRY_DSN,
  integrations: [new BrowserTracing()],
  tracesSampleRate: process.env.NODE_ENV === 'production' ? 0.1 : 1.0,
  environment: process.env.NODE_ENV,
  release: process.env.REACT_APP_VERSION,
  
  beforeSend(event) {
    // Filter out sensitive data
    if (event.exception) {
      event.exception.values?.forEach((exception) => {
        if (exception.stacktrace) {
          exception.stacktrace.frames?.forEach((frame) => {
            delete frame.vars?.password;
            delete frame.vars?.token;
          });
        }
      });
    }
    return event;
  },
});

// Performance monitoring
export const measurePerformance = (name: string, fn: () => void) => {
  const transaction = Sentry.startTransaction({ name, op: 'measure' });
  
  try {
    fn();
    transaction.setStatus('ok');
  } catch (error) {
    transaction.setStatus('error');
    Sentry.captureException(error);
  } finally {
    transaction.finish();
  }
};
```

---

## 15. IMPLEMENTATION ROADMAP

### 15.1 Phase 1: Foundation (Weeks 1-4)

| Week | Deliverables |
|------|--------------|
| Week 1 | Project setup, CI/CD pipeline, base architecture |
| Week 2 | Authentication, offline storage setup |
| Week 3 | Customer module (list, detail, search) |
| Week 4 | Product catalog with offline sync |

### 15.2 Phase 2: Core Features (Weeks 5-8)

| Week | Deliverables |
|------|--------------|
| Week 5 | Order entry with validation |
| Week 6 | Offline order sync, conflict resolution |
| Week 7 | Visit tracking with GPS |
| Week 8 | Payment collection module |

### 15.3 Phase 3: Enhancement (Weeks 9-12)

| Week | Deliverables |
|------|--------------|
| Week 9 | Daily reports and analytics |
| Week 10 | Route optimization, map integration |
| Week 11 | Push notifications, background sync |
| Week 12 | Performance optimization, bug fixes |

### 15.4 Phase 4: Testing & Launch (Weeks 13-16)

| Week | Deliverables |
|------|--------------|
| Week 13 | UAT with sales team |
| Week 14 | Bug fixes, performance tuning |
| Week 15 | Security audit, penetration testing |
| Week 16 | Production deployment, training |

### 15.5 Milestones

```
Month 1: Foundation
├── M1.1: Development environment ready
├── M1.2: Authentication working
├── M1.3: Customer data synchronized
└── M1.4: Product catalog functional

Month 2: Core Functionality
├── M2.1: Order creation end-to-end
├── M2.2: Offline mode fully functional
├── M2.3: Visit tracking with GPS
└── M2.4: Payment collection working

Month 3: Polish & Reports
├── M3.1: Daily reports automated
├── M3.2: Maps and routing integrated
├── M3.3: Push notifications working
└── M3.4: Performance targets met

Month 4: Launch
├── M4.1: UAT completed
├── M4.2: Security audit passed
├── M4.3: Production deployment
└── M4.4: User training completed
```

---

## 16. APPENDICES

### Appendix A: API Error Codes

| Error Code | Description | HTTP Status |
|------------|-------------|-------------|
| AUTH_INVALID_CREDENTIALS | Username or password incorrect | 401 |
| AUTH_TOKEN_EXPIRED | JWT token has expired | 401 |
| AUTH_TOKEN_INVALID | JWT token is malformed | 401 |
| AUTH_DEVICE_NOT_VERIFIED | Device requires OTP verification | 403 |
| VAL_MISSING_FIELD | Required field is missing | 400 |
| VAL_INVALID_FORMAT | Field format is invalid | 400 |
| VAL_OUT_OF_RANGE | Numeric value out of allowed range | 400 |
| RES_CUSTOMER_NOT_FOUND | Customer ID does not exist | 404 |
| RES_PRODUCT_NOT_FOUND | Product ID does not exist | 404 |
| RES_PRODUCT_OUT_OF_STOCK | Insufficient stock for order | 409 |
| RES_CREDIT_LIMIT_EXCEEDED | Customer credit limit exceeded | 422 |
| RES_ORDER_ALREADY_SYNCED | Order already processed | 409 |
| SYNC_CONFLICT | Data conflict during sync | 409 |
| SYNC_SERVER_ERROR | Server error during sync | 500 |
| RATE_LIMIT_EXCEEDED | Too many requests | 429 |
| SERVER_ERROR | Internal server error | 500 |

### Appendix B: Glossary

| Term | Definition |
|------|------------|
| PWA | Progressive Web App - Web application with native-like capabilities |
| IndexedDB | Browser-based NoSQL database for client-side storage |
| Service Worker | Script that runs in background, enabling offline functionality |
| Sync Queue | Local queue for operations pending server synchronization |
| Geofencing | Virtual boundary that triggers actions when crossed |
| Conflict Resolution | Process of handling data conflicts between client and server |
| JWT | JSON Web Token - Compact, URL-safe means of representing claims |
| Dexie.js | Wrapper library for IndexedDB with Promise-based API |
| Background Sync | Browser API for deferring actions until connectivity returns |
| Workbox | Library for adding offline support to web apps |

### Appendix C: File Structure

```
project_implementation_document/
└── Phase_2/
    └── MOD-005_Mobile_Sales_Application_Technical_Specification.md

mobile-sales-app/
├── public/
│   ├── manifest.json
│   ├── service-worker.js
│   └── icons/
├── src/
│   ├── components/
│   ├── pages/
│   ├── hooks/
│   ├── services/
│   ├── store/
│   ├── utils/
│   ├── types/
│   ├── styles/
│   ├── workers/
│   └── App.tsx
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── android/
│   └── app/
├── docs/
└── package.json

odoo-addons/
└── mobile_sales/
    ├── __manifest__.py
    ├── models/
    ├── controllers/
    ├── views/
    ├── data/
    ├── security/
    └── static/
```

### Appendix D: Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Lead Technical Architect | Initial version |

---

**Document End**

*This document contains confidential and proprietary information belonging to Smart Distribution (Pvt.) Ltd and Unisoft Solutions. Unauthorized distribution or reproduction is strictly prohibited.*
