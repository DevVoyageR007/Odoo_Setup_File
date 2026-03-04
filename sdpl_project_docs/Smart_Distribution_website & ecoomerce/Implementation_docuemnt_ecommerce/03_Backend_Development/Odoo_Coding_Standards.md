# Odoo Coding Standards

**Document ID:** SD-BE-003  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Python Style Guidelines](#2-python-style-guidelines)
3. [Model Coding Standards](#3-model-coding-standards)
4. [Controller Coding Standards](#4-controller-coding-standards)
5. [View Coding Standards](#5-view-coding-standards)
6. [Security Coding Standards](#6-security-coding-standards)
7. [Documentation Standards](#7-documentation-standards)
8. [Import Organization](#8-import-organization)
9. [Naming Conventions](#9-naming-conventions)
10. [Code Review Checklist](#10-code-review-checklist)

---

## 1. Introduction

This document establishes coding standards for Python development in Odoo 19 CE custom modules for Smart Distribution E-Commerce. These standards ensure code consistency, readability, and maintainability.

### 1.1 Standards Sources

- PEP 8 - Python Style Guide
- OCA (Odoo Community Association) Guidelines
- Google Python Style Guide
- Smart Distribution Project Conventions

### 1.2 Applicability

All Python code in the following modules:
- `sd_ecommerce_website`
- `sd_marketplace_integration`
- `sd_payment_bd`
- `sd_courier_integration`
- `sd_inventory_sync`

---

## 2. Python Style Guidelines

### 2.1 Line Length and Formatting

```python
# Maximum line length: 88 characters (Black formatter default)
# Indentation: 4 spaces (no tabs)

# Good: Within line limit
def calculate_landed_cost(self, product_cost, shipping_cost, duty_amount):
    """Calculate total landed cost including all fees."""
    return product_cost + shipping_cost + duty_amount

# Bad: Exceeds line limit
def calculate_landed_cost(self, product_cost, shipping_cost, duty_amount, insurance_cost, handling_fee):
    """Calculate total landed cost including all fees."""
    return product_cost + shipping_cost + duty_amount + insurance_cost + handling_fee

# Good: Proper line breaking
def calculate_landed_cost(
    self,
    product_cost: float,
    shipping_cost: float,
    duty_amount: float,
    insurance_cost: float,
    handling_fee: float
) -> float:
    """Calculate total landed cost including all fees."""
    return (
        product_cost + 
        shipping_cost + 
        duty_amount + 
        insurance_cost + 
        handling_fee
    )
```

### 2.2 Blank Lines

```python
# Top-level definitions: 2 blank lines
class SaleOrder(models.Model):
    _inherit = 'sale.order'


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'


# Method definitions: 1 blank line
class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    def method_one(self):
        pass
    
    def method_two(self):
        pass


# Inside methods: Use sparingly for logical separation
def complex_method(self):
    # Section 1: Validation
    self._validate_inputs()
    
    # Section 2: Processing
    result = self._process_data()
    
    # Section 3: Cleanup
    self._cleanup()
    
    return result
```

### 2.3 Whitespace

```python
# Good: Proper whitespace around operators
x = 1 + 2
y = (a + b) * (c - d)

# Bad: No whitespace
x=1+2
y=(a+b)*(c-d)

# Good: Whitespace after commas
def my_function(arg1, arg2, arg3):
    my_list = [1, 2, 3, 4]
    my_dict = {'key': 'value', 'key2': 'value2'}

# Good: No whitespace inside brackets
my_list = [1, 2, 3]
my_dict = {'key': 'value'}
```

---

## 3. Model Coding Standards

### 3.1 Model Definition Order

```python
class ProductTemplate(models.Model):
    """
    Product Template - E-Commerce Extension
    
    Extends product.template with e-commerce specific fields
    and functionality for the Smart Distribution platform.
    """
    
    # ==================== MODEL METADATA ====================
    _name = 'product.template'  # Only for new models
    _inherit = 'product.template'  # For extending existing
    _description = 'Product Template - E-Commerce Extension'
    _order = 'name asc'
    _rec_name = 'display_name'
    
    # ==================== CONSTANTS ====================
    DEFAULT_SAFETY_STOCK = 10.0
    MAX_IMAGES = 10
    
    # ==================== FIELDS ====================
    # 1. Simple fields (Char, Boolean, Integer, Float)
    # 2. Date/DateTime fields
    # 3. Selection fields
    # 4. Relational fields (Many2one, One2many, Many2many)
    # 5. Related fields
    # 6. Computed fields
    
    # Simple fields
    website_slug = fields.Char(
        string='URL Slug',
        index=True,
        help='SEO-friendly URL identifier'
    )
    
    is_featured = fields.Boolean(
        string='Featured Product',
        default=False
    )
    
    priority = fields.Integer(
        string='Display Priority',
        default=0
    )
    
    rating_avg = fields.Float(
        string='Average Rating',
        digits=(2, 1),
        default=0.0
    )
    
    # Date fields
    publish_date = fields.Date(
        string='Publish Date',
        default=fields.Date.today
    )
    
    last_synced = fields.Datetime(
        string='Last Synced',
        readonly=True
    )
    
    # Selection fields
    availability_status = fields.Selection([
        ('in_stock', 'In Stock'),
        ('low_stock', 'Low Stock'),
        ('out_of_stock', 'Out of Stock'),
        ('pre_order', 'Pre-Order'),
    ], 
        string='Availability',
        default='in_stock',
        required=True
    )
    
    # Relational fields
    category_id = fields.Many2one(
        'product.public.category',
        string='Website Category',
        ondelete='restrict',
        index=True
    )
    
    image_ids = fields.One2many(
        'product.image',
        'product_tmpl_id',
        string='Additional Images'
    )
    
    tag_ids = fields.Many2many(
        'product.tag',
        'product_tag_rel',
        'product_id',
        'tag_id',
        string='Tags'
    )
    
    # Related fields
    category_name = fields.Char(
        related='category_id.name',
        string='Category Name',
        store=True
    )
    
    # Computed fields
    ecommerce_stock_qty = fields.Float(
        string='E-Commerce Stock',
        compute='_compute_ecommerce_stock',
        store=True
    )
    
    # ==================== COMPUTE METHODS ====================
    @api.depends('qty_available', 'safety_stock')
    def _compute_ecommerce_stock(self):
        """Calculate available stock for e-commerce sales."""
        for product in self:
            product.ecommerce_stock_qty = max(
                0.0,
                product.qty_available - product.safety_stock
            )
    
    # ==================== CONSTRAINTS ====================
    @api.constrains('website_slug')
    def _check_website_slug(self):
        """Validate URL slug format."""
        for product in self:
            if product.website_slug:
                if not re.match(r'^[a-z0-9-]+$', product.website_slug):
                    raise ValidationError(
                        'URL slug can only contain lowercase letters, numbers, and hyphens.'
                    )
    
    # ==================== ONCHANGE METHODS ====================
    @api.onchange('list_price', 'standard_price')
    def _onchange_price(self):
        """Warn if selling price is below cost."""
        if self.list_price < self.standard_price:
            return {
                'warning': {
                    'title': 'Warning',
                    'message': 'Selling price is below cost price!'
                }
            }
    
    # ==================== ORM OVERRIDES ====================
    @api.model_create_multi
    def create(self, vals_list):
        """Override create to set default values."""
        for vals in vals_list:
            if not vals.get('website_slug') and vals.get('name'):
                vals['website_slug'] = self._generate_slug(vals['name'])
        
        return super(ProductTemplate, self).create(vals_list)
    
    def write(self, vals):
        """Override write to track changes."""
        result = super(ProductTemplate, self).write(vals)
        
        if 'ecommerce_stock_qty' in vals:
            self._trigger_inventory_sync()
        
        return result
    
    def unlink(self):
        """Override unlink to prevent deletion of published products."""
        for product in self:
            if product.website_published and product.sale_order_line_ids:
                raise UserError(
                    f'Cannot delete product "{product.name}" '
                    'because it has sales history.'
                )
        return super(ProductTemplate, self).unlink()
    
    # ==================== ACTION METHODS ====================
    def action_publish(self):
        """Publish product to website."""
        self.ensure_one()
        self.write({'website_published': True})
    
    def action_unpublish(self):
        """Unpublish product from website."""
        self.ensure_one()
        self.write({'website_published': False})
    
    # ==================== PRIVATE METHODS ====================
    def _generate_slug(self, name):
        """Generate URL slug from product name."""
        import re
        slug = name.lower()
        slug = re.sub(r'[^a-z0-9-]', '-', slug)
        slug = re.sub(r'-+', '-', slug)
        return slug.strip('-')
    
    def _trigger_inventory_sync(self):
        """Trigger inventory synchronization."""
        # Implementation here
        pass
```

### 3.2 Method Naming Conventions

| Prefix | Purpose | Example |
|--------|---------|---------|
| `_compute_` | Computed field methods | `_compute_total_amount` |
| `_onchange_` | Onchange handlers | `_onchange_product_id` |
| `_check_` | Constraint validators | `_check_date_range` |
| `_inverse_` | Inverse compute methods | `_inverse_partner_id` |
| `action_` | User-triggered actions | `action_confirm` |
| `cron_` | Scheduled job methods | `cron_sync_inventory` |
| `_prepare_` | Data preparation | `_prepare_invoice_values` |
| `_get_` | Data retrieval | `_get_delivery_price` |
| `_validate_` | Validation logic | `_validate_email` |
| `_generate_` | Generation methods | `_generate_reference` |

---

## 4. Controller Coding Standards

### 4.1 Controller Structure

```python
from odoo import http
from odoo.http import request
import logging

_logger = logging.getLogger(__name__)


class EcommerceAPIController(http.Controller):
    """
    E-Commerce REST API Controller
    
    Provides REST endpoints for the Next.js frontend.
    All methods return JSON responses.
    """
    
    # ==================== CONSTANTS ====================
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100
    
    # ==================== PRODUCT ENDPOINTS ====================
    @http.route('/api/v1/products', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def list_products(self, **kwargs):
        """
        List products with filtering and pagination.
        
        Query Parameters:
            category (int): Category ID filter
            search (str): Search term
            page (int): Page number (default: 1)
            limit (int): Items per page (default: 20, max: 100)
        
        Returns:
            JSON response with products and pagination
        """
        try:
            # Parse and validate parameters
            params = self._parse_list_params(kwargs)
            
            # Build search domain
            domain = self._build_product_domain(params)
            
            # Execute query
            Product = request.env['product.template'].sudo()
            total_count = Product.search_count(domain)
            products = Product.search(
                domain,
                limit=params['limit'],
                offset=params['offset'],
                order=params['order']
            )
            
            # Serialize and return
            return self._json_response({
                'success': True,
                'data': {
                    'products': [self._serialize_product(p) for p in products],
                    'pagination': self._build_pagination(
                        params['page'], params['limit'], total_count
                    )
                }
            })
            
        except ValueError as e:
            _logger.warning(f'Invalid parameter: {e}')
            return self._error_response(str(e), 400)
        except Exception as e:
            _logger.exception('Error listing products')
            return self._error_response('Internal server error', 500)
    
    # ==================== HELPER METHODS ====================
    def _parse_list_params(self, kwargs):
        """Parse and validate list parameters."""
        page = max(1, int(kwargs.get('page', 1)))
        limit = min(self.MAX_PAGE_SIZE, max(1, int(kwargs.get('limit', self.DEFAULT_PAGE_SIZE))))
        
        return {
            'page': page,
            'limit': limit,
            'offset': (page - 1) * limit,
            'order': kwargs.get('sort', 'create_date desc'),
            'category': kwargs.get('category'),
            'search': kwargs.get('search'),
        }
    
    def _build_product_domain(self, params):
        """Build search domain from parameters."""
        domain = [
            ('website_published', '=', True),
            ('sale_ok', '=', True)
        ]
        
        if params.get('category'):
            domain.append(('public_categ_ids', '=', int(params['category'])))
        
        if params.get('search'):
            search = params['search']
            domain.extend(['|', '|',
                ('name', 'ilike', search),
                ('description_sale', 'ilike', search),
                ('default_code', 'ilike', search)
            ])
        
        return domain
    
    def _serialize_product(self, product):
        """Serialize product record to dictionary."""
        return {
            'id': product.id,
            'name': product.name,
            'slug': product.website_slug,
            'price': product.list_price,
            'stock': product.ecommerce_stock_qty,
        }
    
    def _build_pagination(self, page, limit, total):
        """Build pagination metadata."""
        return {
            'page': page,
            'limit': limit,
            'total': total,
            'total_pages': (total + limit - 1) // limit,
            'has_next': page * limit < total,
            'has_prev': page > 1,
        }
    
    def _json_response(self, data, status=200):
        """Create JSON response."""
        return request.make_json_response(data, status=status)
    
    def _error_response(self, message, status=400, code=None):
        """Create error response."""
        return self._json_response({
            'success': False,
            'error': {
                'message': message,
                'code': code,
            }
        }, status=status)
```

### 4.2 Error Handling

```python
# Good: Comprehensive error handling
@http.route('/api/v1/orders', type='json', auth='user', methods=['POST'])
def create_order(self, **kwargs):
    """Create new order."""
    try:
        data = request.jsonrequest
        
        # Validate required fields
        required = ['partner_id', 'order_lines']
        missing = [f for f in required if f not in data]
        if missing:
            return {
                'success': False,
                'error': {
                    'code': 'MISSING_FIELDS',
                    'message': f'Missing required fields: {", ".join(missing)}'
                }
            }
        
        # Validate stock availability
        for line in data['order_lines']:
            product = request.env['product.product'].browse(line['product_id'])
            if product.qty_available < line['quantity']:
                return {
                    'success': False,
                    'error': {
                        'code': 'INSUFFICIENT_STOCK',
                        'message': f'Insufficient stock for {product.name}'
                    }
                }
        
        # Create order
        order = request.env['sale.order'].create({
            'partner_id': data['partner_id'],
            'order_line': [(0, 0, {
                'product_id': line['product_id'],
                'product_uom_qty': line['quantity'],
            }) for line in data['order_lines']]
        })
        
        return {
            'success': True,
            'data': {
                'order_id': order.id,
                'order_name': order.name,
            }
        }
        
    except Exception as e:
        _logger.exception('Error creating order')
        return {
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while processing your request'
            }
        }
```

---

## 5. View Coding Standards

### 5.1 XML Formatting

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data>
        <!-- Record definition with proper indentation -->
        <record id="view_product_template_form_inherit" model="ir.ui.view">
            <field name="name">product.template.form.inherit.ecommerce</field>
            <field name="model">product.template</field>
            <field name="inherit_id" ref="product.product_template_form_view"/>
            <field name="arch" type="xml">
                <!-- XPath with descriptive comment -->
                <!-- Add E-Commerce tab after General Information -->
                <xpath expr="//page[@name='general_information']" position="after">
                    <page string="E-Commerce" name="ecommerce">
                        <group>
                            <group string="Website Settings">
                                <field name="website_slug"/>
                                <field name="is_featured"/>
                            </group>
                        </group>
                    </page>
                </xpath>
            </field>
        </record>
    </data>
</odoo>
```

### 5.2 View Naming Conventions

| View Type | Naming Pattern | Example |
|-----------|---------------|---------|
| Form View | `view_<model>_form` | `view_product_template_form` |
| Tree View | `view_<model>_tree` | `view_sale_order_tree` |
| Search View | `view_<model>_search` | `view_res_partner_search` |
| Kanban View | `view_<model>_kanban` | `view_crm_lead_kanban` |
| Calendar View | `view_<model>_calendar` | `view_meeting_calendar` |
| Graph View | `view_<model>_graph` | `view_sales_graph` |

---

## 6. Security Coding Standards

### 6.1 Input Validation

```python
# Good: Always validate user input
@api.model
def create_customer(self, name, email, phone):
    """Create new customer with validation."""
    # Validate name
    if not name or len(name.strip()) < 2:
        raise ValidationError('Name must be at least 2 characters.')
    
    # Validate email format
    import re
    if email and not re.match(r'^[^@]+@[^@]+\.[^@]+$', email):
        raise ValidationError('Invalid email format.')
    
    # Validate phone (Bangladesh format)
    if phone and not re.match(r'^01[3-9]\d{8}$', phone):
        raise ValidationError('Invalid Bangladesh phone number.')
    
    return self.env['res.partner'].create({
        'name': name.strip(),
        'email': email,
        'phone': phone,
    })
```

### 6.2 SQL Injection Prevention

```python
# Bad: Never use string formatting for SQL
self.env.cr.execute(f"SELECT * FROM sale_order WHERE name = '{order_name}'")

# Good: Always use parameterized queries
self.env.cr.execute(
    "SELECT * FROM sale_order WHERE name = %s",
    (order_name,)
)

# Better: Use ORM whenever possible
order = self.env['sale.order'].search([('name', '=', order_name)])
```

### 6.3 Access Control

```python
# Good: Check user permissions
@api.model
def sensitive_operation(self):
    """Operation requiring elevated permissions."""
    if not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
        raise AccessError('Only E-Commerce Managers can perform this operation.')
    
    # Proceed with operation
    pass

# Good: Use sudo() sparingly and intentionally
def get_public_product_info(self, product_id):
    """Get product info for public access."""
    # Sudo is appropriate here for public API
    product = self.env['product.template'].sudo().browse(product_id)
    if not product.exists() or not product.website_published:
        return None
    return product
```

---

## 7. Documentation Standards

### 7.1 Docstring Format (Google Style)

```pythonndef calculate_discount(self, amount, percentage):
    """
    Calculate discounted amount.
    
    Args:
        amount (float): Original amount in BDT.
        percentage (float): Discount percentage (0-100).
    
    Returns:
        float: Discounted amount.
    
    Raises:
        ValidationError: If percentage is not between 0 and 100.
    
    Example:
        >>> order.calculate_discount(1000, 10)
        900.0
    """
    if not 0 <= percentage <= 100:
        raise ValidationError('Discount percentage must be between 0 and 100.')
    
    return amount * (1 - percentage / 100)


class InventorySyncManager(models.Model):
    """
    Manages inventory synchronization across all channels.
    
    This model orchestrates the synchronization of stock levels
    between Odoo and external marketplace platforms.
    
    Attributes:
        sync_frequency (int): Minutes between automatic syncs.
        last_sync (datetime): Timestamp of last successful sync.
    
    Example:
        >>> sync_manager = env['inventory.sync.manager'].create({
        ...     'sync_frequency': 15
        ... })
        >>> sync_manager.sync_to_all_channels()
    """
```

### 7.2 Inline Comments

```python
# Good: Explain WHY, not WHAT
# Reduce stock by safety buffer to prevent overselling
available_qty = max(0, qty_available - safety_stock)

# Bad: Explains what is obvious
# Calculate the maximum of 0 and quantity minus safety stock
available_qty = max(0, qty_available - safety_stock)

# Good: Complex algorithm explanation
# Use weighted average to account for different confidence levels
# from various data sources
weighted_score = (
    source1_score * 0.5 +
    source2_score * 0.3 +
    source3_score * 0.2
)
```

---

## 8. Import Organization

### 8.1 Import Order

```python
# 1. Standard library imports
import re
import json
import logging
from datetime import datetime, timedelta

# 2. Third-party imports
import requests
from cryptography.fernet import Fernet

# 3. Odoo imports
from odoo import models, fields, api, _, SUPERUSER_ID
from odoo.exceptions import ValidationError, UserError, AccessError
from odoo.http import request
from odoo.tools import float_compare, float_is_zero

# 4. Local imports (within same module)
from . import utils
from .constants import DEFAULT_TIMEOUT

_logger = logging.getLogger(__name__)
```

### 8.2 Import Styles

```python
# Good: Explicit imports
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

# Bad: Wildcard imports
from odoo import *
from odoo.exceptions import *

# Good: Group related imports
from odoo.tools import (
    float_compare,
    float_is_zero,
    float_round,
    format_amount,
)
```

---

## 9. Naming Conventions

### 9.1 General Naming

| Element | Convention | Example |
|---------|-----------|---------|
| Class names | PascalCase | `SaleOrder`, `ProductTemplate` |
| Method names | snake_case | `create_order`, `validate_email` |
| Variable names | snake_case | `order_line`, `customer_id` |
| Constants | UPPER_SNAKE_CASE | `DEFAULT_TIMEOUT`, `MAX_RETRIES` |
| Private methods | _leading_underscore | `_validate_input` |
| Model names | dot.notation | `sale.order`, `product.template` |

### 9.2 Model Naming

```python
# New model naming: sd_<module>_<model_name>
class EcommerceOrder(models.Model):
    _name = 'sd.ecommerce.order'
    _description = 'E-Commerce Order'

# Inheriting model: Use _inherit, no _name
class SaleOrder(models.Model):
    _inherit = 'sale.order'
```

### 9.3 Field Naming

```python
# Good: Descriptive field names
partner_id = fields.Many2one('res.partner', string='Customer')
order_date = fields.Date(string='Order Date')
total_amount = fields.Monetary(string='Total Amount')
is_urgent = fields.Boolean(string='Is Urgent')

# Bad: Abbreviated or unclear names
p_id = fields.Many2one('res.partner')
dt = fields.Date()
amt = fields.Float()
flag = fields.Boolean()
```

---

## 10. Code Review Checklist

### 10.1 Pre-Submission Checklist

- [ ] Code follows PEP 8 style guidelines
- [ ] All imports are organized correctly
- [ ] Docstrings added for all public methods/classes
- [ ] No hardcoded values (use constants/config)
- [ ] No debug print statements
- [ ] Proper error handling implemented
- [ ] Security vulnerabilities checked
- [ ] Unit tests written and passing
- [ ] No SQL injection vulnerabilities
- [ ] Access rights defined for new models

### 10.2 Review Focus Areas

1. **Functionality**: Does the code work as intended?
2. **Security**: Are there any security concerns?
3. **Performance**: Are there any performance bottlenecks?
4. **Maintainability**: Is the code easy to understand and modify?
5. **Testing**: Are there adequate tests?
6. **Documentation**: Is the code well-documented?

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Odoo Coding Standards Document*
