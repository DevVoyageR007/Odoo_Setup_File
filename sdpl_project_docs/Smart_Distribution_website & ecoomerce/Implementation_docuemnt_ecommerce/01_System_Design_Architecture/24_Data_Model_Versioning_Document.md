# Data Model Versioning Document

**Document ID:** SD-024  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Versioning Strategy

### 1.1 Semantic Versioning for Schema

| Version Level | Description | Example |
|---------------|-------------|---------|
| Major (X.0.0) | Breaking changes, incompatible with previous | 2.0.0 |
| Minor (x.Y.0) | New features, backward compatible | 1.2.0 |
| Patch (x.y.Z) | Bug fixes, backward compatible | 1.2.1 |

### 1.2 Version Tracking

```sql
-- Schema version table
CREATE TABLE public.schema_version (
    id SERIAL PRIMARY KEY,
    major_version INTEGER NOT NULL,
    minor_version INTEGER NOT NULL,
    patch_version INTEGER NOT NULL,
    description TEXT,
    applied_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    applied_by VARCHAR(100),
    migration_script VARCHAR(255),
    checksum VARCHAR(64)
);

-- Current version function
CREATE OR REPLACE FUNCTION public.get_schema_version()
RETURNS TEXT AS $$
DECLARE
    v_record RECORD;
BEGIN
    SELECT major_version, minor_version, patch_version
    INTO v_record
    FROM public.schema_version
    ORDER BY applied_at DESC
    LIMIT 1;
    
    RETURN v_record.major_version || '.' || 
           v_record.minor_version || '.' || 
           v_record.patch_version;
END;
$$ LANGUAGE plpgsql;
```

## 2. Change Management Process

### 2.1 Change Types

| Type | Description | Approval Required |
|------|-------------|-------------------|
| ADD_COLUMN | Add new nullable column | Team Lead |
| ADD_TABLE | Create new table | Architect |
| MODIFY_COLUMN | Change column type/size | Architect |
| DROP_COLUMN | Remove column | CTO |
| DROP_TABLE | Remove table | CTO |
| ADD_INDEX | Create index | Team Lead |
| ADD_CONSTRAINT | Add foreign key/unique | Team Lead |

### 2.2 Change Request Template

```markdown
## Schema Change Request

**Version**: 1.3.0
**Type**: ADD_COLUMN
**Table**: orders
**Description**: Add delivery_instructions column

### SQL
```sql
ALTER TABLE sales.orders 
ADD COLUMN delivery_instructions TEXT;
```

### Rollback
```sql
ALTER TABLE sales.orders 
DROP COLUMN delivery_instructions;
```

### Impact Analysis
- Performance: None
- Application: Requires code update
- Data: None (nullable column)

### Approval
- [ ] DBA Review
- [ ] Architect Approval
- [ ] QA Sign-off
```

## 3. Schema Evolution Examples

### 3.1 Adding a New Feature

```sql
-- Version 1.3.0: Add wishlist feature

-- New table
CREATE TABLE customers.wishlists (
    id BIGSERIAL PRIMARY KEY,
    customer_id BIGINT NOT NULL REFERENCES customers.customers(id),
    name VARCHAR(100) DEFAULT 'My Wishlist',
    is_public BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE customers.wishlist_items (
    id BIGSERIAL PRIMARY KEY,
    wishlist_id BIGINT NOT NULL REFERENCES customers.wishlists(id),
    product_id BIGINT NOT NULL REFERENCES ecommerce.products(id),
    added_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    notes TEXT,
    UNIQUE(wishlist_id, product_id)
);

-- Record version
INSERT INTO public.schema_version (major_version, minor_version, patch_version, description)
VALUES (1, 3, 0, 'Added wishlist feature');
```

### 3.2 Deprecating a Column

```sql
-- Version 1.4.0: Deprecate phone_verification column

-- Step 1: Mark as deprecated (soft deprecation)
COMMENT ON COLUMN customers.customers.phone_verified IS 'DEPRECATED: Use phone_verified_at instead';

-- Step 2: Add new column
ALTER TABLE customers.customers 
ADD COLUMN phone_verified_at TIMESTAMP WITH TIME ZONE;

-- Step 3: Migrate data
UPDATE customers.customers 
SET phone_verified_at = NOW() 
WHERE phone_verified = TRUE;

-- Step 4: Record version
INSERT INTO public.schema_version (major_version, minor_version, patch_version, description)
VALUES (1, 4, 0, 'Deprecated phone_verified, added phone_verified_at');
```

## 4. Appendix

### 4.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Data Model Versioning Document*
