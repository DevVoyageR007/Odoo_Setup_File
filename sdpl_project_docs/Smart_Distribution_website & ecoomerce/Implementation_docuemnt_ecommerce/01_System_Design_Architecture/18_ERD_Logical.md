# ERD Logical

**Document ID:** SD-018  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Logical Entity Relationship Diagram

### 1.1 Customer Domain

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           CUSTOMER DOMAIN                                                   │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  ┌────────────────────┐         ┌────────────────────┐         ┌────────────────────┐
  │    customers       │         │  customer_addresses│         │   wishlist_items   │
  ├────────────────────┤         ├────────────────────┤         ├────────────────────┤
  │ PK id: BIGINT      │◄───┐    │ PK id: BIGINT      │    ┌───►│ PK id: BIGINT      │
  │    email: VARCHAR  │    │    │ FK customer_id:BIG│────┘    │ FK customer_id:BIG │
  │    password_hash   │    │    │    type: VARCHAR   │         │ FK product_id: BIG │
  │    first_name      │    │    │    name: VARCHAR   │         │    added_at        │
  │    last_name       │    │    │    phone: VARCHAR  │         └────────────────────┘
  │    phone: VARCHAR  │    │    │    address_line1   │
  │    is_verified     │    │    │    address_line2   │
  │    created_at      │    │    │    city: VARCHAR   │
  │    updated_at      │    │    │    district        │
  └────────────────────┘    │    │    postal_code     │
                            │    │    is_default      │
                            │    └────────────────────┘
                            │
                            │    ┌────────────────────┐
                            └───►│  customer_groups   │
                                 ├────────────────────┤
                                 │ PK id: BIGINT      │
                                 │    name: VARCHAR   │
                                 │    discount_percent│
                                 └────────────────────┘
```

### 1.2 Product Domain

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PRODUCT DOMAIN                                                    │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  ┌────────────────────┐         ┌────────────────────┐         ┌────────────────────┐
  │    products        │◄────────┤ product_categories │         │  product_images    │
  ├────────────────────┤    1:M  ├────────────────────┤         ├────────────────────┤
  │ PK id: BIGINT      │         │ PK id: BIGINT      │         │ PK id: BIGINT      │
  │    sku: VARCHAR    │         │ FK product_id: BIG │         │ FK product_id: BIG │
  │    name: VARCHAR   │         │ FK category_id:BIG │         │    url: VARCHAR    │
  │    slug: VARCHAR   │         │    is_primary      │         │    alt_text        │
  │    description     │         └────────────────────┘         │    sort_order      │
  │    base_price      │                                        │    is_primary      │
  │    sale_price      │                                        └────────────────────┘
  │    cost_price      │
  │    stock_qty       │         ┌────────────────────┐         ┌────────────────────┐
  │    weight          │         │    categories      │         │ product_attributes │
  │    is_published    │◄───────┤├────────────────────┤         ├────────────────────┤
  │    is_featured     │    M:1  ││ PK id: BIGINT      │         │ PK id: BIGINT      │
  │    seo_title       │         ││    name: VARCHAR   │         │ FK product_id: BIG │
  │    created_at      │         ││    slug: VARCHAR   │         │ FK attr_id: BIGINT │
  │    updated_at      │         ││    description     │         │    value: VARCHAR  │
  └────────────────────┘         ││    parent_id: BIG  │◄────────┤    display_order   │
                                 ││    path: VARCHAR   │    M:1  └────────────────────┘
                                 │└────────────────────┘
                                 │
                                 │    ┌────────────────────┐
                                 └───►│   attributes       │
                                      ├────────────────────┤
                                      │ PK id: BIGINT      │
                                      │    name: VARCHAR   │
                                      │    code: VARCHAR   │
                                      │    type: VARCHAR   │
                                      │    is_filterable   │
                                      └────────────────────┘
```

### 1.3 Order Domain

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           ORDER DOMAIN                                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  ┌────────────────────┐         ┌────────────────────┐         ┌────────────────────┐
  │      orders        │◄────────┤    order_lines     │         │   order_status_hist│
  ├────────────────────┤    1:M  ├────────────────────┤         ├────────────────────┤
  │ PK id: BIGINT      │         │ PK id: BIGINT      │         │ PK id: BIGINT      │
  │    order_number    │         │ FK order_id: BIG   │         │ FK order_id: BIG   │
  │ FK customer_id:BIG │         │ FK product_id: BIG │         │    status: VARCHAR │
  │    status: VARCHAR │         │    product_name    │         │    notes: TEXT     │
  │    payment_status  │         │    product_sku     │         │    created_by      │
  │    fulfillment_st  │         │    quantity: INT   │         │    created_at      │
  │    currency        │         │    unit_price      │         └────────────────────┘
  │    subtotal        │         │    line_total      │
  │    discount_total  │         │    attributes:JSON │         ┌────────────────────┐
  │    shipping_cost   │         └────────────────────┘         │   order_notes      │
  │    tax_total       │                                        ├────────────────────┤
  │    grand_total     │                                        │ PK id: BIGINT      │
  │    payment_method  │                                        │ FK order_id: BIG   │
  │    shipping_addr:JS│                                        │    note: TEXT      │
  │    billing_addr:JS │                                        │    is_customer_note│
  │    source: VARCHAR │                                        │    created_by      │
  │    created_at      │                                        │    created_at      │
  └────────────────────┘                                        └────────────────────┘
```

### 1.4 Payment Domain

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PAYMENT DOMAIN                                                    │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  ┌────────────────────┐         ┌────────────────────┐         ┌────────────────────┐
  │     payments       │         │  payment_refunds   │         │ payment_methods    │
  ├────────────────────┤         ├────────────────────┤         ├────────────────────┤
  │ PK id: BIGINT      │◄───┐    │ PK id: BIGINT      │         │ PK id: BIGINT      │
  │ FK order_id: BIG   │    └───┤│ FK payment_id: BIG │         │    code: VARCHAR   │
  │    amount          │    1:M  │    amount          │         │    name: VARCHAR   │
  │    currency        │         │    reason: TEXT    │         │    is_active       │
  │    method: VARCHAR │         │    status          │         │    config: JSON    │
  │    gateway: VARCHAR│         │    created_at      │         └────────────────────┘
  │    transaction_id  │         └────────────────────┘
  │    status: VARCHAR │
  │    paid_at         │
  │    created_at      │
  └────────────────────┘
```

### 1.5 Inventory Domain

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           INVENTORY DOMAIN                                                  │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  ┌────────────────────┐         ┌────────────────────┐         ┌────────────────────┐
  │   stock_quant      │         │    stock_moves     │         │   warehouses       │
  ├────────────────────┤         ├────────────────────┤         ├────────────────────┤
  │ PK id: BIGINT      │         │ PK id: BIGINT      │         │ PK id: BIGINT      │
  │ FK product_id:BIG  │         │ FK product_id: BIG │         │    code: VARCHAR   │
  │ FK warehouse_id:BIG│◄────────│ FK warehouse_id:BIG│◄────────│    name: VARCHAR   │
  │ FK location_id:BIG │    M:1  │    reference_type  │    M:1  │    address: JSON   │
  │    quantity: INT   │         │    reference_id    │         │    is_active       │
  │    reserved: INT   │         │    quantity: INT   │         └────────────────────┘
  │    lot_number      │         │    move_type       │
  │    expiry_date     │         │    source_loc_id   │         ┌────────────────────┐
  │    updated_at      │         │    dest_loc_id     │         │   locations        │
  └────────────────────┘         │    created_at      │         ├────────────────────┤
                                 └────────────────────┘         │ PK id: BIGINT      │
                                                               │ FK warehouse_id:BIG│
                                                               │    name: VARCHAR   │
                                                               │    code: VARCHAR   │
                                                               │    location_type   │
                                                               └────────────────────┘
```

### 1.6 Shipment Domain

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           SHIPMENT DOMAIN                                                   │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  ┌────────────────────┐         ┌────────────────────┐         ┌────────────────────┐
  │    shipments       │         │ shipment_packages  │         │  tracking_events   │
  ├────────────────────┤         ├────────────────────┤         ├────────────────────┤
  │ PK id: BIGINT      │◄────────│ PK id: BIGINT      │         │ PK id: BIGINT      │
  │ FK order_id: BIG   │    1:M  │ FK shipment_id:BIG │         │ FK shipment_id:BIG │
  │    courier: VARCHAR│         │    package_number  │         │    status: VARCHAR │
  │    tracking_number │         │    weight          │         │    location        │
  │    status: VARCHAR │         │    dimensions      │         │    description     │
  │    shipped_at      │         │    items_count     │         │    event_time      │
  │    delivered_at    │         └────────────────────┘         │    created_at      │
  │    shipping_cost   │                                        └────────────────────┘
  └────────────────────┘
```

## 2. Attribute Specifications

### 2.1 Common Data Types

| Data Type | PostgreSQL Type | Description |
|-----------|-----------------|-------------|
| ID | BIGINT | Auto-increment primary key |
| String | VARCHAR(n) | Variable-length string |
| Text | TEXT | Unlimited length text |
| Integer | INTEGER | Whole numbers |
| Decimal | DECIMAL(p,s) | Precise decimal numbers |
| Boolean | BOOLEAN | True/False values |
| DateTime | TIMESTAMP WITH TIME ZONE | Date and time with timezone |
| JSON | JSONB | Binary JSON storage |
| Enum | VARCHAR with CHECK | Enumerated values |

### 2.2 Standard Fields

All tables include these audit fields:
- `created_at`: TIMESTAMP WITH TIME ZONE DEFAULT NOW()
- `updated_at`: TIMESTAMP WITH TIME ZONE DEFAULT NOW()
- `created_by`: BIGINT (optional)
- `updated_by`: BIGINT (optional)

## 3. Appendix

### 3.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of ERD Logical*
