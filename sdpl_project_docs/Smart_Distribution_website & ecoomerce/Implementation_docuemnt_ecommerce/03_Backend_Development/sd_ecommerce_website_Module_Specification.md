# sd_ecommerce_website Module Specification

**Document ID:** SD-BE-009  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Module Overview](#1-module-overview)
2. [Dependencies](#2-dependencies)
3. [Data Models](#3-data-models)
4. [API Endpoints](#4-api-endpoints)
5. [Controllers](#5-controllers)
6. [Views and UI](#6-views-and-ui)
7. [Security](#7-security)
8. [Business Logic](#8-business-logic)
9. [Configuration](#9-configuration)
10. [Testing](#10-testing)

---

## 1. Module Overview

### 1.1 Purpose

The `sd_ecommerce_website` module provides the backend infrastructure for Smart Distribution's Direct-to-Consumer (D2C) e-commerce website. It extends Odoo's base e-commerce capabilities to support a headless Next.js frontend.

### 1.2 Key Features

- Product catalog API with filtering and search
- Shopping cart management
- Checkout and order processing
- Customer portal functionality
- SEO optimization support
- Real-time stock availability
- Order tracking
- Email notifications

### 1.3 Module Metadata

```python
# __manifest__.py
{
    'name': 'Smart Distribution E-Commerce Website',
    'version': '1.0.0',
    'category': 'E-Commerce',
    'summary': 'D2C E-Commerce platform for Smart Distribution',
    'description': """
        Smart Distribution E-Commerce Module
        =====================================
        
        This module provides:
        - Product catalog API for headless frontend
        - Shopping cart and checkout management
        - Customer portal functionality
        - Order tracking and management
        - SEO optimization features
        - Real-time inventory integration
    """,
    'author': 'Smart Distribution (Pvt.) Ltd.',
    'website': 'https://smartdistributionbd.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'web',
        'sale',
        'sale_management',
        'stock',
        'account',
        'website',
        'website_sale',
        'delivery',
        'mail',
        'sms',
    ],
}
```

---

## 2. Dependencies

### 2.1 Core Odoo Dependencies

| Module | Version | Purpose |
|--------|---------|---------|
| base | 19.0 | Core framework |
| sale | 19.0 | Sales orders |
| stock | 19.0 | Inventory management |
| website | 19.0 | Website framework |
| website_sale | 19.0 | E-commerce base |
| delivery | 19.0 | Shipping management |
| mail | 19.0 | Email notifications |
| sms | 19.0 | SMS notifications |

### 2.2 External Python Dependencies

```python
# requirements.txt
requests>=2.31.0
Pillow>=10.0.0
python-slugify>=8.0.0
```

---

## 3. Data Models

### 3.1 Product Template Extension

```python
# models/product_template.py
from odoo import models, fields, api
import re

class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    # URL and SEO
    website_slug = fields.Char(
        string='URL Slug',
        index=True,
        help='SEO-friendly URL identifier'
    )
    
    meta_title = fields.Char(
        string='Meta Title',
        size=70,
        help='Title for SEO (max 70 characters)'
    )
    
    meta_description = fields.Text(
        string='Meta Description',
        help='Description for SEO (max 160 characters)'
    )
    
    meta_keywords = fields.Char(
        string='Meta Keywords',
        help='Comma-separated keywords for SEO'
    )
    
    # Display Settings
    website_featured = fields.Boolean(
        string='Featured Product',
        default=False,
        help='Show in featured products section'
    )
    
    website_banner = fields.Boolean(
        string='Homepage Banner',
        default=False,
        help='Show in homepage banner carousel'
    )
    
    display_priority = fields.Integer(
        string='Display Priority',
        default=0,
        help='Higher number = shown first'
    )
    
    # Inventory
    safety_stock = fields.Float(
        string='Safety Stock',
        default=10.0,
        help='Minimum stock to reserve for offline sales'
    )
    
    ecommerce_stock_qty = fields.Float(
        string='E-Commerce Stock',
        compute='_compute_ecommerce_stock',
        store=True,
        help='Available stock for e-commerce'
    )
    
    min_order_qty = fields.Float(
        string='Minimum Order Quantity',
        default=1.0,
        help='Minimum quantity per order'
    )
    
    max_order_qty = fields.Float(
        string='Maximum Order Quantity',
        default=0.0,
        help='Maximum quantity per order (0 = unlimited)'
    )
    
    # Computed Fields
    is_in_stock = fields.Boolean(
        string='In Stock',
        compute='_compute_stock_status',
        store=True
    )
    
    rating_avg = fields.Float(
        string='Average Rating',
        compute='_compute_rating',
        store=True,
        digits=(2, 1)
    )
    
    rating_count = fields.Integer(
        string='Rating Count',
        compute='_compute_rating',
        store=True
    )
    
    @api.depends('qty_available', 'safety_stock')
    def _compute_ecommerce_stock(self):
        for product in self:
            product.ecommerce_stock_qty = max(
                0.0,
                product.qty_available - product.safety_stock
            )
    
    @api.depends('ecommerce_stock_qty')
    def _compute_stock_status(self):
        for product in self:
            product.is_in_stock = product.ecommerce_stock_qty > 0
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('website_slug') and vals.get('name'):
                vals['website_slug'] = self._generate_slug(vals['name'])
        return super().create(vals_list)
    
    def _generate_slug(self, name):
        from slugify import slugify
        return slugify(name, max_length=100)
```

### 3.2 Sale Order Extension

```python
# models/sale_order.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    # Channel Identification
    ecommerce_channel = fields.Selection([
        ('d2c', 'D2C Website'),
        ('rokomari', 'Rokomari.com'),
        ('foodpanda', 'Foodpanda'),
        ('othoba', 'Othoba.com'),
        ('chaldal', 'Chaldal.com'),
    ], 
        string='E-Commerce Channel',
        default='d2c',
        required=True,
        index=True
    )
    
    # External References
    external_order_id = fields.Char(
        string='External Order ID',
        index=True,
        help='Order ID from external platform'
    )
    
    external_order_url = fields.Char(
        string='External Order URL',
        help='Direct link to order on external platform'
    )
    
    # Guest Checkout
    is_guest_order = fields.Boolean(
        string='Guest Order',
        default=False
    )
    
    guest_email = fields.Char(string='Guest Email')
    guest_phone = fields.Char(string='Guest Phone')
    
    # Delivery Information
    tracking_number = fields.Char(string='Tracking Number')
    
    courier_id = fields.Many2one(
        'delivery.carrier',
        string='Courier Service'
    )
    
    tracking_url = fields.Char(
        string='Tracking URL',
        compute='_compute_tracking_url'
    )
    
    expected_delivery_date = fields.Date(
        string='Expected Delivery Date'
    )
    
    actual_delivery_date = fields.Date(
        string='Actual Delivery Date'
    )
    
    # Payment
    payment_method = fields.Selection([
        ('cod', 'Cash on Delivery'),
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('card', 'Credit/Debit Card'),
    ], string='Payment Method')
    
    payment_status = fields.Selection([
        ('pending', 'Pending'),
        ('initiated', 'Initiated'),
        ('authorized', 'Authorized'),
        ('done', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ], default='pending')
    
    # Timestamps
    confirmed_at = fields.Datetime(string='Confirmed At')
    shipped_at = fields.Datetime(string='Shipped At')
    delivered_at = fields.Datetime(string='Delivered At')
    
    # Computed
    is_ecommerce = fields.Boolean(
        string='Is E-Commerce Order',
        compute='_compute_is_ecommerce',
        store=True
    )
    
    @api.depends('ecommerce_channel')
    def _compute_is_ecommerce(self):
        for order in self:
            order.is_ecommerce = bool(order.ecommerce_channel)
    
    @api.depends('tracking_number', 'courier_id')
    def _compute_tracking_url(self):
        for order in self:
            if order.courier_id and order.tracking_number:
                order.tracking_url = order.courier_id.get_tracking_url(
                    order.tracking_number
                )
            else:
                order.tracking_url = False
    
    @api.constrains('external_order_id', 'ecommerce_channel')
    def _check_external_order_unique(self):
        for order in self:
            if order.external_order_id and order.ecommerce_channel != 'd2c':
                existing = self.search([
                    ('id', '!=', order.id),
                    ('external_order_id', '=', order.external_order_id),
                    ('ecommerce_channel', '=', order.ecommerce_channel),
                ])
                if existing:
                    raise ValidationError(
                        'External order ID must be unique per channel'
                    )
    
    def action_send_confirmation_email(self):
        """Send order confirmation email."""
        self.ensure_one()
        template = self.env.ref('sd_ecommerce_website.email_order_confirmation')
        template.send_mail(self.id, force_send=True)
    
    def action_send_tracking_email(self):
        """Send shipment tracking email."""
        self.ensure_one()
        if not self.tracking_number:
            raise ValidationError('No tracking number available')
        
        template = self.env.ref('sd_ecommerce_website.email_order_shipped')
        template.send_mail(self.id, force_send=True)
```

### 3.3 Website Cart

```python
# models/website_cart.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError
import uuid

class WebsiteCart(models.Model):
    _name = 'website.cart'
    _description = 'Website Shopping Cart'
    
    name = fields.Char(
        string='Cart Reference',
        default=lambda self: str(uuid.uuid4())[:8],
        readonly=True
    )
    
    token = fields.Char(
        string='Cart Token',
        default=lambda self: str(uuid.uuid4()),
        readonly=True,
        index=True
    )
    
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        index=True
    )
    
    session_id = fields.Char(
        string='Session ID',
        index=True
    )
    
    state = fields.Selection([
        ('active', 'Active'),
        ('converted', 'Converted to Order'),
        ('abandoned', 'Abandoned'),
        ('expired', 'Expired'),
    ], default='active', index=True)
    
    line_ids = fields.One2many(
        'website.cart.line',
        'cart_id',
        string='Cart Lines'
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id
    )
    
    amount_subtotal = fields.Monetary(
        string='Subtotal',
        compute='_compute_amounts',
        store=True
    )
    
    amount_delivery = fields.Monetary(
        string='Delivery',
        compute='_compute_amounts',
        store=True
    )
    
    amount_tax = fields.Monetary(
        string='Tax',
        compute='_compute_amounts',
        store=True
    )
    
    amount_total = fields.Monetary(
        string='Total',
        compute='_compute_amounts',
        store=True
    )
    
    created_at = fields.Datetime(
        string='Created At',
        default=fields.Datetime.now
    )
    
    updated_at = fields.Datetime(
        string='Updated At',
        default=fields.Datetime.now
    )
    
    expires_at = fields.Datetime(
        string='Expires At',
        compute='_compute_expires_at',
        store=True
    )
    
    @api.depends('line_ids.price_subtotal')
    def _compute_amounts(self):
        for cart in self:
            cart.amount_subtotal = sum(cart.line_ids.mapped('price_subtotal'))
            cart.amount_delivery = 0.0  # Calculate based on delivery method
            cart.amount_tax = sum(cart.line_ids.mapped('price_tax'))
            cart.amount_total = cart.amount_subtotal + cart.amount_delivery + cart.amount_tax
    
    @api.depends('updated_at')
    def _compute_expires_at(self):
        for cart in self:
            cart.expires_at = cart.updated_at + timedelta(days=7)
    
    def add_product(self, product_id, quantity=1, product_custom_attribute_values=None):
        """Add product to cart."""
        self.ensure_one()
        
        product = self.env['product.product'].browse(product_id)
        if not product.exists():
            raise ValidationError('Product not found')
        
        if product.ecommerce_stock_qty < quantity:
            raise ValidationError(f'Only {product.ecommerce_stock_qty} available')
        
        # Check if product already in cart
        existing_line = self.line_ids.filtered(
            lambda l: l.product_id.id == product_id
        )
        
        if existing_line:
            existing_line.quantity += quantity
        else:
            self.env['website.cart.line'].create({
                'cart_id': self.id,
                'product_id': product_id,
                'quantity': quantity,
                'price_unit': product.list_price,
            })
        
        self.write({'updated_at': fields.Datetime.now()})
    
    def convert_to_order(self):
        """Convert cart to sale order."""
        self.ensure_one()
        
        if not self.partner_id:
            raise ValidationError('Customer required to checkout')
        
        order_vals = {
            'partner_id': self.partner_id.id,
            'ecommerce_channel': 'd2c',
            'order_line': [(0, 0, {
                'product_id': line.product_id.id,
                'product_uom_qty': line.quantity,
                'price_unit': line.price_unit,
            }) for line in self.line_ids],
        }
        
        order = self.env['sale.order'].create(order_vals)
        
        self.write({
            'state': 'converted',
            'sale_order_id': order.id,
        })
        
        return order
    
    @api.model
def cleanup_expired(self):
        """Clean up expired carts."""
        expired = self.search([
            ('state', '=', 'active'),
            ('expires_at', '<', fields.Datetime.now()),
        ])
        expired.write({'state': 'expired'})


class WebsiteCartLine(models.Model):
    _name = 'website.cart.line'
    _description = 'Website Cart Line'
    
    cart_id = fields.Many2one(
        'website.cart',
        string='Cart',
        required=True,
        ondelete='cascade'
    )
    
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True
    )
    
    quantity = fields.Float(
        string='Quantity',
        default=1.0,
        required=True
    )
    
    price_unit = fields.Monetary(
        string='Unit Price',
        currency_field='cart_currency_id',
        required=True
    )
    
    price_subtotal = fields.Monetary(
        string='Subtotal',
        compute='_compute_price_subtotal',
        store=True
    )
    
    price_tax = fields.Monetary(
        string='Tax',
        compute='_compute_price_subtotal',
        store=True
    )
    
    cart_currency_id = fields.Many2one(
        related='cart_id.currency_id',
        string='Currency'
    )
    
    @api.depends('quantity', 'price_unit')
    def _compute_price_subtotal(self):
        for line in self:
            line.price_subtotal = line.quantity * line.price_unit
            # Calculate tax based on product taxes
            taxes = line.product_id.taxes_id.compute_all(
                line.price_unit,
                quantity=line.quantity,
                product=line.product_id,
            )
            line.price_tax = taxes['total_included'] - taxes['total_excluded']
```

---

## 4. API Endpoints

### 4.1 Product API

```python
# controllers/product_api.py
from odoo import http
from odoo.http import request

class ProductAPIController(http.Controller):
    """Product Catalog REST API"""
    
    @http.route('/api/v1/products', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def list_products(self, **kwargs):
        """List products with filtering and pagination."""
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
                search = kwargs['search']
                domain.extend(['|', '|',
                    ('name', 'ilike', search),
                    ('description_sale', 'ilike', search),
                    ('default_code', 'ilike', search)
                ])
            
            if kwargs.get('in_stock'):
                domain.append(('ecommerce_stock_qty', '>', 0))
            
            if kwargs.get('featured'):
                domain.append(('website_featured', '=', True))
            
            # Determine sort order
            sort_by = kwargs.get('sort', 'display_priority desc')
            
            # Execute query
            Product = request.env['product.template'].sudo()
            total_count = Product.search_count(domain)
            products = Product.search(domain, limit=limit, offset=offset, order=sort_by)
            
            return request.make_json_response({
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
            
        except Exception as e:
            return request.make_json_response({
                'success': False,
                'error': str(e)
            }, status=500)
    
    @http.route('/api/v1/products/<int:product_id>', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_product(self, product_id, **kwargs):
        """Get single product details."""
        try:
            product = request.env['product.template'].sudo().browse(product_id)
            
            if not product.exists() or not product.website_published:
                return request.make_json_response({
                    'success': False,
                    'error': 'Product not found'
                }, status=404)
            
            return request.make_json_response({
                'success': True,
                'data': {'product': self._serialize_product_detail(product)}
            })
            
        except Exception as e:
            return request.make_json_response({
                'success': False,
                'error': str(e)
            }, status=500)
    
    def _serialize_product(self, product):
        return {
            'id': product.id,
            'name': product.name,
            'slug': product.website_slug,
            'sku': product.default_code,
            'price': product.list_price,
            'compare_at_price': product.standard_price,
            'stock_quantity': product.ecommerce_stock_qty,
            'in_stock': product.is_in_stock,
            'image_url': f'/web/image/product.template/{product.id}/image_1920',
            'categories': [{'id': c.id, 'name': c.name} for c in product.public_categ_ids],
            'featured': product.website_featured,
            'rating': product.rating_avg,
            'rating_count': product.rating_count,
        }
    
    def _serialize_product_detail(self, product):
        base = self._serialize_product(product)
        base.update({
            'description': product.description_sale or '',
            'meta_title': product.meta_title or product.name,
            'meta_description': product.meta_description or '',
            'meta_keywords': product.meta_keywords or '',
            'images': self._get_product_images(product),
            'variants': self._get_product_variants(product),
            'specifications': self._get_product_attributes(product),
        })
        return base
```

### 4.2 Cart API

```python
# controllers/cart_api.py
class CartAPIController(http.Controller):
    """Shopping Cart REST API"""
    
    @http.route('/api/v1/cart', type='http', auth='public',
                methods=['GET'], cors='*', csrf=False)
    def get_cart(self, **kwargs):
        """Get current cart."""
        cart = self._get_or_create_cart(kwargs.get('cart_token'))
        return request.make_json_response({
            'success': True,
            'data': self._serialize_cart(cart)
        })
    
    @http.route('/api/v1/cart/add', type='json', auth='public',
                methods=['POST'], cors='*', csrf=False)
    def add_to_cart(self, **kwargs):
        """Add product to cart."""
        try:
            data = request.jsonrequest
            cart = self._get_or_create_cart(data.get('cart_token'))
            
            cart.add_product(
                product_id=data['product_id'],
                quantity=data.get('quantity', 1)
            )
            
            return {
                'success': True,
                'data': self._serialize_cart(cart)
            }
            
        except ValidationError as e:
            return {'success': False, 'error': str(e)}
        except Exception as e:
            return {'success': False, 'error': 'Internal error'}
    
    @http.route('/api/v1/cart/update', type='json', auth='public',
                methods=['POST'], cors='*', csrf=False)
    def update_cart_line(self, **kwargs):
        """Update cart line quantity."""
        data = request.jsonrequest
        cart = self._get_or_create_cart(data.get('cart_token'))
        
        line = cart.line_ids.filtered(lambda l: l.id == data['line_id'])
        if line:
            if data.get('quantity', 0) <= 0:
                line.unlink()
            else:
                line.quantity = data['quantity']
        
        return {
            'success': True,
            'data': self._serialize_cart(cart)
        }
    
    @http.route('/api/v1/cart/remove', type='json', auth='public',
                methods=['POST'], cors='*', csrf=False)
    def remove_from_cart(self, **kwargs):
        """Remove product from cart."""
        data = request.jsonrequest
        cart = self._get_or_create_cart(data.get('cart_token'))
        
        line = cart.line_ids.filtered(lambda l: l.id == data['line_id'])
        if line:
            line.unlink()
        
        return {
            'success': True,
            'data': self._serialize_cart(cart)
        }
    
    def _get_or_create_cart(self, token=None):
        """Get existing cart or create new one."""
        Cart = request.env['website.cart'].sudo()
        
        if token:
            cart = Cart.search([('token', '=', token), ('state', '=', 'active')], limit=1)
            if cart:
                return cart
        
        return Cart.create({'session_id': request.session.sid})
    
    def _serialize_cart(self, cart):
        return {
            'token': cart.token,
            'currency': cart.currency_id.name,
            'lines': [{
                'id': line.id,
                'product_id': line.product_id.id,
                'product_name': line.product_id.name,
                'quantity': line.quantity,
                'price_unit': line.price_unit,
                'price_subtotal': line.price_subtotal,
            } for line in cart.line_ids],
            'amounts': {
                'subtotal': cart.amount_subtotal,
                'delivery': cart.amount_delivery,
                'tax': cart.amount_tax,
                'total': cart.amount_total,
            }
        }
```

---

## 5. Controllers

### 5.1 Checkout Controller

```python
# controllers/checkout.py
class CheckoutController(http.Controller):
    """Checkout process controller"""
    
    @http.route('/api/v1/checkout', type='json', auth='public',
                methods=['POST'], cors='*', csrf=False)
    def process_checkout(self, **kwargs):
        """Process checkout and create order."""
        try:
            data = request.jsonrequest
            
            # Get cart
            cart = request.env['website.cart'].sudo().search([
                ('token', '=', data['cart_token']),
                ('state', '=', 'active')
            ], limit=1)
            
            if not cart or not cart.line_ids:
                return {'success': False, 'error': 'Cart is empty'}
            
            # Create or get partner
            partner = self._get_or_create_partner(data['customer'])
            
            # Update cart with partner
            cart.write({'partner_id': partner.id})
            
            # Convert to order
            order = cart.convert_to_order()
            
            # Process payment
            if data.get('payment_method'):
                order.payment_method = data['payment_method']
                
                if data['payment_method'] == 'cod':
                    order.payment_status = 'done'
                    order.action_confirm()
                else:
                    # Initiate online payment
                    transaction = self._create_payment_transaction(order, data['payment_method'])
                    return {
                        'success': True,
                        'data': {
                            'order_id': order.id,
                            'order_name': order.name,
                            'payment_required': True,
                            'payment_url': transaction.payment_url,
                        }
                    }
            
            return {
                'success': True,
                'data': {
                    'order_id': order.id,
                    'order_name': order.name,
                    'payment_required': False,
                }
            }
            
        except ValidationError as e:
            return {'success': False, 'error': str(e)}
        except Exception as e:
            return {'success': False, 'error': 'Checkout failed'}
    
    def _get_or_create_partner(self, customer_data):
        """Get existing partner or create new one."""
        Partner = request.env['res.partner'].sudo()
        
        # Search by phone
        if customer_data.get('phone'):
            partner = Partner.search([('phone', '=', customer_data['phone'])], limit=1)
            if partner:
                return partner
        
        # Search by email
        if customer_data.get('email'):
            partner = Partner.search([('email', '=', customer_data['email'])], limit=1)
            if partner:
                return partner
        
        # Create new partner
        return Partner.create({
            'name': customer_data['name'],
            'email': customer_data.get('email'),
            'phone': customer_data.get('phone'),
            'street': customer_data.get('address'),
            'city': customer_data.get('city'),
            'zip': customer_data.get('postcode'),
        })
```

---

## 6. Views and UI

### 6.1 Backend Views

```xml
<!-- views/product_template_views.xml -->
<record id="view_product_template_form_ecommerce" model="ir.ui.view">
    <field name="name">product.template.form.ecommerce</field>
    <field name="model">product.template</field>
    <field name="inherit_id" ref="product.product_template_form_view"/>
    <field name="arch" type="xml">
        <notebook position="inside">
            <page string="E-Commerce" name="ecommerce">
                <group>
                    <group string="Website Settings">
                        <field name="website_slug"/>
                        <field name="website_featured"/>
                        <field name="website_banner"/>
                        <field name="display_priority"/>
                    </group>
                    <group string="Inventory">
                        <field name="safety_stock"/>
                        <field name="ecommerce_stock_qty" readonly="1"/>
                        <field name="min_order_qty"/>
                        <field name="max_order_qty"/>
                    </group>
                    <group string="SEO">
                        <field name="meta_title"/>
                        <field name="meta_description"/>
                        <field name="meta_keywords"/>
                    </group>
                </group>
            </page>
        </notebook>
    </field>
</record>
```

---

## 7. Security

### 7.1 Access Rights

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_product_template_public,product.template.public,model_product_template,base.group_public,1,0,0,0
access_product_template_ecom_user,product.template.ecom.user,model_product_template,group_ecommerce_user,1,0,0,0
access_product_template_ecom_manager,product.template.ecom.manager,model_product_template,group_ecommerce_manager,1,1,0,0
access_website_cart_public,website.cart.public,model_website_cart,base.group_public,1,1,1,0
access_website_cart_line_public,website.cart.line.public,model_website_cart_line,base.group_public,1,1,1,1
```

---

## 8. Business Logic

### 8.1 Order Processing Flow

```python
class OrderProcessor:
    """Order processing workflow"""
    
    def process_order(self, order):
        """Process new e-commerce order"""
        # 1. Validate stock
        self._validate_stock(order)
        
        # 2. Reserve inventory
        self._reserve_inventory(order)
        
        # 3. Send confirmation
        order.action_send_confirmation_email()
        
        # 4. Create delivery order
        self._create_delivery(order)
    
    def _validate_stock(self, order):
        """Validate stock availability"""
        for line in order.order_line:
            if line.product_uom_qty > line.product_id.ecommerce_stock_qty:
                raise ValidationError(
                    f'Insufficient stock for {line.product_id.name}'
                )
```

---

## 9. Configuration

### 9.1 System Parameters

```python
# data/config.xml
<record id="param_cart_expiry_days" model="ir.config_parameter">
    <field name="key">sd_ecommerce.cart_expiry_days</field>
    <field name="value">7</field>
</record>

<record id="param_default_page_size" model="ir.config_parameter">
    <field name="key">sd_ecommerce.default_page_size</field>
    <field name="value">20</field>
</record>
```

---

## 10. Testing

### 10.1 Unit Tests

```python
from odoo.tests.common import TransactionCase

class TestEcommerceWebsite(TransactionCase):
    def setUp(self):
        super().setUp()
        self.product = self.env['product.product'].create({
            'name': 'Test Product',
            'list_price': 100.0,
            'type': 'product',
        })
    
    def test_cart_creation(self):
        cart = self.env['website.cart'].create({})
        self.assertTrue(cart.token)
        self.assertEqual(cart.state, 'active')
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of sd_ecommerce_website Module Specification*
