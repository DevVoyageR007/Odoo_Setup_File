# Record Rules and Access Rights Specification

**Document ID:** SD-BE-006  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Access Rights Framework](#2-access-rights-framework)
3. [Record Rules Framework](#3-record-rules-framework)
4. [Module-Specific Permissions](#4-module-specific-permissions)
5. [Data Access Matrix](#5-data-access-matrix)
6. [Implementation Examples](#6-implementation-examples)
7. [Testing and Validation](#7-testing-and-validation)

---

## 1. Introduction

This document specifies the access rights and record rules for all models in the Smart Distribution E-Commerce modules. It defines who can access what data and under what conditions.

### 1.1 Security Model

Odoo implements a multi-layer security model:
1. **Access Control Lists (ACL)**: Define CRUD permissions per model
2. **Record Rules**: Filter records based on dynamic conditions
3. **Field-Level Security**: Restrict access to specific fields
4. **Group-Based Permissions**: Role-based access control

---

## 2. Access Rights Framework

### 2.1 Group Hierarchy

```
Base Groups
├── Public (base.group_public)
├── Portal (base.group_portal)
└── Internal User (base.group_user)
    ├── Sales User (sales_team.group_sale_salesman)
    │   └── E-Commerce User (sd_ecommerce_website.group_ecommerce_user)
    │       └── E-Commerce Manager (sd_ecommerce_website.group_ecommerce_manager)
    │           └── Marketplace Admin (sd_ecommerce_website.group_marketplace_admin)
    └── Inventory User (stock.group_stock_user)
```

### 2.2 Standard Permission Levels

| Level | Code | Description |
|-------|------|-------------|
| Read | 1 | Can view records |
| Write | 1 | Can modify records |
| Create | 1 | Can create new records |
| Unlink | 1 | Can delete records |

### 2.3 Access Rights CSV Format

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
```

---

## 3. Record Rules Framework

### 3.1 Rule Components

| Attribute | Description | Required |
|-----------|-------------|----------|
| name | Rule name | Yes |
| model_id | Target model | Yes |
| domain_force | Filter domain | Yes |
| groups | Applied groups | No (default: global) |
| perm_read | Apply on read | Yes (default: True) |
| perm_write | Apply on write | Yes (default: True) |
| perm_create | Apply on create | Yes (default: True) |
| perm_unlink | Apply on unlink | Yes (default: True) |

### 3.2 Domain Operators

```python
# AND (default)
[('state', '=', 'draft'), ('user_id', '=', user.id)]

# OR
['|', ('user_id', '=', user.id), ('assigned_to', '=', user.id)]

# Complex combinations
['&', '|', 
    ('state', '=', 'draft'),
    ('state', '=', 'sent'),
    ('company_id', 'in', company_ids)]
```

---

## 4. Module-Specific Permissions

### 4.1 sd_ecommerce_website Module

#### Model: product.template

```csv
# security/ir.model.access.csv - Product Template
access_product_template_public,product.template.public,model_product_template,base.group_public,1,0,0,0
access_product_template_portal,product.template.portal,model_product_template,base.group_portal,1,0,0,0
access_product_template_ecom_user,product.template.ecom.user,model_product_template,group_ecommerce_user,1,0,0,0
access_product_template_ecom_manager,product.template.ecom.manager,model_product_template,group_ecommerce_manager,1,1,1,0
access_product_template_admin,product.template.admin,model_product_template,base.group_system,1,1,1,1
```

```xml
<!-- security/sd_ecommerce_security.xml - Product Template Record Rules -->
<record id="rule_product_template_published" model="ir.rule">
    <field name="name">Product Template: Published Only (Public)</field>
    <field name="model_id" ref="model_product_template"/>
    <field name="domain_force">[('website_published', '=', True)]</field>
    <field name="groups" eval="[(4, ref('base.group_public'))]"/>
</record>

<record id="rule_product_template_company" model="ir.rule">
    <field name="name">Product Template: Company Restriction</field>
    <field name="model_id" ref="model_product_template"/>
    <field name="domain_force">
        ['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]
    </field>
</record>
```

#### Model: sale.order (E-Commerce Extension)

```csv
# security/ir.model.access.csv - Sale Order
access_sale_order_public,sale.order.public,model_sale_order,base.group_public,0,0,0,0
access_sale_order_portal,sale.order.portal,model_sale_order,base.group_portal,1,0,0,0
access_sale_order_ecom_user,sale.order.ecom.user,model_sale_order,group_ecommerce_user,1,1,1,0
access_sale_order_ecom_manager,sale.order.ecom.manager,model_sale_order,group_ecommerce_manager,1,1,1,0
```

```xml
<!-- security/sd_ecommerce_security.xml - Sale Order Record Rules -->
<record id="rule_sale_order_portal_own" model="ir.rule">
    <field name="name">Sale Order: Portal User Own Orders</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="domain_force">[('partner_id', '=', user.partner_id.id)]</field>
    <field name="groups" eval="[(4, ref('base.group_portal'))]"/>
</record>

<record id="rule_sale_order_ecom_user" model="ir.rule">
    <field name="name">Sale Order: User Own or Assigned</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="domain_force">
        ['|', ('user_id', '=', user.id), ('user_id', '=', False)]
    </field>
    <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
</record>

<record id="rule_sale_order_channel_restriction" model="ir.rule">
    <field name="name">Sale Order: Channel Restriction</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="domain_force">
        ['|', 
         ('ecommerce_channel', '=', False),
         ('ecommerce_channel', 'in', user.assigned_channel_ids.mapped('code'))]
    </field>
    <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
</record>

<record id="rule_sale_order_manager_all" model="ir.rule">
    <field name="name">Sale Order: Manager Access All</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="domain_force">[(1, '=', 1)]</field>
    <field name="groups" eval="[(4, ref('group_ecommerce_manager'))]"/>
</record>
```

#### Model: res.partner (Customer)

```csv
# security/ir.model.access.csv - Partners
access_res_partner_public,res.partner.public,model_res_partner,base.group_public,0,0,0,0
access_res_partner_portal_own,res.partner.portal.own,model_res_partner,base.group_portal,1,0,0,0
access_res_partner_ecom_user,res.partner.ecom.user,model_res_partner,group_ecommerce_user,1,1,1,0
access_res_partner_ecom_manager,res.partner.ecom.manager,model_res_partner,group_ecommerce_manager,1,1,1,0
```

```xml
<!-- security/sd_ecommerce_security.xml - Partner Record Rules -->
<record id="rule_res_partner_portal_own" model="ir.rule">
    <field name="name">Partner: Portal Own Only</field>
    <field name="model_id" ref="base.model_res_partner"/>
    <field name="domain_force">[('id', '=', user.partner_id.id)]</field>
    <field name="groups" eval="[(4, ref('base.group_portal'))]"/>
</record>

<record id="rule_res_partner_ecom_user" model="ir.rule">
    <field name="name">Partner: E-Commerce User Access</field>
    <field name="model_id" ref="base.model_res_partner"/>
    <field name="domain_force">
        [('customer_rank', '>', 0)]
    </field>
    <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
</record>
```

### 4.2 sd_marketplace_integration Module

#### Model: marketplace.config

```csv
# security/ir.model.access.csv
access_marketplace_config_admin,marketplace.config.admin,model_marketplace_config,group_marketplace_admin,1,1,1,1
access_marketplace_config_manager,marketplace.config.manager,model_marketplace_config,group_ecommerce_manager,1,0,0,0
access_marketplace_config_user,marketplace.config.user,model_marketplace_config,group_ecommerce_user,1,0,0,0
```

```xml
<!-- security/sd_marketplace_security.xml -->
<record id="rule_marketplace_config_active" model="ir.rule">
    <field name="name">Marketplace Config: Active Only (Users)</field>
    <field name="model_id" ref="model_marketplace_config"/>
    <field name="domain_force">[('active', '=', True)]</field>
    <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
</record>
```

#### Model: marketplace.sync.log

```csv
# security/ir.model.access.csv
access_sync_log_manager,sync.log.manager,model_marketplace_sync_log,group_ecommerce_manager,1,0,0,0
access_sync_log_admin,sync.log.admin,model_marketplace_sync_log,group_marketplace_admin,1,1,1,1
```

### 4.3 sd_payment_bd Module

#### Model: payment.transaction.bd

```csv
# security/ir.model.access.csv
access_payment_transaction_user,payment.transaction.user,model_payment_transaction_bd,group_ecommerce_user,1,0,0,0
access_payment_transaction_manager,payment.transaction.manager,model_payment_transaction_bd,group_ecommerce_manager,1,1,0,0
access_payment_transaction_admin,payment.transaction.admin,model_payment_transaction_bd,base.group_system,1,1,1,1
```

```xml
<!-- security/sd_payment_security.xml -->
<record id="rule_payment_transaction_own_orders" model="ir.rule">
    <field name="name">Payment Transaction: Own Orders Only</field>
    <field name="model_id" ref="model_payment_transaction_bd"/>
    <field name="domain_force">
        [('sale_order_ids.user_id', '=', user.id)]
    </field>
    <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
</record>

<record id="rule_payment_transaction_manager_all" model="ir.rule">
    <field name="name">Payment Transaction: Manager Access</field>
    <field name="model_id" ref="model_payment_transaction_bd"/>
    <field name="domain_force">[(1, '=', 1)]</field>
    <field name="groups" eval="[(4, ref('group_ecommerce_manager'))]"/>
</record>
```

### 4.4 sd_courier_integration Module

#### Model: delivery.carrier (Extension)

```csv
# security/ir.model.access.csv
access_delivery_carrier_ecom_user,delivery.carrier.ecom.user,model_delivery_carrier,group_ecommerce_user,1,0,0,0
access_delivery_carrier_ecom_manager,delivery.carrier.ecom.manager,model_delivery_carrier,group_ecommerce_manager,1,1,1,0
```

#### Model: courier.tracking

```csv
# security/ir.model.access.csv
access_courier_tracking_user,courier.tracking.user,model_courier_tracking,group_ecommerce_user,1,0,0,0
access_courier_tracking_manager,courier.tracking.manager,model_courier_tracking,group_ecommerce_manager,1,1,1,0
```

### 4.5 sd_inventory_sync Module

#### Model: inventory.sync.log

```csv
# security/ir.model.access.csv
access_inventory_sync_log_user,inventory.sync.log.user,model_inventory_sync_log,group_ecommerce_user,1,0,0,0
access_inventory_sync_log_manager,inventory.sync.log.manager,model_inventory_sync_log,group_ecommerce_manager,1,1,0,0
access_inventory_sync_log_admin,inventory.sync.log.admin,model_inventory_sync_log,base.group_system,1,1,1,1
```

---

## 5. Data Access Matrix

### 5.1 Complete Access Matrix

| Model | Public | Portal | E-Com User | E-Com Manager | Admin |
|-------|--------|--------|------------|---------------|-------|
| **product.template** |||||
| - Read | Published | Published | All | All | All |
| - Write | - | - | - | All | All |
| - Create | - | - | - | All | All |
| - Delete | - | - | - | - | All |
| **sale.order** |||||
| - Read | - | Own | Own/Assigned | All | All |
| - Write | - | - | Own Draft | All | All |
| - Create | - | - | Yes | Yes | Yes |
| - Delete | - | - | Own Draft | - | All |
| **res.partner** |||||
| - Read | - | Own | Customers | All | All |
| - Write | - | Own | Customers | All | All |
| - Create | - | - | Yes | Yes | Yes |
| - Delete | - | - | - | - | All |
| **marketplace.config** |||||
| - Read | - | - | Active | All | All |
| - Write | - | - | - | - | All |
| **payment.transaction.bd** |||||
| - Read | - | - | Own Orders | All | All |
| - Write | - | - | - | Status | All |

### 5.2 Special Permissions

```python
# Field-level permissions
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    # Public fields
    name = fields.Char(string='Order Reference')
    amount_total = fields.Monetary(string='Total')
    
    # Manager-only fields
    cost_total = fields.Monetary(
        string='Total Cost',
        groups='sd_ecommerce_website.group_ecommerce_manager'
    )
    profit_margin = fields.Float(
        string='Profit Margin %',
        groups='sd_ecommerce_website.group_ecommerce_manager'
    )
    
    # Admin-only fields
    internal_notes = fields.Text(
        string='Internal Notes',
        groups='base.group_system'
    )
```

---

## 6. Implementation Examples

### 6.1 Complete Security File Example

```xml
<!-- security/sd_ecommerce_security.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- ==================== GROUPS ==================== -->
        <record id="group_ecommerce_user" model="res.groups">
            <field name="name">E-Commerce User</field>
            <field name="category_id" ref="base.module_category_sales_sales"/>
            <field name="implied_ids" eval="[
                (4, ref('sales_team.group_sale_salesman')),
                (4, ref('stock.group_stock_user')),
            ]"/>
        </record>
        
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
        
        <record id="group_marketplace_admin" model="res.groups">
            <field name="name">Marketplace Administrator</field>
            <field name="category_id" ref="base.module_category_sales_sales"/>
            <field name="implied_ids" eval="[
                (4, ref('group_ecommerce_manager')),
            ]"/>
        </record>
        
        <!-- ==================== RECORD RULES ==================== -->
        <!-- Product Template Rules -->
        <record id="rule_product_template_published" model="ir.rule">
            <field name="name">Product: Published Only (Public)</field>
            <field name="model_id" ref="model_product_template"/>
            <field name="domain_force">[('website_published', '=', True)]</field>
            <field name="groups" eval="[(4, ref('base.group_public'))]"/>
        </record>
        
        <!-- Sale Order Rules -->
        <record id="rule_sale_order_channel" model="ir.rule">
            <field name="name">Sale Order: Channel Restriction</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">
                ['|', 
                 ('ecommerce_channel', '=', False),
                 ('ecommerce_channel', 'in', user.assigned_channel_ids.mapped('code'))]
            </field>
            <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
        </record>
        
        <record id="rule_sale_order_manager" model="ir.rule">
            <field name="name">Sale Order: Manager Full Access</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_ecommerce_manager'))]"/>
        </record>
        
        <!-- Partner Rules -->
        <record id="rule_res_partner_customer" model="ir.rule">
            <field name="name">Partner: Customers Only</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="domain_force">[('customer_rank', '>', 0)]</field>
            <field name="groups" eval="[(4, ref('group_ecommerce_user'))]"/>
        </record>
    </data>
</odoo>
```

### 6.2 Programmatic Permission Checks

```python
# models/sale_order.py
from odoo.exceptions import AccessError

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def action_cancel(self):
        """Cancel order with permission checks."""
        for order in self:
            # Check if user can cancel this order
            if order.state == 'draft':
                # Users can cancel their own draft orders
                if (order.user_id != self.env.user and 
                    not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager')):
                    raise AccessError(
                        'You can only cancel your own draft orders.'
                    )
            else:
                # Only managers can cancel non-draft orders
                if not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
                    raise AccessError(
                        'Only managers can cancel confirmed orders.'
                    )
        
        return super().action_cancel()
    
    def action_force_confirm(self):
        """Force confirm order - requires manager permission."""
        if not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
            raise AccessError('Only managers can force confirm orders.')
        
        return self.action_confirm()
    
    def read(self, fields=None, load='_classic_read'):
        """Override read to filter sensitive fields."""
        result = super().read(fields, load)
        
        # If user is not manager, remove sensitive fields
        if not self.env.user.has_group('sd_ecommerce_website.group_ecommerce_manager'):
            sensitive_fields = ['cost_price', 'profit_margin', 'internal_notes']
            for record in result:
                for field in sensitive_fields:
                    record.pop(field, None)
        
        return result
```

---

## 7. Testing and Validation

### 7.1 Access Rights Tests

```python
# tests/test_security.py
from odoo.tests.common import TransactionCase
from odoo.exceptions import AccessError

class TestAccessRights(TransactionCase):
    """Test access rights configuration."""
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        # Create test users
        cls.user_ecom = cls.env['res.users'].create({
            'name': 'E-Commerce User',
            'login': 'ecom_user',
            'groups_id': [(6, 0, [cls.env.ref('sd_ecommerce_website.group_ecommerce_user').id])],
        })
        
        cls.user_manager = cls.env['res.users'].create({
            'name': 'E-Commerce Manager',
            'login': 'ecom_manager',
            'groups_id': [(6, 0, [cls.env.ref('sd_ecommerce_website.group_ecommerce_manager').id])],
        })
        
        cls.partner = cls.env['res.partner'].create({'name': 'Test Customer'})
    
    def test_user_can_create_order(self):
        """Test that e-commerce user can create orders."""
        order = self.env['sale.order'].with_user(self.user_ecom).create({
            'partner_id': self.partner.id,
        })
        self.assertTrue(order)
    
    def test_user_cannot_delete_confirmed_order(self):
        """Test that user cannot delete confirmed orders."""
        order = self.env['sale.order'].with_user(self.user_manager).create({
            'partner_id': self.partner.id,
        })
        order.action_confirm()
        
        with self.assertRaises(AccessError):
            order.with_user(self.user_ecom).unlink()
    
    def test_public_can_see_published_products(self):
        """Test public user can see published products."""
        public_user = self.env.ref('base.public_user')
        
        # Create published and unpublished products
        published = self.env['product.template'].create({
            'name': 'Published',
            'website_published': True,
        })
        unpublished = self.env['product.template'].create({
            'name': 'Unpublished',
            'website_published': False,
        })
        
        # Public user should only see published
        products = self.env['product.template'].with_user(public_user).search([])
        self.assertIn(published, products)
        self.assertNotIn(unpublished, products)
```

### 7.2 Record Rules Tests

```python
def test_record_rule_channel_restriction(self):
    """Test that users only see orders from their assigned channels."""
    # Assign channel to user
    self.user_ecom.write({
        'assigned_channel_ids': [(4, self.env.ref('sd_ecommerce_website.channel_rokomari').id)]
    })
    
    # Create orders from different channels
    order_rokomari = self.env['sale.order'].create({
        'partner_id': self.partner.id,
        'ecommerce_channel': 'rokomari',
    })
    order_foodpanda = self.env['sale.order'].create({
        'partner_id': self.partner.id,
        'ecommerce_channel': 'foodpanda',
    })
    
    # User should only see Rokomari order
    orders = self.env['sale.order'].with_user(self.user_ecom).search([])
    self.assertIn(order_rokomari, orders)
    self.assertNotIn(order_foodpanda, orders)
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Record Rules and Access Rights Specification*
