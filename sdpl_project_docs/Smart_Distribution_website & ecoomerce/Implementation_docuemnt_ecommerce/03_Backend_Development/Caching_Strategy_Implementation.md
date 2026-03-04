# Caching Strategy Implementation

**Document ID:** SD-BE-018  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Caching Architecture](#2-caching-architecture)
3. [Redis Configuration](#3-redis-configuration)
4. [Cache Layers](#4-cache-layers)
5. [Implementation Patterns](#5-implementation-patterns)
6. [Cache Invalidation](#6-cache-invalidation)
7. [Product Catalog Caching](#7-product-catalog-caching)
8. [Session Management](#8-session-management)
9. [Monitoring](#9-monitoring)

---

## 1. Introduction

This document describes the caching strategy for the Smart Distribution E-Commerce platform, utilizing Redis for multi-layer caching.

### 1.1 Caching Goals

| Goal | Target |
|------|--------|
| Reduce database load | 60% reduction |
| API response time | < 100ms for cached data |
| Cache hit rate | > 80% |
| Session storage | < 50ms access time |

---

## 2. Caching Architecture

### 2.1 Multi-Layer Cache

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        CACHE LAYERS                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Layer 1: Application Cache (Python dict)                               │
│  ├── In-memory for hot data                                             │
│  └── TTL: 60 seconds                                                    │
│                                                                          │
│  Layer 2: Redis Cache                                                   │
│  ├── Product catalog                                                    │
│  ├── User sessions                                                      │
│  ├── Query results                                                      │
│  └── TTL: 5-300 seconds                                                 │
│                                                                          │
│  Layer 3: CDN Cache (Future)                                            │
│  ├── Static assets                                                      │
│  └── Product images                                                     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Redis Configuration

### 3.1 Connection Setup

```python
# utils/redis_client.py
import redis
from odoo import tools

class RedisClient:
    _instance = None
    
    @classmethod
    def get_client(cls):
        if cls._instance is None:
            cls._instance = redis.Redis(
                host=tools.config.get('redis_host', 'localhost'),
                port=tools.config.get('redis_port', 6379),
                db=tools.config.get('redis_db', 0),
                decode_responses=True,
                socket_connect_timeout=5,
                socket_timeout=5,
            )
        return cls._instance

# Usage
redis_client = RedisClient.get_client()
```

### 3.2 Configuration Options

```ini
# odoo.conf
redis_host = localhost
redis_port = 6379
redis_db = 0
redis_password = 
```

---

## 4. Cache Layers

### 4.1 Data Cache

```python
class DataCache:
    """Generic data caching utility"""
    
    DEFAULT_TTL = 300  # 5 minutes
    
    def __init__(self):
        self.redis = RedisClient.get_client()
    
    def get(self, key, default=None):
        """Get value from cache"""
        try:
            value = self.redis.get(key)
            return json.loads(value) if value else default
        except Exception as e:
            _logger.error(f'Cache get error: {e}')
            return default
    
    def set(self, key, value, ttl=None):
        """Set value in cache"""
        try:
            self.redis.setex(
                key,
                ttl or self.DEFAULT_TTL,
                json.dumps(value)
            )
            return True
        except Exception as e:
            _logger.error(f'Cache set error: {e}')
            return False
    
    def delete(self, key):
        """Delete key from cache"""
        try:
            self.redis.delete(key)
            return True
        except Exception as e:
            _logger.error(f'Cache delete error: {e}')
            return False
    
    def invalidate_pattern(self, pattern):
        """Delete all keys matching pattern"""
        try:
            for key in self.redis.scan_iter(pattern):
                self.redis.delete(key)
            return True
        except Exception as e:
            _logger.error(f'Cache invalidate error: {e}')
            return False
```

### 4.2 Model Cache Mixin

```python
class CacheMixin(models.AbstractModel):
    _name = 'cache.mixin'
    _description = 'Cache Mixin'
    
    cache_ttl = 300
    
    def _get_cache_key(self, suffix=''):
        """Generate cache key for record"""
        key = f'{self._name}:{self.id}'
        if suffix:
            key = f'{key}:{suffix}'
        return key
    
    def _cache_get(self, field):
        """Get cached field value"""
        cache = DataCache()
        key = self._get_cache_key(field)
        return cache.get(key)
    
    def _cache_set(self, field, value):
        """Set cached field value"""
        cache = DataCache()
        key = self._get_cache_key(field)
        return cache.set(key, value, self.cache_ttl)
    
    def _cache_invalidate(self):
        """Invalidate all cache for this record"""
        cache = DataCache()
        pattern = f'{self._name}:{self.id}:*'
        cache.invalidate_pattern(pattern)
    
    def write(self, vals):
        """Override write to invalidate cache"""
        result = super().write(vals)
        self._cache_invalidate()
        return result
```

---

## 5. Implementation Patterns

### 5.1 Cache-Aside Pattern

```python
def get_product_with_cache(self, product_id):
    """Get product using cache-aside pattern"""
    cache = DataCache()
    cache_key = f'product:{product_id}'
    
    # Try cache first
    cached = cache.get(cache_key)
    if cached:
        return cached
    
    # Cache miss - get from database
    product = self.env['product.template'].browse(product_id)
    if not product.exists():
        return None
    
    data = {
        'id': product.id,
        'name': product.name,
        'price': product.list_price,
        'stock': product.ecommerce_stock_qty,
    }
    
    # Store in cache
    cache.set(cache_key, data, ttl=300)
    
    return data
```

### 5.2 Write-Through Pattern

```python
def update_product_price(self, product_id, new_price):
    """Update price with cache write-through"""
    # Update database
    product = self.env['product.template'].browse(product_id)
    product.write({'list_price': new_price})
    
    # Update cache
    cache = DataCache()
    cache_key = f'product:{product_id}'
    cached = cache.get(cache_key)
    if cached:
        cached['price'] = new_price
        cache.set(cache_key, cached)
```

---

## 6. Cache Invalidation

### 6.1 Time-Based Invalidation

```python
# Set TTL during cache write
cache.set(key, value, ttl=300)  # 5 minutes
```

### 6.2 Event-Based Invalidation

```python
class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    def write(self, vals):
        result = super().write(vals)
        
        # Invalidate product cache
        if any(f in vals for f in ['list_price', 'qty_available']):
            cache = DataCache()
            for product in self:
                cache.delete(f'product:{product.id}')
                cache.invalidate_pattern(f'product:list:*')
        
        return result
```

### 6.3 Bulk Invalidation

```python
def invalidate_category_products(self, category_id):
    """Invalidate all products in category"""
    cache = DataCache()
    
    # Get all products in category
    products = self.env['product.template'].search([
        ('public_categ_ids', '=', category_id)
    ])
    
    # Invalidate each product
    for product in products:
        cache.delete(f'product:{product.id}')
    
    # Invalidate category cache
    cache.invalidate_pattern(f'category:{category_id}:*')
```

---

## 7. Product Catalog Caching

### 7.1 Product List Cache

```python
class ProductCatalogCache:
    """Product catalog caching"""
    
    CACHE_TTL = 60  # 1 minute for lists
    
    def get_product_list(self, category=None, page=1, limit=20):
        """Get cached product list"""
        cache = DataCache()
        cache_key = f'product:list:{category or "all"}:{page}:{limit}'
        
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        # Fetch from database
        domain = [('website_published', '=', True)]
        if category:
            domain.append(('public_categ_ids', '=', category))
        
        products = self.env['product.template'].search(
            domain,
            limit=limit,
            offset=(page - 1) * limit,
            order='display_priority desc'
        )
        
        result = {
            'products': [self._serialize_product(p) for p in products],
            'page': page,
            'limit': limit,
        }
        
        # Cache result
        cache.set(cache_key, result, self.CACHE_TTL)
        
        return result
```

### 7.2 Product Detail Cache

```python
def get_product_detail(self, product_id):
    """Get detailed product info with caching"""
    cache = DataCache()
    cache_key = f'product:detail:{product_id}'
    
    cached = cache.get(cache_key)
    if cached:
        return cached
    
    product = self.env['product.template'].browse(product_id)
    if not product.exists():
        return None
    
    detail = {
        'id': product.id,
        'name': product.name,
        'slug': product.website_slug,
        'price': product.list_price,
        'stock': product.ecommerce_stock_qty,
        'description': product.description_sale,
        'images': self._get_product_images(product),
        'attributes': self._get_product_attributes(product),
    }
    
    cache.set(cache_key, detail, ttl=300)
    
    return detail
```

---

## 8. Session Management

### 8.1 Redis Session Store

```python
class RedisSessionStore:
    """Redis-backed session store"""
    
    SESSION_TTL = 3600 * 24 * 7  # 7 days
    
    def __init__(self):
        self.redis = RedisClient.get_client()
    
    def get(self, session_id):
        """Get session data"""
        try:
            data = self.redis.get(f'session:{session_id}')
            return json.loads(data) if data else {}
        except Exception as e:
            _logger.error(f'Session get error: {e}')
            return {}
    
    def set(self, session_id, data):
        """Set session data"""
        try:
            self.redis.setex(
                f'session:{session_id}',
                self.SESSION_TTL,
                json.dumps(data)
            )
            return True
        except Exception as e:
            _logger.error(f'Session set error: {e}')
            return False
    
    def delete(self, session_id):
        """Delete session"""
        try:
            self.redis.delete(f'session:{session_id}')
            return True
        except Exception as e:
            _logger.error(f'Session delete error: {e}')
            return False
```

---

## 9. Monitoring

### 9.1 Cache Statistics

```python
class CacheMonitor:
    """Monitor cache performance"""
    
    def get_stats(self):
        """Get cache statistics"""
        redis = RedisClient.get_client()
        
        info = redis.info()
        
        return {
            'used_memory': info.get('used_memory_human'),
            'connected_clients': info.get('connected_clients'),
            'total_keys': redis.dbsize(),
            'keyspace_hits': info.get('keyspace_hits'),
            'keyspace_misses': info.get('keyspace_misses'),
            'hit_rate': self._calculate_hit_rate(info),
        }
    
    def _calculate_hit_rate(self, info):
        hits = info.get('keyspace_hits', 0)
        misses = info.get('keyspace_misses', 0)
        total = hits + misses
        
        if total == 0:
            return 0
        
        return (hits / total) * 100
```

### 9.2 Cache Warming

```python
def warm_product_cache(self):
    """Pre-populate product cache"""
    products = self.env['product.template'].search([
        ('website_published', '=', True),
        ('website_featured', '=', True),
    ], limit=100)
    
    cache = DataCache()
    
    for product in products:
        key = f'product:{product.id}'
        data = {
            'id': product.id,
            'name': product.name,
            'price': product.list_price,
            'stock': product.ecommerce_stock_qty,
        }
        cache.set(key, data, ttl=600)
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Caching Strategy Implementation Document*
