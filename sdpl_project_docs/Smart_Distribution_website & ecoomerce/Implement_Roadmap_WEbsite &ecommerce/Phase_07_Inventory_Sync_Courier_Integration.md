# Phase 7: Inventory Synchronization & Courier Integration

**Duration:** Week 8 (5 days, 40 hours)
**Target Completion:** End of Week 8

---

## Phase Overview

### Objective

Implement real-time inventory synchronization across all sales channels (website, marketplaces, physical stores), integrate courier service APIs (Pathao, Redx, Sundarban Courier) for automated order fulfillment, build delivery zone management system, create shipping label generation, implement order tracking, and set up automated stock alerts and reorder notifications.

### Key Deliverables

- [ ] Real-time inventory sync engine across all channels
- [ ] Event-driven inventory update system
- [ ] Pathao courier API integration
- [ ] Redx courier API integration
- [ ] Sundarban Courier API integration
- [ ] Automated courier selection based on zones
- [ ] Shipping label generation and printing
- [ ] Order tracking and status updates
- [ ] Delivery zone management system
- [ ] Stock alert and reorder point system
- [ ] Inventory reconciliation reports
- [ ] Multi-warehouse inventory support

### Success Criteria

- Inventory updates reflect across all channels within 5 seconds
- Zero inventory overselling incidents
- Courier bookings automated for 95%+ of orders
- Shipping labels generated automatically
- Order tracking information synced real-time
- Stock alerts trigger at defined reorder points
- Inventory accuracy >99%
- All 3 courier integrations functional
- Zone-based courier selection working
- Daily inventory reconciliation completed

### Total Hours

**40 hours** across 10 milestones over 1 week

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 2 completed (Database schema with inventory models)
- [ ] Phase 6 completed (Marketplace integrations functional)
- [ ] Product catalog with accurate stock levels
- [ ] Warehouse locations configured in Odoo
- [ ] Courier service accounts created
- [ ] API credentials obtained for all courier services
- [ ] Delivery zones defined

### Required Courier Accounts

**Pathao:**
- Merchant account with API access
- Client ID and Client Secret
- Store ID and API key
- Sandbox and production credentials

**Redx:**
- Merchant account
- API token
- Store information configured
- Area mapping completed

**Sundarban Courier:**
- Corporate account
- API credentials
- Pickup location details
- Rate card configured

### Required Knowledge

- Event-driven architecture
- Redis pub/sub for real-time updates
- REST API integration
- Webhook handling
- Stock management concepts
- Multi-warehouse inventory
- Delivery zone mapping
- Label printing (PDF generation)

### Required Tools

- Redis for event streaming
- ReportLab for PDF generation
- Python requests library
- Celery for async tasks
- PostgreSQL triggers

---

## Milestones

### Milestone 7.1: Event-Driven Inventory Sync Architecture

**Objective:** Build event-driven inventory synchronization system using Redis pub/sub to broadcast stock updates across all channels in real-time, ensuring zero overselling and maintaining data consistency.

**Tasks:**

1. Set up Redis pub/sub infrastructure
   ```bash
   # Install Redis if not present
   sudo apt-get update
   sudo apt-get install redis-server -y

   # Configure Redis for pub/sub
   sudo cat >> /etc/redis/redis.conf << 'EOF'
   # Pub/Sub configuration
   notify-keyspace-events "KEA"
   maxclients 10000
   timeout 0
   tcp-keepalive 300
   EOF

   sudo systemctl restart redis-server
   sudo systemctl enable redis-server
   ```

2. Create inventory event publisher model
   ```bash
   cd ~/projects/smart_distribution/custom_modules
   mkdir -p sd_inventory_sync/{models,services}

   cat > sd_inventory_sync/models/stock_quant.py << 'EOF'
# -*- coding: utf-8 -*-
import logging
import json
from odoo import models, api
from ..services.inventory_publisher import InventoryEventPublisher

_logger = logging.getLogger(__name__)


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    @api.model_create_multi
    def create(self, vals_list):
        """Override create to publish inventory events"""
        quants = super().create(vals_list)
        self._publish_inventory_change(quants, 'create')
        return quants

    def write(self, vals):
        """Override write to publish inventory events"""
        result = super().write(vals)

        # Only publish if quantity changed
        if 'quantity' in vals or 'reserved_quantity' in vals:
            self._publish_inventory_change(self, 'update')

        return result

    def _publish_inventory_change(self, quants, event_type):
        """Publish inventory change events to Redis"""
        publisher = InventoryEventPublisher()

        for quant in quants:
            event_data = {
                'event_type': event_type,
                'product_id': quant.product_id.id,
                'product_sku': quant.product_id.default_code,
                'product_name': quant.product_id.name,
                'location_id': quant.location_id.id,
                'location_name': quant.location_id.complete_name,
                'quantity': quant.quantity,
                'reserved_quantity': quant.reserved_quantity,
                'available_quantity': quant.quantity - quant.reserved_quantity,
                'warehouse_id': quant.location_id.warehouse_id.id,
                'warehouse_name': quant.location_id.warehouse_id.name,
                'timestamp': fields.Datetime.now().isoformat(),
            }

            publisher.publish_inventory_event(event_data)
            _logger.info(f"Published inventory event: {event_type} for product {quant.product_id.default_code}")
EOF
   ```

3. Create inventory event publisher service
   ```bash
   cat > sd_inventory_sync/services/inventory_publisher.py << 'EOF'
# -*- coding: utf-8 -*-
import redis
import json
import logging

_logger = logging.getLogger(__name__)


class InventoryEventPublisher:
    """Publish inventory events to Redis pub/sub"""

    CHANNEL_INVENTORY_UPDATES = 'inventory:updates'
    CHANNEL_STOCK_ALERTS = 'inventory:alerts'

    def __init__(self):
        self.redis_client = redis.Redis(
            host='localhost',
            port=6379,
            db=3,
            decode_responses=True
        )

    def publish_inventory_event(self, event_data):
        """Publish inventory update event"""
        try:
            message = json.dumps(event_data)
            self.redis_client.publish(self.CHANNEL_INVENTORY_UPDATES, message)

            # Check for stock alerts
            if event_data.get('available_quantity', 0) < self._get_reorder_point(event_data.get('product_id')):
                self._publish_stock_alert(event_data)

            return True
        except Exception as e:
            _logger.error(f"Failed to publish inventory event: {str(e)}")
            return False

    def _publish_stock_alert(self, event_data):
        """Publish stock alert for low inventory"""
        alert_data = {
            'alert_type': 'low_stock',
            'product_id': event_data.get('product_id'),
            'product_sku': event_data.get('product_sku'),
            'product_name': event_data.get('product_name'),
            'current_quantity': event_data.get('available_quantity'),
            'reorder_point': self._get_reorder_point(event_data.get('product_id')),
            'timestamp': event_data.get('timestamp'),
        }

        self.redis_client.publish(self.CHANNEL_STOCK_ALERTS, json.dumps(alert_data))
        _logger.warning(f"Stock alert: {alert_data['product_name']} below reorder point")

    def _get_reorder_point(self, product_id):
        """Get reorder point for product (simplified)"""
        # In production, fetch from product.template reorder_point field
        return 10
EOF
   ```

4. Create inventory event subscriber
   ```bash
   cat > sd_inventory_sync/services/inventory_subscriber.py << 'EOF'
# -*- coding: utf-8 -*-
import redis
import json
import logging
import threading

_logger = logging.getLogger(__name__)


class InventoryEventSubscriber:
    """Subscribe to inventory events and update external systems"""

    def __init__(self, odoo_env):
        self.env = odoo_env
        self.redis_client = redis.Redis(
            host='localhost',
            port=6379,
            db=3,
            decode_responses=True
        )
        self.pubsub = self.redis_client.pubsub()
        self.running = False

    def start_listening(self):
        """Start listening to inventory events"""
        self.pubsub.subscribe('inventory:updates')
        self.running = True

        _logger.info("Started inventory event subscriber")

        for message in self.pubsub.listen():
            if not self.running:
                break

            if message['type'] == 'message':
                self._handle_inventory_event(message['data'])

    def _handle_inventory_event(self, message_data):
        """Handle inventory update event"""
        try:
            event_data = json.loads(message_data)

            # Update marketplace inventories
            self._sync_to_foodpanda(event_data)
            self._sync_to_rokomari(event_data)
            self._sync_to_othoba(event_data)

            # Update website cache
            self._update_website_cache(event_data)

        except Exception as e:
            _logger.error(f"Error handling inventory event: {str(e)}")

    def _sync_to_foodpanda(self, event_data):
        """Sync inventory to Foodpanda"""
        # Implementation for Foodpanda sync
        pass

    def _sync_to_rokomari(self, event_data):
        """Sync inventory to Rokomari"""
        # Implementation for Rokomari sync
        pass

    def _sync_to_othoba(self, event_data):
        """Sync inventory to Othoba"""
        # Implementation for Othoba sync
        pass

    def _update_website_cache(self, event_data):
        """Update website product cache"""
        cache_key = f"product:stock:{event_data['product_id']}"
        self.redis_client.setex(
            cache_key,
            300,  # 5 minutes TTL
            json.dumps({
                'available_quantity': event_data['available_quantity'],
                'in_stock': event_data['available_quantity'] > 0,
            })
        )

    def stop_listening(self):
        """Stop listening to events"""
        self.running = False
        self.pubsub.unsubscribe()
EOF
   ```

5. Create inventory sync cron job
   ```bash
   cat > sd_inventory_sync/data/cron_jobs.xml << 'EOF'
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- Inventory reconciliation -->
        <record id="cron_inventory_reconciliation" model="ir.cron">
            <field name="name">Inventory: Daily Reconciliation</field>
            <field name="model_id" ref="model_stock_quant"/>
            <field name="state">code</field>
            <field name="code">
model.env['inventory.reconciliation'].run_daily_reconciliation()
            </field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now() + timedelta(days=1)).replace(hour=2, minute=0)"/>
        </record>

    </data>
</odoo>
EOF
   ```

6. Test inventory event publishing
   ```bash
   # Test Redis pub/sub
   python3 << 'EOF'
import redis
import json
import time

# Publisher
redis_client = redis.Redis(host='localhost', port=6379, db=3, decode_responses=True)

# Subscribe in separate terminal first
test_event = {
    'event_type': 'update',
    'product_id': 1,
    'product_sku': 'TEST001',
    'available_quantity': 50,
}

redis_client.publish('inventory:updates', json.dumps(test_event))
print("Published test event")
EOF
   ```

**Technologies Used:**
- Redis pub/sub for event streaming
- Python redis library
- Odoo model inheritance
- Threading for async listeners

**Dependencies:**
- Redis server installed and running
- Odoo database with stock.quant model
- Product catalog configured

**Time Estimate:** 5 hours

**Success Criteria:**
- Redis pub/sub infrastructure operational
- Inventory events published on stock changes
- Event subscribers receive messages in real-time
- No event loss during high-volume updates
- Latency < 1 second from update to broadcast

**Validation Steps:**
```bash
# Monitor Redis pub/sub
redis-cli
SUBSCRIBE inventory:updates

# In another terminal, trigger inventory update
cd ~/projects/smart_distribution/odoo
source venv/bin/activate
./odoo-bin shell -c ../config/odoo.conf << 'EOF'
quant = env['stock.quant'].search([('product_id.default_code', '=', 'PROD001')], limit=1)
quant.write({'quantity': quant.quantity + 1})
env.cr.commit()
EOF

# Verify event received in first terminal
```

**Troubleshooting Tips:**
- If events not publishing, check Redis connection
- If latency high, check Redis memory and network
- If events lost, enable Redis AOF persistence
- If subscribers not receiving, verify channel names match

---

### Milestone 7.2: Multi-Warehouse Inventory Management

**Objective:** Implement multi-warehouse inventory tracking with location-specific stock levels, inter-warehouse transfers, and warehouse-based order allocation.

**Tasks:**

1. Configure warehouse locations and stock routing
2. Create warehouse-specific inventory views
3. Implement automatic warehouse selection for orders
4. Build inter-warehouse transfer workflow
5. Create warehouse capacity tracking
6. Set up warehouse-specific reorder points

**Technologies Used:**
- Odoo stock.location and stock.warehouse models
- Stock routing rules
- Automated order allocation

**Time Estimate:** 4 hours

**Success Criteria:**
- Multiple warehouses configured
- Stock levels tracked per location
- Orders allocated to nearest warehouse
- Transfers between warehouses working
- Capacity limits enforced

---

### Milestone 7.3: Pathao Courier API Integration

**Objective:** Integrate Pathao courier service for automated parcel booking, rate calculation, label generation, and real-time tracking.

**Tasks:**

1. Create Pathao integration module
   ```bash
   mkdir -p sd_courier_pathao/{models,services,controllers}

   cat > sd_courier_pathao/models/pathao_config.py << 'EOF'
# -*- coding: utf-8 -*-
import logging
from odoo import models, fields

_logger = logging.getLogger(__name__)


class PathaoConfig(models.Model):
    _name = 'pathao.config'
    _description = 'Pathao Configuration'

    name = fields.Char(string='Configuration Name', default='Pathao Config')
    active = fields.Boolean(string='Active', default=True)

    # API Credentials
    client_id = fields.Char(string='Client ID', required=True)
    client_secret = fields.Char(string='Client Secret', required=True)
    store_id = fields.Integer(string='Store ID', required=True)

    # Environment
    environment = fields.Selection([
        ('sandbox', 'Sandbox'),
        ('production', 'Production')
    ], string='Environment', default='sandbox')

    api_base_url = fields.Char(string='API Base URL', compute='_compute_api_base_url')

    # Access Token
    access_token = fields.Char(string='Access Token', readonly=True)
    token_expires_at = fields.Datetime(string='Token Expires At', readonly=True)

    # Settings
    auto_book_parcels = fields.Boolean(string='Auto Book Parcels', default=True)
    default_item_type = fields.Selection([
        ('1', 'Document'),
        ('2', 'Parcel'),
    ], string='Default Item Type', default='2')

    @api.depends('environment')
    def _compute_api_base_url(self):
        for record in self:
            if record.environment == 'sandbox':
                record.api_base_url = 'https://hermes-api.p-stageenv.xyz/api/v1'
            else:
                record.api_base_url = 'https://hermes-api.pathao.com/api/v1'

    def get_access_token(self):
        """Get or refresh access token"""
        # Implementation in PathaoAPI service
        pass
EOF
   ```

2. Create Pathao API service
   ```bash
   cat > sd_courier_pathao/services/pathao_api.py << 'EOF'
# -*- coding: utf-8 -*-
import requests
import logging
from datetime import datetime, timedelta

_logger = logging.getLogger(__name__)


class PathaoAPI:
    """Pathao API Client"""

    def __init__(self, config):
        self.config = config
        self.base_url = config.api_base_url
        self.access_token = None

    def authenticate(self):
        """Get OAuth access token"""
        url = f"{self.base_url}/issue-token"

        payload = {
            'client_id': self.config.client_id,
            'client_secret': self.config.client_secret,
            'grant_type': 'client_credentials',
        }

        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()

            data = response.json()
            self.access_token = data['token']

            # Update config
            self.config.write({
                'access_token': self.access_token,
                'token_expires_at': datetime.now() + timedelta(hours=1),
            })

            return self.access_token
        except Exception as e:
            _logger.error(f"Pathao authentication failed: {str(e)}")
            raise

    def create_parcel(self, order_data):
        """Create parcel booking"""
        if not self.access_token:
            self.authenticate()

        url = f"{self.base_url}/orders"

        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }

        payload = {
            'store_id': self.config.store_id,
            'merchant_order_id': order_data['order_ref'],
            'recipient_name': order_data['customer_name'],
            'recipient_phone': order_data['customer_phone'],
            'recipient_address': order_data['delivery_address'],
            'recipient_city': order_data.get('city_id', 1),  # Dhaka
            'recipient_zone': order_data.get('zone_id', 1),
            'recipient_area': order_data.get('area_id'),
            'delivery_type': 48,  # Normal delivery
            'item_type': self.config.default_item_type,
            'item_quantity': order_data.get('item_quantity', 1),
            'item_weight': order_data.get('weight', 0.5),
            'amount_to_collect': order_data.get('cod_amount', 0),
            'item_description': order_data.get('description', 'Product'),
        }

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()

            return response.json()
        except Exception as e:
            _logger.error(f"Pathao parcel creation failed: {str(e)}")
            raise

    def get_cities(self):
        """Get list of cities"""
        url = f"{self.base_url}/cities"
        headers = {'Authorization': f'Bearer {self.access_token}'}

        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        return response.json()['data']['data']

    def get_zones(self, city_id):
        """Get zones for city"""
        url = f"{self.base_url}/cities/{city_id}/zones"
        headers = {'Authorization': f'Bearer {self.access_token}'}

        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        return response.json()['data']['data']

    def get_areas(self, zone_id):
        """Get areas for zone"""
        url = f"{self.base_url}/zones/{zone_id}/areas"
        headers = {'Authorization': f'Bearer {self.access_token}'}

        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        return response.json()['data']['data']
EOF
   ```

3. Create automated parcel booking on order confirmation
4. Implement Pathao zone/area lookup
5. Generate Pathao shipping labels
6. Set up tracking webhook

**Technologies Used:**
- Pathao REST API
- OAuth 2.0 client credentials flow
- ReportLab for label PDF

**Time Estimate:** 5 hours

**Success Criteria:**
- OAuth authentication working
- Parcels booked automatically on order confirm
- City/zone/area data synced
- Shipping labels generated
- Tracking updates received

---

### Milestone 7.4: Redx Courier API Integration

**Objective:** Integrate Redx courier service with automated booking, rate calculation, and tracking.

**Tasks:**

1. Create Redx integration module
2. Implement Redx API client
3. Create parcel booking automation
4. Implement area mapping for Redx
5. Generate Redx shipping labels
6. Set up order tracking sync

**Technologies Used:**
- Redx REST API
- Token-based authentication
- Area code mapping

**Time Estimate:** 4 hours

**Success Criteria:**
- Redx API authentication working
- Parcels booked automatically
- Area codes mapped correctly
- Labels generated in Redx format
- Tracking synced

---

### Milestone 7.5: Sundarban Courier API Integration

**Objective:** Integrate Sundarban Courier service for nationwide delivery coverage.

**Tasks:**

1. Create Sundarban Courier integration module
2. Implement API client with authentication
3. Create booking automation
4. Implement rate calculation
5. Generate consignment labels
6. Set up delivery status tracking

**Technologies Used:**
- Sundarban Courier API
- SOAP/REST endpoints
- Label printing

**Time Estimate:** 4 hours

**Success Criteria:**
- Authentication working
- Bookings automated
- Rates calculated accurately
- Labels printed correctly
- Status updates synced

---

### Milestone 7.6: Intelligent Courier Selection System

**Objective:** Build automated courier selection based on delivery zone, order value, weight, and service availability.

**Tasks:**

1. Create delivery zone mapping
   ```python
   class DeliveryZone(models.Model):
       _name = 'delivery.zone'

       name = fields.Char('Zone Name')
       city_id = fields.Many2one('res.city')
       postal_codes = fields.Text('Postal Codes')
       courier_ids = fields.Many2many('delivery.carrier', 'Available Couriers')
       priority_courier_id = fields.Many2one('delivery.carrier', 'Priority Courier')
   ```

2. Implement zone-based courier matching
3. Create rate comparison engine
4. Build fallback courier selection
5. Implement business rules (COD limits, weight limits)
6. Create courier performance tracking

**Technologies Used:**
- Odoo delivery.carrier model
- Zone mapping algorithms
- Rate comparison logic

**Time Estimate:** 4 hours

**Success Criteria:**
- Zones mapped for all couriers
- Automatic courier selection working
- Rate comparison functional
- Fallback logic prevents booking failures
- Performance metrics tracked

---

### Milestone 7.7: Shipping Label Generation & Printing

**Objective:** Automate shipping label generation with barcode, QR code, and courier-specific formats.

**Tasks:**

1. Install label generation libraries
   ```bash
   pip install reportlab python-barcode qrcode pillow
   ```

2. Create label template generator
3. Implement barcode generation
4. Add QR code for tracking
5. Create batch label printing
6. Support thermal printer formats

**Technologies Used:**
- ReportLab for PDF
- python-barcode
- qrcode library
- CUPS for printing

**Time Estimate:** 4 hours

**Success Criteria:**
- Labels generated in PDF format
- Barcodes scannable
- QR codes contain tracking info
- Batch printing working
- Thermal printer compatible

---

### Milestone 7.8: Order Tracking & Status Sync

**Objective:** Implement real-time order tracking with courier status updates synced back to Odoo and customer notifications.

**Tasks:**

1. Create tracking webhook endpoints
2. Implement status mapping (courier → Odoo)
3. Create customer tracking page
4. Send SMS/email notifications on status change
5. Build tracking timeline view
6. Create delivery exception handling

**Technologies Used:**
- Webhook receivers
- SMS gateway (SSL Wireless)
- Email templates
- Status state machines

**Time Estimate:** 4 hours

**Success Criteria:**
- Tracking updates received from couriers
- Status mapped correctly to Odoo states
- Customer notifications sent
- Tracking page accessible
- Exceptions flagged for review

---

### Milestone 7.9: Stock Alerts & Reorder Automation

**Objective:** Implement automated stock alerts when inventory reaches reorder points and create purchase requisitions.

**Tasks:**

1. Create stock alert rules
2. Implement reorder point tracking
3. Build alert notification system
4. Create automated purchase requisition
5. Implement supplier selection logic
6. Set up email alerts to procurement team

**Technologies Used:**
- Odoo reordering rules
- Purchase requisition module
- Email notifications
- Cron jobs

**Time Estimate:** 3 hours

**Success Criteria:**
- Alerts triggered at reorder points
- Notifications sent to procurement
- Purchase requisitions created automatically
- Supplier selection working
- Alert history tracked

---

### Milestone 7.10: Inventory Reconciliation & Reporting

**Objective:** Build automated inventory reconciliation system with variance reports and audit trails.

**Tasks:**

1. Create daily reconciliation process
2. Implement variance detection
3. Build inventory audit reports
4. Create stock movement analytics
5. Implement inventory aging reports
6. Set up automated reconciliation emails

**Technologies Used:**
- Odoo inventory valuation
- SQL queries for analytics
- Reporting engine
- Scheduled actions

**Time Estimate:** 3 hours

**Success Criteria:**
- Daily reconciliation runs automatically
- Variances detected and reported
- Audit trail complete
- Reports generated daily
- Email alerts sent for discrepancies

---

## Phase Completion Checklist

- [ ] Event-driven inventory sync operational
- [ ] Real-time updates across all channels < 5 seconds
- [ ] Pathao integration fully functional
- [ ] Redx integration fully functional
- [ ] Sundarban Courier integration functional
- [ ] Automated courier selection working
- [ ] Shipping labels generating correctly
- [ ] Order tracking synced in real-time
- [ ] Stock alerts triggering at reorder points
- [ ] Multi-warehouse inventory supported
- [ ] Inventory reconciliation running daily
- [ ] Zero overselling incidents
- [ ] All courier webhooks receiving updates
- [ ] Zone-based routing operational
- [ ] Documentation updated
- [ ] Team training completed

## Next Steps

- **Phase 8:** Implement SEO optimization, PWA features, and content pages
- Add Google Analytics 4 tracking
- Build push notification system
- Create static content management

**Phase 7 Total Duration:** 40 hours (Week 8)
**Phase 7 Completion:** End of Week 8
