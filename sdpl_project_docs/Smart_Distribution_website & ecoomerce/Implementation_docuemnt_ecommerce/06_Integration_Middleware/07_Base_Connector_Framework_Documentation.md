# Base Connector Framework Documentation

**Document ID:** CON-001  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This document defines the base connector framework that provides a standardized architecture for integrating with external systems including marketplaces (Rokomari, Foodpanda, Othoba, Chaldal), payment gateways (bKash, Nagad, SSLCommerz), and logistics providers (Pathao, Redx).

---

## 2. Framework Architecture

### 2.1 Component Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    BASE CONNECTOR FRAMEWORK ARCHITECTURE                     │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                         CONNECTOR FACTORY                                    │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  get_connector(provider_code) → Connector Instance                  │    │
│  │                                                                     │    │
│  │  Available Connectors:                                              │    │
│  │  • rokomari → RokomariConnector                                     │    │
│  │  • foodpanda → FoodpandaConnector                                   │    │
│  │  • othoba → OthobaConnector                                         │    │
│  │  • chaldal → ChaldalConnector                                       │    │
│  │  • bkash → BKashConnector                                           │    │
│  │  • nagad → NagadConnector                                           │    │
│  │  • sslcommerz → SSLCommerzConnector                                 │    │
│  │  • pathao → PathaoConnector                                         │    │
│  │  • redx → RedxConnector                                             │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                      BASE CONNECTOR (Abstract Class)                         │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                     │    │
│  │  Properties:                                                        │    │
│  │  • provider_code: str                                               │    │
│  │  • config: ConnectorConfig                                          │    │
│  │  • http_client: IntegrationHTTPClient                               │    │
│  │  • circuit_breaker: CircuitBreaker                                  │    │
│  │                                                                     │    │
│  │  Methods:                                                           │    │
│  │  • authenticate() → AuthToken                                       │    │
│  │  • is_healthy() → bool                                              │    │
│  │  • get_config_schema() → Dict                                       │    │
│  │                                                                     │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
           │
           ├───► MarketplaceConnector (Abstract)
           │      ├── RokomariConnector
           │      ├── FoodpandaConnector
           │      ├── OthobaConnector
           │      └── ChaldalConnector
           │
           ├───► PaymentConnector (Abstract)
           │      ├── BKashConnector
           │      ├── NagadConnector
           │      └── SSLCommerzConnector
           │
           └───► LogisticsConnector (Abstract)
                  ├── PathaoConnector
                  └── RedxConnector
```

### 2.2 Class Hierarchy

```python
# connectors/base.py

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

@dataclass
class ConnectorConfig:
    """Configuration for connectors."""
    base_url: str
    api_key: Optional[str] = None
    api_secret: Optional[str] = None
    merchant_id: Optional[str] = None
    client_id: Optional[str] = None
    client_secret: Optional[str] = None
    timeout: int = 30
    max_retries: int = 3
    rate_limit_per_minute: int = 100

@dataclass
class AuthToken:
    """Authentication token."""
    access_token: str
    refresh_token: Optional[str] = None
    expires_at: Optional[int] = None
    token_type: str = 'Bearer'

class BaseConnector(ABC):
    """Abstract base class for all connectors."""
    
    provider_code: str = None
    
    def __init__(self, env, config: Optional[ConnectorConfig] = None):
        self.env = env
        self.config = config or self._load_config()
        self.http_client = IntegrationHTTPClient(self.provider_code, self.config)
        self.circuit_breaker = CircuitBreakerRegistry.get(f"connector:{self.provider_code}")
        self._auth_token: Optional[AuthToken] = None
        
        logger.info(f"Initialized {self.__class__.__name__}")
    
    def _load_config(self) -> ConnectorConfig:
        """Load configuration from database."""
        config_record = self.env['connector.config'].search([
            ('provider_code', '=', self.provider_code),
            ('active', '=', True)
        ], limit=1)
        
        if not config_record:
            raise ConnectorConfigurationError(
                f"No configuration found for {self.provider_code}"
            )
        
        return ConnectorConfig(
            base_url=config_record.base_url,
            api_key=config_record.api_key,
            api_secret=config_record.api_secret,
            merchant_id=config_record.merchant_id,
            client_id=config_record.client_id,
            client_secret=config_record.client_secret,
            timeout=config_record.timeout,
            max_retries=config_record.max_retries
        )
    
    @abstractmethod
    def authenticate(self) -> AuthToken:
        """Authenticate with the provider."""
        pass
    
    @abstractmethod
    def is_healthy(self) -> bool:
        """Check if the provider service is healthy."""
        pass
    
    @abstractmethod
    def get_config_schema(self) -> Dict[str, Any]:
        """Get configuration schema for this connector."""
        pass
    
    def get_auth_token(self) -> AuthToken:
        """Get cached or fresh auth token."""
        if self._auth_token and not self._is_token_expired():
            return self._auth_token
        
        self._auth_token = self.authenticate()
        return self._auth_token
    
    def _is_token_expired(self) -> bool:
        """Check if current token is expired."""
        if not self._auth_token or not self._auth_token.expires_at:
            return True
        
        import time
        return time.time() >= (self._auth_token.expires_at - 300)  # 5 min buffer
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Any:
        """Make HTTP request with circuit breaker protection."""
        url = f"{self.config.base_url}{endpoint}"
        
        return self.circuit_breaker.call(
            self.http_client.request,
            method,
            url,
            **kwargs
        )

class ConnectorConfigurationError(Exception):
    """Raised when connector configuration is invalid."""
    pass
```

---

## 3. Connector Factory

### 3.1 Factory Implementation

```python
# connectors/factory.py

from typing import Type, Dict
import logging

logger = logging.getLogger(__name__)

class ConnectorFactory:
    """Factory for creating connector instances."""
    
    _connectors: Dict[str, Type[BaseConnector]] = {}
    _instances: Dict[str, BaseConnector] = {}
    
    @classmethod
    def register(cls, provider_code: str, connector_class: Type[BaseConnector]):
        """Register a connector class."""
        cls._connectors[provider_code] = connector_class
        logger.info(f"Registered connector: {provider_code}")
    
    @classmethod
    def get_connector(cls, provider_code: str, env=None) -> BaseConnector:
        """Get or create connector instance."""
        # Check if we have a cached instance
        if provider_code in cls._instances:
            return cls._instances[provider_code]
        
        # Create new instance
        if provider_code not in cls._connectors:
            raise ValueError(f"Unknown connector: {provider_code}")
        
        connector_class = cls._connectors[provider_code]
        instance = connector_class(env)
        
        # Cache instance
        cls._instances[provider_code] = instance
        
        return instance
    
    @classmethod
    def list_connectors(cls) -> Dict[str, str]:
        """List all registered connectors."""
        return {
            code: connector_class.__name__
            for code, connector_class in cls._connectors.items()
        }
    
    @classmethod
    def clear_cache(cls):
        """Clear connector instance cache."""
        cls._instances.clear()

# Decorator for auto-registration
def register_connector(provider_code: str):
    """Decorator to register a connector class."""
    def decorator(cls: Type[BaseConnector]):
        cls.provider_code = provider_code
        ConnectorFactory.register(provider_code, cls)
        return cls
    return decorator
```

### 3.2 Connector Registration

```python
# connectors/__init__.py

from .factory import ConnectorFactory, register_connector
from .base import BaseConnector, ConnectorConfig, AuthToken

# Import all connectors to trigger registration
from .marketplace import (
    RokomariConnector,
    FoodpandaConnector,
    OthobaConnector,
    ChaldalConnector
)
from .payment import (
    BKashConnector,
    NagadConnector,
    SSLCommerzConnector
)
from .logistics import (
    PathaoConnector,
    RedxConnector
)

__all__ = [
    'ConnectorFactory',
    'register_connector',
    'BaseConnector',
    'ConnectorConfig',
    'AuthToken'
]
```

---

## 4. Connector Configuration Model

```python
# models/connector_config.py

from odoo import models, fields, api

class ConnectorConfigModel(models.Model):
    _name = 'connector.config'
    _description = 'Connector Configuration'
    _rec_name = 'display_name'
    
    # Identification
    provider_code = fields.Selection([
        ('rokomari', 'Rokomari'),
        ('foodpanda', 'Foodpanda'),
        ('othoba', 'Othoba'),
        ('chaldal', 'Chaldal'),
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('pathao', 'Pathao'),
        ('redx', 'Redx')
    ], string='Provider', required=True)
    
    display_name = fields.Char(string='Display Name', compute='_compute_display_name')
    
    # Connection Settings
    base_url = fields.Char(string='Base URL', required=True)
    environment = fields.Selection([
        ('sandbox', 'Sandbox'),
        ('production', 'Production')
    ], default='sandbox', required=True)
    
    # Authentication
    auth_type = fields.Selection([
        ('api_key', 'API Key'),
        ('oauth2', 'OAuth 2.0'),
        ('basic', 'Basic Auth'),
        ('custom', 'Custom')
    ], default='api_key', required=True)
    
    api_key = fields.Char(string='API Key')
    api_secret = fields.Char(string='API Secret')
    merchant_id = fields.Char(string='Merchant ID')
    client_id = fields.Char(string='Client ID')
    client_secret = fields.Char(string='Client Secret')
    
    # Request Settings
    timeout = fields.Integer(string='Request Timeout (seconds)', default=30)
    max_retries = fields.Integer(string='Max Retries', default=3)
    rate_limit_per_minute = fields.Integer(string='Rate Limit (per minute)', default=100)
    
    # Webhook Settings
    webhook_secret = fields.Char(string='Webhook Secret')
    webhook_url = fields.Char(string='Webhook URL', compute='_compute_webhook_url')
    
    # IP Whitelist
    ip_whitelist = fields.Text(string='IP Whitelist')
    
    # Status
    active = fields.Boolean(string='Active', default=True)
    last_health_check = fields.Datetime(string='Last Health Check')
    health_status = fields.Selection([
        ('unknown', 'Unknown'),
        ('healthy', 'Healthy'),
        ('degraded', 'Degraded'),
        ('unhealthy', 'Unhealthy')
    ], default='unknown')
    
    @api.depends('provider_code', 'environment')
    def _compute_display_name(self):
        for config in self:
            provider_name = dict(self._fields['provider_code'].selection).get(
                config.provider_code, config.provider_code
            )
            config.display_name = f"{provider_name} ({config.environment})"
    
    @api.depends('provider_code')
    def _compute_webhook_url(self):
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        for config in self:
            config.webhook_url = f"{base_url}/webhooks/{config.provider_code}"
    
    def test_connection(self):
        """Test connection to provider."""
        self.ensure_one()
        
        try:
            connector = ConnectorFactory.get_connector(self.provider_code, self.env)
            is_healthy = connector.is_healthy()
            
            self.last_health_check = fields.Datetime.now()
            self.health_status = 'healthy' if is_healthy else 'unhealthy'
            
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': 'Connection Test',
                    'message': f"{'Successfully connected' if is_healthy else 'Connection failed'} to {self.provider_code}",
                    'type': 'success' if is_healthy else 'warning',
                    'sticky': False
                }
            }
        except Exception as e:
            self.health_status = 'unhealthy'
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': 'Connection Test Failed',
                    'message': str(e),
                    'type': 'danger',
                    'sticky': True
                }
            }
```

---

## 5. Connector Capabilities

### 5.1 Capability Interface

```python
# connectors/capabilities.py

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class ProductData:
    sku: str
    name: str
    description: Optional[str]
    price: float
    stock_quantity: int
    category: Optional[str]
    images: List[str]
    attributes: Dict[str, Any]

@dataclass
class OrderData:
    external_order_id: str
    customer_email: str
    customer_phone: str
    shipping_address: Dict[str, str]
    items: List[Dict[str, Any]]
    total_amount: float
    currency: str
    status: str
    created_at: datetime

@dataclass
class ShipmentData:
    tracking_number: str
    carrier: str
    status: str
    estimated_delivery: Optional[datetime]
    events: List[Dict[str, Any]]

class ProductSyncCapability(ABC):
    """Capability for product synchronization."""
    
    @abstractmethod
    def list_products(self, page: int = 1, per_page: int = 100) -> List[ProductData]:
        """List products from the provider."""
        pass
    
    @abstractmethod
    def get_product(self, sku: str) -> Optional[ProductData]:
        """Get single product by SKU."""
        pass
    
    @abstractmethod
    def update_stock(self, sku: str, quantity: int) -> bool:
        """Update stock quantity."""
        pass
    
    @abstractmethod
    def update_price(self, sku: str, price: float) -> bool:
        """Update product price."""
        pass

class OrderManagementCapability(ABC):
    """Capability for order management."""
    
    @abstractmethod
    def list_orders(self, since: Optional[datetime] = None) -> List[OrderData]:
        """List orders."""
        pass
    
    @abstractmethod
    def get_order(self, order_id: str) -> Optional[OrderData]:
        """Get order details."""
        pass
    
    @abstractmethod
    def update_order_status(self, order_id: str, status: str, 
                           tracking_info: Optional[Dict] = None) -> bool:
        """Update order status."""
        pass
    
    @abstractmethod
    def cancel_order(self, order_id: str, reason: Optional[str] = None) -> bool:
        """Cancel an order."""
        pass

class PaymentProcessingCapability(ABC):
    """Capability for payment processing."""
    
    @abstractmethod
    def create_payment(self, amount: float, currency: str, 
                      order_id: str, callback_url: str) -> Dict[str, Any]:
        """Create a payment request."""
        pass
    
    @abstractmethod
    def verify_payment(self, transaction_id: str) -> Dict[str, Any]:
        """Verify payment status."""
        pass
    
    @abstractmethod
    def refund_payment(self, transaction_id: str, amount: float) -> Dict[str, Any]:
        """Process a refund."""
        pass

class ShipmentTrackingCapability(ABC):
    """Capability for shipment tracking."""
    
    @abstractmethod
    def create_shipment(self, order_data: OrderData, 
                       package_details: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new shipment."""
        pass
    
    @abstractmethod
    def track_shipment(self, tracking_number: str) -> ShipmentData:
        """Track shipment status."""
        pass
    
    @abstractmethod
    def cancel_shipment(self, tracking_number: str) -> bool:
        """Cancel a shipment."""
        pass
```

---

## 6. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |
