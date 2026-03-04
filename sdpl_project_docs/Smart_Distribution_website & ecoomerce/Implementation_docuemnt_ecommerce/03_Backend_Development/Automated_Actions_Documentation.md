# Automated Actions Documentation

**Document ID:** SD-BE-008  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Automated Actions Overview](#2-automated-actions-overview)
3. [Cron Jobs Configuration](#3-cron-jobs-configuration)
4. [Server Actions](#4-server-actions)
5. [Automated Rules](#5-automated-rules)
6. [Scheduled Tasks](#6-scheduled-tasks)
7. [Event-Driven Actions](#7-event-driven-actions)
8. [Notification Automation](#8-notification-automation)
9. [Data Cleanup Automation](#9-data-cleanup-automation)
10. [Monitoring and Alerting](#10-monitoring-and-alerting)

---

## 1. Introduction

This document describes all automated actions, scheduled jobs, and event-driven automations in the Smart Distribution E-Commerce platform. These automations ensure efficient operation without manual intervention.

### 1.1 Automation Categories

| Category | Description | Examples |
|----------|-------------|----------|
| Scheduled | Time-based execution | Hourly sync, daily reports |
| Event-Driven | Triggered by record changes | Order confirmation, stock updates |
| Conditional | Based on specific conditions | Low stock alerts, payment reminders |
| Maintenance | System maintenance tasks | Log cleanup, cache clearing |

---

## 2. Automated Actions Overview

### 2.1 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      AUTOMATION ARCHITECTURE                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐  │
│  │  SCHEDULED JOBS  │    │  EVENT TRIGGERS  │    │  CONDITIONAL     │  │
│  │                  │    │                  │    │  RULES           │  │
│  │  • Cron jobs     │    │  • On create     │    │  • If/Then       │  │
│  │  • Intervals     │    │  • On write      │    │  • Time-based    │  │
│  │  • Specific time │    │  • On delete     │    │  • Threshold     │  │
│  └────────┬─────────┘    └────────┬─────────┘    └────────┬─────────┘  │
│           │                       │                       │            │
│           └───────────────────────┼───────────────────────┘            │
│                                   │                                    │
│                                   ▼                                    │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                      ACTION EXECUTION ENGINE                      │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐         │  │
│  │  │  Email   │  │  SMS     │  │  Webhook │  │  Method  │         │  │
│  │  │  Send    │  │  Send    │  │  Call    │  │  Call    │         │  │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘         │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Automation Trigger Types

```python
class AutomationTrigger:
    """Automation trigger definitions."""
    
    # Time-based triggers
    CRON = 'cron'
    INTERVAL = 'interval'
    SPECIFIC_TIME = 'specific_time'
    
    # Event-based triggers
    ON_CREATE = 'on_create'
    ON_WRITE = 'on_write'
    ON_DELETE = 'on_delete'
    ON_UNLINK = 'on_unlink'
    
    # State-based triggers
    ON_STATE_CHANGE = 'on_state_change'
    
    # Custom triggers
    WEBHOOK = 'webhook'
    MANUAL = 'manual'
```

---

## 3. Cron Jobs Configuration

### 3.1 Marketplace Sync Jobs

```xml
<!-- data/cron_marketplace.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- Rokomari Order Sync - Every 15 minutes -->
        <record id="ir_cron_sync_rokomari_orders" model="ir.cron">
            <field name="name">Sync Rokomari Orders</field>
            <field name="model_id" ref="model_marketplace_rokomari_connector"/>
            <field name="state">code</field>
            <field name="code">
model.search([('active', '=', True)]).sync_orders()
            </field>
            <field name="interval_number">15</field>
            <field name="interval_type">minutes</field>
            <field name="numbercall">-1</field>
            <field name="doall">False</field>
            <field name="active">True</field>
        </record>
        
        <!-- Foodpanda Menu Sync - Every 5 minutes -->
        <record id="ir_cron_sync_foodpanda_menu" model="ir.cron">
            <field name="name">Sync Foodpanda Menu</field>
            <field name="model_id" ref="model_marketplace_foodpanda_connector"/>
            <field name="state">code</field>
            <field name="code">
model.search([('active', '=', True)]).sync_menu()
            </field>
            <field name="interval_number">5</field>
            <field name="interval_type">minutes</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
        </record>
        
        <!-- Othoba Order Sync - Every 15 minutes -->
        <record id="ir_cron_sync_othoba_orders" model="ir.cron">
            <field name="name">Sync Othoba Orders</field>
            <field name="model_id" ref="model_marketplace_othoba_connector"/>
            <field name="state">code</field>
            <field name="code">
model.search([('active', '=', True)]).sync_orders()
            </field>
            <field name="interval_number">15</field>
            <field name="interval_type">minutes</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
        </record>
    </data>
</odoo>
```

### 3.2 Inventory Sync Jobs

```xml
<!-- data/cron_inventory.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- Full Inventory Sync - Every 10 minutes -->
        <record id="ir_cron_full_inventory_sync" model="ir.cron">
            <field name="name">Full Inventory Sync</field>
            <field name="model_id" ref="model_inventory_sync_manager"/>
            <field name="state">code</field>
            <field name="code">
model.sync_to_all_channels()
            </field>
            <field name="interval_number">10</field>
            <field name="interval_type">minutes</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
        </record>
        
        <!-- Low Stock Check - Every hour -->
        <record id="ir_cron_check_low_stock" model="ir.cron">
            <field name="name">Check Low Stock</field>
            <field name="model_id" ref="model_product_template"/>
            <field name="state">code</field>
            <field name="code">
model.check_low_stock_and_notify()
            </field>
            <field name="interval_number">1</field>
            <field name="interval_type">hours</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
        </record>
    </data>
</odoo>
```

### 3.3 Maintenance Jobs

```xml
<!-- data/cron_maintenance.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">
        <!-- Cleanup Expired Carts - Daily at 2 AM -->
        <record id="ir_cron_cleanup_expired_carts" model="ir.cron">
            <field name="name">Cleanup Expired Carts</field>
            <field name="model_id" ref="model_website_cart"/>
            <field name="state">code</field>
            <field name="code">
model.cleanup_expired()
            </field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="nextcall">
                fields.Datetime.now().replace(hour=2, minute=0, second=0) + timedelta(days=1)
            </field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
        </record>
        
        <!-- Cleanup Old Sync Logs - Weekly -->
        <record id="ir_cron_cleanup_sync_logs" model="ir.cron">
            <field name="name">Cleanup Old Sync Logs</field>
            <field name="model_id" ref="model_marketplace_sync_log"/>
            <field name="state">code</field>
            <field name="code">
model.cleanup_old_logs(days=30)
            </field>
            <field name="interval_number">7</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
        </record>
        
        <!-- Generate Daily Report - Daily at 6 AM -->
        <record id="ir_cron_daily_report" model="ir.cron">
            <field name="name">Generate Daily Report</field>
            <field name="model_id" ref="model_ecommerce_report"/>
            <field name="state">code</field>
            <field name="code">
model.generate_daily_report()
            </field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="nextcall">
                fields.Datetime.now().replace(hour=6, minute=0, second=0) + timedelta(days=1)
            </field>
            <field name="numbercall">-1</field>
            <field name="active">True</field>
        </record>
    </data>
</odoo>
```

---

## 4. Server Actions

### 4.1 Order Processing Actions

```xml
<!-- data/server_actions.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data>
        <!-- Auto-validate Order -->
        <record id="action_auto_validate_order" model="ir.actions.server">
            <field name="name">Auto-Validate Order</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="state">code</field>
            <field name="code">
if record.ecommerce_status == 'pending':
    record.action_validate_order()
            </field>
        </record>
        
        <!-- Send Order Confirmation Email -->
        <record id="action_send_order_confirmation" model="ir.actions.server">
            <field name="name">Send Order Confirmation</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="state">code</field>
            <field name="code">
template = env.ref('sd_ecommerce_website.email_template_order_confirmation')
template.send_mail(record.id, force_send=True)
            </field>
        </record>
        
        <!-- Update Inventory After Order -->
        <record id="action_update_inventory" model="ir.actions.server">
            <field name="name">Trigger Inventory Sync</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="state">code</field>
            <field name="code">
for line in record.order_line:
    line.product_id.product_tmpl_id._trigger_inventory_sync()
            </field>
        </record>
    </data>
</odoo>
```

### 4.2 Notification Actions

```xml
<!-- data/notification_actions.xml -->
<odoo>
    <data>
        <!-- Send Low Stock Alert -->
        <record id="action_send_low_stock_alert" model="ir.actions.server">
            <field name="name">Send Low Stock Alert</field>
            <field name="model_id" ref="product.model_product_template"/>
            <field name="state">code</field>
            <field name="code">
if record.ecommerce_stock_qty <= record.reordering_min_qty:
    env['sd.notification.service'].send_low_stock_alert(record)
            </field>
        </record>
        
        <!-- Send Payment Reminder -->
        <record id="action_send_payment_reminder" model="ir.actions.server">
            <field name="name">Send Payment Reminder</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="state">code</field>
            <field name="code">
if record.ecommerce_status == 'payment_pending':
    template = env.ref('sd_payment_bd.email_payment_reminder')
    template.send_mail(record.id, force_send=True)
            </field>
        </record>
    </data>
</odoo>
```

---

## 5. Automated Rules

### 5.1 Order Automation Rules

```python
class AutomationRule(models.Model):
    _name = 'automation.rule'
    _description = 'Automation Rule'
    
    name = fields.Char(string='Name', required=True)
    model_id = fields.Many2one('ir.model', string='Model', required=True)
    trigger = fields.Selection([
        ('on_create', 'On Create'),
        ('on_write', 'On Update'),
        ('on_state_change', 'On State Change'),
        ('on_schedule', 'Scheduled'),
    ], required=True)
    
    condition_domain = fields.Char(string='Condition', default='[]')
    state_trigger = fields.Char(string='State Field Trigger')
    
    action_type = fields.Selection([
        ('email', 'Send Email'),
        ('sms', 'Send SMS'),
        ('webhook', 'Call Webhook'),
        ('method', 'Execute Method'),
        ('notification', 'System Notification'),
    ], required=True)
    
    action_template_id = fields.Many2one('mail.template', string='Email Template')
    action_method = fields.Char(string='Method Name')
    action_webhook_url = fields.Char(string='Webhook URL')
    action_message = fields.Text(string='Message')
    
    active = fields.Boolean(default=True)
    sequence = fields.Integer(default=10)
```

```xml
<!-- data/automation_rules.xml -->
<odoo>
    <data noupdate="1">
        <!-- Rule: Send welcome email to new customers -->
        <record id="rule_welcome_email" model="automation.rule">
            <field name="name">Send Welcome Email</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="trigger">on_create</field>
            <field name="condition_domain">[('customer_rank', '>', 0)]</field>
            <field name="action_type">email</field>
            <field name="action_template_id" ref="email_template_welcome"/>
        </record>
        
        <!-- Rule: Notify on high-value orders -->
        <record id="rule_high_value_order" model="automation.rule">
            <field name="name">High Value Order Alert</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="trigger">on_create</field>
            <field name="condition_domain">[('amount_total', '>', 50000)]</field>
            <field name="action_type">notification</field>
            <field name="action_message">High value order received: {{ object.name }}</field>
        </record>
        
        <!-- Rule: Payment reminder after 1 hour -->
        <record id="rule_payment_reminder" model="automation.rule">
            <field name="name">Payment Reminder</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="trigger">on_schedule</field>
            <field name="condition_domain">[('ecommerce_status', '=', 'payment_pending')]</field>
            <field name="action_type">email</field>
            <field name="action_template_id" ref="email_template_payment_reminder"/>
        </record>
    </data>
</odoo>
```

### 5.2 Stock Alert Rules

```python
class StockAlertRule(models.Model):
    _name = 'stock.alert.rule'
    _description = 'Stock Alert Rule'
    
    name = fields.Char(string='Name', required=True)
    product_category_id = fields.Many2one('product.category', string='Category')
    product_id = fields.Many2one('product.product', string='Specific Product')
    
    min_qty = fields.Float(string='Minimum Quantity')
    max_qty = fields.Float(string='Maximum Quantity')
    
    notify_user_ids = fields.Many2many('res.users', string='Notify Users')
    notify_group_ids = fields.Many2many('res.groups', string='Notify Groups')
    
    email_template_id = fields.Many2one('mail.template', string='Email Template')
    
    @api.model
def check_all_rules(self):
    """Check all stock alert rules."""
    for rule in self.search([('active', '=', True)]):
        rule._check_rule()
    
    def _check_rule(self):
        """Check individual rule and send alerts if needed."""
        domain = [('type', '=', 'product')]
        
        if self.product_id:
            domain.append(('id', '=', self.product_id.id))
        elif self.product_category_id:
            domain.append(('categ_id', '=', self.product_category_id.id))
        
        products = self.env['product.product'].search(domain)
        
        low_stock_products = products.filtered(
            lambda p: p.ecommerce_stock_qty <= self.min_qty
        )
        
        if low_stock_products:
            self._send_alert(low_stock_products)
    
    def _send_alert(self, products):
        """Send stock alert notification."""
        # Get all users to notify
        users = self.notify_user_ids
        for group in self.notify_group_ids:
            users |= group.users
        
        # Send email
        if self.email_template_id:
            for product in products:
                self.email_template_id.send_mail(product.id)
```

---

## 6. Scheduled Tasks

### 6.1 Task Scheduler Implementation

```python
class ScheduledTask(models.Model):
    _name = 'scheduled.task'
    _description = 'Scheduled Task'
    _order = 'next_execution'
    
    name = fields.Char(string='Name', required=True)
    task_type = fields.Selection([
        ('sync', 'Synchronization'),
        ('cleanup', 'Cleanup'),
        ('report', 'Report Generation'),
        ('notification', 'Notification'),
        ('maintenance', 'Maintenance'),
    ], required=True)
    
    frequency = fields.Selection([
        ('minute', 'Every Minute'),
        ('hourly', 'Hourly'),
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('custom', 'Custom'),
    ], default='hourly')
    
    custom_minutes = fields.Integer(string='Custom Interval (Minutes)')
    specific_time = fields.Float(string='Specific Time (Hours)')
    
    last_execution = fields.Datetime(string='Last Execution')
    next_execution = fields.Datetime(string='Next Execution')
    
    status = fields.Selection([
        ('pending', 'Pending'),
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ], default='pending')
    
    model_name = fields.Char(string='Model')
    method_name = fields.Char(string='Method')
    
    @api.model
def process_pending_tasks(self):
    """Process all pending scheduled tasks."""
    now = fields.Datetime.now()
    
    pending_tasks = self.search([
        ('next_execution', '<=', now),
        ('status', 'in', ['pending', 'completed', 'failed']),
    ])
    
    for task in pending_tasks:
        try:
            task.write({'status': 'running'})
            
            # Execute task
            model = self.env[task.model_name]
            method = getattr(model, task.method_name)
            method()
            
            task.write({
                'status': 'completed',
                'last_execution': now,
                'next_execution': task._calculate_next_execution(),
            })
        except Exception as e:
            task.write({
                'status': 'failed',
                'last_execution': now,
            })
            _logger.error(f'Task {task.name} failed: {e}')
    
    def _calculate_next_execution(self):
        """Calculate next execution time."""
        now = fields.Datetime.now()
        
        if self.frequency == 'minute':
            return now + timedelta(minutes=1)
        elif self.frequency == 'hourly':
            return now + timedelta(hours=1)
        elif self.frequency == 'daily':
            return now + timedelta(days=1)
        elif self.frequency == 'weekly':
            return now + timedelta(weeks=1)
        elif self.frequency == 'custom':
            return now + timedelta(minutes=self.custom_minutes)
        
        return now
```

### 6.2 Pre-Configured Scheduled Tasks

```python
class TaskConfigurator(models.TransientModel):
    _name = 'task.configurator'
    _description = 'Task Configurator'
    
    @api.model
def setup_default_tasks(self):
    """Setup default scheduled tasks."""
    tasks = [
        {
            'name': 'Sync Rokomari Orders',
            'task_type': 'sync',
            'frequency': 'custom',
            'custom_minutes': 15,
            'model_name': 'marketplace.rokomari.connector',
            'method_name': 'cron_sync_orders',
        },
        {
            'name': 'Sync Foodpanda Menu',
            'task_type': 'sync',
            'frequency': 'custom',
            'custom_minutes': 5,
            'model_name': 'marketplace.foodpanda.connector',
            'method_name': 'cron_sync_menu',
        },
        {
            'name': 'Full Inventory Sync',
            'task_type': 'sync',
            'frequency': 'custom',
            'custom_minutes': 10,
            'model_name': 'inventory.sync.manager',
            'method_name': 'cron_sync_all',
        },
        {
            'name': 'Cleanup Expired Carts',
            'task_type': 'cleanup',
            'frequency': 'daily',
            'specific_time': 2.0,  # 2 AM
            'model_name': 'website.cart',
            'method_name': 'cron_cleanup_expired',
        },
        {
            'name': 'Generate Daily Sales Report',
            'task_type': 'report',
            'frequency': 'daily',
            'specific_time': 6.0,  # 6 AM
            'model_name': 'ecommerce.report',
            'method_name': 'cron_generate_daily',
        },
    ]
    
    for task_data in tasks:
        existing = self.env['scheduled.task'].search([
            ('name', '=', task_data['name'])
        ])
        if not existing:
            self.env['scheduled.task'].create(task_data)
```

---

## 7. Event-Driven Actions

### 7.1 Event Bus Implementation

```python
class EventBus(models.Model):
    _name = 'event.bus'
    _description = 'Event Bus for Inter-Module Communication'
    
    @api.model
def publish(self, event_type, payload):
    """Publish event to all subscribers."""
    _logger.info(f'Publishing event: {event_type}')
    
    # Find all subscribers
    subscribers = self.env['event.subscriber'].search([
        ('event_type', '=', event_type),
        ('active', '=', True),
    ])
    
    for subscriber in subscribers:
        try:
            self._notify_subscriber(subscriber, payload)
        except Exception as e:
            _logger.error(f'Failed to notify subscriber {subscriber.name}: {e}')
    
    # Also store event for audit
    self.env['event.log'].create({
        'event_type': event_type,
        'payload': json.dumps(payload),
        'timestamp': fields.Datetime.now(),
    })
    
    def _notify_subscriber(self, subscriber, payload):
        """Notify individual subscriber."""
        if subscriber.action_type == 'webhook':
            requests.post(subscriber.webhook_url, json=payload, timeout=10)
        elif subscriber.action_type == 'method':
            model = self.env[subscriber.model_name]
            method = getattr(model, subscriber.method_name)
            method(payload)


class EventSubscriber(models.Model):
    _name = 'event.subscriber'
    _description = 'Event Subscriber'
    
    name = fields.Char(string='Name', required=True)
    event_type = fields.Char(string='Event Type', required=True)
    
    action_type = fields.Selection([
        ('webhook', 'Webhook'),
        ('method', 'Method Call'),
    ], required=True)
    
    webhook_url = fields.Char(string='Webhook URL')
    model_name = fields.Char(string='Model')
    method_name = fields.Char(string='Method')
    
    active = fields.Boolean(default=True)
```

### 7.2 Event Definitions

```python
class EcommerceEvents:
    """E-commerce event definitions."""
    
    # Order events
    ORDER_CREATED = 'order.created'
    ORDER_CONFIRMED = 'order.confirmed'
    ORDER_PAID = 'order.paid'
    ORDER_SHIPPED = 'order.shipped'
    ORDER_DELIVERED = 'order.delivered'
    ORDER_CANCELLED = 'order.cancelled'
    ORDER_RETURNED = 'order.returned'
    
    # Payment events
    PAYMENT_INITIATED = 'payment.initiated'
    PAYMENT_SUCCESS = 'payment.success'
    PAYMENT_FAILED = 'payment.failed'
    PAYMENT_REFUNDED = 'payment.refunded'
    
    # Inventory events
    STOCK_UPDATED = 'stock.updated'
    LOW_STOCK = 'stock.low'
    OUT_OF_STOCK = 'stock.out'
    
    # Customer events
    CUSTOMER_REGISTERED = 'customer.registered'
    CUSTOMER_LOGIN = 'customer.login'
    
    # Product events
    PRODUCT_PUBLISHED = 'product.published'
    PRODUCT_UNPUBLISHED = 'product.unpublished'
    PRICE_CHANGED = 'product.price_changed'
```

### 7.3 Using Event Bus in Models

```python
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def action_confirm(self):
        result = super().action_confirm()
        
        # Publish order confirmed event
        self.env['event.bus'].publish(
            EcommerceEvents.ORDER_CONFIRMED,
            {
                'order_id': self.id,
                'order_name': self.name,
                'partner_id': self.partner_id.id,
                'amount_total': self.amount_total,
                'ecommerce_channel': self.ecommerce_channel,
            }
        )
        
        return result


class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    def write(self, vals):
        result = super().write(vals)
        
        if 'ecommerce_stock_qty' in vals:
            for product in self:
                if product.ecommerce_stock_qty <= 0:
                    self.env['event.bus'].publish(
                        EcommerceEvents.OUT_OF_STOCK,
                        {
                            'product_id': product.id,
                            'product_name': product.name,
                            'sku': product.default_code,
                        }
                    )
                elif product.ecommerce_stock_qty <= product.reordering_min_qty:
                    self.env['event.bus'].publish(
                        EcommerceEvents.LOW_STOCK,
                        {
                            'product_id': product.id,
                            'product_name': product.name,
                            'current_stock': product.ecommerce_stock_qty,
                        }
                    )
        
        return result
```

---

## 8. Notification Automation

### 8.1 Notification Templates

```xml
<!-- data/email_templates.xml -->
<odoo>
    <data noupdate="1">
        <!-- Order Confirmation -->
        <record id="email_template_order_confirmation" model="mail.template">
            <field name="name">Order Confirmation</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="email_from">{{ object.company_id.email }}</field>
            <field name="email_to">{{ object.partner_id.email }}</field>
            <field name="subject">Order Confirmation - {{ object.name }}</field>
            <field name="body_html" type="html">
                <![CDATA[
                <p>Dear {{ object.partner_id.name }},</p>
                <p>Thank you for your order! Your order number is <strong>{{ object.name }}</strong>.</p>
                <p>Order Total: {{ object.amount_total }} {{ object.currency_id.name }}</p>
                <p>We'll notify you when your order is shipped.</p>
                ]]>
            </field>
        </record>
        
        <!-- Shipment Notification -->
        <record id="email_template_shipment" model="mail.template">
            <field name="name">Shipment Notification</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="email_from">{{ object.company_id.email }}</field>
            <field name="email_to">{{ object.partner_id.email }}</field>
            <field name="subject">Your Order {{ object.name }} Has Been Shipped</field>
            <field name="body_html" type="html">
                <![CDATA[
                <p>Dear {{ object.partner_id.name }},</p>
                <p>Great news! Your order <strong>{{ object.name }}</strong> has been shipped.</p>
                <p>Tracking Number: {{ object.tracking_number }}</p>
                <p>You can track your order at: {{ object.tracking_url }}</p>
                ]]>
            </field>
        </record>
    </data>
</odoo>
```

### 8.2 SMS Notification Automation

```python
class SMSNotificationService(models.AbstractModel):
    _name = 'sms.notification.service'
    _description = 'SMS Notification Service'
    
    def send_order_confirmation(self, order):
        """Send order confirmation SMS."""
        if not order.partner_id.phone:
            return
        
        message = (
            f'Thank you for your order! '
            f'Order #: {order.name}. '
            f'Amount: {order.amount_total} {order.currency_id.name}'
        )
        
        self._send_sms(order.partner_id.phone, message)
    
    def send_shipment_notification(self, order):
        """Send shipment notification SMS."""
        if not order.partner_id.phone or not order.tracking_number:
            return
        
        message = (
            f'Your order {order.name} has been shipped. '
            f'Track: {order.tracking_url}'
        )
        
        self._send_sms(order.partner_id.phone, message)
    
    def send_delivery_notification(self, order):
        """Send delivery confirmation SMS."""
        if not order.partner_id.phone:
            return
        
        message = (
            f'Your order {order.name} has been delivered. '
            f'Thank you for shopping with us!'
        )
        
        self._send_sms(order.partner_id.phone, message)
    
    def send_payment_reminder(self, order):
        """Send payment reminder SMS."""
        if not order.partner_id.phone:
            return
        
        message = (
            f'Reminder: Payment pending for order {order.name}. '
            f'Amount: {order.amount_total} {order.currency_id.name}. '
            f'Please complete your payment.'
        )
        
        self._send_sms(order.partner_id.phone, message)
    
    def _send_sms(self, phone, message):
        """Send SMS via SSL Wireless gateway."""
        # Implementation using SSL Wireless API
        api_url = self.env['ir.config_parameter'].sudo().get_param('sms.api_url')
        api_key = self.env['ir.config_parameter'].sudo().get_param('sms.api_key')
        
        response = requests.post(api_url, {
            'api_token': api_key,
            'to': phone,
            'message': message,
        })
        
        return response.json()
```

---

## 9. Data Cleanup Automation

### 9.1 Cleanup Policies

```python
class CleanupPolicy(models.Model):
    _name = 'cleanup.policy'
    _description = 'Data Cleanup Policy'
    
    name = fields.Char(string='Name', required=True)
    model_id = fields.Many2one('ir.model', string='Model', required=True)
    
    retention_days = fields.Integer(string='Retention Period (Days)', required=True)
    
    condition_domain = fields.Char(string='Additional Conditions', default='[]')
    
    cleanup_type = fields.Selection([
        ('delete', 'Delete Records'),
        ('archive', 'Archive Records'),
        ('anonymize', 'Anonymize Data'),
    ], default='delete')
    
    active = fields.Boolean(default=True)
    last_run = fields.Datetime(string='Last Run')
    records_processed = fields.Integer(string='Records Processed')
    
    @api.model
def run_all_policies(self):
    """Execute all active cleanup policies."""
    for policy in self.search([('active', '=', True)]):
        policy._execute()
    
    def _execute(self):
        """Execute cleanup policy."""
        cutoff_date = fields.Datetime.now() - timedelta(days=self.retention_days)
        
        domain = [('create_date', '<', cutoff_date)]
        domain.extend(eval(self.condition_domain))
        
        model = self.env[self.model_id.model]
        records = model.search(domain)
        
        count = len(records)
        
        if self.cleanup_type == 'delete':
            records.unlink()
        elif self.cleanup_type == 'archive':
            records.write({'active': False})
        elif self.cleanup_type == 'anonymize':
            records._anonymize_data()
        
        self.write({
            'last_run': fields.Datetime.now(),
            'records_processed': count,
        })
```

### 9.2 Pre-Configured Cleanup Policies

```xml
<!-- data/cleanup_policies.xml -->
<odoo>
    <data noupdate="1">
        <!-- Cleanup old abandoned carts -->
        <record id="cleanup_abandoned_carts" model="cleanup.policy">
            <field name="name">Cleanup Abandoned Carts</field>
            <field name="model_id" ref="model_website_cart"/>
            <field name="retention_days">7</field>
            <field name="condition_domain">[('state', '=', 'abandoned')]</field>
            <field name="cleanup_type">delete</field>
        </record>
        
        <!-- Archive old sync logs -->
        <record id="cleanup_sync_logs" model="cleanup.policy">
            <field name="name">Archive Old Sync Logs</field>
            <field name="model_id" ref="model_marketplace_sync_log"/>
            <field name="retention_days">30</field>
            <field name="cleanup_type">archive</field>
        </record>
        
        <!-- Delete old API logs -->
        <record id="cleanup_api_logs" model="cleanup.policy">
            <field name="name">Delete Old API Logs</field>
            <field name="model_id" ref="model_api_request_log"/>
            <field name="retention_days">90</field>
            <field name="cleanup_type">delete</field>
        </record>
        
        <!-- Anonymize old customer data -->
        <record id="cleanup_customer_data" model="cleanup.policy">
            <field name="name">Anonymize Old Customer Data</field>
            <field name="model_id" ref="model_res_partner"/>
            <field name="retention_days">365</field>
            <field name="condition_domain">[('customer_rank', '>', 0), ('active', '=', False)]</field>
            <field name="cleanup_type">anonymize</field>
        </record>
    </data>
</odoo>
```

---

## 10. Monitoring and Alerting

### 10.1 Automation Health Monitoring

```python
class AutomationMonitor(models.Model):
    _name = 'automation.monitor'
    _description = 'Automation Health Monitor'
    
    @api.model
def check_automation_health(self):
    """Check health of all automation components."""
    issues = []
    
        # Check cron jobs
        cron_issues = self._check_cron_jobs()
        issues.extend(cron_issues)
        
        # Check scheduled tasks
        task_issues = self._check_scheduled_tasks()
        issues.extend(task_issues)
        
        # Check event queue
        event_issues = self._check_event_queue()
        issues.extend(event_issues)
        
        # Send alert if issues found
        if issues:
            self._send_health_alert(issues)
        
        return issues
    
    def _check_cron_jobs(self):
        """Check cron job status."""
        issues = []
        
        cron_jobs = self.env['ir.cron'].search([
            ('active', '=', True),
        ])
        
        for job in cron_jobs:
            # Check if job is running too long
            if job.state == 'running':
                # Get running time
                logs = self.env['ir.cron.log'].search([
                    ('cron_id', '=', job.id),
                ], limit=1, order='start_time desc')
                
                if logs and logs[0].start_time:
                    duration = fields.Datetime.now() - logs[0].start_time
                    if duration > timedelta(hours=1):
                        issues.append({
                            'type': 'cron',
                            'severity': 'high',
                            'message': f'Cron job "{job.name}" running for {duration}',
                        })
        
        return issues
    
    def _send_health_alert(self, issues):
        """Send health alert to administrators."""
        template = self.env.ref('sd_ecommerce_website.email_automation_health_alert')
        
        admin_group = self.env.ref('base.group_system')
        admin_users = admin_group.users
        
        for user in admin_users:
            if user.email:
                template.send_mail(user.id, email_values={
                    'email_to': user.email,
                })
```

### 10.2 Automation Metrics

```python
class AutomationMetrics(models.Model):
    _name = 'automation.metrics'
    _description = 'Automation Metrics'
    
    date = fields.Date(string='Date', required=True)
    
    # Cron metrics
    cron_executions = fields.Integer(string='Cron Executions')
    cron_failures = fields.Integer(string='Cron Failures')
    avg_cron_duration = fields.Float(string='Avg Cron Duration (seconds)')
    
    # Event metrics
    events_published = fields.Integer(string='Events Published')
    events_processed = fields.Integer(string='Events Processed')
    event_backlog = fields.Integer(string='Event Backlog')
    
    # Notification metrics
    emails_sent = fields.Integer(string='Emails Sent')
    sms_sent = fields.Integer(string='SMS Sent')
    notification_failures = fields.Integer(string='Notification Failures')
    
    @api.model
def collect_daily_metrics(self):
    """Collect metrics for the previous day."""
    yesterday = fields.Date.today() - timedelta(days=1)
    
    # Calculate metrics
    metrics = {
        'date': yesterday,
        'cron_executions': self._count_cron_executions(yesterday),
        'cron_failures': self._count_cron_failures(yesterday),
        'events_published': self._count_events_published(yesterday),
        'emails_sent': self._count_emails_sent(yesterday),
        'sms_sent': self._count_sms_sent(yesterday),
    }
    
    self.create(metrics)
    
    def _count_cron_executions(self, date):
        """Count cron executions for date."""
        return self.env['ir.cron.log'].search_count([
            ('start_time', '>=', date),
            ('start_time', '<', date + timedelta(days=1)),
        ])
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Automated Actions Documentation*
