# Marketplace Integration Overview

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Module:** sd_marketplace_integration

---

## Table of Contents

1. [Overview](#overview)
2. [Supported Marketplaces](#supported-marketplaces)
3. [Integration Architecture](#integration-architecture)
4. [Common Integration Features](#common-integration-features)
5. [Data Synchronization](#data-synchronization)
6. [Error Handling](#error-handling)
7. [Monitoring & Alerting](#monitoring--alerting)

---

## Overview

The Marketplace Integration module connects Smart Distribution's Odoo ERP with multiple e-commerce marketplaces in Bangladesh, enabling centralized order management and inventory synchronization.

### Integration Goals

- **Centralized Order Management:** All marketplace orders in one system
- **Real-time Inventory Sync:** Prevent overselling across channels
- **Automated Order Processing:** Reduce manual data entry
- **Unified Reporting:** Cross-platform analytics

---

## Supported Marketplaces

| Marketplace | Priority | Integration Type | Status |
|-------------|----------|------------------|--------|
| **Rokomari** | P1 | API + Webhook | Active |
| **Foodpanda** | P1 | API + Webhook | Active |
| **Othoba** | P1 | API Polling | Active |
| **Chaldal** | P2 | API Polling | Active |

### Marketplace Comparison

| Feature | Rokomari | Foodpanda | Othoba | Chaldal |
|---------|----------|-----------|--------|---------|
| Real-time Orders | Webhook | Webhook | Poll 15m | Poll 15m |
| Stock Sync | API Push | API Push | API Push | API Push |
| Price Sync | Yes | Yes | Yes | Yes |
| Return Sync | Yes | Limited | Yes | Limited |

---

## Integration Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    SMART DISTRIBUTION ERP                        │
│                     (Odoo 19 CE + Custom)                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐  ┌──────────────────┐                     │
│  │  Order Manager   │  │ Inventory Sync   │                     │
│  │  (Centralized)   │  │ (Real-time)      │                     │
│  └────────┬─────────┘  └────────┬─────────┘                     │
│           │                     │                               │
│  ┌────────▼─────────────────────▼─────────┐                     │
│  │     Marketplace Connector Framework    │                     │
│  │  ┌──────────┬──────────┬──────────┐   │                     │
│  │  │ Rokomari │Foodpanda │  Othoba  │   │                     │
│  │  │ Connector│ Connector│ Connector│   │                     │
│  │  └────┬─────┴────┬─────┴────┬─────┘   │                     │
│  └───────┼──────────┼──────────┼─────────┘                     │
│          │          │          │                               │
└──────────┼──────────┼──────────┼───────────────────────────────┘
           │          │          │
     ┌─────▼────┐ ┌───▼───┐ ┌────▼───┐
     │ Rokomari │ │Foodp. │ │ Othoba │
     │   API    │ │  API  │ │  API   │
     └──────────┘ └───────┘ └────────┘
```

### Connector Pattern

```python
class BaseMarketplaceConnector(ABC):
    """Abstract base class for marketplace connectors"""
    
    @abstractmethod
    def authenticate(self) -> AuthToken:
        pass
    
    @abstractmethod
    def fetch_orders(self, since: datetime) -> List[Order]:
        pass
    
    @abstractmethod
    def update_stock(self, product_id: str, quantity: int) -> bool:
        pass
    
    @abstractmethod
    def update_order_status(self, order_id: str, status: str) -> bool:
        pass
```

---

## Common Integration Features

### 1. Order Import

- Poll for new orders every 5-15 minutes
- Webhook support for real-time orders (Foodpanda)
- Automatic customer creation/matching
- Duplicate order detection

### 2. Inventory Synchronization

| Channel | Sync Frequency | Method |
|---------|---------------|--------|
| Foodpanda | Every 5 minutes | API Push |
| Rokomari | Every 15 minutes | API Push |
| Othoba | Every 15 minutes | API Push |
| Chaldal | Every 15 minutes | API Push |

### 3. Price Management

- Platform-specific pricing with markup rules
- Automatic price updates
- Bulk price synchronization

### 4. Order Status Updates

| Odoo Status | Marketplace Status |
|-------------|-------------------|
| Confirmed | Processing |
| Shipped | Shipped |
| Delivered | Delivered |
| Cancelled | Cancelled |

---

## Data Synchronization

### Sync Schedule

```python
# Celery beat schedule
beat_schedule = {
    'sync-foodpanda-orders': {
        'task': 'marketplace.sync_orders',
        'schedule': crontab(minute='*/5'),  # Every 5 minutes
        'kwargs': {'platform': 'foodpanda'}
    },
    'sync-rokomari-orders': {
        'task': 'marketplace.sync_orders',
        'schedule': crontab(minute='*/15'),  # Every 15 minutes
        'kwargs': {'platform': 'rokomari'}
    },
    'sync-inventory-all': {
        'task': 'marketplace.sync_inventory',
        'schedule': crontab(minute='*/10'),  # Every 10 minutes
    }
}
```

### Conflict Resolution

| Conflict | Resolution Strategy |
|----------|-------------------|
| Stock mismatch | Odoo as source of truth |
| Order duplicate | Platform order ID check |
| Price discrepancy | Manual review queue |
| Status mismatch | Latest timestamp wins |

---

## Error Handling

### Retry Policy

| Error Type | Retry Count | Delay |
|------------|-------------|-------|
| Network timeout | 3 | 5s, 15s, 30s |
| Rate limited | 5 | 60s, 120s, 300s |
| API error | 3 | 30s, 60s, 120s |
| Authentication | 1 | Manual fix required |

### Dead Letter Queue

Failed operations are stored for manual review:

```python
class SyncLog(models.Model):
    _name = 'marketplace.sync.log'
    
    platform = fields.Char(required=True)
    operation = fields.Char(required=True)
    status = fields.Selection([
        ('pending', 'Pending'),
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('retrying', 'Retrying')
    ])
    error_message = fields.Text()
    retry_count = fields.Integer(default=0)
    payload = fields.Json()
```

---

## Monitoring & Alerting

### Key Metrics

| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Order sync success rate | >99% | <95% |
| Inventory sync success rate | >99% | <95% |
| Average sync latency | <2 min | >5 min |
| Failed sync count | 0 | >10/hour |

### Alert Channels

- Email notifications for critical failures
- Dashboard monitoring for sync status
- Slack notifications for support team

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
