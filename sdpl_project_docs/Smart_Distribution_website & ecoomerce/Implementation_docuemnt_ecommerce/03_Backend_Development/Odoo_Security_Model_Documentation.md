# Odoo Security Model Documentation

**Document ID:** SD-BE-005  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Security Architecture Overview](#2-security-architecture-overview)
3. [Access Control Mechanisms](#3-access-control-mechanisms)
4. [Groups and Roles](#4-groups-and-roles)
5. [Model Access Rights](#5-model-access-rights)
6. [Record Rules](#6-record-rules)
7. [Field-Level Security](#7-field-level-security)
8. [API Security](#8-api-security)
9. [Audit and Logging](#9-audit-and-logging)
10. [Security Best Practices](#10-security-best-practices)

---

## 1. Introduction

This document describes the security model implemented in the Smart Distribution E-Commerce Odoo 19 CE modules. It covers authentication, authorization, data protection, and security best practices.

### 1.1 Security Requirements

- **Authentication**: Verify user identity
- **Authorization**: Control access to resources
- **Data Protection**: Secure sensitive information
- **Audit**: Track security-relevant events
- **Compliance**: Meet Bangladesh data protection regulations

---

## 2. Security Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        SECURITY LAYERS                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Layer 1: Network Security                                               │
│  ├── SSL/TLS 1.3 encryption                                             │
│  ├── Firewall rules                                                     │
│  ├── DDoS protection                                                    │
│  └── Rate limiting                                                      │
│                                                                          │
│  Layer 2: Application Security                                           │
│  ├── Authentication (JWT, Session, API Key)                             │
│  ├── Input validation                                                   │
│  ├── CSRF protection                                                    │
│  └── XSS prevention                                                     │
│                                                                          │
│  Layer 3: Access Control                                                 │
│  ├── Groups and roles                                                   │
│  ├── Model access rights                                                │
│  ├── Record rules                                                       │
│  └── Field-level security                                               │
│                                                                          │
│  Layer 4: Data Security                                                  │
│  ├── Encryption at rest                                                 │
│  ├── Data masking                                                       │
│  └── Secure backups                                                     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Access Control Mechanisms

### 3.1 Authentication Methods

```python
# 1. Session-based (standard Odoo)
# Used by: Backend users, admin interface

# 2. JWT Token-based
# Used by: REST API clients, Next.js frontend

class AuthController(http.Controller):
    """Authentication endpoints"""
    
    @http.route('/api/v1/auth/login', type='json', auth='none', methods=['POST'])
    def login(self, login, password):
        """Authenticate user and return JWT token."""
        uid = request.session.authenticate(
            request.db, login, password
        )
        
        if uid:
            user = request.env['res.users'].sudo().browse(uid)
            token = self._generate_jwt(user)
            return {'success': True, 'token': token}
        
        return {'success': False, 'error': 'Invalid credentials'}
    
    def _generate_jwt(self, user):
        """Generate JWT token."""
        import jwt
        import time
        
        payload = {
            'sub': user.id,
            'name': user.name,
            'email': user.email,
            'iat': time.time(),
            'exp': time.time() + 3600,  # 1 hour
        }
        
        secret = request.env['ir.config_parameter'].sudo().get_param('jwt.secret')
        return jwt.encode(payload, secret, algorithm='HS256')
```

### 3.2 Authorization Flow

```
User Request
     │
     ▼
┌────────────┐
│  Authentic │──No──► 401 Unauthorized
│   ated?    │
└─────┬──────┘
      │ Yes
      ▼
┌────────────┐
│  Has Model │──No──► 403 Forbidden
│  Access?   │
└─────┬──────┘
      │ Yes
      ▼
┌────────────┐
│  Has Record│──No──► 403 Forbidden
│  Rule OK?  │
└─────┬──────┘
      │ Yes
      ▼
┌────────────┐
│  Operation │──No──► 403 Forbidden
│  Permitted?│
└─────┬──────┘
      │ Yes
      ▼
   Proceed
```

---

## 4. Groups and Roles

### 4.1 E-Commerce Group Hierarchy

```xml
<!-- security/sd_ecommerce_security.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- Base E-Commerce User -->
        <record id="group_ecommerce_user" model="res.groups">
            <field name="name">E-Commerce User</field>
            <field name="category_id" ref="base.module_category_sales_sales"/>
            <field name="implied_ids" eval="[
                (4, ref('sales_team.group_sale_salesman')),
                (4, ref('stock.group_stock_user')),
            ]"/>
        </record>
        
        <!-- E-Commerce Manager -->
        <record id="group_ecommerce_manager" model="res.groups">
            <field name="name">E-Commerce Manager</field>
            <field name="category_id" ref="base.module_category_sales_sales"/>
            <field name="implied_ids" eval="[
                (4, ref('group_ecommerce_user')),
                (4, ref('sales_team.group_sale_manager')),
            ]"/>
            <field name="users" eval="[
                (4, ref('base.user_root')),
                (4, ref('base.user_admin')),
            ]"/>
        </record>
        
        <!-- Marketplace Administrator -->
        <record id="group_marketplace_admin" model="res.groups">
            <field name="name">Marketplace Administrator</field>
            <field name="category_id" ref="base.module_category_sales_sales"/>
            <field name="implied_ids" eval="[
                (4, ref('group_ecommerce_manager')),
            ]"/>
        </record>
        
        <!-- API Integration User (for external systems) -->
        <record id="group_api_user" model="res.groups">
            <field name="name">API Integration User</field>
            <field name="category_id" ref="base.module_category_hidden"/>
        </record>
    </data>
</odoo>
```

### 4.2 Role Permissions Matrix

| Feature | E-Commerce User | E-Commerce Manager | Marketplace Admin |
|---------|-----------------|-------------------|-------------------|
| View Orders | Own + Assigned | All | All |
| Edit Orders | Own drafts | All | All |
| Cancel Orders | No | Own | All |
| Manage Products | View only | Full | Full |
| Manage Inventory | View only | Full | Full |
| Configure Marketplaces | No | View | Full |
| View Reports | Basic | All | All |
| Manage Users | No | No | Yes |
| API Access | Limited | Full | Full |

---

## 5. Model Access Rights

### 5.1 Access Control List (ACL)

```csv
# security/ir.model.access.csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink

# ==================== E-COMMERCE WEBSITE ====================
# Product access
access_product_template_ecom_user,product.template.ecom.user,model_product_template,sd_ecommerce_website.group_ecommerce_user,1,0,0,0
access_product_template_ecom_manager,product.template.ecom.manager,model_product_template,sd_ecommerce_website.group_ecommerce_manager,1,1,0,0

# Sale order access
access_sale_order_ecom_user,sale.order.ecom.user,model_sale_order,sd_ecommerce_website.group_ecommerce_user,1,1,1,0
access_sale_order_ecom_manager,sale.order.ecom.manager,model_sale_order,sd_ecommerce_website.group_ecommerce_manager,1,1,1,0

# Customer access
access_res_partner_ecom_user,res.partner.ecom.user,model_res_partner,sd_ecommerce_website.group_ecommerce_user,1,1,1,0

# ==================== MARKETPLACE INTEGRATION ====================
access_marketplace_config_admin,marketplace.config.admin,model_marketplace_config,sd_ecommerce_website.group_marketplace_admin,1,1,1,1
access_marketplace_connector_manager,marketplace.connector.manager,model_marketplace_connector,sd_ecommerce_website.group_ecommerce_manager,1,1,1,0

# ==================== PAYMENT BD ====================
access_payment_transaction_bd_user,payment.transaction.bd.user,model_payment_transaction_bd,sd_ecommerce_website.group_ecommerce_user,1,0,0,0
access_payment_transaction_bd_manager,payment.transaction.bd.manager,model_payment_transaction_bd,sd_ecommerce_website.group_ecommerce_manager,1,1,0,0

# ==================== PUBLIC ACCESS (FOR API) ====================
access_product_template_public,product.template.public,model_product_template,base.group_public,1,0,0,0
access_product_public_category_public,product.public.category.public,model_product_public_category,base.group_public,1,0,0,0
```

### 5.2 Programmatic Permission Checks

```python
from odoo.exceptions import AccessError

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def action_force_confirm(self):
        """Force confirm order - requires manager permission."""
        # Check if user has manager group
        if not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
            raise AccessError(
                'Only E-Commerce Managers can force confirm orders.'
            )
        
        return self.action_confirm()
    
    def action_cancel(self):
        """Cancel order with permission check."""
        for order in self:
            # Users can only cancel their own draft orders
            if order.state == 'draft':
                if (order.user_id != self.env.user and 
                    not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager')):
                    raise AccessError(
                        'You can only cancel your own draft orders.'
                    )
            else:
                # Non-draft orders require manager permission
                if not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
                    raise AccessError(
                        'Only managers can cancel confirmed orders.'
                    )
        
        return super().action_cancel()
```

---

## 6. Record Rules

### 6.1 Multi-Tenant Record Rules

```xml
<!-- security/sd_ecommerce_record_rules.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- ==================== SALE ORDERS ==================== -->
        <!-- Users can see orders from their assigned channels -->
        <record id="rule_sale_order_channel_user" model="ir.rule">
            <field name="name">Sale Order: Channel Restriction (User)</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">
                ['|',
                 ('ecommerce_channel', '=', False),
                 ('ecommerce_channel', 'in', user.assigned_channel_ids.mapped('code'))]
            </field>
            <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
        </record>
        
        <!-- Managers can see all e-commerce orders -->
        <record id="rule_sale_order_channel_manager" model="ir.rule">
            <field name="name">Sale Order: Channel Restriction (Manager)</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_ecommerce_manager'))]"/>
        </record>
        
        <!-- Users can only modify their own draft orders -->
        <record id="rule_sale_order_modify_own" model="ir.rule">
            <field name="name">Sale Order: Modify Own Draft Only</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">
                ['&',
                 ('state', '=', 'draft'),
                 '|',
                 ('user_id', '=', user.id),
                 ('user_id', '=', False)]
            </field>
            <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
            <field name="perm_read" eval="0"/>
            <field name="perm_write" eval="1"/>
            <field name="perm_create" eval="1"/>
            <field name="perm_unlink" eval="1"/>
        </record>
        
        <!-- ==================== PAYMENT TRANSACTIONS ==================== -->
        <!-- Users can only see transactions for their orders -->
        <record id="rule_payment_transaction_user" model="ir.rule">
            <field name="name">Payment Transaction: User Access</field>
            <field name="model_id" ref="model_payment_transaction_bd"/>
            <field name="domain_force">
                [('sale_order_ids.user_id', '=', user.id)]
            </field>
            <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
        </record>
        
        <!-- ==================== API LOGS ==================== -->
        <!-- Only admins can see full API logs -->
        <record id="rule_api_log_admin" model="ir.rule">
            <field name="name">API Log: Admin Only</field>
            <field name="model_id" ref="model_api_request_log"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('base.group_system'))]"/>
        </record>
    </data>
</odoo>
```

### 6.2 Dynamic Record Rules

```python
class ResUsers(models.Model):
    _inherit = 'res.users'
    
    assigned_channel_ids = fields.Many2many(
        'ecommerce.channel',
        string='Assigned Channels',
        help='Channels this user can access'
    )
    
    warehouse_ids = fields.Many2many(
        'stock.warehouse',
        string='Allowed Warehouses',
        help='Warehouses this user can access'
    )


# Record rule using user context
<record id="rule_stock_quant_warehouse" model="ir.rule">
    <field name="name">Stock Quant: Warehouse Restriction</field>
    <field name="model_id" ref="stock.model_stock_quant"/>
    <field name="domain_force">
        [('warehouse_id', 'in', user.warehouse_ids.ids)]
    </field>
    <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
</record>
```

---

## 7. Field-Level Security

### 7.1 Groups Attribute on Fields

```python
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    # Public field - everyone can see
    name = fields.Char(string='Order Reference')
    
    # Sensitive field - only managers can see
    profit_margin = fields.Float(
        string='Profit Margin',
        groups='sd_ecommerce_website.group_ecommerce_manager'
    )
    
    # Sensitive field - managers and accountants
    cost_price = fields.Float(
        string='Cost Price',
        groups='sd_ecommerce_website.group_ecommerce_manager,account.group_account_user'
    )
    
    # Internal field - only system admins
    internal_notes = fields.Text(
        string='Internal Notes',
        groups='base.group_system'
    )
```

### 7.2 Computed Fields with Security

```python
class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    # Visible to all
    list_price = fields.Float(string='Sales Price')
    
    # Only visible to specific groups
    standard_price = fields.Float(
        string='Cost',
        groups='sd_ecommerce_website.group_ecommerce_manager'
    )
    
    # Computed field showing different values based on user
    displayed_price = fields.Float(
        string='Price',
        compute='_compute_displayed_price'
    )
    
    @api.depends('list_price', 'standard_price')
    def _compute_displayed_price(self):
        for product in self:
            if self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
                # Managers see cost price
                product.displayed_price = product.standard_price
            else:
                # Others see sales price
                product.displayed_price = product.list_price
```

---

## 8. API Security

### 8.1 API Authentication Decorator

```python
def require_api_auth(func):
    """Decorator to require valid API authentication."""
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        auth_header = request.httprequest.headers.get('Authorization')
        
        if not auth_header:
            return error_response('Missing authorization header', 401)
        
        try:
            scheme, token = auth_header.split(' ', 1)
            if scheme.lower() != 'bearer':
                return error_response('Invalid authorization scheme', 401)
            
            # Verify JWT token
            payload = jwt.decode(
                token,
                request.env['ir.config_parameter'].sudo().get_param('jwt.secret'),
                algorithms=['HS256']
            )
            
            # Set user in environment
            request.uid = payload['sub']
            
        except jwt.ExpiredSignatureError:
            return error_response('Token expired', 401)
        except jwt.InvalidTokenError:
            return error_response('Invalid token', 401)
        
        return func(self, *args, **kwargs)
    
    return wrapper


class SecureAPIController(http.Controller):
    """API controller with authentication."""
    
    @http.route('/api/v1/orders', type='http', auth='none',
                methods=['GET'], cors='*', csrf=False)
    @require_api_auth
    def list_orders(self, **kwargs):
        """List orders - requires authentication."""
        orders = request.env['sale.order'].search([])
        return json_response({'orders': [...]})
```

### 8.2 Rate Limiting

```python
class RateLimiter:
    """Rate limiting for API endpoints."""
    
    def __init__(self, redis_client):
        self.redis = redis_client
    
    def is_allowed(self, key, limit=100, window=60):
        """Check if request is within rate limit."""
        current = self.redis.get(key)
        
        if current is None:
            self.redis.setex(key, window, 1)
            return True
        
        current = int(current)
        if current >= limit:
            return False
        
        self.redis.incr(key)
        return True


# Usage in controller
def check_rate_limit():
    """Apply rate limiting."""
    limiter = RateLimiter(get_redis_client())
    
    # Rate limit by IP
    ip = request.httprequest.remote_addr
    key = f'ratelimit:ip:{ip}'
    
    if not limiter.is_allowed(key, limit=100, window=60):
        return error_response('Rate limit exceeded', 429)
    
    # Rate limit by user (if authenticated)
    if request.uid:
        key = f'ratelimit:user:{request.uid}'
        if not limiter.is_allowed(key, limit=1000, window=60):
            return error_response('Rate limit exceeded', 429)
```

### 8.3 Input Validation

```python
from marshmallow import Schema, fields, validate, ValidationError


class CreateOrderSchema(Schema):
    """Schema for order creation validation."""
    partner_id = fields.Int(required=True)
    channel = fields.Str(
        required=True,
        validate=validate.OneOf(['d2c', 'rokomari', 'foodpanda'])
    )
    order_lines = fields.List(
        fields.Dict(),
        required=True,
        validate=validate.Length(min=1)
    )


class OrderController(http.Controller):
    """Order API with validation."""
    
    @http.route('/api/v1/orders', type='json', auth='user', methods=['POST'])
    def create_order(self, **kwargs):
        """Create order with validated input."""
        schema = CreateOrderSchema()
        
        try:
            data = schema.load(request.jsonrequest)
        except ValidationError as err:
            return {
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'details': err.messages
                }
            }
        
        # Process validated data
        order = request.env['sale.order'].create({...})
        return {'success': True, 'order_id': order.id}
```

---

## 9. Audit and Logging

### 9.1 Audit Log Model

```python
class AuditLog(models.Model):
    _name = 'sd.audit.log'
    _description = 'Security Audit Log'
    _order = 'create_date desc'
    
    # Event details
    event_type = fields.Selection([
        ('create', 'Create'),
        ('read', 'Read'),
        ('write', 'Update'),
        ('delete', 'Delete'),
        ('login', 'Login'),
        ('login_failed', 'Login Failed'),
        ('export', 'Export'),
    ], required=True)
    
    # User information
    user_id = fields.Many2one('res.users', string='User')
    user_login = fields.Char(string='User Login')
    
    # Resource information
    model_name = fields.Char(string='Model')
    record_id = fields.Integer(string='Record ID')
    record_name = fields.Char(string='Record Name')
    
    # Change tracking
    old_values = fields.Text(string='Old Values')
    new_values = fields.Text(string='New Values')
    changed_fields = fields.Char(string='Changed Fields')
    
    # Request context
    ip_address = fields.Char(string='IP Address')
    user_agent = fields.Char(string='User Agent')
    endpoint = fields.Char(string='Endpoint')
    
    @api.model
def log_event(self, event_type, model_name, record_id=None, **kwargs):
    """Create audit log entry."""
    values = {
        'event_type': event_type,
        'user_id': self.env.user.id,
        'user_login': self.env.user.login,
        'model_name': model_name,
        'record_id': record_id,
        'ip_address': request.httprequest.remote_addr if request else None,
        'user_agent': request.httprequest.user_agent.string if request else None,
    }
    values.update(kwargs)
    
    return self.sudo().create(values)
```

### 9.2 Automatic Audit Logging

```python
class AuditableModel(models.AbstractModel):
    _name = 'sd.auditable.model'
    _description = 'Abstract model with audit logging'
    
    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        
        for record in records:
            self.env['sd.audit.log'].log_event(
                event_type='create',
                model_name=self._name,
                record_id=record.id,
                record_name=record.display_name,
                new_values=str(vals_list)
            )
        
        return records
    
    def write(self, vals):
        # Capture old values
        old_values = {r.id: r.read()[0] for r in self}
        
        result = super().write(vals)
        
        # Log changes
        for record in self:
            self.env['sd.audit.log'].log_event(
                event_type='write',
                model_name=self._name,
                record_id=record.id,
                record_name=record.display_name,
                old_values=str(old_values.get(record.id)),
                new_values=str(vals),
                changed_fields=','.join(vals.keys())
            )
        
        return result
    
    def unlink(self):
        for record in self:
            self.env['sd.audit.log'].log_event(
                event_type='delete',
                model_name=self._name,
                record_id=record.id,
                record_name=record.display_name
            )
        
        return super().unlink()
```

---

## 10. Security Best Practices

### 10.1 Secure Coding Checklist

- [ ] Never trust user input - always validate
- [ ] Use parameterized queries (ORM or %s)
- [ ] Apply principle of least privilege
- [ ] Log security-relevant events
- [ ] Use HTTPS for all communications
- [ ] Implement rate limiting
- [ ] Sanitize output to prevent XSS
- [ ] Use CSRF tokens for state-changing operations
- [ ] Implement proper session management
- [ ] Regular security audits

### 10.2 Common Security Pitfalls

```python
# BAD: SQL Injection vulnerability
self.env.cr.execute(f"SELECT * FROM sale_order WHERE name = '{order_name}'")

# GOOD: Parameterized query
self.env.cr.execute("SELECT * FROM sale_order WHERE name = %s", (order_name,))


# BAD: Exposing sensitive data in API
return {
    'id': order.id,
    'name': order.name,
    'cost_price': order.cost_price,  # Sensitive!
    'profit_margin': order.profit_margin,  # Sensitive!
}

# GOOD: Filter sensitive fields
return {
    'id': order.id,
    'name': order.name,
    'total': order.amount_total,
}


# BAD: No permission check
def delete_order(self):
    self.unlink()

# GOOD: Check permissions
def delete_order(self):
    if not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
        raise AccessError('Permission denied')
    self.unlink()
```

### 10.3 Security Testing

```python
class TestSecurity(TransactionCase):
    """Security test cases."""
    
    def test_user_cannot_access_other_orders(self):
        """Test that users can only see their own orders."""
        user1 = self.env['res.users'].create({...})
        user2 = self.env['res.users'].create({...})
        
        # Create order as user1
        order = self.env['sale.order'].with_user(user1).create({...})
        
        # User2 should not see the order
        orders = self.env['sale.order'].with_user(user2).search([
            ('id', '=', order.id)
        ])
        self.assertFalse(orders)
    
    def test_sql_injection_protection(self):
        """Test that ORM protects against SQL injection."""
        malicious_input = "'; DROP TABLE sale_order; --"
        
        # Should not raise error or execute malicious SQL
        result = self.env['sale.order'].search([
            ('name', '=', malicious_input)
        ])
        self.assertEqual(len(result), 0)
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Odoo Security Model Documentation*
