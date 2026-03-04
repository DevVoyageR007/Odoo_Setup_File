# OpenAPI/Swagger Specification

## Smart Distribution E-Commerce API

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**OpenAPI Version:** 3.0.3

---

## Overview

This document contains the complete OpenAPI 3.0 specification for the Smart Distribution E-Commerce platform. This specification can be used with Swagger UI, Postman, and other API tools for testing and documentation.

---

## OpenAPI YAML Specification

```yaml
openapi: 3.0.3
info:
  title: Smart Distribution E-Commerce API
  description: |
    RESTful API for Smart Distribution D2C E-Commerce Platform.
    
    ## Features
    - Product catalog management
    - Order processing
    - Payment integration (bKash, Nagad, SSLCommerz)
    - Multi-channel marketplace integration
    - Real-time inventory synchronization
    - Shipping and logistics
    
    ## Authentication
    This API uses OAuth 2.0 and API Key authentication.
  version: 1.0.0
  contact:
    name: Smart Distribution Technical Support
    email: tech-support@smartdistributionbd.com
    url: https://smartdistributionbd.com/support
  license:
    name: Proprietary
    
servers:
  - url: https://api.smartdistributionbd.com/v1
    description: Production server
  - url: https://api-staging.smartdistributionbd.com/v1
    description: Staging server
  - url: https://api-dev.smartdistributionbd.com/v1
    description: Development server

security:
  - bearerAuth: []
  - apiKeyAuth: []

paths:
  # ============== AUTHENTICATION ==============
  /auth/register:
    post:
      summary: Register new customer
      tags:
        - Authentication
      security: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RegisterRequest'
      responses:
        '201':
          description: Registration successful
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AuthResponse'
        '400':
          $ref: '#/components/responses/BadRequest'
          
  /auth/login:
    post:
      summary: Customer login
      tags:
        - Authentication
      security: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LoginRequest'
      responses:
        '200':
          description: Login successful
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AuthResponse'
        '401':
          $ref: '#/components/responses/Unauthorized'
          
  /auth/phone-otp:
    post:
      summary: Request phone OTP
      tags:
        - Authentication
      security: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - phone
              properties:
                phone:
                  type: string
                  example: "+8801712345678"
      responses:
        '200':
          description: OTP sent successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  message:
                    type: string

  # ============== PRODUCTS ==============
  /products:
    get:
      summary: List all products
      tags:
        - Products
      security: []
      parameters:
        - $ref: '#/components/parameters/PageParam'
        - $ref: '#/components/parameters/PerPageParam'
        - $ref: '#/components/parameters/CategoryFilter'
        - $ref: '#/components/parameters/PriceMinFilter'
        - $ref: '#/components/parameters/PriceMaxFilter'
        - $ref: '#/components/parameters/SortParam'
      responses:
        '200':
          description: Products list
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProductListResponse'
                
  /products/{id}:
    get:
      summary: Get product details
      tags:
        - Products
      security: []
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        '200':
          description: Product details
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProductResponse'
        '404':
          $ref: '#/components/responses/NotFound'

  /products/search:
    get:
      summary: Search products
      tags:
        - Products
      security: []
      parameters:
        - name: q
          in: query
          required: true
          description: Search query
          schema:
            type: string
        - $ref: '#/components/parameters/PageParam'
        - $ref: '#/components/parameters/PerPageParam'
      responses:
        '200':
          description: Search results
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProductListResponse'

  # ============== CATEGORIES ==============
  /categories:
    get:
      summary: List all categories
      tags:
        - Categories
      security: []
      responses:
        '200':
          description: Categories list
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Category'

  /categories/{id}/products:
    get:
      summary: Get products by category
      tags:
        - Categories
      security: []
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
        - $ref: '#/components/parameters/PageParam'
        - $ref: '#/components/parameters/PerPageParam'
      responses:
        '200':
          description: Products in category
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProductListResponse'

  # ============== ORDERS ==============
  /orders:
    get:
      summary: List customer orders
      tags:
        - Orders
      parameters:
        - $ref: '#/components/parameters/PageParam'
        - $ref: '#/components/parameters/PerPageParam'
        - name: status
          in: query
          schema:
            type: string
            enum: [pending, processing, shipped, delivered, cancelled]
      responses:
        '200':
          description: Orders list
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Order'
                  pagination:
                    $ref: '#/components/schemas/Pagination'
                    
    post:
      summary: Create new order
      tags:
        - Orders
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateOrderRequest'
      responses:
        '201':
          description: Order created
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    $ref: '#/components/schemas/Order'
        '422':
          $ref: '#/components/responses/ValidationError'

  /orders/{id}:
    get:
      summary: Get order details
      tags:
        - Orders
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Order details
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OrderResponse'
        '404':
          $ref: '#/components/responses/NotFound'

  /orders/{id}/cancel:
    post:
      summary: Cancel order
      tags:
        - Orders
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                reason:
                  type: string
      responses:
        '200':
          description: Order cancelled
        '400':
          description: Cannot cancel order

  /orders/{id}/tracking:
    get:
      summary: Track order
      tags:
        - Orders
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Tracking information
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TrackingResponse'

  # ============== CART ==============
  /cart:
    get:
      summary: Get current cart
      tags:
        - Cart
      responses:
        '200':
          description: Cart contents
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CartResponse'
                
  /cart/items:
    post:
      summary: Add item to cart
      tags:
        - Cart
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CartItemRequest'
      responses:
        '200':
          description: Item added
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CartResponse'

  /cart/items/{id}:
    put:
      summary: Update cart item
      tags:
        - Cart
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                quantity:
                  type: integer
                  minimum: 0
      responses:
        '200':
          description: Item updated
          
    delete:
      summary: Remove cart item
      tags:
        - Cart
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        '204':
          description: Item removed

  # ============== PAYMENTS ==============
  /payments/initiate:
    post:
      summary: Initiate payment
      tags:
        - Payments
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PaymentInitiateRequest'
      responses:
        '200':
          description: Payment initiated
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: object
                    properties:
                      payment_id:
                        type: string
                      gateway_url:
                        type: string
                      amount:
                        type: number
                      currency:
                        type: string

  /payments/{id}/status:
    get:
      summary: Check payment status
      tags:
        - Payments
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Payment status
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaymentStatus'

  # ============== SHIPPING ==============
  /shipping/calculate:
    post:
      summary: Calculate shipping cost
      tags:
        - Shipping
      security: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ShippingCalculateRequest'
      responses:
        '200':
          description: Shipping calculation
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: object
                    properties:
                      shipping_cost:
                        type: number
                      currency:
                        type: string
                      estimated_days:
                        type: integer
                      carrier:
                        type: string

  /shipping/track/{tracking_number}:
    get:
      summary: Track shipment
      tags:
        - Shipping
      security: []
      parameters:
        - name: tracking_number
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Tracking information
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TrackingResponse'

  # ============== ACCOUNT ==============
  /account/profile:
    get:
      summary: Get customer profile
      tags:
        - Account
      responses:
        '200':
          description: Customer profile
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Customer'
                
    put:
      summary: Update profile
      tags:
        - Account
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateProfileRequest'
      responses:
        '200':
          description: Profile updated

  /account/addresses:
    get:
      summary: List addresses
      tags:
        - Account
      responses:
        '200':
          description: Addresses list
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Address'
                      
    post:
      summary: Add address
      tags:
        - Account
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AddressRequest'
      responses:
        '201':
          description: Address created

  /account/orders:
    get:
      summary: Get order history
      tags:
        - Account
      parameters:
        - $ref: '#/components/parameters/PageParam'
        - $ref: '#/components/parameters/PerPageParam'
      responses:
        '200':
          description: Order history
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Order'

  # ============== WEBHOOKS ==============
  /webhooks:
    get:
      summary: List webhooks
      tags:
        - Webhooks
      responses:
        '200':
          description: Webhooks list
          
    post:
      summary: Register webhook
      tags:
        - Webhooks
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/WebhookRequest'
      responses:
        '201':
          description: Webhook registered

components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
      description: OAuth 2.0 Bearer token
      
    apiKeyAuth:
      type: apiKey
      in: header
      name: X-API-Key
      description: API key for server-to-server authentication

  schemas:
    # ============== AUTHENTICATION SCHEMAS ==============
    RegisterRequest:
      type: object
      required:
        - email
        - password
        - name
        - phone
      properties:
        email:
          type: string
          format: email
          example: "customer@example.com"
        password:
          type: string
          format: password
          minLength: 8
          example: "SecurePass123!"
        name:
          type: string
          example: "John Doe"
        phone:
          type: string
          example: "+8801712345678"
        
    LoginRequest:
      type: object
      required:
        - email
        - password
      properties:
        email:
          type: string
          format: email
          example: "customer@example.com"
        password:
          type: string
          format: password
          example: "SecurePass123!"
          
    AuthResponse:
      type: object
      properties:
        success:
          type: boolean
        data:
          type: object
          properties:
            user:
              $ref: '#/components/schemas/Customer'
            access_token:
              type: string
              example: "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9..."
            token_type:
              type: string
              example: "Bearer"
            expires_in:
              type: integer
              example: 3600
            refresh_token:
              type: string
              example: "def50200a4c8d3b2e9f1..."

    # ============== CUSTOMER SCHEMAS ==============
    Customer:
      type: object
      properties:
        id:
          type: integer
          example: 123
        name:
          type: string
          example: "John Doe"
        email:
          type: string
          format: email
          example: "customer@example.com"
        phone:
          type: string
          example: "+8801712345678"
        avatar:
          type: string
          format: uri
          example: "https://cdn.smartdistributionbd.com/avatars/123.jpg"
        created_at:
          type: string
          format: date-time
          example: "2026-01-15T10:30:00+06:00"
          
    UpdateProfileRequest:
      type: object
      properties:
        name:
          type: string
          example: "John Doe"
        phone:
          type: string
          example: "+8801712345678"

    # ============== PRODUCT SCHEMAS ==============
    Product:
      type: object
      properties:
        id:
          type: integer
          example: 456
        name:
          type: string
          example: "Nannys Baby Diapers Size 4"
        slug:
          type: string
          example: "nannys-baby-diapers-size-4"
        sku:
          type: string
          example: "NAN-DBL-S4-50"
        description:
          type: string
          example: "Premium quality baby diapers with super absorbent core"
        short_description:
          type: string
          example: "Super soft diapers for babies 9-14kg"
        price:
          type: number
          format: decimal
          example: 850.00
        list_price:
          type: number
          format: decimal
          example: 950.00
        discount_percentage:
          type: number
          example: 10.5
        currency:
          type: string
          example: "BDT"
        stock_quantity:
          type: integer
          example: 150
        stock_status:
          type: string
          enum: [in_stock, out_of_stock, low_stock]
          example: "in_stock"
        images:
          type: array
          items:
            type: object
            properties:
              url:
                type: string
                format: uri
              alt:
                type: string
        categories:
          type: array
          items:
            $ref: '#/components/schemas/Category'
        brand:
          type: object
          properties:
            id:
              type: integer
            name:
              type: string
            logo:
              type: string
        rating:
          type: number
          minimum: 0
          maximum: 5
          example: 4.5
        review_count:
          type: integer
          example: 128
        attributes:
          type: array
          items:
            type: object
            properties:
              name:
                type: string
              value:
                type: string
        is_featured:
          type: boolean
          example: true
        is_new:
          type: boolean
          example: false
        created_at:
          type: string
          format: date-time

    ProductResponse:
      type: object
      properties:
        success:
          type: boolean
        data:
          $ref: '#/components/schemas/Product'

    ProductListResponse:
      type: object
      properties:
        success:
          type: boolean
        data:
          type: array
          items:
            $ref: '#/components/schemas/Product'
        pagination:
          $ref: '#/components/schemas/Pagination'
        filters:
          type: object

    # ============== CATEGORY SCHEMAS ==============
    Category:
      type: object
      properties:
        id:
          type: integer
          example: 1
        name:
          type: string
          example: "Baby Care"
        slug:
          type: string
          example: "baby-care"
        description:
          type: string
        image:
          type: string
          format: uri
        parent_id:
          type: integer
          nullable: true
        children:
          type: array
          items:
            $ref: '#/components/schemas/Category'
        product_count:
          type: integer
          example: 67

    # ============== ORDER SCHEMAS ==============
    Order:
      type: object
      properties:
        id:
          type: string
          example: "SO-2026-000123"
        order_number:
          type: string
          example: "SD-20260208-1234"
        customer:
          $ref: '#/components/schemas/Customer'
        status:
          type: string
          enum: [pending, confirmed, processing, shipped, delivered, cancelled, refunded]
          example: "confirmed"
        payment_status:
          type: string
          enum: [pending, paid, failed, refunded, partially_refunded]
          example: "paid"
        shipping_status:
          type: string
          enum: [pending, processing, shipped, in_transit, out_for_delivery, delivered]
          example: "processing"
        items:
          type: array
          items:
            $ref: '#/components/schemas/OrderItem'
        subtotal:
          type: number
          example: 1700.00
        shipping_cost:
          type: number
          example: 60.00
        discount:
          type: number
          example: 100.00
        tax:
          type: number
          example: 255.00
        total:
          type: number
          example: 1915.00
        currency:
          type: string
          example: "BDT"
        shipping_address:
          $ref: '#/components/schemas/Address'
        billing_address:
          $ref: '#/components/schemas/Address'
        payment_method:
          type: string
          example: "bkash"
        tracking_number:
          type: string
          example: "PATHAO123456"
        notes:
          type: string
        created_at:
          type: string
          format: date-time
        updated_at:
          type: string
          format: date-time

    OrderItem:
      type: object
      properties:
        id:
          type: integer
        product:
          $ref: '#/components/schemas/Product'
        quantity:
          type: integer
          example: 2
        unit_price:
          type: number
          example: 850.00
        total_price:
          type: number
          example: 1700.00

    CreateOrderRequest:
      type: object
      required:
        - items
        - shipping_address
        - payment_method
      properties:
        items:
          type: array
          items:
            type: object
            required:
              - product_id
              - quantity
            properties:
              product_id:
                type: integer
              quantity:
                type: integer
                minimum: 1
        shipping_address:
          $ref: '#/components/schemas/AddressRequest'
        billing_address:
          $ref: '#/components/schemas/AddressRequest'
        payment_method:
          type: string
          enum: [bkash, nagad, sslcommerz, cod, card]
        coupon_code:
          type: string
        notes:
          type: string

    OrderResponse:
      type: object
      properties:
        success:
          type: boolean
        data:
          $ref: '#/components/schemas/Order'

    # ============== CART SCHEMAS ==============
    CartItemRequest:
      type: object
      required:
        - product_id
        - quantity
      properties:
        product_id:
          type: integer
          example: 456
        quantity:
          type: integer
          minimum: 1
          example: 2
        variant_id:
          type: integer

    CartResponse:
      type: object
      properties:
        success:
          type: boolean
        data:
          type: object
          properties:
            items:
              type: array
              items:
                type: object
                properties:
                  id:
                    type: integer
                  product:
                    $ref: '#/components/schemas/Product'
                  quantity:
                    type: integer
                  unit_price:
                    type: number
                  total_price:
                    type: number
            subtotal:
              type: number
            shipping_cost:
              type: number
            discount:
              type: number
            tax:
              type: number
            total:
              type: number
            currency:
              type: string
            item_count:
              type: integer
            coupon:
              type: object
              nullable: true

    # ============== ADDRESS SCHEMAS ==============
    Address:
      type: object
      properties:
        id:
          type: integer
        name:
          type: string
          example: "John Doe"
        phone:
          type: string
          example: "+8801712345678"
        address_line_1:
          type: string
          example: "House 25, Road 12"
        address_line_2:
          type: string
          example: "Gulshan 1"
        city:
          type: string
          example: "Dhaka"
        state:
          type: string
          example: "Dhaka Division"
        postal_code:
          type: string
          example: "1212"
        country:
          type: string
          example: "Bangladesh"
        is_default:
          type: boolean

    AddressRequest:
      type: object
      required:
        - name
        - phone
        - address_line_1
        - city
        - postal_code
      properties:
        name:
          type: string
        phone:
          type: string
        address_line_1:
          type: string
        address_line_2:
          type: string
        city:
          type: string
        state:
          type: string
        postal_code:
          type: string
        country:
          type: string
          default: "Bangladesh"
        is_default:
          type: boolean

    # ============== PAYMENT SCHEMAS ==============
    PaymentInitiateRequest:
      type: object
      required:
        - order_id
        - method
      properties:
        order_id:
          type: string
          example: "SO-2026-000123"
        method:
          type: string
          enum: [bkash, nagad, sslcommerz, cod, card]
        return_url:
          type: string
          format: uri

    PaymentStatus:
      type: object
      properties:
        success:
          type: boolean
        data:
          type: object
          properties:
            payment_id:
              type: string
            status:
              type: string
              enum: [pending, processing, completed, failed, refunded]
            amount:
              type: number
            currency:
              type: string
            method:
              type: string
            transaction_id:
              type: string
            paid_at:
              type: string
              format: date-time

    # ============== SHIPPING SCHEMAS ==============
    ShippingCalculateRequest:
      type: object
      required:
        - items
        - destination
      properties:
        items:
          type: array
          items:
            type: object
            properties:
              product_id:
                type: integer
              quantity:
                type: integer
        destination:
          type: object
          properties:
            city:
              type: string
              example: "Dhaka"
            postal_code:
              type: string
              example: "1212"

    TrackingResponse:
      type: object
      properties:
        success:
          type: boolean
        data:
          type: object
          properties:
            tracking_number:
              type: string
            carrier:
              type: string
            status:
              type: string
            estimated_delivery:
              type: string
              format: date-time
            events:
              type: array
              items:
                type: object
                properties:
                  status:
                    type: string
                  location:
                    type: string
                  timestamp:
                    type: string
                    format: date-time
                  description:
                    type: string

    # ============== WEBHOOK SCHEMAS ==============
    WebhookRequest:
      type: object
      required:
        - url
        - events
      properties:
        url:
          type: string
          format: uri
          example: "https://your-domain.com/webhook"
        events:
          type: array
          items:
            type: string
            enum: [order.created, order.updated, order.cancelled, payment.received, payment.failed, product.updated, inventory.low]
        secret:
          type: string
          description: "Secret for webhook signature verification"
        is_active:
          type: boolean

    # ============== PAGINATION SCHEMAS ==============
    Pagination:
      type: object
      properties:
        total:
          type: integer
          example: 150
        per_page:
          type: integer
          example: 20
        current_page:
          type: integer
          example: 1
        last_page:
          type: integer
          example: 8
        from:
          type: integer
          example: 1
        to:
          type: integer
          example: 20
        has_more:
          type: boolean
          example: true

  parameters:
    PageParam:
      name: page
      in: query
      description: Page number
      schema:
        type: integer
        default: 1

    PerPageParam:
      name: per_page
      in: query
      description: Items per page
      schema:
        type: integer
        default: 20
        maximum: 100

    CategoryFilter:
      name: filter[category]
      in: query
      description: Filter by category ID
      schema:
        type: integer

    PriceMinFilter:
      name: filter[price_min]
      in: query
      description: Minimum price
      schema:
        type: number

    PriceMaxFilter:
      name: filter[price_max]
      in: query
      description: Maximum price
      schema:
        type: number

    SortParam:
      name: sort
      in: query
      description: Sort field (prefix - for descending)
      schema:
        type: string
        example: "-created_at"

  responses:
    BadRequest:
      description: Bad request
      content:
        application/json:
          schema:
            type: object
            properties:
              success:
                type: boolean
                example: false
              error:
                type: object
                properties:
                  code:
                    type: string
                    example: "INVALID_REQUEST"
                  message:
                    type: string

    Unauthorized:
      description: Unauthorized
      content:
        application/json:
          schema:
            type: object
            properties:
              success:
                type: boolean
                example: false
              error:
                type: object
                properties:
                  code:
                    type: string
                    example: "UNAUTHORIZED"
                  message:
                    type: string

    NotFound:
      description: Resource not found
      content:
        application/json:
          schema:
            type: object
            properties:
              success:
                type: boolean
                example: false
              error:
                type: object
                properties:
                  code:
                    type: string
                    example: "NOT_FOUND"
                  message:
                    type: string

    ValidationError:
      description: Validation error
      content:
        application/json:
          schema:
            type: object
            properties:
              success:
                type: boolean
                example: false
              error:
                type: object
                properties:
                  code:
                    type: string
                    example: "VALIDATION_ERROR"
                  message:
                    type: string
                  details:
                    type: array
                    items:
                      type: object
                      properties:
                        field:
                          type: string
                        message:
                          type: string
```

---

## Using the Specification

### Swagger UI

```bash
# Run Swagger UI with Docker
docker run -p 8080:8080 -e SWAGGER_JSON=/api/swagger.yaml -v $(pwd):/api swaggerapi/swagger-ui
```

### Postman Import

1. Copy the YAML specification above
2. Open Postman
3. File → Import → Paste Raw Text
4. Paste the YAML content
5. Click "Import"

### Code Generation

```bash
# Generate Python client
openapi-generator-cli generate -i openapi.yaml -g python -o ./python-client

# Generate JavaScript client
openapi-generator-cli generate -i openapi.yaml -g javascript -o ./js-client

# Generate TypeScript client
openapi-generator-cli generate -i openapi.yaml -g typescript-axios -o ./ts-client
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial OpenAPI spec |
| 1.0 | Feb 8, 2026 | Technical Team | Complete specification |

---

## Related Documents

- RESTful API Specification Document
- API Endpoint Catalog
- API Authentication Guide
