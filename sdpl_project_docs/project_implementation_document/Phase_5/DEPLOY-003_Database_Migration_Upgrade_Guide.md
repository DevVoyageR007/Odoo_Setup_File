# DATABASE MIGRATION AND UPGRADE GUIDE
## Smart Distribution ERP Implementation
### DEPLOY-003 | Phase 5: Deployment & DevOps

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEPLOY-003 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Database Architect |
| Date | March 01, 2026 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy.
| Classification | Internal - Technical Standard |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Odoo Database Migration Fundamentals](#2-odoo-database-migration-fundamentals)
3. [Migration Scenarios](#3-migration-scenarios)
4. [Migration Script Development](#4-migration-script-development)
5. [Pre-Migration Checklist](#5-pre-migration-checklist)
6. [Migration Execution Procedures](#6-migration-execution-procedures)
7. [Post-Migration Verification](#7-post-migration-verification)
8. [Rollback Procedures](#8-rollback-procedures)
9. [Migration Best Practices](#9-migration-best-practices)
10. [Migration Troubleshooting](#10-migration-troubleshooting)
11. [Appendices](#11-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Migration Strategy

Database migrations are a critical component of the Smart Distribution ERP lifecycle. This guide provides comprehensive procedures for managing database schema changes, data transformations, and version upgrades while maintaining data integrity and minimizing downtime.

### 1.2 Migration Philosophy

- **Safety First:** Every migration must be reversible
- **Test Thoroughly:** All migrations tested on staging before production
- **Incremental Changes:** Small, focused migrations preferred over large changes
- **Document Everything:** Complete audit trail of all migrations
- **Zero Downtime:** Where possible, use techniques that don't require downtime

### 1.3 Risk Mitigation

| Risk | Mitigation Strategy |
|------|-------------------|
| Data Loss | Full backup before migration, point-in-time recovery |
| Extended Downtime | Staged migrations, maintenance windows |
| Schema Inconsistency | Validation scripts, smoke tests |
| Performance Degradation | Query optimization, index rebuilding |
| Failed Migration | Rollback procedures, automated verification |

---

## 2. ODOO DATABASE MIGRATION FUNDAMENTALS

### 2.1 How Odoo Migrations Work

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    ODOO MIGRATION PROCESS FLOW                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  1. Module Update Trigger                                               │
│     └── User runs: odoo-bin -u module_name -d database_name             │
│                                                                          │
│  2. Version Comparison                                                  │
│     └── Odoo checks installed_version vs manifest version               │
│                                                                          │
│  3. Migration Discovery                                                 │
│     └── Odoo scans migrations/ folder for applicable scripts            │
│                                                                          │
│  4. Migration Execution Order                                           │
│     └── pre-migration → post-migration → end-migration                  │
│                                                                          │
│  5. Schema Changes (Odoo ORM)                                           │
│     └── New fields added, existing fields modified                      │
│                                                                          │
│  6. Data Migration (Custom Scripts)                                     │
│     └── Python migration scripts transform data                         │
│                                                                          │
│  7. Module Data Loading                                                 │
│     └── XML/CSV data files loaded                                       │
│                                                                          │
│  8. Update Version Record                                               │
│     └── ir_module_module updated with new version                       │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Migration Script Types

| Script Type | Purpose | Execution Timing |
|-------------|---------|------------------|
| **pre-migration.py** | Prepare data before schema changes | Before ORM schema update |
| **post-migration.py** | Transform data after schema changes | After ORM schema update |
| **end-migration.py** | Final cleanup and validation | After all data loading |

### 2.3 Version Numbering Convention

Odoo uses semantic versioning for modules:
- **Major.Minor.Patch** (e.g., 1.2.3)
- **Major:** Breaking changes requiring data migration
- **Minor:** New features, backward compatible
- **Patch:** Bug fixes, no schema changes

### 2.4 Migration Folder Structure

```
sd_lc_management/
├── __init__.py
├── __manifest__.py
├── models/
│   └── ...
├── migrations/
│   ├── 1.0.0/              # Version 1.0.0 initial
│   │   └── post-init.py    # Post-installation setup
│   ├── 1.1.0/              # Version 1.1.0
│   │   ├── pre-migration.py
│   │   └── post-migration.py
│   ├── 1.2.0/              # Version 1.2.0
│   │   ├── pre-migration.py
│   │   ├── post-migration.py
│   │   └── end-migration.py
│   └── 2.0.0/              # Major version upgrade
│       ├── pre-migration.py
│       └── post-migration.py
└── views/
    └── ...
```

---

## 3. MIGRATION SCENARIOS

### 3.1 Scenario 1: New Module Installation

**When:** Installing a custom module for the first time

**Pre-Installation Checklist:**
```bash
# 1. Verify module structure
ls -la addons/sd_lc_management/

# 2. Check manifest file
cat addons/sd_lc_management/__manifest__.py

# 3. Validate Python syntax
python3 -m py_compile addons/sd_lc_management/models/*.py

# 4. Test on staging database first
```

**Installation Command:**
```bash
# Install new module
./odoo-bin -d smart_distribution_staging \
    -i sd_lc_management \
    --stop-after-init \
    --log-level=debug

# Verify installation
./odoo-bin shell -d smart_distribution_staging << EOF
env['ir.module.module'].search([('name', '=', 'sd_lc_management')]).state
EOF
```

**Post-Installation Verification:**
```python
# verify_installation.py
env.cr.execute("""
    SELECT state, latest_version 
    FROM ir_module_module 
    WHERE name = 'sd_lc_management'
""")
result = env.cr.fetchone()
assert result[0] == 'installed', f"Module not installed: {result[0]}"
assert result[1] == '1.0.0', f"Wrong version: {result[1]}"
print(f"✓ Module installed successfully (version {result[1]})")
```

### 3.2 Scenario 2: Module Update (Most Common)

**When:** Deploying code changes to existing module

**Change Impact Analysis:**
```python
# analyze_changes.py - Run before migration
import os
import json

CHANGES = {
    'schema_changes': [],
    'data_changes': [],
    'view_changes': [],
    'workflow_changes': []
}

def analyze_module_changes(module_path):
    """Analyze what changes require migration."""
    
    # Check for new fields
    models_path = os.path.join(module_path, 'models')
    if os.path.exists(models_path):
        for filename in os.listdir(models_path):
            if filename.endswith('.py'):
                with open(os.path.join(models_path, filename)) as f:
                    content = f.read()
                    if 'fields.' in content:
                        CHANGES['schema_changes'].append(f"New fields in {filename}")
    
    # Check for data changes
    data_path = os.path.join(module_path, 'data')
    if os.path.exists(data_path):
        CHANGES['data_changes'].append(f"Data files updated in {data_path}")
    
    return CHANGES

# Run analysis
changes = analyze_module_changes('addons/sd_lc_management')
print(json.dumps(changes, indent=2))
```

**Update Command:**
```bash
# 1. Create pre-deployment backup
./scripts/backup-database.sh smart_distribution_production pre-update-1.1.0

# 2. Stop Odoo workers (optional, for large updates)
sudo systemctl stop odoo

# 3. Update module
./odoo-bin -d smart_distribution_production \
    -u sd_lc_management \
    --stop-after-init \
    --log-level=info

# 4. Start Odoo
sudo systemctl start odoo

# 5. Verify update
./odoo-bin shell -d smart_distribution_production << EOF
module = env['ir.module.module'].search([('name', '=', 'sd_lc_management')])
print(f"State: {module.state}")
print(f"Version: {module.latest_version}")
EOF
```

### 3.3 Scenario 3: Custom Module Schema Changes

**When:** Adding new fields or models requiring data transformation

**Example: Adding exchange_rate_date to LC Management**

```python
# addons/sd_lc_management/__manifest__.py
{
    'name': 'LC Management',
    'version': '1.1.0',  # Version bump
    'depends': ['base', 'purchase'],
    'data': [
        'views/lc_management_views.xml',
    ],
    'installable': True,
    'application': True,
}
```

```python
# addons/sd_lc_management/models/lc_management.py

class LcManagement(models.Model):
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    
    # Existing fields...
    
    # NEW FIELD in version 1.1.0
    exchange_rate_date = fields.Date(
        string='Exchange Rate Date',
        help='Date for currency exchange rate reference',
        default=fields.Date.context_today,
    )
```

```python
# addons/sd_lc_management/migrations/1.1.0/pre-migration.py
"""
Pre-migration script for LC Management module v1.1.0

This script prepares data before schema changes.
"""

import logging
from odoo import SUPERUSER_ENV

_logger = logging.getLogger(__name__)

def migrate(cr, version):
    """
    Pre-migration: Set default exchange_rate_date for existing LCs.
    """
    _logger.info(f"Starting pre-migration to version {version}")
    
    # Check if table exists (safety check)
    cr.execute("""
        SELECT EXISTS (
            SELECT FROM information.tables 
            WHERE table_name = 'lc_management'
        )
    """)
    if not cr.fetchone()[0]:
        _logger.warning("lc_management table does not exist, skipping migration")
        return
    
    # Set exchange_rate_date to creation date for existing records
    cr.execute("""
        UPDATE lc_management 
        SET exchange_rate_date = COALESCE(create_date::date, CURRENT_DATE)
        WHERE exchange_rate_date IS NULL
    """)
    
    updated_count = cr.rowcount
    _logger.info(f"Updated {updated_count} LC records with default exchange_rate_date")
    
    # Verify update
    cr.execute("""
        SELECT COUNT(*) FROM lc_management 
        WHERE exchange_rate_date IS NULL
    """)
    remaining = cr.fetchone()[0]
    
    if remaining > 0:
        _logger.error(f"Migration incomplete: {remaining} records still have NULL exchange_rate_date")
        raise Exception("Pre-migration failed: could not set all default dates")
    
    _logger.info("Pre-migration completed successfully")
```

```python
# addons/sd_lc_management/migrations/1.1.0/post-migration.py
"""
Post-migration script for LC Management module v1.1.0

This script runs after schema changes to validate and transform data.
"""

import logging

_logger = logging.getLogger(__name__)

def migrate(cr, version):
    """
    Post-migration: Validate data consistency and update computed fields.
    """
    _logger.info(f"Starting post-migration to version {version}")
    
    # Validate that all LCs have exchange_rate_date
    cr.execute("""
        SELECT id, name 
        FROM lc_management 
        WHERE exchange_rate_date IS NULL
    """)
    null_records = cr.fetchall()
    
    if null_records:
        ids = [r[0] for r in null_records]
        _logger.warning(f"Found {len(null_records)} LCs without exchange_rate_date: {ids}")
        
        # Fix them
        cr.execute("""
            UPDATE lc_management 
            SET exchange_rate_date = CURRENT_DATE
            WHERE exchange_rate_date IS NULL
        """)
    
    # Update any computed fields that depend on the new field
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    lcs = env['lc.management'].search([])
    for lc in lcs:
        # Trigger recomputation if needed
        lc._compute_exchange_rate_value()
    
    _logger.info(f"Post-migration completed: validated {len(lcs)} LC records")
```

### 3.4 Scenario 4: Multi-Module Updates

**When:** Updating multiple interdependent modules

```bash
#!/bin/bash
# scripts/update-multiple-modules.sh

DATABASE="smart_distribution_production"
MODULES="sd_lc_management,sd_landing_cost,account_credit_control,partner_credit_limit,base_tier_validation"

# Update in dependency order
./odoo-bin -d $DATABASE -u $MODULES --stop-after-init

# Alternative: Update one at a time for better control
for module in sd_lc_management sd_landing_cost account_credit_control partner_credit_limit base_tier_validation; do
    echo "Updating $module..."
    ./odoo-bin -d $DATABASE -u $module --stop-after-init || {
        echo "Failed to update $module"
        exit 1
    }
done
```

### 3.5 Scenario 5: Major Version Upgrade

**When:** Upgrading from Odoo 19 to future versions

**Note:** This is documented for future reference. Odoo 19 is the current target.

```bash
#!/bin/bash
# scripts/upgrade-odoo-version.sh

OLD_VERSION="19.0"
NEW_VERSION="20.0"
DATABASE="smart_distribution_production"

# 1. Pre-upgrade checklist
echo "=== Pre-Upgrade Checklist ==="
echo "☐ Full database backup completed"
echo "☐ All custom modules compatible with $NEW_VERSION"
echo "☐ Staging upgrade successful"
echo "☐ Rollback plan tested"
echo "☐ Maintenance window scheduled"

# 2. Create backup
pg_dump -h localhost -U odoo $DATABASE > backup_pre_upgrade_$NEW_VERSION.sql

# 3. Update Odoo source
cd odoo-server
git fetch origin
git checkout $NEW_VERSION
git pull origin $NEW_VERSION

# 4. Update Python dependencies
pip install -r requirements.txt --upgrade

# 5. Run upgrade
./odoo-bin -d $DATABASE -u all --stop-after-init

# 6. Verify
./odoo-bin shell -d $DATABASE -c "print(env['ir.module.module'].search([('state', '=', 'to upgrade')]))"
```

---

## 4. MIGRATION SCRIPT DEVELOPMENT

### 4.1 Migration Script Structure

```python
# Template for migration scripts
"""
Migration: [Module Name] [Version]
Purpose: [Brief description of changes]
Author: [Name]
Date: [Date]
"""

import logging
from odoo import api, SUPERUSER_ID

_logger = logging.getLogger(__name__)

VERSION = "1.1.0"
MODULE_NAME = "sd_lc_management"

def migrate(cr, version):
    """
    Main migration function called by Odoo.
    
    Args:
        cr: Database cursor
        version: Target version string
    """
    _logger.info(f"Starting migration of {MODULE_NAME} to version {version}")
    
    try:
        # Migration logic here
        _perform_migration(cr)
        
        _logger.info(f"Migration to {version} completed successfully")
        
    except Exception as e:
        _logger.error(f"Migration failed: {str(e)}")
        raise

def _perform_migration(cr):
    """Core migration logic."""
    # 1. Check prerequisites
    _check_prerequisites(cr)
    
    # 2. Perform data transformations
    _transform_data(cr)
    
    # 3. Validate results
    _validate_migration(cr)

def _check_prerequisites(cr):
    """Verify migration prerequisites."""
    # Check table exists
    # Check required fields exist
    # Check data constraints
    pass

def _transform_data(cr):
    """Perform data transformations."""
    # Update records
    # Migrate data formats
    # Create new records
    pass

def _validate_migration(cr):
    """Validate migration results."""
    # Verify row counts
    # Check data integrity
    # Validate constraints
    pass
```

### 4.2 Database Operations in Migrations

```python
# Using raw SQL (for pre/post-migration)
def _update_with_sql(cr):
    """Update using raw SQL for performance."""
    cr.execute("""
        UPDATE lc_management 
        SET new_field = old_field * 1.1
        WHERE state = 'opened'
    """)
    _logger.info(f"Updated {cr.rowcount} records")

# Using ORM (for end-migration)
def _update_with_orm(env):
    """Update using ORM for complex logic."""
    lcs = env['lc.management'].search([('state', '=', 'opened')])
    
    for lc in lcs:
        lc.new_field = lc.old_field * 1.1
        
    env.cr.commit()
    _logger.info(f"Updated {len(lcs)} records via ORM")

# Hybrid approach
def migrate(cr, version):
    """Use SQL for bulk, ORM for complex."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    # Bulk update with SQL
    _update_with_sql(cr)
    
    # Complex logic with ORM
    special_cases = env['lc.management'].search([
        ('state', '=', 'opened'),
        ('amount', '>', 100000)
    ])
    
    for lc in special_cases:
        lc._compute_complex_field()
```

### 4.3 Error Handling

```python
import logging
from psycopg2 import Error as PGError

_logger = logging.getLogger(__name__)

def migrate(cr, version):
    """Migration with comprehensive error handling."""
    
    try:
        # Start transaction
        cr.execute("BEGIN")
        
        # Perform migration
        _perform_migration(cr)
        
        # Commit on success
        cr.execute("COMMIT")
        _logger.info("Migration committed successfully")
        
    except PGError as e:
        cr.execute("ROLLBACK")
        _logger.error(f"Database error during migration: {e}")
        raise
        
    except Exception as e:
        cr.execute("ROLLBACK")
        _logger.error(f"Unexpected error during migration: {e}")
        raise
```

### 4.4 Idempotent Migrations

```python
def migrate(cr, version):
    """Idempotent migration that can be run multiple times safely."""
    
    # Check if migration already applied
    cr.execute("""
        SELECT 1 FROM ir_config_parameter 
        WHERE key = 'sd_lc_management.migration_1.1.0_applied'
    """)
    
    if cr.fetchone():
        _logger.info("Migration 1.1.0 already applied, skipping")
        return
    
    # Perform migration
    _perform_migration(cr)
    
    # Mark as applied
    cr.execute("""
        INSERT INTO ir_config_parameter (key, value)
        VALUES ('sd_lc_management.migration_1.1.0_applied', 'true')
        ON CONFLICT (key) DO UPDATE SET value = 'true'
    """)
```

### 4.5 Migration Logging

```python
import logging
import time

_logger = logging.getLogger(__name__)

def migrate(cr, version):
    """Migration with detailed logging."""
    start_time = time.time()
    
    _logger.info("=" * 60)
    _logger.info(f"Migration Started: {MODULE_NAME} → {version}")
    _logger.info("=" * 60)
    
    # Log initial state
    cr.execute("SELECT COUNT(*) FROM lc_management")
    initial_count = cr.fetchone()[0]
    _logger.info(f"Initial LC count: {initial_count}")
    
    # Perform migration
    _perform_migration(cr)
    
    # Log final state
    cr.execute("SELECT COUNT(*) FROM lc_management")
    final_count = cr.fetchone()[0]
    _logger.info(f"Final LC count: {final_count}")
    
    duration = time.time() - start_time
    _logger.info(f"Migration completed in {duration:.2f} seconds")
    _logger.info("=" * 60)
```

---

## 5. PRE-MIGRATION CHECKLIST

### 5.1 Technical Checklist

```markdown
## Pre-Migration Technical Checklist

### Database
- [ ] Full database backup completed and verified
- [ ] Backup restoration tested on separate environment
- [ ] Database size documented
- [ ] Connection pool settings noted
- [ ] Replication lag acceptable (if applicable)

### Application
- [ ] All unit tests passing
- [ ] Integration tests passing
- [ ] UAT completed and signed off
- [ ] Custom module changes reviewed
- [ ] Migration scripts tested on staging

### Infrastructure
- [ ] Maintenance window scheduled
- [ ] Stakeholders notified
- [ ] Rollback plan documented
- [ ] Monitoring alerts configured
- [ ] Support team on standby

### Data
- [ ] Data quality issues identified and fixed
- [ ] Orphaned records cleaned
- [ ] Duplicate records resolved
- [ ] Referential integrity verified
```

### 5.2 Pre-Migration SQL Scripts

```sql
-- scripts/pre-migration-checks.sql
-- Run before migration to verify database health

-- 1. Check for orphaned records
SELECT 'Orphaned LC Documents' as check_name, COUNT(*) as count
FROM lc_document d
LEFT JOIN lc_management l ON d.lc_id = l.id
WHERE l.id IS NULL

UNION ALL

-- 2. Check for duplicate LC numbers
SELECT 'Duplicate LC Numbers' as check_name, COUNT(*) as count
FROM (
    SELECT name, COUNT(*) as cnt
    FROM lc_management
    GROUP BY name
    HAVING COUNT(*) > 1
) duplicates

UNION ALL

-- 3. Check for NULL required fields
SELECT 'LCs with NULL Bank' as check_name, COUNT(*) as count
FROM lc_management
WHERE issuing_bank_id IS NULL

UNION ALL

-- 4. Check database size
SELECT 'Database Size (MB)' as check_name, 
       pg_database_size(current_database()) / 1024 / 1024 as count;
```

### 5.3 Backup Verification Script

```bash
#!/bin/bash
# scripts/verify-backup.sh

BACKUP_FILE=$1

echo "Verifying backup: $BACKUP_FILE"

# Check file exists and is readable
if [ ! -f "$BACKUP_FILE" ]; then
    echo "ERROR: Backup file not found"
    exit 1
fi

# Check file size
FILE_SIZE=$(stat -f%z "$BACKUP_FILE" 2>/dev/null || stat -c%s "$BACKUP_FILE")
if [ $FILE_SIZE -lt 1000 ]; then
    echo "ERROR: Backup file too small ($FILE_SIZE bytes)"
    exit 1
fi

# Try to read SQL header
if ! head -1 "$BACKUP_FILE" | grep -q "PostgreSQL"; then
    echo "WARNING: File doesn't appear to be a PostgreSQL dump"
fi

echo "✓ Backup verification passed"
echo "  File: $BACKUP_FILE"
echo "  Size: $(du -h "$BACKUP_FILE" | cut -f1)"
echo "  Created: $(stat -c %y "$BACKUP_FILE" 2>/dev/null || stat -f %Sm "$BACKUP_FILE")"
```

---

## 6. MIGRATION EXECUTION PROCEDURES

### 6.1 Step-by-Step Execution

```bash
#!/bin/bash
# scripts/execute-migration.sh

set -e  # Exit on error

DATABASE=$1
MODULE=$2
VERSION=$3

if [ -z "$DATABASE" ] || [ -z "$MODULE" ]; then
    echo "Usage: $0 <database> <module> [version]"
    exit 1
fi

echo "========================================"
echo "Migration Execution"
echo "Database: $DATABASE"
echo "Module: $MODULE"
echo "Version: $VERSION"
echo "========================================"

# 1. Pre-migration backup
echo "→ Creating backup..."
BACKUP_FILE="backup_${DATABASE}_$(date +%Y%m%d_%H%M%S).sql"
pg_dump -h localhost -U odoo $DATABASE > /backups/$BACKUP_FILE
echo "✓ Backup created: $BACKUP_FILE"

# 2. Stop Odoo (optional for large migrations)
# sudo systemctl stop odoo

# 3. Execute migration
echo "→ Running migration..."
./odoo-bin -d $DATABASE -u $MODULE --stop-after-init --log-level=info 2>&1 | tee /var/log/odoo/migration_${MODULE}_$(date +%Y%m%d).log

# 4. Check exit code
if [ ${PIPESTATUS[0]} -ne 0 ]; then
    echo "✗ Migration failed!"
    echo "Check logs at /var/log/odoo/migration_${MODULE}_$(date +%Y%m%d).log"
    exit 1
fi

# 5. Start Odoo (if stopped)
# sudo systemctl start odoo

# 6. Post-migration verification
echo "→ Running verification..."
./odoo-bin shell -d $DATABASE << EOF
module = env['ir.module.module'].search([('name', '=', '$MODULE')])
print(f"Module State: {module.state}")
print(f"Version: {module.latest_version}")

# Additional checks specific to module
if '$MODULE' == 'sd_lc_management':
    lc_count = env['lc.management'].search_count([])
    print(f"LC Count: {lc_count}")
EOF

echo "✓ Migration completed successfully"
```

### 6.2 Monitoring Migration Progress

```bash
# Terminal 1: Run migration
./scripts/execute-migration.sh smart_distribution_production sd_lc_management

# Terminal 2: Monitor PostgreSQL activity
watch -n 1 'psql -U odoo -c "SELECT pid, state, query_start, query FROM pg_stat_activity WHERE state != \'idle\' AND query LIKE \'%lc_management%\';"'

# Terminal 3: Monitor logs
tail -f /var/log/odoo/odoo-server.log | grep -E "(migration|ERROR|WARNING)"

# Terminal 4: Monitor system resources
htop
```

### 6.3 Large Database Migration Strategy

For databases > 100GB:

```python
# migrations/1.1.0/post-migration.py
import logging

_logger = logging.getLogger(__name__)

def migrate(cr, version):
    """Chunked migration for large tables."""
    
    BATCH_SIZE = 1000
    offset = 0
    total_updated = 0
    
    while True:
        # Process in batches
        cr.execute("""
            SELECT id FROM lc_management
            WHERE new_field IS NULL
            ORDER BY id
            LIMIT %s OFFSET %s
        """, (BATCH_SIZE, offset))
        
        ids = [row[0] for row in cr.fetchall()]
        
        if not ids:
            break
        
        # Update batch
        cr.execute("""
            UPDATE lc_management
            SET new_field = calculate_value(some_field)
            WHERE id IN %s
        """, (tuple(ids),))
        
        updated = cr.rowcount
        total_updated += updated
        
        _logger.info(f"Batch {offset//BATCH_SIZE + 1}: Updated {updated} records")
        
        # Commit periodically to avoid long transactions
        if total_updated % 10000 == 0:
            cr.commit()
            _logger.info(f"Committed {total_updated} updates")
        
        offset += BATCH_SIZE
    
    cr.commit()
    _logger.info(f"Total records updated: {total_updated}")
```

---

## 7. POST-MIGRATION VERIFICATION

### 7.1 Data Validation Queries

```sql
-- scripts/post-migration-validation.sql

-- 1. Verify all LCs have exchange_rate_date
SELECT 
    'LCs with exchange_rate_date' as check_name,
    COUNT(*) as count,
    'Should equal total LC count' as validation
FROM lc_management
WHERE exchange_rate_date IS NOT NULL;

-- 2. Verify row counts match
SELECT 
    'LC Count' as entity,
    COUNT(*) as count,
    150 as expected_min  -- Adjust based on environment
FROM lc_management;

-- 3. Check for migration errors in log
SELECT 
    'Migration Errors' as check_name,
    COUNT(*) as count
FROM ir_logging
WHERE name LIKE '%migration%'
    AND level = 'ERROR'
    AND create_date > NOW() - INTERVAL '1 hour';

-- 4. Verify module version
SELECT 
    name,
    latest_version,
    state
FROM ir_module_module
WHERE name = 'sd_lc_management';

-- 5. Check for duplicate records after migration
SELECT 
    'Duplicate Check' as check_name,
    COUNT(*) as duplicate_count
FROM (
    SELECT name, COUNT(*) as cnt
    FROM lc_management
    GROUP BY name
    HAVING COUNT(*) > 1
) dups;
```

### 7.2 Automated Verification Script

```python
#!/usr/bin/env python3
# scripts/verify-migration.py

import psycopg2
import sys
import argparse

# Validation rules
VALIDATIONS = {
    'sd_lc_management': [
        {
            'name': 'LC Count',
            'query': 'SELECT COUNT(*) FROM lc_management',
            'min': 100,
            'max': 10000,
        },
        {
            'name': 'LCs with Bank',
            'query': '''SELECT COUNT(*) FROM lc_management 
                       WHERE issuing_bank_id IS NOT NULL''',
            'min': 100,
            'max': None,
        },
        {
            'name': 'Orphaned Documents',
            'query': '''SELECT COUNT(*) FROM lc_document d
                       LEFT JOIN lc_management l ON d.lc_id = l.id
                       WHERE l.id IS NULL''',
            'min': 0,
            'max': 0,
        },
    ],
    'sd_landing_cost': [
        {
            'name': 'Landing Cost Count',
            'query': 'SELECT COUNT(*) FROM landing_cost',
            'min': 50,
            'max': 5000,
        },
    ],
}

def verify_migration(db_name, module):
    """Run migration verification checks."""
    
    conn = psycopg2.connect(
        host='localhost',
        database=db_name,
        user='odoo'
    )
    
    all_passed = True
    
    print(f"\n{'='*60}")
    print(f"Migration Verification: {module}")
    print(f"{'='*60}\n")
    
    for check in VALIDATIONS.get(module, []):
        cursor = conn.cursor()
        cursor.execute(check['query'])
        result = cursor.fetchone()[0]
        
        passed = True
        
        if check.get('min') is not None and result < check['min']:
            passed = False
        if check.get('max') is not None and result > check['max']:
            passed = False
        
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status} | {check['name']}: {result}")
        
        if not passed:
            print(f"       Expected: min={check.get('min')}, max={check.get('max')}")
            all_passed = False
    
    conn.close()
    
    print(f"\n{'='*60}")
    if all_passed:
        print("✓ All validations passed")
        return 0
    else:
        print("✗ Some validations failed")
        return 1

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Verify migration')
    parser.add_argument('database', help='Database name')
    parser.add_argument('module', help='Module name')
    args = parser.parse_args()
    
    sys.exit(verify_migration(args.database, args.module))
```

### 7.3 Business Process Testing

```python
# Test critical business processes after migration

# 1. Create test LC
env = api.Environment(cr, SUPERUSER_ID, {})

test_lc = env['lc.management'].create({
    'name': 'TEST-MIGRATION-001',
    'partner_id': env.ref('base.res_partner_1').id,
    'lc_value': 50000.0,
    'currency_id': env.ref('base.USD').id,
    'expiry_date': '2026-12-31',
})
print(f"✓ Test LC created: {test_lc.name}")

# 2. Test workflow transition
test_lc.action_submit_to_bank()
assert test_lc.state == 'submitted', "State transition failed"
print(f"✓ State transition works: draft → submitted")

# 3. Test landing cost calculation
landing_cost = env['landing.cost'].create({
    'name': 'TEST-LC-001',
    'fob_value': 10000.0,
    'cd_rate': 25.0,
})
landing_cost.action_calculate()
assert landing_cost.cd_amount > 0, "Landing cost calculation failed"
print(f"✓ Landing cost calculation works")

# 4. Clean up
test_lc.unlink()
landing_cost.unlink()
print("✓ Cleanup completed")
```

---

## 8. ROLLBACK PROCEDURES

### 8.1 When to Rollback

| Scenario | Action | Timeframe |
|----------|--------|-----------|
| Migration fails with unrecoverable error | Immediate rollback | < 5 minutes |
| Data corruption detected | Immediate rollback | < 10 minutes |
| Critical business functionality broken | Rollback after assessment | < 30 minutes |
| Performance severely degraded | Rollback after assessment | < 1 hour |
| Minor issues found | Fix forward (no rollback) | N/A |

### 8.2 Database Rollback

```bash
#!/bin/bash
# scripts/rollback-migration.sh

set -e

DATABASE=$1
BACKUP_FILE=$2

if [ -z "$DATABASE" ] || [ -z "$BACKUP_FILE" ]; then
    echo "Usage: $0 <database> <backup_file>"
    exit 1
fi

echo "⚠ ROLLBACK INITIATED ⚠"
echo "Database: $DATABASE"
echo "Backup: $BACKUP_FILE"

# Confirm rollback
read -p "Are you sure you want to rollback? (type 'ROLLBACK' to confirm): " confirm
if [ "$confirm" != "ROLLBACK" ]; then
    echo "Rollback cancelled"
    exit 0
fi

# 1. Stop Odoo
echo "→ Stopping Odoo..."
sudo systemctl stop odoo

# 2. Drop current database
echo "→ Dropping current database..."
sudo -u postgres psql -c "DROP DATABASE IF EXISTS ${DATABASE};"

# 3. Create new database
echo "→ Creating new database..."
sudo -u postgres psql -c "CREATE DATABASE ${DATABASE} OWNER odoo;"

# 4. Restore from backup
echo "→ Restoring from backup..."
pg_restore -h localhost -U odoo -d $DATABASE $BACKUP_FILE || \
    psql -h localhost -U odoo -d $DATABASE < $BACKUP_FILE

# 5. Verify restore
echo "→ Verifying restore..."
TABLE_COUNT=$(psql -U odoo -d $DATABASE -t -c "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='public';")
echo "  Tables restored: $TABLE_COUNT"

# 6. Start Odoo
echo "→ Starting Odoo..."
sudo systemctl start odoo

# 7. Verify Odoo
echo "→ Verifying Odoo..."
sleep 5
curl -s http://localhost:8069/web/login | grep -q "Odoo" && echo "✓ Odoo is responding" || echo "✗ Odoo not responding"

echo "✓ Rollback completed"
```

### 8.3 Code Rollback

```bash
#!/bin/bash
# scripts/rollback-code.sh

MODULE=$1
PREV_VERSION=$2

# Rollback to previous version
cd addons/$MODULE
git checkout $PREV_VERSION -- .

# Update version in manifest
sed -i "s/'version': '.*'/'version': '$PREV_VERSION'/" __manifest__.py

# Commit rollback
git add .
git commit -m "ROLLBACK: Revert $MODULE to version $PREV_VERSION"

# Deploy rollback
./odoo-bin -d smart_distribution_production -u $MODULE --stop-after-init
```

### 8.4 Post-Rollback Investigation

```markdown
## Post-Rollback Investigation Template

### Rollback Details
- **Date/Time:** 
- **Database:** 
- **Module:** 
- **Version Rolled Back From:** 
- **Version Rolled Back To:** 

### Reason for Rollback
- [ ] Migration failed
- [ ] Data corruption
- [ ] Functionality broken
- [ ] Performance issue
- [ ] Other: 

### Error Details
```
[Insert error logs]
```

### Root Cause Analysis
1. What went wrong?
2. Why wasn't it caught in testing?
3. What could have prevented this?

### Corrective Actions
- [ ] Fix identified
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] Process improved

### Approval for Re-attempt
- [ ] QA Lead
- [ ] Technical Lead
- [ ] Project Manager
```

---

## 9. MIGRATION BEST PRACTICES

### 9.1 Development Guidelines

1. **Always Write Reversible Migrations**
   - Ensure rollback is possible
   - Document rollback steps
   - Test rollback procedure

2. **Keep Migrations Small and Focused**
   - One logical change per migration
   - Easier to debug and rollback
   - Faster execution

3. **Test Migrations Thoroughly**
   - Test on copy of production data
   - Test with realistic data volumes
   - Test rollback procedure

4. **Never Modify Existing Migrations**
   - Create new migration instead
   - Maintain migration history
   - Avoid inconsistent states

5. **Document All Migrations**
   - Purpose and scope
   - Expected duration
   - Prerequisites
   - Rollback steps

### 9.2 Production Deployment Guidelines

1. **Schedule During Maintenance Windows**
   - Low business impact period
   - Stakeholder notification
   - Support team availability

2. **Always Have a Backup**
   - Full database backup
   - Verified and restorable
   - Backup retention

3. **Monitor During Migration**
   - Database activity
   - System resources
   - Application logs

4. **Validate After Migration**
   - Data integrity checks
   - Business process tests
   - Performance benchmarks

### 9.3 Checklist Templates

```markdown
## Migration Checklist

### Before Migration
- [ ] Migration script reviewed
- [ ] Staging migration successful
- [ ] Backup completed and verified
- [ ] Rollback plan documented
- [ ] Maintenance window scheduled
- [ ] Stakeholders notified
- [ ] Support team on standby

### During Migration
- [ ] Pre-migration checks passed
- [ ] Migration started
- [ ] Progress monitored
- [ ] No critical errors

### After Migration
- [ ] Post-migration checks passed
- [ ] Business processes tested
- [ ] Performance acceptable
- [ ] Stakeholders notified of completion
- [ ] Documentation updated
```

---

## 10. MIGRATION TROUBLESHOOTING

### 10.1 Common Errors and Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| `column does not exist` | Migration script references non-existent column | Check migration order; ensure pre-migration creates column |
| `unique constraint violated` | Duplicate data in unique field | Clean data before migration or handle duplicates in script |
| `foreign key constraint fails` | Referenced record doesn't exist | Add orphaned record cleanup or set null |
| `division by zero` | Calculation with zero denominator | Add zero checks in migration logic |
| `out of memory` | Processing too many records at once | Implement batch processing |
| `lock timeout` | Long-running transaction | Commit periodically; reduce batch size |

### 10.2 Deadlock Resolution

```python
def migrate(cr, version):
    """Migration with deadlock handling."""
    import psycopg2
    from psycopg2 import OperationalError
    import time
    
    max_retries = 3
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            _perform_migration(cr)
            break  # Success
            
        except OperationalError as e:
            if 'deadlock detected' in str(e):
                retry_count += 1
                wait_time = 2 ** retry_count  # Exponential backoff
                _logger.warning(f"Deadlock detected, retrying in {wait_time}s...")
                time.sleep(wait_time)
                cr.rollback()
            else:
                raise
    else:
        raise Exception("Migration failed after max retries due to deadlocks")
```

### 10.3 Timeout Handling

```python
def migrate(cr, version):
    """Migration with statement timeout handling."""
    
    # Set statement timeout for this migration
    cr.execute("SET statement_timeout = '5min'")
    
    try:
        _perform_migration(cr)
    except psycopg2.extensions.QueryCanceledError:
        _logger.error("Migration query timed out")
        cr.rollback()
        raise
    finally:
        # Reset timeout
        cr.execute("SET statement_timeout = 0")
```

---

## 11. APPENDICES

### Appendix A: Migration Script Templates

[See Section 4.1 for complete templates]

### Appendix B: Quick Reference Commands

| Task | Command |
|------|---------|
| Update module | `./odoo-bin -d db_name -u module_name --stop-after-init` |
| Install module | `./odoo-bin -d db_name -i module_name --stop-after-init` |
| Check module version | `SELECT latest_version FROM ir_module_module WHERE name='module_name';` |
| List pending migrations | `SELECT * FROM ir_module_module WHERE state='to upgrade';` |
| View migration logs | `tail -f /var/log/odoo/odoo-server.log \| grep migration` |

### Appendix C: Review and Approval

| Version | Date | Author | Changes | Approved By |
|---------|------|--------|---------|-------------|
| 1.0 | 2026-02-03 | Database Architect | Initial release | |

---

**End of Document - DEPLOY-003 Database Migration and Upgrade Guide**
