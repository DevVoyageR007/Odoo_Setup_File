# Module Development Guidelines

**Document ID:** SD-BE-002  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Module Development Lifecycle](#2-module-development-lifecycle)
3. [Directory Structure Standards](#3-directory-structure-standards)
4. [Manifest File Guidelines](#4-manifest-file-guidelines)
5. [Model Development](#5-model-development)
6. [Controller Development](#6-controller-development)
7. [View Development](#7-view-development)
8. [Security Implementation](#8-security-implementation)
9. [Testing Requirements](#9-testing-requirements)
10. [Deployment Guidelines](#10-deployment-guidelines)

---

## 1. Introduction

This document provides comprehensive guidelines for developing custom Odoo 19 CE modules for the Smart Distribution E-Commerce platform.

### 1.1 Scope

These guidelines apply to all custom modules:
- `sd_ecommerce_website`
- `sd_marketplace_integration`
- `sd_payment_bd`
- `sd_courier_integration`
- `sd_inventory_sync`

### 1.2 Development Principles

1. **DRY (Don't Repeat Yourself)**: Reuse code through inheritance
2. **KISS (Keep It Simple, Stupid)**: Simple solutions over complex ones
3. **SOLID Principles**: Follow object-oriented design principles
4. **Odoo Conventions**: Adhere to Odoo framework conventions
5. **Bangladesh Context**: Consider local business requirements

---

## 2. Module Development Lifecycle

### 2.1 Development Phases

```
Phase 1: Planning          Phase 2: Development
-----------------          --------------------
- Requirement analysis     - Model design
- Module structure         - Controller implementation
- Dependency mapping       - View creation
- API contract design      - Business logic
                           - Unit tests
                                 |
                                 v
Phase 4: Deployment        Phase 3: Testing
-------------------        ---------------
- Code review              - Integration tests
- Staging deployment       - Security testing
- Production release       - Performance testing
- Documentation update     - UAT
```

### 2.2 Version Control Workflow

```bash
# Branch naming convention
git checkout -b feature/SD-001-lc-management
git checkout -b bugfix/SD-045-credit-limit-calculation

# Commit message format
# [TYPE] Brief description (50 chars or less)
#
# Detailed explanation if needed, wrapped at 72 characters.
#
# References: SD-001, SD-002
```

---

## 3. Directory Structure Standards

### 3.1 Required Structure

```
sd_<module_name>/
├── __init__.py                      # Module initialization
├── __manifest__.py                  # Module metadata
│
├── models/                          # Business logic
│   ├── __init__.py
│   └── *.py                         # Model files
│
├── controllers/                     # HTTP endpoints
│   ├── __init__.py
│   └── *.py                         # Controller files
│
├── views/                           # UI definitions
│   ├── *.xml                        # View files
│   └── menu_items.xml               # Menu definitions
│
├── security/                        # Access control
│   ├── ir.model.access.csv          # Model permissions
│   └── <module>_security.xml        # Record rules
│
├── data/                            # Data files
│   ├── *.xml                        # Static data
│   └── cron_jobs.xml                # Scheduled jobs
│
├── demo/                            # Demo data
│   └── *.xml
│
├── static/                          # Web assets
│   ├── description/
│   │   └── icon.png                 # Module icon
│   └── src/
│       ├── js/                      # JavaScript
│       ├── css/                     # Stylesheets
│       └── xml/                     # QWeb templates
│
├── reports/                         # Report templates
│   └── *.xml
│
├── wizard/                          # Transient models
│   ├── __init__.py
│   └── *.py
│
├── tests/                           # Test suite
│   ├── __init__.py
│   └── test_*.py
│
└── i18n/                            # Translations
    ├── bn.po                        # Bangla
    └── <module>.pot                 # Template
```

### 3.2 File Naming Conventions

| File Type | Naming Pattern | Example |
|-----------|---------------|---------|
| Model files | `<model_name>.py` | `product_template.py` |
| Controller files | `<purpose>_controller.py` | `product_api_controller.py` |
| View files | `<model>_views.xml` | `product_template_views.xml` |
| Security files | `<module>_security.xml` | `sd_ecommerce_security.xml` |
| Data files | `<purpose>_data.xml` | `product_categories_data.xml` |
| Test files | `test_<feature>.py` | `test_product_catalog.py` |

---

## 4. Manifest File Guidelines

### 4.1 Complete Manifest Template

```python
{
    # IDENTITY
    'name': 'Smart Distribution Module Name',
    'version': '1.0.0',
    'category': 'E-Commerce',
    'sequence': 10,
    
    # DESCRIPTION
    'summary': 'Brief one-line description',
    'description': """
        Smart Distribution Module Name
        ================================
        
        This module provides:
        - Feature list
        - Usage instructions
        - Dependencies
    """,
    
    # METADATA
    'author': 'Smart Distribution (Pvt.) Ltd.',
    'website': 'https://smartdistributionbd.com',
    'maintainer': 'Smart Distribution IT Team',
    'license': 'LGPL-3',
    
    # DEPENDENCIES
    'depends': [
        'base',
        'web',
        'sale',
        'stock',
        'account',
        'website',
        'website_sale',
    ],
    
    # DATA FILES - Order matters!
    'data': [
        # Security first
        'security/ir.model.access.csv',
        'security/sd_module_security.xml',
        
        # Then data
        'data/ir_sequence_data.xml',
        'data/product_data.xml',
        'data/cron_jobs.xml',
        'data/email_templates.xml',
        
        # Then views
        'views/product_template_views.xml',
        'views/sale_order_views.xml',
        'views/menu_items.xml',
    ],
    
    # DEMO DATA
    'demo': [
        'demo/demo_products.xml',
        'demo/demo_customers.xml',
    ],
    
    # ASSETS
    'assets': {
        'web.assets_backend': [
            'sd_module/static/src/js/dashboard.js',
            'sd_module/static/src/css/dashboard.css',
        ],
    },
    
    # INSTALLATION
    'installable': True,
    'application': True,
    'auto_install': False,
    
    # EXTERNAL DEPENDENCIES
    'external_dependencies': {
        'python': [
            'requests',
            'cryptography',
            'redis',
            'celery',
        ],
    },
}
```

### 4.2 Version Numbering

Follow semantic versioning: **MAJOR.MINOR.PATCH**
- **MAJOR**: Incompatible API changes
- **MINOR**: New functionality (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

---

## 5. Model Development

### 5.1 Model Definition Standards

```python
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)


class SaleOrder(models.Model):
    """
    Sale Order - E-Commerce Extension
    
    Extends base sale.order to add e-commerce specific functionality:
    - Channel identification (D2C, marketplace)
    - External order tracking
    - Payment method storage
    - Delivery tracking
    """
    
    _inherit = 'sale.order'
    _description = 'Sales Order - E-Commerce Extension'
    
    # CONSTANTS
    CHANNEL_D2C = 'd2c'
    CHANNEL_ROKOMARI = 'rokomari'
    CHANNEL_FOODPANDA = 'foodpanda'
    CHANNEL_OTHOBA = 'othoba'
    CHANNEL_CHALDAL = 'chaldal'
    
    # FIELDS - Simple first, then relational, then computed
    
    # Selection fields
    ecommerce_channel = fields.Selection([
        (CHANNEL_D2C, 'D2C Website'),
        (CHANNEL_ROKOMARI, 'Rokomari.com'),
        (CHANNEL_FOODPANDA, 'Foodpanda'),
        (CHANNEL_OTHOBA, 'Othoba.com'),
        (CHANNEL_CHALDAL, 'Chaldal.com'),
    ], 
        string='E-Commerce Channel',
        default=CHANNEL_D2C,
        required=True,
        index=True,
        help='Source channel for this order'
    )
    
    # Char fields
    external_order_id = fields.Char(
        string='External Order ID',
        index=True,
        help='Order ID from marketplace platform'
    )
    external_order_url = fields.Char(
        string='External Order URL',
        help='Direct link to order on external platform'
    )
    tracking_number = fields.Char(
        string='Tracking Number',
        help='Courier tracking reference'
    )
    
    # Many2one fields
    courier_id = fields.Many2one(
        'delivery.carrier',
        string='Courier Service',
        help='Assigned courier for delivery'
    )
    
    # Computed fields
    tracking_url = fields.Char(
        string='Tracking URL',
        compute='_compute_tracking_url',
        store=False
    )
    is_ecommerce = fields.Boolean(
        string='Is E-Commerce Order',
        compute='_compute_is_ecommerce',
        store=True,
        index=True
    )
    
    # COMPUTE METHODS
    @api.depends('tracking_number', 'courier_id')
    def _compute_tracking_url(self):
        """Generate tracking URL from courier and tracking number"""
        for order in self:
            if order.courier_id and order.tracking_number:
                order.tracking_url = order.courier_id.get_tracking_url(
                    order.tracking_number
                )
            else:
                order.tracking_url = False
    
    @api.depends('ecommerce_channel')
    def _compute_is_ecommerce(self):
        """Determine if this is an e-commerce order"""
        for order in self:
            order.is_ecommerce = bool(order.ecommerce_channel)
    
    # CONSTRAINTS
    @api.constrains('external_order_id', 'ecommerce_channel')
    def _check_external_order_unique(self):
        """Ensure external order ID is unique per channel"""
        for order in self:
            if order.external_order_id and order.ecommerce_channel != self.CHANNEL_D2C:
                existing = self.search([
                    ('id', '!=', order.id),
                    ('external_order_id', '=', order.external_order_id),
                    ('ecommerce_channel', '=', order.ecommerce_channel),
                ])
                if existing:
                    raise ValidationError(
                        f'External order ID "{order.external_order_id}" '
                        f'already exists for channel {order.ecommerce_channel}'
                    )
    
    # ORM OVERRIDES
    @api.model_create_multi
    def create(self, vals_list):
        """Override create to add e-commerce specific logic"""
        for vals in vals_list:
            if vals.get('ecommerce_channel') == self.CHANNEL_D2C:
                vals['external_order_id'] = False
        
        orders = super(SaleOrder, self).create(vals_list)
        
        for order in orders:
            if order.is_ecommerce:
                _logger.info(f'E-commerce order created: {order.name}')
        
        return orders
    
    def write(self, vals):
        """Override write to track important changes"""
        result = super(SaleOrder, self).write(vals)
        
        if 'state' in vals:
            for order in self:
                if order.is_ecommerce:
                    _logger.info(
                        f'Order {order.name} status changed to {order.state}'
                    )
        
        return result
    
    def unlink(self):
        """Prevent deletion of confirmed e-commerce orders"""
        for order in self:
            if order.is_ecommerce and order.state not in ['draft', 'cancel']:
                raise UserError(
                    'Cannot delete confirmed e-commerce orders. '
                    'Please cancel the order first.'
                )
        return super(SaleOrder, self).unlink()
    
    # BUSINESS METHODS
    def action_send_tracking_notification(self):
        """Send tracking notification to customer"""
        self.ensure_one()
        
        if not self.tracking_number or not self.courier_id:
            raise UserError('Tracking information is not available')
        
        # Send SMS notification
        if self.partner_id.phone:
            message = (
                f'Your order {self.name} has been shipped. '
                f'Track: {self.tracking_url}'
            )
            self.env['sms.gateway'].sudo().send_sms(
                self.partner_id.phone,
                message
            )
```

### 5.2 Field Definition Guidelines

```python
class ExampleModel(models.Model):
    _name = 'sd.example.model'
    _description = 'Example Model'
    
    # NAMING: Use snake_case, descriptive names, add string and help
    
    # Char fields
    name = fields.Char(
        string='Name',
        required=True,
        index=True,
        help='Display name of the record'
    )
    
    code = fields.Char(
        string='Code',
        size=20,
        copy=False,
        help='Unique identifier code'
    )
    
    # Text fields
    description = fields.Text(
        string='Description',
        translate=True,
        help='Detailed description'
    )
    
    # Numeric fields
    quantity = fields.Float(
        string='Quantity',
        digits=(16, 2),
        default=0.0,
        help='Quantity in stock'
    )
    
    price = fields.Monetary(
        string='Price',
        currency_field='currency_id',
        required=True,
        help='Unit price'
    )
    
    # Boolean fields
    is_active = fields.Boolean(
        string='Active',
        default=True,
        help='Whether this record is active'
    )
    
    # Date/DateTime fields
    start_date = fields.Date(
        string='Start Date',
        default=fields.Date.today,
        help='When this becomes effective'
    )
    
    created_at = fields.Datetime(
        string='Created At',
        default=fields.Datetime.now,
        readonly=True,
        help='Timestamp of creation'
    )
    
    # Selection fields
    status = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], 
        string='Status',
        default='draft',
        required=True,
        tracking=True,
        help='Current status of the record'
    )
    
    # Relational fields
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        required=True,
        ondelete='restrict',
        index=True,
        help='Associated customer'
    )
    
    order_line_ids = fields.One2many(
        'sale.order.line',
        'order_id',
        string='Order Lines',
        help='Lines in this order'
    )
    
    tag_ids = fields.Many2many(
        'product.tag',
        string='Tags',
        help='Associated tags'
    )
    
    # Related fields
    partner_phone = fields.Char(
        related='partner_id.phone',
        string='Customer Phone',
        store=True,
        readonly=True
    )
    
    # Computed fields
    total_amount = fields.Monetary(
        string='Total Amount',
        compute='_compute_total_amount',
        store=True,
        currency_field='currency_id'
    )
    
    # Currency field (required for Monetary)
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id,
        required=True
    )
```

---

## 6. Controller Development

### 6.1 REST API Controller Standards

```python
from odoo import http
from odoo.http import request
from functools import wraps
import json
import logging

_logger = logging.getLogger(__name__)


def json_response(data, status=200):
    """Standard JSON response helper"""
    return request.make_json_response(data, status=status)


def error_response(message, status=400, code=None):
    """Standard error response helper"""
    return json_response({
        'success': False,
        'error': {
            'message': message,
            'code': code,
        }
    }, status=status)


class ProductAPIController(http.Controller):
    """Product Catalog REST API for Next.js frontend"""
    
    @http.route('/api/v1/products', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def list_products(self, **kwargs):
        """
        Get paginated product list
        
        Query Parameters:
            category (int): Filter by category ID
            search (str): Search term
            min_price (float): Minimum price filter
            max_price (float): Maximum price filter
            sort (str): Sort field (name, price, created_at)
            order (str): Sort order (asc, desc)
            page (int): Page number (default: 1)
            limit (int): Items per page (default: 20, max: 100)
        """
        try:
            # Parse parameters
            page = max(1, int(kwargs.get('page', 1)))
            limit = min(100, max(1, int(kwargs.get('limit', 20))))
            offset = (page - 1) * limit
            
            # Build domain
            domain = [
                ('website_published', '=', True),
                ('sale_ok', '=', True)
            ]
            
            # Apply filters
            if kwargs.get('category'):
                domain.append(('public_categ_ids', '=', int(kwargs['category'])))
            
            if kwargs.get('search'):
                search_term = kwargs['search']
                domain.extend(['|', '|',
                    ('name', 'ilike', search_term),
                    ('description_sale', 'ilike', search_term),
                    ('default_code', 'ilike', search_term)
                ])
            
            if kwargs.get('min_price'):
                domain.append(('list_price', '>=', float(kwargs['min_price'])))
            
            if kwargs.get('max_price'):
                domain.append(('list_price', '<=', float(kwargs['max_price'])))
            
            # Determine sort order
            sort_field = kwargs.get('sort', 'create_date')
            sort_order = kwargs.get('order', 'desc')
            order_by = f'{sort_field} {sort_order}'
            
            # Fetch products
            Product = request.env['product.template'].sudo()
            total_count = Product.search_count(domain)
            products = Product.search(domain, limit=limit, offset=offset, order=order_by)
            
            return json_response({
                'success': True,
                'data': {
                    'products': [self._serialize_product(p) for p in products],
                    'pagination': {
                        'page': page,
                        'limit': limit,
                        'total': total_count,
                        'total_pages': (total_count + limit - 1) // limit,
                        'has_next': offset + limit < total_count,
                        'has_prev': page > 1
                    }
                }
            })
            
        except ValueError as e:
            _logger.warning(f'Invalid parameter: {e}')
            return error_response(f'Invalid parameter value: {e}', 400)
        except Exception as e:
            _logger.exception('Error listing products')
            return error_response('Internal server error', 500)
    
    @http.route('/api/v1/products/<int:product_id>', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_product(self, product_id, **kwargs):
        """Get single product details"""
        try:
            product = request.env['product.template'].sudo().browse(product_id)
            
            if not product.exists() or not product.website_published:
                return error_response('Product not found', 404, 'NOT_FOUND')
            
            return json_response({
                'success': True,
                'data': {
                    'product': self._serialize_product_detail(product)
                }
            })
            
        except Exception as e:
            _logger.exception(f'Error fetching product {product_id}')
            return error_response('Internal server error', 500)
    
    def _serialize_product(self, product):
        """Serialize product for list view"""
        return {
            'id': product.id,
            'name': product.name,
            'slug': product.website_slug or f'product-{product.id}',
            'sku': product.default_code,
            'price': product.list_price,
            'compare_at_price': product.standard_price,
            'stock_quantity': product.ecommerce_stock_qty,
            'in_stock': product.ecommerce_stock_qty > 0,
            'image_url': f'/web/image/product.template/{product.id}/image_1920',
            'categories': [
                {'id': c.id, 'name': c.name}
                for c in product.public_categ_ids
            ],
        }
    
    def _serialize_product_detail(self, product):
        """Serialize product for detail view"""
        base = self._serialize_product(product)
        base.update({
            'description': product.description_sale or '',
            'meta_title': product.meta_title or product.name,
            'meta_description': product.meta_description or '',
            'meta_keywords': product.meta_keywords or '',
            'images': [
                f'/web/image/product.template/{product.id}/image_1920'
            ] + [
                f'/web/image/product.image/{img.id}/image_1920'
                for img in product.product_template_image_ids
            ],
            'variants': [
                {
                    'id': v.id,
                    'name': v.display_name,
                    'sku': v.default_code,
                    'price': v.lst_price,
                    'stock': v.ecommerce_stock_qty,
                }
                for v in product.product_variant_ids
            ],
        })
        return base
```

---

## 7. View Development

### 7.1 XML View Standards

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data>
        <!-- Add e-commerce fields to product form -->
        <record id="view_product_template_form_inherit_ecommerce" model="ir.ui.view">
            <field name="name">product.template.form.ecommerce.inherit</field>
            <field name="model">product.template</field>
            <field name="inherit_id" ref="product.product_template_form_view"/>
            <field name="arch" type="xml">
                <xpath expr="//page[@name='general_information']" position="after">
                    <page string="E-Commerce" name="ecommerce">
                        <group>
                            <group string="Website Settings">
                                <field name="website_slug"/>
                                <field name="website_featured"/>
                                <field name="website_banner"/>
                                <field name="safety_stock"/>
                            </group>
                            <group string="SEO Settings">
                                <field name="meta_title"/>
                                <field name="meta_description"/>
                                <field name="meta_keywords"/>
                            </group>
                        </group>
                    </page>
                </xpath>
            </field>
        </record>
        
        <!-- Tree View -->
        <record id="view_product_template_tree_ecommerce" model="ir.ui.view">
            <field name="name">product.template.tree.ecommerce</field>
            <field name="model">product.template</field>
            <field name="priority">99</field>
            <field name="arch" type="xml">
                <tree string="E-Commerce Products">
                    <field name="default_code"/>
                    <field name="name"/>
                    <field name="list_price"/>
                    <field name="ecommerce_stock_qty"/>
                    <field name="website_published"/>
                    <button name="action_toggle_website_published" 
                            type="object" 
                            icon="fa-globe"
                            title="Toggle Published"/>
                </tree>
            </field>
        </record>
    </data>
</odoo>
```

### 7.2 Menu Definition Standards

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data>
        <!-- Main Menu -->
        <menuitem id="menu_sd_ecommerce_root"
                  name="E-Commerce"
                  sequence="20"
                  web_icon="sd_ecommerce_website,static/description/icon.png"/>
        
        <!-- Products Submenu -->
        <menuitem id="menu_sd_ecommerce_products"
                  name="Products"
                  parent="menu_sd_ecommerce_root"
                  sequence="10"/>
        
        <menuitem id="menu_sd_ecommerce_products_all"
                  name="All Products"
                  parent="menu_sd_ecommerce_products"
                  action="action_product_template_ecommerce"
                  sequence="10"/>
        
        <!-- Configuration -->
        <menuitem id="menu_sd_ecommerce_configuration"
                  name="Configuration"
                  parent="menu_sd_ecommerce_root"
                  sequence="100"
                  groups="base.group_system"/>
    </data>
</odoo>
```

---

## 8. Security Implementation

### 8.1 Access Rights (ir.model.access.csv)

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_sale_order_ecommerce_manager,sale.order.ecommerce.manager,model_sale_order,sd_ecommerce_website.group_ecommerce_manager,1,1,1,0
access_product_template_ecommerce_manager,product.template.ecommerce.manager,model_product_template,sd_ecommerce_website.group_ecommerce_manager,1,1,0,0
access_sale_order_ecommerce_user,sale.order.ecommerce.user,model_sale_order,sd_ecommerce_website.group_ecommerce_user,1,1,1,0
access_product_template_ecommerce_user,product.template.ecommerce.user,model_product_template,sd_ecommerce_website.group_ecommerce_user,1,0,0,0
access_product_template_public,product.template.public,model_product_template,base.group_public,1,0,0,0
```

### 8.2 Record Rules

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- Groups -->
        <record id="group_ecommerce_user" model="res.groups">
            <field name="name">E-Commerce User</field>
            <field name="category_id" ref="base.module_category_sales_sales"/>
            <field name="implied_ids" eval="[(4, ref('sales_team.group_sale_salesman'))]"/>
        </record>
        
        <record id="group_ecommerce_manager" model="res.groups">
            <field name="name">E-Commerce Manager</field>
            <field name="category_id" ref="base.module_category_sales_sales"/>
            <field name="implied_ids" eval="[(4, ref('group_ecommerce_user'))]"/>
            <field name="users" eval="[(4, ref('base.user_root'))]"/>
        </record>
        
        <!-- Record Rules -->
        <record id="rule_sale_order_channel" model="ir.rule">
            <field name="name">Sale Order: Channel Restriction</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">
                ['|',
                 ('ecommerce_channel', '=', False),
                 ('ecommerce_channel', 'in', user.assigned_channels or [])]
            </field>
            <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
        </record>
        
        <record id="rule_sale_order_manager" model="ir.rule">
            <field name="name">Sale Order: Manager Access</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_ecommerce_manager'))]"/>
        </record>
    </data>
</odoo>
```

---

## 9. Testing Requirements

### 9.1 Test File Structure

```python
from odoo.tests.common import TransactionCase, tagged
from odoo.exceptions import ValidationError


@tagged('ecommerce', 'sale_order')
class TestSaleOrder(TransactionCase):
    """Test cases for e-commerce sale orders"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test data once for all tests"""
        super().setUpClass()
        
        cls.SaleOrder = cls.env['sale.order']
        cls.Partner = cls.env['res.partner']
        cls.Product = cls.env['product.product']
        
        # Create test customer
        cls.customer = cls.Partner.create({
            'name': 'Test Customer',
            'phone': '01712345678',
            'email': 'test@example.com',
        })
        
        # Create test product
        cls.product = cls.Product.create({
            'name': 'Test Product',
            'default_code': 'TEST-001',
            'list_price': 1000.0,
            'type': 'product',
        })
    
    def test_01_create_ecommerce_order(self):
        """Test creating a basic e-commerce order"""
        order = self.SaleOrder.create({
            'partner_id': self.customer.id,
            'ecommerce_channel': 'd2c',
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 2,
            })]
        })
        
        self.assertEqual(order.ecommerce_channel, 'd2c')
        self.assertTrue(order.is_ecommerce)
        self.assertEqual(order.amount_untaxed, 2000.0)
    
    def test_02_external_order_duplicate_detection(self):
        """Test that duplicate external orders are prevented"""
        # Create first order
        order1 = self.SaleOrder.create({
            'partner_id': self.customer.id,
            'ecommerce_channel': 'rokomari',
            'external_order_id': 'ROK-12345',
        })
        
        # Try to create duplicate
        with self.assertRaises(ValidationError):
            self.SaleOrder.create({
                'partner_id': self.customer.id,
                'ecommerce_channel': 'rokomari',
                'external_order_id': 'ROK-12345',
            })
```

### 9.2 Running Tests

```bash
# Run all tests for a module
./odoo-bin -d smart_distribution_test --test-enable -i sd_ecommerce_website --stop-after-init

# Run specific test class
./odoo-bin -d smart_distribution_test --test-enable -i sd_ecommerce_website --test-tags /sd_ecommerce_website:TestSaleOrder --stop-after-init

# Run with coverage
python -m coverage run --source=./custom_addons/sd_ecommerce_website ./odoo-bin -d test_db --test-enable -i sd_ecommerce_website --stop-after-init
python -m coverage report -m
```

---

## 10. Deployment Guidelines

### 10.1 Pre-Deployment Checklist

- [ ] All tests passing (>=80% coverage)
- [ ] Security rules validated
- [ ] No debug statements in code
- [ ] Logging configured appropriately
- [ ] Documentation updated
- [ ] Migration scripts tested (if applicable)
- [ ] Performance tested with expected load

### 10.2 Deployment Steps

```bash
# 1. Backup database
pg_dump -h localhost -U odoo smart_distribution_prod > backup_$(date +%Y%m%d_%H%M%S).sql

# 2. Update module code
cd /opt/odoo/custom_addons
git pull origin main

# 3. Update module in Odoo
./odoo-bin -d smart_distribution_prod -u sd_ecommerce_website --stop-after-init

# 4. Restart Odoo service
sudo systemctl restart odoo

# 5. Verify deployment
# - Check logs for errors
# - Test critical functionality
# - Monitor performance metrics
```

### 10.3 Rollback Procedure

```bash
# If deployment fails, rollback:

# 1. Stop Odoo
sudo systemctl stop odoo

# 2. Restore database
psql -h localhost -U odoo smart_distribution_prod < backup_YYYYMMDD_HHMMSS.sql

# 3. Revert code changes
cd /opt/odoo/custom_addons
git reset --hard HEAD~1

# 4. Restart Odoo
sudo systemctl start odoo
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Module Development Guidelines*
