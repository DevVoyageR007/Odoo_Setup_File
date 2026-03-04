# Common Issues and Solutions
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-014-CIS |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Support Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Support Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Support Lead | Complete guide | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Website Issues](#2-website-issues)
3. [Account & Login Issues](#3-account--login-issues)
4. [Order & Payment Issues](#4-order--payment-issues)
5. [Product & Inventory Issues](#5-product--inventory-issues)
6. [Integration Issues](#6-integration-issues)
7. [Performance Issues](#7-performance-issues)
8. [Quick Reference](#8-quick-reference)

---

## 1. Introduction

### 1.1 Purpose

This document provides a quick reference for common issues encountered in the Smart Distribution E-Commerce Platform and their solutions.

### 1.2 Issue Categories

| Category | Frequency | Priority |
|----------|-----------|----------|
| Website Issues | High | Medium |
| Account Issues | Medium | High |
| Order Issues | High | Critical |
| Payment Issues | Medium | Critical |
| Integration Issues | Low | Medium |

---

## 2. Website Issues

### Issue 2.1: Website Not Loading

**Symptoms:**
- Browser shows "This site can't be reached"
- Connection timeout
- DNS error

**Solutions:**

| Step | Action | Command/Check |
|------|--------|---------------|
| 1 | Check domain status | `whois smartdistributionbd.com` |
| 2 | Check DNS resolution | `nslookup shop.smartdistributionbd.com` |
| 3 | Check server status | `ping server-ip` |
| 4 | Check service status | `sudo systemctl status nginx` |
| 5 | Check error logs | `sudo tail /var/log/nginx/error.log` |

**Quick Fix:**
```bash
# Restart nginx
sudo systemctl restart nginx

# Clear DNS cache locally
# Windows: ipconfig /flushdns
# Mac: sudo dscacheutil -flushcache
```

### Issue 2.2: Slow Page Loading

**Symptoms:**
- Pages take > 5 seconds to load
- Images loading slowly
- Timeouts on heavy pages

**Solutions:**

1. **Clear caches:**
```bash
# Clear Odoo cache
sudo rm -rf /opt/odoo/filestore/.openerp_cache/*

# Clear nginx cache
sudo rm -rf /var/cache/nginx/*
sudo systemctl reload nginx

# Clear Redis cache
redis-cli FLUSHDB
```

2. **Check CDN status:**
- Verify CloudFlare status
- Check cache hit ratio in CloudFlare dashboard

3. **Optimize assets:**
- Ensure static files are minified
- Enable gzip compression
- Verify image optimization

### Issue 2.3: 404 Errors on Pages

**Symptoms:**
- "Page not found" errors
- Broken links
- Missing products

**Solutions:**

| Check | Solution |
|-------|----------|
| URL correct? | Verify URL format |
| Product active? | Check product status in Odoo |
| Route exists? | Verify page/route in Odoo |
| Nginx config? | Check location blocks |

**Odoo-specific:**
```
Settings -> Technical -> Database Structure -> Models
Verify model exists and has proper access rights
```

### Issue 2.4: SSL/Certificate Errors

**Symptoms:**
- "Your connection is not private"
- Certificate expired warnings
- Mixed content warnings

**Solutions:**

```bash
# Check certificate expiry
echo | openssl s_client -servername shop.smartdistributionbd.com -connect shop.smartdistributionbd.com:443 2>/dev/null | openssl x509 -noout -dates

# Renew certificate
sudo certbot renew --force-renewal

# Test SSL configuration
sudo nginx -t

# Reload nginx
sudo systemctl reload nginx
```

---

## 3. Account & Login Issues

### Issue 3.1: Cannot Login

**Symptoms:**
- "Wrong login/password"
- Login page refreshes
- Session expires immediately

**Solutions:**

| Step | Action | Details |
|------|--------|---------|
| 1 | Check credentials | Verify username/password |
| 2 | Clear cookies | Clear browser cookies for domain |
| 3 | Check account status | Verify account is active |
| 4 | Reset password | Use password reset link |
| 5 | Check 2FA | Verify 2FA code if enabled |

**Admin reset:**
```sql
-- Reset password via database
UPDATE res_users 
SET password = 'new_password',
    password_crypt = NULL 
WHERE login = 'user@example.com';
```

### Issue 3.2: Session Keeps Expiring

**Symptoms:**
- Logged out frequently
- "Session expired" message
- Need to login repeatedly

**Solutions:**

1. **Check session configuration:**
```ini
# /etc/odoo/odoo.conf
session_gc = 10000
session_lifetime = 720  # 12 hours in minutes
```

2. **Clear old sessions:**
```bash
# Remove old session files
find /opt/odoo/sessions -type f -mtime +7 -delete
```

3. **Check Redis session storage:**
```bash
# Verify Redis connection
redis-cli ping

# Check session keys
redis-cli KEYS "session:*" | wc -l
```

### Issue 3.3: Account Locked

**Symptoms:**
- "Account locked" message
- Cannot login after multiple attempts
- Admin shows account as locked

**Solution:**
```bash
# Unlock account via Odoo
# Settings -> Users -> Select User -> Action -> Unlock

# Or via database
UPDATE res_users 
SET login_attempts = 0 
WHERE login = 'user@example.com';
```

---

## 4. Order & Payment Issues

### Issue 4.1: Cannot Complete Checkout

**Symptoms:**
- Checkout button not working
- Error at payment step
- Order not created

**Solutions:**

1. **Check cart:**
- Verify products are in stock
- Check shipping address is valid
- Verify minimum order amount

2. **Check payment configuration:**
```
Settings -> Website -> Payment Acquirers
Verify payment methods are enabled and configured
```

3. **Check for JavaScript errors:**
- Open browser console (F12)
- Check for red error messages

### Issue 4.2: Payment Failed

**Symptoms:**
- "Payment declined" message
- Money deducted but order not confirmed
- Payment timeout

**Solutions:**

| Issue | Solution |
|-------|----------|
| Insufficient funds | Contact customer |
| Bank declined | Advise customer to contact bank |
| Gateway timeout | Retry payment or use alternative method |
| Webhook failed | Check webhook logs, process manually |

**Check payment status:**
```bash
# Check SSLCommerz transaction
# Login to SSLCommerz merchant panel
# Search by order ID

# Check Odoo payment records
sudo -u postgres psql -d smart_dist -c "
SELECT name, amount, state, acquirer_reference 
FROM payment_transaction 
WHERE reference LIKE '%ORDER-XXX%';"
```

### Issue 4.3: Order Not Syncing to ERP

**Symptoms:**
- Order on website but not in Odoo
- Missing in warehouse system
- Delayed confirmation email

**Solutions:**

1. **Check queue status:**
```bash
# Check Celery queue
sudo celery -A sd_ecommerce inspect active
sudo celery -A sd_ecommerce inspect reserved

# Check for failed tasks
redis-cli LRANGE celery 0 10
```

2. **Process stuck orders:**
```python
# Odoo shell
sudo -u odoo ./odoo-bin shell -c /etc/odoo/odoo.conf -d smart_dist

# In shell:
orders = env['sale.order'].search([('state', '=', 'draft'), ('date_order', '<', fields.Datetime.now() - timedelta(hours=1))])
for order in orders:
    order.action_confirm()
env.cr.commit()
```

---

## 5. Product & Inventory Issues

### Issue 5.1: Product Shows Out of Stock

**Symptoms:**
- Available product shows as out of stock
- Cannot add to cart
- Wrong quantity displayed

**Solutions:**

1. **Check inventory in Odoo:**
```
Inventory -> Products -> Select Product
Check "On Hand" quantity
Check "Forecasted" quantity
```

2. **Force inventory sync:**
```python
# Update product availability
sudo -u odoo ./odoo-bin shell -c /etc/odoo/odoo.conf -d smart_dist

# In shell:
product = env['product.product'].search([('default_code', '=', 'SKU123')])
product._compute_quantities()
env.cr.commit()
```

3. **Clear website cache:**
```bash
# Clear product cache
redis-cli DEL "product:SKU123"
```

### Issue 5.2: Price Not Updating

**Symptoms:**
- Old price shown on website
- Discount not applied
- Wrong price in cart

**Solutions:**

1. **Update pricelist:**
```
Sales -> Products -> Pricelists
Verify pricelist rules and validity dates
```

2. **Clear cache:**
```bash
# Clear Odoo cache
sudo rm -rf /opt/odoo/filestore/.openerp_cache/*

# Restart Odoo
sudo systemctl restart odoo
```

### Issue 5.3: Product Images Not Showing

**Symptoms:**
- Broken image icons
- Images not loading
- Wrong image displayed

**Solutions:**

| Check | Solution |
|-------|----------|
| File exists? | Check filestore directory |
| Permissions? | `sudo chown -R odoo:odoo /opt/odoo/filestore` |
| Image format? | Verify JPG/PNG format |
| URL correct? | Check image URL in browser dev tools |

**Regenerate images:**
```bash
# Update product images
sudo -u odoo ./odoo-bin shell -c /etc/odoo/odoo.conf -d smart_dist

# In shell:
products = env['product.template'].search([])
for product in products:
    if product.image_1920:
        product.write({'image_1920': product.image_1920})
env.cr.commit()
```

---

## 6. Integration Issues

### Issue 6.1: Marketplace Orders Not Importing

**Symptoms:**
- Orders from Rokomari/Foodpanda not appearing
- Missing orders in Odoo
- Sync delays

**Solutions:**

1. **Check integration status:**
```bash
# Check connector logs
sudo tail -f /var/log/odoo/odoo.log | grep -i "marketplace\|connector"

# Check last sync time
sudo -u postgres psql -d smart_dist -c "
SELECT name, last_sync_date 
FROM marketplace_account 
WHERE active = true;"
```

2. **Force sync:**
```
Settings -> Technical -> Automation -> Scheduled Actions
Run "Marketplace Import Orders" manually
```

### Issue 6.2: Courier Integration Failing

**Symptoms:**
- Cannot generate shipping labels
- Tracking numbers not received
- Delivery status not updating

**Solutions:**

| Step | Action |
|------|--------|
| 1 | Check courier API status |
| 2 | Verify API credentials in Odoo |
| 3 | Test connection in integration settings |
| 4 | Check order address format |
| 5 | Retry label generation |

**Manual label generation:**
```
Sales -> Orders -> Select Order -> Action -> Create Shipping Label
```

---

## 7. Performance Issues

### Issue 7.1: Website Slow During Peak Hours

**Symptoms:**
- Slow response during sales/promotions
- High server load
- Database connection errors

**Solutions:**

1. **Scale horizontally:**
```bash
# Add more Odoo workers
# Edit /etc/odoo/odoo.conf
workers = 8  # Increase from default

# Or add more servers to load balancer
```

2. **Enable read-only database routing:**
```python
# Route read queries to replica
# Configure in Odoo
```

3. **Enable caching:**
```bash
# Clear and warm cache
redis-cli FLUSHDB
# Access popular pages to populate cache
```

### Issue 7.2: Database Queries Slow

**Symptoms:**
- Page load time > 10 seconds
- Timeout errors
- High database CPU

**Solutions:**

1. **Identify slow queries:**
```sql
SELECT query, calls, mean_time 
FROM pg_stat_statements 
ORDER BY mean_time DESC 
LIMIT 10;
```

2. **Add missing indexes:**
```sql
-- Example: Add index for common query
CREATE INDEX CONCURRENTLY idx_sale_order_date_partner 
ON sale_order(date_order, partner_id);
```

3. **Update statistics:**
```sql
ANALYZE sale_order;
ANALYZE product_template;
```

---

## 8. Quick Reference

### 8.1 Emergency Commands

```bash
# Restart all services
sudo systemctl restart odoo nginx postgresql redis

# Check all service statuses
sudo systemctl status odoo nginx postgresql redis

# View recent errors
sudo tail -n 100 /var/log/odoo/odoo.log

# Database connection test
psql -h localhost -U odoo -d smart_dist -c "SELECT 1;"

# Clear all caches
redis-cli FLUSHDB
sudo rm -rf /opt/odoo/filestore/.openerp_cache/*
sudo systemctl reload nginx

# Backup before fix
sudo -u postgres pg_dump smart_dist > /backup/emergency_$(date +%Y%m%d).sql
```

### 8.2 Support Escalation

| Issue Type | L1 Action | Escalate to L2 If |
|------------|-----------|-------------------|
| Login issues | Password reset | Account corruption |
| Order issues | Check status | Database issues |
| Payment issues | Verify gateway | API problems |
| Performance | Clear cache | Infrastructure |

### 8.3 Contact Information

| Role | Contact | When to Contact |
|------|---------|-----------------|
| L1 Support | support@smartdistributionbd.com | Initial issues |
| L2 Support | l2@smartdistributionbd.com | Escalated issues |
| Operations | ops@smartdistributionbd.com | System-wide issues |
| Emergency | +880-XXXX | Critical outages |

---

**Document Owner:** Support Team  
**Next Review Date:** May 8, 2026

---
*End of Common Issues and Solutions*
