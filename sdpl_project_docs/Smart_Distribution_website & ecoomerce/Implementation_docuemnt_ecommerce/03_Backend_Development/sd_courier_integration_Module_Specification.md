# sd_courier_integration Module Specification

**Document ID:** SD-BE-012  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Module Overview](#1-module-overview)
2. [Supported Couriers](#2-supported-couriers)
3. [Architecture](#3-architecture)
4. [Data Models](#4-data-models)
5. [Courier Implementation](#5-courier-implementation)
6. [Delivery Zones](#6-delivery-zones)
7. [Tracking Integration](#7-tracking-integration)
8. [COD Management](#8-cod-management)
9. [Configuration](#9-configuration)
10. [Testing](#10-testing)

---

## 1. Module Overview

### 1.1 Purpose

The `sd_courier_integration` module integrates Bangladesh courier services (Pathao, Redx) with the Smart Distribution E-Commerce platform for automated shipping and delivery tracking.

### 1.2 Key Features

- Multi-courier integration
- Automatic courier selection
- Real-time tracking updates
- COD collection tracking
- Delivery zone management
- Shipping label generation

---

## 2. Supported Couriers

### 2.1 Courier Matrix

| Courier | Coverage | API | Tracking | COD |
|---------|----------|-----|----------|-----|
| Pathao | Dhaka + Major Cities | Yes | Yes | Yes |
| Redx | Nationwide | Yes | Yes | Yes |
| Paperfly | Dhaka | Yes | Yes | Yes |

### 2.2 Delivery Zones

| Zone | Coverage | Estimated Delivery |
|------|----------|-------------------|
| Inside Dhaka | Dhaka City | Same/Next Day |
| Dhaka Suburbs | Gulshan, Banani, etc. | 1-2 Days |
| Major Cities | Chittagong, Sylhet, etc. | 2-3 Days |
| Other Areas | Nationwide | 3-5 Days |

---

## 3. Architecture

### 3.1 Courier Interface

```python
class CourierConnector(ABC):
    """Abstract courier connector"""
    
    @abstractmethod
    def create_shipment(self, picking):
        """Create shipment and return tracking number"""
        pass
    
    @abstractmethod
    def get_tracking(self, tracking_number):
        """Get tracking information"""
        pass
    
    @abstractmethod
    def calculate_rate(self, delivery_address, weight):
        """Calculate shipping rate"""
        pass
    
    @abstractmethod
    def cancel_shipment(self, tracking_number):
        """Cancel shipment"""
        pass
```

---

## 4. Data Models

### 4.1 Delivery Zone

```python
class DeliveryZone(models.Model):
    _name = 'delivery.zone'
    _description = 'Delivery Zone'
    
    name = fields.Char(required=True)
    code = fields.Char(required=True)
    
    zone_type = fields.Selection([
        ('inside_dhaka', 'Inside Dhaka'),
        ('dhaka_suburbs', 'Dhaka Suburbs'),
        ('major_cities', 'Major Cities'),
        ('other_areas', 'Other Areas'),
    ])
    
    district_ids = fields.Many2many('res.country.state.district')
    thana_ids = fields.Many2many('res.country.state.thana')
    
    estimated_days_min = fields.Integer()
    estimated_days_max = fields.Integer()
```

### 4.2 Courier Configuration

```python
class CourierConfig(models.Model):
    _name = 'courier.config'
    _description = 'Courier Configuration'
    
    name = fields.Char(required=True)
    code = fields.Selection([
        ('pathao', 'Pathao'),
        ('redx', 'Redx'),
        ('paperfly', 'Paperfly'),
    ], required=True)
    
    # API Credentials
    api_base_url = fields.Char()
    client_id = fields.Char()
    client_secret = fields.Char()
    api_key = fields.Char()
    
    # Settings
    store_id = fields.Char()
    default_zone = fields.Many2one('delivery.zone')
    
    # Coverage
    zone_ids = fields.Many2many('delivery.zone')
    
    # Status
    active = fields.Boolean(default=True)
```

### 4.3 Tracking Event

```python
class DeliveryTrackingEvent(models.Model):
    _name = 'delivery.tracking.event'
    _description = 'Delivery Tracking Event'
    _order = 'timestamp desc'
    
    picking_id = fields.Many2one('stock.picking')
    tracking_number = fields.Char()
    
    status = fields.Selection([
        ('pending', 'Pending'),
        ('picked_up', 'Picked Up'),
        ('in_transit', 'In Transit'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('failed', 'Failed'),
        ('returned', 'Returned'),
    ])
    
    location = fields.Char()
    timestamp = fields.Datetime()
    notes = fields.Text()
```

---

## 5. Courier Implementation

### 5.1 Pathao Implementation

```python
class PathaoConnector(models.Model):
    _name = 'courier.pathao.connector'
    
    def create_shipment(self, picking):
        """Create Pathao shipment"""
        import requests
        
        token = self._get_access_token()
        
        payload = {
            'store_id': self.store_id,
            'merchant_order_id': picking.sale_id.name,
            'recipient_name': picking.partner_id.name,
            'recipient_phone': picking.partner_id.phone,
            'recipient_address': picking.partner_id.street,
            'recipient_zone': self._get_zone_code(picking.partner_id),
            'recipient_area': picking.partner_id.area,
            'delivery_type': 48,  # 48 hour delivery
            'item_type': 2,  # Parcel
            'special_instruction': '',
            'amount_to_collect': picking.sale_id.amount_total if picking.sale_id.payment_method == 'cod' else 0,
        }
        
        response = requests.post(
            f'{self.api_base_url}/aladdin/api/v1/orders',
            headers={'Authorization': f'Bearer {token}'},
            json=payload,
            timeout=30
        )
        
        data = response.json()
        
        return {
            'tracking_number': data['data']['consignment_id'],
            'tracking_url': data['data']['order_url'],
        }
    
    def get_tracking(self, tracking_number):
        """Get Pathao tracking"""
        import requests
        
        token = self._get_access_token()
        
        response = requests.get(
            f'{self.api_base_url}/aladdin/api/v1/orders/{tracking_number}',
            headers={'Authorization': f'Bearer {token}'},
            timeout=30
        )
        
        return response.json()['data']
```

### 5.2 Redx Implementation

```python
class RedxConnector(models.Model):
    _name = 'courier.redx.connector'
    
    def create_shipment(self, picking):
        """Create Redx shipment"""
        import requests
        
        headers = {'API-KEY': self.api_key}
        
        payload = {
            'invoice': picking.sale_id.name,
            'recipient_name': picking.partner_id.name,
            'recipient_phone': picking.partner_id.phone,
            'recipient_address': picking.partner_id.street,
            'recipient_city': picking.partner_id.city,
            'recipient_zone': picking.partner_id.zone,
            'package_code': 'PKG',
            'product_price': picking.sale_id.amount_total,
            'payment_type': 'COD' if picking.sale_id.payment_method == 'cod' else 'Prepaid',
        }
        
        response = requests.post(
            f'{self.api_base_url}/api/v1/create-order',
            headers=headers,
            json=payload,
            timeout=30
        )
        
        data = response.json()
        
        return {
            'tracking_number': data['tracking_id'],
        }
```

---

## 6. Delivery Zones

### 6.1 Zone Detection

```python
def detect_delivery_zone(self, partner):
    """Detect delivery zone from address"""
    # Check for Dhaka
    dhaka_keywords = ['dhaka', 'ঢাকা']
    if any(k in partner.city.lower() for k in dhaka_keywords):
        # Check for specific areas
        premium_areas = ['gulshan', 'banani', 'baridhara']
        if any(a in partner.street.lower() for a in premium_areas):
            return self.env.ref('sd_courier_integration.zone_dhaka_premium')
        return self.env.ref('sd_courier_integration.zone_dhaka_city')
    
    # Check major cities
    major_cities = ['chittagong', 'sylhet', 'khulna', 'rajshahi']
    if any(c in partner.city.lower() for c in major_cities):
        return self.env.ref('sd_courier_integration.zone_major_city')
    
    return self.env.ref('sd_courier_integration.zone_other')
```

---

## 7. Tracking Integration

### 7.1 Webhook Handler

```python
class TrackingWebhookController(http.Controller):
    """Handle tracking webhooks from couriers"""
    
    @http.route('/webhook/courier/pathao', type='json', auth='none', csrf=False)
    def pathao_webhook(self, **kwargs):
        """Handle Pathao tracking updates"""
        data = request.jsonrequest
        
        # Verify signature
        if not self._verify_pathao_signature(data):
            return {'error': 'Invalid signature'}
        
        tracking_number = data['consignment_id']
        status = data['order_status']
        
        # Find picking
        picking = request.env['stock.picking'].sudo().search([
            ('carrier_tracking_ref', '=', tracking_number),
        ], limit=1)
        
        if picking:
            picking.action_update_delivery_status(status, data.get('note'))
        
        return {'success': True}
```

---

## 8. COD Management

### 8.1 COD Collection Tracking

```python
class CODCollection(models.Model):
    _name = 'cod.collection'
    _description = 'COD Collection'
    
    picking_id = fields.Many2one('stock.picking')
    tracking_number = fields.Char()
    
    expected_amount = fields.Monetary()
    collected_amount = fields.Monetary()
    
    status = fields.Selection([
        ('pending', 'Pending'),
        ('collected', 'Collected'),
        ('partial', 'Partial'),
        ('disputed', 'Disputed'),
    ])
    
    collection_date = fields.Date()
    reconciliation_date = fields.Date()
```

---

## 9. Configuration

### 9.1 Automatic Courier Selection

```python
def select_courier(self, order):
    """Select best courier for order"""
    zone = self.detect_delivery_zone(order.partner_shipping_id)
    
    # Get couriers serving this zone
    couriers = self.env['courier.config'].search([
        ('active', '=', True),
        ('zone_ids', 'in', zone.id),
    ])
    
    if not couriers:
        raise ValidationError('No courier available for this zone')
    
    # Rate all couriers
    rates = []
    for courier in couriers:
        try:
            rate = courier.calculate_rate(
                order.partner_shipping_id,
                order.total_weight
            )
            rates.append((courier, rate))
        except:
            continue
    
    # Select cheapest
    if rates:
        return min(rates, key=lambda x: x[1]['price'])[0]
    
    return couriers[0]
```

---

## 10. Testing

### 10.1 Courier Tests

```python
class TestCourierIntegration(TransactionCase):
    def test_pathao_shipment_creation(self):
        """Test Pathao shipment creation"""
        connector = self.env['courier.pathao.connector'].create({
            'name': 'Test Pathao',
            'client_id': 'test_id',
            'client_secret': 'test_secret',
        })
        
        picking = self._create_test_picking()
        
        result = connector.create_shipment(picking)
        
        self.assertTrue(result['tracking_number'])
        self.assertTrue(result['tracking_url'])
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of sd_courier_integration Module Specification*
