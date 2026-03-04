# ORM Usage Best Practices

**Document ID:** SD-BE-004  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Search Operations](#2-search-operations)
3. [Create Operations](#3-create-operations)
4. [Write Operations](#4-write-operations)
5. [Browse and Read](#5-browse-and-read)
6. [Compute Fields](#6-compute-fields)
7. [Related Fields](#7-related-fields)
8. [Performance Optimization](#8-performance-optimization)
9. [Transaction Management](#9-transaction-management)
10. [Common Patterns](#10-common-patterns)

---

## 1. Introduction

This document provides best practices for using the Odoo 19 ORM (Object-Relational Mapping) effectively. Following these practices ensures optimal performance, maintainability, and data integrity.

### 1.1 ORM Overview

The Odoo ORM provides an abstraction layer over PostgreSQL, allowing developers to:
- Interact with database using Python objects
- Ensure data integrity through model constraints
- Implement business logic in a database-agnostic way
- Optimize queries automatically

### 1.2 When to Use ORM vs Raw SQL

| Scenario | Recommendation | Reason |
|----------|---------------|--------|
| Standard CRUD | ORM | Automatic caching, validation, security |
| Simple aggregations | ORM `read_group` | Optimized, readable |
| Complex reports | Raw SQL | Better performance for complex joins |
| Large data imports | Raw SQL + COPY | Much faster than ORM |
| Simple lookups | ORM | Cleaner code, proper caching |

---

## 2. Search Operations

### 2.1 Basic Search Patterns

```python
# Good: Use specific domain
products = self.env['product.template'].search([
    ('website_published', '=', True),
    ('sale_ok', '=', True),
    ('qty_available', '>', 0),
])

# Bad: Fetch all then filter in Python
all_products = self.env['product.template'].search([])
published_products = [p for p in all_products if p.website_published]

# Good: Limit results when possible
recent_orders = self.env['sale.order'].search(
    [('create_date', '>=', fields.Date.today() - timedelta(days=7))],
    limit=100,
    order='create_date desc'
)

# Good: Use search_count for counts only
count = self.env['sale.order'].search_count([('state', '=', 'draft')])
# Instead of: len(self.env['sale.order'].search([('state', '=', 'draft')]))
```

### 2.2 Domain Operators

```python
# AND (default) - all conditions must match
domain = [
    ('state', '=', 'draft'),
    ('partner_id', '=', customer_id),
]

# OR - any condition can match
domain = [
    '|',
    ('name', 'ilike', search_term),
    ('default_code', 'ilike', search_term),
]

# Complex: Multiple OR conditions
domain = [
    '|', '|',
    ('name', 'ilike', term),
    ('description', 'ilike', term),
    ('default_code', 'ilike', term),
]

# Complex: Mix of AND and OR
domain = [
    '&',
    ('state', '=', 'sale'),
    '|',
    ('partner_id', '=', partner_id),
    ('user_id', '=', user_id),
]
```

### 2.3 Common Domain Operators

```python
# Comparison operators
('field', '=', value)           # Equal
('field', '!=', value)          # Not equal
('field', '>', value)           # Greater than
('field', '>=', value)          # Greater or equal
('field', '<', value)           # Less than
('field', '<=', value)          # Less or equal

# String operators
('field', 'ilike', value)       # Case-insensitive contains
('field', 'like', value)        # Case-sensitive contains
('field', '=ilike', value)      # Case-insensitive equal
('field', 'not ilike', value)   # Not contains

# List operators
('field', 'in', [v1, v2])       # In list
('field', 'not in', [v1, v2])   # Not in list

# Special operators
('field', '=', False)           # Is null / not set
('field', '!=', False)          # Is not null / is set
('field', '=?', value)          # If value is truthy, check equality
```

---

## 3. Create Operations

### 3.1 Single Record Creation

```python
# Good: Create with all required values
order = self.env['sale.order'].create({
    'partner_id': partner.id,
    'ecommerce_channel': 'd2c',
    'order_line': [
        (0, 0, {'product_id': product1.id, 'product_uom_qty': 2}),
        (0, 0, {'product_id': product2.id, 'product_uom_qty': 1}),
    ]
})

# Bad: Create then write multiple times
order = self.env['sale.order'].create({'partner_id': partner.id})
order.write({'ecommerce_channel': 'd2c'})
for line in lines:
    order.write({'order_line': [(0, 0, line)]})
```

### 3.2 Batch Creation

```python
# Good: Use create with list for batch creation
order_values = []
for data in order_data_list:
    order_values.append({
        'partner_id': data['partner_id'],
        'order_line': [(0, 0, {
            'product_id': line['product_id'],
            'product_uom_qty': line['qty'],
        }) for line in data['lines']],
    })

orders = self.env['sale.order'].create(order_values)

# Even Better: For very large batches, consider SQL COPY
```

### 3.3 Create with Default Values

```python
# Use context to set default values
order = self.env['sale.order'].with_context(
    default_ecommerce_channel='d2c',
    default_partner_id=partner.id,
).create({
    'order_line': [...]
})

# Or use default_get
defaults = self.env['sale.order'].default_get([
    'ecommerce_channel',
    'warehouse_id',
])
defaults.update({'partner_id': partner.id})
order = self.env['sale.order'].create(defaults)
```

---

## 4. Write Operations

### 4.1 Update Single Record

```python
# Good: Single write with all changes
order.write({
    'state': 'sent',
    'date_order': fields.Datetime.now(),
    'note': 'Order confirmed by customer',
})

# Bad: Multiple writes
order.write({'state': 'sent'})
order.write({'date_order': fields.Datetime.now()})
order.write({'note': 'Order confirmed by customer'})
```

### 4.2 Update Multiple Records

```python
# Good: Update all matching records at once
self.env['sale.order'].search([
    ('state', '=', 'draft'),
    ('create_date', '<', fields.Date.today()),
]).write({'state': 'cancel'})

# Good: Use filtered to exclude already correct records
orders = self.env['sale.order'].search([('state', '=', 'draft')])
orders_to_cancel = orders.filtered(lambda o: o.amount_total == 0)
orders_to_cancel.write({'state': 'cancel'})
```

### 4.3 Command Tuples for Relational Fields

```python
# One2many and Many2many command tuples

# (0, 0, values) - Create new record and link
order.write({
    'order_line': [(0, 0, {
        'product_id': product.id,
        'product_uom_qty': 1,
    })]
})

# (1, id, values) - Update linked record
order.write({
    'order_line': [(1, line_id, {'product_uom_qty': 5})]
})

# (2, id, 0) - Remove and delete linked record
order.write({'order_line': [(2, line_id, 0)]})

# (3, id, 0) - Unlink but don't delete (Many2many only)
partner.write({'category_id': [(3, category_id, 0)]})

# (4, id, 0) - Link existing record (Many2many only)
partner.write({'category_id': [(4, category_id, 0)]})

# (5, 0, 0) - Unlink all (Many2many only)
partner.write({'category_id': [(5, 0, 0)]})

# (6, 0, ids) - Replace with list of records
partner.write({'category_id': [(6, 0, [cat1_id, cat2_id])]})
```

---

## 5. Browse and Read

### 5.1 Browse vs Search

```python
# Use browse when you have IDs
product = self.env['product.template'].browse(product_id)
if product.exists():  # Always check existence!
    print(product.name)

# Use search when you need to query
products = self.env['product.template'].search([
    ('categ_id', '=', category_id)
])

# Good: Browse multiple IDs at once
products = self.env['product.template'].browse([id1, id2, id3])
for product in products:
    if product.exists():
        print(product.name)
```

### 5.2 Read Method

```python
# Good: Use read for specific fields and serialization
order_data = order.read(['name', 'partner_id', 'amount_total'])[0]
# Returns: {'id': 1, 'name': 'SO001', 'partner_id': (1, 'Customer'), 'amount_total': 1000.0}

# Good: Use read with load=False for raw values
order_data = order.read(['name', 'partner_id'], load=False)[0]
# Returns: {'id': 1, 'name': 'SO001', 'partner_id': 1}

# Bad: Using read when direct access works
name = order.read(['name'])[0]['name']  # Don't do this
name = order.name  # Do this instead
```

### 5.3 Prefetching

```python
# Good: Prefetch related data
orders = self.env['sale.order'].search([])
# Prefetch order lines to avoid N+1
orders.mapped('order_line')

# Now iterate without additional queries
for order in orders:
    for line in order.order_line:
        print(line.name)

# Good: Use with_context(prefetch_fields=False) for memory efficiency
huge_recordset = self.env['sale.order'].search([])
for order in huge_recordset.with_context(prefetch_fields=False):
    # Process one at a time without caching all
    process(order)
```

---

## 6. Compute Fields

### 6.1 Compute Method Best Practices

```python
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    total_weight = fields.Float(
        string='Total Weight',
        compute='_compute_total_weight',
        store=True,
        digits=(16, 2)
    )
    
    @api.depends('order_line.product_id', 'order_line.product_uom_qty')
    def _compute_total_weight(self):
        """Compute total weight of order."""
        for order in self:
            weight = sum(
                line.product_id.weight * line.product_uom_qty
                for line in order.order_line
            )
            order.total_weight = weight
```

### 6.2 Store Computed Fields

```python
# Store computed fields that are:
# 1. Frequently searched
# 2. Used in reports
# 3. Displayed in lists
# 4. Need to be exported

class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    ecommerce_stock_qty = fields.Float(
        string='E-Commerce Stock',
        compute='_compute_ecommerce_stock',
        store=True,  # Store for searching and grouping
        index=True,  # Index for faster queries
    )
    
    @api.depends('qty_available', 'safety_stock')
    def _compute_ecommerce_stock(self):
        for product in self:
            product.ecommerce_stock_qty = max(
                0.0,
                product.qty_available - product.safety_stock
            )
```

### 6.3 Inverse Methods

```python
class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    markup_percentage = fields.Float(
        string='Markup %',
        compute='_compute_markup_percentage',
        inverse='_set_markup_percentage',
    )
    
    @api.depends('standard_price', 'list_price')
    def _compute_markup_percentage(self):
        for product in self:
            if product.standard_price:
                product.markup_percentage = (
                    (product.list_price - product.standard_price) 
                    / product.standard_price * 100
                )
            else:
                product.markup_percentage = 0.0
    
    def _set_markup_percentage(self):
        for product in self:
            product.list_price = product.standard_price * (
                1 + product.markup_percentage / 100
            )
```

---

## 7. Related Fields

### 7.1 Related Field Usage

```python
class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'
    
    # Good: Related field for display
    partner_name = fields.Char(
        related='order_id.partner_id.name',
        string='Customer',
        store=False,  # Don't store if not needed for search
        readonly=True,
    )
    
    # Good: Store related field if used for searching
    partner_phone = fields.Char(
        related='order_id.partner_id.phone',
        string='Customer Phone',
        store=True,
        index=True,
    )
```

### 7.2 Related Field Considerations

```python
# Pros:
# - Automatic value updates
# - No need for compute method
# - Clean and readable

# Cons:
# - Chained reads can be slow
# - Stored related fields need database updates

# Alternative: Compute method for complex logic
customer_tier = fields.Selection(
    compute='_compute_customer_tier',
    store=True,
)

@api.depends('order_id.partner_id')
def _compute_customer_tier(self):
    for line in self:
        # Complex logic here
        if line.order_id.partner_id.total_invoiced > 100000:
            line.customer_tier = 'gold'
        else:
            line.customer_tier = 'silver'
```

---

## 8. Performance Optimization

### 8.1 Avoiding N+1 Queries

```python
# Bad: N+1 query problem
orders = self.env['sale.order'].search([])
for order in orders:
    for line in order.order_line:  # Query for each order!
        print(line.product_id.name)  # Query for each line!

# Good: Prefetch related data
orders = self.env['sale.order'].search([])
orders.order_line.product_id  # Prefetch in batches
for order in orders:
    for line in order.order_line:
        print(line.product_id.name)  # No additional queries

# Good: Use mapped for aggregations
total = orders.mapped('order_line').mapped('price_subtotal')
# Instead of nested loops
```

### 8.2 Efficient Aggregation

```python
# Good: Use read_group for aggregations
result = self.env['sale.order'].read_group(
    domain=[('state', '=', 'sale')],
    fields=['amount_total:sum', 'partner_id'],
    groupby=['partner_id'],
)
# Returns: [{'partner_id': (1, 'Customer'), 'amount_total': 50000, ...}]

# Good: Use search_count for counting
count = self.env['product.template'].search_count([
    ('qty_available', '>', 0)
])

# Good: Use _read_group for raw aggregation
self.env.cr.execute("""
    SELECT partner_id, SUM(amount_total)
    FROM sale_order
    WHERE state = 'sale'
    GROUP BY partner_id
""")
```

### 8.3 Pagination for Large Recordsets

```pythonndef get_products_page(self, page=1, per_page=20):
    """Get paginated products."""
    offset = (page - 1) * per_page
    
    products = self.env['product.template'].search(
        [('website_published', '=', True)],
        limit=per_page,
        offset=offset,
        order='name',
    )
    
    total_count = self.env['product.template'].search_count([
        ('website_published', '=', True)
    ])
    
    return {
        'products': products,
        'page': page,
        'per_page': per_page,
        'total': total_count,
        'total_pages': (total_count + per_page - 1) // per_page,
    }
```

### 8.4 Lazy Loading vs Eager Loading

```python
# Lazy loading (default) - good for memory
orders = self.env['sale.order'].search([])  # No data loaded yet
first_order = orders[0]  # Loads only first record

# Eager loading with prefetch
orders = self.env['sale.order'].search([])
orders.mapped('order_line')  # Pre-loads all order lines

# Avoid loading all fields
orders = self.env['sale.order'].search([])
order_data = orders.read(['name', 'partner_id', 'amount_total'])
```

---

## 9. Transaction Management

### 9.1 Automatic Transactions

```python
# Odoo automatically wraps ORM operations in transactions
# Each HTTP request is one transaction

# Good: Let Odoo handle transactions
@http.route('/api/order', type='json', auth='user')
def create_order(self, **kwargs):
    order = request.env['sale.order'].create({...})
    order.action_confirm()
    return {'success': True, 'order_id': order.id}
    # Transaction committed automatically on success
    # Rolled back automatically on exception
```

### 9.2 Manual Transaction Control

```python
# Good: Use savepoints for partial rollback
from odoo.exceptions import UserError

def process_orders(self, order_ids):
    """Process multiple orders with individual error handling."""
    orders = self.env['sale.order'].browse(order_ids)
    
    for order in orders:
        try:
            # Create savepoint
            with self.env.cr.savepoint():
                order.action_confirm()
                order._create_invoices()
        except UserError as e:
            # Log error but continue with other orders
            _logger.warning(f'Failed to process {order.name}: {e}')
            continue
```

### 9.3 Commit and Rollback

```python
# Generally avoid manual commits - let Odoo manage transactions
# But sometimes necessary for long-running operations

def long_running_import(self, data):
    """Import large dataset with periodic commits."""
    for i, record_data in enumerate(data):
        self.env['import.record'].create(record_data)
        
        # Commit every 100 records
        if i % 100 == 0:
            self.env.cr.commit()
    
    # Final commit
    self.env.cr.commit()
```

---

## 10. Common Patterns

### 10.1 Singleton Pattern

```python
def action_confirm(self):
    """Ensure single record."""
    self.ensure_one()  # Raises error if not singleton
    
    # Now safe to use self as single record
    self.write({'state': 'confirmed'})
```

### 10.2 Template Method Pattern

```python
class MarketplaceConnector(models.AbstractModel):
    _name = 'marketplace.connector'
    _description = 'Marketplace Connector Base'
    
    def sync_orders(self):
        """Template method for order synchronization."""
        orders = self._fetch_orders()
        for order_data in orders:
            try:
                normalized = self._normalize_order(order_data)
                self._create_sale_order(normalized)
            except Exception as e:
                self._log_sync_error(order_data, e)
    
    def _fetch_orders(self):
        """Override in concrete implementation."""
        raise NotImplementedError()
    
    def _normalize_order(self, data):
        """Override in concrete implementation."""
        raise NotImplementedError()
```

### 10.3 Factory Pattern

```pythonnclass PaymentProvider(models.Model):
    _inherit = 'payment.provider'
    
    def get_payment_handler(self):
        """Factory method for payment handlers."""
        handlers = {
            'bkash': BkashPaymentHandler,
            'nagad': NagadPaymentHandler,
            'sslcommerz': SSLCommerzPaymentHandler,
        }
        
        handler_class = handlers.get(self.code)
        if not handler_class:
            raise ValueError(f'Unknown payment provider: {self.code}')
        
        return handler_class(self)
```

### 10.4 Observer Pattern (with Odoo Bus)

```python
# Emit event
self.env['bus.bus']._sendone(
    self.env.user.partner_id,
    'order/confirmed',
    {'order_id': order.id}
)

# Listen for events (in JavaScript frontend)
```

### 10.5 Repository Pattern

```python
class ProductRepository:
    """Repository for product operations."""
    
    def __init__(self, env):
        self.env = env
    
    def get_by_sku(self, sku):
        """Find product by SKU."""
        return self.env['product.product'].search([
            ('default_code', '=', sku)
        ], limit=1)
    
    def get_published(self, category=None, limit=20):
        """Get published products."""
        domain = [('website_published', '=', True)]
        if category:
            domain.append(('public_categ_ids', '=', category))
        return self.env['product.template'].search(domain, limit=limit)
    
    def update_stock(self, product_id, quantity):
        """Update product stock."""
        product = self.env['product.product'].browse(product_id)
        product.qty_available = quantity
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of ORM Usage Best Practices Document*
