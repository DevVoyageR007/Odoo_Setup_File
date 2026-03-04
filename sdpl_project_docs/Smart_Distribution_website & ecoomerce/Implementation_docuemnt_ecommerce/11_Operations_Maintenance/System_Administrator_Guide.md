# System Administrator Guide
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-007-SAG |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Operations Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use - Restricted |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | SysAdmin Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | SysAdmin Lead | Complete guide | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Administrator Responsibilities](#2-administrator-responsibilities)
3. [System Access and Authentication](#3-system-access-and-authentication)
4. [Daily Administration Tasks](#4-daily-administration-tasks)
5. [User Management](#5-user-management)
6. [System Configuration](#6-system-configuration)
7. [Monitoring and Maintenance](#7-monitoring-and-maintenance)
8. [Security Administration](#8-security-administration)
9. [Troubleshooting](#9-troubleshooting)
10. [Emergency Procedures](#10-emergency-procedures)

---

## 1. Introduction

### 1.1 Purpose

This System Administrator Guide provides comprehensive instructions for administering the Smart Distribution D2C E-Commerce Platform. It covers all aspects of system administration required to maintain operational excellence.

### 1.2 Target Audience

This document is intended for:
- System Administrators (L2 Support)
- Infrastructure Engineers
- DevOps Engineers
- Database Administrators

### 1.3 Document Conventions

| Convention | Meaning |
|------------|---------|
| `code` | Commands or file paths |
| **Bold** | Important warnings or notes |
| ⚠️ | Warning - potential risk |
| 🔒 | Security-sensitive operation |
| 📝 | Action item or checklist |

---

## 2. Administrator Responsibilities

### 2.1 Core Responsibilities

| Area | Responsibility | Frequency |
|------|---------------|-----------|
| User Management | Account provisioning, access control | Daily |
| System Monitoring | Health checks, performance monitoring | Continuous |
| Security | Access reviews, patch management | Weekly |
| Backup | Backup verification, restore testing | Daily/Weekly |
| Incident Response | Troubleshooting, escalation | As needed |
| Documentation | Procedure updates, runbooks | Monthly |
| Capacity Planning | Resource monitoring, scaling | Monthly |

### 2.2 Access Requirements

| System | Access Level | Authentication |
|--------|--------------|----------------|
| Production Servers | SSH + Sudo | SSH Key + 2FA |
| Database | Read/Write | Certificate + Password |
| Odoo Backend | Admin Group | Password + 2FA |
| Kubernetes | cluster-admin | Kubeconfig + 2FA |
| AWS Console | Administrator | Password + MFA |
| Monitoring | Admin | Password + 2FA |

---

## 3. System Access and Authentication

### 3.1 SSH Access Configuration

#### SSH Key Setup

```bash
# Generate SSH key pair
ssh-keygen -t ed25519 -C "admin@smartdistributionbd.com" -f ~/.ssh/sd_admin

# Add key to SSH agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/sd_admin

# Copy public key to server (one-time setup)
ssh-copy-id -i ~/.ssh/sd_admin.pub admin@server-ip
```

#### SSH Config File

```bash
# ~/.ssh/config
Host sd-prod-*
    User admin
    IdentityFile ~/.ssh/sd_admin
    StrictHostKeyChecking yes
    UserKnownHostsFile ~/.ssh/known_hosts_sd
    ServerAliveInterval 60
    ServerAliveCountMax 3

Host sd-prod-web-01
    HostName 10.0.1.10

Host sd-prod-db-01
    HostName 10.0.2.10
    LocalForward 5433 localhost:5432
```

### 3.2 AWS Console Access

1. Navigate to: https://smartdistribution.awsapps.com/start
2. Enter credentials:
   - Username: `admin.username`
   - Password: [Your password]
3. Complete MFA challenge
4. Select appropriate account role

### 3.3 Kubernetes Access

```bash
# Configure kubectl
aws eks update-kubeconfig --region ap-southeast-1 --name sd-production

# Verify access
kubectl auth can-i '*' '*'

# Switch contexts
kubectl config use-context sd-production
kubectl config use-context sd-staging
```

---

## 4. Daily Administration Tasks

### 4.1 Morning Routine (08:00)

```bash
#!/bin/bash
# daily_admin_check.sh

echo "=== Daily Administration Check ==="
echo "Date: $(date)"
echo "Admin: $(whoami)"
echo ""

# Check 1: System resources
echo "--- System Resources ---"
ssh sd-prod-web-01 "df -h / && free -h && uptime"

# Check 2: Service status
echo "--- Service Status ---"
ssh sd-prod-web-01 "systemctl status odoo --no-pager"
ssh sd-prod-db-01 "systemctl status postgresql --no-pager"

# Check 3: Database connectivity
echo "--- Database Check ---"
psql -h localhost -p 5433 -U odoo -d smart_dist -c "SELECT version();"

# Check 4: Recent errors
echo "--- Recent Errors ---"
ssh sd-prod-web-01 "journalctl -u odoo --since '24 hours ago' | grep -i error | tail -20"

# Check 5: Backup status
echo "--- Backup Status ---"
aws s3 ls s3://sd-backups/database/ | tail -5

echo ""
echo "=== Check Complete ==="
```

### 4.2 Log Review Procedures

#### Application Logs

```bash
# Odoo logs
sudo tail -f /var/log/odoo/odoo.log | grep -E "ERROR|WARNING|CRITICAL"

# Nginx access logs
sudo tail -f /var/log/nginx/access.log | awk '{print $1, $4, $6, $7, $9, $10}'

# Nginx error logs
sudo tail -f /var/log/nginx/error.log

# System logs
sudo journalctl -u odoo -f
```

#### Log Analysis Commands

```bash
# Find most frequent errors
grep "ERROR" /var/log/odoo/odoo.log | awk '{print $6}' | sort | uniq -c | sort -rn | head -20

# Check for slow queries (> 1 second)
grep "query time" /var/log/odoo/odoo.log | awk '$5 > 1 {print $0}'

# Check failed login attempts
grep "Login failed" /var/log/odoo/odoo.log | wc -l

# Check 404 errors
awk '$9 == 404 {print $7}' /var/log/nginx/access.log | sort | uniq -c | sort -rn | head -20
```

### 4.3 Service Management

#### Odoo Service Control

```bash
# Check status
sudo systemctl status odoo

# Start/Stop/Restart
sudo systemctl start odoo
sudo systemctl stop odoo
sudo systemctl restart odoo

# Reload configuration
sudo systemctl reload odoo

# View service logs
sudo journalctl -u odoo -n 100 --no-pager

# Enable/disable auto-start
sudo systemctl enable odoo
sudo systemctl disable odoo
```

#### PostgreSQL Service Control

```bash
# Check status
sudo systemctl status postgresql

# Start/Stop/Restart
sudo systemctl start postgresql
sudo systemctl stop postgresql
sudo systemctl restart postgresql

# Reload configuration
sudo systemctl reload postgresql

# View recent logs
sudo tail -f /var/log/postgresql/postgresql-15-main.log
```

---

## 5. User Management

### 5.1 Odoo User Management

#### Creating Users

1. Navigate to: Settings → Users & Companies → Users
2. Click "Create"
3. Fill in required fields:
   - Name
   - Email Address
   - Phone (optional)
   - Company
4. Access Rights tab:
   - Select appropriate user type
   - Configure module permissions
5. Click "Save"
6. User receives activation email

#### Managing Permissions

| User Type | Typical Permissions | Use Case |
|-----------|-------------------|----------|
| Internal User | Limited module access | Regular employees |
| Portal User | Customer portal only | External partners |
| Public User | Read-only frontend | Anonymous visitors |
| Administrator | Full system access | IT staff only |

#### Password Policies

Configuration path: Settings → General Settings → Password Policy

| Setting | Recommended Value |
|---------|-------------------|
| Minimum Password Length | 12 characters |
| Minimum Digits | 2 |
| Minimum Uppercase | 1 |
| Minimum Lowercase | 1 |
| Minimum Special Characters | 1 |
| Password Expiration | 90 days |
| Prevent Previous Passwords | Last 5 |

### 5.2 Linux User Management

```bash
# Create new system user
sudo useradd -m -s /bin/bash username
sudo passwd username

# Add to sudo group
sudo usermod -aG sudo username

# Add to specific group
sudo usermod -aG odoo username

# Lock/unlock user
sudo passwd -l username  # Lock
sudo passwd -u username  # Unlock

# List user groups
groups username

# Remove user
sudo userdel -r username
```

---

## 6. System Configuration

### 6.1 Odoo Configuration

#### Configuration File Location
`/etc/odoo/odoo.conf`

#### Key Configuration Parameters

```ini
[options]
; Basic settings
admin_passwd = [strong_admin_password]
db_host = localhost
db_port = 5432
db_user = odoo
db_password = [database_password]
db_name = smart_dist

; Performance
cworkers = 4
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 8192
limit_time_cpu = 600
limit_time_real = 1200
max_cron_threads = 2

; Paths
addons_path = /opt/odoo/addons,/opt/odoo/custom-addons
logfile = /var/log/odoo/odoo.conf
log_level = info

; Security
csv_internal_sep = ,
pg_path = 
pidfile = 
proxy_mode = True
```

#### Configuration Reload

```bash
# After modifying odoo.conf
sudo systemctl reload odoo

# Or full restart if needed
sudo systemctl restart odoo
```

### 6.2 Database Configuration

#### PostgreSQL Configuration

File location: `/etc/postgresql/15/main/postgresql.conf`

Key parameters:

```conf
# Connection settings
listen_addresses = 'localhost,10.0.2.10'
max_connections = 200

# Memory settings
shared_buffers = 4GB
effective_cache_size = 12GB
work_mem = 20MB
maintenance_work_mem = 512MB

# Write performance
wal_buffers = 16MB
max_wal_size = 2GB
min_wal_size = 1GB
checkpoint_completion_target = 0.9

# Query planner
effective_io_concurrency = 200
random_page_cost = 1.1

# Logging
log_destination = 'stderr'
logging_collector = on
log_directory = 'log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_min_duration_statement = 1000
```

#### Database Reload

```bash
# Reload configuration
sudo -u postgres psql -c "SELECT pg_reload_conf();"

# Or restart (requires maintenance window)
sudo systemctl restart postgresql
```

### 6.3 Nginx Configuration

#### Site Configuration

File: `/etc/nginx/sites-available/smartdistribution`

```nginx
upstream odoo {
    server 127.0.0.1:8069;
}

upstream odoochat {
    server 127.0.0.1:8072;
}

server {
    listen 80;
    server_name shop.smartdistributionbd.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name shop.smartdistributionbd.com;

    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/smartdistributionbd.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/smartdistributionbd.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # Logging
    access_log /var/log/nginx/smartdistribution_access.log;
    error_log /var/log/nginx/smartdistribution_error.log;

    # Static files
    location /static/ {
        alias /opt/odoo/addons/web/static/;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # Proxy to Odoo
    location / {
        proxy_pass http://odoo;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_connect_timeout 600;
        proxy_send_timeout 600;
        proxy_read_timeout 600;
    }

    # Long polling
    location /longpolling {
        proxy_pass http://odoochat;
        proxy_set_header Host $host;
    }
}
```

#### Nginx Management

```bash
# Test configuration
sudo nginx -t

# Reload configuration
sudo systemctl reload nginx

# Full restart
sudo systemctl restart nginx

# View access log
sudo tail -f /var/log/nginx/access.log

# View error log
sudo tail -f /var/log/nginx/error.log
```

---

## 7. Monitoring and Maintenance

### 7.1 Prometheus Metrics

#### Query Examples

```promql
# CPU usage
100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

# Memory usage
100 * (1 - ((node_memory_MemAvailable_bytes or node_memory_MemFree_bytes) / node_memory_MemTotal_bytes))

# Disk usage
100 - ((node_filesystem_avail_bytes{mountpoint="/"} * 100) / node_filesystem_size_bytes{mountpoint="/"})

# Odoo requests rate
rate(odoo_http_requests_total[5m])

# Database connections
pg_stat_activity_count

# Slow queries
rate(pg_stat_statements_total_time_sum[5m])
```

### 7.2 Backup Procedures

#### Database Backup

```bash
#!/bin/bash
# backup_database.sh

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backup/database"
DB_NAME="smart_dist"
RETENTION_DAYS=30

# Create backup
pg_dump -h localhost -U odoo -Fc $DB_NAME > $BACKUP_DIR/${DB_NAME}_${DATE}.dump

# Compress
gzip $BACKUP_DIR/${DB_NAME}_${DATE}.dump

# Upload to S3
aws s3 cp $BACKUP_DIR/${DB_NAME}_${DATE}.dump.gz s3://sd-backups/database/

# Clean old backups locally
find $BACKUP_DIR -name "*.dump.gz" -mtime +$RETENTION_DAYS -delete

# Verify backup
aws s3 ls s3://sd-backups/database/${DB_NAME}_${DATE}.dump.gz
echo "Backup completed: ${DB_NAME}_${DATE}.dump.gz"
```

#### File System Backup

```bash
#!/bin/bash
# backup_files.sh

DATE=$(date +%Y%m%d_%H%M%S)
SOURCE_DIRS="/opt/odoo/filestore /etc/odoo /var/log/odoo"
BACKUP_FILE="/backup/files/files_${DATE}.tar.gz"

# Create archive
tar -czf $BACKUP_FILE $SOURCE_DIRS

# Upload to S3
aws s3 cp $BACKUP_FILE s3://sd-backups/files/

# Clean up
rm $BACKUP_FILE

echo "File backup completed: files_${DATE}.tar.gz"
```

### 7.3 Cron Job Management

```bash
# View current crontab
crontab -l

# Edit crontab
crontab -e

# Example crontab for admin
# Daily database backup at 2 AM
0 2 * * * /opt/scripts/backup_database.sh >> /var/log/backup.log 2>&1

# Weekly full backup on Sunday at 3 AM
0 3 * * 0 /opt/scripts/backup_full.sh >> /var/log/backup.log 2>&1

# Daily log rotation check
0 6 * * * /opt/scripts/logrotate_check.sh

# Health check every 5 minutes
*/5 * * * * /opt/scripts/health_check.sh
```

---

## 8. Security Administration

### 8.1 Access Control

#### Sudoers Configuration

File: `/etc/sudoers.d/odoo-admins`

```
# Odoo administrator privileges
%odoo-admins ALL=(ALL) NOPASSWD: /bin/systemctl * odoo
%odoo-admins ALL=(ALL) NOPASSWD: /bin/systemctl * postgresql
%odoo-admins ALL=(ALL) NOPASSWD: /bin/systemctl * nginx
%odoo-admins ALL=(ALL) NOPASSWD: /usr/bin/supervisorctl *
%odoo-admins ALL=(ALL) NOPASSWD: /bin/tail -f /var/log/odoo/*
%odoo-admins ALL=(ALL) NOPASSWD: /bin/cat /var/log/odoo/*
```

#### Firewall Configuration

```bash
# UFW (Ubuntu Firewall)
sudo ufw status verbose

# Allow specific ports
sudo ufw allow 22/tcp      # SSH
sudo ufw allow 80/tcp      # HTTP
sudo ufw allow 443/tcp     # HTTPS
sudo ufw allow 8069/tcp    # Odoo (internal only)
sudo ufw allow 5432/tcp    # PostgreSQL (internal only)

# Deny all other incoming
sudo ufw default deny incoming
sudo ufw default allow outgoing

# Enable firewall
sudo ufw enable
```

### 8.2 SSL Certificate Management

#### Certificate Renewal

```bash
# Manual renewal
sudo certbot renew --dry-run
sudo certbot renew

# Auto-renewal (usually enabled by default)
sudo systemctl status certbot.timer

# Force renewal
sudo certbot renew --force-renewal

# View certificates
sudo certbot certificates
```

### 8.3 Security Updates

```bash
# Check for security updates
sudo apt update
sudo apt list --upgradable | grep -i security

# Apply security updates only
sudo apt upgrade -y

# Or unattended-upgrades (automatic)
sudo apt install unattended-upgrades
sudo dpkg-reconfigure unattended-upgrades
```

---

## 9. Troubleshooting

### 9.1 Common Issues and Solutions

#### Issue: Odoo Won't Start

```bash
# Check logs
sudo journalctl -u odoo -n 100

# Check configuration
sudo -u odoo /opt/odoo/odoo-bin --config /etc/odoo/odoo.conf --test-enable

# Check port availability
sudo netstat -tlnp | grep 8069

# Check file permissions
sudo ls -la /opt/odoo/
sudo chown -R odoo:odoo /opt/odoo/

# Common fixes
sudo systemctl daemon-reload
sudo systemctl restart odoo
```

#### Issue: Database Connection Failed

```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Check connection
sudo -u odoo psql -h localhost -U odoo -d smart_dist -c "SELECT 1;"

# Check pg_hba.conf
cat /etc/postgresql/15/main/pg_hba.conf | grep -v "^#" | grep -v "^$"

# Check listening ports
sudo netstat -tlnp | grep 5432

# Restart PostgreSQL
sudo systemctl restart postgresql
```

#### Issue: High Memory Usage

```bash
# Check memory usage
free -h
top -o %MEM

# Check Odoo processes
ps aux | grep odoo

# Check database connections
sudo -u postgres psql -c "SELECT count(*) FROM pg_stat_activity;"

# Restart services if needed
sudo systemctl restart odoo
```

### 9.2 Performance Troubleshooting

```bash
# Check system load
uptime
cat /proc/loadavg

# Check disk I/O
iostat -x 1 10

# Check network
iftop
nethogs

# Database slow queries
sudo -u postgres psql -c "SELECT query, calls, mean_time FROM pg_stat_statements ORDER BY mean_time DESC LIMIT 10;"
```

---

## 10. Emergency Procedures

### 10.1 Emergency Contacts

| Role | Name | Phone | Email |
|------|------|-------|-------|
| Operations Manager | [Name] | +880-XXXX | ops.manager@smartdistributionbd.com |
| CTO | [Name] | +880-XXXX | cto@smartdistributionbd.com |
| Infrastructure Lead | [Name] | +880-XXXX | infra@smartdistributionbd.com |
| Database Administrator | [Name] | +880-XXXX | dba@smartdistributionbd.com |

### 10.2 Emergency Commands

#### Website Down

```bash
# 1. Check service status
sudo systemctl status odoo nginx postgresql

# 2. Check logs
sudo tail -n 50 /var/log/odoo/odoo.log
sudo tail -n 50 /var/log/nginx/error.log

# 3. Restart services
sudo systemctl restart odoo
sudo systemctl restart nginx
sudo systemctl restart postgresql

# 4. Verify
sudo systemctl status odoo nginx postgresql
curl -I http://localhost:8069
```

#### Database Recovery

```bash
# 1. Stop Odoo
sudo systemctl stop odoo

# 2. Restore database
pg_restore -h localhost -U odoo -d smart_dist --clean --if-exists /path/to/backup.dump

# 3. Start Odoo
sudo systemctl start odoo

# 4. Verify
sudo -u odoo psql -h localhost -U odoo -d smart_dist -c "SELECT count(*) FROM res_users;"
```

#### Security Incident

```bash
# 1. Isolate affected system
sudo ufw deny from [suspicious_ip]

# 2. Preserve logs
sudo cp /var/log/odoo/odoo.log /var/log/odoo/odoo.log.incident-$(date +%Y%m%d)
sudo cp /var/log/nginx/access.log /var/log/nginx/access.log.incident-$(date +%Y%m%d)

# 3. Check for unauthorized access
sudo grep "Failed password" /var/log/auth.log
sudo last -f /var/log/wtmp

# 4. Change compromised credentials immediately
sudo passwd [compromised_user]

# 5. Notify security team
# Send alert with preserved logs
```

---

**Document Owner:** System Administration Team  
**Next Review Date:** May 8, 2026  
**Classification:** Internal Use - Restricted

---
*End of System Administrator Guide*
