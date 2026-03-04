# Cache Invalidation Strategy

**Document ID:** DB-015  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Database Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Draft for Review

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 8, 2026 | DB Team | Initial Draft | Pending |
| 1.0 | Feb 8, 2026 | DB Team | Complete Strategy | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Cache Invalidation Overview](#2-cache-invalidation-overview)
3. [Invalidation Patterns](#3-invalidation-patterns)
4. [Entity-Based Invalidation](#4-entity-based-invalidation)
5. [Time-Based Invalidation](#5-time-based-invalidation)
6. [Event-Driven Invalidation](#6-event-driven-invalidation)
7. [Multi-Layer Cache Strategy](#7-multi-layer-cache-strategy)
8. [Implementation Guide](#8-implementation-guide)
9. [Monitoring & Debugging](#9-monitoring--debugging)

---

## 1. Executive Summary

### 1.1 Purpose
This document defines the comprehensive cache invalidation strategy for the Smart Distribution E-Commerce platform, ensuring data consistency across all caching layers while maintaining optimal performance.

### 1.2 Cache Layers

| Layer | Technology | TTL | Invalidation |
|-------|-----------|-----|--------------|
| Browser | LocalStorage/SessionStorage | Session | Manual |
| CDN | CloudFlare/AWS CloudFront | 1 hour | API Purge |
| Application | Next.js/Data Cache | 5-60 min | Revalidate |
| Redis | In-memory | 1-24 hours | Event-driven |
| Database | PostgreSQL | - | - |

### 1.3 Invalidation Triggers

| Event | Cache Type | Action |
|-------|------------|--------|
| Product Update | Product, Search, Category | Immediate invalidation |
| Price Change | Product, Cart, Pricing | Immediate invalidation |
| Stock Change | Product, Inventory | Immediate invalidation |
| Order Creation | Cart, Inventory, Dashboard | Immediate invalidation |
| Category Change | Category, Product, Navigation | Immediate invalidation |
| Promotion Start/End | Product, Pricing, Home | Immediate invalidation |

---

## 2. Cache Invalidation Overview

### 2.1 The Cache Invalidation Problem

```
┌──────────────────────────────────────────────────────────────────────┐
│                 CACHE INVALIDATION CHALLENGE                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Problem: Data changes in database but stale data remains in cache   │
│                                                                       │
│  Database ──► Cache ──► User                                        │
│     │           │                                                    │
│     │    Data changes?                                               │
│     │           │                                                    │
│     ▼           ▼                                                    │
│  UPDATE    STALE DATA ◄── Problem!                                   │
│                                                                       │
│  Solutions:                                                           │
│  1. Time-based (TTL) - Automatic expiration                          │
│  2. Event-driven - Explicit invalidation on change                   │
│  3. Write-through - Update cache on write                            │
│  4. Read-through - Verify on read                                    │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

### 2.2 Smart Distribution Strategy

| Strategy | Use Case | Implementation |
|----------|----------|----------------|
| **TTL (Time To Live)** | Static data, non-critical | Redis EXPIRE |
| **Active Invalidation** | Product changes | PostgreSQL triggers + Redis pub/sub |
| **Write-Through** | Shopping cart | Update cache on cart modification |
| **Cache Warming** | High-traffic products | Pre-populate on deployment |
| **Selective Purge** | Emergency updates | API endpoint for manual purge |

---

## 3. Invalidation Patterns

### 3.1 Pattern Comparison

| Pattern | Pros | Cons | Best For |
|---------|------|------|----------|
| **TTL Only** | Simple, no complexity | Stale data possible | Non-critical data |
| **Active Invalidation** | Always fresh | Complex implementation | Critical data |
| **Write-Through** | Consistent | Slower writes | Shopping carts |
| **Read-Through** | Fresh data | Slower reads, DB load | Rarely changing data |
| **Cache-Aside** | Fast reads | Stale data risk | Most read-heavy data |

### 3.2 Smart Distribution Pattern Selection

```python
# Pattern mapping for different data types
CACHE_PATTERNS = {
    # Critical - Active invalidation
    'product_info': 'active_invalidation',
    'product_price': 'active_invalidation',
    'product_stock': 'active_invalidation',
    
    # Important - Write-through
    'shopping_cart': 'write_through',
    'user_session': 'write_through',
    
    # Moderate - TTL with revalidation
    'product_list': 'ttl_with_revalidation',
    'category_tree': 'ttl_with_revalidation',
    
    # Tolerant - TTL only
    'best_sellers': 'ttl_only',
    'statistics': 'ttl_only',
    'search_suggestions': 'ttl_only'
}
```

---

## 4. Entity-Based Invalidation

### 4.1 Product Invalidation

```python
# product_cache_invalidator.py
import redis
import json
from typing import List, Set

redis_client = redis.Redis(host='localhost', port=6379, db=1, decode_responses=True)

class ProductCacheInvalidator:
    """Handle product-related cache invalidation"""
    
    @staticmethod
    def invalidate_product(product_id: int) -> Set[str]:
        """Invalidate all cache entries for a product"""
        keys_to_delete = set()
        
        # Primary product keys
        keys_to_delete.add(f"prod:{product_id}:info")
        keys_to_delete.add(f"prod:{product_id}:stock")
        keys_to_delete.add(f"prod:{product_id}:price")
        
        # Search cache (contains product references)
        keys_to_delete.update(redis_client.keys(f"search:*prod:{product_id}*"))
        
        # Category listings (product appears in categories)
        categories = redis_client.smembers(f"prod:{product_id}:categories")
        for cat_id in categories:
            keys_to_delete.add(f"category:{cat_id}:products")
            keys_to_delete.add(f"category:{cat_id}:count")
        
        # Related products cache
        keys_to_delete.add(f"prod:{product_id}:related")
        
        # Featured products cache
        keys_to_delete.add("featured:products")
        
        # New arrivals cache
        keys_to_delete.add("new_arrivals")
        
        # Execute deletion
        if keys_to_delete:
            redis_client.delete(*keys_to_delete)
        
        # Publish invalidation event
        redis_client.publish('cache:invalidations', json.dumps({
            'entity': 'product',
            'entity_id': product_id,
            'action': 'invalidate',
            'keys_affected': len(keys_to_delete)
        }))
        
        return keys_to_delete
    
    @staticmethod
    def invalidate_price_change(product_id: int, old_price: float, new_price: float) -> None:
        """Handle price change invalidation"""
        # Invalidate product
        ProductCacheInvalidator.invalidate_product(product_id)
        
        # Invalidate price-sorted listings
        redis_client.delete("products:sort:price_asc")
        redis_client.delete("products:sort:price_desc")
        
        # Invalidate deals/special offers if price dropped significantly
        if new_price < old_price * 0.9:  # 10% price drop
            redis_client.delete("deals:products")
            redis_client.delete("home:promotions")
        
        # Publish price change event
        redis_client.publish('cache:events', json.dumps({
            'event': 'price_change',
            'product_id': product_id,
            'old_price': old_price,
            'new_price': new_price
        }))
    
    @staticmethod
    def invalidate_stock_change(product_id: int, new_quantity: int) -> None:
        """Handle stock change invalidation"""
        # Update stock cache
        redis_client.setex(f"prod:{product_id}:stock", 300, new_quantity)
        
        # Invalidate if stock status changed significantly
        if new_quantity == 0:
            # Product went out of stock
            ProductCacheInvalidator.invalidate_product(product_id)
            redis_client.delete("products:in_stock")
        elif new_quantity <= 10:
            # Low stock alert
            redis_client.delete("products:low_stock")
        
        # Publish stock update
        redis_client.publish('inventory:updates', json.dumps({
            'product_id': product_id,
            'quantity': new_quantity,
            'timestamp': datetime.now().isoformat()
        }))
```

### 4.2 Category Invalidation

```python
# category_cache_invalidator.py

class CategoryCacheInvalidator:
    """Handle category-related cache invalidation"""
    
    @staticmethod
    def invalidate_category(category_id: int) -> None:
        """Invalidate all cache entries for a category"""
        keys_to_delete = set()
        
        # Category keys
        keys_to_delete.add(f"category:{category_id}:info")
        keys_to_delete.add(f"category:{category_id}:products")
        keys_to_delete.add(f"category:{category_id}:subcategories")
        keys_to_delete.add(f"category:{category_id}:count")
        
        # Navigation/menu cache
        keys_to_delete.add("nav:categories")
        keys_to_delete.add("nav:menu")
        
        # Breadcrumb cache
        keys_to_delete.add(f"breadcrumb:{category_id}")
        
        # Filter options cache
        keys_to_delete.add(f"category:{category_id}:filters")
        
        # Homepage categories
        keys_to_delete.add("home:categories")
        
        # Execute deletion
        if keys_to_delete:
            redis_client.delete(*keys_to_delete)
        
        # Invalidate parent categories (breadcrumbs change)
        parent_id = redis_client.get(f"category:{category_id}:parent")
        if parent_id:
            CategoryCacheInvalidator.invalidate_category(int(parent_id))
    
    @staticmethod
    def invalidate_category_tree() -> None:
        """Invalidate entire category tree cache"""
        keys = redis_client.keys("category:*")
        if keys:
            redis_client.delete(*keys)
        
        redis_client.delete("category:tree")
        redis_client.delete("nav:categories")
        redis_client.delete("sitemap:categories")
```

### 4.3 Order Invalidation

```python
# order_cache_invalidator.py

class OrderCacheInvalidator:
    """Handle order-related cache invalidation"""
    
    @staticmethod
    def invalidate_order_created(order_id: int, customer_id: int) -> None:
        """Handle new order invalidation"""
        # Clear customer orders cache
        redis_client.delete(f"customer:{customer_id}:orders")
        redis_client.delete(f"customer:{customer_id}:order_count")
        
        # Clear dashboard caches
        redis_client.delete("dashboard:recent_orders")
        redis_client.delete("dashboard:order_stats")
        
        # Clear statistics
        redis_client.delete("stats:orders:today")
        redis_client.delete("stats:revenue:today")
        
        # Clear inventory reservations
        # This will be handled by inventory invalidator
    
    @staticmethod
    def invalidate_order_status_change(order_id: int, old_status: str, new_status: str) -> None:
        """Handle order status change invalidation"""
        # Clear order cache
        redis_client.delete(f"order:{order_id}")
        
        # Clear status-based caches
        redis_client.delete(f"orders:status:{old_status}")
        redis_client.delete(f"orders:status:{new_status}")
        
        # If completed, update reports
        if new_status == 'completed':
            redis_client.delete("reports:sales:daily")
            redis_client.delete("reports:products:sold")
        
        # Publish status change
        redis_client.publish('order:status_changed', json.dumps({
            'order_id': order_id,
            'old_status': old_status,
            'new_status': new_status
        }))
```

---

## 5. Time-Based Invalidation

### 5.1 TTL Configuration

```python
# ttl_configuration.py

CACHE_TTL_CONFIG = {
    # Products
    'product:info': 3600,           # 1 hour
    'product:stock': 300,           # 5 minutes
    'product:price': 1800,          # 30 minutes
    'product:related': 7200,        # 2 hours
    
    # Categories
    'category:info': 3600,          # 1 hour
    'category:products': 600,       # 10 minutes
    'category:tree': 3600,          # 1 hour
    
    # Lists
    'products:featured': 1800,      # 30 minutes
    'products:new': 3600,           # 1 hour
    'products:bestsellers': 3600,   # 1 hour
    
    # Search
    'search:results': 300,          # 5 minutes
    'search:suggestions': 600,      # 10 minutes
    'search:popular': 1800,         # 30 minutes
    
    # User data
    'user:profile': 3600,           # 1 hour
    'user:orders': 300,             # 5 minutes
    'user:wishlist': 1800,          # 30 minutes
    
    # Cart
    'cart:items': 604800,           # 7 days
    'cart:abandoned': 86400,        # 24 hours
    
    # System
    'config:settings': 3600,        # 1 hour
    'nav:menu': 3600,               # 1 hour
    'cms:pages': 7200,              # 2 hours
    
    # Analytics
    'stats:realtime': 60,           # 1 minute
    'stats:daily': 1800,            # 30 minutes
    'stats:reports': 3600,          # 1 hour
}

def get_ttl(key_pattern: str) -> int:
    """Get TTL for a cache key pattern"""
    for pattern, ttl in CACHE_TTL_CONFIG.items():
        if pattern in key_pattern:
            return ttl
    return 300  # Default 5 minutes
```

### 5.2 Sliding Window TTL

```python
# sliding_ttl.py

class SlidingTTLCache:
    """Cache with sliding window TTL that extends on access"""
    
    def __init__(self, redis_client):
        self.redis = redis_client
    
    def get(self, key: str, ttl: int = 3600):
        """Get value and extend TTL"""
        value = self.redis.get(key)
        if value:
            # Extend TTL on access
            self.redis.expire(key, ttl)
        return value
    
    def set(self, key: str, value, ttl: int = 3600):
        """Set value with TTL"""
        self.redis.setex(key, ttl, value)
    
    def get_or_set(self, key: str, loader_func, ttl: int = 3600):
        """Get or set with sliding TTL"""
        value = self.get(key, ttl)
        if value is None:
            value = loader_func()
            if value:
                self.set(key, value, ttl)
        return value
```

---

## 6. Event-Driven Invalidation

### 6.1 PostgreSQL Trigger-Based Invalidation

```sql
-- Create cache invalidation trigger function
CREATE OR REPLACE FUNCTION trigger_cache_invalidation()
RETURNS TRIGGER AS $$
DECLARE
    v_payload JSONB;
BEGIN
    -- Build payload based on operation
    IF TG_OP = 'INSERT' THEN
        v_payload := jsonb_build_object(
            'table', TG_TABLE_NAME,
            'operation', 'insert',
            'id', NEW.id,
            'data', row_to_json(NEW)
        );
    ELSIF TG_OP = 'UPDATE' THEN
        v_payload := jsonb_build_object(
            'table', TG_TABLE_NAME,
            'operation', 'update',
            'id', NEW.id,
            'old_data', row_to_json(OLD),
            'new_data', row_to_json(NEW)
        );
    ELSIF TG_OP = 'DELETE' THEN
        v_payload := jsonb_build_object(
            'table', TG_TABLE_NAME,
            'operation', 'delete',
            'id', OLD.id,
            'data', row_to_json(OLD)
        );
    END IF;
    
    -- Notify via PostgreSQL LISTEN/NOTIFY
    PERFORM pg_notify('cache_invalidation', v_payload::TEXT);
    
    RETURN COALESCE(NEW, OLD);
END;
$$ LANGUAGE plpgsql;

-- Apply triggers to critical tables
CREATE TRIGGER trigger_product_cache_invalidation
    AFTER INSERT OR UPDATE OR DELETE ON product_template
    FOR EACH ROW
    EXECUTE FUNCTION trigger_cache_invalidation();

CREATE TRIGGER trigger_category_cache_invalidation
    AFTER INSERT OR UPDATE OR DELETE ON product_category
    FOR EACH ROW
    EXECUTE FUNCTION trigger_cache_invalidation();

CREATE TRIGGER trigger_order_cache_invalidation
    AFTER INSERT OR UPDATE OR DELETE ON sale_order
    FOR EACH ROW
    EXECUTE FUNCTION trigger_cache_invalidation();
```

### 6.2 Cache Invalidation Listener

```python
# cache_invalidation_listener.py
import psycopg2
import select
import json
import redis
from concurrent.futures import ThreadPoolExecutor

redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)

class CacheInvalidationListener:
    """Listen for PostgreSQL notifications and invalidate Redis cache"""
    
    def __init__(self, db_config):
        self.db_config = db_config
        self.conn = None
        self.executor = ThreadPoolExecutor(max_workers=4)
    
    def connect(self):
        """Connect to PostgreSQL"""
        self.conn = psycopg2.connect(**self.db_config)
        self.conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_AUTOCOMMIT)
        
        # Listen to cache_invalidation channel
        cursor = self.conn.cursor()
        cursor.execute("LISTEN cache_invalidation;")
        cursor.close()
        
        print("Connected to PostgreSQL and listening for cache invalidation events")
    
    def handle_notification(self, payload: dict):
        """Handle cache invalidation notification"""
        table = payload.get('table')
        operation = payload.get('operation')
        entity_id = payload.get('id')
        
        print(f"Received {operation} on {table} (ID: {entity_id})")
        
        # Route to appropriate invalidator
        if table == 'product_template':
            self.executor.submit(self.invalidate_product, entity_id, payload)
        elif table == 'product_category':
            self.executor.submit(self.invalidate_category, entity_id)
        elif table == 'sale_order':
            self.executor.submit(self.invalidate_order, entity_id, operation, payload)
    
    def invalidate_product(self, product_id: int, payload: dict):
        """Invalidate product cache"""
        from product_cache_invalidator import ProductCacheInvalidator
        
        # Check if price changed
        if payload.get('operation') == 'update':
            old_data = payload.get('old_data', {})
            new_data = payload.get('new_data', {})
            
            old_price = old_data.get('list_price')
            new_price = new_data.get('list_price')
            
            if old_price != new_price:
                ProductCacheInvalidator.invalidate_price_change(
                    product_id, old_price, new_price
                )
                return
            
            # Check stock change
            old_qty = old_data.get('qty_available')
            new_qty = new_data.get('qty_available')
            
            if old_qty != new_qty:
                ProductCacheInvalidator.invalidate_stock_change(product_id, new_qty)
                return
        
        # General invalidation
        ProductCacheInvalidator.invalidate_product(product_id)
    
    def invalidate_category(self, category_id: int):
        """Invalidate category cache"""
        from category_cache_invalidator import CategoryCacheInvalidator
        CategoryCacheInvalidator.invalidate_category(category_id)
    
    def invalidate_order(self, order_id: int, operation: str, payload: dict):
        """Invalidate order cache"""
        from order_cache_invalidator import OrderCacheInvalidator
        
        if operation == 'insert':
            customer_id = payload.get('data', {}).get('partner_id')
            OrderCacheInvalidator.invalidate_order_created(order_id, customer_id)
        elif operation == 'update':
            old_status = payload.get('old_data', {}).get('state')
            new_status = payload.get('new_data', {}).get('state')
            
            if old_status != new_status:
                OrderCacheInvalidator.invalidate_order_status_change(
                    order_id, old_status, new_status
                )
    
    def run(self):
        """Main loop to listen for notifications"""
        self.connect()
        
        while True:
            if select.select([self.conn], [], [], 5) == ([], [], []):
                continue
            
            self.conn.poll()
            while self.conn.notifies:
                notify = self.conn.notifies.pop(0)
                try:
                    payload = json.loads(notify.payload)
                    self.handle_notification(payload)
                except json.JSONDecodeError as e:
                    print(f"Failed to parse notification: {e}")

if __name__ == '__main__':
    db_config = {
        'host': 'localhost',
        'database': 'smart_distribution_prod',
        'user': 'sd_ecommerce',
        'password': 'password'
    }
    
    listener = CacheInvalidationListener(db_config)
    listener.run()
```

---

## 7. Multi-Layer Cache Strategy

### 7.1 Cache Layer Invalidation

```python
# multi_layer_cache.py

class MultiLayerCacheManager:
    """Manage invalidation across multiple cache layers"""
    
    def __init__(self):
        self.redis = redis.Redis(host='localhost', port=6379, decode_responses=True)
    
    def invalidate_all_layers(self, pattern: str, tags: List[str] = None):
        """Invalidate across all cache layers"""
        # 1. Invalidate Redis
        self.invalidate_redis(pattern, tags)
        
        # 2. Trigger CDN purge (if using CDN)
        self.invalidate_cdn(pattern)
        
        # 3. Trigger application cache purge
        self.invalidate_application_cache(pattern)
        
        # 4. Log invalidation
        self.log_invalidation(pattern, tags)
    
    def invalidate_redis(self, pattern: str, tags: List[str] = None):
        """Invalidate Redis cache"""
        if '*' in pattern:
            # Pattern-based deletion
            keys = self.redis.keys(pattern)
            if keys:
                self.redis.delete(*keys)
                print(f"Deleted {len(keys)} keys matching {pattern}")
        else:
            # Single key deletion
            self.redis.delete(pattern)
        
        # Tag-based invalidation
        if tags:
            for tag in tags:
                tagged_keys = self.redis.smembers(f"tag:{tag}")
                if tagged_keys:
                    self.redis.delete(*tagged_keys)
                    self.redis.delete(f"tag:{tag}")
    
    def invalidate_cdn(self, pattern: str):
        """Invalidate CDN cache (CloudFlare/AWS CloudFront)"""
        # Implementation depends on CDN provider
        pass
    
    def invalidate_application_cache(self, pattern: str):
        """Notify application servers to invalidate local cache"""
        self.redis.publish('cache:purge', json.dumps({
            'pattern': pattern,
            'timestamp': datetime.now().isoformat()
        }))
    
    def log_invalidation(self, pattern: str, tags: List[str] = None):
        """Log cache invalidation for monitoring"""
        self.redis.lpush('cache:invalidation:log', json.dumps({
            'pattern': pattern,
            'tags': tags,
            'timestamp': datetime.now().isoformat()
        }))
        # Keep only last 1000 entries
        self.redis.ltrim('cache:invalidation:log', 0, 999)
```

---

## 8. Implementation Guide

### 8.1 Cache Tags

```python
# cache_tagging.py

class TaggedCache:
    """Cache with tag-based invalidation"""
    
    def __init__(self, redis_client):
        self.redis = redis_client
    
    def set(self, key: str, value, tags: List[str] = None, ttl: int = 3600):
        """Set cache value with tags"""
        # Store value
        self.redis.setex(key, ttl, value)
        
        # Add to tags
        if tags:
            for tag in tags:
                self.redis.sadd(f"tag:{tag}", key)
                # Set TTL on tag set as well
                self.redis.expire(f"tag:{tag}", ttl)
    
    def invalidate_by_tag(self, tag: str):
        """Invalidate all keys with a specific tag"""
        keys = self.redis.smembers(f"tag:{tag}")
        if keys:
            self.redis.delete(*keys)
        self.redis.delete(f"tag:{tag}")
        return len(keys)

# Usage
# Set with tags
cache.set(f"prod:{product_id}", product_data, tags=['product', f'category:{category_id}'], ttl=3600)

# Invalidate by tag
cache.invalidate_by_tag('product')  # All products
cache.invalidate_by_tag('category:5')  # Products in category 5
```

### 8.2 Emergency Cache Flush

```python
# emergency_flush.py

class EmergencyCacheFlush:
    """Emergency cache flushing utilities"""
    
    @staticmethod
    def flush_all():
        """WARNING: Flush all cache - use with extreme caution"""
        print("WARNING: Flushing all cache!")
        redis_client.flushall()
    
    @staticmethod
    def flush_db(db: int):
        """Flush specific database"""
        r = redis.Redis(host='localhost', port=6379, db=db)
        r.flushdb()
        print(f"Flushed database {db}")
    
    @staticmethod
    def flush_pattern(pattern: str):
        """Flush keys matching pattern"""
        keys = redis_client.keys(pattern)
        if keys:
            redis_client.delete(*keys)
            print(f"Deleted {len(keys)} keys matching {pattern}")
    
    @staticmethod
    def soft_flush():
        """Soft flush - only expired keys will be removed on next access"""
        # Set very low TTL on all keys
        for key in redis_client.keys():
            redis_client.expire(key, 60)  # Expire in 1 minute
        print("Soft flush scheduled - keys will expire in 60 seconds")
```

---

## 9. Monitoring & Debugging

### 9.1 Cache Hit Rate Monitoring

```python
# cache_monitoring.py

class CacheMonitor:
    """Monitor cache performance and hit rates"""
    
    def __init__(self, redis_client):
        self.redis = redis_client
        self.stats_key = "cache:stats"
    
    def record_hit(self, key: str):
        """Record cache hit"""
        self.redis.hincrby(f"{self.stats_key}:hits", key, 1)
    
    def record_miss(self, key: str):
        """Record cache miss"""
        self.redis.hincrby(f"{self.stats_key}:misses", key, 1)
    
    def get_hit_rate(self, key_pattern: str = None) -> dict:
        """Get cache hit rate statistics"""
        hits = self.redis.hgetall(f"{self.stats_key}:hits")
        misses = self.redis.hgetall(f"{self.stats_key}:misses")
        
        stats = {}
        all_keys = set(hits.keys()) | set(misses.keys())
        
        for key in all_keys:
            h = int(hits.get(key, 0))
            m = int(misses.get(key, 0))
            total = h + m
            hit_rate = (h / total * 100) if total > 0 else 0
            
            if key_pattern is None or key_pattern in key:
                stats[key] = {
                    'hits': h,
                    'misses': m,
                    'total': total,
                    'hit_rate': round(hit_rate, 2)
                }
        
        return stats
    
    def reset_stats(self):
        """Reset cache statistics"""
        self.redis.delete(f"{self.stats_key}:hits")
        self.redis.delete(f"{self.stats_key}:misses")
```

### 9.2 Debug Utilities

```python
# cache_debug.py

class CacheDebugger:
    """Debug utilities for cache"""
    
    @staticmethod
    def inspect_key(key: str):
        """Inspect a cache key"""
        ttl = redis_client.ttl(key)
        value_type = redis_client.type(key)
        memory = redis_client.memory_usage(key)
        
        print(f"Key: {key}")
        print(f"Type: {value_type}")
        print(f"TTL: {ttl} seconds")
        print(f"Memory: {memory} bytes")
        
        if value_type == 'string':
            print(f"Value: {redis_client.get(key)[:200]}...")
        elif value_type == 'hash':
            print(f"Fields: {redis_client.hlen(key)}")
            print(f"Sample: {redis_client.hgetall(key)}")
    
    @staticmethod
    def find_orphaned_keys():
        """Find potentially orphaned cache keys"""
        # Keys that haven't been accessed in a long time
        # Implementation depends on Redis keyspace notifications
        pass
    
    @staticmethod
    def generate_report():
        """Generate cache health report"""
        info = redis_client.info()
        
        report = {
            'used_memory': info['used_memory_human'],
            'total_keys': info['db0']['keys'] if 'db0' in info else 0,
            'keyspace_hits': info['keyspace_hits'],
            'keyspace_misses': info['keyspace_misses'],
            'hit_rate': (info['keyspace_hits'] / (info['keyspace_hits'] + info['keyspace_misses']) * 100) 
                        if (info['keyspace_hits'] + info['keyspace_misses']) > 0 else 0,
            'evicted_keys': info['evicted_keys'],
            'expired_keys': info['expired_keys']
        }
        
        return report
```

---

**Document End**
