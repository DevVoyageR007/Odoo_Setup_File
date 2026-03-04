# E-COMMERCE MODULE - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-010 | Phase 0: Critical Pre-Development Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MOD-010 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | Critical |
| Review Cycle | 3-Phase Review (Technical, Functional, Security) |
| Estimated Implementation Effort | 360 Person-Hours |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Data Models](#3-data-models)
4. [Views and User Interface](#4-views-and-user-interface)
5. [Business Logic & Algorithms](#5-business-logic--algorithms)
6. [Reports](#6-reports)
7. [Integration Points](#7-integration-points)
8. [Security and Access Control](#8-security-and-access-control)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

**Current State Challenges:**

| Challenge | Impact | Quantified Loss |
|-----------|--------|-----------------|
| Manual order entry from e-commerce | 4-6 hours delay per order batch | Lost sales, customer complaints |
| No real-time inventory sync | Overselling, stockouts | 15% order cancellations |
| Multiple platform logins required | Operational inefficiency | 2 hours/day staff time |
| Manual order status updates | Customer service issues | 25% customer inquiries |
| No centralized product catalog | Inconsistent pricing, descriptions | Brand confusion |
| Manual reconciliation | Accounting errors | 5% revenue discrepancy |

**Target State Benefits:**

| Benefit | Target Metric | Business Value |
|---------|--------------|----------------|
| Automated order import | Real-time/15-minute sync | Eliminate manual entry |
| Real-time inventory sync | 99% stock accuracy | Zero overselling |
| Centralized management | Single dashboard | 80% efficiency gain |
| Automated status updates | Instant updates | Reduce inquiries 70% |
| Master product catalog | 100% consistency | Brand integrity |
| Auto-reconciliation | 99.9% accuracy | Eliminate discrepancies |

**E-Commerce Revenue Breakdown:**

| Platform | Current Revenue % | Target Revenue % | Products |
|----------|------------------|------------------|----------|
| Rokomari.com | 3% | 5% | Books, Baby Care, Household |
| Othoba.com | 2% | 4% | All product categories |
| Foodpanda | 2% | 4% | Fast-moving items |
| Chaldal.com | 2% | 3% | Household, Baby Care |
| Company Website | 1% | 4% | All products (D2C) |
| **Total E-commerce** | **10%** | **20%** | |

### 1.2 Module Objectives

| Objective ID | Description | Target Metric | Priority |
|--------------|-------------|---------------|----------|
| OBJ-ECM-001 | Centralized e-commerce channel management | Single dashboard | Critical |
| OBJ-ECM-002 | Automated order import from all platforms | 99% import success | Critical |
| OBJ-ECM-003 | Real-time inventory synchronization | < 5 min sync delay | Critical |
| OBJ-ECM-004 | Product catalog synchronization | 100% product coverage | High |
| OBJ-ECM-005 | Order status push to platforms | Real-time updates | High |
| OBJ-ECM-006 | Multi-platform pricing management | Platform-specific pricing | Medium |
| OBJ-ECM-007 | E-commerce analytics dashboard | Daily KPIs | Medium |
| OBJ-ECM-008 | Return/Refund management | Integrated flow | Medium |

### 1.3 Success Criteria

**Functional Success Criteria:**

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Order import accuracy | Orders successfully imported | 99% |
| Order processing time | Time from import to confirmation | < 5 minutes |
| Inventory sync accuracy | Stock match between Odoo and platforms | 99% |
| Product sync coverage | Products available on platforms | 100% |
| Status update delivery | Updates reaching platforms | 99% |

**Performance Success Criteria:**

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Order import latency | Time to import single order | < 3 seconds |
| Batch import capacity | Orders per batch | 100 orders/batch |
| Inventory sync frequency | Update interval | Every 5 minutes |
| Dashboard load time | Initial load | < 3 seconds |
| API response time | External API calls | < 2 seconds |

**Business Success Criteria:**

| Criteria | Baseline | Target | Timeline |
|----------|----------|--------|----------|
| E-commerce revenue share | 10% | 20% | 12 months |
| Order cancellation rate | 15% | 3% | 6 months |
| Customer inquiries | 100/day | 30/day | 6 months |
| Manual processing time | 8 hours/day | 1 hour/day | 3 months |

### 1.4 Dependencies

**Internal Dependencies:**

| Module | Dependency Type | Integration Points |
|--------|-----------------|-------------------|
| Sales (MOD-006) | Critical | Order creation, pricing |
| Inventory (MOD-008) | Critical | Stock levels, reservations |
| Accounting | High | Revenue recognition, reconciliation |
| Products | Critical | Product master data |
| Contacts | High | Customer management |

**External Dependencies:**

| System | Dependency Type | Purpose |
|--------|-----------------|---------|
| Rokomari API | Critical | Order/product sync |
| Othoba API | Critical | Order/product sync |
| Foodpanda API | Critical | Order/product sync |
| Chaldal API | High | Order/product sync |
| Company Website | Medium | D2C orders |

**Technical Dependencies:**

| Component | Version | Purpose |
|-----------|---------|---------|
| Odoo Sale Module | 19.0 CE | Sales order management |
| Odoo Stock Module | 19.0 CE | Inventory management |
| REST API Framework | - | External integrations |
| Celery/Redis | Latest | Async job processing |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 E-Commerce Channel Configuration

#### 2.1.1 Channel Setup

| Field | Description | Required |
|-------|-------------|----------|
| Channel Name | Display name | Yes |
| Channel Code | Unique identifier | Yes |
| Platform Type | Rokomari/Othoba/Foodpanda/etc. | Yes |
| API Base URL | Platform API endpoint | Yes |
| Authentication Type | OAuth/API Key/Basic | Yes |
| API Credentials | Encrypted credentials | Yes |
| Sync Enabled | Active flag | Yes |
| Sync Frequency | Minutes between syncs | Yes |

#### 2.1.2 Supported Platforms

| Platform | API Type | Auth Method | Features |
|----------|----------|-------------|----------|
| Rokomari.com | REST | API Key | Orders, Products, Inventory |
| Othoba.com | REST | API Key | Orders, Products, Inventory |
| Foodpanda | REST | OAuth 2.0 | Orders, Menu, Availability |
| Chaldal.com | REST | API Key | Orders, Products |
| Company Website | Odoo Native | Session | Full integration |

#### 2.1.3 Channel Configuration Workflow

```
┌─────────────────────┐
│ Create Channel      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Configure API       │ (URL, credentials, auth)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Test Connection     │
└──────────┬──────────┘
           │
    ┌──────┴──────┐
    │             │
    ▼             ▼
┌───────┐    ┌───────────┐
│ Pass  │    │  Fail     │
└───┬───┘    └─────┬─────┘
    │              │
    ▼              ▼
┌───────────┐  ┌───────────┐
│ Map       │  │ Fix and   │
│ Products  │  │ Retry     │
└───────────┘  └───────────┘
```

### 2.2 Product Catalog Management

#### 2.2.1 Product Mapping

| ERP Field | Platform Field | Sync Direction |
|-----------|---------------|----------------|
| Internal Reference (SKU) | Platform SKU | Bidirectional |
| Product Name | Title | ERP → Platform |
| Description | Long Description | ERP → Platform |
| List Price | Selling Price | ERP → Platform |
| Quantity Available | Stock | ERP → Platform |
| Weight | Weight | ERP → Platform |
| Category | Category | ERP → Platform |
| Images | Product Images | ERP → Platform |
| Barcode | Barcode/EAN | Bidirectional |

#### 2.2.2 Platform-Specific Pricing

```
Product: SmartCare Wet Wipes 160 pcs
├── Base Price: BDT 250
├── Rokomari Price: BDT 260 (+4% commission)
├── Othoba Price: BDT 255 (+2% commission)
├── Foodpanda Price: BDT 270 (+8% commission)
└── Website Price: BDT 250 (direct)
```

#### 2.2.3 Product Sync Rules

| Rule | Description | Priority |
|------|-------------|----------|
| Stock Threshold | Don't publish if stock < 10 | High |
| Price Minimum | Don't publish if margin < 10% | High |
| Image Required | Must have at least 1 image | Medium |
| Description Length | Min 50 characters | Low |
| Category Mapping | Must have valid category | High |

### 2.3 Order Import Workflow

#### 2.3.1 Order Import Process

```
┌─────────────────────┐
│ Poll/Webhook        │ (Scheduled or event-driven)
│ Platform API        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Parse Order Data    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Validate Order      │
│ - Customer exists?  │
│ - Products exist?   │
│ - Stock available?  │
└──────────┬──────────┘
           │
    ┌──────┴──────┐
    │             │
    ▼             ▼
┌───────┐    ┌───────────┐
│ Valid │    │ Invalid   │
└───┬───┘    └─────┬─────┘
    │              │
    ▼              ▼
┌───────────┐  ┌───────────────┐
│ Create    │  │ Log Error     │
│ Sale Order│  │ Alert Admin   │
└─────┬─────┘  └───────────────┘
      │
      ▼
┌───────────┐
│ Confirm   │
│ Order     │
└─────┬─────┘
      │
      ▼
┌───────────────┐
│ Update Status │
│ on Platform   │
└───────────────┘
```

#### 2.3.2 Order Data Mapping

| Platform Field | Odoo Field | Transformation |
|---------------|------------|----------------|
| order_id | client_order_ref | Direct |
| customer_name | partner_id.name | Create if not exists |
| customer_phone | partner_id.phone | Validate format |
| customer_address | partner_id.street | Parse address |
| order_items[] | order_line[] | Map products by SKU |
| item.quantity | order_line.product_uom_qty | Direct |
| item.price | order_line.price_unit | Apply platform markup |
| payment_method | payment_term_id | Map to terms |
| shipping_method | carrier_id | Map to carrier |
| order_date | date_order | Convert timezone |
| delivery_date | commitment_date | Direct |

#### 2.3.3 Duplicate Detection

```python
DUPLICATE_CHECK_FIELDS = [
    'platform_order_id',      # Primary check
    'partner_id + date_order', # Secondary check
    'order_total + items_hash' # Tertiary check
]
```

### 2.4 Order Fulfillment Synchronization

#### 2.4.1 Status Mapping

| Odoo Status | Platform Status | Trigger |
|-------------|-----------------|---------|
| Quotation | Pending | Order created |
| Sale Order | Confirmed | Order confirmed |
| Delivery Created | Processing | Picking created |
| Shipped | Shipped | Delivery validated |
| Delivered | Delivered | Proof of delivery |
| Cancelled | Cancelled | Order cancelled |

#### 2.4.2 Status Update Flow

```
Odoo Status Change
        │
        ▼
┌─────────────────────┐
│ Status Update Event │
└──────────┬──────────┘
        │
        ▼
┌─────────────────────┐
│ Queue Status Update │
│ (Async Processing)  │
└──────────┬──────────┘
        │
        ▼
┌─────────────────────┐
│ Call Platform API   │
│ Update Status       │
└──────────┬──────────┘
        │
   ┌────┴────┐
   │         │
   ▼         ▼
┌──────┐  ┌──────────┐
│ OK   │  │ Failed   │
└──┬───┘  └────┬─────┘
   │           │
   ▼           ▼
┌──────────┐ ┌────────────┐
│ Log      │ │ Retry (3x) │
│ Success  │ │ Alert      │
└──────────┘ └────────────┘
```

### 2.5 Inventory Synchronization

#### 2.5.1 Stock Sync Logic

```python
def calculate_available_stock(product, channel):
    """
    Calculate stock available for e-commerce channel

    Available = On Hand - Reserved - Safety Stock - Buffer
    """
    on_hand = product.qty_available
    reserved = product.outgoing_qty
    safety_stock = product.safety_stock or 0
    channel_buffer = channel.stock_buffer_percentage / 100

    available = on_hand - reserved - safety_stock
    available_with_buffer = available * (1 - channel_buffer)

    return max(0, int(available_with_buffer))
```

#### 2.5.2 Sync Frequency Configuration

| Channel Type | Default Frequency | Maximum Frequency |
|--------------|-------------------|-------------------|
| Foodpanda | 5 minutes | Real-time |
| Rokomari | 15 minutes | 5 minutes |
| Othoba | 15 minutes | 5 minutes |
| Chaldal | 15 minutes | 5 minutes |
| Website | Real-time | Real-time |

#### 2.5.3 Stock Update Events

| Event | Action | Priority |
|-------|--------|----------|
| Sale Confirmed | Decrease available | High |
| Delivery Validated | Decrease on-hand | High |
| Return Received | Increase available | High |
| Purchase Received | Increase on-hand | Medium |
| Inventory Adjustment | Recalculate | Medium |

### 2.6 Return and Refund Management

#### 2.6.1 Return Workflow

```
Customer Requests Return (Platform)
              │
              ▼
┌─────────────────────────┐
│ Import Return Request   │
└───────────┬─────────────┘
              │
              ▼
┌─────────────────────────┐
│ Validate Return         │
│ - Within return window? │
│ - Product returnable?   │
└───────────┬─────────────┘
              │
       ┌──────┴──────┐
       │             │
       ▼             ▼
┌──────────┐   ┌──────────┐
│ Approve  │   │ Reject   │
└────┬─────┘   └────┬─────┘
     │              │
     ▼              ▼
┌──────────┐   ┌──────────┐
│ Create   │   │ Notify   │
│ RMA      │   │ Customer │
└────┬─────┘   └──────────┘
     │
     ▼
┌──────────────┐
│ Receive Item │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Process      │
│ Refund       │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Update       │
│ Platform     │
└──────────────┘
```

---

## 3. DATA MODELS

### 3.1 E-Commerce Channel Model

```python
class EcommerceChannel(models.Model):
    _name = 'ecommerce.channel'
    _description = 'E-Commerce Sales Channel'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Identification
    name = fields.Char(
        string='Channel Name',
        required=True,
        tracking=True
    )
    code = fields.Char(
        string='Channel Code',
        required=True,
        copy=False,
        help='Unique identifier for the channel'
    )
    active = fields.Boolean(
        string='Active',
        default=True
    )

    # Platform Configuration
    platform_type = fields.Selection([
        ('rokomari', 'Rokomari.com'),
        ('othoba', 'Othoba.com'),
        ('foodpanda', 'Foodpanda'),
        ('chaldal', 'Chaldal.com'),
        ('website', 'Company Website'),
        ('custom', 'Custom Platform')
    ], string='Platform Type', required=True, tracking=True)

    # API Configuration
    api_base_url = fields.Char(
        string='API Base URL',
        required=True
    )
    api_version = fields.Char(
        string='API Version',
        default='v1'
    )
    auth_type = fields.Selection([
        ('api_key', 'API Key'),
        ('oauth2', 'OAuth 2.0'),
        ('basic', 'Basic Auth')
    ], string='Authentication Type', required=True, default='api_key')

    # Credentials (Encrypted)
    api_key = fields.Char(
        string='API Key',
        groups='ecommerce.group_ecommerce_manager'
    )
    api_secret = fields.Char(
        string='API Secret',
        groups='ecommerce.group_ecommerce_manager'
    )
    oauth_client_id = fields.Char(
        string='OAuth Client ID',
        groups='ecommerce.group_ecommerce_manager'
    )
    oauth_client_secret = fields.Char(
        string='OAuth Client Secret',
        groups='ecommerce.group_ecommerce_manager'
    )
    access_token = fields.Char(
        string='Access Token',
        groups='ecommerce.group_ecommerce_manager'
    )
    token_expiry = fields.Datetime(
        string='Token Expiry'
    )

    # Sync Configuration
    sync_enabled = fields.Boolean(
        string='Sync Enabled',
        default=True
    )
    sync_frequency = fields.Integer(
        string='Sync Frequency (minutes)',
        default=15
    )
    last_sync_date = fields.Datetime(
        string='Last Sync Date',
        readonly=True
    )
    next_sync_date = fields.Datetime(
        string='Next Sync Date',
        compute='_compute_next_sync_date'
    )

    # Stock Configuration
    stock_buffer_percentage = fields.Float(
        string='Stock Buffer %',
        default=10.0,
        help='Percentage of stock to hold back from e-commerce'
    )
    min_stock_to_publish = fields.Integer(
        string='Min Stock to Publish',
        default=5
    )

    # Pricing Configuration
    price_markup_percentage = fields.Float(
        string='Price Markup %',
        default=0.0,
        help='Percentage to add to base price for this channel'
    )
    pricelist_id = fields.Many2one(
        'product.pricelist',
        string='Pricelist',
        help='Specific pricelist for this channel'
    )

    # Order Configuration
    default_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Default Warehouse',
        required=True
    )
    order_prefix = fields.Char(
        string='Order Prefix',
        default='ECM',
        help='Prefix for imported orders'
    )
    auto_confirm_orders = fields.Boolean(
        string='Auto-Confirm Orders',
        default=True
    )

    # Statistics
    order_count = fields.Integer(
        compute='_compute_statistics',
        string='Total Orders'
    )
    today_order_count = fields.Integer(
        compute='_compute_statistics',
        string='Today\'s Orders'
    )
    product_mapping_count = fields.Integer(
        compute='_compute_statistics',
        string='Mapped Products'
    )

    # Relationships
    product_mapping_ids = fields.One2many(
        'ecommerce.product.mapping',
        'channel_id',
        string='Product Mappings'
    )
    order_ids = fields.One2many(
        'ecommerce.order',
        'channel_id',
        string='Orders'
    )
    sync_log_ids = fields.One2many(
        'ecommerce.sync.log',
        'channel_id',
        string='Sync Logs'
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Channel code must be unique!')
    ]

    @api.depends('sync_frequency', 'last_sync_date')
    def _compute_next_sync_date(self):
        for channel in self:
            if channel.last_sync_date and channel.sync_frequency:
                channel.next_sync_date = channel.last_sync_date + timedelta(
                    minutes=channel.sync_frequency
                )
            else:
                channel.next_sync_date = fields.Datetime.now()

    def _compute_statistics(self):
        for channel in self:
            channel.order_count = self.env['ecommerce.order'].search_count([
                ('channel_id', '=', channel.id)
            ])
            channel.today_order_count = self.env['ecommerce.order'].search_count([
                ('channel_id', '=', channel.id),
                ('create_date', '>=', fields.Date.today())
            ])
            channel.product_mapping_count = len(channel.product_mapping_ids)

    def action_test_connection(self):
        """Test API connection to platform"""
        self.ensure_one()
        try:
            connector = self._get_connector()
            result = connector.test_connection()
            if result:
                return {
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': 'Connection Successful',
                        'message': f'Successfully connected to {self.name}',
                        'type': 'success',
                    }
                }
        except Exception as e:
            raise UserError(f'Connection failed: {str(e)}')

    def action_sync_products(self):
        """Manually trigger product sync"""
        self.ensure_one()
        self._sync_products()
        return True

    def action_sync_orders(self):
        """Manually trigger order sync"""
        self.ensure_one()
        self._sync_orders()
        return True

    def action_sync_inventory(self):
        """Manually trigger inventory sync"""
        self.ensure_one()
        self._sync_inventory()
        return True

    def _get_connector(self):
        """Get the appropriate API connector for this channel"""
        connector_map = {
            'rokomari': 'ecommerce.connector.rokomari',
            'othoba': 'ecommerce.connector.othoba',
            'foodpanda': 'ecommerce.connector.foodpanda',
            'chaldal': 'ecommerce.connector.chaldal',
            'website': 'ecommerce.connector.website',
        }
        connector_model = connector_map.get(self.platform_type, 'ecommerce.connector.base')
        return self.env[connector_model].with_context(channel=self)

    def _sync_products(self):
        """Sync products to platform"""
        connector = self._get_connector()
        for mapping in self.product_mapping_ids.filtered('sync_enabled'):
            connector.push_product(mapping)
        self._log_sync('products', 'success')

    def _sync_orders(self):
        """Import orders from platform"""
        connector = self._get_connector()
        orders = connector.fetch_orders(since=self.last_sync_date)
        for order_data in orders:
            self._import_order(order_data)
        self.last_sync_date = fields.Datetime.now()
        self._log_sync('orders', 'success', count=len(orders))

    def _sync_inventory(self):
        """Push inventory levels to platform"""
        connector = self._get_connector()
        for mapping in self.product_mapping_ids.filtered('sync_enabled'):
            stock = self._calculate_available_stock(mapping.product_id)
            connector.update_stock(mapping, stock)
        self._log_sync('inventory', 'success')

    def _calculate_available_stock(self, product):
        """Calculate available stock for this channel"""
        available = product.qty_available - product.outgoing_qty
        buffer = available * (self.stock_buffer_percentage / 100)
        return max(0, int(available - buffer))

    def _import_order(self, order_data):
        """Import single order from platform data"""
        # Check for duplicate
        existing = self.env['ecommerce.order'].search([
            ('channel_id', '=', self.id),
            ('platform_order_id', '=', order_data.get('order_id'))
        ], limit=1)
        if existing:
            return existing

        # Create or find customer
        partner = self._get_or_create_partner(order_data.get('customer', {}))

        # Create ecommerce order record
        ecom_order = self.env['ecommerce.order'].create({
            'channel_id': self.id,
            'platform_order_id': order_data.get('order_id'),
            'partner_id': partner.id,
            'order_date': order_data.get('order_date'),
            'platform_status': order_data.get('status'),
            'raw_data': json.dumps(order_data),
        })

        # Create sale order
        sale_order = self._create_sale_order(order_data, partner, ecom_order)
        ecom_order.sale_order_id = sale_order.id

        # Auto-confirm if configured
        if self.auto_confirm_orders:
            sale_order.action_confirm()

        return ecom_order

    def _get_or_create_partner(self, customer_data):
        """Find existing customer or create new one"""
        phone = customer_data.get('phone', '').replace('-', '').replace(' ', '')

        # Search by phone
        partner = self.env['res.partner'].search([
            '|',
            ('phone', '=', phone),
            ('mobile', '=', phone)
        ], limit=1)

        if not partner:
            partner = self.env['res.partner'].create({
                'name': customer_data.get('name', 'E-Commerce Customer'),
                'phone': phone,
                'mobile': phone,
                'street': customer_data.get('address', ''),
                'city': customer_data.get('city', ''),
                'customer_rank': 1,
                'is_ecommerce_customer': True,
            })

        return partner

    def _create_sale_order(self, order_data, partner, ecom_order):
        """Create sale order from platform order data"""
        order_lines = []

        for item in order_data.get('items', []):
            product = self._find_product_by_sku(item.get('sku'))
            if product:
                order_lines.append((0, 0, {
                    'product_id': product.id,
                    'product_uom_qty': item.get('quantity', 1),
                    'price_unit': item.get('price', product.list_price),
                }))

        return self.env['sale.order'].create({
            'partner_id': partner.id,
            'warehouse_id': self.default_warehouse_id.id,
            'client_order_ref': f"{self.order_prefix}-{order_data.get('order_id')}",
            'ecommerce_channel_id': self.id,
            'ecommerce_order_id': ecom_order.id,
            'order_line': order_lines,
        })

    def _find_product_by_sku(self, sku):
        """Find product by SKU/platform mapping"""
        mapping = self.product_mapping_ids.filtered(
            lambda m: m.platform_sku == sku
        )
        if mapping:
            return mapping[0].product_id

        # Fallback to internal reference
        return self.env['product.product'].search([
            ('default_code', '=', sku)
        ], limit=1)

    def _log_sync(self, sync_type, status, count=0, error=None):
        """Log sync activity"""
        self.env['ecommerce.sync.log'].create({
            'channel_id': self.id,
            'sync_type': sync_type,
            'status': status,
            'record_count': count,
            'error_message': error,
        })


class EcommerceProductMapping(models.Model):
    _name = 'ecommerce.product.mapping'
    _description = 'E-Commerce Product Mapping'
    _rec_name = 'product_id'

    # Channel Reference
    channel_id = fields.Many2one(
        'ecommerce.channel',
        string='Channel',
        required=True,
        ondelete='cascade'
    )

    # Product Reference
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        domain="[('sale_ok', '=', True)]"
    )
    product_tmpl_id = fields.Many2one(
        'product.template',
        related='product_id.product_tmpl_id',
        store=True
    )

    # Platform Mapping
    platform_sku = fields.Char(
        string='Platform SKU',
        required=True
    )
    platform_product_id = fields.Char(
        string='Platform Product ID'
    )
    platform_category = fields.Char(
        string='Platform Category'
    )

    # Pricing
    platform_price = fields.Float(
        string='Platform Price',
        digits='Product Price'
    )
    use_channel_markup = fields.Boolean(
        string='Use Channel Markup',
        default=True
    )
    custom_markup = fields.Float(
        string='Custom Markup %',
        default=0.0
    )

    # Sync Configuration
    sync_enabled = fields.Boolean(
        string='Sync Enabled',
        default=True
    )
    sync_price = fields.Boolean(
        string='Sync Price',
        default=True
    )
    sync_stock = fields.Boolean(
        string='Sync Stock',
        default=True
    )
    sync_details = fields.Boolean(
        string='Sync Details',
        default=True
    )

    # Status
    last_sync_date = fields.Datetime(
        string='Last Sync'
    )
    platform_status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('pending', 'Pending'),
        ('error', 'Error')
    ], string='Platform Status', default='pending')

    _sql_constraints = [
        ('channel_product_unique', 'unique(channel_id, product_id)',
         'Product can only be mapped once per channel!'),
        ('channel_sku_unique', 'unique(channel_id, platform_sku)',
         'Platform SKU must be unique per channel!')
    ]

    @api.onchange('product_id')
    def _onchange_product_id(self):
        if self.product_id:
            self.platform_sku = self.product_id.default_code

    def get_effective_price(self):
        """Calculate effective price for platform"""
        base_price = self.product_id.list_price

        if self.use_channel_markup:
            markup = self.channel_id.price_markup_percentage
        else:
            markup = self.custom_markup

        return base_price * (1 + markup / 100)


class EcommerceOrder(models.Model):
    _name = 'ecommerce.order'
    _description = 'E-Commerce Order'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    # Identification
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New'
    )

    # Channel Reference
    channel_id = fields.Many2one(
        'ecommerce.channel',
        string='Channel',
        required=True,
        index=True
    )
    platform_type = fields.Selection(
        related='channel_id.platform_type',
        store=True
    )

    # Platform Order Info
    platform_order_id = fields.Char(
        string='Platform Order ID',
        required=True,
        index=True
    )
    platform_status = fields.Char(
        string='Platform Status'
    )
    order_date = fields.Datetime(
        string='Order Date'
    )

    # Customer
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        required=True
    )

    # Linked Sale Order
    sale_order_id = fields.Many2one(
        'sale.order',
        string='Sale Order'
    )
    sale_order_state = fields.Selection(
        related='sale_order_id.state',
        string='SO Status'
    )

    # Status
    state = fields.Selection([
        ('imported', 'Imported'),
        ('confirmed', 'Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
        ('returned', 'Returned')
    ], string='Status', default='imported', tracking=True)

    # Sync Status
    sync_status = fields.Selection([
        ('synced', 'Synced'),
        ('pending', 'Pending Sync'),
        ('failed', 'Sync Failed')
    ], string='Sync Status', default='pending')
    last_sync_date = fields.Datetime(
        string='Last Sync'
    )
    sync_error = fields.Text(
        string='Sync Error'
    )

    # Raw Data
    raw_data = fields.Text(
        string='Raw Order Data',
        help='Original order data from platform'
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('ecommerce.order') or 'New'
        return super().create(vals)

    def action_sync_status_to_platform(self):
        """Push current status to platform"""
        self.ensure_one()
        connector = self.channel_id._get_connector()
        try:
            connector.update_order_status(self)
            self.write({
                'sync_status': 'synced',
                'last_sync_date': fields.Datetime.now(),
                'sync_error': False
            })
        except Exception as e:
            self.write({
                'sync_status': 'failed',
                'sync_error': str(e)
            })


class EcommerceSyncLog(models.Model):
    _name = 'ecommerce.sync.log'
    _description = 'E-Commerce Sync Log'
    _order = 'create_date desc'

    channel_id = fields.Many2one(
        'ecommerce.channel',
        string='Channel',
        required=True,
        ondelete='cascade'
    )
    sync_type = fields.Selection([
        ('orders', 'Orders'),
        ('products', 'Products'),
        ('inventory', 'Inventory'),
        ('status', 'Order Status')
    ], string='Sync Type', required=True)
    status = fields.Selection([
        ('success', 'Success'),
        ('partial', 'Partial Success'),
        ('failed', 'Failed')
    ], string='Status', required=True)
    record_count = fields.Integer(
        string='Records Processed'
    )
    error_message = fields.Text(
        string='Error Message'
    )
    duration = fields.Float(
        string='Duration (seconds)'
    )
```

### 3.2 Sale Order Extension

```python
class SaleOrder(models.Model):
    _inherit = 'sale.order'

    # E-Commerce Fields
    ecommerce_channel_id = fields.Many2one(
        'ecommerce.channel',
        string='E-Commerce Channel'
    )
    ecommerce_order_id = fields.Many2one(
        'ecommerce.order',
        string='E-Commerce Order'
    )
    is_ecommerce_order = fields.Boolean(
        string='Is E-Commerce Order',
        compute='_compute_is_ecommerce',
        store=True
    )

    @api.depends('ecommerce_channel_id')
    def _compute_is_ecommerce(self):
        for order in self:
            order.is_ecommerce_order = bool(order.ecommerce_channel_id)

    def write(self, vals):
        res = super().write(vals)
        # Sync status to platform on state change
        if 'state' in vals:
            for order in self.filtered('ecommerce_order_id'):
                order.ecommerce_order_id.action_sync_status_to_platform()
        return res


class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_ecommerce_customer = fields.Boolean(
        string='E-Commerce Customer',
        default=False
    )
    ecommerce_source = fields.Char(
        string='E-Commerce Source'
    )
```

---

## 4. VIEWS AND USER INTERFACE

### 4.1 E-Commerce Channel Views

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Channel Form View -->
    <record id="ecommerce_channel_form_view" model="ir.ui.view">
        <field name="name">ecommerce.channel.form</field>
        <field name="model">ecommerce.channel</field>
        <field name="arch" type="xml">
            <form string="E-Commerce Channel">
                <header>
                    <button name="action_test_connection" type="object"
                            string="Test Connection" class="btn-secondary"/>
                    <button name="action_sync_orders" type="object"
                            string="Sync Orders" class="btn-primary"
                            attrs="{'invisible': [('sync_enabled', '=', False)]}"/>
                    <button name="action_sync_inventory" type="object"
                            string="Sync Inventory" class="btn-secondary"
                            attrs="{'invisible': [('sync_enabled', '=', False)]}"/>
                </header>
                <sheet>
                    <div class="oe_button_box" name="button_box">
                        <button type="object" name="action_view_orders"
                                class="oe_stat_button" icon="fa-shopping-cart">
                            <field name="order_count" string="Orders"
                                   widget="statinfo"/>
                        </button>
                        <button type="object" name="action_view_products"
                                class="oe_stat_button" icon="fa-cubes">
                            <field name="product_mapping_count" string="Products"
                                   widget="statinfo"/>
                        </button>
                    </div>
                    <widget name="web_ribbon" title="Disabled"
                            bg_color="bg-danger"
                            attrs="{'invisible': [('active', '=', True)]}"/>
                    <div class="oe_title">
                        <label for="name"/>
                        <h1>
                            <field name="name" placeholder="Channel Name"/>
                        </h1>
                    </div>
                    <group>
                        <group string="Basic Information">
                            <field name="code"/>
                            <field name="platform_type"/>
                            <field name="active"/>
                            <field name="company_id" groups="base.group_multi_company"/>
                        </group>
                        <group string="API Configuration">
                            <field name="api_base_url"/>
                            <field name="api_version"/>
                            <field name="auth_type"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Credentials" name="credentials"
                              groups="ecommerce.group_ecommerce_manager">
                            <group>
                                <group attrs="{'invisible': [('auth_type', '!=', 'api_key')]}">
                                    <field name="api_key" password="True"/>
                                    <field name="api_secret" password="True"/>
                                </group>
                                <group attrs="{'invisible': [('auth_type', '!=', 'oauth2')]}">
                                    <field name="oauth_client_id"/>
                                    <field name="oauth_client_secret" password="True"/>
                                    <field name="access_token" readonly="1"/>
                                    <field name="token_expiry" readonly="1"/>
                                </group>
                            </group>
                        </page>
                        <page string="Sync Settings" name="sync">
                            <group>
                                <group string="General">
                                    <field name="sync_enabled"/>
                                    <field name="sync_frequency"/>
                                    <field name="last_sync_date" readonly="1"/>
                                    <field name="next_sync_date" readonly="1"/>
                                </group>
                                <group string="Stock">
                                    <field name="stock_buffer_percentage"/>
                                    <field name="min_stock_to_publish"/>
                                </group>
                            </group>
                        </page>
                        <page string="Order Settings" name="orders">
                            <group>
                                <group>
                                    <field name="default_warehouse_id"/>
                                    <field name="order_prefix"/>
                                    <field name="auto_confirm_orders"/>
                                </group>
                                <group string="Pricing">
                                    <field name="price_markup_percentage"/>
                                    <field name="pricelist_id"/>
                                </group>
                            </group>
                        </page>
                        <page string="Product Mappings" name="products">
                            <field name="product_mapping_ids">
                                <tree editable="bottom">
                                    <field name="product_id"/>
                                    <field name="platform_sku"/>
                                    <field name="platform_category"/>
                                    <field name="platform_price"/>
                                    <field name="sync_enabled"/>
                                    <field name="sync_price"/>
                                    <field name="sync_stock"/>
                                    <field name="platform_status"/>
                                    <field name="last_sync_date"/>
                                </tree>
                            </field>
                        </page>
                        <page string="Sync Logs" name="logs">
                            <field name="sync_log_ids" readonly="1">
                                <tree>
                                    <field name="create_date"/>
                                    <field name="sync_type"/>
                                    <field name="status"/>
                                    <field name="record_count"/>
                                    <field name="duration"/>
                                    <field name="error_message"/>
                                </tree>
                            </field>
                        </page>
                    </notebook>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- Channel Kanban View -->
    <record id="ecommerce_channel_kanban_view" model="ir.ui.view">
        <field name="name">ecommerce.channel.kanban</field>
        <field name="model">ecommerce.channel</field>
        <field name="arch" type="xml">
            <kanban class="o_kanban_mobile">
                <field name="name"/>
                <field name="platform_type"/>
                <field name="sync_enabled"/>
                <field name="order_count"/>
                <field name="today_order_count"/>
                <field name="last_sync_date"/>
                <templates>
                    <t t-name="kanban-box">
                        <div class="oe_kanban_global_click">
                            <div class="o_kanban_record_top">
                                <div class="o_kanban_record_headings">
                                    <strong class="o_kanban_record_title">
                                        <field name="name"/>
                                    </strong>
                                    <span class="o_kanban_record_subtitle">
                                        <field name="platform_type"/>
                                    </span>
                                </div>
                                <span t-if="record.sync_enabled.raw_value"
                                      class="badge badge-success">Active</span>
                                <span t-else=""
                                      class="badge badge-secondary">Disabled</span>
                            </div>
                            <div class="o_kanban_record_body">
                                <div class="row">
                                    <div class="col-6">
                                        <strong>Today: </strong>
                                        <field name="today_order_count"/>
                                    </div>
                                    <div class="col-6">
                                        <strong>Total: </strong>
                                        <field name="order_count"/>
                                    </div>
                                </div>
                            </div>
                            <div class="o_kanban_record_bottom">
                                <div class="oe_kanban_bottom_left">
                                    <span>Last sync: </span>
                                    <field name="last_sync_date" widget="datetime"/>
                                </div>
                            </div>
                        </div>
                    </t>
                </templates>
            </kanban>
        </field>
    </record>
</odoo>
```

### 4.2 E-Commerce Dashboard

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- E-Commerce Dashboard Action -->
    <record id="action_ecommerce_dashboard" model="ir.actions.client">
        <field name="name">E-Commerce Dashboard</field>
        <field name="tag">ecommerce_dashboard</field>
    </record>

    <!-- Dashboard Menu -->
    <menuitem id="menu_ecommerce_dashboard"
              name="Dashboard"
              action="action_ecommerce_dashboard"
              parent="menu_ecommerce_root"
              sequence="1"/>
</odoo>
```

---

## 5. BUSINESS LOGIC & ALGORITHMS

### 5.1 Order Import Algorithm

```python
class OrderImportService:
    """
    Service for importing orders from e-commerce platforms
    """

    def import_orders(self, channel, since_date=None):
        """
        Import orders from a channel

        Args:
            channel: ecommerce.channel record
            since_date: Only fetch orders after this date

        Returns:
            List of imported ecommerce.order records
        """
        imported_orders = []
        errors = []

        try:
            # Get connector for platform
            connector = channel._get_connector()

            # Fetch orders from platform
            platform_orders = connector.fetch_orders(since=since_date)

            for order_data in platform_orders:
                try:
                    # Check for duplicate
                    if self._is_duplicate(channel, order_data):
                        continue

                    # Validate order data
                    validation_result = self._validate_order(channel, order_data)
                    if not validation_result['valid']:
                        errors.append({
                            'order_id': order_data.get('order_id'),
                            'error': validation_result['error']
                        })
                        continue

                    # Import the order
                    ecom_order = self._create_order(channel, order_data)
                    imported_orders.append(ecom_order)

                except Exception as e:
                    errors.append({
                        'order_id': order_data.get('order_id'),
                        'error': str(e)
                    })

            # Log import result
            self._log_import(channel, len(imported_orders), errors)

        except Exception as e:
            self._log_import(channel, 0, [{'error': str(e)}])
            raise

        return imported_orders

    def _is_duplicate(self, channel, order_data):
        """Check if order already exists"""
        return bool(self.env['ecommerce.order'].search([
            ('channel_id', '=', channel.id),
            ('platform_order_id', '=', order_data.get('order_id'))
        ], limit=1))

    def _validate_order(self, channel, order_data):
        """Validate order data before import"""
        # Check required fields
        required_fields = ['order_id', 'customer', 'items']
        for field in required_fields:
            if not order_data.get(field):
                return {'valid': False, 'error': f'Missing required field: {field}'}

        # Validate items
        for item in order_data.get('items', []):
            product = channel._find_product_by_sku(item.get('sku'))
            if not product:
                return {'valid': False, 'error': f"Product not found: {item.get('sku')}"}

            # Check stock
            if product.qty_available < item.get('quantity', 1):
                return {'valid': False, 'error': f"Insufficient stock for: {item.get('sku')}"}

        return {'valid': True, 'error': None}

    def _create_order(self, channel, order_data):
        """Create order in system"""
        return channel._import_order(order_data)

    def _log_import(self, channel, success_count, errors):
        """Log import results"""
        status = 'success' if not errors else ('partial' if success_count else 'failed')
        self.env['ecommerce.sync.log'].create({
            'channel_id': channel.id,
            'sync_type': 'orders',
            'status': status,
            'record_count': success_count,
            'error_message': json.dumps(errors) if errors else None
        })
```

### 5.2 Inventory Sync Algorithm

```python
class InventorySyncService:
    """
    Service for synchronizing inventory levels with e-commerce platforms
    """

    def sync_inventory(self, channel):
        """
        Push inventory levels to platform

        Args:
            channel: ecommerce.channel record
        """
        connector = channel._get_connector()
        updates = []
        errors = []

        for mapping in channel.product_mapping_ids.filtered('sync_enabled').filtered('sync_stock'):
            try:
                # Calculate available stock
                available_stock = self._calculate_available_stock(
                    mapping.product_id,
                    channel
                )

                # Push to platform
                result = connector.update_stock(mapping.platform_sku, available_stock)

                if result.get('success'):
                    updates.append({
                        'sku': mapping.platform_sku,
                        'stock': available_stock
                    })
                    mapping.last_sync_date = fields.Datetime.now()
                else:
                    errors.append({
                        'sku': mapping.platform_sku,
                        'error': result.get('error')
                    })

            except Exception as e:
                errors.append({
                    'sku': mapping.platform_sku,
                    'error': str(e)
                })

        # Log sync result
        self._log_sync(channel, len(updates), errors)

        return {'updates': updates, 'errors': errors}

    def _calculate_available_stock(self, product, channel):
        """
        Calculate stock available for e-commerce

        Formula: Available = On Hand - Reserved - Safety Stock - Buffer
        """
        # Get on-hand quantity from warehouse
        warehouse = channel.default_warehouse_id
        location = warehouse.lot_stock_id

        on_hand = product.with_context(location=location.id).qty_available
        reserved = product.with_context(location=location.id).outgoing_qty

        # Safety stock (product level)
        safety_stock = product.safety_stock if hasattr(product, 'safety_stock') else 0

        # Channel buffer
        buffer_percentage = channel.stock_buffer_percentage / 100

        # Calculate available
        available = on_hand - reserved - safety_stock
        available_with_buffer = available * (1 - buffer_percentage)

        # Don't publish if below minimum
        if available_with_buffer < channel.min_stock_to_publish:
            return 0

        return max(0, int(available_with_buffer))

    def _log_sync(self, channel, success_count, errors):
        """Log sync results"""
        status = 'success' if not errors else ('partial' if success_count else 'failed')
        self.env['ecommerce.sync.log'].create({
            'channel_id': channel.id,
            'sync_type': 'inventory',
            'status': status,
            'record_count': success_count,
            'error_message': json.dumps(errors) if errors else None
        })
```

---

## 6. REPORTS

### 6.1 E-Commerce Sales Report

| Report Name | E-Commerce Sales Analysis |
|-------------|---------------------------|
| Report ID | report_ecommerce_sales |
| Format | PDF, Excel |
| Frequency | Daily, Weekly, Monthly |

**Report Sections:**
1. Revenue by Channel
2. Orders by Channel
3. Top Products by Platform
4. Order Status Distribution
5. Returns and Refunds Analysis

### 6.2 Channel Performance Report

| Metric | Description |
|--------|-------------|
| Order Count | Total orders per channel |
| Revenue | Total revenue per channel |
| Average Order Value | Revenue / Orders |
| Fulfillment Rate | Delivered / Total Orders |
| Return Rate | Returns / Total Orders |
| Sync Success Rate | Successful syncs / Total syncs |

---

## 7. INTEGRATION POINTS

### 7.1 Internal Module Integration

| Integration | Direction | Trigger | Data |
|-------------|-----------|---------|------|
| Sales | ECM → SALES | Order import | Sale order creation |
| Inventory | ECM ↔ INV | Stock change | Stock levels |
| Accounting | ECM → ACC | Order confirm | Revenue entries |
| Products | ECM → PROD | Catalog sync | Product data |
| Contacts | ECM → CONT | New customer | Partner creation |

### 7.2 External Platform Integration

See **INT-001: E-Commerce Platform Integration Specification** for detailed API specifications.

---

## 8. SECURITY AND ACCESS CONTROL

### 8.1 Security Groups

| Group | Description | Access |
|-------|-------------|--------|
| ecommerce.group_ecommerce_user | E-Commerce User | View channels, orders |
| ecommerce.group_ecommerce_manager | E-Commerce Manager | Full access, credentials |

### 8.2 Access Control Matrix

| Object | User | Manager |
|--------|------|---------|
| ecommerce.channel | Read | Full |
| ecommerce.product.mapping | Read/Write | Full |
| ecommerce.order | Read | Full |
| ecommerce.sync.log | Read | Read |

---

## 9. TESTING REQUIREMENTS

### 9.1 Unit Tests

| Test ID | Test Case | Expected Result |
|---------|-----------|-----------------|
| UT-ECM-001 | Channel creation | Channel created |
| UT-ECM-002 | Product mapping | Mapping created |
| UT-ECM-003 | Stock calculation | Correct available qty |
| UT-ECM-004 | Order import | Order created |
| UT-ECM-005 | Duplicate detection | Duplicate blocked |

### 9.2 Integration Tests

| Test ID | Test Case | Systems |
|---------|-----------|---------|
| IT-ECM-001 | Order to Sale Order | ECM → SALES |
| IT-ECM-002 | Stock sync | ECM ↔ INV |
| IT-ECM-003 | Status update | SALES → ECM |

---

## 10. PERFORMANCE CONSIDERATIONS

### 10.1 Optimization Strategies

| Area | Strategy |
|------|----------|
| Order Import | Batch processing, async queues |
| Stock Sync | Incremental updates, caching |
| API Calls | Connection pooling, retry logic |
| Database | Indexes on channel_id, platform_order_id |

### 10.2 Performance Targets

| Operation | Target |
|-----------|--------|
| Single order import | < 3 seconds |
| Batch import (100) | < 60 seconds |
| Stock sync (all) | < 5 minutes |
| Dashboard load | < 3 seconds |

---

## 11. IMPLEMENTATION GUIDELINES

### 11.1 Implementation Phases

| Phase | Activities | Duration |
|-------|------------|----------|
| Phase 1 | Channel setup, product mapping | 2 weeks |
| Phase 2 | Order import automation | 3 weeks |
| Phase 3 | Inventory sync | 2 weeks |
| Phase 4 | Status updates, returns | 2 weeks |
| Phase 5 | Dashboard, reports | 1 week |

### 11.2 Configuration Checklist

- [ ] Create channel for each platform
- [ ] Configure API credentials
- [ ] Map products to platforms
- [ ] Set up stock buffers
- [ ] Configure order prefixes
- [ ] Test all connections
- [ ] Enable sync schedules

---

## 12. APPENDICES

### 12.1 Platform API References

| Platform | Documentation URL |
|----------|-------------------|
| Rokomari | Contact Rokomari for API docs |
| Othoba | Contact Othoba for API docs |
| Foodpanda | https://developer.foodpanda.com/ |
| Chaldal | Contact Chaldal for vendor API |

### 12.2 Glossary

| Term | Definition |
|------|------------|
| Channel | E-commerce sales platform |
| SKU | Stock Keeping Unit |
| Mapping | Product link between ERP and platform |
| Sync | Data synchronization process |

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation Project*
*Version 1.0 | February 2026*
