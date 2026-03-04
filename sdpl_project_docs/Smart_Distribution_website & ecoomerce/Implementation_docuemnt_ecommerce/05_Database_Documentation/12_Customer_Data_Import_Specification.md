# Customer Data Import Specification

**Document ID:** DB-012  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Specification | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Import File Format](#2-import-file-format)
3. [Data Mapping](#3-data-mapping)
4. [Validation Rules](#4-validation-rules)
5. [Deduplication Strategy](#5-deduplication-strategy)
6. [Import Process](#6-import-process)
7. [Privacy & Compliance](#7-privacy--compliance)

---

## 1. Executive Summary

### 1.1 Purpose
This document defines the specifications for importing customer data from various sources into the Smart Distribution E-Commerce platform, including validation rules, deduplication logic, and privacy compliance.

### 1.2 Import Sources

| Source | Format | Frequency | Volume |
|--------|--------|-----------|--------|
| ERP System | API | Daily | 50,000+ |
| Marketplace Orders | API | Real-time | Varies |
| Manual Upload | Excel/CSV | Ad-hoc | 100-1000 |
| Marketing Lists | CSV | Monthly | 5,000+ |

### 1.3 Customer Data Scope

| Data Type | Fields | Sensitive |
|-----------|--------|-----------|
| Identity | Name, Phone, Email | Yes |
| Address | Street, City, Zone | Yes |
| Demographics | Age, Gender | Yes |
| Preferences | Contact method, Language | No |
| Consent | Marketing opt-in | Yes |
| History | Orders, Value | No |

---

## 2. Import File Format

### 2.1 CSV/Excel Template

| Column | Field | Required | Type | Example |
|--------|-------|----------|------|---------|
| A | customer_id | No | String | CUST001 |
| B | name | Yes | String | John Doe |
| C | phone | Yes* | String | +8801712345678 |
| D | email | Yes* | String | john@example.com |
| E | street | Yes | String | 123 Gulshan Avenue |
| F | street2 | No | String | Apartment 4B |
| G | city | Yes | String | Dhaka |
| H | zone | No | String | Gulshan |
| I | postal_code | No | String | 1212 |
| J | country | No | String | Bangladesh |
| K | gender | No | String | male/female/other |
| L | date_of_birth | No | Date | 1990-05-15 |
| M | marketing_consent | No | Boolean | TRUE |
| N | preferred_language | No | String | en/bn |
| O | customer_type | No | String | retail/wholesale |
| P | notes | No | Text | VIP customer |

*At least one of phone or email is required

### 2.2 Sample Import File

```csv
customer_id,name,phone,email,street,street2,city,zone,postal_code,country,marketing_consent,preferred_language
cust_001,Meera Rahman,+8801712345678,meera@example.com,12/B Dhanmondi R/A,House 15,Dhaka,Dhanmondi,1205,Bangladesh,TRUE,en
cust_002,Rahim Khan,+8801812345679,rahim@example.com,45 Gulshan Avenue,Floor 3,Dhaka,Gulshan,1212,Bangladesh,FALSE,bn
cust_003,Sarah Ahmed,+8801912345680,sarah@example.com,78 Banani Road,Apartment 12A,Dhaka,Banani,1213,Bangladesh,TRUE,en
cust_004,Fatema Begum,+8801712345681,fatema@example.com,23 Mirpur 10,Dhaka,Mirpur,1216,Bangladesh,TRUE,bn
```

### 2.3 JSON Import Format

```json
{
  "customers": [
    {
      "customer_id": "cust_001",
      "name": "Meera Rahman",
      "phone": "+8801712345678",
      "email": "meera@example.com",
      "address": {
        "street": "12/B Dhanmondi R/A",
        "street2": "House 15",
        "city": "Dhaka",
        "zone": "Dhanmondi",
        "postal_code": "1205",
        "country": "Bangladesh"
      },
      "preferences": {
        "marketing_consent": true,
        "preferred_language": "en",
        "preferred_contact": "sms"
      },
      "demographics": {
        "gender": "female"
      },
      "metadata": {
        "source": "rokomari_import",
        "import_date": "2026-02-08"
      }
    }
  ]
}
```

---

## 3. Data Mapping

### 3.1 Field Mapping Configuration

```python
CUSTOMER_FIELD_MAPPING = {
    'customer_id': {
        'db_field': 'ref',
        'required': False,
        'transform': 'trim'
    },
    'name': {
        'db_field': 'name',
        'required': True,
        'transform': 'trim',
        'max_length': 200
    },
    'phone': {
        'db_field': 'phone',
        'required': False,
        'transform': 'normalize_phone_bd',
        'validation': 'phone_bd'
    },
    'email': {
        'db_field': 'email',
        'required': False,
        'transform': 'lowercase_trim',
        'validation': 'email'
    },
    'street': {
        'db_field': 'street',
        'required': True,
        'transform': 'trim'
    },
    'street2': {
        'db_field': 'street2',
        'required': False,
        'transform': 'trim'
    },
    'city': {
        'db_field': 'city',
        'required': True,
        'transform': 'title_case'
    },
    'zone': {
        'db_field': 'zone',
        'required': False,
        'transform': 'title_case'
    },
    'postal_code': {
        'db_field': 'zip',
        'required': False,
        'transform': 'trim'
    },
    'country': {
        'db_field': 'country_id',
        'required': False,
        'transform': 'lookup_country',
        'default': 19  # Bangladesh
    },
    'marketing_consent': {
        'db_field': 'marketing_consent',
        'required': False,
        'transform': 'boolean',
        'default': False
    },
    'preferred_language': {
        'db_field': 'preferred_language',
        'required': False,
        'transform': 'lowercase',
        'default': 'en'
    },
    'customer_type': {
        'db_field': 'customer_type',
        'required': False,
        'transform': 'lowercase',
        'default': 'retail'
    }
}
```

### 3.2 Phone Number Normalization

```python
def normalize_phone_bd(phone: str) -> str:
    """
    Normalize Bangladesh phone numbers to +88 format
    
    Valid formats:
    - +8801712345678
    - 8801712345678
    - 01712345678
    - 1712345678
    """
    if not phone:
        return None
    
    # Remove all non-numeric characters
    digits = re.sub(r'[^0-9]', '', str(phone))
    
    # Remove leading 88 if present
    if digits.startswith('88') and len(digits) == 13:
        digits = digits[2:]
    
    # Add +88 prefix if missing
    if len(digits) == 11 and digits.startswith('01'):
        return f'+88{digits}'
    elif len(digits) == 10 and digits.startswith('1'):
        return f'+880{digits}'
    
    # If already has +88
    if phone.startswith('+88'):
        return phone
    
    return None  # Invalid format
```

---

## 4. Validation Rules

### 4.1 Validation Rules Configuration

```python
CUSTOMER_VALIDATION_RULES = {
    'name': {
        'required': True,
        'min_length': 2,
        'max_length': 200,
        'error_message': 'Name must be 2-200 characters'
    },
    'phone': {
        'required': False,
        'pattern': r'^\+88[0-9]{11}$',
        'error_message': 'Phone must be in format +8801XXXXXXXXX'
    },
    'email': {
        'required': False,
        'pattern': r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
        'error_message': 'Invalid email format'
    },
    'city': {
        'required': True,
        'valid_values': ['Dhaka', 'Chittagong', 'Sylhet', 'Khulna', 'Rajshahi', 
                        'Barisal', 'Rangpur', 'Mymensingh'],
        'error_message': 'Invalid city name'
    },
    'postal_code': {
        'required': False,
        'pattern': r'^[0-9]{4}$',
        'error_message': 'Postal code must be 4 digits'
    }
}
```

### 4.2 SQL Validation Functions

```sql
-- Validate customer phone number
CREATE OR REPLACE FUNCTION validate_bd_phone(p_phone TEXT)
RETURNS BOOLEAN AS $$
BEGIN
    IF p_phone IS NULL THEN
        RETURN TRUE;  -- Phone is optional
    END IF;
    
    RETURN p_phone ~ '^\+88[0-9]{11}$';
END;
$$ LANGUAGE plpgsql;

-- Validate customer data
CREATE OR REPLACE FUNCTION validate_customer_import(
    p_name TEXT,
    p_phone TEXT,
    p_email TEXT,
    p_city TEXT
)
RETURNS TABLE (
    is_valid BOOLEAN,
    error_messages TEXT[]
) AS $$
DECLARE
    v_errors TEXT[] := ARRAY[]::TEXT[];
BEGIN
    -- Name validation
    IF p_name IS NULL OR length(trim(p_name)) < 2 THEN
        v_errors := array_append(v_errors, 'Name must be at least 2 characters');
    END IF;
    
    -- Phone or email required
    IF (p_phone IS NULL OR p_phone = '') AND (p_email IS NULL OR p_email = '') THEN
        v_errors := array_append(v_errors, 'Either phone or email is required');
    END IF;
    
    -- Phone validation
    IF p_phone IS NOT NULL AND p_phone != '' THEN
        IF NOT validate_bd_phone(p_phone) THEN
            v_errors := array_append(v_errors, 'Invalid phone format. Use: +8801XXXXXXXXX');
        END IF;
    END IF;
    
    -- Email validation
    IF p_email IS NOT NULL AND p_email != '' THEN
        IF NOT (p_email ~ '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$') THEN
            v_errors := array_append(v_errors, 'Invalid email format');
        END IF;
    END IF;
    
    -- City validation
    IF p_city IS NULL OR p_city = '' THEN
        v_errors := array_append(v_errors, 'City is required');
    END IF;
    
    RETURN QUERY SELECT 
        array_length(v_errors, 1) IS NULL,
        v_errors;
END;
$$ LANGUAGE plpgsql;
```

---

## 5. Deduplication Strategy

### 5.1 Deduplication Rules

```python
DEDUPLICATION_RULES = {
    'phone_exact': {
        'priority': 1,
        'weight': 100,
        'description': 'Exact phone number match'
    },
    'email_exact': {
        'priority': 2,
        'weight': 90,
        'description': 'Exact email match'
    },
    'name_phone_similar': {
        'priority': 3,
        'weight': 80,
        'description': 'Similar name and same phone prefix'
    },
    'name_address_similar': {
        'priority': 4,
        'weight': 70,
        'description': 'Similar name and same address'
    }
}
```

### 5.2 Duplicate Detection Query

```sql
-- Find potential duplicates
CREATE OR REPLACE FUNCTION find_customer_duplicates(
    p_name TEXT,
    p_phone TEXT,
    p_email TEXT,
    p_street TEXT
)
RETURNS TABLE (
    existing_customer_id INTEGER,
    existing_name VARCHAR,
    existing_phone VARCHAR,
    match_score INTEGER,
    match_reason TEXT
) AS $$
BEGIN
    RETURN QUERY
    WITH matches AS (
        SELECT 
            rp.id,
            rp.name,
            rp.phone,
            CASE
                -- Exact phone match (highest priority)
                WHEN p_phone IS NOT NULL AND rp.phone = p_phone THEN 100
                -- Exact email match
                WHEN p_email IS NOT NULL AND lower(rp.email) = lower(p_email) THEN 90
                -- Similar name + phone prefix match
                WHEN similarity(lower(rp.name), lower(p_name)) > 0.8 
                     AND p_phone IS NOT NULL 
                     AND rp.phone LIKE substr(p_phone, 1, 6) || '%' THEN 80
                -- Similar name only
                WHEN similarity(lower(rp.name), lower(p_name)) > 0.9 THEN 60
                ELSE 0
            END as score,
            CASE
                WHEN p_phone IS NOT NULL AND rp.phone = p_phone THEN 'Exact phone match'
                WHEN p_email IS NOT NULL AND lower(rp.email) = lower(p_email) THEN 'Exact email match'
                WHEN similarity(lower(rp.name), lower(p_name)) > 0.8 THEN 'Similar name'
                ELSE 'No match'
            END as reason
        FROM res_partner rp
        WHERE rp.customer_rank > 0
        AND rp.active = TRUE
        AND (p_phone IS NULL OR rp.phone IS NOT NULL)
    )
    SELECT 
        m.id,
        m.name::VARCHAR,
        m.phone::VARCHAR,
        m.score,
        m.reason
    FROM matches m
    WHERE m.score >= 70
    ORDER BY m.score DESC
    LIMIT 5;
END;
$$ LANGUAGE plpgsql;
```

### 5.3 Customer Merge Process

```sql
-- Merge customer data
CREATE OR REPLACE PROCEDURE merge_customer_data(
    p_source_id INTEGER,
    p_target_id INTEGER,
    p_merged_by INTEGER
)
LANGUAGE plpgsql AS $$
DECLARE
    v_orders_count INTEGER;
BEGIN
    -- Update orders to point to target customer
    UPDATE sale_order SET partner_id = p_target_id WHERE partner_id = p_source_id;
    GET DIAGNOSTICS v_orders_count = ROW_COUNT;
    
    -- Update order history
    UPDATE ecommerce_order 
    SET customer_phone = (SELECT phone FROM res_partner WHERE id = p_target_id)
    WHERE customer_phone = (SELECT phone FROM res_partner WHERE id = p_source_id);
    
    -- Merge addresses (keep target's primary, add source's as secondary if different)
    -- ...
    
    -- Log merge
    INSERT INTO md_customer_merge_log (
        source_customer_id, target_customer_id, merged_by, 
        merge_reason, orders_transferred
    ) VALUES (
        p_source_id, p_target_id, p_merged_by,
        'Duplicate detected during import', v_orders_count
    );
    
    -- Deactivate source
    UPDATE res_partner 
    SET active = FALSE, 
        comment = COALESCE(comment || '; ', '') || 
                  format('Merged into customer ID: %s on %s', p_target_id, NOW())
    WHERE id = p_source_id;
    
    COMMIT;
END;
$$;
```

---

## 6. Import Process

### 6.1 Import Workflow

```python
class CustomerImportProcessor:
    def __init__(self, db_config):
        self.conn = psycopg2.connect(**db_config)
        self.stats = {
            'created': 0,
            'updated': 0,
            'merged': 0,
            'skipped': 0,
            'failed': 0
        }
    
    def process_import(self, file_path, import_options=None):
        """Main import process"""
        df = pd.read_csv(file_path)
        
        for idx, row in df.iterrows():
            try:
                self._import_customer(row.to_dict(), import_options)
            except Exception as e:
                logger.error(f"Row {idx + 2}: {e}")
                self.stats['failed'] += 1
        
        return self.stats
    
    def _import_customer(self, data, options):
        """Import single customer"""
        # Transform data
        transformed = self._transform_customer_data(data)
        
        # Validate data
        is_valid, errors = self._validate_customer(transformed)
        if not is_valid:
            raise ValueError(f"Validation failed: {'; '.join(errors)}")
        
        # Check for duplicates
        duplicates = self._find_duplicates(transformed)
        
        if duplicates and duplicates[0]['match_score'] >= 90:
            # High confidence duplicate - merge or skip
            if options.get('auto_merge_duplicates'):
                self._merge_customer(duplicates[0]['existing_customer_id'], transformed)
                self.stats['merged'] += 1
            else:
                self.stats['skipped'] += 1
                return
        elif duplicates and duplicates[0]['match_score'] >= 70:
            # Potential duplicate - flag for review
            self._flag_for_review(transformed, duplicates)
        else:
            # New customer - create
            self._create_customer(transformed)
            self.stats['created'] += 1
    
    def _transform_customer_data(self, data):
        """Apply field transformations"""
        transformed = {}
        
        for field, config in CUSTOMER_FIELD_MAPPING.items():
            if field in data:
                value = data[field]
                
                # Apply transformation
                if config.get('transform'):
                    value = self._apply_transform(value, config['transform'])
                
                transformed[config['db_field']] = value
            elif config.get('required'):
                raise ValueError(f"Required field missing: {field}")
            elif 'default' in config:
                transformed[config['db_field']] = config['default']
        
        return transformed
    
    def _apply_transform(self, value, transform_type):
        """Apply value transformation"""
        if transform_type == 'normalize_phone_bd':
            return normalize_phone_bd(value)
        elif transform_type == 'lowercase_trim':
            return str(value).lower().strip() if value else value
        elif transform_type == 'title_case':
            return str(value).title().strip() if value else value
        elif transform_type == 'boolean':
            return str(value).lower() in ['true', '1', 'yes', 'y']
        return value
```

---

## 7. Privacy & Compliance

### 7.1 Data Privacy Rules

```sql
-- Consent tracking
CREATE TABLE customer_consent_log (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES res_partner(id),
    consent_type VARCHAR(50), -- marketing, sms, email, data_processing
    granted BOOLEAN,
    granted_at TIMESTAMP WITH TIME ZONE,
    ip_address INET,
    user_agent TEXT,
    source VARCHAR(100)
);

-- Function to check marketing consent
CREATE OR REPLACE FUNCTION can_send_marketing(p_customer_id INTEGER)
RETURNS BOOLEAN AS $$
DECLARE
    v_consent BOOLEAN;
BEGIN
    SELECT marketing_consent INTO v_consent
    FROM md_customer_master
    WHERE partner_id = p_customer_id;
    
    RETURN COALESCE(v_consent, FALSE);
END;
$$ LANGUAGE plpgsql;
```

### 7.2 Data Retention

```sql
-- Anonymize old customer data
CREATE OR REPLACE PROCEDURE anonymize_old_customers(
    p_inactive_days INTEGER DEFAULT 365
)
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE res_partner
    SET 
        name = 'Anonymous Customer',
        email = NULL,
        phone = NULL,
        mobile = NULL,
        street = NULL,
        street2 = NULL,
        comment = 'Data anonymized due to inactivity'
    WHERE customer_rank > 0
    AND active = FALSE
    AND COALESCE(write_date, create_date) < CURRENT_DATE - p_inactive_days;
    
    COMMIT;
END;
$$;
```

---

**Document End**
