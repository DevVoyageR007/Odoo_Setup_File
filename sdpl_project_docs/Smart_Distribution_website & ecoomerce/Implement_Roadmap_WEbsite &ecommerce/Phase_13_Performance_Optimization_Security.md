# Phase 13: Performance Optimization & Security Hardening

**Duration:** Week 14 (5 days, 40 hours)
**Target Completion:** End of Week 14

---

## Phase Overview

### Objective

Optimize system performance for production scale including frontend optimization (code splitting, lazy loading, React.memo), backend optimization (database indexing, query optimization, API caching), implement CDN for static assets, harden security with 2FA, rate limiting, encryption, set up error tracking with Sentry, implement automated backups, and ensure infrastructure security for production deployment.

### Key Deliverables

- [ ] Frontend performance optimized (LCP < 2.5s)
- [ ] Code splitting and lazy loading implemented
- [ ] Database queries optimized with proper indexing
- [ ] Redis caching for API responses
- [ ] CDN configured for static assets (CloudFlare)
- [ ] 2FA authentication for admin users
- [ ] Rate limiting on all APIs
- [ ] SQL injection protection verified
- [ ] XSS prevention implemented
- [ ] HTTPS enforced with HSTS
- [ ] Sentry error tracking operational
- [ ] Automated database backups (daily)
- [ ] Infrastructure security hardened
- [ ] Security headers configured
- [ ] DDoS protection enabled

### Success Criteria

- PageSpeed score > 95
- LCP < 2.5s, FID < 100ms, CLS < 0.1
- Database query time < 100ms (95th percentile)
- API response time < 200ms
- CDN cache hit rate > 85%
- 2FA enforced for all admins
- Rate limits preventing abuse
- 0 SQL injection vulnerabilities
- 0 XSS vulnerabilities
- All traffic over HTTPS
- Errors tracked in Sentry
- Backups running daily
- Security audit passed
- Uptime > 99.5%

### Total Hours

**40 hours** across 10 milestones over 1 week

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 12 completed (testing done)
- [ ] All functionality working
- [ ] Production environment provisioned
- [ ] CDN account created (CloudFlare)
- [ ] Sentry account created
- [ ] Backup storage configured
- [ ] SSL certificates obtained

### Required Tools & Services

**Performance:**
- CloudFlare CDN
- Redis for caching
- Google PageSpeed Insights
- Lighthouse CLI

**Security:**
- Let's Encrypt for SSL
- OWASP ZAP
- Fail2ban
- ModSecurity WAF

**Monitoring:**
- Sentry for error tracking
- Prometheus for metrics
- Grafana for dashboards

---

## Milestones

### Milestone 13.1: Frontend Performance Optimization

**Objective:** Optimize React/Next.js frontend for maximum performance with code splitting, lazy loading, and React optimization techniques.

**Tasks:**

1. Implement code splitting
   ```typescript
   // pages/products/[slug].tsx
   import dynamic from 'next/dynamic'

   // Lazy load heavy components
   const ProductReviews = dynamic(() => import('@/components/ProductReviews'), {
     loading: () => <div>Loading reviews...</div>,
     ssr: false,
   })

   const RelatedProducts = dynamic(() => import('@/components/RelatedProducts'), {
     loading: () => <div>Loading...</div>,
   })

   export default function ProductPage({ product }) {
     return (
       <div>
         <ProductDetails product={product} />
         <ProductReviews productId={product.id} />
         <RelatedProducts category={product.category} />
       </div>
     )
   }
   ```

2. Optimize images with next/image
   ```typescript
   import Image from 'next/image'

   export default function ProductImage({ src, alt }) {
     return (
       <Image
         src={src}
         alt={alt}
         width={600}
         height={600}
         quality={85}
         placeholder="blur"
         blurDataURL="/placeholder.jpg"
         loading="lazy"
       />
     )
   }
   ```

3. Implement React.memo for components
   ```typescript
   import React from 'react'

   const ProductCard = React.memo(({ product, onAddToCart }) => {
     return (
       <div className="product-card">
         <h3>{product.name}</h3>
         <p>৳{product.price}</p>
         <button onClick={() => onAddToCart(product)}>Add to Cart</button>
       </div>
     )
   }, (prevProps, nextProps) => {
     return prevProps.product.id === nextProps.product.id
   })
   ```

4. Enable SWR for data fetching
5. Optimize bundle size
6. Implement virtual scrolling for lists
7. Remove unused dependencies
8. Enable compression

**Technologies Used:**
- Next.js dynamic imports
- React.memo
- SWR for caching
- next/image
- Bundle analyzer

**Time Estimate:** 5 hours

**Success Criteria:**
- Bundle size reduced by 30%
- LCP < 2.5s
- FID < 100ms
- CLS < 0.1
- Lighthouse score > 95

**Validation Steps:**
```bash
# Analyze bundle
npm run build
npx @next/bundle-analyzer

# Run Lighthouse
lighthouse http://localhost:3000 --view

# Check Core Web Vitals
# Use Chrome DevTools Performance tab
```

---

### Milestone 13.2: Database Query Optimization

**Objective:** Optimize PostgreSQL database queries with proper indexing, query optimization, and connection pooling.

**Tasks:**

1. Identify slow queries
   ```sql
   -- Enable slow query logging
   ALTER SYSTEM SET log_min_duration_statement = 100;
   SELECT pg_reload_conf();

   -- Find slow queries
   SELECT
       query,
       calls,
       total_time,
       mean_time,
       max_time
   FROM pg_stat_statements
   ORDER BY mean_time DESC
   LIMIT 20;
   ```

2. Create indexes for frequently queried columns
   ```sql
   -- Product queries
   CREATE INDEX idx_product_default_code ON product_product(default_code);
   CREATE INDEX idx_product_active ON product_template(active) WHERE active = true;
   CREATE INDEX idx_product_published ON product_template(is_published) WHERE is_published = true;

   -- Order queries
   CREATE INDEX idx_sale_order_date ON sale_order(date_order DESC);
   CREATE INDEX idx_sale_order_partner ON sale_order(partner_id, date_order);
   CREATE INDEX idx_sale_order_state ON sale_order(state);

   -- Stock queries
   CREATE INDEX idx_stock_quant_product ON stock_quant(product_id, location_id);
   CREATE INDEX idx_stock_quant_available ON stock_quant(product_id) WHERE quantity > 0;

   -- Marketplace queries
   CREATE INDEX idx_marketplace_order_id ON foodpanda_order(foodpanda_order_id);
   CREATE INDEX idx_marketplace_state ON foodpanda_order(state, create_date);
   ```

3. Optimize ORM queries
   ```python
   # Bad: N+1 query
   orders = self.env['sale.order'].search([])
   for order in orders:
       print(order.partner_id.name)  # Triggers query for each order

   # Good: Use prefetch
   orders = self.env['sale.order'].search([])
   orders.mapped('partner_id.name')  # Single query with JOIN

   # Use read() for specific fields
   orders = self.env['sale.order'].search([])
   order_data = orders.read(['name', 'partner_id', 'amount_total'])
   ```

4. Implement query result caching
5. Configure connection pooling
6. Run VACUUM and ANALYZE
7. Set up query monitoring

**Technologies Used:**
- PostgreSQL indexing
- pg_stat_statements
- Odoo ORM optimization
- PgBouncer for pooling

**Time Estimate:** 4 hours

**Success Criteria:**
- Query time < 100ms (95th percentile)
- No N+1 queries
- All foreign keys indexed
- VACUUM running automatically
- Connection pool configured

---

### Milestone 13.3: API Caching with Redis

**Objective:** Implement comprehensive Redis caching strategy for API responses to reduce database load.

**Tasks:**

1. Configure Redis caching middleware
   ```python
   # controllers/api/v1/products.py
   from functools import wraps
   import json

   def cache_response(expiry=300):
       def decorator(func):
           @wraps(func)
           def wrapper(*args, **kwargs):
               # Generate cache key
               cache_key = f"api:{func.__name__}:{json.dumps(kwargs, sort_keys=True)}"

               # Check cache
               cached = redis_client.get(cache_key)
               if cached:
                   return json.loads(cached)

               # Call function
               result = func(*args, **kwargs)

               # Cache result
               redis_client.setex(cache_key, expiry, json.dumps(result, default=str))

               return result
           return wrapper
       return decorator

   @http.route('/api/v1/products', type='http', auth='public', methods=['GET'])
   @cache_response(expiry=300)
   def list_products(self, **kwargs):
       # Product listing logic
       pass
   ```

2. Implement cache invalidation
3. Cache product catalog
4. Cache category tree
5. Cache customer data
6. Set appropriate TTLs
7. Monitor cache hit rate

**Technologies Used:**
- Redis
- Cache decorators
- Cache invalidation strategies

**Time Estimate:** 4 hours

**Success Criteria:**
- Cache hit rate > 80%
- API response time < 200ms
- Invalidation working correctly
- TTLs appropriate
- Memory usage optimized

---

### Milestone 13.4: CDN Configuration (CloudFlare)

**Objective:** Configure CloudFlare CDN for static assets, images, and caching with edge optimization.

**Tasks:**

1. Set up CloudFlare account and add domain
2. Configure DNS records
3. Enable CloudFlare CDN
4. Set up page rules
   ```
   Page Rule: *smartdistribution.com.bd/static/*
   - Cache Level: Cache Everything
   - Edge Cache TTL: 1 month
   - Browser Cache TTL: 1 day

   Page Rule: *smartdistribution.com.bd/_next/static/*
   - Cache Level: Cache Everything
   - Edge Cache TTL: 1 year
   - Browser Cache TTL: 1 year

   Page Rule: *smartdistribution.com.bd/api/*
   - Cache Level: Bypass
   ```

5. Enable Brotli compression
6. Configure image optimization
7. Set up cache purge automation
8. Enable HTTP/3 and 0-RTT

**Technologies Used:**
- CloudFlare CDN
- DNS management
- Edge caching
- Image optimization

**Time Estimate:** 3 hours

**Success Criteria:**
- CDN serving static assets
- Cache hit rate > 85%
- Global latency reduced
- Images optimized
- HTTP/3 enabled

---

### Milestone 13.5: Two-Factor Authentication (2FA)

**Objective:** Implement 2FA for admin users using TOTP (Time-based One-Time Password).

**Tasks:**

1. Install pyotp library
   ```bash
   pip install pyotp qrcode
   ```

2. Create 2FA model
   ```python
   # models/res_users.py
   import pyotp
   import qrcode
   import io
   import base64

   class ResUsers(models.Model):
       _inherit = 'res.users'

       totp_secret = fields.Char('TOTP Secret', copy=False)
       totp_enabled = fields.Boolean('2FA Enabled', default=False)

       def generate_totp_secret(self):
           self.totp_secret = pyotp.random_base32()
           return self.totp_secret

       def get_totp_qr_code(self):
           totp_uri = pyotp.totp.TOTP(self.totp_secret).provisioning_uri(
               name=self.email,
               issuer_name='Smart Distribution'
           )

           qr = qrcode.QRCode(version=1, box_size=10, border=5)
           qr.add_data(totp_uri)
           qr.make(fit=True)

           img = qr.make_image(fill_color="black", back_color="white")
           buffer = io.BytesIO()
           img.save(buffer, format='PNG')
           buffer.seek(0)

           return base64.b64encode(buffer.read()).decode()

       def verify_totp(self, token):
           totp = pyotp.TOTP(self.totp_secret)
           return totp.verify(token)
   ```

3. Create 2FA setup wizard
4. Modify login flow to check 2FA
5. Implement backup codes
6. Add 2FA enforcement for admin group
7. Create 2FA documentation

**Technologies Used:**
- pyotp for TOTP
- qrcode for QR generation
- Authenticator apps (Google/Microsoft)

**Time Estimate:** 4 hours

**Success Criteria:**
- 2FA setup working
- QR codes generated correctly
- Login flow enforcing 2FA
- Backup codes functional
- All admins enrolled

---

### Milestone 13.6: Rate Limiting & DDoS Protection

**Objective:** Implement rate limiting on APIs and enable DDoS protection to prevent abuse.

**Tasks:**

1. Implement rate limiting decorator
   ```python
   from functools import wraps
   import time

   def rate_limit(max_requests=100, window=60):
       """Rate limit decorator"""
       def decorator(func):
           @wraps(func)
           def wrapper(*args, **kwargs):
               # Get client IP
               ip = request.httprequest.remote_addr

               # Redis key
               key = f"rate_limit:{func.__name__}:{ip}"

               # Get current count
               current = redis_client.get(key)

               if current and int(current) >= max_requests:
                   return {
                       'error': 'Rate limit exceeded',
                       'retry_after': redis_client.ttl(key)
                   }, 429

               # Increment counter
               pipe = redis_client.pipeline()
               pipe.incr(key)
               pipe.expire(key, window)
               pipe.execute()

               return func(*args, **kwargs)
           return wrapper
       return decorator

   @http.route('/api/v1/products', type='http', auth='public')
   @rate_limit(max_requests=100, window=60)
   def list_products(self, **kwargs):
       pass
   ```

2. Configure Nginx rate limiting
3. Enable CloudFlare DDoS protection
4. Set up IP blocking rules
5. Implement request throttling
6. Create rate limit monitoring

**Technologies Used:**
- Redis for rate limiting
- Nginx limit_req
- CloudFlare DDoS protection
- IP blacklisting

**Time Estimate:** 3 hours

**Success Criteria:**
- Rate limits enforced
- Abuse attempts blocked
- DDoS protection active
- Monitoring showing blocks
- Legitimate traffic unaffected

---

### Milestone 13.7: Security Hardening

**Objective:** Harden application security with SQL injection prevention, XSS protection, CSRF tokens, security headers, and encryption.

**Tasks:**

1. Configure security headers
   ```nginx
   # nginx.conf
   add_header X-Frame-Options "SAMEORIGIN" always;
   add_header X-Content-Type-Options "nosniff" always;
   add_header X-XSS-Protection "1; mode=block" always;
   add_header Referrer-Policy "strict-origin-when-cross-origin" always;
   add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
   add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline';" always;
   add_header Permissions-Policy "geolocation=(), microphone=(), camera=()" always;
   ```

2. Verify parameterized queries (prevent SQL injection)
3. Implement XSS prevention
4. Enable CSRF protection
5. Encrypt sensitive data at rest
6. Secure cookie configuration
7. Implement content security policy
8. Run security audit

**Technologies Used:**
- Nginx security headers
- Odoo ORM (parameterized queries)
- CSRF tokens
- Encryption (AES-256)

**Time Estimate:** 4 hours

**Success Criteria:**
- Security headers configured
- 0 SQL injection vulnerabilities
- XSS protection working
- CSRF tokens validated
- Sensitive data encrypted
- Security audit passed

---

### Milestone 13.8: Error Tracking with Sentry

**Objective:** Set up Sentry for error tracking, performance monitoring, and alerting.

**Tasks:**

1. Install Sentry
   ```bash
   pip install sentry-sdk
   npm install @sentry/nextjs
   ```

2. Configure Sentry for Python
   ```python
   # __init__.py
   import sentry_sdk

   sentry_sdk.init(
       dsn="https://xxx@xxx.ingest.sentry.io/xxx",
       traces_sample_rate=0.1,
       environment="production",
   )
   ```

3. Configure Sentry for Next.js
   ```javascript
   // sentry.client.config.js
   import * as Sentry from '@sentry/nextjs'

   Sentry.init({
     dsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
     tracesSampleRate: 0.1,
     environment: process.env.NODE_ENV,
   })
   ```

4. Set up error boundaries
5. Configure alert rules
6. Test error reporting
7. Set up release tracking

**Technologies Used:**
- Sentry SDK
- Error boundaries
- Performance monitoring

**Time Estimate:** 3 hours

**Success Criteria:**
- Errors reported to Sentry
- Performance tracked
- Alerts configured
- Releases tracked
- Source maps uploaded

---

### Milestone 13.9: Automated Backup System

**Objective:** Implement automated daily backups of database, files, and configurations with retention policy.

**Tasks:**

1. Create backup script
   ```bash
   #!/bin/bash
   # backup.sh

   BACKUP_DIR="/backups"
   DATE=$(date +%Y%m%d_%H%M%S)
   DB_NAME="smart_distribution"

   # Database backup
   pg_dump $DB_NAME | gzip > $BACKUP_DIR/db_$DATE.sql.gz

   # Files backup
   tar -czf $BACKUP_DIR/files_$DATE.tar.gz /opt/odoo/data/filestore

   # Odoo config backup
   cp /etc/odoo/odoo.conf $BACKUP_DIR/odoo_conf_$DATE.conf

   # Delete backups older than 30 days
   find $BACKUP_DIR -type f -mtime +30 -delete

   # Upload to cloud storage (S3/Wasabi)
   aws s3 sync $BACKUP_DIR s3://smart-dist-backups/
   ```

2. Schedule with cron
   ```bash
   # Daily at 2 AM
   0 2 * * * /usr/local/bin/backup.sh
   ```

3. Configure cloud storage
4. Test backup restoration
5. Set up backup monitoring
6. Document recovery procedures

**Technologies Used:**
- pg_dump for PostgreSQL
- tar for files
- Cron for scheduling
- AWS S3 or Wasabi

**Time Estimate:** 3 hours

**Success Criteria:**
- Daily backups running
- Cloud upload working
- Retention policy enforced
- Recovery tested successfully
- Monitoring alerts set

---

### Milestone 13.10: Infrastructure Security & Final Audit

**Objective:** Harden infrastructure security and conduct final security audit before production.

**Tasks:**

1. Configure firewall (ufw)
   ```bash
   ufw default deny incoming
   ufw default allow outgoing
   ufw allow 22/tcp   # SSH
   ufw allow 80/tcp   # HTTP
   ufw allow 443/tcp  # HTTPS
   ufw enable
   ```

2. Disable root SSH login
3. Set up Fail2ban
4. Configure SSH key-only authentication
5. Update all packages
6. Run final security scan
7. Create security checklist
8. Document security procedures

**Technologies Used:**
- ufw (firewall)
- Fail2ban
- SSH hardening
- Security scanners

**Time Estimate:** 7 hours

**Success Criteria:**
- Firewall configured
- SSH hardened
- Fail2ban protecting services
- All packages updated
- Security scan passed
- Documentation complete

---

## Phase Completion Checklist

- [ ] Frontend optimized (PageSpeed > 95)
- [ ] Database queries optimized
- [ ] Redis caching implemented
- [ ] CDN configured and working
- [ ] 2FA enforced for admins
- [ ] Rate limiting active
- [ ] DDoS protection enabled
- [ ] Security headers configured
- [ ] SQL injection protection verified
- [ ] XSS prevention implemented
- [ ] Sentry tracking errors
- [ ] Automated backups running
- [ ] Infrastructure hardened
- [ ] Security audit passed
- [ ] Performance benchmarks met

## Next Steps

- **Phase 14:** Production deployment and DevOps setup
- Set up production servers
- Configure CI/CD pipeline
- Deploy to production

**Phase 13 Total Duration:** 40 hours (Week 14)
**Phase 13 Completion:** End of Week 14
