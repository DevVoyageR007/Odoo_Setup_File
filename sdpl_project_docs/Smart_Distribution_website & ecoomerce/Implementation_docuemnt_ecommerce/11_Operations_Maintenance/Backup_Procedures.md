# Backup Procedures
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-011-BKP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Operations Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use - Restricted |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Ops Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Ops Lead | Complete procedures | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Backup Strategy Overview](#2-backup-strategy-overview)
3. [Database Backup Procedures](#3-database-backup-procedures)
4. [File System Backup Procedures](#4-file-system-backup-procedures)
5. [Configuration Backup Procedures](#5-configuration-backup-procedures)
6. [Backup Verification](#6-backup-verification)
7. [Backup Retention](#7-backup-retention)
8. [Recovery Procedures](#8-recovery-procedures)
9. [Disaster Recovery Testing](#9-disaster-recovery-testing)

---

## 1. Introduction

### 1.1 Purpose

This document defines comprehensive backup procedures for the Smart Distribution E-Commerce Platform, ensuring data protection and business continuity.

### 1.2 Backup Objectives

| Metric | Target | Measurement |
|--------|--------|-------------|
| Recovery Point Objective (RPO) | 1 hour | Maximum data loss acceptable |
| Recovery Time Objective (RTO) | 4 hours | Maximum downtime acceptable |
| Backup Success Rate | 99.9% | Successful backups / Total backups |
| Restore Test Frequency | Monthly | Verified recoverability |

---

## 2. Backup Strategy Overview

### 2.1 Backup Types

| Type | Frequency | Method | Storage Location |
|------|-----------|--------|------------------|
| Database Full | Daily | pg_dump | S3 + Local |
| Database Incremental | Continuous | WAL Archiving | S3 |
| File System | Daily | rsync/tar | S3 + Local |
| Configuration | Daily | tar | S3 + Git |
| Application Code | On deploy | git | GitHub + S3 |

### 2.2 Backup Schedule

| Time (UTC+6) | Backup Type | Systems | Duration |
|--------------|-------------|---------|----------|
| 02:00 | Database Full | PostgreSQL | 30 min |
| 02:30 | File System | Odoo filestore | 20 min |
| 03:00 | Configuration | All configs | 10 min |
| Continuous | WAL Archive | PostgreSQL | Ongoing |
| Weekly (Sun) | Full System | All servers | 2 hours |

---

## 3. Database Backup Procedures

### 3.1 Full Database Backup

```bash
#!/bin/bash
# database_full_backup.sh

set -e

# Configuration
DB_NAME="smart_dist"
DB_USER="odoo"
DB_HOST="localhost"
BACKUP_DIR="/backup/database"
S3_BUCKET="s3://sd-backups/database"
DATE=$(date +%Y%m%d_%H%M%S)
RETENTION_DAYS=30

echo "=== Database Full Backup Started: $DATE ==="

# Create backup directory
mkdir -p $BACKUP_DIR

# Pre-backup checks
echo "Running pre-backup checks..."
if ! pg_isready -h $DB_HOST -U $DB_USER > /dev/null 2>&1; then
    echo "ERROR: Database is not ready"
    exit 1
fi

# Create backup
echo "Creating database backup..."
BACKUP_FILE="${BACKUP_DIR}/${DB_NAME}_${DATE}.dump"
pg_dump -h $DB_HOST -U $DB_USER -Fc -v \
    --blobs \
    --verbose \
    --file=$BACKUP_FILE $DB_NAME

# Verify backup file
if [ ! -f "$BACKUP_FILE" ]; then
    echo "ERROR: Backup file not created"
    exit 1
fi

# Compress backup
echo "Compressing backup..."
gzip -f $BACKUP_FILE
BACKUP_FILE="${BACKUP_FILE}.gz"

# Calculate checksum
echo "Calculating checksum..."
cd $BACKUP_DIR
md5sum $(basename $BACKUP_FILE) > ${BACKUP_FILE}.md5

# Upload to S3
echo "Uploading to S3..."
aws s3 cp $BACKUP_FILE $S3_BUCKET/
aws s3 cp ${BACKUP_FILE}.md5 $S3_BUCKET/

# Verify S3 upload
echo "Verifying S3 upload..."
if aws s3 ls $S3_BUCKET/$(basename $BACKUP_FILE) > /dev/null 2>&1; then
    echo "Upload successful"
    
    # Clean up local backup after successful upload
    rm $BACKUP_FILE ${BACKUP_FILE}.md5
else
    echo "ERROR: S3 upload verification failed"
    exit 1
fi

# Clean old backups
echo "Cleaning old backups..."
find $BACKUP_DIR -name "*.dump.gz" -mtime +$RETENTION_DAYS -delete
find $BACKUP_DIR -name "*.md5" -mtime +$RETENTION_DAYS -delete

# S3 lifecycle policy handles remote retention

echo "=== Database Full Backup Completed ==="
echo "Backup: ${DB_NAME}_${DATE}.dump.gz"
echo "Size: $(aws s3 ls $S3_BUCKET/${DB_NAME}_${DATE}.dump.gz | awk '{print $3}') bytes"
```

### 3.2 Continuous WAL Archiving

#### Configuration

```ini
# postgresql.conf
wal_level = replica
archive_mode = on
archive_command = 'aws s3 cp %p s3://sd-backups/wal/%f'
archive_timeout = 300
max_wal_size = 2GB
min_wal_size = 1GB
wal_keep_size = 1GB
```

#### WAL Archive Monitoring

```bash
#!/bin/bash
# check_wal_archive.sh

WAL_DIR="/var/lib/postgresql/15/main/pg_wal"
ARCHIVE_DIR="s3://sd-backups/wal/"

echo "=== WAL Archive Status ==="

# Check local WAL files
echo "Local WAL files:"
ls -lh $WAL_DIR/archive_status/ | wc -l

# Check S3 archive
echo "Archived WAL files in S3:"
aws s3 ls $ARCHIVE_DIR | tail -5

# Check for archive failures
echo "Recent archive failures in log:"
sudo grep "archive command failed" /var/log/postgresql/postgresql-15-main.log | tail -5
```

### 3.3 Object-Level Backup

```bash
#!/bin/bash
# object_level_backup.sh

# Backup specific critical tables
TABLES=(
    "public.res_users"
    "public.res_partner"
    "public.sale_order"
    "public.account_move"
    "public.product_template"
)

DATE=$(date +%Y%m%d)
BACKUP_DIR="/backup/tables"

mkdir -p $BACKUP_DIR/$DATE

for table in "${TABLES[@]}"; do
    echo "Backing up $table..."
    pg_dump -h localhost -U odoo -d smart_dist \
        --table=$table \
        --data-only \
        --file=$BACKUP_DIR/$DATE/$(echo $table | tr '.' '_').sql
done

# Compress and upload
tar -czf $BACKUP_DIR/tables_$DATE.tar.gz -C $BACKUP_DIR $DATE
aws s3 cp $BACKUP_DIR/tables_$DATE.tar.gz s3://sd-backups/tables/

# Cleanup
rm -rf $BACKUP_DIR/$DATE $BACKUP_DIR/tables_$DATE.tar.gz
```

---

## 4. File System Backup Procedures

### 4.1 Odoo Filestore Backup

```bash
#!/bin/bash
# filestore_backup.sh

FILESTORE_PATH="/opt/odoo/filestore"
BACKUP_DIR="/backup/filestore"
S3_BUCKET="s3://sd-backups/filestore"
DATE=$(date +%Y%m%d_%H%M%S)
RETENTION_DAYS=30

echo "=== Filestore Backup Started ==="

# Create backup directory
mkdir -p $BACKUP_DIR

# Create incremental backup using rsync
# First, create a snapshot using hard links
BACKUP_PATH="$BACKUP_DIR/$DATE"
LATEST_LINK="$BACKUP_DIR/latest"

rsync -av --delete \
    --link-dest=$LATEST_LINK \
    $FILESTORE_PATH/ \
    $BACKUP_PATH/

# Update latest link
rm -f $LATEST_LINK
ln -s $BACKUP_PATH $LATEST_LINK

# Create archive for offsite backup
tar -czf $BACKUP_DIR/filestore_$DATE.tar.gz -C $BACKUP_DIR $DATE

# Upload to S3
aws s3 cp $BACKUP_DIR/filestore_$DATE.tar.gz $S3_BUCKET/

# Verify and cleanup
if aws s3 ls $S3_BUCKET/filestore_$DATE.tar.gz > /dev/null 2>&1; then
    rm $BACKUP_DIR/filestore_$DATE.tar.gz
    
    # Keep only last 7 days of local snapshots
    find $BACKUP_DIR -maxdepth 1 -type d -mtime +7 -exec rm -rf {} \;
fi

echo "=== Filestore Backup Completed ==="
```

### 4.2 Application Code Backup

```bash
#!/bin/bash
# code_backup.sh

CODE_DIRS=(
    "/opt/odoo/addons"
    "/opt/odoo/custom-addons"
    "/var/www/frontend"
)

DATE=$(date +%Y%m%d)
BACKUP_DIR="/backup/code"
S3_BUCKET="s3://sd-backups/code"

mkdir -p $BACKUP_DIR

for dir in "${CODE_DIRS[@]}"; do
    name=$(basename $dir)
    echo "Backing up $name..."
    tar -czf $BACKUP_DIR/${name}_$DATE.tar.gz -C $(dirname $dir) $name
    aws s3 cp $BACKUP_DIR/${name}_$DATE.tar.gz $S3_BUCKET/
    rm $BACKUP_DIR/${name}_$DATE.tar.gz
done
```

---

## 5. Configuration Backup Procedures

### 5.1 System Configuration Backup

```bash
#!/bin/bash
# config_backup.sh

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backup/config"
S3_BUCKET="s3://sd-backups/config"
HOSTNAME=$(hostname)

echo "=== Configuration Backup Started ==="

mkdir -p $BACKUP_DIR

# Backup critical configuration files
tar -czf $BACKUP_DIR/config_${HOSTNAME}_$DATE.tar.gz \
    /etc/odoo/odoo.conf \
    /etc/nginx/sites-available/ \
    /etc/postgresql/15/main/postgresql.conf \
    /etc/postgresql/15/main/pg_hba.conf \
    /etc/postgresql/15/main/pg_ident.conf \
    /etc/redis/redis.conf \
    /etc/supervisor/conf.d/ \
    /etc/cron.d/ \
    /etc/systemd/system/ \
    /var/spool/cron/ \
    2>/dev/null

# Backup user list
getent passwd > $BACKUP_DIR/passwd_$DATE.txt
getent group > $BACKUP_DIR/group_$DATE.txt

# Backup installed packages
dpkg --get-selections > $BACKUP_DIR/packages_$DATE.txt

# Create manifest
cat > $BACKUP_DIR/manifest_$DATE.txt << EOF
Backup Date: $(date)
Hostname: $HOSTNAME
Odoo Version: $(grep version /opt/odoo/odoo/release.py 2>/dev/null | head -1)
PostgreSQL Version: $(psql --version)
EOF

# Upload to S3
aws s3 cp $BACKUP_DIR/config_${HOSTNAME}_$DATE.tar.gz $S3_BUCKET/
aws s3 cp $BACKUP_DIR/passwd_$DATE.txt $S3_BUCKET/
aws s3 cp $BACKUP_DIR/group_$DATE.txt $S3_BUCKET/
aws s3 cp $BACKUP_DIR/packages_$DATE.txt $S3_BUCKET/
aws s3 cp $BACKUP_DIR/manifest_$DATE.txt $S3_BUCKET/

# Cleanup local files
rm $BACKUP_DIR/*_$DATE.*

echo "=== Configuration Backup Completed ==="
```

---

## 6. Backup Verification

### 6.1 Automated Verification

```bash
#!/bin/bash
# verify_backup.sh

BACKUP_FILE="$1"

echo "=== Backup Verification ==="

# Check file exists
if [ ! -f "$BACKUP_FILE" ]; then
    echo "ERROR: Backup file not found"
    exit 1
fi

# Check file size
SIZE=$(stat -f%z "$BACKUP_FILE" 2>/dev/null || stat -c%s "$BACKUP_FILE")
if [ $SIZE -lt 1024 ]; then
    echo "ERROR: Backup file too small ($SIZE bytes)"
    exit 1
fi
echo "File size: $SIZE bytes"

# Verify checksum if available
if [ -f "${BACKUP_FILE}.md5" ]; then
    echo "Verifying checksum..."
    if ! md5sum -c "${BACKUP_FILE}.md5"; then
        echo "ERROR: Checksum verification failed"
        exit 1
    fi
fi

# Test PostgreSQL backup (if applicable)
if [[ $BACKUP_FILE == *.dump* ]]; then
    echo "Testing PostgreSQL backup integrity..."
    pg_restore -l "$BACKUP_FILE" > /dev/null 2>&1
    if [ $? -ne 0 ]; then
        echo "ERROR: PostgreSQL backup appears corrupted"
        exit 1
    fi
    echo "PostgreSQL backup structure verified"
fi

# Test archive integrity (if compressed)
if [[ $BACKUP_FILE == *.gz ]]; then
    echo "Testing gzip integrity..."
    if ! gunzip -t "$BACKUP_FILE" 2>/dev/null; then
        echo "ERROR: Archive appears corrupted"
        exit 1
    fi
    echo "Archive integrity verified"
fi

echo "=== Verification Complete ==="
```

### 6.2 Restore Testing

```bash
#!/bin/bash
# test_restore.sh

# This script performs a test restore to staging environment

BACKUP_FILE="$1"
TEST_DB="test_restore_$(date +%Y%m%d_%H%M%S)"

echo "=== Testing Restore: $BACKUP_FILE ==="

# Create test database
echo "Creating test database..."
sudo -u postgres createdb $TEST_DB

# Restore backup
echo "Restoring backup..."
if [[ $BACKUP_FILE == *.gz ]]; then
    gunzip -c $BACKUP_FILE | pg_restore -d $TEST_DB
else
    pg_restore -d $TEST_DB $BACKUP_FILE
fi

# Verify restore
if [ $? -eq 0 ]; then
    echo "Restore successful"
    
    # Run basic queries to verify
    RECORD_COUNT=$(sudo -u postgres psql -d $TEST_DB -t -c "SELECT count(*) FROM res_users;")
    echo "Users in restored database: $RECORD_COUNT"
    
    # Drop test database
    sudo -u postgres dropdb $TEST_DB
    
    echo "=== Restore Test PASSED ==="
else
    echo "ERROR: Restore failed"
    sudo -u postgres dropdb $TEST_DB
    exit 1
fi
```

---

## 7. Backup Retention

### 7.1 Retention Policy

| Backup Type | Local Retention | S3 Retention | Notes |
|-------------|-----------------|--------------|-------|
| Database Full | 7 days | 90 days | Daily backups |
| Database Incremental | N/A | 30 days | WAL archives |
| File System | 7 days | 60 days | Daily backups |
| Configuration | 30 days | 365 days | Version history |
| Monthly Archive | N/A | 2 years | Monthly snapshot |
| Yearly Archive | N/A | 7 years | Compliance |

### 7.2 Retention Enforcement

```bash
#!/bin/bash
# enforce_retention.sh

# Local cleanup
echo "Cleaning local backups..."
find /backup/database -name "*.dump.gz" -mtime +7 -delete
find /backup/filestore -type d -mtime +7 -exec rm -rf {} \;
find /backup/config -name "*.tar.gz" -mtime +30 -delete

# S3 lifecycle rules handle remote retention
# Configuration via AWS CLI or Console
```

### 7.3 S3 Lifecycle Configuration

```json
{
    "Rules": [
        {
            "ID": "DatabaseTransition",
            "Status": "Enabled",
            "Filter": {
                "Prefix": "database/"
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
            "ID": "WALExpiration",
            "Status": "Enabled",
            "Filter": {
                "Prefix": "wal/"
            },
            "Expiration": {
                "Days": 30
            }
        }
    ]
}
```

---

## 8. Recovery Procedures

### 8.1 Database Recovery

```bash
#!/bin/bash
# recover_database.sh

BACKUP_FILE="$1"
TARGET_DB="${2:-smart_dist}"

echo "=== Database Recovery ==="
echo "Source: $BACKUP_FILE"
echo "Target: $TARGET_DB"

# Stop application services
echo "Stopping Odoo..."
sudo systemctl stop odoo

# Terminate existing connections
echo "Terminating connections..."
sudo -u postgres psql -c "
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE datname = '$TARGET_DB';"

# Create recovery database
echo "Creating recovery database..."
sudo -u postgres dropdb --if-exists ${TARGET_DB}_recovery
sudo -u postgres createdb -O odoo ${TARGET_DB}_recovery

# Restore backup
echo "Restoring backup..."
if [[ $BACKUP_FILE == *.gz ]]; then
    gunzip -c $BACKUP_FILE | pg_restore -d ${TARGET_DB}_recovery -v
else
    pg_restore -d ${TARGET_DB}_recovery -v $BACKUP_FILE
fi

# Verify restore
if [ $? -eq 0 ]; then
    echo "Restore successful"
    
    # Swap databases
    sudo -u postgres psql -c "ALTER DATABASE $TARGET_DB RENAME TO ${TARGET_DB}_old;"
    sudo -u postgres psql -c "ALTER DATABASE ${TARGET_DB}_recovery RENAME TO $TARGET_DB;"
    sudo -u postgres dropdb ${TARGET_DB}_old
    
    # Start Odoo
    sudo systemctl start odoo
    
    echo "=== Recovery Complete ==="
else
    echo "ERROR: Recovery failed"
    sudo -u postgres dropdb ${TARGET_DB}_recovery
    sudo systemctl start odoo
    exit 1
fi
```

### 8.2 Point-in-Time Recovery

```bash
#!/bin/bash
# pit_recovery.sh

TARGET_TIME="$1"  # Format: "2026-02-08 14:30:00"

echo "=== Point-in-Time Recovery ==="
echo "Target time: $TARGET_TIME"

# Stop PostgreSQL
sudo systemctl stop postgresql

# Create recovery configuration
cat > /var/lib/postgresql/15/main/recovery.signal << EOF
restore_command = 'aws s3 cp s3://sd-backups/wal/%f %p'
recovery_target_time = '$TARGET_TIME'
recovery_target_action = 'promote'
recovery_target_inclusive = false
EOF

# Start PostgreSQL in recovery mode
sudo systemctl start postgresql

# Monitor recovery
while sudo -u postgres psql -c "SELECT pg_is_in_recovery();" | grep -q "t"; do
    echo "Recovery in progress..."
    sleep 10
done

echo "=== Recovery Complete ==="
```

### 8.3 File System Recovery

```bash
#!/bin/bash
# recover_filestore.sh

BACKUP_FILE="$1"
RESTORE_PATH="/opt/odoo/filestore"

echo "=== Filestore Recovery ==="

# Create backup of current
echo "Backing up current filestore..."
sudo mv $RESTORE_PATH ${RESTORE_PATH}_backup_$(date +%Y%m%d)

# Extract backup
echo "Extracting backup..."
sudo mkdir -p $RESTORE_PATH
sudo tar -xzf $BACKUP_FILE -C $(dirname $RESTORE_PATH)

# Fix permissions
sudo chown -R odoo:odoo $RESTORE_PATH

echo "=== Filestore Recovery Complete ==="
```

---

## 9. Disaster Recovery Testing

### 9.1 Monthly DR Test Schedule

| Month | Test Type | Scope | Duration |
|-------|-----------|-------|----------|
| January | Database restore | Full DB | 4 hours |
| February | Application restore | Full stack | 8 hours |
| March | Failover test | DB replica | 2 hours |
| April | Full DR simulation | All systems | 1 day |
| May | Database restore | Full DB | 4 hours |
| June | Application restore | Full stack | 8 hours |

### 9.2 DR Test Checklist

| # | Task | Expected Result | Actual | Pass/Fail |
|---|------|-----------------|--------|-----------|
| 1 | Identify backup to restore | Backup selected | | |
| 2 | Provision test environment | Environment ready | | |
| 3 | Restore database | Database restored | | |
| 4 | Restore filestore | Files restored | | |
| 5 | Restore configurations | Configs applied | | |
| 6 | Start application | Application running | | |
| 7 | Verify connectivity | Can connect | | |
| 8 | Run smoke tests | Tests pass | | |
| 9 | Verify data integrity | Data verified | | |
| 10 | Document results | Report complete | | |

### 9.3 DR Test Report Template

```
DISASTER RECOVERY TEST REPORT
=============================

Test Date: _______________
Test Type: _______________
Conducted By: _______________

OBJECTIVE:
_____________________________________________

PROCEDURE:
_____________________________________________

RESULTS:
- Recovery Time: _______________
- Data Integrity: _______________
- Issues Encountered: _______________

LESSONS LEARNED:
_____________________________________________

RECOMMENDATIONS:
_____________________________________________

NEXT TEST DATE: _______________
```

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026

---
*End of Backup Procedures*
