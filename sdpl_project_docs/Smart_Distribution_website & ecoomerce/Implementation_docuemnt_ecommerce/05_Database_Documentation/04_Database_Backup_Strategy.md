# Database Backup Strategy

**Document ID:** DB-004  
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
2. [Backup Architecture](#2-backup-architecture)
3. [Backup Types](#3-backup-types)
4. [Backup Schedule](#4-backup-schedule)
5. [Automated Backup Scripts](#5-automated-backup-scripts)
6. [Cloud Storage Configuration](#6-cloud-storage-configuration)
7. [Encryption & Security](#7-encryption--security)
8. [Backup Validation](#8-backup-validation)
9. [Monitoring & Alerting](#9-monitoring--alerting)
10. [Retention Policy](#10-retention-policy)

---

## 1. Executive Summary

### 1.1 Purpose
This document defines the comprehensive backup strategy for the Smart Distribution E-Commerce PostgreSQL database, ensuring data protection, business continuity, and regulatory compliance.

### 1.2 Backup Objectives

| Objective | Target | Measurement |
|-----------|--------|-------------|
| Recovery Point Objective (RPO) | < 1 hour | Maximum data loss acceptable |
| Recovery Time Objective (RTO) | < 4 hours | Time to restore and resume operations |
| Backup Success Rate | > 99% | Successful backups per month |
| Backup Validation | Weekly | Verified restorable backups |

### 1.3 Backup Strategy Summary

| Backup Type | Frequency | Retention | Storage Location |
|-------------|-----------|-----------|------------------|
| Full Database Dump | Daily | 30 days | S3 + Local |
| Incremental WAL | Continuous | 7 days | S3 |
| Point-in-Time | On-demand | 30 days | S3 |
| Schema-only | Weekly | 90 days | S3 |
| Configuration | On-change | 1 year | Git + S3 |

---

## 2. Backup Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                    BACKUP ARCHITECTURE                                │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                   PostgreSQL Primary                            │ │
│  │                    smart_distribution_prod                      │ │
│  └───────────────────────┬────────────────────────────────────────┘ │
│                          │                                           │
│          ┌───────────────┼───────────────┐                          │
│          │               │               │                          │
│          ▼               ▼               ▼                          │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐                │
│  │ pg_dump      │ │  WAL Archive │ │ pgBackRest   │                │
│  │ (Daily Full) │ │  (Continuous)│ │ (Enterprise) │                │ │
│  └──────┬───────┘ └──────┬───────┘ └──────┬───────┘                │
│         │                │                │                         │
│         └────────────────┼────────────────┘                         │
│                          │                                          │
│                          ▼                                          │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                    LOCAL BACKUP STORAGE                         │ │
│  │              /backup/postgresql/ (7-day retention)              │ │
│  └───────────────────────┬────────────────────────────────────────┘ │
│                          │                                           │
│                          ▼                                           │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                    CLOUD STORAGE (AWS S3)                       │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐              │ │
│  │  │  Daily      │ │   Weekly    │ │   Monthly   │              │ │
│  │  │  (30 days)  │ │  (90 days)  │ │  (1 year)   │              │ │
│  │  └─────────────┘ └─────────────┘ └─────────────┘              │ │
│  │                                                                  │ │
│  │  Bucket: smartdist-db-backups                                   │ │
│  │  Regions: ap-southeast-1 (Primary)                              │ │
│  │           ap-south-1 (Replication)                              │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 3. Backup Types

### 3.1 Full Logical Backup (pg_dump)

**Purpose:** Complete database dump for disaster recovery
**Frequency:** Daily at 02:00 AM
**Format:** Custom format (.dump) with compression

```bash
#!/bin/bash
# daily_full_backup.sh

# Configuration
DB_NAME="smart_distribution_prod"
BACKUP_DIR="/backup/postgresql/daily"
S3_BUCKET="smartdist-db-backups"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="${DB_NAME}_full_${DATE}.dump"

# Create backup directory
mkdir -p ${BACKUP_DIR}

# Perform full backup with pg_dump
echo "Starting full backup at $(date)"
pg_dump \
    -h localhost \
    -U postgres \
    -d ${DB_NAME} \
    -F c \                          # Custom format
    -Z 9 \                          # Maximum compression
    -j 4 \                          # Parallel jobs
    -v \                           # Verbose
    -f ${BACKUP_DIR}/${BACKUP_FILE} \
    2>> ${BACKUP_DIR}/backup.log

# Check if backup succeeded
if [ $? -eq 0 ]; then
    echo "Full backup completed: ${BACKUP_FILE}"
    
    # Upload to S3
    aws s3 cp ${BACKUP_DIR}/${BACKUP_FILE} \
        s3://${S3_BUCKET}/daily/ \
        --storage-class STANDARD_IA
    
    # Verify S3 upload
    if [ $? -eq 0 ]; then
        echo "Backup uploaded to S3 successfully"
        # Remove local copy (keep only last 7 days)
        find ${BACKUP_DIR} -name "*.dump" -mtime +7 -delete
    else
        echo "ERROR: S3 upload failed"
        exit 1
    fi
else
    echo "ERROR: Backup failed"
    exit 1
fi
```

### 3.2 Incremental WAL Archiving

**Purpose:** Point-in-time recovery capability
**Frequency:** Continuous (real-time)
**Retention:** 7 days on local, 30 days on S3

```ini
# postgresql.conf WAL archiving settings
wal_level = replica
archive_mode = on
archive_command = 'test ! -f /backup/postgresql/wal/%f && cp %p /backup/postgresql/wal/%f && aws s3 cp /backup/postgresql/wal/%f s3://smartdist-db-backups/wal/ --storage-class STANDARD'
archive_timeout = 300
```

### 3.3 Schema-Only Backup

**Purpose:** Database structure without data
**Frequency:** Weekly (Sundays at 03:00 AM)
**Use Case:** Development environment setup, schema comparison

```bash
#!/bin/bash
# weekly_schema_backup.sh

DB_NAME="smart_distribution_prod"
BACKUP_DIR="/backup/postgresql/schema"
S3_BUCKET="smartdist-db-backups"
DATE=$(date +%Y%m%d)

# Schema-only backup
pg_dump \
    -h localhost \
    -U postgres \
    -d ${DB_NAME} \
    -s \                           # Schema only
    -v \
    -f ${BACKUP_DIR}/schema_${DATE}.sql

# Backup specific schemas
for SCHEMA in public ecommerce inventory sales; do
    pg_dump \
        -h localhost \
        -U postgres \
        -d ${DB_NAME} \
        -n ${SCHEMA} \
        -s \
        -f ${BACKUP_DIR}/schema_${SCHEMA}_${DATE}.sql
done

# Upload to S3
aws s3 sync ${BACKUP_DIR}/ s3://${S3_BUCKET}/schema/
```

### 3.4 Specific Table Backups

**Purpose:** Critical table backup for quick recovery
**Tables:** ecommerce_order, ecommerce_sync_log, ecommerce_customer_profile

```bash
#!/bin/bash
# critical_tables_backup.sh

DB_NAME="smart_distribution_prod"
BACKUP_DIR="/backup/postgresql/tables"
S3_BUCKET="smartdist-db-backups"
DATE=$(date +%Y%m%d_%H%M%S)

CRITICAL_TABLES=(
    "ecommerce_order"
    "ecommerce_order_line"
    "ecommerce_sync_log"
    "ecommerce_customer_profile"
    "ecommerce_product_mapping"
)

for TABLE in "${CRITICAL_TABLES[@]}"; do
    BACKUP_FILE="table_${TABLE}_${DATE}.dump"
    
    pg_dump \
        -h localhost \
        -U postgres \
        -d ${DB_NAME} \
        -t ${TABLE} \
        -F c \
        -Z 9 \
        -f ${BACKUP_DIR}/${BACKUP_FILE}
    
    # Upload to S3
    aws s3 cp ${BACKUP_DIR}/${BACKUP_FILE} \
        s3://${S3_BUCKET}/tables/${TABLE}/ \
        --storage-class STANDARD_IA
done
```

---

## 4. Backup Schedule

### 4.1 Cron Schedule

```bash
# /etc/cron.d/postgresql-backup
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin

# Full database backup - Daily at 2:00 AM
0 2 * * * postgres /usr/local/bin/daily_full_backup.sh >> /var/log/postgresql/backup.log 2>&1

# Critical tables backup - Every 6 hours
0 */6 * * * postgres /usr/local/bin/critical_tables_backup.sh >> /var/log/postgresql/backup.log 2>&1

# Schema backup - Weekly on Sunday at 3:00 AM
0 3 * * 0 postgres /usr/local/bin/weekly_schema_backup.sh >> /var/log/postgresql/backup.log 2>&1

# Configuration backup - Daily at 1:00 AM
0 1 * * * postgres /usr/local/bin/config_backup.sh >> /var/log/postgresql/backup.log 2>&1

# Cleanup old backups - Daily at 4:00 AM
0 4 * * * postgres /usr/local/bin/cleanup_old_backups.sh >> /var/log/postgresql/backup.log 2>&1

# Backup verification - Weekly on Saturday at 5:00 AM
0 5 * * 6 postgres /usr/local/bin/verify_backup.sh >> /var/log/postgresql/backup.log 2>&1
```

### 4.2 Backup Calendar

| Time | Sunday | Monday | Tuesday | Wednesday | Thursday | Friday | Saturday |
|------|--------|--------|---------|-----------|----------|--------|----------|
| 01:00 | Config | Config | Config | Config | Config | Config | Config |
| 02:00 | Full | Full | Full | Full | Full | Full | Full |
| 03:00 | Schema | - | - | - | - | - | - |
| 04:00 | Cleanup | Cleanup | Cleanup | Cleanup | Cleanup | Cleanup | Cleanup |
| 05:00 | - | - | - | - | - | - | Verify |
| Every 6h | Tables | Tables | Tables | Tables | Tables | Tables | Tables |

---

## 5. Automated Backup Scripts

### 5.1 Main Backup Script

```bash
#!/bin/bash
# /usr/local/bin/postgresql_backup.sh

# Smart Distribution PostgreSQL Backup Script
# Usage: postgresql_backup.sh [full|schema|config|tables]

set -euo pipefail

# Configuration
readonly DB_NAME="smart_distribution_prod"
readonly DB_USER="postgres"
readonly BACKUP_BASE_DIR="/backup/postgresql"
readonly S3_BUCKET="smartdist-db-backups"
readonly S3_REGION="ap-southeast-1"
readonly RETENTION_DAYS=7
readonly LOG_FILE="/var/log/postgresql/backup.log"

# Date and timestamp
readonly DATE=$(date +%Y%m%d)
readonly TIMESTAMP=$(date +%Y%m%d_%H%M%S)
readonly HOSTNAME=$(hostname)

# Logging function
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a ${LOG_FILE}
}

# Error handling
error_exit() {
    log "ERROR: $1"
    # Send alert
    echo "Backup failed on ${HOSTNAME}: $1" | mail -s "Backup Failure Alert" dba@smartdistributionbd.com
    exit 1
}

# Check prerequisites
check_prerequisites() {
    # Check if PostgreSQL is running
    if ! pg_isready -q; then
        error_exit "PostgreSQL is not running"
    fi
    
    # Check disk space (need at least 50GB free)
    AVAILABLE=$(df ${BACKUP_BASE_DIR} | awk 'NR==2 {print $4}')
    if [ ${AVAILABLE} -lt 52428800 ]; then
        error_exit "Insufficient disk space for backup"
    fi
    
    # Check AWS credentials
    if ! aws sts get-caller-identity > /dev/null 2>&1; then
        error_exit "AWS credentials not configured"
    fi
}

# Full backup
full_backup() {
    log "Starting full backup..."
    
    local backup_dir="${BACKUP_BASE_DIR}/daily"
    local backup_file="${DB_NAME}_full_${TIMESTAMP}.dump"
    local backup_path="${backup_dir}/${backup_file}"
    
    mkdir -p ${backup_dir}
    
    # Perform backup
    pg_dump \
        -h localhost \
        -U ${DB_USER} \
        -d ${DB_NAME} \
        -F c \
        -Z 9 \
        -j 4 \
        -v \
        -f ${backup_path} \
        2>> ${LOG_FILE} || error_exit "pg_dump failed"
    
    # Get backup size
    local backup_size=$(du -h ${backup_path} | cut -f1)
    log "Full backup completed: ${backup_file} (${backup_size})"
    
    # Calculate checksum
    local checksum=$(md5sum ${backup_path} | cut -d' ' -f1)
    echo "${checksum} ${backup_file}" > ${backup_path}.md5
    
    # Upload to S3
    log "Uploading to S3..."
    aws s3 cp ${backup_path} s3://${S3_BUCKET}/daily/ \
        --storage-class STANDARD_IA \
        --metadata "checksum=${checksum},hostname=${HOSTNAME}" || error_exit "S3 upload failed"
    
    aws s3 cp ${backup_path}.md5 s3://${S3_BUCKET}/daily/ || error_exit "S3 upload failed (md5)"
    
    log "Full backup uploaded to S3 successfully"
    
    # Cleanup old local backups
    find ${backup_dir} -name "*.dump" -mtime +${RETENTION_DAYS} -delete
    find ${backup_dir} -name "*.md5" -mtime +${RETENTION_DAYS} -delete
    
    # Update backup metadata
    cat > ${BACKUP_BASE_DIR}/last_backup_info.json << EOF
{
    "type": "full",
    "timestamp": "${TIMESTAMP}",
    "file": "${backup_file}",
    "size": "${backup_size}",
    "checksum": "${checksum}",
    "hostname": "${HOSTNAME}"
}
EOF
}

# Schema backup
schema_backup() {
    log "Starting schema backup..."
    
    local backup_dir="${BACKUP_BASE_DIR}/schema"
    local backup_file="schema_${TIMESTAMP}.sql"
    local backup_path="${backup_dir}/${backup_file}"
    
    mkdir -p ${backup_dir}
    
    pg_dump \
        -h localhost \
        -U ${DB_USER} \
        -d ${DB_NAME} \
        -s \
        -v \
        -f ${backup_path} \
        2>> ${LOG_FILE} || error_exit "Schema backup failed"
    
    aws s3 cp ${backup_path} s3://${S3_BUCKET}/schema/ \
        --storage-class STANDARD_IA || error_exit "S3 upload failed"
    
    log "Schema backup completed"
}

# Configuration backup
config_backup() {
    log "Starting configuration backup..."
    
    local backup_dir="${BACKUP_BASE_DIR}/config/${DATE}"
    mkdir -p ${backup_dir}
    
    # Backup PostgreSQL configuration
    cp /etc/postgresql/15/main/postgresql.conf ${backup_dir}/
    cp /etc/postgresql/15/main/pg_hba.conf ${backup_dir}/
    cp /etc/postgresql/15/main/pg_ident.conf ${backup_dir}/
    
    # Backup PgBouncer configuration
    cp /etc/pgbouncer/pgbouncer.ini ${backup_dir}/ 2>/dev/null || true
    cp /etc/pgbouncer/userlist.txt ${backup_dir}/ 2>/dev/null || true
    
    # Backup Odoo configuration
    cp /etc/odoo/odoo.conf ${backup_dir}/ 2>/dev/null || true
    
    # Create archive
    tar -czf ${backup_dir}.tar.gz -C ${BACKUP_BASE_DIR}/config ${DATE}
    rm -rf ${backup_dir}
    
    aws s3 cp ${backup_dir}.tar.gz s3://${S3_BUCKET}/config/ \
        --storage-class STANDARD_IA || error_exit "S3 upload failed"
    
    log "Configuration backup completed"
}

# Main execution
case "${1:-full}" in
    full)
        check_prerequisites
        full_backup
        ;;
    schema)
        check_prerequisites
        schema_backup
        ;;
    config)
        config_backup
        ;;
    *)
        echo "Usage: $0 [full|schema|config]"
        exit 1
        ;;
esac

log "Backup process completed successfully"
exit 0
```

### 5.2 Backup Verification Script

```bash
#!/bin/bash
# /usr/local/bin/verify_backup.sh

# Backup verification script - runs weekly

readonly S3_BUCKET="smartdist-db-backups"
readonly VERIFY_DIR="/backup/postgresql/verify"
readonly LOG_FILE="/var/log/postgresql/backup_verify.log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a ${LOG_FILE}
}

# Create verify directory
mkdir -p ${VERIFY_DIR}
cd ${VERIFY_DIR}

# Get latest backup from S3
log "Downloading latest backup for verification..."
LATEST_BACKUP=$(aws s3 ls s3://${S3_BUCKET}/daily/ --recursive | sort | tail -n 1 | awk '{print $4}')

if [ -z "${LATEST_BACKUP}" ]; then
    log "ERROR: No backup found in S3"
    exit 1
fi

BACKUP_FILE=$(basename ${LATEST_BACKUP})
log "Verifying backup: ${BACKUP_FILE}"

# Download backup
aws s3 cp s3://${S3_BUCKET}/${LATEST_BACKUP} ${VERIFY_DIR}/

# Download checksum
aws s3 cp s3://${S3_BUCKET}/${LATEST_BACKUP}.md5 ${VERIFY_DIR}/ 2>/dev/null || true

# Verify checksum
if [ -f "${BACKUP_FILE}.md5" ]; then
    log "Verifying checksum..."
    if md5sum -c ${BACKUP_FILE}.md5; then
        log "Checksum verified successfully"
    else
        log "ERROR: Checksum verification failed"
        exit 1
    fi
fi

# Verify backup integrity with pg_restore
log "Testing backup integrity..."
if pg_restore --list ${BACKUP_FILE} > /dev/null 2>&1; then
    log "Backup integrity check passed"
else
    log "ERROR: Backup integrity check failed"
    exit 1
fi

# Optional: Test restore to temporary database
log "Testing restore to temporary database..."
TEMP_DB="verify_temp_$(date +%s)"
sudo -u postgres psql -c "CREATE DATABASE ${TEMP_DB};" 2>/dev/null || true

if pg_restore -h localhost -U postgres -d ${TEMP_DB} --exit-on-error ${BACKUP_FILE} 2>> ${LOG_FILE}; then
    log "Restore test passed successfully"
    
    # Count tables
    TABLE_COUNT=$(sudo -u postgres psql -d ${TEMP_DB} -Atc "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='public';")
    log "Restored database contains ${TABLE_COUNT} tables"
    
    # Cleanup
    sudo -u postgres psql -c "DROP DATABASE ${TEMP_DB};"
else
    log "ERROR: Restore test failed"
    sudo -u postgres psql -c "DROP DATABASE IF EXISTS ${TEMP_DB};"
    exit 1
fi

# Cleanup verify directory
rm -rf ${VERIFY_DIR}/*

log "Backup verification completed successfully"

# Send success notification
echo "Weekly backup verification completed successfully. Latest backup: ${BACKUP_FILE}" | \
    mail -s "Backup Verification Success" dba@smartdistributionbd.com
```

---

## 6. Cloud Storage Configuration

### 6.1 AWS S3 Bucket Setup

```bash
# Create S3 bucket
aws s3 mb s3://smartdist-db-backups --region ap-southeast-1

# Enable versioning
aws s3api put-bucket-versioning \
    --bucket smartdist-db-backups \
    --versioning-configuration Status=Enabled

# Enable encryption
aws s3api put-bucket-encryption \
    --bucket smartdist-db-backups \
    --server-side-encryption-configuration '{
        "Rules": [{
            "ApplyServerSideEncryptionByDefault": {
                "SSEAlgorithm": "AES256"
            },
            "BucketKeyEnabled": true
        }]
    }'

# Set lifecycle policy for cost optimization
cat > /tmp/lifecycle_policy.json << 'EOF'
{
    "Rules": [
        {
            "ID": "TransitionToIA",
            "Status": "Enabled",
            "Filter": {
                "Prefix": "daily/"
            },
            "Transitions": [
                {
                    "Days": 30,
                    "StorageClass": "STANDARD_IA"
                },
                {
                    "Days": 90,
                    "StorageClass": "GLACIER"
                }
            ],
            "Expiration": {
                "Days": 365
            }
        },
        {
            "ID": "DeleteOldVersions",
            "Status": "Enabled",
            "Filter": {},
            "NoncurrentVersionExpiration": {
                "NoncurrentDays": 30
            }
        }
    ]
}
EOF

aws s3api put-bucket-lifecycle-configuration \
    --bucket smartdist-db-backups \
    --lifecycle-configuration file:///tmp/lifecycle_policy.json

# Block public access
aws s3api put-public-access-block \
    --bucket smartdist-db-backups \
    --public-access-block-configuration \
        BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
```

### 6.2 Cross-Region Replication

```bash
# Create replica bucket in different region
aws s3 mb s3://smartdist-db-backups-replica --region ap-south-1

# Enable versioning on replica
aws s3api put-bucket-versioning \
    --bucket smartdist-db-backups-replica \
    --versioning-configuration Status=Enabled

# Setup replication configuration
cat > /tmp/replication_config.json << 'EOF'
{
    "Role": "arn:aws:iam::ACCOUNT_ID:role/S3ReplicationRole",
    "Rules": [
        {
            "ID": "BackupReplication",
            "Status": "Enabled",
            "Priority": 1,
            "DeleteMarkerReplication": {
                "Status": "Enabled"
            },
            "Destination": {
                "Bucket": "arn:aws:s3:::smartdist-db-backups-replica",
                "StorageClass": "STANDARD_IA"
            }
        }
    ]
}
EOF

aws s3api put-bucket-replication \
    --bucket smartdist-db-backups \
    --replication-configuration file:///tmp/replication_config.json
```

---

## 7. Encryption & Security

### 7.1 Backup Encryption

```bash
#!/bin/bash
# Encrypted backup script using GPG

DB_NAME="smart_distribution_prod"
BACKUP_DIR="/backup/postgresql/encrypted"
GPG_KEY="backup@smartdistributionbd.com"
DATE=$(date +%Y%m%d_%H%M%S)

# Create encrypted backup
pg_dump \
    -h localhost \
    -U postgres \
    -d ${DB_NAME} \
    -F c \
    -Z 9 | \
    gpg --encrypt --recipient ${GPG_KEY} --trust-model always \
    > ${BACKUP_DIR}/${DB_NAME}_${DATE}.dump.gpg

# Upload encrypted backup
aws s3 cp ${BACKUP_DIR}/${DB_NAME}_${DATE}.dump.gpg \
    s3://smartdist-db-backups/encrypted/ \
    --sse AES256
```

### 7.2 IAM Policy for Backup User

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObject",
                "s3:GetObject",
                "s3:DeleteObject",
                "s3:ListBucket",
                "s3:GetObjectVersion"
            ],
            "Resource": [
                "arn:aws:s3:::smartdist-db-backups",
                "arn:aws:s3:::smartdist-db-backups/*"
            ]
        }
    ]
}
```

---

## 8. Backup Validation

### 8.1 Automated Verification Checklist

| Check | Method | Frequency |
|-------|--------|-----------|
| Backup file exists | File size check | After each backup |
| Checksum verification | md5sum | After each backup |
| Archive integrity | pg_restore --list | Weekly |
| Test restore | Restore to temp DB | Monthly |
| Data consistency | Row count comparison | Monthly |

### 8.2 Validation Report

```bash
#!/bin/bash
# generate_backup_report.sh

REPORT_FILE="/backup/postgresql/reports/backup_report_$(date +%Y%m%d).html"
mkdir -p $(dirname ${REPORT_FILE})

cat > ${REPORT_FILE} << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <title>Backup Report - $(date +%Y-%m-%d)</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #4CAF50; color: white; }
        .success { color: green; }
        .failure { color: red; }
    </style>
</head>
<body>
    <h1>Smart Distribution - Database Backup Report</h1>
    <p>Generated: $(date)</p>
    
    <h2>Latest Backups</h2>
    <table>
        <tr>
            <th>Type</th>
            <th>Date</th>
            <th>Size</th>
            <th>Status</th>
            <th>Location</th>
        </tr>
EOF

# Add backup entries
aws s3 ls s3://smartdist-db-backups/daily/ --recursive | tail -5 | while read line; do
    DATE=$(echo $line | awk '{print $1" "$2}')
    SIZE=$(echo $line | awk '{print $3}')
    FILE=$(echo $line | awk '{print $4}')
    echo "<tr><td>Full</td><td>${DATE}</td><td>${SIZE}</td><td class='success'>OK</td><td>S3</td></tr>" >> ${REPORT_FILE}
done

cat >> ${REPORT_FILE} << 'EOF'
    </table>
    
    <h2>Storage Summary</h2>
    <pre>
EOF

aws s3 ls s3://smartdist-db-backups --recursive --human-readable --summarize >> ${REPORT_FILE}

cat >> ${REPORT_FILE} << 'EOF'
    </pre>
</body>
</html>
EOF

# Email report
mail -s "Backup Report $(date +%Y-%m-%d)" -A ${REPORT_FILE} dba@smartdistributionbd.com < /dev/null
```

---

## 9. Monitoring & Alerting

### 9.1 Backup Monitoring Dashboard

```yaml
# Prometheus alert rules
- alert: BackupNotRun
  expr: time() - pg_backup_last_successful_timestamp > 90000
  for: 5m
  labels:
    severity: critical
  annotations:
    summary: "Database backup has not run in 24 hours"

- alert: BackupFailed
  expr: pg_backup_last_status != 0
  for: 1m
  labels:
    severity: critical
  annotations:
    summary: "Database backup failed"

- alert: BackupSizeAnomaly
  expr: |
    (
      pg_backup_size_bytes / 
      avg_over_time(pg_backup_size_bytes[7d])
    ) > 1.5 or (
      pg_backup_size_bytes / 
      avg_over_time(pg_backup_size_bytes[7d])
    ) < 0.5
  for: 1h
  labels:
    severity: warning
  annotations:
    summary: "Backup size anomaly detected"
```

### 9.2 Alert Channels

| Alert Type | Channel | Response Time |
|------------|---------|---------------|
| Backup Failed | Email + SMS | Immediate |
| Backup Verification Failed | Email | 1 hour |
| Storage 80% Full | Email | 4 hours |
| S3 Upload Failed | Email + Slack | Immediate |

---

## 10. Retention Policy

### 10.1 Retention Matrix

| Backup Type | Local Retention | S3 Standard | S3 IA | Glacier | Delete |
|-------------|-----------------|-------------|-------|---------|--------|
| Full Daily | 7 days | 30 days | 90 days | 1 year | 2 years |
| Schema | - | 30 days | 90 days | 1 year | 2 years |
| Config | 30 days | 90 days | 1 year | - | 2 years |
| WAL Files | 7 days | 30 days | - | - | 30 days |

### 10.2 Automated Cleanup

```bash
#!/bin/bash
# cleanup_old_backups.sh

S3_BUCKET="smartdist-db-backups"

# Cleanup old S3 objects based on lifecycle policy
# S3 lifecycle handles most cleanup, this is for manual cleanup

# Delete backups older than 2 years
aws s3api list-objects-v2 \
    --bucket ${S3_BUCKET} \
    --prefix daily/ \
    --query 'Contents[?LastModified<=`'$(date -d '2 years ago' +%Y-%m-%d)'`].[Key]' \
    --output text | while read key; do
    if [ ! -z "$key" ]; then
        echo "Deleting old backup: $key"
        aws s3 rm s3://${S3_BUCKET}/$key
    fi
done

# Cleanup local backups older than retention
find /backup/postgresql/daily -name "*.dump" -mtime +7 -delete
find /backup/postgresql/schema -name "*.sql" -mtime +30 -delete
```

---

**Document End**
