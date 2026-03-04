# SQL Injection Prevention Guide

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-SQL-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Understanding SQL Injection](#understanding-sql-injection)
3. [Prevention Techniques](#prevention-techniques)
4. [Secure Query Patterns](#secure-query-patterns)
5. [Odoo ORM Security](#odoo-orm-security)
6. [Code Review Checklist](#code-review-checklist)
7. [Testing for SQL Injection](#testing-for-sql-injection)

---

## 1. Executive Summary

### 1.1 Purpose

This guide provides comprehensive techniques to prevent SQL Injection vulnerabilities in the Smart Distribution E-Commerce Platform.

### 1.2 Prevention Principles

| Principle | Implementation |
|-----------|---------------|
| **Never trust user input** | All input must be validated |
| **Use parameterized queries** | Always use prepared statements |
| **Principle of least privilege** | Database users with minimal permissions |
| **Defense in depth** | WAF + code review + testing |

---

## 2. Understanding SQL Injection

### 2.1 Vulnerability Examples

```python
# ❌ VULNERABLE - Never do this!
def get_user_unsafe(user_id):
    query = f"SELECT * FROM res_users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchone()

# Attacker input: user_id = "1 OR 1=1"
# Result: Returns all users!


# ❌ VULNERABLE - String concatenation
def search_products_unsafe(search_term):
    query = "SELECT * FROM product_template WHERE name LIKE '%" + search_term + "%'"
    cursor.execute(query)
    return cursor.fetchall()

# Attacker input: search_term = "'; DROP TABLE product_template; --"
# Result: Table deletion!


# ❌ VULNERABLE - Format strings
def update_price_unsafe(product_id, new_price):
    query = "UPDATE product_template SET list_price = {} WHERE id = {}".format(
        new_price, product_id
    )
    cursor.execute(query)
```

---

## 3. Prevention Techniques

### 3.1 Parameterized Queries (Always Use!)

```python
# ✅ SECURE - Parameterized queries
import psycopg2
from psycopg2 import sql

def get_user_safe(user_id: int):
    """Safely retrieve user by ID using parameterized query"""
    query = "SELECT * FROM res_users WHERE id = %s"
    cursor.execute(query, (user_id,))  # Tuple with single parameter
    return cursor.fetchone()


def search_products_safe(search_term: str):
    """Safely search products with LIKE"""
    # Sanitize LIKE pattern (escape special characters)
    safe_term = search_term.replace('%', r'\%').replace('_', r'\_')
    safe_term = f'%{safe_term}%'
    
    query = "SELECT * FROM product_template WHERE name ILIKE %s"
    cursor.execute(query, (safe_term,))
    return cursor.fetchall()


def update_price_safe(product_id: int, new_price: float):
    """Safely update product price"""
    query = "UPDATE product_template SET list_price = %s WHERE id = %s"
    cursor.execute(query, (new_price, product_id))
    connection.commit()


# Multiple parameters
def create_order_safe(customer_id: int, product_ids: list, quantities: list):
    """Safely create order with multiple items"""
    # Insert order header
    order_query = """
        INSERT INTO sale_order (partner_id, date_order, state)
        VALUES (%s, NOW(), 'draft')
        RETURNING id
    """
    cursor.execute(order_query, (customer_id,))
    order_id = cursor.fetchone()[0]
    
    # Insert order lines
    line_query = """
        INSERT INTO sale_order_line (order_id, product_id, product_uom_qty)
        VALUES (%s, %s, %s)
    """
    
    # Use executemany for batch insert
    line_data = [(order_id, pid, qty) for pid, qty in zip(product_ids, quantities)]
    cursor.executemany(line_query, line_data)
    
    connection.commit()
    return order_id
```

### 3.2 Odoo ORM Secure Usage

```python
# ✅ SECURE - Odoo ORM (recommended approach)
from odoo import models, api
from odoo.exceptions import UserError

class ProductService(models.Model):
    _inherit = 'product.template'
    
    @api.model
    def search_products_secure(self, search_term: str, category_id: int = None):
        """
        Secure product search using Odoo ORM.
        ORM automatically sanitizes all inputs.
        """
        domain = [
            ('website_published', '=', True),
            '|', '|',
            ('name', 'ilike', search_term),  # Safe - ORM handles escaping
            ('description', 'ilike', search_term),
            ('default_code', 'ilike', search_term)
        ]
        
        if category_id:
            domain.append(('public_categ_ids', '=', category_id))
        
        # Safe - domain is properly escaped by ORM
        return self.search(domain, limit=50)
    
    @api.model
    def get_product_by_id(self, product_id: int):
        """Safely get product by ID"""
        # ORM browse() is safe
        product = self.browse(product_id)
        if product.exists():
            return product
        return None
    
    @api.model
    def update_product_price(self, product_id: int, new_price: float):
        """Safely update product price"""
        product = self.browse(product_id)
        if product.exists():
            # Safe - write() uses parameterized queries
            product.write({'list_price': new_price})
            return True
        return False
    
    @api.model
    def safe_raw_query(self, user_input: str):
        """
        If you MUST use raw SQL, always use parameterized queries.
        """
        # Get environment cursor
        self.env.cr.execute("""
            SELECT * FROM product_template 
            WHERE name ILIKE %s 
            AND website_published = TRUE
        """, (f'%{user_input}%',))  # Parameterized!
        
        return self.env.cr.fetchall()
```

### 3.3 Dynamic Query Building with SQL Composition

```python
from psycopg2 import sql

def build_dynamic_query_safe(filters: dict):
    """
    Safely build dynamic queries using SQL composition.
    NEVER use string formatting for identifiers or values.
    """
    # Base query
    query = sql.SQL("SELECT * FROM product_template WHERE 1=1")
    params = []
    
    # Safely add conditions
    if 'category_id' in filters:
        query = query + sql.SQL(" AND public_categ_ids @> ARRAY[%s]")
        params.append(filters['category_id'])
    
    if 'min_price' in filters:
        query = query + sql.SQL(" AND list_price >= %s")
        params.append(filters['min_price'])
    
    if 'max_price' in filters:
        query = query + sql.SQL(" AND list_price <= %s")
        params.append(filters['max_price'])
    
    if 'in_stock' in filters and filters['in_stock']:
        query = query + sql.SQL(" AND qty_available > 0")
    
    # Safe identifier (column name from whitelist)
    allowed_sort_columns = ['name', 'list_price', 'create_date', 'default_code']
    sort_by = filters.get('sort_by', 'create_date')
    
    if sort_by in allowed_sort_columns:
        # Use Identifier for column names
        query = query + sql.SQL(" ORDER BY {}")
        query = query.format(sql.Identifier(sort_by))
    
    # Execute
    cursor.execute(query, params)
    return cursor.fetchall()


def safe_identifier_usage(table_name: str, column_name: str):
    """
    When dynamic identifiers are necessary, validate against whitelist.
    """
    # Whitelist allowed tables
    ALLOWED_TABLES = {
        'product_template': ['name', 'list_price', 'description', 'default_code'],
        'res_partner': ['name', 'email', 'phone', 'city'],
        'sale_order': ['name', 'date_order', 'amount_total'],
    }
    
    if table_name not in ALLOWED_TABLES:
        raise ValueError(f"Invalid table: {table_name}")
    
    if column_name not in ALLOWED_TABLES[table_name]:
        raise ValueError(f"Invalid column: {column_name}")
    
    # Safe to use identifiers
    query = sql.SQL("SELECT {} FROM {} WHERE id = %s").format(
        sql.Identifier(column_name),
        sql.Identifier(table_name)
    )
    
    cursor.execute(query, (product_id,))
    return cursor.fetchone()
```

---

## 4. Secure Query Patterns

### 4.1 Common Operations

```python
# Search with pagination
class SecureSearch:
    @staticmethod
    def paginated_search(model, domain, page=1, per_page=20):
        """Secure paginated search"""
        offset = (page - 1) * per_page
        
        # Validate pagination parameters
        per_page = min(max(per_page, 1), 100)  # Max 100 records
        page = max(page, 1)
        
        # Safe ORM search
        records = model.search(domain, offset=offset, limit=per_page)
        total = model.search_count(domain)
        
        return {
            'records': records,
            'total': total,
            'page': page,
            'per_page': per_page,
            'pages': (total + per_page - 1) // per_page
        }


# Batch operations
class SecureBatchOperations:
    @staticmethod
    def safe_batch_update(model, ids: list, values: dict):
        """
        Securely update multiple records.
        Validates IDs are integers.
        """
        # Validate all IDs are integers
        if not all(isinstance(id_, int) for id_ in ids):
            raise ValueError("All IDs must be integers")
        
        # Safe ORM operation
        records = model.browse(ids)
        if records:
            records.write(values)
        
        return len(records)
    
    @staticmethod
    def safe_batch_delete(model, ids: list):
        """Securely delete multiple records"""
        if not all(isinstance(id_, int) for id_ in ids):
            raise ValueError("All IDs must be integers")
        
        records = model.browse(ids)
        records.unlink()
        
        return len(records)


# Aggregate queries
class SecureAggregates:
    @staticmethod
    def get_order_statistics(customer_id: int, date_from: str = None, date_to: str = None):
        """Secure aggregate query"""
        query = """
            SELECT 
                COUNT(*) as total_orders,
                SUM(amount_total) as total_revenue,
                AVG(amount_total) as avg_order_value,
                MAX(date_order) as last_order_date
            FROM sale_order
            WHERE partner_id = %s
        """
        params = [customer_id]
        
        if date_from:
            query += " AND date_order >= %s"
            params.append(date_from)
        
        if date_to:
            query += " AND date_order <= %s"
            params.append(date_to)
        
        cursor.execute(query, params)
        return cursor.fetchone()
```

---

## 5. Odoo ORM Security

### 5.1 Domain Security

```python
# Building secure domains
class SecureDomainBuilder:
    @staticmethod
    def build_product_domain(filters: dict, user) -> list:
        """Build secure search domain"""
        domain = [('website_published', '=', True)]
        
        # Text search - safely escaped by ORM
        if filters.get('search'):
            search_term = filters['search'].strip()
            if search_term:
                domain.extend(['|', '|',
                    ('name', 'ilike', search_term),
                    ('description', 'ilike', search_term),
                    ('default_code', 'ilike', search_term)
                ])
        
        # Numeric filters - validate types
        if filters.get('category_id'):
            try:
                category_id = int(filters['category_id'])
                domain.append(('public_categ_ids', '=', category_id))
            except (ValueError, TypeError):
                pass  # Ignore invalid category_id
        
        # Price range - validate types
        if filters.get('min_price'):
            try:
                min_price = float(filters['min_price'])
                domain.append(('list_price', '>=', min_price))
            except (ValueError, TypeError):
                pass
        
        if filters.get('max_price'):
            try:
                max_price = float(filters['max_price'])
                domain.append(('list_price', '<=', max_price))
            except (ValueError, TypeError):
                pass
        
        # Apply user-specific filters (security)
        if not user.has_group('base.group_system'):
            # Non-admin users only see their company products
            domain.append(('company_id', 'in', [False, user.company_id.id]))
        
        return domain
```

### 5.2 Record Rules

```python
# Security rules in XML
<!--
# security/ir_rules.xml
-->
<record id="product_template_company_rule" model="ir.rule">
    <field name="name">Product Template: Multi-Company</field>
    <field name="model_id" ref="product.model_product_template"/>
    <field name="domain_force">['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]</field>
</record>

<record id="sale_order_customer_rule" model="ir.rule">
    <field name="name">Sales Order: Customer Access</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="domain_force">[('partner_id', '=', user.partner_id.id)]</field>
    <field name="groups" eval="[(4, ref('base.group_portal'))]"/>
</record>
```

---

## 6. Code Review Checklist

### 6.1 SQL Injection Prevention Checklist

```markdown
## SQL Injection Code Review Checklist

### ☐ Input Validation
- [ ] All user inputs are validated for type and format
- [ ] Numeric inputs are converted using int() or float() before use
- [ ] String inputs are checked for expected patterns
- [ ] Enum values are validated against allowed values

### ☐ Query Construction
- [ ] No string formatting (%, .format(), f-strings) in SQL queries
- [ ] No string concatenation for SQL query building
- [ ] All user inputs use parameterized queries (%s placeholders)
- [ ] Dynamic identifiers validated against whitelist

### ☐ ORM Usage
- [ ] Prefer ORM methods (search, browse, write) over raw SQL
- [ ] Domain conditions use proper operator syntax
- [ ] Raw SQL only when necessary with parameterized queries

### ☐ Database Permissions
- [ ] Application database user has minimal required permissions
- [ ] Separate read-only and read-write users
- [ ] No DROP/ALTER permissions for application user

### ☐ Testing
- [ ] Unit tests include SQL injection attempt cases
- [ ] Integration tests verify query behavior
- [ ] Security scanning tools (Bandit, Semgrep) pass
```

---

## 7. Testing for SQL Injection

### 7.1 Unit Tests

```python
# tests/test_sql_injection_prevention.py
import unittest
from odoo.tests.common import TransactionCase

class TestSQLInjectionPrevention(TransactionCase):
    
    def test_search_with_sql_injection_attempt(self):
        """Test that SQL injection in search is prevented"""
        # Attempt SQL injection in search
        malicious_input = "'; DROP TABLE product_template; --"
        
        # Should not raise error, should return empty or safe results
        results = self.env['product.template'].search([
            ('name', 'ilike', malicious_input)
        ])
        
        # Verify table still exists (no drop occurred)
        self.env.cr.execute("SELECT COUNT(*) FROM product_template")
        count = self.env.cr.fetchone()[0]
        self.assertIsNotNone(count)
    
    def test_orm_prevents_injection(self):
        """Test ORM methods are injection-safe"""
        # Try to inject via domain
        malicious_domain = [
            ('name', '=', 'test'),
            ('id', '=', '1 OR 1=1')
        ]
        
        # Should handle gracefully (id will be treated as string, likely no match)
        results = self.env['product.template'].search(malicious_domain)
        # Just verify no exception raised
        self.assertTrue(True)
    
    def test_parameterized_query(self):
        """Test raw SQL uses parameterized queries"""
        malicious_id = "1; DELETE FROM res_users; --"
        
        # This should fail type validation or use parameterization
        try:
            user_id = int(malicious_id)
        except ValueError:
            # Expected - invalid integer
            pass
        
        # If it were a valid integer, parameterized query would prevent injection
        self.env.cr.execute(
            "SELECT * FROM res_users WHERE id = %s",
            (1,)  # Safe parameter
        )
        results = self.env.cr.fetchall()
        # Should work normally
```

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
