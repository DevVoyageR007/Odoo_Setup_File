# Product Catalog API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Module:** sd_ecommerce_website

---

## Table of Contents

1. [Overview](#overview)
2. [Product Endpoints](#product-endpoints)
3. [Category Endpoints](#category-endpoints)
4. [Brand Endpoints](#brand-endpoints)
5. [Search Endpoints](#search-endpoints)
6. [Inventory Integration](#inventory-integration)
7. [Data Models](#data-models)
8. [Code Examples](#code-examples)

---

## Overview

The Product Catalog API provides access to the complete product catalog of Smart Distribution, including 190+ SKUs across Baby Care, Adult Care, Household, Food & Beverage, Oral Care, and Medical Supplies categories.

### Base URL

```
https://api.smartdistributionbd.com/v1
```

### Authentication

- **Public endpoints:** No authentication required
- **Admin endpoints:** API Key or OAuth 2.0 with `admin` scope

---

## Product Endpoints

### List Products

**Endpoint:** `GET /products`

**Description:** Retrieve a paginated list of products with optional filtering.

**Query Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `page` | integer | No | Page number (default: 1) |
| `per_page` | integer | No | Items per page (default: 20, max: 100) |
| `category` | integer | No | Filter by category ID |
| `brand` | integer | No | Filter by brand ID |
| `price_min` | number | No | Minimum price |
| `price_max` | number | No | Maximum price |
| `in_stock` | boolean | No | Filter by stock availability |
| `featured` | boolean | No | Filter featured products |
| `new` | boolean | No | Filter new arrivals |
| `sort` | string | No | Sort field (prefix - for descending) |
| `search` | string | No | Search in name/description |

**Sort Options:**
- `price` - Price ascending
- `-price` - Price descending
- `name` - Name ascending
- `created_at` - Newest first
- `-created_at` - Oldest first
- `popularity` - Most popular first
- `rating` - Highest rated first

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": 456,
      "name": "Nannys Baby Diapers Size 4 (50pcs)",
      "slug": "nannys-baby-diapers-size-4-50pcs",
      "sku": "NAN-DBL-S4-50",
      "description": "Premium quality baby diapers with super absorbent core for babies 9-14kg. Soft, breathable, and provides up to 12 hours of protection.",
      "short_description": "Super soft diapers for babies 9-14kg, 50 pieces pack",
      "price": 850.00,
      "list_price": 950.00,
      "discount_percentage": 10.5,
      "currency": "BDT",
      "stock_quantity": 150,
      "stock_status": "in_stock",
      "min_order_qty": 1,
      "max_order_qty": 50,
      "images": [
        {
          "id": 1,
          "url": "https://cdn.smartdistributionbd.com/products/nannys-diapers-s4-1.jpg",
          "alt": "Nannys Baby Diapers Size 4 - Front View",
          "is_primary": true
        },
        {
          "id": 2,
          "url": "https://cdn.smartdistributionbd.com/products/nannys-diapers-s4-2.jpg",
          "alt": "Nannys Baby Diapers Size 4 - Package",
          "is_primary": false
        }
      ],
      "categories": [
        {
          "id": 1,
          "name": "Baby Care",
          "slug": "baby-care"
        },
        {
          "id": 5,
          "name": "Diapers",
          "slug": "diapers"
        }
      ],
      "brand": {
        "id": 10,
        "name": "Nannys",
        "slug": "nannys",
        "logo": "https://cdn.smartdistributionbd.com/brands/nannys-logo.png"
      },
      "attributes": [
        {
          "name": "Size",
          "value": "4 (9-14kg)",
          "display_type": "text"
        },
        {
          "name": "Quantity",
          "value": "50 pieces",
          "display_type": "text"
        },
        {
          "name": "Origin",
          "value": "Cyprus",
          "display_type": "text"
        }
      ],
      "variants": [
        {
          "id": 457,
          "sku": "NAN-DBL-S3-50",
          "name": "Size 3 (6-9kg)",
          "price": 850.00,
          "stock_quantity": 120
        },
        {
          "id": 458,
          "sku": "NAN-DBL-S5-50",
          "name": "Size 5 (11-16kg)",
          "price": 900.00,
          "stock_quantity": 80
        }
      ],
      "rating": 4.5,
      "review_count": 128,
      "is_featured": true,
      "is_new": false,
      "weight_kg": 2.5,
      "meta_title": "Nannys Baby Diapers Size 4 - Premium Quality | Smart Distribution",
      "meta_description": "Buy Nannys Baby Diapers Size 4 (50pcs) at best price. Free delivery in Dhaka. Premium quality diapers from Cyprus.",
      "created_at": "2024-01-15T10:30:00+06:00",
      "updated_at": "2026-02-01T14:20:00+06:00"
    }
  ],
  "pagination": {
    "total": 190,
    "per_page": 20,
    "current_page": 1,
    "last_page": 10,
    "from": 1,
    "to": 20,
    "has_more": true
  },
  "links": {
    "first": "/api/v1/products?page=1",
    "last": "/api/v1/products?page=10",
    "prev": null,
    "next": "/api/v1/products?page=2"
  },
  "meta": {
    "request_id": "req_prod_123",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

### Get Product Details

**Endpoint:** `GET /products/{id}`

**Description:** Retrieve detailed information about a specific product.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | integer | Yes | Product ID |

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": 456,
    "name": "Nannys Baby Diapers Size 4 (50pcs)",
    "slug": "nannys-baby-diapers-size-4-50pcs",
    "sku": "NAN-DBL-S4-50",
    "description": "Premium quality baby diapers...",
    "short_description": "Super soft diapers for babies 9-14kg",
    "price": 850.00,
    "list_price": 950.00,
    "discount_percentage": 10.5,
    "currency": "BDT",
    "stock_quantity": 150,
    "stock_status": "in_stock",
    "images": [...],
    "categories": [...],
    "brand": {...},
    "attributes": [...],
    "variants": [...],
    "rating": 4.5,
    "review_count": 128,
    "reviews": [
      {
        "id": 1,
        "customer_name": "Sarah K.",
        "rating": 5,
        "title": "Excellent quality!",
        "comment": "My baby sleeps through the night...",
        "verified_purchase": true,
        "created_at": "2026-01-20T10:00:00+06:00"
      }
    ],
    "related_products": [
      {
        "id": 459,
        "name": "Nannys Baby Wipes (80pcs)",
        "price": 180.00,
        "image": "..."
      }
    ],
    "frequently_bought_together": [...],
    "created_at": "2024-01-15T10:30:00+06:00",
    "updated_at": "2026-02-01T14:20:00+06:00"
  },
  "meta": {
    "request_id": "req_prod_456",
    "timestamp": "2026-02-08T12:31:00+06:00"
  }
}
```

### Get Product Variants

**Endpoint:** `GET /products/{id}/variants`

**Description:** Get all variants of a product (different sizes, colors, etc.).

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": 457,
      "sku": "NAN-DBL-S3-50",
      "name": "Size 3 (6-9kg) - 50pcs",
      "price": 850.00,
      "stock_quantity": 120,
      "attributes": [
        {"name": "Size", "value": "3"},
        {"name": "Weight Range", "value": "6-9kg"}
      ],
      "image": "..."
    },
    {
      "id": 458,
      "sku": "NAN-DBL-S4-50",
      "name": "Size 4 (9-14kg) - 50pcs",
      "price": 850.00,
      "stock_quantity": 150,
      "attributes": [
        {"name": "Size", "value": "4"},
        {"name": "Weight Range", "value": "9-14kg"}
      ],
      "image": "..."
    }
  ]
}
```

### Get Featured Products

**Endpoint:** `GET /products/featured`

**Description:** Get featured products for homepage display.

**Query Parameters:**
- `limit` - Number of products (default: 8, max: 20)

### Get New Arrivals

**Endpoint:** `GET /products/new-arrivals`

**Description:** Get recently added products.

**Query Parameters:**
- `limit` - Number of products (default: 8, max: 20)
- `days` - Products added within last N days (default: 30)

### Get Best Sellers

**Endpoint:** `GET /products/best-sellers`

**Description:** Get best-selling products.

**Query Parameters:**
- `limit` - Number of products (default: 8, max: 20)
- `period` - Time period: `7d`, `30d`, `90d`, `1y` (default: 30d)

### Get Related Products

**Endpoint:** `GET /products/{id}/related`

**Description:** Get products related to a specific product.

**Query Parameters:**
- `limit` - Number of products (default: 4, max: 12)

### Create Product (Admin)

**Endpoint:** `POST /admin/products`

**Authentication:** Required (Admin)

**Request Body:**
```json
{
  "name": "New Product Name",
  "sku": "SKU-001",
  "description": "Product description",
  "short_description": "Short description",
  "price": 500.00,
  "category_ids": [1, 2],
  "brand_id": 10,
  "stock_quantity": 100,
  "images": [
    {"url": "https://...", "is_primary": true}
  ],
  "attributes": [
    {"name": "Size", "value": "Large"}
  ]
}
```

---

## Category Endpoints

### List Categories

**Endpoint:** `GET /categories`

**Description:** Get all product categories.

**Query Parameters:**
- `parent_id` - Filter by parent category
- `include_children` - Include subcategories (default: true)

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Baby Care",
      "slug": "baby-care",
      "description": "Essential products for your baby's care",
      "image": "https://cdn.smartdistributionbd.com/categories/baby-care.jpg",
      "icon": "baby",
      "parent_id": null,
      "level": 1,
      "children": [
        {
          "id": 5,
          "name": "Diapers",
          "slug": "diapers",
          "parent_id": 1,
          "level": 2,
          "product_count": 25
        },
        {
          "id": 6,
          "name": "Baby Wipes",
          "slug": "baby-wipes",
          "parent_id": 1,
          "level": 2,
          "product_count": 15
        }
      ],
      "product_count": 67,
      "meta_title": "Baby Care Products - Smart Distribution",
      "meta_description": "Shop best baby care products in Bangladesh..."
    }
  ]
}
```

### Get Category

**Endpoint:** `GET /categories/{id}`

**Description:** Get category details.

### Get Category Products

**Endpoint:** `GET /categories/{id}/products`

**Description:** Get products in a category.

**Query Parameters:**
- All product list parameters apply
- `include_subcategories` - Include products from subcategories (default: true)

### Get Category Tree

**Endpoint:** `GET /categories/tree`

**Description:** Get full category hierarchy.

---

## Brand Endpoints

### List Brands

**Endpoint:** `GET /brands`

**Description:** Get all brands.

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": 10,
      "name": "Nannys",
      "slug": "nannys",
      "description": "Premium baby care products from Cyprus",
      "logo": "https://cdn.smartdistributionbd.com/brands/nannys-logo.png",
      "country": "Cyprus",
      "website": "https://nannys.com.cy",
      "product_count": 25
    },
    {
      "id": 11,
      "name": "SmartCare",
      "slug": "smartcare",
      "description": "Bangladesh's own quality brand",
      "logo": "...",
      "country": "Bangladesh",
      "product_count": 18
    }
  ]
}
```

### Get Brand

**Endpoint:** `GET /brands/{id}`

### Get Brand Products

**Endpoint:** `GET /brands/{id}/products`

---

## Search Endpoints

### Search Products

**Endpoint:** `GET /search`

**Description:** Full-text search across products.

**Query Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `q` | string | Yes | Search query |
| `category` | integer | No | Filter by category |
| `brand` | integer | No | Filter by brand |
| `price_min` | number | No | Minimum price |
| `price_max` | number | No | Maximum price |
| `in_stock` | boolean | No | In stock only |
| `sort` | string | No | Sort order |
| `page` | integer | No | Page number |
| `per_page` | integer | No | Items per page |

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "products": [...],
    "total": 15,
    "suggestions": ["diaper", "baby diaper", "nannys diaper"],
    "facets": {
      "categories": [
        {"id": 1, "name": "Baby Care", "count": 12},
        {"id": 5, "name": "Diapers", "count": 10}
      ],
      "brands": [
        {"id": 10, "name": "Nannys", "count": 8},
        {"id": 12, "name": "Huggies", "count": 3}
      ],
      "price_ranges": [
        {"min": 0, "max": 500, "count": 5},
        {"min": 500, "max": 1000, "count": 8},
        {"min": 1000, "max": null, "count": 2}
      ]
    }
  },
  "pagination": {...}
}
```

### Search Suggestions

**Endpoint:** `GET /search/suggestions`

**Description:** Get search autocomplete suggestions.

**Query Parameters:**
- `q` - Partial search term (min 2 characters)
- `limit` - Number of suggestions (default: 5, max: 10)

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "suggestions": [
      {"type": "product", "name": "Nannys Baby Diapers", "id": 456},
      {"type": "category", "name": "Baby Diapers", "id": 5},
      {"type": "brand", "name": "Nannys", "id": 10}
    ]
  }
}
```

---

## Inventory Integration

### Stock Status

The Product Catalog API integrates with the Inventory API for real-time stock information:

| Stock Status | Description |
|--------------|-------------|
| `in_stock` | Available for purchase |
| `low_stock` | Limited quantity (less than 10) |
| `out_of_stock` | Currently unavailable |
| `backorder` | Can be ordered, will ship when available |

### Stock Update Webhook

When inventory changes, the following webhook is triggered:

**Event:** `product.stock_updated`

```json
{
  "event": "product.stock_updated",
  "product_id": 456,
  "sku": "NAN-DBL-S4-50",
  "previous_quantity": 150,
  "current_quantity": 45,
  "previous_status": "in_stock",
  "current_status": "low_stock",
  "timestamp": "2026-02-08T12:30:00+06:00"
}
```

---

## Data Models

### Product Model

```typescript
interface Product {
  id: number;
  name: string;
  slug: string;
  sku: string;
  description: string;
  short_description: string;
  price: number;
  list_price: number;
  discount_percentage?: number;
  currency: string;
  stock_quantity: number;
  stock_status: 'in_stock' | 'low_stock' | 'out_of_stock';
  min_order_qty: number;
  max_order_qty: number;
  images: ProductImage[];
  categories: Category[];
  brand: Brand;
  attributes: Attribute[];
  variants: ProductVariant[];
  rating: number;
  review_count: number;
  is_featured: boolean;
  is_new: boolean;
  weight_kg: number;
  meta_title: string;
  meta_description: string;
  created_at: string;
  updated_at: string;
}

interface ProductImage {
  id: number;
  url: string;
  alt: string;
  is_primary: boolean;
}

interface ProductVariant {
  id: number;
  sku: string;
  name: string;
  price: number;
  stock_quantity: number;
  attributes: Attribute[];
  image?: string;
}

interface Attribute {
  name: string;
  value: string;
  display_type: 'text' | 'color' | 'image';
}
```

### Category Model

```typescript
interface Category {
  id: number;
  name: string;
  slug: string;
  description: string;
  image: string;
  icon: string;
  parent_id: number | null;
  level: number;
  children?: Category[];
  product_count: number;
  meta_title: string;
  meta_description: string;
}
```

---

## Code Examples

### cURL Examples

```bash
# Get all products
curl -X GET "https://api.smartdistributionbd.com/v1/products?page=1&per_page=20" \
  -H "Content-Type: application/json"

# Get products by category
curl -X GET "https://api.smartdistributionbd.com/v1/products?category=1&in_stock=true" \
  -H "Content-Type: application/json"

# Get product details
curl -X GET "https://api.smartdistributionbd.com/v1/products/456" \
  -H "Content-Type: application/json"

# Search products
curl -X GET "https://api.smartdistributionbd.com/v1/search?q=diaper&price_max=1000" \
  -H "Content-Type: application/json"
```

### Python Example

```python
from typing import List, Dict
import requests

class ProductCatalogAPI:
    def __init__(self, base_url: str = "https://api.smartdistributionbd.com/v1"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def get_products(
        self,
        category: int = None,
        brand: int = None,
        in_stock: bool = None,
        page: int = 1,
        per_page: int = 20
    ) -> Dict:
        params = {
            'page': page,
            'per_page': per_page
        }
        if category:
            params['category'] = category
        if brand:
            params['brand'] = brand
        if in_stock is not None:
            params['in_stock'] = in_stock
        
        response = self.session.get(
            f"{self.base_url}/products",
            params=params
        )
        response.raise_for_status()
        return response.json()
    
    def get_product(self, product_id: int) -> Dict:
        response = self.session.get(
            f"{self.base_url}/products/{product_id}"
        )
        response.raise_for_status()
        return response.json()
    
    def search_products(
        self,
        query: str,
        filters: Dict = None
    ) -> Dict:
        params = {'q': query}
        if filters:
            params.update(filters)
        
        response = self.session.get(
            f"{self.base_url}/search",
            params=params
        )
        response.raise_for_status()
        return response.json()
    
    def get_categories(self) -> List[Dict]:
        response = self.session.get(
            f"{self.base_url}/categories"
        )
        response.raise_for_status()
        return response.json()['data']

# Usage
api = ProductCatalogAPI()

# Get baby care products
products = api.get_products(category=1, in_stock=True)
print(f"Found {products['pagination']['total']} products")

# Get product details
product = api.get_product(456)
print(f"Product: {product['data']['name']}, Price: {product['data']['price']} BDT")

# Search
results = api.search_products("diaper", {'price_max': 1000})
```

### JavaScript/TypeScript Example

```typescript
class ProductCatalogAPI {
  private baseUrl: string;

  constructor(baseUrl: string = 'https://api.smartdistributionbd.com/v1') {
    this.baseUrl = baseUrl;
  }

  async getProducts(params: {
    category?: number;
    brand?: number;
    inStock?: boolean;
    page?: number;
    perPage?: number;
    sort?: string;
  } = {}) {
    const query = new URLSearchParams();
    if (params.category) query.set('category', params.category.toString());
    if (params.brand) query.set('brand', params.brand.toString());
    if (params.inStock !== undefined) query.set('in_stock', params.inStock.toString());
    query.set('page', (params.page || 1).toString());
    query.set('per_page', (params.perPage || 20).toString());
    if (params.sort) query.set('sort', params.sort);

    const response = await fetch(`${this.baseUrl}/products?${query}`);
    if (!response.ok) throw new Error('Failed to fetch products');
    return response.json();
  }

  async getProduct(id: number) {
    const response = await fetch(`${this.baseUrl}/products/${id}`);
    if (!response.ok) throw new Error('Failed to fetch product');
    return response.json();
  }

  async getFeaturedProducts(limit: number = 8) {
    const response = await fetch(
      `${this.baseUrl}/products/featured?limit=${limit}`
    );
    if (!response.ok) throw new Error('Failed to fetch featured products');
    return response.json();
  }

  async searchProducts(query: string, filters?: Record<string, any>) {
    const params = new URLSearchParams({ q: query });
    if (filters) {
      Object.entries(filters).forEach(([key, value]) => {
        params.set(key, value.toString());
      });
    }

    const response = await fetch(`${this.baseUrl}/search?${params}`);
    if (!response.ok) throw new Error('Failed to search products');
    return response.json();
  }

  async getSearchSuggestions(query: string) {
    const response = await fetch(
      `${this.baseUrl}/search/suggestions?q=${encodeURIComponent(query)}`
    );
    if (!response.ok) throw new Error('Failed to get suggestions');
    return response.json();
  }
}

// React Hook Example
import { useState, useEffect } from 'react';

function useProducts(categoryId?: number) {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const api = new ProductCatalogAPI();
    api.getProducts({ category: categoryId, inStock: true })
      .then(data => {
        setProducts(data.data);
        setLoading(false);
      })
      .catch(err => {
        setError(err);
        setLoading(false);
      });
  }, [categoryId]);

  return { products, loading, error };
}
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial specification |
| 1.0 | Feb 8, 2026 | Technical Team | Complete product catalog API |

---

## Related Documents

- RESTful API Specification Document
- Inventory API Specification
