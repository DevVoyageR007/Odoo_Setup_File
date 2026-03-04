# Component Architecture Specification

## Smart Distribution E-Commerce Website & Multi-Channel Integration Project

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Status:** Draft for Review  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Component Overview](#2-component-overview)
3. [Frontend Components](#3-frontend-components)
4. [Backend Components](#4-backend-components)
5. [Integration Components](#5-integration-components)
6. [Data Components](#6-data-components)
7. [Infrastructure Components](#7-infrastructure-components)
8. [Component Interaction Matrix](#8-component-interaction-matrix)
9. [Appendices](#9-appendices)

---

## 1. Introduction

### 1.1 Purpose

This document provides detailed specifications for all system components in the Smart Distribution E-Commerce platform, including their responsibilities, interfaces, dependencies, and interactions.

### 1.2 Scope

This specification covers:
- All software components
- Their interfaces and contracts
- Dependencies and coupling
- Deployment units

---

## 2. Component Overview

### 2.1 Component Hierarchy

```
Smart Distribution E-Commerce System
│
├── Frontend Layer (Next.js Application)
│   ├── Presentation Components
│   ├── Container Components
│   ├── State Management
│   └── API Client
│
├── Backend Layer (Odoo 19 CE)
│   ├── Core Business Modules
│   ├── E-Commerce Modules
│   ├── Integration Modules
│   └── API Controllers
│
├── Integration Layer
│   ├── Marketplace Connectors
│   ├── Payment Gateways
│   ├── Courier Services
│   └── Notification Services
│
└── Data Layer
    ├── Relational Database
    ├── Cache Store
    ├── Message Queue
    └── Object Storage
```

### 2.2 Component Inventory

| Component ID | Name | Type | Technology | Status |
|--------------|------|------|------------|--------|
| COMP-001 | D2C Website Frontend | Frontend | Next.js 14 | Required |
| COMP-002 | Admin Portal | Frontend | Next.js 14 | Required |
| COMP-003 | Product Service | Backend | Odoo/Python | Required |
| COMP-004 | Order Service | Backend | Odoo/Python | Required |
| COMP-005 | Customer Service | Backend | Odoo/Python | Required |
| COMP-006 | Inventory Service | Backend | Odoo/Python | Required |
| COMP-007 | Payment Service | Backend | Odoo/Python | Required |
| COMP-008 | Rokomari Connector | Integration | Python | Required |
| COMP-009 | Foodpanda Connector | Integration | Python | Required |
| COMP-010 | Othoba Connector | Integration | Python | Required |
| COMP-011 | Chaldal Connector | Integration | Python | Required |
| COMP-012 | bKash Gateway | Integration | Python | Required |
| COMP-013 | SSLCommerz Gateway | Integration | Python | Required |
| COMP-014 | Pathao Courier | Integration | Python | Required |
| COMP-015 | Redx Courier | Integration | Python | Required |
| COMP-016 | PostgreSQL Database | Data | PostgreSQL 15 | Required |
| COMP-017 | Redis Cache | Data | Redis 7.2 | Required |
| COMP-018 | Celery Worker | Infrastructure | Python/Celery | Required |
| COMP-019 | Nginx Load Balancer | Infrastructure | Nginx 1.24 | Required |
| COMP-020 | Object Storage | Data | S3-compatible | Required |

---

## 3. Frontend Components

### 3.1 D2C Website Frontend (COMP-001)

**Purpose:** Customer-facing e-commerce website

**Responsibilities:**
- Product browsing and search
- Shopping cart management
- Checkout process
- Order tracking
- Customer account management
- Mobile-first responsive UI
- PWA capabilities

**Interfaces:**

| Interface | Type | Protocol | Endpoint |
|-----------|------|----------|----------|
| Product API | REST | HTTPS | /api/v1/products |
| Cart API | REST | HTTPS | /api/v1/cart |
| Order API | REST | HTTPS | /api/v1/orders |
| Auth API | REST | HTTPS | /api/v1/auth |

**Dependencies:**
- COMP-003 (Product Service)
- COMP-004 (Order Service)
- COMP-005 (Customer Service)
- COMP-017 (Redis Cache)

**Sub-components:**

```
COMP-001/
├── UI Components/
│   ├── Layout/
│   │   ├── Header
│   │   ├── Footer
│   │   ├── Navigation
│   │   └── Sidebar
│   ├── Product/
│   │   ├── ProductCard
│   │   ├── ProductGrid
│   │   ├── ProductDetail
│   │   ├── ProductImageGallery
│   │   └── ProductReviews
│   ├── Cart/
│   │   ├── CartDrawer
│   │   ├── CartItem
│   │   └── CartSummary
│   ├── Checkout/
│   │   ├── AddressForm
│   │   ├── PaymentMethod
│   │   ├── OrderSummary
│   │   └── CheckoutProgress
│   └── Common/
│       ├── Button
│       ├── Input
│       ├── Modal
│       ├── Loader
│       └── ErrorBoundary
├── State/
│   ├── CartStore (Zustand)
│   ├── UserStore (Zustand)
│   └── UIStore (Zustand)
├── Hooks/
│   ├── useProducts
│   ├── useCart
│   ├── useAuth
│   └── useOrders
└── API/
    ├── ProductClient
    ├── CartClient
    ├── OrderClient
    └── AuthClient
```

### 3.2 Component Specifications

#### ProductCard Component

```typescript
// Interface
interface ProductCardProps {
  product: Product;
  variant?: 'grid' | 'list' | 'compact';
  showAddToCart?: boolean;
  onAddToCart?: (product: Product) => void;
  onQuickView?: (product: Product) => void;
}

// State
interface ProductCardState {
  isHovered: boolean;
  isAddingToCart: boolean;
  imageLoaded: boolean;
}

// Events
- onClick: Navigate to product detail
- onAddToCart: Add product to cart
- onImageLoad: Handle image loading
```

#### CartStore (State Management)

```typescript
// Interface
interface CartStore {
  // State
  items: CartItem[];
  isLoading: boolean;
  error: string | null;
  
  // Actions
  addItem: (product: Product, quantity: number) => Promise<void>;
  removeItem: (productId: string) => Promise<void>;
  updateQuantity: (productId: string, quantity: number) => Promise<void>;
  clearCart: () => Promise<void>;
  syncWithServer: () => Promise<void>;
  
  // Selectors
  getTotalItems: () => number;
  getTotalPrice: () => number;
  getItemCount: (productId: string) => number;
}
```

---

## 4. Backend Components

### 4.1 Product Service (COMP-003)

**Purpose:** Manage product catalog and inventory

**Responsibilities:**
- Product CRUD operations
- Category management
- Inventory tracking
- Price management
- Product search and filtering
- Image management

**Interfaces:**

| Operation | Method | Endpoint | Auth |
|-----------|--------|----------|------|
| List Products | GET | /api/v1/products | Public |
| Get Product | GET | /api/v1/products/{slug} | Public |
| Create Product | POST | /api/v1/products | Admin |
| Update Product | PUT | /api/v1/products/{id} | Admin |
| Delete Product | DELETE | /api/v1/products/{id} | Admin |
| Search Products | GET | /api/v1/products/search | Public |
| Get Categories | GET | /api/v1/categories | Public |

**Data Model:**

```python
class ProductService:
    """
    Product business logic service.
    """
    
    def get_products(
        self,
        filters: ProductFilters,
        pagination: PaginationParams,
        sort: SortParams
    ) -> PaginatedResult[Product]:
        """
        Retrieve products with filtering and pagination.
        
        Args:
            filters: Category, price range, availability filters
            pagination: Limit and offset
            sort: Sort field and direction
            
        Returns:
            Paginated list of products
        """
        pass
    
    def get_product_by_slug(self, slug: str) -> Product:
        """
        Get single product by URL slug.
        
        Args:
            slug: Product URL slug
            
        Returns:
            Product details
            
        Raises:
            ProductNotFoundError: If product doesn't exist
        """
        pass
    
    def check_availability(
        self,
        product_id: str,
        quantity: int
    ) -> AvailabilityResult:
        """
        Check if product is available in requested quantity.
        
        Args:
            product_id: Product identifier
            quantity: Requested quantity
            
        Returns:
            Availability status and available quantity
        """
        pass
    
    def update_inventory(
        self,
        product_id: str,
        quantity_change: int,
        reason: str
    ) -> InventoryUpdateResult:
        """
        Update product inventory level.
        
        Args:
            product_id: Product identifier
            quantity_change: Positive or negative quantity change
            reason: Reason for inventory change
            
        Returns:
            Updated inventory status
        """
        pass
```

**Dependencies:**
- COMP-016 (PostgreSQL)
- COMP-017 (Redis)

### 4.2 Order Service (COMP-004)

**Purpose:** Order lifecycle management

**Responsibilities:**
- Order creation
- Order status management
- Order fulfillment workflow
- Return/refund processing
- Order history

**State Machine:**

```
draft → confirmed → processing → shipped → delivered
  ↓         ↓            ↓           ↓
cancelled cancelled    cancelled   returned
```

**Interfaces:**

| Operation | Method | Endpoint | Auth |
|-----------|--------|----------|------|
| Create Order | POST | /api/v1/orders | User |
| Get Order | GET | /api/v1/orders/{id} | User |
| List Orders | GET | /api/v1/orders | User |
| Cancel Order | PUT | /api/v1/orders/{id}/cancel | User |
| Update Status | PUT | /api/v1/orders/{id}/status | Admin |

**Events:**

| Event | Trigger | Subscribers |
|-------|---------|-------------|
| order.created | Order confirmed | PaymentService, NotificationService |
| order.paid | Payment received | FulfillmentService, NotificationService |
| order.shipped | Shipping created | Customer (SMS/Email), TrackingService |
| order.delivered | Delivery confirmed | NotificationService, LoyaltyService |
| order.cancelled | Order cancelled | PaymentService (refund), InventoryService |

### 4.3 Customer Service (COMP-005)

**Purpose:** Customer data and authentication

**Responsibilities:**
- Customer registration/login
- Profile management
- Address book
- Order history
- Preferences
- Phone-based identification

**Key Features:**

```python
class CustomerService:
    """
    Customer management service optimized for Bangladesh market.
    """
    
    def register_customer(
        self,
        phone: str,
        name: str,
        email: Optional[str] = None
    ) -> Customer:
        """
        Register new customer with phone number as primary identifier.
        
        In Bangladesh, phone number is more reliable than email.
        """
        pass
    
    def authenticate_by_phone(
        self,
        phone: str,
        otp: str
    ) -> AuthToken:
        """
        Authenticate customer using phone OTP.
        
        Preferred method for Bangladesh mobile-first market.
        """
        pass
    
    def find_or_create_by_phone(self, phone: str, name: str) -> Customer:
        """
        Find existing customer by phone or create new.
        
        Used during order import from marketplaces.
        """
        pass
```

### 4.4 Inventory Service (COMP-006)

**Purpose:** Real-time inventory management

**Responsibilities:**
- Stock level tracking
- Reserved stock management
- Multi-warehouse support
- Channel buffer allocation
- Low stock alerts

**Stock Calculation Formula:**

```
available_stock = on_hand_quantity
                  - reserved_quantity
                  - safety_stock
                  - channel_buffer

publish_stock = max(0, available_stock - min_publish_threshold)
```

**Events:**

| Event | Source | Action |
|-------|--------|--------|
| stock.reserved | Order confirmed | Reserve stock |
| stock.released | Order cancelled | Release reservation |
| stock.deducted | Delivery validated | Deduct from on-hand |
| stock.received | Purchase receipt | Add to on-hand |
| stock.adjusted | Manual adjustment | Update on-hand |

---

## 5. Integration Components

### 5.1 Rokomari Connector (COMP-008)

**Purpose:** Integrate with Rokomari.com marketplace

**Responsibilities:**
- Poll for new orders (15-min intervals)
- Push product catalog updates
- Sync inventory levels
- Update order statuses

**API Specification:**

```python
class RokomariConnector(BaseMarketplaceConnector):
    """
    Rokomari.com API integration.
    
    Authentication: Bearer Token
    Rate Limit: 100 requests/minute
    """
    
    BASE_URL = "https://api.rokomari.com/v2"
    
    def poll_orders(self, since: datetime) -> List[Order]:
        """
        Poll for new orders since last check.
        
        GET /orders?from_date={since}&status=pending
        """
        pass
    
    def update_stock(self, product_id: str, quantity: int) -> bool:
        """
        Update product stock level.
        
        PUT /products/{product_id}/stock
        {"stock": quantity, "available": quantity > 0}
        """
        pass
    
    def update_order_status(
        self,
        order_id: str,
        status: OrderStatus,
        tracking_number: Optional[str] = None
    ) -> bool:
        """
        Update order status on Rokomari.
        
        PUT /orders/{order_id}/status
        {"status": status.value, "tracking": tracking_number}
        """
        pass
```

**Error Handling:**

| Error Code | HTTP Status | Retry Strategy |
|------------|-------------|----------------|
| RATE_LIMIT | 429 | Exponential backoff |
| AUTH_ERROR | 401 | Refresh token, retry once |
| SERVER_ERROR | 5xx | Retry 3x with backoff |
| NOT_FOUND | 404 | Log and skip |

### 5.2 Foodpanda Connector (COMP-009)

**Purpose:** Integrate with Foodpanda quick commerce platform

**Responsibilities:**
- Receive real-time order webhooks
- Push menu availability updates
- Handle order acceptance/rejection
- Update preparation status

**Webhook Endpoints:**

| Event | Endpoint | Handler |
|-------|----------|---------|
| order.created | /webhook/foodpanda/order | handle_new_order |
| order.cancelled | /webhook/foodpanda/order | handle_cancelled_order |
| menu.sync | /webhook/foodpanda/menu | handle_menu_sync |

**Authentication:**
- HMAC-SHA256 signature verification
- Webhook secret key validation

### 5.3 Payment Gateways

#### bKash Gateway (COMP-012)

**Purpose:** Process bKash mobile wallet payments

**Flow:**

```
1. Create Payment → Get Payment URL
2. Redirect Customer → bKash App/Web
3. Customer Confirms → bKash Redirects Back
4. Validate Payment → Update Order Status
5. Send Confirmation SMS
```

**API Methods:**

```python
class bKashGateway:
    """
    bKash Payment Gateway Integration.
    """
    
    def create_payment(
        self,
        order_id: str,
        amount: Decimal,
        customer_phone: str
    ) -> PaymentIntent:
        """Create payment intent."""
        pass
    
    def execute_payment(self, payment_id: str) -> PaymentResult:
        """Execute confirmed payment."""
        pass
    
    def query_payment(self, payment_id: str) -> PaymentStatus:
        """Check payment status."""
        pass
    
    def refund_payment(
        self,
        payment_id: str,
        amount: Decimal,
        reason: str
    ) -> RefundResult:
        """Process refund."""
        pass
```

#### SSLCommerz Gateway (COMP-013)

**Purpose:** Aggregated payment gateway for multiple methods

**Supported Methods:**
- Credit/Debit Cards (Visa, Mastercard, Amex)
- Mobile Banking (bKash, Nagad, Rocket)
- Internet Banking
- EMI

### 5.4 Courier Services

#### Pathao Courier (COMP-014)

**Purpose:** Delivery integration with Pathao

**Features:**
- Parcel creation
- Pickup scheduling
- Real-time tracking
- COD reconciliation
- Proof of delivery

**API Methods:**

```python
class PathaoCourier:
    """
    Pathao Courier API integration.
    """
    
    def create_parcel(self, order: Order) -> ParcelInfo:
        """Create new delivery parcel."""
        pass
    
    def get_tracking(self, consignment_id: str) -> TrackingInfo:
        """Get delivery tracking status."""
        pass
    
    def update_webhook_url(self, url: str) -> bool:
        """Update webhook URL for status updates."""
        pass
```

---

## 6. Data Components

### 6.1 PostgreSQL Database (COMP-016)

**Purpose:** Primary relational data store

**Schema Overview:**

| Module | Tables | Records (Est.) |
|--------|--------|----------------|
| Core | res_users, res_partner | 1,000 |
| Product | product_template, product_product | 500 |
| Sales | sale_order, sale_order_line | 100,000/year |
| Inventory | stock_quant, stock_move | 500,000/year |
| E-commerce | ecommerce_channel, ecommerce_order | 50,000/year |

**Key Configuration:**

```sql
-- PostgreSQL Configuration for E-commerce
max_connections = 200
shared_buffers = 8GB
effective_cache_size = 24GB
work_mem = 64MB
maintenance_work_mem = 2GB
wal_buffers = 16MB
max_wal_size = 4GB
```

### 6.2 Redis Cache (COMP-017)

**Purpose:** Distributed caching and session storage

**Database Allocation:**

| DB | Purpose | TTL | Eviction |
|----|---------|-----|----------|
| 0 | User Sessions | 24h | LRU |
| 1 | Product Catalog | 1h | LRU |
| 2 | Inventory | 5min | LRU |
| 3 | Rate Limiting | 1min | - |
| 4 | Celery Queue | - | - |
| 5 | Guest Carts | 7d | LRU |

**Key Patterns:**

```
session:{session_id} → User session data
product:{product_id} → Cached product JSON
inventory:{product_id} → Stock quantity
cart:{session_id} → Guest cart data
ratelimit:{ip}:{endpoint} → Request count
```

---

## 7. Infrastructure Components

### 7.1 Celery Worker (COMP-018)

**Purpose:** Asynchronous task processing

**Task Queues:**

| Queue | Tasks | Priority |
|-------|-------|----------|
| default | General tasks | Normal |
| marketplace | Order imports | High |
| inventory | Stock sync | High |
| payment | Payment processing | Critical |
| notification | SMS/Email | Normal |
| reports | Report generation | Low |

**Scheduled Tasks:**

```python
# Celery Beat Schedule
beat_schedule = {
    'sync-rokomari-orders': {
        'task': 'marketplace.sync_rokomari',
        'schedule': crontab(minute='*/15'),
    },
    'sync-foodpanda-menu': {
        'task': 'marketplace.sync_foodpanda_menu',
        'schedule': crontab(minute='*/5'),
    },
    'sync-all-inventory': {
        'task': 'inventory.sync_all_channels',
        'schedule': crontab(minute='*/10'),
    },
    'cleanup-expired-carts': {
        'task': 'ecommerce.cleanup_carts',
        'schedule': crontab(hour=2, minute=0),
    },
}
```

### 7.2 Nginx Load Balancer (COMP-019)

**Purpose:** Traffic distribution and SSL termination

**Configuration:**

```nginx
upstream nextjs_app {
    least_conn;
    server 10.0.1.20:3000 max_fails=3 fail_timeout=30s;
    server 10.0.1.21:3000 max_fails=3 fail_timeout=30s;
}

upstream odoo_app {
    least_conn;
    server 10.0.2.10:8069 max_fails=3 fail_timeout=30s;
    server 10.0.2.11:8069 max_fails=3 fail_timeout=30s;
}

server {
    listen 443 ssl http2;
    server_name shop.smartdistributionbd.com;
    
    ssl_certificate /etc/ssl/certs/smartdistribution.crt;
    ssl_certificate_key /etc/ssl/private/smartdistribution.key;
    ssl_protocols TLSv1.3;
    
    location / {
        proxy_pass http://nextjs_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
    
    location /api/ {
        proxy_pass http://odoo_app;
        proxy_set_header Host $host;
    }
}
```

---

## 8. Component Interaction Matrix

### 8.1 Dependency Matrix

| Component | Depends On | Used By |
|-----------|------------|---------|
| COMP-001 | COMP-017 | - |
| COMP-003 | COMP-016, COMP-017 | COMP-001, COMP-004 |
| COMP-004 | COMP-003, COMP-006, COMP-016 | COMP-001, COMP-008 |
| COMP-006 | COMP-016, COMP-017 | COMP-004, COMP-008-011 |
| COMP-008 | COMP-004, COMP-006 | - |
| COMP-012 | COMP-004, COMP-016 | - |

### 8.2 Data Flow Matrix

| From | To | Data | Frequency |
|------|----|----|-----------|
| COMP-001 | COMP-004 | Orders | Real-time |
| COMP-008-011 | COMP-004 | Orders | 5-15 min |
| COMP-004 | COMP-012-013 | Payment requests | Real-time |
| COMP-006 | COMP-008-011 | Inventory updates | 5-15 min |
| COMP-004 | COMP-014-015 | Delivery requests | Real-time |

---

## 9. Appendices

### 9.1 Component Version Matrix

| Component | Current Version | Latest Compatible | Upgrade Path |
|-----------|-----------------|-------------------|--------------|
| Next.js | 14.2 | 14.x | Patch updates |
| React | 18.3 | 18.x | Minor updates |
| Odoo | 19.0 | 19.x | Community updates |
| PostgreSQL | 15.6 | 15.x | Patch updates |
| Redis | 7.2 | 7.x | Patch updates |

### 9.2 Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |

---

**End of Document**
