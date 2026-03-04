# Redis Configuration Guide

**Document ID:** DB-014  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Guide | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Architecture Overview](#2-architecture-overview)
3. [Installation & Setup](#3-installation--setup)
4. [Configuration](#4-configuration)
5. [Data Structures](#5-data-structures)
6. [Caching Patterns](#6-caching-patterns)
7. [Session Management](#7-session-management)
8. [Pub/Sub Messaging](#8-pubsub-messaging)
9. [Monitoring & Maintenance](#9-monitoring--maintenance)

---

## 1. Executive Summary

### 1.1 Purpose
This document provides comprehensive Redis configuration guidelines for the Smart Distribution E-Commerce platform, covering caching, session management, message queuing, and real-time data processing.

### 1.2 Redis Use Cases

| Use Case | Purpose | Data Type |
|----------|---------|-----------|
| Product Cache | Fast product lookups | Hash, String |
| Session Store | User session data | Hash |
| Shopping Cart | Cart persistence | Hash |
| Rate Limiting | API throttling | String |
| Job Queue | Async task processing | List |
| Real-time Data | Inventory updates | Pub/Sub |
| Leaderboard | Best sellers | Sorted Set |
| Geospatial | Delivery zones | Geo |

### 1.3 Redis Specifications

| Parameter | Value |
|-----------|-------|
| Version | 7.2+ |
| Memory | 8GB (Production) |
| Persistence | RDB + AOF |
| Maxmemory Policy | allkeys-lru |
| Eviction | LRU |

---

## 2. Architecture Overview

```
┌──────────────────────────────────────────────────────────────────────┐
│                    REDIS ARCHITECTURE                                 │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                    REDIS CLUSTER (Optional)                     │ │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐        │ │
│  │  │ Master 1 │  │ Master 2 │  │ Master 3 │  │ Replica  │        │ │
│  │  │:6379    │  │:6380    │  │:6381    │  │  (HA)    │        │ │
│  │  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘        │ │
│  └───────┼─────────────┼─────────────┼─────────────┼──────────────┘ │
│          │             │             │             │                 │
│          └─────────────┴──────┬──────┴─────────────┘                 │
│                               │                                       │
│  ┌────────────────────────────┼──────────────────────────────────┐   │
│  │              APPLICATION LAYER                               │   │
│  │  ┌──────────┐ ┌──────────┐ │┌──────────┐ ┌──────────┐        │   │
│  │  │  Odoo    │ │ Next.js  │ ││  Celery  │ │ Workers  │        │   │
│  │  │  (Cache) │ │  (Cache) │ ││  (Queue) │ │ (Queue)  │        │   │
│  │  └──────────┘ └──────────┘ │└──────────┘ └──────────┘        │   │
│  │                            │                                   │   │
│  │  Key Prefixes:             │                                   │   │
│  │  • prod:*  - Product data  │                                   │   │
│  │  • sess:*  - Sessions      │                                   │   │
│  │  • cart:*  - Shopping carts│                                   │   │
│  │  • queue:* - Job queues    │                                   │   │
│  │  • rate:*  - Rate limiting │                                   │   │
│  └────────────────────────────┴──────────────────────────────────┘   │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 3. Installation & Setup

### 3.1 Redis Installation

```bash
# Install Redis 7.2
sudo apt update
sudo apt install -y redis-server

# Verify installation
redis-server --version
# Output: Redis server v=7.2.x

# Start Redis service
sudo systemctl enable redis-server
sudo systemctl start redis-server
sudo systemctl status redis-server
```

### 3.2 Configuration File

```bash
# Backup original config
sudo cp /etc/redis/redis.conf /etc/redis/redis.conf.backup

# Edit configuration
sudo nano /etc/redis/redis.conf
```

---

## 4. Configuration

### 4.1 redis.conf Configuration

```bash
# /etc/redis/redis.conf
# Smart Distribution E-Commerce Redis Configuration

#------------------------------------------------------------------------------
# NETWORK
#------------------------------------------------------------------------------
bind 127.0.0.1 ::1          # Listen on localhost and IPv6 localhost
protected-mode yes          # Enable protected mode
port 6379                   # Default port
tcp-backlog 511             # TCP listen() backlog
timeout 0                   # Close connection after idle (0 = never)
tcp-keepalive 300           # TCP keepalive

#------------------------------------------------------------------------------
# TLS/SSL (Production)
#------------------------------------------------------------------------------
# port 0
# tls-port 6379
# tls-cert-file /etc/redis/redis.crt
# tls-key-file /etc/redis/redis.key
# tls-ca-cert-file /etc/redis/ca.crt

#------------------------------------------------------------------------------
# GENERAL
#------------------------------------------------------------------------------
daemonize yes               # Run as daemon
supervised systemd          # Use systemd for supervision
pidfile /var/run/redis/redis-server.pid
loglevel notice             # Log level: debug, verbose, notice, warning
logfile /var/log/redis/redis-server.log
databases 16                # Number of databases

#------------------------------------------------------------------------------
# MEMORY MANAGEMENT
#------------------------------------------------------------------------------
maxmemory 8gb               # Maximum memory usage
maxmemory-policy allkeys-lru # Eviction policy when maxmemory reached
maxmemory-samples 5         # LRU samples for eviction

#------------------------------------------------------------------------------
# PERSISTENCE - RDB (Snapshotting)
#------------------------------------------------------------------------------
save 900 1                  # Save if 1+ keys changed in 900 seconds
save 300 10                 # Save if 10+ keys changed in 300 seconds
save 60 10000               # Save if 10000+ keys changed in 60 seconds

stop-writes-on-bgsave-error yes
rdbcompression yes          # Compress RDB files
rdbchecksum yes             # Verify RDB checksums
dbfilename dump.rdb         # RDB filename
dir /var/lib/redis          # Working directory

#------------------------------------------------------------------------------
# PERSISTENCE - AOF (Append Only File)
#------------------------------------------------------------------------------
appendonly yes              # Enable AOF
appendfilename "appendonly.aof"
appendfsync everysec        # fsync every second (balance performance/durability)
no-appendfsync-on-rewrite no
auto-aof-rewrite-percentage 100
auto-aof-rewrite-min-size 64mb
aof-load-truncated yes
aof-use-rdb-preamble yes    # Use RDB preamble in AOF

#------------------------------------------------------------------------------
# REPLICATION (for HA setup)
#------------------------------------------------------------------------------
# replicaof <masterip> <masterport>
# masterauth <master-password>
# replica-read-only yes

#------------------------------------------------------------------------------
# SECURITY
#------------------------------------------------------------------------------
# requirepass your-strong-password-here

#------------------------------------------------------------------------------
# CLIENTS
#------------------------------------------------------------------------------
maxclients 10000            # Maximum client connections

#------------------------------------------------------------------------------
# PERFORMANCE TUNING
#------------------------------------------------------------------------------
hash-max-ziplist-entries 512
hash-max-ziplist-value 64
list-max-ziplist-size -2
list-compress-depth 0
set-max-intset-entries 512
zset-max-ziplist-entries 128
zset-max-ziplist-value 64
hll-sparse-max-bytes 3000
stream-node-max-bytes 4096
stream-node-max-entries 100
activerehashing yes
client-output-buffer-limit normal 0 0 0
client-output-buffer-limit replica 256mb 64mb 60
client-output-buffer-limit pubsub 32mb 8mb 60
hz 10
dynamic-hz yes

#------------------------------------------------------------------------------
# LATENCY MONITORING
#------------------------------------------------------------------------------
latency-monitor-threshold 100

#------------------------------------------------------------------------------
# SLOW LOG
#------------------------------------------------------------------------------
slowlog-log-slower-than 10000   # Log commands slower than 10ms
slowlog-max-len 128             # Keep last 128 slow queries
```

### 4.2 Apply Configuration

```bash
# Restart Redis to apply changes
sudo systemctl restart redis-server

# Verify configuration
redis-cli CONFIG GET maxmemory
redis-cli CONFIG GET maxmemory-policy
redis-cli CONFIG GET appendonly
```

### 4.3 Redis Database Separation

| Database | Purpose |
|----------|---------|
| 0 | Default / General cache |
| 1 | Product cache |
| 2 | Session store |
| 3 | Shopping carts |
| 4 | Job queues (Celery) |
| 5 | Rate limiting |
| 6 | Real-time data |
| 7 | Analytics / Temp |

---

## 5. Data Structures

### 5.1 Key Naming Conventions

```
Format: {entity}:{identifier}:{attribute}

Examples:
prod:123:info          # Product ID 123 basic info
prod:123:stock         # Product ID 123 stock quantity
prod:123:price         # Product ID 123 pricing
sess:abc123:data       # Session abc123 data
cart:abc123:items      # Shopping cart for session abc123
queue:sync:pending     # Pending sync jobs
rate:ip:192.168.1.1    # Rate limit for IP
```

### 5.2 Product Cache Structure

```python
# Product caching implementation
import redis
import json
from typing import Optional, Dict

redis_client = redis.Redis(host='localhost', port=6379, db=1, decode_responses=True)

class ProductCache:
    CACHE_TTL = 3600  # 1 hour
    
    @staticmethod
    def get_product_key(product_id: int) -> str:
        return f"prod:{product_id}:info"
    
    @staticmethod
    def get_stock_key(product_id: int) -> str:
        return f"prod:{product_id}:stock"
    
    @classmethod
    def cache_product(cls, product_id: int, product_data: Dict) -> bool:
        """Cache product information"""
        key = cls.get_product_key(product_id)
        
        # Use Redis Hash for structured data
        redis_client.hset(key, mapping={
            'id': product_id,
            'name': product_data['name'],
            'sku': product_data['sku'],
            'price': product_data['price'],
            'category': product_data['category'],
            'description': product_data.get('description', ''),
            'image_url': product_data.get('image_url', ''),
            'data': json.dumps(product_data)  # Full data as JSON
        })
        
        # Set expiration
        redis_client.expire(key, cls.CACHE_TTL)
        return True
    
    @classmethod
    def get_product(cls, product_id: int) -> Optional[Dict]:
        """Get cached product"""
        key = cls.get_product_key(product_id)
        data = redis_client.hgetall(key)
        
        if data:
            # Refresh TTL on access
            redis_client.expire(key, cls.CACHE_TTL)
            return json.loads(data.get('data', '{}'))
        return None
    
    @classmethod
    def cache_stock(cls, product_id: int, quantity: int) -> bool:
        """Cache product stock level"""
        key = cls.get_stock_key(product_id)
        redis_client.set(key, quantity, ex=300)  # 5 minutes TTL
        return True
    
    @classmethod
    def get_stock(cls, product_id: int) -> Optional[int]:
        """Get cached stock"""
        key = cls.get_stock_key(product_id)
        value = redis_client.get(key)
        return int(value) if value else None
    
    @classmethod
    def invalidate_product(cls, product_id: int) -> bool:
        """Invalidate product cache"""
        pipe = redis_client.pipeline()
        pipe.delete(cls.get_product_key(product_id))
        pipe.delete(cls.get_stock_key(product_id))
        pipe.execute()
        return True
```

### 5.3 Session Store Structure

```python
# Session management with Redis
import redis
import secrets
import json
from datetime import datetime, timedelta

session_redis = redis.Redis(host='localhost', port=6379, db=2, decode_responses=True)

class SessionManager:
    SESSION_TTL = 86400  # 24 hours
    
    @classmethod
    def create_session(cls, user_id: int, user_data: dict) -> str:
        """Create new session"""
        session_id = secrets.token_urlsafe(32)
        
        session_data = {
            'user_id': user_id,
            'created_at': datetime.now().isoformat(),
            'last_accessed': datetime.now().isoformat(),
            'data': json.dumps(user_data)
        }
        
        key = f"sess:{session_id}"
        session_redis.hset(key, mapping=session_data)
        session_redis.expire(key, cls.SESSION_TTL)
        
        return session_id
    
    @classmethod
    def get_session(cls, session_id: str) -> Optional[dict]:
        """Get session data"""
        key = f"sess:{session_id}"
        data = session_redis.hgetall(key)
        
        if not data:
            return None
        
        # Update last accessed
        session_redis.hset(key, 'last_accessed', datetime.now().isoformat())
        session_redis.expire(key, cls.SESSION_TTL)
        
        return {
            'user_id': int(data.get('user_id')),
            'data': json.loads(data.get('data', '{}'))
        }
    
    @classmethod
    def delete_session(cls, session_id: str) -> bool:
        """Delete session"""
        key = f"sess:{session_id}"
        return session_redis.delete(key) > 0
    
    @classmethod
    def extend_session(cls, session_id: str) -> bool:
        """Extend session TTL"""
        key = f"sess:{session_id}"
        return session_redis.expire(key, cls.SESSION_TTL)
```

### 5.4 Shopping Cart Structure

```python
# Shopping cart implementation
import redis
import json
from typing import List, Dict

cart_redis = redis.Redis(host='localhost', port=6379, db=3, decode_responses=True)

class CartManager:
    CART_TTL = 604800  # 7 days
    
    @classmethod
    def get_cart_key(cls, session_id: str) -> str:
        return f"cart:{session_id}"
    
    @classmethod
    def add_item(cls, session_id: str, product_id: int, quantity: int, 
                 price: float, name: str) -> bool:
        """Add item to cart"""
        cart_key = cls.get_cart_key(session_id)
        item_key = f"item:{product_id}"
        
        # Check if item already exists
        existing = cart_redis.hget(cart_key, item_key)
        
        if existing:
            # Update quantity
            item = json.loads(existing)
            item['quantity'] += quantity
            item['updated_at'] = datetime.now().isoformat()
        else:
            # New item
            item = {
                'product_id': product_id,
                'name': name,
                'quantity': quantity,
                'price': price,
                'added_at': datetime.now().isoformat(),
                'updated_at': datetime.now().isoformat()
            }
        
        # Save to cart
        cart_redis.hset(cart_key, item_key, json.dumps(item))
        cart_redis.expire(cart_key, cls.CART_TTL)
        
        return True
    
    @classmethod
    def get_cart(cls, session_id: str) -> List[Dict]:
        """Get cart contents"""
        cart_key = cls.get_cart_key(session_id)
        items = cart_redis.hgetall(cart_key)
        
        cart_items = []
        total = 0
        
        for key, value in items.items():
            if key.startswith('item:'):
                item = json.loads(value)
                item['subtotal'] = item['quantity'] * item['price']
                total += item['subtotal']
                cart_items.append(item)
        
        return {
            'items': cart_items,
            'item_count': len(cart_items),
            'total': total
        }
    
    @classmethod
    def remove_item(cls, session_id: str, product_id: int) -> bool:
        """Remove item from cart"""
        cart_key = cls.get_cart_key(session_id)
        item_key = f"item:{product_id}"
        return cart_redis.hdel(cart_key, item_key) > 0
    
    @classmethod
    def clear_cart(cls, session_id: str) -> bool:
        """Clear entire cart"""
        cart_key = cls.get_cart_key(session_id)
        return cart_redis.delete(cart_key) > 0
```

---

## 6. Caching Patterns

### 6.1 Cache-Aside Pattern

```python
# Cache-aside (lazy loading) implementation
class CacheAside:
    def __init__(self, redis_client, ttl=3600):
        self.redis = redis_client
        self.ttl = ttl
    
    def get(self, key: str, loader_func, *args, **kwargs):
        """Get from cache or load from source"""
        # Try cache first
        cached = self.redis.get(key)
        if cached:
            return json.loads(cached)
        
        # Cache miss - load from source
        data = loader_func(*args, **kwargs)
        
        if data:
            # Store in cache
            self.redis.setex(key, self.ttl, json.dumps(data))
        
        return data
    
    def invalidate(self, key: str):
        """Invalidate cache key"""
        self.redis.delete(key)

# Usage
cache = CacheAside(redis_client, ttl=3600)

def get_product_from_db(product_id):
    # Database query
    return db.query(Product).filter_by(id=product_id).first()

# Get product (from cache or DB)
product = cache.get(f"prod:{product_id}", get_product_from_db, product_id)
```

### 6.2 Write-Through Pattern

```python
# Write-through cache implementation
class WriteThroughCache:
    def __init__(self, redis_client, db_session):
        self.redis = redis_client
        self.db = db_session
    
    def update_product(self, product_id: int, data: dict):
        """Update product in DB and cache"""
        # Update database
        product = self.db.query(Product).filter_by(id=product_id).first()
        for key, value in data.items():
            setattr(product, key, value)
        self.db.commit()
        
        # Update cache
        cache_key = f"prod:{product_id}"
        self.redis.setex(cache_key, 3600, json.dumps(product.to_dict()))
        
        return product
```

### 6.3 Cache Warming

```python
# Cache warming script
import redis
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

redis_client = redis.Redis(host='localhost', port=6379, db=1)

def warm_product_cache():
    """Pre-populate product cache"""
    engine = create_engine('postgresql://user:pass@localhost/db')
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # Get all active products
    products = session.query(Product).filter_by(active=True).all()
    
    pipe = redis_client.pipeline()
    
    for product in products:
        key = f"prod:{product.id}:info"
        pipe.hset(key, mapping={
            'id': product.id,
            'name': product.name,
            'sku': product.default_code,
            'price': str(product.list_price),
            'data': json.dumps(product.to_dict())
        })
        pipe.expire(key, 3600)
    
    pipe.execute()
    print(f"Warmed cache for {len(products)} products")

if __name__ == '__main__':
    warm_product_cache()
```

---

## 7. Session Management

### 7.1 Session Configuration

```python
# Flask-Session configuration
SESSION_TYPE = 'redis'
SESSION_REDIS = redis.from_url('redis://localhost:6379/2')
SESSION_PERMANENT = False
SESSION_USE_SIGNER = True
SESSION_KEY_PREFIX = 'flask_sess:'
PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
```

### 7.2 Distributed Session Management

```python
# Multi-server session handling
import redis.sentinel

# Sentinel configuration for HA
sentinel = redis.sentinel.Sentinel([
    ('sentinel1', 26379),
    ('sentinel2', 26379),
    ('sentinel3', 26379)
])

# Get Redis master
master = sentinel.master_for('mymaster', socket_timeout=0.5)

# Session store
class DistributedSessionStore:
    def __init__(self):
        self.redis = sentinel.master_for('mymaster', db=2)
    
    def get(self, session_id):
        return self.redis.get(f"sess:{session_id}")
    
    def set(self, session_id, data, ttl=86400):
        self.redis.setex(f"sess:{session_id}", ttl, data)
```

---

## 8. Pub/Sub Messaging

### 8.1 Real-time Inventory Updates

```python
# Publisher - Inventory change notifier
import redis
import json

redis_client = redis.Redis(host='localhost', port=6379, db=6)

class InventoryPublisher:
    CHANNEL = 'inventory:updates'
    
    @classmethod
    def publish_stock_change(cls, product_id: int, new_quantity: int):
        """Publish stock change event"""
        message = {
            'event': 'stock_update',
            'product_id': product_id,
            'quantity': new_quantity,
            'timestamp': datetime.now().isoformat()
        }
        
        redis_client.publish(cls.CHANNEL, json.dumps(message))
        
        # Also cache the update
        redis_client.setex(
            f"stock:{product_id}", 
            300,  # 5 minutes
            new_quantity
        )

# Subscriber - Channel sync listener
import redis
import json

class InventorySubscriber:
    def __init__(self):
        self.redis = redis.Redis(host='localhost', port=6379, db=6)
        self.pubsub = self.redis.pubsub()
    
    def subscribe(self):
        """Subscribe to inventory updates"""
        self.pubsub.subscribe('inventory:updates')
        
        for message in self.pubsub.listen():
            if message['type'] == 'message':
                data = json.loads(message['data'])
                self.handle_stock_update(data)
    
    def handle_stock_update(self, data):
        """Process stock update"""
        product_id = data['product_id']
        quantity = data['quantity']
        
        # Sync to marketplace channels
        sync_to_channels(product_id, quantity)
        
        print(f"Stock updated: Product {product_id} = {quantity}")
```

### 8.2 Order Event Broadcasting

```python
# Order event publisher
class OrderEventPublisher:
    CHANNEL = 'orders:events'
    
    @classmethod
    def publish_order_created(cls, order_id: int, order_data: dict):
        """Publish order created event"""
        message = {
            'event': 'order_created',
            'order_id': order_id,
            'data': order_data,
            'timestamp': datetime.now().isoformat()
        }
        redis_client.publish(cls.CHANNEL, json.dumps(message))
    
    @classmethod
    def publish_order_status_change(cls, order_id: int, old_status: str, new_status: str):
        """Publish status change event"""
        message = {
            'event': 'status_change',
            'order_id': order_id,
            'old_status': old_status,
            'new_status': new_status,
            'timestamp': datetime.now().isoformat()
        }
        redis_client.publish(cls.CHANNEL, json.dumps(message))
```

---

## 9. Monitoring & Maintenance

### 9.1 Redis Monitoring Commands

```bash
# Check Redis info
redis-cli INFO

# Memory usage
redis-cli INFO memory
redis-cli --bigkeys

# Connected clients
redis-cli CLIENT LIST

# Slow queries
redis-cli SLOWLOG GET 10

# Stats
redis-cli STATS

# Keyspace
redis-cli INFO keyspace
```

### 9.2 Health Check Script

```python
# redis_health_check.py
import redis
import sys

def check_redis_health():
    try:
        r = redis.Redis(host='localhost', port=6379, socket_timeout=5)
        
        # Check connection
        if not r.ping():
            print("CRITICAL: Redis ping failed")
            return False
        
        # Check memory
        info = r.info('memory')
        used_memory = info['used_memory'] / (1024**3)  # Convert to GB
        max_memory = info.get('maxmemory', 0) / (1024**3)
        
        if max_memory > 0:
            memory_pct = (used_memory / max_memory) * 100
            if memory_pct > 90:
                print(f"WARNING: Redis memory at {memory_pct:.1f}%")
        
        # Check connected clients
        clients = r.info('clients')
        connected = clients['connected_clients']
        if connected > 9000:
            print(f"WARNING: High client count: {connected}")
        
        # Check keyspace
        keyspace = r.info('keyspace')
        print(f"Keys in DB: {keyspace}")
        
        print("Redis health check passed")
        return True
        
    except redis.ConnectionError:
        print("CRITICAL: Cannot connect to Redis")
        return False
    except Exception as e:
        print(f"ERROR: {e}")
        return False

if __name__ == '__main__':
    if not check_redis_health():
        sys.exit(1)
```

### 9.3 Backup and Recovery

```bash
# Manual backup
redis-cli BGSAVE

# Copy RDB file
sudo cp /var/lib/redis/dump.rdb /backup/redis/dump-$(date +%Y%m%d).rdb

# Schedule daily backup
echo "0 2 * * * redis-cli BGSAVE && cp /var/lib/redis/dump.rdb /backup/redis/dump-$(date +\%Y\%m\%d).rdb" | sudo crontab -
```

---

**Document End**
