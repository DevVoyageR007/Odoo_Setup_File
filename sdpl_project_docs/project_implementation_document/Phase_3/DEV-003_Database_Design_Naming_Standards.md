# DATABASE DESIGN AND NAMING STANDARDS
## Smart Distribution ERP Implementation
### DEV-003 | Phase 3: Development Standards & Database

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEV-003 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Enterprise Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Database Design Principles](#2-database-design-principles)
3. [Naming Conventions](#3-naming-conventions)
4. [Data Type Standards](#4-data-type-standards)
5. [Indexing Strategy](#5-indexing-strategy)
6. [Relationship Standards](#6-relationship-standards)
7. [Performance Considerations](#7-performance-considerations)
8. [Security Standards](#8-security-standards)
9. [Appendices](#9-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document establishes the database design principles and naming conventions for the Smart Distribution ERP Implementation project. All database schemas, tables, columns, indexes, and constraints MUST adhere to these standards to ensure data integrity, performance, and maintainability.

### 1.2 Scope

These standards apply to:
- PostgreSQL 15+ database design
- Odoo ORM model definitions
- Custom module database schemas
- Database migrations and upgrades
- Reporting views and materialized views

### 1.3 Design Goals

| Goal | Target | Measurement |
|------|--------|-------------|
| Data Integrity | 100% ACID compliance | Transaction logs |
| Query Performance | <100ms for standard queries | Query logs |
| Scalability | Support 10M+ records | Load testing |
| Maintainability | Clear naming, documentation | Code review |

---

## 2. DATABASE DESIGN PRINCIPLES

### 2.1 Normalization Standards

**MANDATORY:** All tables must be at least in **Third Normal Form (3NF)**.

```
First Normal Form (1NF):
- Atomic values (no repeating groups)
- Each column contains single values

Second Normal Form (2NF):
- Must be in 1NF
- No partial dependencies (non-key columns depend on entire primary key)

Third Normal Form (3NF):
- Must be in 2NF
- No transitive dependencies (non-key columns depend only on primary key)
```

**Example - Proper Normalization:**

```sql
-- CORRECT - Separate lookup table for HS Codes
-- hs_code_master table (lookup)
CREATE TABLE hs_code_master (
    id SERIAL PRIMARY KEY,
    code VARCHAR(12) NOT NULL UNIQUE,
    description TEXT NOT NULL,
    cd_rate NUMERIC(5,2) DEFAULT 0,
    rd_rate NUMERIC(5,2) DEFAULT 0,
    sd_rate NUMERIC(5,2) DEFAULT 0,
    vat_rate NUMERIC(5,2) DEFAULT 15.00
);

-- product_template table (references lookup)
CREATE TABLE product_template (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    hs_code_id INTEGER REFERENCES hs_code_master(id),
    -- ... other fields
);

-- INCORRECT - Storing all HS code data in product table
CREATE TABLE product_template_bad (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    hs_code VARCHAR(12),
    hs_description TEXT,  -- Violates 3NF - depends on hs_code, not product
    hs_cd_rate NUMERIC(5,2),  -- Violates 3NF
    -- ... duplicated across many products with same HS code
);
```

### 2.2 Denormalization When Appropriate

**PERMITTED:** Strategic denormalization for performance-critical reporting tables.

```sql
-- Materialized view for dashboard (denormalized for performance)
CREATE MATERIALIZED VIEW mv_lc_dashboard_stats AS
SELECT 
    company_id,
    state,
    COUNT(*) as count,
    SUM(lc_value_bdt) as total_value,
    DATE_TRUNC('month', opening_date) as month
FROM lc_management
WHERE opening_date >= CURRENT_DATE - INTERVAL '12 months'
GROUP BY company_id, state, DATE_TRUNC('month', opening_date);

-- Create index on materialized view
CREATE INDEX idx_mv_lc_stats_company ON mv_lc_dashboard_stats(company_id);

-- Refresh strategy
-- Manual refresh: REFRESH MATERIALIZED VIEW mv_lc_dashboard_stats;
-- Scheduled refresh: Via Odoo cron job every hour
```

### 2.3 Referential Integrity

**MANDATORY:** All foreign keys MUST have explicit constraints.

```sql
-- CORRECT - With referential integrity
CREATE TABLE lc_cost_line (
    id SERIAL PRIMARY KEY,
    lc_id INTEGER NOT NULL REFERENCES lc_management(id) ON DELETE CASCADE,
    cost_type VARCHAR(50) NOT NULL,
    amount NUMERIC(16,4) NOT NULL,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Cascade rules:
-- ON DELETE CASCADE: Delete child records when parent is deleted
-- ON DELETE SET NULL: Set foreign key to NULL when parent is deleted
-- ON DELETE RESTRICT: Prevent parent deletion if children exist
-- ON UPDATE CASCADE: Update foreign key when parent key changes
```

---

## 3. NAMING CONVENTIONS

### 3.1 Table Naming

**FORMAT:** `snake_case`, descriptive, singular for entities

```sql
-- CORRECT
lc_management
landing_cost
lc_amendment
lc_document
hs_code_master
credit_approval

-- INCORRECT
LC_Management  -- Uppercase not allowed
lcManagement   -- camelCase not allowed
lc_managements -- Plural not preferred
```

**PREFIXES for Custom Modules:**

| Module | Prefix | Example |
|--------|--------|---------|
| LC Management | `lc_` | `lc_management`, `lc_amendment` |
| Landing Cost | `landing_` or `lc_` | `landing_cost`, `lc_cost_line` |
| Credit Control | `credit_` | `credit_approval`, `credit_limit` |
| Bangladesh VAT | `bd_vat_` or `mushak_` | `mushak_six_three` |

### 3.2 Column Naming

**FORMAT:** `snake_case`, descriptive, avoid abbreviations

```sql
-- CORRECT
lc_number
exchange_rate_opening
expiry_date
issuing_bank_id
total_landed_cost

-- INCORRECT
lc_num         -- Abbreviated
ex_rate_open   -- Abbreviated
exp_date       -- Abbreviated
iss_bank       -- Abbreviated
```

**SUFFIXES by Data Type:**

| Suffix | Use For | Example |
|--------|---------|---------|
| `_id` | Foreign keys | `partner_id`, `bank_id` |
| `_ids` | One2many/Many2many | `order_line_ids` |
| `_date` | Date fields | `opening_date`, `expiry_date` |
| `_at` | Timestamp fields | `submitted_at`, `approved_at` |
| `_by` | User references | `approved_by`, `created_by` |
| `_count` | Integer counts | `line_count`, `document_count` |
| `_amount` | Monetary values | `lc_amount`, `duty_amount` |
| `_rate` | Percentage rates | `exchange_rate`, `vat_rate` |
| `_flag` | Boolean indicators | `is_active_flag`, `is_posted_flag` |
| `_code` | Short codes | `hs_code`, `currency_code` |
| `_type` | Type selections | `lc_type`, `payment_type` |
| `_state` | State/status | `state`, `approval_state` |

### 3.3 Index Naming

**FORMAT:** `idx_<table>_<columns>`

```sql
-- CORRECT
CREATE INDEX idx_lc_management_state ON lc_management(state);
CREATE INDEX idx_lc_management_partner_state ON lc_management(partner_id, state);
CREATE INDEX idx_lc_management_expiry ON lc_management(expiry_date) 
    WHERE state IN ('opened', 'submitted');

-- INCORRECT
CREATE INDEX state_idx ON lc_management(state);  -- Missing table prefix
CREATE INDEX idx1 ON lc_management(state);       -- Not descriptive
```

### 3.4 Constraint Naming

**FORMAT:** `<type>_<table>_<columns>`

```sql
-- Primary Key (auto-created by Odoo)
CONSTRAINT lc_management_pkey PRIMARY KEY (id)

-- Unique Constraints
CONSTRAINT unique_lc_number_company UNIQUE (lc_number, company_id)
CONSTRAINT unique_hs_code UNIQUE (code)

-- Foreign Key Constraints
CONSTRAINT fk_lc_management_partner FOREIGN KEY (partner_id) 
    REFERENCES res_partner(id) ON DELETE RESTRICT

-- Check Constraints
CONSTRAINT check_lc_value_positive CHECK (lc_value > 0)
CONSTRAINT check_expiry_after_opening CHECK (expiry_date > opening_date)
```

---

## 4. DATA TYPE STANDARDS

### 4.1 Standard Data Types

| Purpose | PostgreSQL Type | Odoo Field | Notes |
|---------|----------------|------------|-------|
| Primary Key | SERIAL | fields.Integer | Auto-increment |
| Short Text | VARCHAR(n) | fields.Char | Max 255 chars |
| Long Text | TEXT | fields.Text | Unlimited length |
| HTML Content | TEXT | fields.Html | Sanitized HTML |
| Integer | INTEGER | fields.Integer | Whole numbers |
| Big Integer | BIGINT | fields.Integer | Large counts |
| Decimal | NUMERIC(p,s) | fields.Float/Monetary | Financial precision |
| Boolean | BOOLEAN | fields.Boolean | True/False |
| Date | DATE | fields.Date | Calendar date |
| Timestamp | TIMESTAMP | fields.Datetime | Date + time |
| JSON | JSONB | fields.Json | Structured data |
| Binary | BYTEA | fields.Binary | Files, images |
| Enum | VARCHAR + CHECK | fields.Selection | Fixed options |

### 4.2 Monetary Values

**MANDATORY:** Use `NUMERIC(16,4)` for all monetary values.

```sql
-- CORRECT - High precision for financial calculations
lc_value NUMERIC(16,4) NOT NULL,
bank_charges NUMERIC(16,4) DEFAULT 0,
customs_duty NUMERIC(16,4) DEFAULT 0,
vat_amount NUMERIC(16,4) DEFAULT 0,

-- In Odoo:
lc_value = fields.Monetary(string='LC Value', currency_field='currency_id')
```

**Rationale:**
- 16 digits total allows values up to 999,999,999,999.9999
- 4 decimal places handles precise currency conversions
- Prevents floating-point rounding errors

### 4.3 Percentage/Rates

**USE** `NUMERIC(5,2)` for percentage rates.

```sql
-- CORRECT
exchange_rate NUMERIC(12,6),  -- Exchange rates need high precision
cd_rate NUMERIC(5,2),         -- Customs duty % (e.g., 25.00)
vat_rate NUMERIC(5,2),        -- VAT % (e.g., 15.00)
margin_percent NUMERIC(5,2),  -- Percentage (e.g., 20.00 = 20%)
```

### 4.4 Date and Time

```sql
-- CORRECT
opening_date DATE,                    -- Date only
expiry_date DATE NOT NULL,            -- Required date
submitted_at TIMESTAMP WITHOUT TIME ZONE,  -- UTC timestamp
create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),

-- Odoo fields:
opening_date = fields.Date(string='Opening Date')
submitted_at = fields.Datetime(string='Submitted At')
```

**IMPORTANT:** Always use `TIMESTAMP WITHOUT TIME ZONE` (Odoo stores all datetimes as UTC).

### 4.5 String Fields

```sql
-- CORRECT - Appropriate lengths
lc_number VARCHAR(64) NOT NULL,       -- LC number format: LC-2026-001
name VARCHAR(255) NOT NULL,           -- Product/partner names
description TEXT,                      -- Long descriptions, unlimited
port_of_loading VARCHAR(100),         -- Location names
incoterm VARCHAR(10),                 -- Short codes: FOB, CIF, etc.

-- Odoo fields:
lc_number = fields.Char(string='LC Number', size=64)
name = fields.Char(string='Name', size=255)
description = fields.Text(string='Description')
```

### 4.6 Boolean Fields

```sql
-- CORRECT - Descriptive boolean names
is_active BOOLEAN DEFAULT TRUE,
is_posted BOOLEAN DEFAULT FALSE,
has_amendments BOOLEAN DEFAULT FALSE,
requires_inspection BOOLEAN DEFAULT FALSE,

-- INCORRECT - Ambiguous names
active BOOLEAN        -- Could mean 'currently active' or 'is active type'
posted BOOLEAN        -- Unclear what 'posted' means
inspection BOOLEAN    -- Is it required? done? pending?

-- Odoo fields:
is_active = fields.Boolean(string='Is Active', default=True)
```

---

## 5. INDEXING STRATEGY

### 5.1 When to Create Indexes

**CREATE indexes for:**
- Primary keys (automatic)
- Foreign keys (highly recommended)
- Columns frequently used in WHERE clauses
- Columns used in JOIN conditions
- Columns used in ORDER BY clauses
- Columns with high cardinality (many unique values)

**DO NOT CREATE indexes for:**
- Tables with < 1000 rows
- Columns with very low cardinality (boolean, status with few values)
- Columns that are frequently updated (indexes slow down writes)

### 5.2 Index Types

```sql
-- B-tree (default) - Good for equality and range queries
CREATE INDEX idx_lc_management_state ON lc_management(state);
CREATE INDEX idx_lc_management_opening_date ON lc_management(opening_date);

-- Partial index - For specific query patterns
CREATE INDEX idx_lc_management_expiring 
    ON lc_management(expiry_date) 
    WHERE state IN ('opened', 'submitted');

-- Composite index - For multi-column queries
CREATE INDEX idx_lc_management_partner_state 
    ON lc_management(partner_id, state);

-- Unique index - For unique constraints
CREATE UNIQUE INDEX idx_unique_lc_number_company 
    ON lc_management(lc_number, company_id) 
    WHERE lc_number IS NOT NULL;

-- GIN index - For JSONB and array columns
CREATE INDEX idx_lc_management_tags ON lc_management USING GIN (tags);
```

### 5.3 Index Examples by Module

```sql
-- LC Management Indexes
CREATE INDEX idx_lc_management_state ON lc_management(state);
CREATE INDEX idx_lc_management_partner ON lc_management(partner_id);
CREATE INDEX idx_lc_management_bank ON lc_management(issuing_bank_id);
CREATE INDEX idx_lc_management_expiry ON lc_management(expiry_date);
CREATE INDEX idx_lc_management_dates ON lc_management(opening_date, expiry_date);
CREATE INDEX idx_lc_management_currency ON lc_management(currency_id);
CREATE INDEX idx_lc_management_company ON lc_management(company_id);

-- Landing Cost Indexes
CREATE INDEX idx_landing_cost_lc ON landing_cost(lc_id);
CREATE INDEX idx_landing_cost_po ON landing_cost(purchase_order_id);
CREATE INDEX idx_landing_cost_state ON landing_cost(state);

-- Amendment Indexes
CREATE INDEX idx_lc_amendment_lc ON lc_amendment(lc_id);
CREATE INDEX idx_lc_amendment_date ON lc_amendment(amendment_date);

-- Cost Line Indexes
CREATE INDEX idx_lc_cost_line_lc ON lc_cost_line(lc_id);
CREATE INDEX idx_lc_cost_line_type ON lc_cost_line(cost_type);
```

### 5.4 Index Maintenance

```sql
-- Monitor index usage
SELECT 
    schemaname,
    tablename,
    indexname,
    idx_scan,        -- Number of index scans
    idx_tup_read,    -- Tuples read via index
    idx_tup_fetch    -- Tuples fetched via index
FROM pg_stat_user_indexes
WHERE tablename = 'lc_management'
ORDER BY idx_scan DESC;

-- Reindex when needed
REINDEX INDEX idx_lc_management_state;

-- Analyze table for query planner
ANALYZE lc_management;
```

---

## 6. RELATIONSHIP STANDARDS

### 6.1 Relationship Types

| Relationship | Implementation | Example |
|--------------|----------------|---------|
| Many2one | Foreign key column | `partner_id` in `lc_management` |
| One2many | Virtual, inverse of Many2one | `cost_line_ids` in `lc_management` |
| Many2many | Junction table | `lc_management` ↔ `purchase_order` |

### 6.2 Many2one Relationships

```sql
-- Standard Many2one
ALTER TABLE lc_management 
    ADD COLUMN partner_id INTEGER NOT NULL 
    REFERENCES res_partner(id) 
    ON DELETE RESTRICT;

-- Optional Many2one (nullable)
ALTER TABLE lc_management 
    ADD COLUMN advising_bank_id INTEGER 
    REFERENCES res_bank(id) 
    ON DELETE SET NULL;
```

### 6.3 Many2many Relationships

```sql
-- Junction table for Many2many
CREATE TABLE lc_management_purchase_order_rel (
    lc_management_id INTEGER NOT NULL REFERENCES lc_management(id) ON DELETE CASCADE,
    purchase_order_id INTEGER NOT NULL REFERENCES purchase_order(id) ON DELETE CASCADE,
    PRIMARY KEY (lc_management_id, purchase_order_id)
);

-- Index for reverse lookup
CREATE INDEX idx_lc_po_rel_po ON lc_management_purchase_order_rel(purchase_order_id);
```

### 6.4 Self-Referencing Relationships

```sql
-- For hierarchical data (e.g., amendment chains)
ALTER TABLE lc_amendment 
    ADD COLUMN parent_amendment_id INTEGER 
    REFERENCES lc_amendment(id) 
    ON DELETE CASCADE;

-- Index for tree traversal
CREATE INDEX idx_lc_amendment_parent ON lc_amendment(parent_amendment_id);
```

---

## 7. PERFORMANCE CONSIDERATIONS

### 7.1 Query Optimization

```sql
-- CORRECT - Use EXISTS for existence checks (faster than COUNT)
SELECT 1 FROM lc_management WHERE state = 'opened' LIMIT 1;

-- INCORRECT - COUNT is slower for existence check
SELECT COUNT(*) FROM lc_management WHERE state = 'opened';

-- CORRECT - Use specific columns instead of SELECT *
SELECT id, name, lc_value FROM lc_management WHERE state = 'opened';

-- CORRECT - Use LIMIT for pagination
SELECT * FROM lc_management ORDER BY create_date DESC LIMIT 80 OFFSET 160;
```

### 7.2 Partitioning for Large Tables

```sql
-- Partition large transaction tables by date
CREATE TABLE lc_cost_line (
    id SERIAL,
    lc_id INTEGER NOT NULL,
    cost_type VARCHAR(50),
    amount NUMERIC(16,4),
    create_date DATE NOT NULL,
    PRIMARY KEY (id, create_date)
) PARTITION BY RANGE (create_date);

-- Create partitions
CREATE TABLE lc_cost_line_2026 PARTITION OF lc_cost_line
    FOR VALUES FROM ('2026-01-01') TO ('2027-01-01');
```

### 7.3 Table Sizing Estimates

| Table | Initial Rows | 5-Year Growth | Size Estimate |
|-------|--------------|---------------|---------------|
| lc_management | 500 | 3,000 | ~5 MB |
| lc_amendment | 100 | 600 | ~1 MB |
| lc_cost_line | 2,000 | 12,000 | ~2 MB |
| landing_cost | 300 | 1,800 | ~3 MB |
| hs_code_master | 500 | 1,000 | ~500 KB |
| credit_approval | 1,000 | 6,000 | ~3 MB |

---

## 8. SECURITY STANDARDS

### 8.1 Column-Level Security

```sql
-- Sensitive data encryption (if required)
-- Store encrypted values
ALTER TABLE lc_management 
    ADD COLUMN bank_account_encrypted BYTEA;

-- Access control via views
CREATE VIEW lc_management_public AS
SELECT 
    id, name, state, partner_id, lc_value, currency_id,
    opening_date, expiry_date
FROM lc_management;

-- Restrict direct table access
REVOKE ALL ON lc_management FROM public;
GRANT SELECT ON lc_management_public TO app_user;
```

### 8.2 Audit Trail

```sql
-- Audit log table
CREATE TABLE audit_log (
    id SERIAL PRIMARY KEY,
    table_name VARCHAR(64) NOT NULL,
    record_id INTEGER NOT NULL,
    action VARCHAR(10) NOT NULL,  -- INSERT, UPDATE, DELETE
    old_values JSONB,
    new_values JSONB,
    user_id INTEGER REFERENCES res_users(id),
    change_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Index for audit queries
CREATE INDEX idx_audit_log_table_record ON audit_log(table_name, record_id);
CREATE INDEX idx_audit_log_date ON audit_log(change_date);
```

---

## 9. APPENDICES

### Appendix A: Complete Table Template

```sql
-- Standard table structure template
CREATE TABLE module_table_name (
    -- Primary key
    id SERIAL PRIMARY KEY,
    
    -- Business fields
    name VARCHAR(255) NOT NULL,
    code VARCHAR(64),
    description TEXT,
    
    -- Foreign keys
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE RESTRICT,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Financial fields
    amount NUMERIC(16,4) DEFAULT 0,
    currency_id INTEGER REFERENCES res_currency(id),
    
    -- Status fields
    state VARCHAR(30) DEFAULT 'draft',
    
    -- Date fields
    date_field DATE,
    datetime_field TIMESTAMP WITHOUT TIME ZONE,
    
    -- Odoo standard fields
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT check_amount_positive CHECK (amount >= 0),
    CONSTRAINT unique_code_company UNIQUE (code, company_id)
);

-- Indexes
CREATE INDEX idx_module_table_name_state ON module_table_name(state);
CREATE INDEX idx_module_table_name_partner ON module_table_name(partner_id);
CREATE INDEX idx_module_table_name_company ON module_table_name(company_id);

-- Comments
COMMENT ON TABLE module_table_name IS 'Description of the table';
COMMENT ON COLUMN module_table_name.state IS 'Status: draft, confirmed, done, cancelled';
```

### Appendix B: Migration Script Template

```python
# migrations/16.0.1.0/pre-migration.py

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)

@openupgrade.migrate()
def migrate(env, version):
    _logger.info("Migrating LC Management to version %s", version)
    
    # Add new column if not exists
    if not openupgrade.column_exists(env.cr, 'lc_management', 'new_field'):
        openupgrade.add_fields(
            env,
            [('new_field', 'lc.management', 'lc_management', 'char', False, 'sd_lc_management')]
        )
    
    # Data migration
    env.cr.execute("""
        UPDATE lc_management 
        SET new_field = old_field
        WHERE old_field IS NOT NULL
    """)
    
    # Create indexes
    env.cr.execute("""
        CREATE INDEX IF NOT EXISTS idx_lc_management_new_field 
        ON lc_management(new_field)
    """)
    
    _logger.info("Migration completed")
```

---

**End of Document - DEV-003 Database Design and Naming Standards**
