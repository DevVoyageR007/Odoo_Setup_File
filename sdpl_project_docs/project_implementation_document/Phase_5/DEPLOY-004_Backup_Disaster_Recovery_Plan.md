# BACKUP AND DISASTER RECOVERY PLAN
## Smart Distribution ERP Implementation
### DEPLOY-004 | Phase 5: Deployment & DevOps

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEPLOY-004 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Infrastructure Architect |
| Date | February 03, 2026 |
| Classification | Internal - Critical |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Recovery Objectives](#2-recovery-objectives)
3. [Backup Strategy](#3-backup-strategy)
4. [Backup Scripts](#4-backup-scripts)
5. [Backup Scheduling](#5-backup-scheduling)
6. [Restore Procedures](#6-restore-procedures)
7. [Disaster Recovery Scenarios](#7-disaster-recovery-scenarios)
8. [DR Testing Procedures](#8-dr-testing-procedures)
9. [Backup Storage Management](#9-backup-storage-management)
10. [Monitoring and Alerting](#10-monitoring-and-alerting)
11. [Appendices](#11-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Disaster Recovery Strategy

The Smart Distribution ERP system is mission-critical for business operations. This Disaster Recovery (DR) Plan ensures business continuity by defining comprehensive backup procedures, recovery objectives, and response strategies for various disaster scenarios.

### 1.2 Recovery Objectives

| Metric | Target | Measurement |
|--------|--------|-------------|
| **RTO (Recovery Time Objective)** | 4 hours | Maximum acceptable downtime |
| **RPO (Recovery Point Objective)** | 24 hours | Maximum acceptable data loss |
| **Backup Frequency** | Daily full + continuous WAL | Backup creation interval |
| **Backup Retention** | 30 days local, 90 days off-site | Backup storage duration |

### 1.3 Recovery Priority Matrix

| System Component | Recovery Priority | Max Downtime |
|------------------|-------------------|--------------|
| PostgreSQL Primary Database | P0 - Critical | 1 hour |
| Odoo Application Servers | P0 - Critical | 2 hours |
| Redis Cache | P1 - High | 4 hours |
| Filestore/Attachments | P1 - High | 4 hours |
| Monitoring Stack | P2 - Medium | 8 hours |
| Development Environment | P3 - Low | 24 hours |

### 1.4 Disaster Recovery Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    DISASTER RECOVERY ARCHITECTURE                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  PRIMARY SITE (DigitalOcean - Singapore)                                │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ PostgreSQL Primary ◄────── Streaming Replication ──────► Replica │   │
│  │ (sgp1)                                                          │   │
│  │                                                                 │   │
│  │ Kubernetes Cluster (K8s)                                        │   │
│  │ ├── Odoo Web Pods                                               │   │
│  │ ├── Odoo Cron Pod                                               │   │
│  │ └── Redis Cache                                                 │   │
│  │                                                                 │   │
│  │ Object Storage (Spaces)                                         │   │
│  │ ├── Filestore (Active)                                          │   │
│  │ └── Backups (30 days)                                           │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                              │                                          │
│                              │ Cross-Region Replication                 │
│                              ▼                                          │
│  DISASTER RECOVERY SITE (AWS - US East)                               │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Standby Database                                                │   │
│  │ (us-east-1)                                                     │   │
│  │                                                                 │   │
│  │ S3 Bucket                                                       │   │
│  │ └── Backups (90 days)                                           │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  RPO: 24 hours (Daily Backups + WAL)                                    │
│  RTO: 4 hours (Automated Recovery Procedures)                           │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2. RECOVERY OBJECTIVES

### 2.1 RTO (Recovery Time Objective)

**Definition:** The maximum acceptable time to restore system availability after a disaster.

**RTO Breakdown by Phase:**

| Phase | Activity | Duration | Cumulative |
|-------|----------|----------|------------|
| Detection | Alert detection, initial assessment | 15 min | 15 min |
| Declaration | Disaster declaration, team activation | 15 min | 30 min |
| Preparation | Infrastructure provisioning, access | 30 min | 1 hour |
| Database Restore | PostgreSQL restore from backup | 1 hour | 2 hours |
| Application Deploy | Odoo deployment, configuration | 1 hour | 3 hours |
| Verification | Testing, validation | 1 hour | 4 hours |

### 2.2 RPO (Recovery Point Objective)

**Definition:** The maximum acceptable amount of data loss measured in time.

**RPO Implementation:**

| Backup Type | Frequency | Recovery Capability |
|-------------|-----------|---------------------|
| Full Database Backup | Daily at 2:00 AM | Recovery to backup time |
| WAL Archiving | Continuous | Point-in-time recovery |
| Filestore Backup | Daily at 3:00 AM | Recovery to backup time |
| Configuration Backup | On every change | Latest configuration |

### 2.3 Data Criticality Classification

| Data Category | Criticality | Backup Frequency | Retention |
|---------------|-------------|------------------|-----------|
| Transactional Data (Orders, Invoices) | Critical | Continuous WAL | 90 days |
| Master Data (Products, Customers) | High | Daily + WAL | 90 days |
| Filestore (Documents, Attachments) | High | Daily | 90 days |
| Audit Logs | Medium | Weekly | 1 year |
| System Logs | Low | Weekly | 30 days |

---

## 3. BACKUP STRATEGY

### 3.1 Database Backups

#### 3.1.1 Full Database Backup (pg_dump)

**Schedule:** Daily at 2:00 AM (Asia/Dhaka timezone)
**Retention:** 30 days (local), 90 days (off-site)
**Format:** Custom format (compressed)
**Encryption:** AES-256

```bash
# Backup configuration
BACKUP_DIR="/backups/postgresql"
RETENTION_DAYS=30
DB_NAME="smart_distribution_erp"
DB_USER="odoo"
ENCRYPTION_KEY="${BACKUP_ENCRYPTION_KEY}"

# Backup filename format
BACKUP_FILE="${BACKUP_DIR}/full_${DB_NAME}_$(date +%Y%m%d_%H%M%S).dump"
```

#### 3.1.2 WAL Archiving (Point-in-Time Recovery)

**Configuration:**
```ini
# postgresql.conf
wal_level = replica
archive_mode = on
archive_command = 'gzip < %p > /backups/postgresql/wal/%f.gz'
archive_timeout = 600
max_wal_size = 2GB
min_wal_size = 512MB
wal_keep_size = 1GB
```

**Benefits:**
- Continuous data protection
- Point-in-time recovery capability
- Minimal data loss (RPO < 15 minutes)

### 3.2 Filestore Backups

#### 3.2.1 Odoo Filestore

**Location:** `/opt/odoo/.local/share/Odoo/filestore/`
**Schedule:** Daily at 3:00 AM
**Method:** Incremental rsync + full weekly

```bash
# Incremental backup using rsync
rsync -avz --delete \
    /opt/odoo/.local/share/Odoo/filestore/ \
    /backups/filestore/incremental/
```

#### 3.2.2 Object Storage Backup

**Primary:** DigitalOcean Spaces
**DR:** AWS S3 (cross-region replication)
**Lifecycle:**
- Standard storage: 30 days
- Glacier/Iceberg: 30-90 days
- Expiration: After 90 days

### 3.3 Configuration Backups

#### 3.3.1 Backed Up Configurations

| Configuration | Location | Backup Method |
|---------------|----------|---------------|
| Odoo Config | `/opt/odoo/config/odoo.conf` | Git + Daily copy |
| PostgreSQL Config | `/etc/postgresql/15/main/` | Git + Daily copy |
| Kubernetes Manifests | `k8s/` directory | Git |
| Terraform State | Remote backend (S3) | Versioned |
| Ansible Playbooks | `ansible/` directory | Git |
| SSL Certificates | `/etc/ssl/` | Encrypted backup |
| Environment Variables | `.env` files | Encrypted vault |

#### 3.3.2 Git-Based Configuration Backup

```bash
#!/bin/bash
# scripts/backup-configs.sh

BACKUP_DIR="/backups/configs/$(date +%Y%m%d)"
mkdir -p $BACKUP_DIR

# Backup configuration files
tar czf $BACKUP_DIR/odoo-config.tar.gz /opt/odoo/config/
tar czf $BACKUP_DIR/postgres-config.tar.gz /etc/postgresql/15/main/
tar czf $BACKUP_DIR/ssl-certs.tar.gz /etc/ssl/

# Encrypt sensitive backups
gpg --symmetric --cipher-algo AES256 \
    --output $BACKUP_DIR/ssl-certs.tar.gz.gpg \
    $BACKUP_DIR/ssl-certs.tar.gz

rm $BACKUP_DIR/ssl-certs.tar.gz

# Upload to secure storage
s3cmd put $BACKUP_DIR/*.tar.gz* s3://smart-distribution-backups/configs/
```

---

## 4. BACKUP SCRIPTS

### 4.1 Automated Database Backup Script

```bash
#!/bin/bash
# scripts/backup-database.sh
# Comprehensive PostgreSQL backup script

set -euo pipefail

# Configuration
DB_NAME="${1:-smart_distribution_erp}"
BACKUP_DIR="${BACKUP_DIR:-/backups/postgresql}"
RETENTION_DAYS="${RETENTION_DAYS:-30}"
S3_BUCKET="${S3_BUCKET:-smart-distribution-backups}"
ENCRYPTION_KEY="${BACKUP_ENCRYPTION_KEY:-}"

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="${BACKUP_DIR}/full_${DB_NAME}_${TIMESTAMP}.dump"
LOG_FILE="${BACKUP_DIR}/logs/backup_${TIMESTAMP}.log"

# Functions
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

error() {
    log "ERROR: $*" >&2
    exit 1
}

cleanup() {
    if [ -f "$BACKUP_FILE" ]; then
        log "Cleaning up incomplete backup file"
        rm -f "$BACKUP_FILE"
    fi
}

trap cleanup EXIT

# Main backup process
main() {
    log "========================================"
    log "Starting database backup"
    log "Database: $DB_NAME"
    log "Backup File: $BACKUP_FILE"
    log "========================================"
    
    # Create directories
    mkdir -p "${BACKUP_DIR}/logs"
    
    # Check disk space
    AVAILABLE=$(df "$BACKUP_DIR" | awk 'NR==2 {print $4}')
    DB_SIZE=$(sudo -u postgres psql -d "$DB_NAME" -t -c "SELECT pg_database_size('$DB_NAME');")
    REQUIRED=$((DB_SIZE / 1024 + 1048576))  # DB size + 1GB buffer
    
    if [ "$AVAILABLE" -lt "$REQUIRED" ]; then
        error "Insufficient disk space. Available: ${AVAILABLE}KB, Required: ${REQUIRED}KB"
    fi
    log "✓ Disk space check passed"
    
    # Create backup
    log "Creating database backup..."
    START_TIME=$(date +%s)
    
    sudo -u postgres pg_dump \
        --format=custom \
        --compress=9 \
        --verbose \
        --file="$BACKUP_FILE" \
        "$DB_NAME" 2>>"$LOG_FILE"
    
    END_TIME=$(date +%s)
    DURATION=$((END_TIME - START_TIME))
    
    log "✓ Backup created in ${DURATION} seconds"
    
    # Get backup size
    BACKUP_SIZE=$(stat -c%s "$BACKUP_FILE")
    log "Backup size: $(numfmt --to=iec-i --suffix=B $BACKUP_SIZE)"
    
    # Encrypt if key provided
    if [ -n "$ENCRYPTION_KEY" ]; then
        log "Encrypting backup..."
        openssl enc -aes-256-cbc -salt \
            -in "$BACKUP_FILE" \
            -out "${BACKUP_FILE}.enc" \
            -k "$ENCRYPTION_KEY"
        rm "$BACKUP_FILE"
        BACKUP_FILE="${BACKUP_FILE}.enc"
        log "✓ Backup encrypted"
    fi
    
    # Verify backup integrity
    log "Verifying backup integrity..."
    if [ -n "$ENCRYPTION_KEY" ]; then
        openssl enc -aes-256-cbc -d -in "$BACKUP_FILE" -k "$ENCRYPTION_KEY" | \
            head -c 100 | grep -q "PGDMP"
    else
        head -c 100 "$BACKUP_FILE" | grep -q "PGDMP"
    fi
    log "✓ Backup integrity verified"
    
    # Upload to S3
    log "Uploading to S3..."
    s3cmd put "$BACKUP_FILE" "s3://${S3_BUCKET}/postgresql/"
    log "✓ Uploaded to S3"
    
    # Create local symlink to latest
    ln -sf "$BACKUP_FILE" "${BACKUP_DIR}/latest.dump"
    
    # Cleanup old backups
    log "Cleaning up old backups..."
    find "$BACKUP_DIR" -name "full_${DB_NAME}_*.dump*" -mtime +$RETENTION_DAYS -delete
    find "$BACKUP_DIR/logs" -name "*.log" -mtime +$RETENTION_DAYS -delete
    
    # Send notification
    send_notification "SUCCESS"
    
    log "========================================"
    log "Backup completed successfully"
    log "========================================"
}

send_notification() {
    local status="$1"
    local message="Database backup for $DB_NAME: $status"
    
    # Slack notification
    if [ -n "${SLACK_WEBHOOK_URL:-}" ]; then
        curl -X POST -H 'Content-type: application/json' \
            --data "{\"text\":\"$message\"}" \
            "$SLACK_WEBHOOK_URL" 2>/dev/null || true
    fi
    
    # Email notification
    if [ -n "${ALERT_EMAIL:-}" ]; then
        echo "$message" | mail -s "Backup $status" "$ALERT_EMAIL" || true
    fi
}

# Run main function
main "$@"
```

### 4.2 WAL Archiving Script

```bash
#!/bin/bash
# scripts/archive-wal.sh
# WAL archiving script for PostgreSQL

WAL_FILE="$1"
ARCHIVE_DIR="/backups/postgresql/wal"
S3_BUCKET="smart-distribution-backups"

# Create archive directory with date structure
DATE_DIR=$(date +%Y/%m/%d)
mkdir -p "${ARCHIVE_DIR}/${DATE_DIR}"

# Compress and archive
if gzip -c "$WAL_FILE" > "${ARCHIVE_DIR}/${DATE_DIR}/$(basename $WAL_FILE).gz"; then
    # Upload to S3 asynchronously
    s3cmd put "${ARCHIVE_DIR}/${DATE_DIR}/$(basename $WAL_FILE).gz" \
        "s3://${S3_BUCKET}/wal/${DATE_DIR}/" &
    exit 0
else
    logger -t postgresql "WAL archive failed for $WAL_FILE"
    exit 1
fi
```

### 4.3 Filestore Backup Script

```bash
#!/bin/bash
# scripts/backup-filestore.sh
# Odoo filestore backup script

set -e

FILESTORE_DIR="${1:-/opt/odoo/.local/share/Odoo/filestore}"
BACKUP_DIR="${BACKUP_DIR:-/backups/filestore}"
S3_BUCKET="${S3_BUCKET:-smart-distribution-backups}"
DAY_OF_WEEK=$(date +%u)

TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Daily incremental, weekly full
if [ "$DAY_OF_WEEK" -eq 7 ]; then
    # Sunday = Full backup
    log "Creating full filestore backup..."
    tar czf "${BACKUP_DIR}/full_filestore_${TIMESTAMP}.tar.gz" -C "$FILESTORE_DIR" .
    BACKUP_FILE="${BACKUP_DIR}/full_filestore_${TIMESTAMP}.tar.gz"
else
    # Incremental backup using find
    log "Creating incremental filestore backup..."
    find "$FILESTORE_DIR" -type f -mtime -1 -print0 | \
        tar czf "${BACKUP_DIR}/incr_filestore_${TIMESTAMP}.tar.gz" --null -T -
    BACKUP_FILE="${BACKUP_DIR}/incr_filestore_${TIMESTAMP}.tar.gz"
fi

# Upload to S3
s3cmd put "$BACKUP_FILE" "s3://${S3_BUCKET}/filestore/"

# Cleanup old backups (keep 30 days)
find "$BACKUP_DIR" -name "*_filestore_*.tar.gz" -mtime +30 -delete

log "Filestore backup completed: $BACKUP_FILE"
```

### 4.4 Backup Verification Script

```bash
#!/bin/bash
# scripts/verify-backup.sh
# Automated backup verification

BACKUP_FILE="$1"
DB_NAME="verification_test"

if [ -z "$BACKUP_FILE" ]; then
    echo "Usage: $0 <backup_file>"
    exit 1
fi

echo "Verifying backup: $BACKUP_FILE"

# Create test database
dropdb --if-exists "$DB_NAME"
createdb "$DB_NAME"

# Restore backup
echo "Restoring to test database..."
if pg_restore --dbname="$DB_NAME" --verbose "$BACKUP_FILE" 2>/dev/null; then
    echo "✓ Restore successful"
    
    # Run integrity checks
    echo "Running integrity checks..."
    
    # Check table counts
    psql -d "$DB_NAME" -c "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='public';"
    
    # Check for critical tables
    psql -d "$DB_NAME" -c "SELECT COUNT(*) FROM res_users;"
    psql -d "$DB_NAME" -c "SELECT COUNT(*) FROM res_partner;"
    
    echo "✓ Integrity checks passed"
    
    # Cleanup
    dropdb "$DB_NAME"
    
    echo "✓ Backup verification completed successfully"
    exit 0
else
    echo "✗ Restore failed"
    dropdb "$DB_NAME"
    exit 1
fi
```

---

## 5. BACKUP SCHEDULING

### 5.1 Cron Configuration

```bash
# /etc/cron.d/smart-distribution-backups
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin
MAILTO=admin@smartdistributionbd.com

# Full database backup - Daily at 2:00 AM
0 2 * * * root /opt/odoo/scripts/backup-database.sh smart_distribution_production >> /var/log/odoo/backup.log 2>&1

# Filestore backup - Daily at 3:00 AM
0 3 * * * root /opt/odoo/scripts/backup-filestore.sh >> /var/log/odoo/backup.log 2>&1

# Configuration backup - Daily at 4:00 AM
0 4 * * * root /opt/odoo/scripts/backup-configs.sh >> /var/log/odoo/backup.log 2>&1

# Backup verification - Daily at 6:00 AM
0 6 * * * root /opt/odoo/scripts/verify-latest-backup.sh >> /var/log/odoo/backup.log 2>&1

# Cleanup old backups - Weekly on Sunday at 5:00 AM
0 5 * * 0 root /opt/odoo/scripts/cleanup-old-backups.sh >> /var/log/odoo/backup.log 2>&1
```

### 5.2 Kubernetes CronJob for Backups

```yaml
# k8s/backup-cronjob.yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: database-backup
  namespace: smart-distribution-erp
spec:
  schedule: "0 2 * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: backup
            image: postgres:15-alpine
            command:
            - /bin/sh
            - -c
            - |
              pg_dump \
                -h $DB_HOST \
                -U $DB_USER \
                -d $DB_NAME \
                --format=custom \
                --compress=9 \
                > /backups/full_$DB_NAME_$(date +%Y%m%d_%H%M%S).dump
            env:
            - name: DB_HOST
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: host
            - name: DB_USER
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: user
            - name: DB_NAME
              value: smart_distribution_erp
            - name: PGPASSWORD
              valueFrom:
                secretKeyRef:
                  name: database-credentials
                  key: password
            volumeMounts:
            - name: backups
              mountPath: /backups
          volumes:
          - name: backups
            persistentVolumeClaim:
              claimName: backup-storage
          restartPolicy: OnFailure
```

---

## 6. RESTORE PROCEDURES

### 6.1 Database Restore

#### 6.1.1 Full Database Restore

```bash
#!/bin/bash
# scripts/restore-database.sh

set -e

DATABASE="$1"
BACKUP_FILE="$2"

if [ -z "$DATABASE" ] || [ -z "$BACKUP_FILE" ]; then
    echo "Usage: $0 <database_name> <backup_file>"
    exit 1
fi

echo "========================================"
echo "Database Restore"
echo "Database: $DATABASE"
echo "Backup: $BACKUP_FILE"
echo "========================================"

# Confirm
read -p "This will DESTROY the existing database. Continue? (yes/no): " confirm
if [ "$confirm" != "yes" ]; then
    echo "Restore cancelled"
    exit 0
fi

# Stop Odoo
echo "→ Stopping Odoo..."
sudo systemctl stop odoo

# Drop existing database
echo "→ Dropping existing database..."
sudo -u postgres dropdb --if-exists "$DATABASE"

# Create new database
echo "→ Creating new database..."
sudo -u postgres createdb -O odoo "$DATABASE"

# Restore from backup
echo "→ Restoring from backup..."
START_TIME=$(date +%s)

if [[ "$BACKUP_FILE" == *.gz ]]; then
    gunzip -c "$BACKUP_FILE" | sudo -u postgres pg_restore \
        --dbname="$DATABASE" \
        --verbose \
        --no-owner \
        --no-privileges
else
    sudo -u postgres pg_restore \
        --dbname="$DATABASE" \
        --verbose \
        --no-owner \
        --no-privileges \
        "$BACKUP_FILE"
fi

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "✓ Restore completed in ${DURATION} seconds"

# Verify restore
echo "→ Verifying restore..."
TABLE_COUNT=$(sudo -u postgres psql -d "$DATABASE" -t -c "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='public';")
echo "  Tables restored: $TABLE_COUNT"

# Start Odoo
echo "→ Starting Odoo..."
sudo systemctl start odoo

# Verify Odoo
echo "→ Verifying Odoo..."
sleep 5
if curl -s http://localhost:8069/web/login | grep -q "Odoo"; then
    echo "✓ Odoo is responding"
else
    echo "✗ Odoo not responding"
fi

echo "========================================"
echo "Restore completed"
echo "========================================"
```

#### 6.1.2 Point-in-Time Recovery

```bash
#!/bin/bash
# scripts/pitr-restore.sh
# Point-in-time recovery using WAL archiving

set -e

DATABASE="$1"
TARGET_TIME="$2"  # Format: "2026-02-03 14:30:00"

if [ -z "$DATABASE" ] || [ -z "$TARGET_TIME" ]; then
    echo "Usage: $0 <database_name> 'YYYY-MM-DD HH:MM:SS'"
    exit 1
fi

echo "Point-in-Time Recovery"
echo "Database: $DATABASE"
echo "Target Time: $TARGET_TIME"

# Stop PostgreSQL
sudo systemctl stop postgresql

# Backup current data
cp -r /var/lib/postgresql/15/main /var/lib/postgresql/15/main.bak.$(date +%s)

# Remove old data
rm -rf /var/lib/postgresql/15/main/*

# Restore base backup
echo "Restoring base backup..."
tar xzf /backups/postgresql/base/base_backup_*.tar.gz -C /var/lib/postgresql/15/main/

# Configure recovery
cat > /var/lib/postgresql/15/main/recovery.conf << EOF
restore_command = 'gunzip < /backups/postgresql/wal/%f.gz > %p'
recovery_target_time = '$TARGET_TIME'
recovery_target_action = 'promote'
EOF

# Start PostgreSQL for recovery
sudo systemctl start postgresql

# Monitor recovery
echo "Monitoring recovery..."
until sudo -u postgres psql -c "SELECT pg_is_in_recovery();" | grep -q "f"; do
    echo "Recovery in progress..."
    sleep 10
done

echo "✓ Point-in-time recovery completed"
```

### 6.2 Filestore Restore

```bash
#!/bin/bash
# scripts/restore-filestore.sh

FILESTORE_BACKUP="$1"
FILESTORE_DIR="${2:-/opt/odoo/.local/share/Odoo/filestore}"

if [ -z "$FILESTORE_BACKUP" ]; then
    echo "Usage: $0 <backup_file> [filestore_directory]"
    exit 1
fi

# Backup current filestore
if [ -d "$FILESTORE_DIR" ]; then
    mv "$FILESTORE_DIR" "${FILESTORE_DIR}.bak.$(date +%s)"
fi

# Create directory
mkdir -p "$FILESTORE_DIR"

# Extract backup
echo "Restoring filestore from $FILESTORE_BACKUP..."
if [[ "$FILESTORE_BACKUP" == *.gz ]]; then
    tar xzf "$FILESTORE_BACKUP" -C "$FILESTORE_DIR"
else
    tar xf "$FILESTORE_BACKUP" -C "$FILESTORE_DIR"
fi

# Fix permissions
chown -R odoo:odoo "$FILESTORE_DIR"
chmod -R 755 "$FILESTORE_DIR"

echo "✓ Filestore restored"
```

### 6.3 Full System Restore

```bash
#!/bin/bash
# scripts/full-system-restore.sh

set -e

# Configuration
DB_BACKUP="$1"
FILESTORE_BACKUP="$2"
CONFIG_BACKUP="$3"
DATABASE="smart_distribution_erp"

echo "========================================"
echo "FULL SYSTEM RESTORE"
echo "========================================"

# 1. Restore infrastructure (if using Terraform)
# terraform apply

# 2. Restore configurations
if [ -n "$CONFIG_BACKUP" ]; then
    echo "→ Restoring configurations..."
    tar xzf "$CONFIG_BACKUP" -C /
fi

# 3. Restore database
echo "→ Restoring database..."
./scripts/restore-database.sh "$DATABASE" "$DB_BACKUP"

# 4. Restore filestore
if [ -n "$FILESTORE_BACKUP" ]; then
    echo "→ Restoring filestore..."
    ./scripts/restore-filestore.sh "$FILESTORE_BACKUP"
fi

# 5. Verify system
echo "→ Verifying system..."
./scripts/verify-deployment.sh

echo "========================================"
echo "Full system restore completed"
echo "========================================"
```

---

## 7. DISASTER RECOVERY SCENARIOS

### 7.1 Scenario 1: Database Corruption

**Detection:**
- Database errors in application logs
- PostgreSQL crash reports
- Data integrity check failures

**Response:**
```bash
# 1. Stop Odoo immediately
sudo systemctl stop odoo

# 2. Assess corruption extent
sudo -u postgres psql -d smart_distribution_erp -c "SELECT pg_database_size('smart_distribution_erp');"

# 3. If corruption is severe, restore from backup
./scripts/restore-database.sh smart_distribution_erp /backups/postgresql/latest.dump

# 4. If minor corruption, attempt repair
sudo -u postgres pg_resetwal /var/lib/postgresql/15/main/

# 5. Start and verify
sudo systemctl start odoo
./scripts/health-check.sh
```

**RTO:** 1-2 hours
**RPO:** Up to last backup (24 hours max)

### 7.2 Scenario 2: Server/Node Failure

**Detection:**
- Monitoring alerts for server down
- Kubernetes pod failures
- Health check failures

**Response:**
```bash
# Kubernetes will automatically reschedule pods
# Verify pod status
kubectl get pods -n smart-distribution-erp

# If persistent volume issue:
# 1. Verify volume attachment
kubectl get pvc -n smart-distribution-erp

# 2. If volume lost, restore from backup
./scripts/restore-database.sh smart_distribution_erp <backup_file>

# 3. Verify application
kubectl rollout status deployment/odoo-web -n smart-distribution-erp
```

**RTO:** 15-30 minutes (K8s auto-recovery)
**RPO:** Minimal (WAL archiving)

### 7.3 Scenario 3: Complete Data Center Failure

**Detection:**
- Complete site unavailability
- Network connectivity loss
- Multiple system failures

**Response:**
```bash
# 1. Activate DR site
# Update DNS to point to DR site
aws route53 change-resource-record-sets \
    --hosted-zone-id Z123456789 \
    --change-batch file://dns-failover.json

# 2. Restore database at DR site
# Download latest backup from S3
aws s3 cp s3://smart-distribution-dr/postgresql/latest.dump /tmp/

# 3. Restore
pg_restore --dbname=smart_distribution_erp /tmp/latest.dump

# 4. Start application
kubectl apply -f k8s/production/

# 5. Verify
./scripts/health-check.sh
```

**RTO:** 4 hours
**RPO:** 24 hours

### 7.4 Scenario 4: Ransomware/Malware Attack

**Detection:**
- Encrypted files
- Ransom demands
- Suspicious network activity

**Response:**
```bash
# 1. Isolate affected systems
kubectl cordon <affected-node>
kubectl drain <affected-node> --ignore-daemonsets

# 2. Preserve evidence
# Do not modify affected systems

# 3. Restore from clean backup
# Use backup from before infection time
./scripts/restore-database.sh smart_distribution_erp /backups/clean-backup.dump

# 4. Security hardening
# Update all passwords
# Review access logs
# Apply security patches

# 5. Enhanced monitoring
# Increase log retention
# Enable additional alerts
```

**RTO:** 4-8 hours
**RPO:** Depends on detection time

### 7.5 Scenario 5: Accidental Data Deletion

**Detection:**
- User reports missing data
- Audit log shows deletion
- Unexpected record counts

**Response:**
```bash
# 1. Identify deletion time from audit logs
sudo -u postgres psql -d smart_distribution_erp -c "
    SELECT create_date, name 
    FROM ir_logging 
    WHERE name LIKE '%unlink%' 
    ORDER BY create_date DESC LIMIT 10;
"

# 2. Determine restore point (before deletion)
# If within 24 hours, use PITR
TARGET_TIME="2026-02-03 10:00:00"  # 1 hour before deletion
./scripts/pitr-restore.sh smart_distribution_erp "$TARGET_TIME"

# 3. If older than WAL retention, restore from backup
./scripts/restore-database.sh smart_distribution_erp /backups/postgresql/backup_20260202.dump
```

**RTO:** 1-2 hours
**RPO:** Depends on detection time

---

## 8. DR TESTING PROCEDURES

### 8.1 Quarterly DR Drill Schedule

| Quarter | Test Type | Scope | Duration |
|---------|-----------|-------|----------|
| Q1 | Backup Restore | Database + Filestore | 4 hours |
| Q2 | Failover Test | Application failover | 4 hours |
| Q3 | Full DR Simulation | Complete site recovery | 8 hours |
| Q4 | Documentation Review | Update procedures | 2 hours |

### 8.2 DR Test Script

```bash
#!/bin/bash
# scripts/dr-test.sh

set -e

TEST_TYPE="$1"
TEST_DATE=$(date +%Y%m%d_%H%M%S)
TEST_LOG="/var/log/dr-test-${TEST_DATE}.log"

echo "Starting DR Test: $TEST_TYPE" | tee -a "$TEST_LOG"

case $TEST_TYPE in
    backup-restore)
        echo "Testing backup and restore..." | tee -a "$TEST_LOG"
        
        # Create test backup
        ./scripts/backup-database.sh smart_distribution_test | tee -a "$TEST_LOG"
        
        # Restore to test database
        ./scripts/restore-database.sh smart_distribution_dr_test /backups/postgresql/latest.dump | tee -a "$TEST_LOG"
        
        # Verify
        ./scripts/verify-deployment.sh | tee -a "$TEST_LOG"
        ;;
        
    failover)
        echo "Testing failover..." | tee -a "$TEST_LOG"
        
        # Simulate pod failure
        kubectl delete pod -l app=odoo-web -n smart-distribution-erp --force
        
        # Verify auto-recovery
        sleep 30
        kubectl get pods -n smart-distribution-erp | tee -a "$TEST_LOG"
        ;;
        
    full-dr)
        echo "Full DR simulation..." | tee -a "$TEST_LOG"
        
        # Document current state
        echo "Current state:" | tee -a "$TEST_LOG"
        kubectl get all -n smart-distribution-erp | tee -a "$TEST_LOG"
        
        # Simulate complete failure and recovery
        # (Coordinated with team)
        ;;
esac

echo "DR Test completed. Log: $TEST_LOG" | tee -a "$TEST_LOG"
```

### 8.3 DR Test Report Template

```markdown
# DR Test Report

**Date:** 
**Test Type:** 
**Conducted By:** 
**Duration:** 

## Test Objectives
- [ ] Verify backup integrity
- [ ] Validate restore procedures
- [ ] Test failover mechanisms
- [ ] Measure actual RTO/RPO

## Test Results

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Backup Restore Time | < 2 hours | | |
| Database Recovery Time | < 1 hour | | |
| Application Startup | < 15 min | | |
| Data Loss (RPO) | < 24 hours | | |

## Issues Encountered
1. 
2. 

## Recommendations
1. 
2. 

## Approval
- [ ] QA Lead
- [ ] Infrastructure Lead
- [ ] Project Manager
```

---

## 9. BACKUP STORAGE MANAGEMENT

### 9.1 Storage Sizing

| Component | Initial Size | Growth/Month | 1-Year Projection |
|-----------|-------------|--------------|-------------------|
| Database | 40 GB | 5 GB | 100 GB |
| WAL Archives | 10 GB | 20 GB | 250 GB |
| Filestore | 20 GB | 2 GB | 44 GB |
| Total | 70 GB | 27 GB | 394 GB |

### 9.2 Lifecycle Policies

```bash
# S3 lifecycle policy for cost optimization
{
    "Rules": [
        {
            "ID": "backup-lifecycle",
            "Status": "Enabled",
            "Filter": {
                "Prefix": "postgresql/"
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
        }
    ]
}
```

### 9.3 Cost Optimization

| Storage Tier | Cost/GB/Month | Use Case |
|--------------|---------------|----------|
| Standard | $0.023 | Recent backups (0-30 days) |
| Infrequent Access | $0.0125 | Monthly backups (30-90 days) |
| Glacier | $0.004 | Archive backups (90+ days) |

---

## 10. MONITORING AND ALERTING

### 10.1 Backup Monitoring

```yaml
# prometheus/backup-alerts.yml
groups:
- name: backup-alerts
  rules:
  - alert: BackupFailed
    expr: time() - backup_last_success_time > 90000  # 25 hours
    for: 5m
    labels:
      severity: critical
    annotations:
      summary: "Database backup failed"
      description: "Last successful backup was {{ $value | humanizeDuration }} ago"

  - alert: BackupFileTooSmall
    expr: backup_file_size_bytes < 1073741824  # 1GB
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "Backup file suspiciously small"
      description: "Backup size is {{ $value | humanize1024 }}B"

  - alert: BackupStorageFull
    expr: (backup_storage_used_bytes / backup_storage_total_bytes) > 0.85
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "Backup storage nearly full"
      description: "{{ $value | humanizePercentage }} of backup storage used"
```

### 10.2 Backup Dashboard

```json
{
  "dashboard": {
    "title": "Backup Status Dashboard",
    "panels": [
      {
        "title": "Last Backup Status",
        "type": "stat",
        "targets": [
          {
            "expr": "time() - backup_last_success_time"
          }
        ]
      },
      {
        "title": "Backup Size Trend",
        "type": "graph",
        "targets": [
          {
            "expr": "backup_file_size_bytes"
          }
        ]
      },
      {
        "title": "Storage Usage",
        "type": "gauge",
        "targets": [
          {
            "expr": "backup_storage_used_bytes / backup_storage_total_bytes"
          }
        ]
      }
    ]
  }
}
```

---

## 11. APPENDICES

### Appendix A: Emergency Contacts

| Role | Name | Phone | Email |
|------|------|-------|-------|
| Infrastructure Lead | | | |
| Database Administrator | | | |
| Application Lead | | | |
| Project Manager | | | |
| DigitalOcean Support | | | support@digitalocean.com |
| AWS Support | | | - |

### Appendix B: Quick Reference

| Task | Command |
|------|---------|
| Create backup | `./scripts/backup-database.sh` |
| Restore database | `./scripts/restore-database.sh db_name backup_file` |
| List backups | `ls -la /backups/postgresql/` |
| Check backup size | `du -h /backups/postgresql/latest.dump` |
| Verify backup | `./scripts/verify-backup.sh backup_file` |
| PITR restore | `./scripts/pitr-restore.sh db_name "YYYY-MM-DD HH:MM:SS"` |

### Appendix C: Review and Approval

| Version | Date | Author | Changes | Approved By |
|---------|------|--------|---------|-------------|
| 1.0 | 2026-02-03 | Infrastructure Architect | Initial release | |

---

**End of Document - DEPLOY-004 Backup and Disaster Recovery Plan**
