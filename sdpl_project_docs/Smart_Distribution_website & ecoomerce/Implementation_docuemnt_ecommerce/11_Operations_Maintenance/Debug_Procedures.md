# Debug Procedures
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-016-DGP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Development Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Dev Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Dev Lead | Complete procedures | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Debug Environment Setup](#2-debug-environment-setup)
3. [Odoo Debugging](#3-odoo-debugging)
4. [Frontend Debugging](#4-frontend-debugging)
5. [API Debugging](#5-api-debugging)
6. [Database Debugging](#6-database-debugging)
7. [Performance Debugging](#7-performance-debugging)
8. [Production Debugging](#8-production-debugging)

---

## 1. Introduction

### 1.1 Purpose

This document provides debugging procedures for diagnosing and resolving issues in the Smart Distribution E-Commerce Platform.

### 1.2 Debug Levels

| Level | Environment | Data Exposure | Use Case |
|-------|-------------|---------------|----------|
| DEBUG | Development | Full | Feature development |
| INFO | Staging | Limited | Testing |
| WARNING | Production | Minimal | Issue investigation |
| ERROR | Production | Errors only | Error tracking |

---

## 2. Debug Environment Setup

### 2.1 Development Mode Configuration

#### Odoo Debug Mode

```bash
# Enable debug mode in URL
# Add ?debug=1 to any Odoo URL
https://erp.smartdistributionbd.com/web?debug=1

# Debug with assets
https://erp.smartdistributionbd.com/web?debug=assets

# Full debug mode
https://erp.smartdistributionbd.com/web?debug=assets,tests
```

#### Configuration for Debugging

```ini
# /etc/odoo/odoo.conf
[options]
log_level = debug
log_handler = [':DEBUG']
workers = 0  # Single worker for debugging
max_cron_threads = 0  # Disable cron in debug
debug_mode = True
```

### 2.2 Log Configuration

```python
# Python logging setup
import logging

_logger = logging.getLogger(__name__)

# Debug levels
_logger.debug('Debug message: %s', variable)
_logger.info('Info message')
_logger.warning('Warning message')
_logger.error('Error message')
_logger.critical('Critical message')
```

---

## 3. Odoo Debugging

### 3.1 Using Odoo Shell

```bash
# Start Odoo shell
sudo -u odoo ./odoo-bin shell -c /etc/odoo/odoo.conf -d smart_dist

# Common shell commands
>>> env  # Environment object
>>> env.user  # Current user
>>> env.cr  # Database cursor
>>> env['res.users'].search([])  # Search users
>>> env['sale.order'].browse(1)  # Browse record
>>> env.cr.commit()  # Commit changes
>>> env.cr.rollback()  # Rollback changes
```

### 3.2 Model Debugging

```python
# Add breakpoints in code
import pdb; pdb.set_trace()

# Or use Odoo's debugger
from odoo.tools.debugger import post_mortem

class MyModel(models.Model):
    def my_method(self):
        # Log debug info
        _logger.debug('Method called with: %s', self.name)
        
        # Check values
        _logger.debug('Field value: %s', self.field_name)
        
        # Performance timing
        import time
        start = time.time()
        result = self.do_something()
        _logger.debug('Operation took: %s seconds', time.time() - start)
        
        return result
```

### 3.3 View Debugging

```xml
<!-- Add debug output in views -->
<field name="name"/>
<field name="debug_info" invisible="0"/>  <!-- Temporarily visible -->

<!-- Debug attributes -->
<field name="computed_field" 
       attrs="{'invisible': [('id', '=', False)]}"/>  <!-- Always visible -->
```

### 3.4 RPC Debugging

```python
# Debug RPC calls
import logging
logging.getLogger('odoo.http').setLevel(logging.DEBUG)

# Log all requests
class CustomController(http.Controller):
    @http.route('/api/test', type='json', auth='user')
    def test(self, **kwargs):
        _logger.debug('RPC called with kwargs: %s', kwargs)
        _logger.debug('Current user: %s', request.env.user.name)
        _logger.debug('Session info: %s', request.session)
        return {'result': 'ok'}
```

---

## 4. Frontend Debugging

### 4.1 Browser Developer Tools

| Tab | Purpose | Key Features |
|-----|---------|--------------|
| Elements | HTML/CSS inspection | Live editing, styles |
| Console | JavaScript debugging | Logs, errors, execution |
| Network | Request monitoring | Timing, headers, payloads |
| Sources | Code debugging | Breakpoints, stepping |
| Application | Storage inspection | Cookies, localStorage |
| Performance | Performance profiling | Flame charts, timing |

### 4.2 JavaScript Debugging

```javascript
// Console logging
console.log('Debug:', variable);
console.table(arrayData);
console.error('Error:', error);
console.trace('Stack trace');

// Debugger breakpoint
debugger;

// Conditional breakpoint
if (condition) {
    debugger;
}

// Timing
console.time('operation');
// ... code ...
console.timeEnd('operation');

// Grouping logs
console.group('User Action');
console.log('Step 1');
console.log('Step 2');
console.groupEnd();
```

### 4.3 React/Next.js Debugging

```javascript
// React Developer Tools
// Install browser extension

// Debug component
function MyComponent({ data }) {
    console.log('Component render:', data);
    
    useEffect(() => {
        console.log('Effect triggered');
        return () => console.log('Cleanup');
    }, [data]);
    
    return <div>{data.name}</div>;
}

// Debug state changes
const [state, setState] = useState(initial);
console.log('State update:', state);

// Redux debugging (if used)
// Enable Redux DevTools
const store = createStore(
    reducer,
    window.__REDUX_DEVTOOLS_EXTENSION__ && window.__REDUX_DEVTOOLS_EXTENSION__()
);
```

### 4.4 Network Debugging

```javascript
// Intercept and log API calls
const originalFetch = window.fetch;
window.fetch = function(...args) {
    console.log('Fetch called:', args);
    return originalFetch.apply(this, args)
        .then(response => {
            console.log('Fetch response:', response);
            return response;
        })
        .catch(error => {
            console.error('Fetch error:', error);
            throw error;
        });
};

// Monitor specific endpoints
const monitorEndpoint = (url) => {
    const observer = new PerformanceObserver((list) => {
        for (const entry of list.getEntries()) {
            if (entry.name.includes(url)) {
                console.log('API Call:', entry);
            }
        }
    });
    observer.observe({ entryTypes: ['resource'] });
};
```

---

## 5. API Debugging

### 5.1 API Request Debugging

```bash
# Test API with curl
curl -v https://api.smartdistributionbd.com/v1/products \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json"

# With request body
curl -X POST https://api.smartdistributionbd.com/v1/orders \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}'

# Save response
curl -v https://api.smartdistributionbd.com/v1/products 2>&1 | tee api_debug.log
```

### 5.2 API Response Debugging

```python
# Log API requests/responses in Odoo
from odoo import http
import json

class DebugController(http.Controller):
    @http.route('/api/debug/echo', type='json', auth='none', methods=['POST'])
    def debug_echo(self, **kwargs):
        _logger.debug('Request headers: %s', request.httprequest.headers)
        _logger.debug('Request body: %s', request.httprequest.data)
        _logger.debug('Request params: %s', kwargs)
        return {
            'echo': kwargs,
            'headers': dict(request.httprequest.headers),
        }
```

### 5.3 Postman/Insomnia Debugging

```
Environment Variables:
- base_url: https://api.smartdistributionbd.com
- auth_token: [your_token]
- debug_mode: true

Pre-request Script:
pm.environment.set("timestamp", new Date().toISOString());
console.log("Request timestamp:", pm.environment.get("timestamp"));

Tests:
console.log("Response:", pm.response.json());
console.log("Status:", pm.response.code);
```

---

## 6. Database Debugging

### 6.1 Query Debugging

```sql
-- Enable query logging
ALTER SYSTEM SET log_min_duration_statement = 1000;  -- Log queries > 1s
SELECT pg_reload_conf();

-- Explain query plan
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT * FROM sale_order so
JOIN res_partner rp ON so.partner_id = rp.id
WHERE so.date_order > '2026-01-01';

-- Find slow queries
SELECT query, calls, mean_time, total_time
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;

-- Active queries
SELECT pid, usename, query_start, state, query
FROM pg_stat_activity
WHERE state = 'active';
```

### 6.2 Transaction Debugging

```python
# Debug transactions in Odoo
from odoo import api, models
import logging

_logger = logging.getLogger(__name__)

class DebugModel(models.Model):
    def debug_transaction(self):
        # Log current transaction info
        _logger.debug('Transaction ID: %s', self.env.cr.savepoint_sequence)
        _logger.debug('In transaction: %s', self.env.cr.savepoint_sequence > 0)
        
        try:
            with self.env.cr.savepoint():
                # Test operation
                self.write({'name': 'test'})
                _logger.debug('Savepoint created')
                
                # Force rollback
                raise ValueError('Test rollback')
        except Exception as e:
            _logger.debug('Transaction rolled back: %s', e)
```

---

## 7. Performance Debugging

### 7.1 Profiling Python Code

```python
# Using cProfile
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.enable()

# Code to profile
result = my_function()

profiler.disable()
stats = pstats.Stats(profiler)
stats.sort_stats('cumulative')
stats.print_stats(20)  # Top 20 functions

# Save to file
stats.dump_stats('/tmp/profile_stats.prof')
```

### 7.2 Memory Debugging

```python
# Using tracemalloc
import tracemalloc

tracemalloc.start()

# Code to analyze
function_to_test()

current, peak = tracemalloc.get_traced_memory()
print(f"Current: {current / 1024 / 1024:.2f} MB")
print(f"Peak: {peak / 1024 / 1024:.2f} MB")

# Get top memory usage
snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics('lineno')
for stat in top_stats[:10]:
    print(stat)

tracemalloc.stop()
```

### 7.3 Frontend Performance Debugging

```javascript
// Performance API
const perfData = performance.getEntriesByType('navigation')[0];
console.log('Page load time:', perfData.loadEventEnd - perfData.loadEventStart);

// Custom marks
performance.mark('startOperation');
// ... operation ...
performance.mark('endOperation');
performance.measure('operation', 'startOperation', 'endOperation');

// Memory usage (Chrome only)
console.log('Memory:', performance.memory);

// Long task monitoring
const observer = new PerformanceObserver((list) => {
    for (const entry of list.getEntries()) {
        console.warn('Long task:', entry.duration, 'ms');
    }
});
observer.observe({ entryTypes: ['longtask'] });
```

---

## 8. Production Debugging

### 8.1 Safe Debugging Practices

| Practice | Description |
|----------|-------------|
| No breakpoints | Use logging instead |
| Minimal impact | Debug on subset of traffic |
| Time limits | Add timeouts to debug code |
| Feature flags | Enable debugging via config |
| Audit trail | Log all debug activities |

### 8.2 Production Logging

```python
# Conditional debug logging
import os

DEBUG_MODE = os.environ.get('DEBUG_MODE', 'false').lower() == 'true'

def debug_log(message, *args):
    if DEBUG_MODE:
        _logger.info('[DEBUG] ' + message, *args)
    else:
        _logger.debug(message, *args)

# Usage
@http.route('/api/order', type='json', auth='user')
def create_order(self, **kwargs):
    debug_log('Order creation started: %s', kwargs)
    # ... code ...
    debug_log('Order creation completed: %s', order.id)
    return {'order_id': order.id}
```

### 8.3 Error Tracking

```python
# Using Sentry for production debugging
import sentry_sdk
from sentry_sdk.integrations.odoo import OdooIntegration

sentry_sdk.init(
    dsn="https://xxx@xxx.ingest.sentry.io/xxx",
    integrations=[OdooIntegration()],
    traces_sample_rate=0.1,
    profiles_sample_rate=0.1,
)

# Add context
with sentry_sdk.push_scope() as scope:
    scope.set_user({"id": env.user.id, "email": env.user.email})
    scope.set_tag("module", "sale")
    scope.set_extra("order_data", order_data)
    # ... code that might error ...
```

### 8.4 Remote Debugging (Emergency Only)

```bash
# Enable remote debugging (requires VPN)
# Start Odoo with debugpy
python3 -m debugpy --listen 0.0.0.0:5678 --wait-for-client \
    ./odoo-bin -c /etc/odoo/odoo.conf

# Connect from VS Code
# Add to launch.json:
{
    "type": "python",
    "request": "attach",
    "name": "Remote Debug",
    "host": "production-server",
    "port": 5678
}
```

**⚠️ Warning:** Remote debugging in production should only be used in emergency situations and with proper security controls.

---

**Document Owner:** Development Team  
**Next Review Date:** May 8, 2026

---
*End of Debug Procedures*
