# Class Diagrams - Key Modules

**Document ID:** SD-014  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Domain Model Overview

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              DOMAIN MODEL CLASS DIAGRAM                                     │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────┐         ┌─────────────────────┐         ┌─────────────────────┐
│    Customer         │         │      Order          │         │     Product         │
├─────────────────────┤         ├─────────────────────┤         ├─────────────────────┤
│ - id: UUID          │1      * │ - id: UUID          │*      1 │ - id: UUID          │
│ - name: String      │◄───────►│ - orderNumber: String│◄──────►│ - sku: String       │
│ - email: String     │         │ - status: OrderStatus│        │ - name: String      │
│ - phone: String     │         │ - totalAmount: Money │        │ - price: Money      │
│ - address: Address  │         │ - createdAt: DateTime│        │ - stockQty: Integer │
├─────────────────────┤         │ - paidAt: DateTime   │        ├─────────────────────┤
│ + placeOrder()      │         ├─────────────────────┤        │ + checkStock()      │
│ + addAddress()      │         │ + confirm()         │        │ + updateStock()     │
└─────────────────────┘         │ + cancel()          │        │ + getPrice()        │
                                │ + ship()            │        └─────────────────────┘
                                └─────────────────────┘
                                         │
                                         │1
                                         ▼
                                ┌─────────────────────┐
                                │   OrderLineItem     │
                                ├─────────────────────┤
                                │ - id: UUID          │
                                │ - quantity: Integer │
                                │ - unitPrice: Money  │
                                │ - subtotal: Money   │
                                ├─────────────────────┤
                                │ + calculateSubtotal()│
                                └─────────────────────┘
```

## 2. Product Catalog Module

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PRODUCT CATALOG MODULE                                            │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│     <<interface>>            │
│     ProductRepository        │
├──────────────────────────────┤
│ + findById(id): Product      │
│ + findAll(filters): List     │
│ + save(product): Product     │
│ + delete(id): void           │
└──────────────┬───────────────┘
               │
               ▼ implements
┌──────────────────────────────┐
│    OdooProductRepository     │
├──────────────────────────────┤
│ - odooClient: OdooClient     │
│ - cache: RedisCache          │
├──────────────────────────────┤
│ + findById(id): Product      │
│ + findAll(filters): List     │
│ + save(product): Product     │
│ + delete(id): void           │
│ - mapToDomain(record): Product│
└──────────────────────────────┘
               │
               ▼ uses
┌──────────────────────────────┐
│         Product              │
├──────────────────────────────┤
│ - id: String                 │
│ - sku: String                │
│ - name: String               │
│ - description: String        │
│ - price: Money               │
│ - compareAtPrice: Money      │
│ - images: List<Image>        │
│ - category: Category         │
│ - attributes: List<Attribute>│
│ - inventory: Inventory       │
│ - seo: SEOInfo               │
│ - isPublished: Boolean       │
├──────────────────────────────┤
│ + isAvailable(): Boolean     │
│ + getDiscountPercent(): Float│
│ + getPrimaryImage(): Image   │
│ + toDTO(): ProductDTO        │
└──────────────────────────────┘

┌──────────────────────────────┐         ┌──────────────────────────────┐
│         Category             │◄───────►│         Image                │
├──────────────────────────────┤    1  * ├──────────────────────────────┤
│ - id: String                 │         │ - id: String                 │
│ - name: String               │         │ - url: String                │
│ - slug: String               │         │ - altText: String            │
│ - description: String        │         │ - position: Integer          │
│ - parent: Category           │         │ - isPrimary: Boolean         │
│ - children: List<Category>   │         ├──────────────────────────────┤
├──────────────────────────────┤         │ + getOptimizedUrl(size): String
│ + getBreadcrumb(): List      │         └──────────────────────────────┘
│ + getProductCount(): Integer │
└──────────────────────────────┘

┌──────────────────────────────┐
│       Inventory              │
├──────────────────────────────┤
│ - quantity: Integer          │
│ - reserved: Integer          │
│ - available: Integer         │
│ - lowStockThreshold: Integer │
├──────────────────────────────┤
│ + isAvailable(qty): Boolean  │
│ + isLowStock(): Boolean      │
│ + reserve(qty): Boolean      │
│ + release(qty): void         │
│ + deduct(qty): void          │
└──────────────────────────────┘
```

## 3. Shopping Cart Module

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           SHOPPING CART MODULE                                              │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│         CartService          │
├──────────────────────────────┤
│ - cartRepository: CartRepository │
│ - productService: ProductService │
│ - pricingService: PricingService │
├──────────────────────────────┤
│ + getCart(customerId): Cart  │
│ + addItem(cartId, item): Cart│
│ + updateItem(cartId, item): Cart│
│ + removeItem(cartId, itemId): Cart│
│ + applyCoupon(cartId, code): Cart│
│ + clearCart(cartId): void    │
│ + mergeCarts(guestCartId, customerCartId): Cart│
└──────────────┬───────────────┘
               │
               ▼ uses
┌──────────────────────────────┐
│          Cart                │
├──────────────────────────────┤
│ - id: String                 │
│ - customerId: String         │
│ - items: List<CartItem>      │
│ - couponCode: String         │
│ - subtotal: Money            │
│ - discount: Money            │
│ - shipping: Money            │
│ - tax: Money                 │
│ - total: Money               │
│ - createdAt: DateTime        │
│ - updatedAt: DateTime        │
├──────────────────────────────┤
│ + addItem(item): void        │
│ + updateItem(itemId, qty): void│
│ + removeItem(itemId): void   │
│ + applyCoupon(code): Boolean │
│ + removeCoupon(): void       │
│ + calculateTotals(): void    │
│ + toOrder(): Order           │
│ + isEmpty(): Boolean         │
└──────────────────────────────┘
               │
               │1 contains *
               ▼
┌──────────────────────────────┐
│        CartItem              │
├──────────────────────────────┤
│ - id: String                 │
│ - productId: String          │
│ - productName: String        │
│ - productImage: String       │
│ - quantity: Integer          │
│ - unitPrice: Money           │
│ - originalPrice: Money       │
│ - subtotal: Money            │
│ - attributes: Map            │
├──────────────────────────────┤
│ + updateQuantity(qty): void  │
│ + calculateSubtotal(): void  │
│ + isValid(): Boolean         │
└──────────────────────────────┘

┌──────────────────────────────┐
│      CartRepository          │
├──────────────────────────────┤
│ + findById(id): Cart         │
│ + findByCustomerId(id): Cart │
│ + save(cart): Cart           │
│ + delete(id): void           │
│ + expireOldCarts(days): void │
└──────────────────────────────┘
```

## 4. Order Management Module

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           ORDER MANAGEMENT MODULE                                           │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│       OrderService           │
├──────────────────────────────┤
│ - orderRepository: OrderRepository │
│ - inventoryService: InventoryService │
│ - paymentService: PaymentService │
│ - notificationService: NotificationService │
├──────────────────────────────┤
│ + createOrder(cart): Order   │
│ + confirmOrder(orderId): Order│
│ + cancelOrder(orderId): Order│
│ + processPayment(orderId, paymentMethod): PaymentResult│
│ + fulfillOrder(orderId): Order│
│ + getOrderHistory(customerId): List<Order>│
│ + trackOrder(orderId): TrackingInfo│
└──────────────┬───────────────┘
               │
               ▼ uses
┌──────────────────────────────┐
│          Order               │
├──────────────────────────────┤
│ - id: String                 │
│ - orderNumber: String        │
│ - customerId: String         │
│ - customerEmail: String      │
│ - customerPhone: String      │
│ - status: OrderStatus        │
│ - paymentStatus: PaymentStatus│
│ - shippingAddress: Address   │
│ - billingAddress: Address    │
│ - lineItems: List<OrderLine> │
│ - subtotal: Money            │
│ - shippingCost: Money        │
│ - tax: Money                 │
│ - discount: Money            │
│ - total: Money               │
│ - notes: String              │
│ - createdAt: DateTime        │
│ - updatedAt: DateTime        │
├──────────────────────────────┤
│ + confirm(): void            │
│ + cancel(reason): void       │
│ + markPaid(): void           │
│ + ship(trackingInfo): void   │
│ + deliver(): void            │
│ + refund(amount): void       │
│ + calculateTotals(): void    │
│ + canCancel(): Boolean       │
└──────────────────────────────┘

┌──────────────────────────────┐         ┌──────────────────────────────┐
│        OrderLine             │         │       Address                │
├──────────────────────────────┤         ├──────────────────────────────┤
│ - id: String                 │         │ - name: String               │
│ - productId: String          │         │ - phone: String              │
│ - productName: String        │         │ - addressLine1: String       │
│ - productImage: String       │         │ - addressLine2: String       │
│ - quantity: Integer          │         │ - city: String               │
│ - unitPrice: Money           │         │ - district: String           │
│ - total: Money               │         │ - postalCode: String         │
│ - attributes: Map            │         │ - country: String            │
└──────────────────────────────┘         │ - instructions: String       │
                                         └──────────────────────────────┘

┌──────────────────────────────┐
│      OrderStatus             │
│      <<enumeration>>         │
├──────────────────────────────┤
│ PENDING_PAYMENT              │
│ PAYMENT_CONFIRMED            │
│ PROCESSING                   │
│ PACKED                       │
│ SHIPPED                      │
│ DELIVERED                    │
│ CANCELLED                    │
│ REFUNDED                     │
└──────────────────────────────┘
```

## 5. Payment Module

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PAYMENT MODULE                                                    │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│    <<interface>>             │
│    PaymentGateway            │
├──────────────────────────────┤
│ + initialize(order): PaymentSession │
│ + verify(paymentId): PaymentStatus │
│ + refund(transactionId, amount): RefundResult │
│ + handleWebhook(payload): WebhookResult │
└──────────────┬───────────────┘
               │
    ┌──────────┴──────────┬──────────┐
    │                     │          │
    ▼ implements          ▼ implements ▼ implements
┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
│  BkashGateway    │ │  NagadGateway    │ │ SSLCommerzGateway│
├──────────────────┤ ├──────────────────┤ ├──────────────────┤
│ - appKey: String │ │ - merchantId: String│ - storeId: String│
│ - appSecret: String│ - apiSecret: String│ - storePass: String│
│ - baseUrl: String│ │ - baseUrl: String│ │ - baseUrl: String│
├──────────────────┤ ├──────────────────┤ ├──────────────────┤
│ + initialize()   │ │ + initialize()   │ │ + initialize()   │
│ + verify()       │ │ + verify()       │ │ + verify()       │
│ + refund()       │ │ + refund()       │ │ + refund()       │
└──────────────────┘ └──────────────────┘ └──────────────────┘

┌──────────────────────────────┐
│       PaymentService         │
├──────────────────────────────┤
│ - gateways: Map<String, PaymentGateway> │
│ - transactionRepository: TransactionRepository │
├──────────────────────────────┤
│ + processPayment(orderId, method): PaymentResult │
│ + verifyPayment(paymentId): VerificationResult │
│ + refund(orderId, amount): RefundResult │
│ + getPaymentMethods(): List<PaymentMethod> │
│ + handleWebhook(gateway, payload): void │
└──────────────────────────────┘
```

## 6. Appendix

### 6.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Class Diagrams*
