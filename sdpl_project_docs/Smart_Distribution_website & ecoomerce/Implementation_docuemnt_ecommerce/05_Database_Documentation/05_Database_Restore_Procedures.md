# Database Restore Procedures

**Document ID:** DB-005  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Procedures | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Restore Types](#2-restore-types)
3. [Full Database Restore](#3-full-database-restore)
4. [Point-in-Time Recovery](#4-point-in-time-recovery)
5. [Table-Level Restore](#5-table-level-restore)
6. [Emergency Procedures](#6-emergency-procedures)
7. [Restore Verification](#7-restore-verification)
8. [Rollback Procedures](#8-rollback-procedures)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. Executive Summary

### 1.1 Purpose
This document provides detailed procedures for restoring the Smart Distribution E-Commerce PostgreSQL database from various backup types, ensuring minimal downtime and data loss during recovery operations.

### 1.2 Restore Scenarios

| Scenario | Restore Type | Estimated Time | Data Loss |
|----------|-------------|----------------|-----------|
| Complete database loss | Full Restore | 2-4 hours | Since last backup |
| Data corruption | Point-in-Time | 2-4 hours | To specific timestamp |
| Accidental deletion | Table Restore | 30-60 min | Transaction-specific |
| Failed migration | Rollback | 1-2 hours | Since migration start |

### 1.3 Before You Begin

⚠️ **Critical Warnings:**
- Always verify backup integrity before restore
- Test restore procedures in staging environment
- Coordinate with application teams for downtime
- Document all restore actions for audit trail
- Have rollback plan ready

---

## 2. Restore Types

### 2.1 Restore Decision Tree

```
┌─────────────────────────────────────────────────────────────────────┐
│                    RESTORE DECISION TREE                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Data Loss/Event                                                      │
│       │                                                               │
│       ▼                                                               │
│  ┌─────────────┐                                                      │
│  │ Complete DB │────YES──▶ FULL DATABASE RESTORE                     │
│  │   Loss?     │           (Section 3)                                │
│  └──────┬──────┘                                                      │
│         │ NO                                                          │
│         ▼                                                             │
│  ┌─────────────┐                                                      │
│  │  Specific   │────YES──▶ TABLE-LEVEL RESTORE                       │
│  │   Table?    │           (Section 5)                                │
│  └──────┬──────┘                                                      │
│         │ NO                                                          │
│         ▼                                                             │
│  ┌─────────────┐                                                      │
│  │  Point in   │────YES──▶ POINT-IN-TIME RECOVERY                    │
│  │   Time?     │           (Section 4)                                │
│  └──────┬──────┘                                                      │
│         │ NO                                                          │
│         ▼                                                             │
│  ┌─────────────┐                                                      │
│  │  Failed     │────YES──▶ ROLLBACK PROCEDURE                         │
│  │  Migration? │           (Section 8)                                │
│  └─────────────┘                                                      │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 3. Full Database Restore

### 3.1 Pre-Restore Checklist

- [ ] Stop all application connections
- [ ] Notify stakeholders of downtime
- [ ] Verify backup file exists and is not corrupted
- [ ] Ensure sufficient disk space (2x database size)
- [ ] Document current database state
- [ ] Prepare for potential rollback

### 3.2 Standard Full Restore Procedure

```bash
#!/bin/bash
# full_database_restore.sh
# Usage: ./full_database_restore.sh <backup_file> [target_database]

set -euo pipefail

# Configuration
BACKUP_FILE="${1}"
TARGET_DB="${2:-smart_distribution_prod}"
TEMP_DB="${TARGET_DB}_restore_temp"
LOG_FILE="/var/log/postgresql/restore_$(date +%Y%m%d_%H%M%S).log"

# Logging
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a ${LOG_FILE}
}

error_exit() {
    log "ERROR: $1"
    exit 1
}

# Verify backup file exists
if [ ! -f "${BACKUP_FILE}" ]; then
    error_exit "Backup file not found: ${BACKUP_FILE}"
fi

# Verify backup integrity
log "Verifying backup integrity..."
if ! pg_restore --list "${BACKUP_FILE}" > /dev/null 2>&1; then
    error_exit "Backup file is corrupted or invalid"
fi

# Calculate required space
BACKUP_SIZE=$(du -m "${BACKUP_FILE}" | cut -f1)
AVAILABLE_SPACE=$(df /var/lib/postgresql | awk 'NR==2 {print $4/1024}')
REQUIRED_SPACE=$((BACKUP_SIZE * 3))  # 3x for safety

if [ ${AVAILABLE_SPACE} -lt ${REQUIRED_SPACE} ]; then
    error_exit "Insufficient disk space. Required: ${REQUIRED_SPACE}MB, Available: ${AVAILABLE_SPACE}MB"
fi

log "Starting full database restore..."
log "Source: ${BACKUP_FILE}"
log "Target: ${TARGET_DB}"

# Step 1: Stop application connections
log "Step 1: Stopping application connections..."
sudo -u postgres psql -c "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '${TARGET_DB}' AND pid <> pg_backend_pid();"

# Step 2: Create backup of current database (for rollback)
log "Step 2: Creating safety backup of current database..."
SAFETY_BACKUP="/backup/postgresql/emergency/${TARGET_DB}_pre_restore_$(date +%Y%m%d_%H%M%S).dump"
mkdir -p $(dirname ${SAFETY_BACKUP})
sudo -u postgres pg_dump -Fc -Z9 ${TARGET_DB} -f ${SAFETY_BACKUP} || log "Warning: Could not create safety backup"

# Step 3: Drop and recreate database
log "Step 3: Dropping and recreating database..."
sudo -u postgres psql -c "DROP DATABASE IF EXISTS ${TARGET_DB};"
sudo -u postgres psql -c "CREATE DATABASE ${TARGET_DB} OWNER odoo;"

# Step 4: Restore database
log "Step 4: Restoring database from backup..."
sudo -u postgres pg_restore \
    --dbname=${TARGET_DB} \
    --verbose \
    --no-owner \
    --no-privileges \
    --jobs=4 \
    "${BACKUP_FILE}" 2>&1 | tee -a ${LOG_FILE}

RESTORE_EXIT_CODE=${PIPESTATUS[0]}

# pg_restore exit codes:
# 0 = success
# 1 = success with warnings
# 2 = fatal error

case ${RESTORE_EXIT_CODE} in
    0)
        log "Restore completed successfully"
        ;;
    1)
        log "Restore completed with warnings - review log for details"
        ;;
    2)
        error_exit "Restore failed with fatal error"
        ;;
esac

# Step 5: Fix ownership and permissions
log "Step 5: Fixing ownership and permissions..."
sudo -u postgres psql -d ${TARGET_DB} << 'EOF'
-- Grant ownership to odoo user
REASSIGN OWNED BY postgres TO odoo;

-- Grant schema usage
GRANT ALL PRIVILEGES ON SCHEMA public TO odoo;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO odoo;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO odoo;

-- Set default privileges
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO odoo;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO odoo;
EOF

# Step 6: Verify restore
log "Step 6: Verifying restore..."
TABLE_COUNT=$(sudo -u postgres psql -d ${TARGET_DB} -Atc "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='public';")
log "Restored database contains ${TABLE_COUNT} tables"

# Step 7: Analyze database for query optimization
log "Step 7: Running ANALYZE..."
sudo -u postgres psql -d ${TARGET_DB} -c "ANALYZE;"

log "Full database restore completed successfully"
log "Database ${TARGET_DB} is ready for use"

exit 0
```

### 3.3 Restore from S3

```bash
#!/bin/bash
# restore_from_s3.sh

S3_BUCKET="smartdist-db-backups"
BACKUP_DATE="${1:-$(date +%Y%m%d)}"
TARGET_DB="${2:-smart_distribution_prod}"
RESTORE_DIR="/tmp/restore_$(date +%s)"

mkdir -p ${RESTORE_DIR}

# Find latest backup for date
echo "Finding backup for date: ${BACKUP_DATE}"
BACKUP_KEY=$(aws s3 ls s3://${S3_BUCKET}/daily/ | grep "${BACKUP_DATE}" | sort | tail -1 | awk '{print $4}')

if [ -z "${BACKUP_KEY}" ]; then
    echo "ERROR: No backup found for date ${BACKUP_DATE}"
    exit 1
fi

echo "Found backup: ${BACKUP_KEY}"

# Download backup
echo "Downloading backup..."
aws s3 cp s3://${S3_BUCKET}/daily/${BACKUP_KEY} ${RESTORE_DIR}/

# Verify checksum if available
if aws s3 ls s3://${S3_BUCKET}/daily/${BACKUP_KEY}.md5 > /dev/null 2>&1; then
    aws s3 cp s3://${S3_BUCKET}/daily/${BACKUP_KEY}.md5 ${RESTORE_DIR}/
    cd ${RESTORE_DIR}
    if md5sum -c ${BACKUP_KEY}.md5; then
        echo "Checksum verified"
    else
        echo "ERROR: Checksum verification failed"
        exit 1
    fi
fi

# Perform restore
./full_database_restore.sh "${RESTORE_DIR}/${BACKUP_KEY}" "${TARGET_DB}"

# Cleanup
rm -rf ${RESTORE_DIR}
```

---

## 4. Point-in-Time Recovery (PITR)

### 4.1 PITR Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│              POINT-IN-TIME RECOVERY FLOW                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  1. Base Backup (00:00)                                              │
│     │                                                                │
│     ▼                                                                │
│  2. WAL Files                                                        │
│     ├─── 00:00 - 06:00 ───▶ WAL_0001                                 │
│     ├─── 06:00 - 12:00 ───▶ WAL_0002                                 │
│     ├─── 12:00 - 18:00 ───▶ WAL_0003                                 │
│     └─── 18:00 - 00:00 ───▶ WAL_0004                                 │
│                                                                        │
│  Recovery Target: 2026-02-08 15:30:00                                │
│  │                                                                   │
│  ▼                                                                   │
│  Restore: Base Backup + WAL_0001 + WAL_0002 + partial WAL_0003       │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

### 4.2 PITR Procedure

```bash
#!/bin/bash
# point_in_time_recovery.sh
# Usage: ./point_in_time_recovery.sh <target_timestamp> [backup_date]

TARGET_TIME="${1}"  # Format: "2026-02-08 15:30:00"
BACKUP_DATE="${2:-$(date -d "${TARGET_TIME}" +%Y%m%d)}"
DATA_DIR="/var/lib/postgresql/15/main"
ARCHIVE_DIR="/backup/postgresql/wal"
RECOVERY_DIR="/tmp/pitr_recovery_$(date +%s)"

# Validate target time
if [ -z "${TARGET_TIME}" ]; then
    echo "ERROR: Target timestamp required"
    echo "Usage: $0 \"2026-02-08 15:30:00\""
    exit 1
fi

mkdir -p ${RECOVERY_DIR}

echo "Starting Point-in-Time Recovery..."
echo "Target Time: ${TARGET_TIME}"

# Step 1: Stop PostgreSQL
sudo systemctl stop postgresql

# Step 2: Backup current data directory
echo "Backing up current data directory..."
sudo mv ${DATA_DIR} ${DATA_DIR}.$(date +%Y%m%d_%H%M%S).bak
sudo mkdir -p ${DATA_DIR}
sudo chown postgres:postgres ${DATA_DIR}

# Step 3: Find and restore base backup
echo "Restoring base backup from ${BACKUP_DATE}..."
BASE_BACKUP=$(aws s3 ls s3://smartdist-db-backups/daily/ | grep "${BACKUP_DATE}" | sort | tail -1 | awk '{print $4}')

aws s3 cp s3://smartdist-db-backups/daily/${BASE_BACKUP} ${RECOVERY_DIR}/

# Extract base backup
sudo -u postgres pg_restore \
    --dbname=postgres \
    --create \
    --format=directory \
    ${RECOVERY_DIR}/${BASE_BACKUP} \
    --target-pgdata=${DATA_DIR}

# Step 4: Configure recovery
sudo -u postgres cat > ${DATA_DIR}/postgresql.auto.conf << EOF
# Recovery configuration
restore_command = 'cp ${ARCHIVE_DIR}/%f %p'
recovery_target_time = '${TARGET_TIME}'
recovery_target_action = 'promote'
EOF

# Create recovery signal
sudo -u postgres touch ${DATA_DIR}/recovery.signal

# Step 5: Download required WAL files
echo "Downloading WAL files..."
aws s3 sync s3://smartdist-db-backups/wal/ ${ARCHIVE_DIR}/ \
    --exclude '*' \
    --include "*.backup" \
    --include "$(date -d "${TARGET_TIME}" +%Y%m%d)*"

# Step 6: Start PostgreSQL in recovery mode
echo "Starting PostgreSQL in recovery mode..."
sudo systemctl start postgresql

# Monitor recovery progress
echo "Monitoring recovery progress..."
for i in {1..60}; do
    if sudo -u postgres psql -c "SELECT pg_is_in_recovery();" | grep -q "f"; then
        echo "Recovery completed!"
        break
    fi
    
    PROGRESS=$(sudo -u postgres psql -Atc "SELECT pg_last_wal_receive_lsn();" 2>/dev/null || echo "recovering")
    echo "Recovery in progress... LSN: ${PROGRESS}"
    sleep 10
done

# Cleanup
rm -rf ${RECOVERY_DIR}

echo "Point-in-Time Recovery completed"
echo "Database recovered to: ${TARGET_TIME}"
```

### 4.3 PITR Configuration File

```ini
# postgresql.conf settings for PITR
wal_level = replica
archive_mode = on
archive_command = 'cp %p /backup/postgresql/wal/%f'
archive_timeout = 300
max_wal_size = 4GB
min_wal_size = 1GB
```

---

## 5. Table-Level Restore

### 5.1 Single Table Restore

```bash
#!/bin/bash
# restore_single_table.sh
# Usage: ./restore_single_table.sh <table_name> <backup_file>

TABLE_NAME="${1}"
BACKUP_FILE="${2}"
TARGET_DB="smart_distribution_prod"
TEMP_DB="restore_temp_$(date +%s)"

if [ -z "${TABLE_NAME}" ] || [ -z "${BACKUP_FILE}" ]; then
    echo "Usage: $0 <table_name> <backup_file>"
    exit 1
fi

echo "Restoring table: ${TABLE_NAME}"

# Step 1: Create temporary database
echo "Creating temporary database..."
sudo -u postgres psql -c "CREATE DATABASE ${TEMP_DB};"

# Step 2: Restore only specified table
echo "Extracting table from backup..."
sudo -u postgres pg_restore \
    --dbname=${TEMP_DB} \
    --table=${TABLE_NAME} \
    --data-only \
    "${BACKUP_FILE}"

# Step 3: Backup current table data (for safety)
echo "Creating safety backup of current table..."
SAFETY_TABLE="${TABLE_NAME}_backup_$(date +%Y%m%d_%H%M%S)"
sudo -u postgres psql -d ${TARGET_DB} -c "CREATE TABLE ${SAFETY_TABLE} AS SELECT * FROM ${TABLE_NAME};"

# Step 4: Truncate and restore
echo "Restoring table data..."
sudo -u postgres psql -d ${TARGET_DB} << EOF
BEGIN;

-- Truncate target table
TRUNCATE TABLE ${TABLE_NAME};

-- Copy data from temp database
INSERT INTO ${TABLE_NAME}
SELECT * FROM dblink('dbname=${TEMP_DB}', 'SELECT * FROM ${TABLE_NAME}')
AS t(${TABLE_NAME});

COMMIT;
EOF

# Step 5: Cleanup
echo "Cleaning up..."
sudo -u postgres psql -c "DROP DATABASE ${TEMP_DB};"

echo "Table restore completed: ${TABLE_NAME}"
```

### 5.2 Restore from Table-Specific Backup

```bash
#!/bin/bash
# restore_table_backup.sh
# Usage: ./restore_table_backup.sh <table_name> [backup_date]

TABLE_NAME="${1}"
BACKUP_DATE="${2:-$(date +%Y%m%d)}"
TARGET_DB="smart_distribution_prod"
RESTORE_DIR="/tmp/table_restore_$(date +%s)"

mkdir -p ${RESTORE_DIR}

# Find table backup
BACKUP_KEY=$(aws s3 ls s3://smartdist-db-backups/tables/${TABLE_NAME}/ | grep "${BACKUP_DATE}" | sort | tail -1 | awk '{print $4}')

if [ -z "${BACKUP_KEY}" ]; then
    echo "ERROR: No backup found for table ${TABLE_NAME} on ${BACKUP_DATE}"
    exit 1
fi

echo "Found backup: ${BACKUP_KEY}"

# Download
aws s3 cp s3://smartdist-db-backups/tables/${TABLE_NAME}/${BACKUP_KEY} ${RESTORE_DIR}/

# Restore
./restore_single_table.sh "${TABLE_NAME}" "${RESTORE_DIR}/${BACKUP_KEY}"

# Cleanup
rm -rf ${RESTORE_DIR}
```

---

## 6. Emergency Procedures

### 6.1 Complete Server Failure Recovery

```bash
#!/bin/bash
# emergency_server_recovery.sh

RECOVERY_MODE="${1:-full}"  # full or pitr
TARGET_TIME="${2}"

DATA_DIR="/var/lib/postgresql/15/main"
ARCHIVE_DIR="/backup/postgresql/wal"

# Step 1: Install PostgreSQL
echo "Step 1: Installing PostgreSQL..."
sudo apt update
sudo apt install -y postgresql-15 postgresql-contrib-15

# Step 2: Stop PostgreSQL
sudo systemctl stop postgresql

# Step 3: Prepare data directory
sudo rm -rf ${DATA_DIR}
sudo mkdir -p ${DATA_DIR}
sudo chown postgres:postgres ${DATA_DIR}

# Step 4: Download latest base backup
echo "Step 2: Downloading latest base backup..."
LATEST_BACKUP=$(aws s3 ls s3://smartdist-db-backups/daily/ | sort | tail -1 | awk '{print $4}')
aws s3 cp s3://smartdist-db-backups/daily/${LATEST_BACKUP} /tmp/

# Step 5: Extract base backup
sudo -u postgres pg_basebackup \
    --pgdata=${DATA_DIR} \
    --format=tar \
    --extract \
    --file=/tmp/${LATEST_BACKUP}

# Step 6: Configure recovery if PITR
if [ "${RECOVERY_MODE}" == "pitr" ] && [ ! -z "${TARGET_TIME}" ]; then
    echo "Configuring Point-in-Time Recovery to: ${TARGET_TIME}"
    
    sudo -u postgres cat > ${DATA_DIR}/postgresql.auto.conf << EOF
restore_command = 'aws s3 cp s3://smartdist-db-backups/wal/%f %p'
recovery_target_time = '${TARGET_TIME}'
recovery_target_action = 'promote'
EOF
    
    sudo -u postgres touch ${DATA_DIR}/recovery.signal
fi

# Step 7: Start PostgreSQL
sudo systemctl start postgresql

# Step 8: Verify
sleep 5
sudo -u postgres psql -c "SELECT version();"
sudo -u postgres psql -c "SELECT COUNT(*) FROM information_schema.tables;"

echo "Emergency recovery completed"
```

### 6.2 Corrupted Database Recovery

```bash
#!/bin/bash
# recover_corrupted_database.sh

TARGET_DB="${1:-smart_distribution_prod}"
CORRUPTION_TYPE="${2:-index}"  # index, table, or system

case ${CORRUPTION_TYPE} in
    index)
        echo "Rebuilding corrupted indexes..."
        sudo -u postgres psql -d ${TARGET_DB} << 'EOF'
DO $$
DECLARE
    r RECORD;
BEGIN
    FOR r IN 
        SELECT schemaname, tablename, indexname 
        FROM pg_indexes 
        WHERE schemaname = 'public'
    LOOP
        RAISE NOTICE 'Rebuilding index: %', r.indexname;
        EXECUTE format('REINDEX INDEX CONCURRENTLY %I.%I', r.schemaname, r.indexname);
    END LOOP;
END $$;
EOF
        ;;
    
    table)
        echo "Attempting table-level recovery..."
        # List corrupted tables
        sudo -u postgres psql -d ${TARGET_DB} -c "
            SELECT relname, n_tup_ins, n_tup_upd, n_tup_del
            FROM pg_stat_user_tables
            ORDER BY n_live_tup DESC;
        "
        ;;
    
    system)
        echo "System catalog corruption detected - full restore required"
        echo "Initiating full database restore..."
        ./full_database_restore.sh
        ;;
esac
```

---

## 7. Restore Verification

### 7.1 Post-Restore Validation

```bash
#!/bin/bash
# verify_restore.sh

TARGET_DB="${1:-smart_distribution_prod}"
REPORT_FILE="/var/log/postgresql/restore_verification_$(date +%Y%m%d_%H%M%S).log"

exec > >(tee -a ${REPORT_FILE})
exec 2>&1

echo "=== RESTORE VERIFICATION REPORT ==="
echo "Date: $(date)"
echo "Database: ${TARGET_DB}"
echo ""

# 1. Connection test
echo "1. Testing database connection..."
if sudo -u postgres psql -d ${TARGET_DB} -c "SELECT 1;" > /dev/null 2>&1; then
    echo "   ✓ Connection successful"
else
    echo "   ✗ Connection failed"
    exit 1
fi

# 2. Table count
echo ""
echo "2. Checking table counts..."
TABLE_COUNT=$(sudo -u postgres psql -d ${TARGET_DB} -Atc "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='public';")
echo "   Table count: ${TABLE_COUNT}"

# 3. Critical tables verification
echo ""
echo "3. Verifying critical tables..."
CRITICAL_TABLES=(
    "res_partner"
    "product_template"
    "sale_order"
    "ecommerce_channel"
    "ecommerce_order"
    "ecommerce_product_mapping"
)

for TABLE in "${CRITICAL_TABLES[@]}"; do
    COUNT=$(sudo -u postgres psql -d ${TARGET_DB} -Atc "SELECT COUNT(*) FROM ${TABLE};" 2>/dev/null || echo "ERROR")
    if [ "${COUNT}" == "ERROR" ]; then
        echo "   ✗ ${TABLE}: Not found"
    else
        echo "   ✓ ${TABLE}: ${COUNT} rows"
    fi
done

# 4. Row count comparison (if previous stats available)
echo ""
echo "4. Data volume check..."
sudo -u postgres psql -d ${TARGET_DB} -c "
    SELECT 
        schemaname,
        relname,
        n_live_tup as row_count,
        pg_size_pretty(pg_total_relation_size(relid)) as size
    FROM pg_stat_user_tables
    ORDER BY n_live_tup DESC
    LIMIT 20;
"

# 5. Index status
echo ""
echo "5. Checking index status..."
INVALID_INDEXES=$(sudo -u postgres psql -d ${TARGET_DB} -Atc "SELECT COUNT(*) FROM pg_index WHERE NOT indisvalid;")
if [ "${INVALID_INDEXES}" -eq "0" ]; then
    echo "   ✓ All indexes are valid"
else
    echo "   ✗ ${INVALID_INDEXES} invalid indexes found"
fi

# 6. Database size
echo ""
echo "6. Database size:"
sudo -u postgres psql -c "SELECT pg_size_pretty(pg_database_size('${TARGET_DB}'));"

# 7. Odoo-specific checks
echo ""
echo "7. Odoo system check..."
ODOO_VERSION=$(sudo -u postgres psql -d ${TARGET_DB} -Atc "SELECT latest_version FROM ir_module_module WHERE name='base';" 2>/dev/null || echo "Unknown")
echo "   Odoo Version: ${ODOO_VERSION}"

echo ""
echo "=== VERIFICATION COMPLETE ==="
echo "Report saved to: ${REPORT_FILE}"
```

### 7.2 Application Connectivity Test

```bash
#!/bin/bash
# test_application_connectivity.sh

# Test Odoo connection
sudo -u odoo /usr/bin/odoo --stop-after-init -d smart_distribution_prod --log-level=warn

# Test PgBouncer
psql -h localhost -p 6432 -U odoo -d smart_distribution_prod -c "SELECT version();"

# Test from application server
ssh app-server "psql -h db-server -p 6432 -U odoo -d smart_distribution_prod -c 'SELECT COUNT(*) FROM res_users;'"
```

---

## 8. Rollback Procedures

### 8.1 Migration Rollback

```bash
#!/bin/bash
# rollback_migration.sh

MIGRATION_NAME="${1}"
BACKUP_FILE="${2}"
TARGET_DB="smart_distribution_prod"

if [ -z "${BACKUP_FILE}" ]; then
    echo "ERROR: Backup file required for rollback"
    echo "Usage: $0 <migration_name> <backup_file>"
    exit 1
fi

echo "Initiating rollback for migration: ${MIGRATION_NAME}"
echo "Using backup: ${BACKUP_FILE}"

# Confirm rollback
read -p "Are you sure you want to rollback? This will restore the database to before migration. (yes/no): " CONFIRM
if [ "${CONFIRM}" != "yes" ]; then
    echo "Rollback cancelled"
    exit 0
fi

# Stop applications
echo "Stopping application services..."
sudo systemctl stop odoo
sudo systemctl stop nginx

# Perform restore
./full_database_restore.sh "${BACKUP_FILE}" "${TARGET_DB}"

# Start applications
echo "Starting application services..."
sudo systemctl start odoo
sudo systemctl start nginx

echo "Rollback completed"
echo "Migration ${MIGRATION_NAME} has been rolled back"
```

### 8.2 Partial Rollback Script

```bash
#!/bin/bash
# partial_rollback.sh
# Rollback specific tables or data changes

ROLLBACK_TYPE="${1}"  # table, transaction, or data
TARGET="${2}"

# This is a template - customize based on specific rollback needs
case ${ROLLBACK_TYPE} in
    table)
        # Restore specific table from backup
        ./restore_single_table.sh "${TARGET}" "latest_backup.dump"
        ;;
    
    transaction)
        # Use pg_dump with specific transaction ID
        echo "Transaction rollback not implemented - use PITR instead"
        ;;
    
    data)
        # Delete specific data
        echo "Executing data rollback: ${TARGET}"
        sudo -u postgres psql -d smart_distribution_prod -f "${TARGET}"
        ;;
esac
```

---

## 9. Troubleshooting

### 9.1 Common Restore Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| "database is being accessed by other users" | Active connections | Terminate connections: `SELECT pg_terminate_backend(pid)...` |
| "out of memory" | Insufficient RAM | Increase work_mem, use --jobs=1 |
| "disk full" | No space for restore | Clean up disk or restore to different location |
| "corrupted archive" | Backup file damaged | Try different backup or check S3 integrity |
| "permission denied" | Wrong ownership | Run as postgres user or fix permissions |
| "constraint violation" | Data inconsistencies | Use --disable-triggers or fix data |

### 9.2 Emergency Contacts

| Role | Contact | Responsibility |
|------|---------|---------------|
| DBA Lead | dba@smartdistributionbd.com | Restore coordination |
| System Admin | sysadmin@smartdistributionbd.com | Infrastructure support |
| Application Lead | dev@smartdistributionbd.com | Application validation |
| Project Manager | pm@smartdistributionbd.com | Stakeholder communication |

### 9.3 Restore Log Template

```markdown
# Restore Log Template

**Date:** ___________
**Performed By:** ___________
**Reason:** ___________

## Pre-Restore
- [ ] Backup verified: _______
- [ ] Stakeholders notified: _______
- [ ] Downtime scheduled: _______
- [ ] Rollback plan ready: _______

## Restore Details
- Source Backup: _______
- Target Database: _______
- Start Time: _______
- End Time: _______
- Issues Encountered: _______

## Post-Restore
- [ ] Verification passed: _______
- [ ] Applications restarted: _______
- [ ] Monitoring alerts checked: _______
- [ ] Stakeholders notified: _______

## Sign-off
**DBA:** ___________ Date: _______
**Application:** ___________ Date: _______
```

---

**Document End**
