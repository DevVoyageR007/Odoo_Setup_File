# Microservices Architecture Document

**Document ID:** SD-006  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Executive Summary

This Microservices Architecture Document defines the service decomposition strategy for the Smart Distribution E-Commerce platform. While the primary implementation uses Odoo 19 CE's modular monolith approach for rapid development, this document outlines the microservices-ready architecture that enables future service extraction as the platform scales.

## 2. Purpose and Scope

### 2.1 Purpose
- Define service boundaries and responsibilities
- Establish inter-service communication patterns
- Document data ownership and consistency models
- Provide migration path from modular monolith to microservices

### 2.2 Scope
- Service decomposition analysis
- Communication patterns
- Data management strategies
- Deployment considerations

## 3. Service Decomposition

### 3.1 Domain-Driven Design Contexts

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                          SERVICE DECOMPOSITION MAP                                      │
└─────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                           SMART DISTRIBUTION DOMAINS                                    │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                        PRODUCT CATALOG DOMAIN                                    │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │
│  │  │  Product    │  │  Category   │  │  Inventory  │  │  Pricing Engine     │   │   │
│  │  │  Service    │  │  Service    │  │  Service    │  │  (Promotions)       │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │
│  │                                                                                  │   │
│  │  Responsibilities:                                                               │   │
│  │  • Product CRUD operations                                                       │   │
│  │  • Category management                                                           │   │
│  │  • Stock level tracking                                                          │   │
│  │  • Price calculation                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                         │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                          ORDER DOMAIN                                            │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │
│  │  │  Cart       │  │  Order      │  │  Checkout   │  │  Order Fulfillment  │   │   │
│  │  │  Service    │  │  Service    │  │  Service    │  │  Service            │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │
│  │                                                                                  │   │
│  │  Responsibilities:                                                               │   │
│  │  • Shopping cart management                                                      │   │
│  │  • Order lifecycle                                                               │   │
│  │  • Checkout process                                                              │   │
│  │  • Fulfillment orchestration                                                     │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                         │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                        PAYMENT DOMAIN                                            │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │
│  │  │  Payment    │  │  Wallet     │  │  Refund     │  │  Reconciliation     │   │   │
│  │  │  Gateway    │  │  Service    │  │  Service    │  │  Service            │   │   │
│  │  │  Service    │  │             │  │             │  │                     │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │
│  │                                                                                  │   │
│  │  Responsibilities:                                                               │   │
│  │  • Payment processing (bKash, Nagad, SSLCommerz)                                │   │
│  │  • Wallet/balance management                                                     │   │
│  │  • Refund processing                                                             │   │
│  │  • Financial reconciliation                                                      │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                         │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                       LOGISTICS DOMAIN                                           │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │
│  │  │  Delivery   │  │  Courier    │  │  Tracking   │  │  Route Optimization │   │   │
│  │  │  Service    │  │  Service    │  │  Service    │  │  Service            │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │
│  │                                                                                  │   │
│  │  Responsibilities:                                                               │   │
│  │  • Delivery management                                                           │   │
│  │  • Courier integration (Pathao, Redx)                                            │   │
│  │  • Shipment tracking                                                             │   │
│  │  • Delivery route optimization                                                   │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                         │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                        CUSTOMER DOMAIN                                           │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │
│  │  │  Customer   │  │  Address    │  │  Preference │  │  Loyalty Program    │   │   │
│  │  │  Service    │  │  Service    │  │  Service    │  │  Service            │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │
│  │                                                                                  │   │
│  │  Responsibilities:                                                               │   │
│  │  • Customer profile management                                                   │   │
│  │  • Address book                                                                  │   │
│  │  • Preferences and settings                                                      │   │
│  │  • Loyalty points and rewards                                                    │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                         │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                      NOTIFICATION DOMAIN                                         │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │
│  │  │  Email      │  │  SMS        │  │  Push       │  │  Template           │   │   │
│  │  │  Service    │  │  Service    │  │  Service    │  │  Service            │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │
│  │                                                                                  │   │
│  │  Responsibilities:                                                               │   │
│  │  • Email notifications                                                           │   │
│  │  • SMS alerts                                                                    │   │
│  │  • Push notifications                                                            │   │
│  │  • Template management                                                           │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                         │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                      MARKETPLACE DOMAIN                                          │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │
│  │  │  Rokomari   │  │  Foodpanda  │  │  Sync       │  │  Listing            │   │   │
│  │  │  Connector  │  │  Connector  │  │  Service    │  │  Service            │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │
│  │                                                                                  │   │
│  │  Responsibilities:                                                               │   │
│  │  • Marketplace order sync                                                        │   │
│  │  • Product listing management                                                    │   │
│  │  • Inventory sync                                                                │   │
│  │  • Order fulfillment                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                         │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Service Ownership Matrix

| Service | Team | Database | API Gateway Route |
|---------|------|----------|-------------------|
| Product Catalog | Backend Team | product_db | /api/v1/products/** |
| Order Management | Backend Team | order_db | /api/v1/orders/** |
| Payment Gateway | Integration Team | payment_db | /api/v1/payment/** |
| Logistics | Logistics Team | logistics_db | /api/v1/delivery/** |
| Customer | Backend Team | customer_db | /api/v1/customers/** |
| Notification | Platform Team | notification_db | /api/v1/notifications/** |
| Marketplace | Integration Team | marketplace_db | /api/v1/marketplace/** |

## 4. Inter-Service Communication

### 4.1 Communication Patterns

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                      INTER-SERVICE COMMUNICATION PATTERNS                               │
└─────────────────────────────────────────────────────────────────────────────────────────┘

SYNCHRONOUS (REST/gRPC)
──────────────────────
┌──────────┐           ┌──────────┐
│ Service A │──────────▶│ Service B │
│ (Caller) │◀──────────│ (Callee) │
└──────────┘  Response  └──────────┘

Use Cases:
• Real-time queries (product details, stock check)
• Immediate validation (payment authorization)
• User-facing operations (checkout)

ASYNCHRONOUS (Message Queue)
───────────────────────────
┌──────────┐    ┌──────────┐    ┌──────────┐
│ Service A │───▶│  Queue   │───▶│ Service B │
│ (Publisher)│   │ (Redis/  │    │(Consumer) │
└──────────┘    │ RabbitMQ)│    └──────────┘
                └──────────┘

Use Cases:
• Order status updates
• Inventory changes
• Email notifications
• Audit logging

EVENT-DRIVEN (Pub/Sub)
─────────────────────
┌──────────┐    ┌──────────┐    ┌──────────┐
│ Service A │───▶│  Topic   │───▶│ Service B │
│(Publisher)│    │          │    │(Subscriber)│
└──────────┘    │          │───▶├──────────┤
                │          │    │ Service C │
                └──────────┘    │(Subscriber)│
                                └──────────┘

Use Cases:
• Order created event → multiple services react
• Price change notifications
• Stock level alerts
```

### 4.2 Event Bus Implementation

```python
# Event Bus for Inter-Service Communication
# File: services/event_bus.py

import json
import redis
import logging
from typing import Callable, Dict, Any
from dataclasses import dataclass
from datetime import datetime

_logger = logging.getLogger(__name__)

@dataclass
class DomainEvent:
    """Base class for domain events"""
    event_id: str
    event_type: str
    aggregate_id: str
    aggregate_type: str
    timestamp: datetime
    payload: Dict[str, Any]
    metadata: Dict[str, Any]
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'event_id': self.event_id,
            'event_type': self.event_type,
            'aggregate_id': self.aggregate_id,
            'aggregate_type': self.aggregate_type,
            'timestamp': self.timestamp.isoformat(),
            'payload': self.payload,
            'metadata': self.metadata,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DomainEvent':
        return cls(
            event_id=data['event_id'],
            event_type=data['event_type'],
            aggregate_id=data['aggregate_id'],
            aggregate_type=data['aggregate_type'],
            timestamp=datetime.fromisoformat(data['timestamp']),
            payload=data['payload'],
            metadata=data['metadata'],
        )


class EventBus:
    """
    Event Bus for publishing and subscribing to domain events
    Uses Redis Pub/Sub for event distribution
    """
    
    def __init__(self, redis_url: str):
        self.redis_client = redis.from_url(redis_url)
        self.subscribers: Dict[str, list] = {}
    
    def publish(self, event: DomainEvent, topic: str = None):
        """
        Publish an event to the event bus
        
        Args:
            event: Domain event to publish
            topic: Optional topic override (defaults to event type)
        """
        topic = topic or event.event_type
        
        event_data = json.dumps(event.to_dict())
        
        # Publish to Redis
        self.redis_client.publish(f'events:{topic}', event_data)
        
        # Also store in event stream for replay
        self.redis_client.xadd(
            f'eventstream:{topic}',
            {'data': event_data},
            maxlen=10000
        )
        
        _logger.info(f'Published event {event.event_id} to topic {topic}')
    
    def subscribe(self, event_type: str, handler: Callable[[DomainEvent], None]):
        """
        Subscribe to events of a specific type
        
        Args:
            event_type: Type of event to subscribe to
            handler: Callback function to handle events
        """
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        
        self.subscribers[event_type].append(handler)
        
        # Start listening in background
        import threading
        thread = threading.Thread(
            target=self._listen_for_events,
            args=(event_type,),
            daemon=True
        )
        thread.start()
    
    def _listen_for_events(self, event_type: str):
        """Listen for events on Redis Pub/Sub"""
        pubsub = self.redis_client.pubsub()
        pubsub.subscribe(f'events:{event_type}')
        
        for message in pubsub.listen():
            if message['type'] == 'message':
                try:
                    event_data = json.loads(message['data'])
                    event = DomainEvent.from_dict(event_data)
                    
                    # Call all registered handlers
                    for handler in self.subscribers.get(event_type, []):
                        try:
                            handler(event)
                        except Exception as e:
                            _logger.error(f'Event handler failed: {str(e)}')
                            
                except Exception as e:
                    _logger.error(f'Failed to process event: {str(e)}')


# Event Definitions
class OrderCreatedEvent(DomainEvent):
    """Event fired when an order is created"""
    
    @staticmethod
    def create(order_id: str, customer_id: str, items: list, total: float) -> DomainEvent:
        from uuid import uuid4
        return DomainEvent(
            event_id=str(uuid4()),
            event_type='order.created',
            aggregate_id=order_id,
            aggregate_type='order',
            timestamp=datetime.now(),
            payload={
                'order_id': order_id,
                'customer_id': customer_id,
                'items': items,
                'total': total,
            },
            metadata={
                'service': 'order-service',
                'version': '1.0',
            }
        )


class PaymentCompletedEvent(DomainEvent):
    """Event fired when payment is completed"""
    
    @staticmethod
    def create(order_id: str, payment_id: str, amount: float, method: str) -> DomainEvent:
        from uuid import uuid4
        return DomainEvent(
            event_id=str(uuid4()),
            event_type='payment.completed',
            aggregate_id=order_id,
            aggregate_type='order',
            timestamp=datetime.now(),
            payload={
                'order_id': order_id,
                'payment_id': payment_id,
                'amount': amount,
                'method': method,
            },
            metadata={
                'service': 'payment-service',
                'version': '1.0',
            }
        )


class InventoryChangedEvent(DomainEvent):
    """Event fired when inventory levels change"""
    
    @staticmethod
    def create(product_id: str, warehouse_id: str, old_qty: float, new_qty: float, reason: str) -> DomainEvent:
        from uuid import uuid4
        return DomainEvent(
            event_id=str(uuid4()),
            event_type='inventory.changed',
            aggregate_id=product_id,
            aggregate_type='product',
            timestamp=datetime.now(),
            payload={
                'product_id': product_id,
                'warehouse_id': warehouse_id,
                'old_quantity': old_qty,
                'new_quantity': new_qty,
                'reason': reason,
            },
            metadata={
                'service': 'inventory-service',
                'version': '1.0',
            }
        )
```

## 5. Data Management

### 5.1 Database per Service

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                           DATABASE PER SERVICE PATTERN                                  │
└─────────────────────────────────────────────────────────────────────────────────────────┘

┌──────────────────┐      ┌──────────────────┐      ┌──────────────────┐
│ Product Service  │      │  Order Service   │      │ Payment Service  │
│  ┌────────────┐  │      │  ┌────────────┐  │      │  ┌────────────┐  │
│  │  Product   │  │      │  │   Order    │  │      │  │  Payment   │  │
│  │  API       │  │      │  │   API      │  │      │  │   API      │  │
│  └─────┬──────┘  │      │  └─────┬──────┘  │      │  └─────┬──────┘  │
│        │         │      │        │         │      │        │         │
│        ▼         │      │        ▼         │      │        ▼         │
│  ┌────────────┐  │      │  ┌────────────┐  │      │  ┌────────────┐  │
│  │ PostgreSQL │  │      │  │ PostgreSQL │  │      │  │ PostgreSQL │  │
│  │ (Products) │  │      │  │  (Orders)  │  │      │  │ (Payments) │  │
│  └────────────┘  │      │  └────────────┘  │      │  └────────────┘  │
└──────────────────┘      └──────────────────┘      └──────────────────┘

         │                         │                         │
         │                         │                         │
         └─────────────────────────┴─────────────────────────┘
                                   │
                    ┌──────────────┴──────────────┐
                    │      Event Store (Redis)     │
                    │   (Event sourcing for sync)  │
                    └──────────────────────────────┘
```

### 5.2 Data Consistency Strategies

| Pattern | Use Case | Implementation |
|---------|----------|----------------|
| Saga Pattern | Distributed transactions | Compensating actions |
| Event Sourcing | Audit trails | Store events as source of truth |
| CQRS | Read-heavy operations | Separate read/write models |
| Outbox Pattern | Reliable event publishing | Transactional outbox table |

## 6. Service Deployment

### 6.1 Kubernetes Deployment

```yaml
# Product Service Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: product-service
  namespace: smart-distribution
  labels:
    app: product-service
    version: v1
spec:
  replicas: 3
  selector:
    matchLabels:
      app: product-service
  template:
    metadata:
      labels:
        app: product-service
        version: v1
    spec:
      containers:
      - name: product-service
        image: smartdistribution/product-service:v1.0.0
        ports:
        - containerPort: 8080
          name: http
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: product-db-credentials
              key: url
        - name: REDIS_URL
          valueFrom:
            configMapKeyRef:
              name: redis-config
              key: url
        - name: SERVICE_NAME
          value: "product-service"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8080
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8080
          initialDelaySeconds: 5
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: product-service
  namespace: smart-distribution
spec:
  selector:
    app: product-service
  ports:
  - port: 80
    targetPort: 8080
    name: http
  type: ClusterIP
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: product-service-ingress
  namespace: smart-distribution
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
    nginx.ingress.kubernetes.io/rate-limit: "100"
spec:
  rules:
  - host: api.smartdistributionbd.com
    http:
      paths:
      - path: /api/v1/products
        pathType: Prefix
        backend:
          service:
            name: product-service
            port:
              number: 80
```

## 7. Migration Path

### 7.1 Strangler Fig Pattern

```
Phase 1: Identify Boundaries (Current - Modular Monolith)
─────────────────────────────────────────────────────────
┌─────────────────────────────────────────────────────────────────┐
│                     Odoo 19 Modular Monolith                     │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌───────────┐ │
│  │   Product  │  │    Order   │  │  Payment   │  │ Logistics │ │
│  │   Module   │  │   Module   │  │   Module   │  │  Module   │ │
│  └────────────┘  └────────────┘  └────────────┘  └───────────┘ │
└─────────────────────────────────────────────────────────────────┘

Phase 2: Extract Gateway (Month 4-6)
────────────────────────────────────
┌─────────────────────────────────────────────────────────────────┐
│                         API Gateway                              │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              Odoo 19 (Modules with APIs)                  │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐          │  │
│  │  │   Product  │  │    Order   │  │  Payment   │          │  │
│  │  │   Module   │  │   Module   │  │   Module   │          │  │
│  │  └────────────┘  └────────────┘  └────────────┘          │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘

Phase 3: Extract Services (Month 8-12)
──────────────────────────────────────
┌─────────────────────────────────────────────────────────────────┐
│                         API Gateway                              │
│                    ┌─────────────────┐                          │
│                    │ Payment Service │ (Extracted)              │
│                    └────────┬────────┘                          │
│                             │                                   │
│  ┌──────────────────────────┼───────────────────────────────┐  │
│  │                          │         Odoo 19 (Remaining)   │  │
│  │  ┌────────────┐  ┌───────┴────┐  ┌────────────┐          │  │
│  │  │   Product  │  │    Order   │  │  Payment   │          │  │
│  │  │   Module   │  │   Module   │  │  Adapter   │          │  │
│  │  └────────────┘  └────────────┘  └────────────┘          │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘

Phase 4: Full Microservices (Month 12+)
───────────────────────────────────────
┌─────────────────────────────────────────────────────────────────┐
│                         API Gateway                              │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌───────────┐ │
│  │  Product   │  │   Order    │  │  Payment   │  │ Logistics │ │
│  │  Service   │  │  Service   │  │  Service   │  │  Service  │ │
│  └────────────┘  └────────────┘  └────────────┘  └───────────┘ │
│         │               │               │               │       │
│         └───────────────┴───────────────┴───────────────┘       │
│                             │                                   │
│                    ┌────────┴────────┐                          │
│                    │   Event Bus     │                          │
│                    │    (Redis)      │                          │
│                    └─────────────────┘                          │
└─────────────────────────────────────────────────────────────────┘
```

## 8. Appendix

### 8.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Microservices Architecture Document*
