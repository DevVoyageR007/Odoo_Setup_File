# Workflow Engine Documentation

**Document ID:** SD-BE-007  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Workflow Concepts](#2-workflow-concepts)
3. [State-Based Workflows](#3-state-based-workflows)
4. [Automated Transitions](#4-automated-transitions)
5. [Order Processing Workflow](#5-order-processing-workflow)
6. [Payment Workflows](#6-payment-workflows)
7. [Delivery Workflows](#7-delivery-workflows)
8. [Return/Refund Workflows](#8-returnrefund-workflows)
9. [Custom Workflow Implementation](#9-custom-workflow-implementation)
10. [Workflow Monitoring](#10-workflow-monitoring)

---

## 1. Introduction

This document describes the workflow engine implementation for the Smart Distribution E-Commerce platform. It covers order processing, payment handling, delivery management, and return/refund workflows.

### 1.1 Workflow Types

| Workflow | Description | Trigger |
|----------|-------------|---------|
| Order Processing | Order lifecycle management | Order creation |
| Payment | Payment status handling | Payment initiation |
| Delivery | Shipment and delivery | Order confirmation |
| Return/Refund | Return and refund processing | Return request |
| Inventory Sync | Stock synchronization | Stock changes |

---

## 2. Workflow Concepts

### 2.1 State Machine Pattern

```python
class OrderWorkflow:
    """
    Order State Machine
    
    States:
        DRAFT -> CONFIRMED -> PROCESSING -> SHIPPED -> DELIVERED
                      |
                      v
                   CANCELLED
    """
    
    STATES = {
        'draft': {'confirm', 'cancel'},
        'confirmed': {'process', 'cancel'},
        'processing': {'ship', 'cancel'},
        'shipped': {'deliver', 'return'},
        'delivered': {'return'},
        'cancelled': {'reopen'},
        'returned': {'refund'},
    }
    
    def can_transition(self, from_state, to_state):
        """Check if transition is allowed."""
        return to_state in self.STATES.get(from_state, set())
```

### 2.2 Workflow Components

```python
class WorkflowComponent:
    """Base class for workflow components."""
    
    def __init__(self, name):
        self.name = name
        self.transitions = []
    
    def add_transition(self, transition):
        """Add a transition to this state."""
        self.transitions.append(transition)
    
    def execute(self, record):
        """Execute workflow action."""
        raise NotImplementedError()


class Transition:
    """Workflow transition definition."""
    
    def __init__(self, source, target, condition=None, action=None):
        self.source = source
        self.target = target
        self.condition = condition
        self.action = action
    
    def is_valid(self, record):
        """Check if transition condition is met."""
        if self.condition:
            return self.condition(record)
        return True
    
    def execute(self, record):
        """Execute transition action."""
        if self.action:
            self.action(record)
```

---

## 3. State-Based Workflows

### 3.1 Sale Order State Workflow

```python
# models/sale_order.py
from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    # Extended state field
    ecommerce_status = fields.Selection([
        ('pending', 'Pending'),
        ('validated', 'Validated'),
        ('payment_pending', 'Payment Pending'),
        ('payment_received', 'Payment Received'),
        ('processing', 'Processing'),
        ('ready_to_ship', 'Ready to Ship'),
        ('shipped', 'Shipped'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ], 
        string='E-Commerce Status',
        default='pending',
        tracking=True,
        index=True
    )
    
    # State change tracking
    state_history = fields.One2many(
        'sale.order.state.history',
        'order_id',
        string='State History'
    )
    
    def action_validate_order(self):
        """Validate order and move to validated state."""
        self.ensure_one()
        
        # Validate stock availability
        for line in self.order_line:
            if line.product_uom_qty > line.product_id.ecommerce_stock_qty:
                raise UserError(
                    f'Insufficient stock for {line.product_id.name}'
                )
        
        # Validate customer information
        if not self.partner_id.phone:
            raise UserError('Customer phone number is required.')
        
        # Log state change
        self._log_state_change('pending', 'validated')
        
        self.write({'ecommerce_status': 'validated'})
        
        # Trigger next workflow step
        self._auto_transition()
    
    def action_confirm_payment(self):
        """Confirm payment received."""
        self.ensure_one()
        
        if self.ecommerce_status != 'payment_pending':
            raise UserError('Order is not awaiting payment.')
        
        self._log_state_change('payment_pending', 'payment_received')
        self.write({'ecommerce_status': 'payment_received'})
        
        # Auto-confirm order in standard workflow
        if self.state == 'draft':
            self.action_confirm()
        
        self._auto_transition()
    
    def action_mark_ready_to_ship(self):
        """Mark order as ready for shipment."""
        self.ensure_one()
        
        # Check if picking is ready
        pickings = self.picking_ids.filtered(
            lambda p: p.state == 'assigned'
        )
        
        if not pickings:
            raise UserError('No ready pickings found.')
        
        self._log_state_change('processing', 'ready_to_ship')
        self.write({'ecommerce_status': 'ready_to_ship'})
    
    def action_mark_shipped(self, tracking_number, courier_id):
        """Mark order as shipped."""
        self.ensure_one()
        
        self.write({
            'ecommerce_status': 'shipped',
            'tracking_number': tracking_number,
            'courier_id': courier_id,
        })
        
        self._log_state_change('ready_to_ship', 'shipped')
        
        # Send notification
        self._send_shipment_notification()
    
    def action_mark_delivered(self):
        """Mark order as delivered."""
        self.ensure_one()
        
        self._log_state_change('shipped', 'delivered')
        self.write({'ecommerce_status': 'delivered'})
        
        # Update delivery date
        self.delivery_date = fields.Datetime.now()
        
        # Send delivery confirmation
        self._send_delivery_confirmation()
    
    def _log_state_change(self, old_state, new_state):
        """Log state transition."""
        self.env['sale.order.state.history'].create({
            'order_id': self.id,
            'old_state': old_state,
            'new_state': new_state,
            'user_id': self.env.user.id,
            'timestamp': fields.Datetime.now(),
        })
    
    def _auto_transition(self):
        """Evaluate and execute automatic transitions."""
        # Check for auto-transitions based on current state
        if self.ecommerce_status == 'validated':
            # Auto-move to payment pending if COD
            if self.payment_method == 'cod':
                self.write({'ecommerce_status': 'payment_received'})
                self.action_confirm()
                self._auto_transition()
            else:
                self.write({'ecommerce_status': 'payment_pending'})
```

### 3.2 State History Tracking

```python
class SaleOrderStateHistory(models.Model):
    _name = 'sale.order.state.history'
    _description = 'Sale Order State History'
    _order = 'timestamp desc'
    
    order_id = fields.Many2one(
        'sale.order',
        string='Order',
        required=True,
        ondelete='cascade'
    )
    old_state = fields.Char(string='Old State')
    new_state = fields.Char(string='New State')
    user_id = fields.Many2one('res.users', string='Changed By')
    timestamp = fields.Datetime(string='Timestamp')
    notes = fields.Text(string='Notes')
```

---

## 4. Automated Transitions

### 4.1 Auto-Transition Rules

```python
class WorkflowRule(models.Model):
    _name = 'workflow.auto.rule'
    _description = 'Automatic Workflow Rule'
    
    name = fields.Char(string='Name', required=True)
    model_name = fields.Char(string='Model', required=True)
    trigger_state = fields.Char(string='Trigger State')
    condition_domain = fields.Char(string='Condition Domain')
    action = fields.Selection([
        ('change_state', 'Change State'),
        ('send_notification', 'Send Notification'),
        ('execute_method', 'Execute Method'),
        ('webhook', 'Call Webhook'),
    ], required=True)
    action_params = fields.Text(string='Action Parameters')
    active = fields.Boolean(default=True)
    sequence = fields.Integer(default=10)
    
    @api.model
def evaluate_rules(self, model_name, records):
        """Evaluate and execute matching rules."""
        rules = self.search([
            ('model_name', '=', model_name),
            ('active', '=', True),
        ], order='sequence')
        
        for record in records:
            for rule in rules:
                if rule._matches(record):
                    rule._execute(record)
    
    def _matches(self, record):
        """Check if record matches rule conditions."""
        if self.trigger_state:
            if record.ecommerce_status != self.trigger_state:
                return False
        
        if self.condition_domain:
            domain = eval(self.condition_domain)
            return record.filtered_domain(domain)
        
        return True
    
    def _execute(self, record):
        """Execute rule action."""
        params = eval(self.action_params or '{}')
        
        if self.action == 'change_state':
            record.write({'ecommerce_status': params.get('new_state')})
        
        elif self.action == 'send_notification':
            template = self.env.ref(params.get('template'))
            template.send_mail(record.id)
        
        elif self.action == 'execute_method':
            method = getattr(record, params.get('method_name'))
            method(**params.get('kwargs', {}))
        
        elif self.action == 'webhook':
            self._call_webhook(record, params.get('url'))
```

### 4.2 Scheduled Workflow Processing

```xml
<!-- data/cron_workflow.xml -->
<record id="ir_cron_process_workflow_rules" model="ir.cron">
    <field name="name">Process Workflow Rules</field>
    <field name="model_id" ref="model_workflow_auto_rule"/>
    <field name="state">code</field>
    <field name="code">
model.process_pending_transitions()
    </field>
    <field name="interval_number">5</field>
    <field name="interval_type">minutes</field>
    <field name="numbercall">-1</field>
    <field name="doall">False</field>
    <field name="active">True</field>
</record>
```

```python
@api.model
def process_pending_transitions(self):
    """Process all pending workflow transitions."""
    # Find orders that need auto-transition
    pending_orders = self.env['sale.order'].search([
        ('ecommerce_status', 'in', ['pending', 'validated']),
        ('create_date', '<', fields.Datetime.now() - timedelta(minutes=30)),
    ])
    
    for order in pending_orders:
        try:
            order._auto_transition()
        except Exception as e:
            _logger.error(f'Workflow transition failed for {order.name}: {e}')
```

---

## 5. Order Processing Workflow

### 5.1 Complete Order Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      ORDER PROCESSING WORKFLOW                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────┐    ┌────────────┐    ┌────────────────┐    ┌──────────┐  │
│  │  PENDING │───▶│ VALIDATED  │───▶│PAYMENT_PENDING │───▶│ PAYMENT  │  │
│  │          │    │            │    │                │    │RECEIVED  │  │
│  └──────────┘    └────────────┘    └────────────────┘    └────┬─────┘  │
│       │              │                     │                   │        │
│       │              │                     │                   │        │
│       ▼              ▼                     ▼                   ▼        │
│  ┌──────────┐    ┌────────────┐    ┌────────────────┐    ┌──────────┐  │
│  │ CANCELLED│    │ AUTO: COD  │    │ AUTO-REMINDER  │    │PROCESSING│  │
│  │          │    │ SKIP       │    │                │    │          │  │
│  └──────────┘    └────────────┘    └────────────────┘    └────┬─────┘  │
│                                                               │        │
│       ┌───────────────────────────────────────────────────────┘        │
│       │                                                                │
│       ▼                                                                │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐         │
│  │READY_TO_ │───▶│ SHIPPED  │───▶│ OUT_FOR_ │───▶│ DELIVERED│         │
│  │  SHIP    │    │          │    │DELIVERY  │    │          │         │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘         │
│                                                               │        │
│                                                               ▼        │
│                                                          ┌──────────┐  │
│                                                          │ RETURNED │  │
│                                                          └────┬─────┘  │
│                                                               │        │
│                                                               ▼        │
│                                                          ┌──────────┐  │
│                                                          │ REFUNDED │  │
│                                                          └──────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Workflow Implementation

```python
class OrderWorkflowService(models.AbstractModel):
    _name = 'order.workflow.service'
    _description = 'Order Workflow Service'
    
    def process_new_order(self, order):
        """Process newly created order."""
        # Step 1: Validate order
        self._validate_order(order)
        
        # Step 2: Check stock
        self._reserve_stock(order)
        
        # Step 3: Process payment
        if order.payment_method == 'cod':
            self._process_cod_order(order)
        else:
            self._initiate_online_payment(order)
        
        # Step 4: Create delivery order
        self._create_delivery(order)
    
    def _validate_order(self, order):
        """Validate order data."""
        errors = []
        
        if not order.partner_id.phone:
            errors.append('Customer phone is required')
        
        if not order.partner_id.street:
            errors.append('Delivery address is required')
        
        if not order.order_line:
            errors.append('Order must have at least one item')
        
        if errors:
            raise ValidationError('\n'.join(errors))
    
    def _reserve_stock(self, order):
        """Reserve stock for order."""
        for line in order.order_line:
            product = line.product_id
            if product.ecommerce_stock_qty < line.product_uom_qty:
                raise ValidationError(
                    f'Insufficient stock for {product.name}'
                )
        
        # Stock will be reserved when order is confirmed
        order.action_confirm()
    
    def _process_cod_order(self, order):
        """Process Cash on Delivery order."""
        order.write({
            'ecommerce_status': 'payment_received',
            'payment_status': 'cod_pending',
        })
    
    def _initiate_online_payment(self, order):
        """Initiate online payment."""
        order.write({'ecommerce_status': 'payment_pending'})
        
        # Create payment transaction
        transaction = self.env['payment.transaction'].create({
            'amount': order.amount_total,
            'currency_id': order.currency_id.id,
            'partner_id': order.partner_id.id,
            'reference': order.name,
        })
        
        return transaction
```

---

## 6. Payment Workflows

### 6.1 Payment State Machine

```python
class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'
    
    payment_status = fields.Selection([
        ('initiated', 'Initiated'),
        ('pending', 'Pending'),
        ('authorized', 'Authorized'),
        ('done', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
        ('error', 'Error'),
    ], default='initiated', tracking=True)
    
    def action_authorize(self):
        """Authorize payment."""
        self.ensure_one()
        
        if self.payment_status != 'pending':
            raise UserError('Payment is not in pending state.')
        
        self.write({'payment_status': 'authorized'})
        
        # Notify order
        if self.sale_order_ids:
            self.sale_order_ids.action_confirm_payment()
    
    def action_capture(self):
        """Capture authorized payment."""
        self.ensure_one()
        
        if self.payment_status != 'authorized':
            raise UserError('Payment must be authorized first.')
        
        # Call payment gateway to capture
        self._capture_payment()
        
        self.write({'payment_status': 'done'})
    
    def action_refund(self, amount=None):
        """Refund payment."""
        self.ensure_one()
        
        if self.payment_status != 'done':
            raise UserError('Only completed payments can be refunded.')
        
        refund_amount = amount or self.amount
        
        # Call payment gateway to refund
        self._process_refund(refund_amount)
        
        self.write({'payment_status': 'refunded'})
```

### 6.2 bKash Payment Workflow

```python
class BkashPaymentWorkflow:
    """bKash payment workflow implementation."""
    
    STATES = {
        'initiated': {'create_payment'},
        'payment_created': {'execute_payment'},
        'payment_executed': {'query_payment'},
        'success': {'refund'},
        'failed': {'retry', 'cancel'},
        'cancelled': {},
        'refunded': {},
    }
    
    def create_payment(self, transaction):
        """Step 1: Create payment with bKash."""
        # Get token
        token = self._get_token()
        
        # Create payment
        response = requests.post(
            f'{self.base_url}/create',
            headers={'Authorization': token},
            json={
                'amount': transaction.amount,
                'currency': 'BDT',
                'intent': 'sale',
                'merchantInvoiceNumber': transaction.reference,
            }
        )
        
        data = response.json()
        
        if data.get('transactionStatus') == 'Initiated':
            transaction.write({
                'payment_status': 'payment_created',
                'bkash_payment_id': data['paymentID'],
            })
            return data['bkashURL']
        else:
            raise ValidationError('Failed to create payment')
    
    def execute_payment(self, transaction, payer_reference):
        """Step 2: Execute payment after customer authorization."""
        token = self._get_token()
        
        response = requests.post(
            f'{self.base_url}/execute',
            headers={'Authorization': token},
            json={
                'paymentID': transaction.bkash_payment_id,
            }
        )
        
        data = response.json()
        
        if data.get('transactionStatus') == 'Completed':
            transaction.write({
                'payment_status': 'success',
                'bkash_trx_id': data['trxID'],
                'date': fields.Datetime.now(),
            })
            
            # Update order
            transaction.sale_order_ids.action_confirm_payment()
        else:
            transaction.write({'payment_status': 'failed'})
            raise ValidationError('Payment execution failed')
```

---

## 7. Delivery Workflows

### 7.1 Delivery State Management

```python
class StockPicking(models.Model):
    _inherit = 'stock.picking'
    
    delivery_status = fields.Selection([
        ('pending', 'Pending'),
        ('assigned', 'Assigned'),
        ('picked', 'Picked'),
        ('packed', 'Packed'),
        ('ready', 'Ready for Pickup'),
        ('picked_up', 'Picked by Courier'),
        ('in_transit', 'In Transit'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('failed', 'Delivery Failed'),
        ('returned', 'Returned'),
    ], default='pending', tracking=True)
    
    def action_mark_picked(self):
        """Mark items as picked from warehouse."""
        self.ensure_one()
        
        # Validate all moves are available
        if any(move.state != 'assigned' for move in self.move_lines):
            raise UserError('Not all items are available.')
        
        self.write({'delivery_status': 'picked'})
        
        # Process pickings
        for move in self.move_lines:
            move.quantity_done = move.product_uom_qty
        
        self.button_validate()
    
    def action_create_courier_order(self, courier_id):
        """Create order with courier service."""
        self.ensure_one()
        
        courier = self.env['delivery.carrier'].browse(courier_id)
        
        # Create courier order
        result = courier.create_shipment(self)
        
        self.write({
            'delivery_status': 'ready',
            'carrier_tracking_ref': result['tracking_number'],
        })
        
        # Update sale order
        if self.sale_id:
            self.sale_id.action_mark_ready_to_ship()
    
    def action_update_delivery_status(self, status, location=None):
        """Update delivery status from courier webhook."""
        self.ensure_one()
        
        valid_transitions = {
            'ready': ['picked_up'],
            'picked_up': ['in_transit'],
            'in_transit': ['out_for_delivery', 'delivered'],
            'out_for_delivery': ['delivered', 'failed'],
            'failed': ['in_transit', 'returned'],
        }
        
        if status not in valid_transitions.get(self.delivery_status, []):
            _logger.warning(
                f'Invalid delivery status transition: '
                f'{self.delivery_status} -> {status}'
            )
            return
        
        self.write({'delivery_status': status})
        
        # Update parent order
        if self.sale_id:
            if status == 'delivered':
                self.sale_id.action_mark_delivered()
            elif status == 'out_for_delivery':
                self.sale_id.write({'ecommerce_status': 'out_for_delivery'})
        
        # Log tracking event
        self.env['delivery.tracking.event'].create({
            'picking_id': self.id,
            'status': status,
            'location': location,
            'timestamp': fields.Datetime.now(),
        })
```

### 7.2 Courier Integration Workflow

```python
class CourierIntegrationWorkflow:
    """Workflow for courier integration."""
    
    def process_delivery(self, order):
        """Process delivery for confirmed order."""
        # Step 1: Select courier
        courier = self._select_courier(order)
        
        # Step 2: Calculate delivery charge
        charge = courier.rate_shipment(order)
        
        # Step 3: Create delivery order
        picking = order._create_delivery_picking()
        
        # Step 4: Create courier shipment
        tracking = courier.send_shipping(picking)
        
        # Step 5: Update order
        order.write({
            'courier_id': courier.id,
            'tracking_number': tracking['tracking_number'],
        })
        
        # Step 6: Send notification
        order._send_tracking_notification()
    
    def _select_courier(self, order):
        """Select best courier based on delivery zone."""
        zone = self._get_delivery_zone(order.partner_shipping_id)
        
        # Get available couriers for zone
        couriers = self.env['delivery.carrier'].search([
            ('delivery_type', 'in', ['pathao', 'redx']),
            ('zone_ids', 'in', zone.id),
        ])
        
        # Select based on price/service
        return couriers.sorted(lambda c: c.rate_shipment(order)['price'])[0]
```

---

## 8. Return/Refund Workflows

### 8.1 Return Request Workflow

```python
class ReturnRequest(models.Model):
    _name = 'return.request'
    _description = 'Customer Return Request'
    
    name = fields.Char(string='Reference', required=True, default='New')
    sale_order_id = fields.Many2one('sale.order', string='Original Order')
    partner_id = fields.Many2one('res.partner', string='Customer')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('pickup_scheduled', 'Pickup Scheduled'),
        ('picked_up', 'Picked Up'),
        ('received', 'Received'),
        ('inspected', 'Inspected'),
        ('refund_processing', 'Refund Processing'),
        ('refunded', 'Refunded'),
        ('closed', 'Closed'),
    ], default='draft', tracking=True)
    
    return_line_ids = fields.One2many(
        'return.request.line',
        'return_id',
        string='Return Items'
    )
    
    refund_amount = fields.Monetary(string='Refund Amount')
    currency_id = fields.Many2one(related='sale_order_id.currency_id')
    
    def action_submit(self):
        """Submit return request."""
        self.ensure_one()
        
        # Validate
        if not self.return_line_ids:
            raise UserError('Please add items to return.')
        
        # Check return eligibility
        for line in self.return_line_ids:
            if not line._is_eligible():
                raise UserError(
                    f'{line.product_id.name} is not eligible for return'
                )
        
        self.write({'state': 'submitted'})
        
        # Notify manager
        self._notify_manager()
    
    def action_approve(self):
        """Approve return request."""
        self.ensure_one()
        
        # Calculate refund amount
        refund = sum(
            line.refund_amount for line in self.return_line_ids
        )
        
        self.write({
            'state': 'approved',
            'refund_amount': refund,
        })
        
        # Schedule pickup
        self._schedule_pickup()
    
    def action_process_refund(self):
        """Process refund after item receipt."""
        self.ensure_one()
        
        if self.state != 'inspected':
            raise UserError('Items must be inspected first.')
        
        # Create credit note
        invoice = self.sale_order_id.invoice_ids[0]
        credit_note = invoice._create_credit_note(
            self.return_line_ids.mapped('sale_line_id')
        )
        
        # Process payment refund
        if self.sale_order_id.payment_transaction_ids:
            transaction = self.sale_order_id.payment_transaction_ids[0]
            transaction.action_refund(self.refund_amount)
        
        self.write({'state': 'refunded'})
```

---

## 9. Custom Workflow Implementation

### 9.1 Declarative Workflow Definition

```xml
<!-- data/order_workflow.xml -->
<record id="workflow_order_processing" model="workflow.definition">
    <field name="name">E-Commerce Order Processing</field>
    <field name="model_id" ref="model_sale_order"/>
    <field name="state_field">ecommerce_status</field>
</record>

<record id="workflow_transition_pending_validated" model="workflow.transition">
    <field name="workflow_id" ref="workflow_order_processing"/>
    <field name="name">Validate Order</field>
    <field name="source_state">pending</field>
    <field name="target_state">validated</field>
    <field name="condition">object.can_validate()</field>
    <field name="action">object.action_validate_order()</field>
</record>

<record id="workflow_transition_validated_payment" model="workflow.transition">
    <field name="workflow_id" ref="workflow_order_processing"/>
    <field name="name">Auto: COD Skip Payment</field>
    <field name="source_state">validated</field>
    <field name="target_state">payment_received</field>
    <field name="condition">object.payment_method == 'cod'</field>
    <field name="action">object.action_confirm()</field>
    <field name="auto">True</field>
</record>
```

### 9.2 Workflow Engine Service

```python
class WorkflowEngine(models.AbstractModel):
    _name = 'workflow.engine'
    _description = 'Workflow Engine'
    
    def execute_transition(self, record, transition):
        """Execute a workflow transition."""
        # Validate transition
        if not transition._is_valid(record):
            raise ValidationError('Transition condition not met')
        
        # Execute pre-transition actions
        self._execute_actions(transition.pre_actions, record)
        
        # Update state
        record.write({transition.workflow_id.state_field: transition.target_state})
        
        # Execute post-transition actions
        self._execute_actions(transition.post_actions, record)
        
        # Check for auto-transitions
        self._check_auto_transitions(record)
    
    def _execute_actions(self, actions, record):
        """Execute workflow actions."""
        for action in actions:
            if action.action_type == 'method':
                method = getattr(record, action.method_name)
                method(**action.parameters)
            elif action.action_type == 'notification':
                self._send_notification(action.template_id, record)
            elif action.action_type == 'webhook':
                self._call_webhook(action.webhook_url, record)
```

---

## 10. Workflow Monitoring

### 10.1 Workflow Dashboard

```python
class WorkflowDashboard(models.Model):
    _name = 'workflow.dashboard'
    _description = 'Workflow Dashboard'
    
    @api.model
def get_order_statistics(self):
    """Get order processing statistics."""
    SaleOrder = self.env['sale.order']
    
    return {
        'by_status': {
            'pending': SaleOrder.search_count([('ecommerce_status', '=', 'pending')]),
            'validated': SaleOrder.search_count([('ecommerce_status', '=', 'validated')]),
            'payment_pending': SaleOrder.search_count([('ecommerce_status', '=', 'payment_pending')]),
            'processing': SaleOrder.search_count([('ecommerce_status', '=', 'processing')]),
            'shipped': SaleOrder.search_count([('ecommerce_status', '=', 'shipped')]),
            'delivered': SaleOrder.search_count([('ecommerce_status', '=', 'delivered')]),
        },
        'avg_processing_time': self._calculate_avg_processing_time(),
        'bottlenecks': self._identify_bottlenecks(),
    }
    
    def _identify_bottlenecks(self):
        """Identify workflow bottlenecks."""
        bottlenecks = []
        
        # Check for orders stuck in each state
        threshold = fields.Datetime.now() - timedelta(hours=24)
        
        for status in ['pending', 'validated', 'payment_pending', 'processing']:
            count = self.env['sale.order'].search_count([
                ('ecommerce_status', '=', status),
                ('write_date', '<', threshold),
            ])
            
            if count > 10:
                bottlenecks.append({
                    'state': status,
                    'count': count,
                    'severity': 'high' if count > 50 else 'medium',
                })
        
        return bottlenecks
```

### 10.2 Workflow Alerts

```python
class WorkflowAlert(models.Model):
    _name = 'workflow.alert'
    _description = 'Workflow Alert'
    
    @api.model
def check_alerts(self):
    """Check and trigger workflow alerts."""
    # Alert: Orders stuck in payment pending > 1 hour
    stuck_orders = self.env['sale.order'].search([
        ('ecommerce_status', '=', 'payment_pending'),
        ('write_date', '<', fields.Datetime.now() - timedelta(hours=1)),
    ])
    
    for order in stuck_orders:
        self._create_alert(
            'payment_timeout',
            order,
            'Payment pending for more than 1 hour'
        )
    
    # Alert: Delivery not updated > 3 days
    stale_deliveries = self.env['stock.picking'].search([
        ('delivery_status', '=', 'in_transit'),
        ('write_date', '<', fields.Datetime.now() - timedelta(days=3)),
    ])
    
    for picking in stale_deliveries:
        self._create_alert(
            'stale_delivery',
            picking,
            'No delivery update for 3 days'
        )
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Workflow Engine Documentation*
