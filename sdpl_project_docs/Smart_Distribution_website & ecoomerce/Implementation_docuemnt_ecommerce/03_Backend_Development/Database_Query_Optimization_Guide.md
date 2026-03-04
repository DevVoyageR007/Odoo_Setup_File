# Database Query Optimization Guide

**Document ID:** SD-BE-017  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [ORM Best Practices](#2-orm-best-practices)
3. [Query Optimization](#3-query-optimization)
4. [Indexing Strategy](#4-indexing-strategy)
5. [N+1 Problem Prevention](#5-n1-problem-prevention)
6. [Batch Operations](#6-batch-operations)
7. [Raw SQL Usage](#7-raw-sql-usage)
8. [Monitoring and Profiling](#8-monitoring-and-profiling)

---

## 1. Introduction

This document provides guidelines for optimizing database queries in the Smart Distribution E-Commerce platform, focusing on Odoo ORM best practices and PostgreSQL optimization.

### 1.1 Performance Targets

| Metric | Target |
|--------|--------|
| Simple query | < 10ms |
| Complex query | < 100ms |
| Report query | < 1000ms |
| Page load | < 200ms |

---

## 2. ORM Best Practices

### 2.1 Efficient Search

```python
# Good: Specific domain
products = self.env['product.template'].search([
    ('website_published', '=', True),
    ('qty_available', '>', 0),
])

# Bad: Fetch all then filter
products = self.env['product.template'].search([])
published = [p for p in products if p.website_published]
```

### 2.2 Count Optimization

```python
# Good: Use search_count
count = self.env['sale.order'].search_count([('state', '=', 'draft')])

# Bad: Count in Python
count = len(self.env['sale.order'].search([('state', '=', 'draft')]))
```

### 2.3 Read Group for Aggregations

```python
# Good: Use read_group for aggregations
result = self.env['sale.order'].read_group(
    domain=[('state', '=', 'sale')],
    fields=['amount_total:sum', 'partner_id'],
    groupby=['partner_id'],
)

# Returns: [{'partner_id': (1, 'Customer'), 'amount_total': 50000, ...}]
```

---

## 3. Query Optimization

### 3.1 Limit and Offset

```python
# Good: Pagination
products = self.env['product.template'].search(
    [('website_published', '=', True)],
    limit=20,
    offset=page * 20,
    order='name',
)

# Total count for pagination
total = self.env['product.template'].search_count([
    ('website_published', '=', True)
])
```

### 3.2 Selective Field Reading

```python
# Good: Read only needed fields
orders = self.env['sale.order'].search([])
order_data = orders.read(['name', 'partner_id', 'amount_total'])

# Bad: Load all fields then access few
for order in orders:
    data = {'name': order.name, 'total': order.amount_total}
```

### 3.3 Sorted Queries

```python
# Good: Use database sorting
products = self.env['product.template'].search(
    [],
    order='display_priority desc, name asc'
)

# Bad: Sort in Python
products = self.env['product.template'].search([])
sorted_products = sorted(products, key=lambda p: p.display_priority, reverse=True)
```

---

## 4. Indexing Strategy

### 4.1 Recommended Indexes

```python
# models/product_template.py
class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    website_slug = fields.Char(index=True)
    ecommerce_channel = fields.Selection(index=True)
```

### 4.2 Custom Index Creation

```sql
-- Create indexes for frequently queried fields
CREATE INDEX IF NOT EXISTS idx_product_website_published 
ON product_template(website_published) WHERE website_published = true;

CREATE INDEX IF NOT EXISTS idx_sale_order_ecommerce_channel 
ON sale_order(ecommerce_channel) WHERE ecommerce_channel IS NOT NULL;

CREATE INDEX IF NOT EXISTS idx_order_external_id 
ON sale_order(external_order_id, ecommerce_channel);

-- Composite index for common queries
CREATE INDEX IF NOT EXISTS idx_product_category_published 
ON product_template(public_categ_ids, website_published);
```

### 4.3 Index Maintenance

```python
class DatabaseMaintenance(models.TransientModel):
    _name = 'database.maintenance'
    
    def analyze_tables(self):
        """Run ANALYZE on all tables"""
        self.env.cr.execute("""
            SELECT schemaname, tablename 
            FROM pg_tables 
            WHERE schemaname = 'public'
        """)
        tables = self.env.cr.fetchall()
        
        for schema, table in tables:
            self.env.cr.execute(f'ANALYZE {table}')
    
    def reindex_tables(self):
        """Reindex all tables"""
        self.env.cr.execute('REINDEX DATABASE CONCURRENTLY')
```

---

## 5. N+1 Problem Prevention

### 5.1 Prefetching Related Data

```python
# Problem: N+1 queries
orders = self.env['sale.order'].search([])
for order in orders:
    for line in order.order_line:  # Query for each order!
        print(line.product_id.name)  # Query for each line!

# Solution: Prefetch related data
orders = self.env['sale.order'].search([])
orders.order_line.product_id  # Prefetch in batches
for order in orders:
    for line in order.order_line:  # No additional queries
        print(line.product_id.name)  # No additional queries
```

### 5.2 Using Mapped

```python
# Good: Use mapped for aggregations
orders = self.env['sale.order'].search([])
total_weight = orders.mapped('order_line').mapped(lambda l: l.product_id.weight * l.product_uom_qty)

# Instead of nested loops
```

### 5.3 Eager Loading with Context

```python
# Disable prefetching for large recordsets
huge_recordset = self.env['sale.order'].search([])
for order in huge_recordset.with_context(prefetch_fields=False):
    # Process one at a time
    process(order)
```

---

## 6. Batch Operations

### 6.1 Batch Creation

```python
# Good: Batch create
order_values = []
for data in order_data_list:
    order_values.append({
        'partner_id': data['partner_id'],
        'order_line': [(0, 0, {...}) for line in data['lines']],
    })

orders = self.env['sale.order'].create(order_values)  # Single query

# Bad: Create in loop
for data in order_data_list:
    self.env['sale.order'].create({...})  # Query for each!
```

### 6.2 Batch Write

```python
# Good: Single write for multiple records
orders = self.env['sale.order'].search([('state', '=', 'draft')])
orders.write({'state': 'cancel'})  # Single query

# Bad: Write in loop
for order in orders:
    order.write({'state': 'cancel'})  # Query for each!
```

### 6.3 Batch Unlink

```python
# Good: Batch unlink
old_carts = self.env['website.cart'].search([
    ('create_date', '<', fields.Datetime.now() - timedelta(days=7))
])
old_carts.unlink()  # Single query
```

---

## 7. Raw SQL Usage

### 7.1 When to Use Raw SQL

| Scenario | Recommendation |
|----------|---------------|
| Complex reports | Use SQL |
| Large data imports | Use COPY |
| Simple CRUD | Use ORM |
| Aggregations | Use read_group |

### 7.2 Safe Raw SQL

```python
# Good: Parameterized query
self.env.cr.execute("""
    SELECT * FROM sale_order 
    WHERE name = %s AND state = %s
""", (order_name, 'draft'))

# Bad: String formatting (SQL Injection risk!)
self.env.cr.execute(f"""
    SELECT * FROM sale_order WHERE name = '{order_name}'
""")
```

### 7.3 Complex Report Query

```pythonndef generate_sales_report(self, date_from, date_to):
    """Generate sales report using optimized SQL"""
    self.env.cr.execute("""
        SELECT 
            so.ecommerce_channel,
            DATE(so.date_order) as order_date,
            COUNT(*) as order_count,
            SUM(so.amount_total) as total_amount,
            AVG(so.amount_total) as avg_amount
        FROM sale_order so
        WHERE so.date_order BETWEEN %s AND %s
            AND so.state = 'sale'
        GROUP BY so.ecommerce_channel, DATE(so.date_order)
        ORDER BY order_date DESC
    """, (date_from, date_to))
    
    return self.env.cr.fetchall()
```

---

## 8. Monitoring and Profiling

### 8.1 Query Logging

```python
# Enable query logging in odoo.conf
log_handler = [':DEBUG', 'odoo.sql_db:INFO']
log_level = debug

# Or programmatically
import logging
logger = logging.getLogger('odoo.sql_db')
logger.setLevel(logging.DEBUG)
```

### 8.2 Performance Profiling

```python
import time

class PerformanceProfiler:
    """Simple query profiler"""
    
    def __init__(self):
        self.query_count = 0
        self.start_time = time.time()
    
    def log(self, message):
        elapsed = time.time() - self.start_time
        print(f"[{elapsed:.3f}s] {message}")
    
    def profile_method(self, method, *args, **kwargs):
        """Profile a method execution"""
        start_queries = self.env.cr.sql_log_count if hasattr(self.env.cr, 'sql_log_count') else 0
        start_time = time.time()
        
        result = method(*args, **kwargs)
        
        end_time = time.time()
        end_queries = self.env.cr.sql_log_count if hasattr(self.env.cr, 'sql_log_count') else 0
        
        print(f"Method: {method.__name__}")
        print(f"Time: {end_time - start_time:.3f}s")
        print(f"Queries: {end_queries - start_queries}")
        
        return result
```

### 8.3 Slow Query Detection

```sql
-- Find slow queries in PostgreSQL
SELECT 
    query,
    calls,
    mean_time,
    max_time,
    total_time
FROM pg_stat_statements
WHERE mean_time > 100  -- queries taking > 100ms
ORDER BY mean_time DESC
LIMIT 20;
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Database Query Optimization Guide*
