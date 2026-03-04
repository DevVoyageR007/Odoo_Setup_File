# Product Data Import Specification

**Document ID:** DB-011  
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
5. [Import Process](#5-import-process)
6. [Error Handling](#6-error-handling)
7. [API Import](#7-api-import)
8. [Bulk Import](#8-bulk-import)

---

## 1. Executive Summary

### 1.1 Purpose
This document specifies the format, validation rules, and procedures for importing product data into the Smart Distribution E-Commerce platform from various sources including Excel, CSV, and external APIs.

### 1.2 Import Sources

| Source | Format | Frequency | Volume |
|--------|--------|-----------|--------|
| Supplier Catalog | Excel/CSV | Weekly | 100-500 products |
| ERP Integration | API | Real-time | All products |
| Manual Updates | Excel | Ad-hoc | 10-50 products |
| Marketplace Import | API | Daily | Channel-specific |

### 1.3 Import Types

| Type | Description | Use Case |
|------|-------------|----------|
| Full Import | Complete product data | Initial setup |
| Delta Import | Changed fields only | Regular updates |
| Price Update | Pricing only | Price changes |
| Stock Update | Inventory only | Stock sync |

---

## 2. Import File Format

### 2.1 CSV/Excel Template

| Column | Field Name | Required | Type | Description | Example |
|--------|------------|----------|------|-------------|---------|
| A | sku | Yes | String | Unique product code | NANNY-L-64 |
| B | name | Yes | String | Product name | Nannys Baby Love Diapers Large |
| C | category | Yes | String | Category name | Baby Care > Diapers |
| D | description | No | Text | Product description | Premium quality diapers... |
| E | list_price | Yes | Decimal | Selling price | 850.00 |
| F | standard_price | Yes | Decimal | Cost price | 650.00 |
| G | weight | No | Decimal | Weight in kg | 1.5 |
| H | barcode | No | String | EAN/UPC barcode | 1234567890123 |
| I | brand | No | String | Brand name | Nannys |
| J | tags | No | String | Comma-separated tags | diaper,baby,premium |
| K | is_published | No | Boolean | Published status | TRUE |
| L | qty_available | No | Integer | Stock quantity | 150 |
| M | image_urls | No | String | Image URLs (pipe-separated) | url1.jpg\|url2.jpg |

### 2.2 Sample Import File

```csv
sku,name,category,description,list_price,standard_price,weight,barcode,brand,tags,is_published,qty_available,image_urls
NANNY-L-64,"Nannys Baby Love Diapers Large (64 pcs)","Baby Care > Diapers","Premium quality diapers from Cyprus, size Large, 64 pieces per pack",850.00,650.00,1.2,5291234567890,Nannys,"diaper,baby,premium",TRUE,150,https://cdn.example.com/nanny-l-1.jpg|https://cdn.example.com/nanny-l-2.jpg
SMART-SHOE-100,"Smart Shoe Polish (Black)","Household > Shoe Care","Long-lasting shoe polish for leather shoes",75.00,55.00,0.1,5291234567891,Smart,"shoe,care,polish",TRUE,300,https://cdn.example.com/smart-shoe-1.jpg
ERMANI-AIR-300,"Ermani Air Freshener 300ml","Household > Air Care","Long-lasting air freshener for home and office",250.00,180.00,0.3,5291234567892,Ermani,"air,freshener,home",TRUE,120,https://cdn.example.com/ermani-air-1.jpg
```

### 2.3 JSON Import Format

```json
{
  "products": [
    {
      "sku": "NANNY-L-64",
      "name": "Nannys Baby Love Diapers Large (64 pcs)",
      "category": "Baby Care > Diapers",
      "description": "Premium quality diapers from Cyprus",
      "list_price": 850.00,
      "standard_price": 650.00,
      "weight": 1.2,
      "barcode": "5291234567890",
      "brand": "Nannys",
      "tags": ["diaper", "baby", "premium"],
      "is_published": true,
      "qty_available": 150,
      "images": [
        {
          "url": "https://cdn.example.com/nanny-l-1.jpg",
          "is_primary": true,
          "sort_order": 1
        },
        {
          "url": "https://cdn.example.com/nanny-l-2.jpg",
          "is_primary": false,
          "sort_order": 2
        }
      ],
      "attributes": [
        {
          "name": "Size",
          "value": "Large"
        },
        {
          "name": "Pieces",
          "value": "64"
        }
      ]
    }
  ]
}
```

---

## 3. Data Mapping

### 3.1 Field Mapping

```python
# product_import_mapper.py
"""
Product data field mapping configuration
"""

PRODUCT_FIELD_MAPPING = {
    # CSV/Excel column to Database field mapping
    'sku': {
        'db_field': 'default_code',
        'required': True,
        'transform': 'uppercase',
        'validation': 'unique'
    },
    'name': {
        'db_field': 'name',
        'required': True,
        'transform': 'trim',
        'max_length': 500
    },
    'category': {
        'db_field': 'categ_id',
        'required': True,
        'transform': 'lookup_category',
        'validation': 'exists'
    },
    'description': {
        'db_field': 'description_sale',
        'required': False,
        'transform': 'clean_html'
    },
    'list_price': {
        'db_field': 'list_price',
        'required': True,
        'transform': 'decimal',
        'validation': 'positive'
    },
    'standard_price': {
        'db_field': 'standard_price',
        'required': True,
        'transform': 'decimal',
        'validation': 'positive'
    },
    'weight': {
        'db_field': 'weight',
        'required': False,
        'transform': 'decimal'
    },
    'barcode': {
        'db_field': 'barcode',
        'required': False,
        'validation': 'barcode_format'
    },
    'brand': {
        'db_field': 'brand_attribute',
        'required': False,
        'transform': 'title_case'
    },
    'is_published': {
        'db_field': 'website_published',
        'required': False,
        'transform': 'boolean',
        'default': True
    },
    'qty_available': {
        'db_field': 'qty_available',
        'required': False,
        'transform': 'integer',
        'default': 0
    }
}

# Category hierarchy delimiter
CATEGORY_DELIMITER = ' > '

# Transform functions
TRANSFORM_FUNCTIONS = {
    'uppercase': lambda x: str(x).upper().strip() if x else x,
    'trim': lambda x: str(x).strip() if x else x,
    'decimal': lambda x: float(str(x).replace(',', '')) if x else 0.0,
    'integer': lambda x: int(float(str(x).replace(',', ''))) if x else 0,
    'boolean': lambda x: str(x).lower() in ['true', '1', 'yes', 'y'] if x else False,
    'title_case': lambda x: str(x).title().strip() if x else x,
    'clean_html': lambda x: str(x) if x else ''
}
```

### 3.2 Category Mapping

```sql
-- Category lookup function
CREATE OR REPLACE FUNCTION import_lookup_category(p_category_path TEXT)
RETURNS INTEGER AS $$
DECLARE
    v_category_id INTEGER;
    v_parent_id INTEGER;
    v_category_name TEXT;
    v_remaining_path TEXT;
BEGIN
    -- Parse category path (e.g., "Baby Care > Diapers")
    v_remaining_path := p_category_path;
    v_parent_id := NULL;
    
    LOOP
        -- Extract first category name
        IF position(' > ' in v_remaining_path) > 0 THEN
            v_category_name := split_part(v_remaining_path, ' > ', 1);
            v_remaining_path := substring(v_remaining_path from position(' > ' in v_remaining_path) + 3);
        ELSE
            v_category_name := v_remaining_path;
            v_remaining_path := '';
        END IF;
        
        -- Look up or create category
        SELECT id INTO v_category_id
        FROM product_category
        WHERE name = v_category_name
        AND (parent_id IS NOT DISTINCT FROM v_parent_id);
        
        IF v_category_id IS NULL THEN
            -- Create new category
            INSERT INTO product_category (name, parent_id)
            VALUES (v_category_name, v_parent_id)
            RETURNING id INTO v_category_id;
        END IF;
        
        v_parent_id := v_category_id;
        
        EXIT WHEN v_remaining_path = '';
    END LOOP;
    
    RETURN v_category_id;
END;
$$ LANGUAGE plpgsql;
```

---

## 4. Validation Rules

### 4.1 Validation Configuration

```python
# product_validation_rules.py

VALIDATION_RULES = {
    'sku': {
        'required': True,
        'min_length': 3,
        'max_length': 50,
        'pattern': r'^[A-Z0-9\-]+$',
        'unique': True,
        'error_message': 'SKU must be 3-50 characters, alphanumeric and hyphens only, uppercase'
    },
    'name': {
        'required': True,
        'min_length': 5,
        'max_length': 500,
        'error_message': 'Product name must be 5-500 characters'
    },
    'list_price': {
        'required': True,
        'min_value': 0.01,
        'max_value': 1000000,
        'error_message': 'Price must be between 0.01 and 1,000,000'
    },
    'standard_price': {
        'required': True,
        'min_value': 0,
        'max_value': 1000000,
        'less_than_field': 'list_price',
        'error_message': 'Cost price must be less than or equal to selling price'
    },
    'barcode': {
        'required': False,
        'pattern': r'^[0-9]{8,13}$',
        'unique': True,
        'error_message': 'Barcode must be 8-13 digits'
    },
    'weight': {
        'required': False,
        'min_value': 0,
        'max_value': 1000,
        'error_message': 'Weight must be between 0 and 1000 kg'
    },
    'qty_available': {
        'required': False,
        'min_value': 0,
        'max_value': 1000000,
        'error_message': 'Quantity must be between 0 and 1,000,000'
    }
}
```

### 4.2 Validation Functions

```sql
-- Product validation function
CREATE OR REPLACE FUNCTION import_validate_product(
    p_sku TEXT,
    p_name TEXT,
    p_list_price NUMERIC,
    p_standard_price NUMERIC,
    p_barcode TEXT DEFAULT NULL
)
RETURNS TABLE (
    is_valid BOOLEAN,
    error_fields TEXT[],
    error_messages TEXT[]
) AS $$
DECLARE
    v_errors TEXT[] := ARRAY[]::TEXT[];
    v_fields TEXT[] := ARRAY[]::TEXT[];
BEGIN
    -- SKU validation
    IF p_sku IS NULL OR length(trim(p_sku)) < 3 THEN
        v_fields := array_append(v_fields, 'sku');
        v_errors := array_append(v_errors, 'SKU is required and must be at least 3 characters');
    ELSIF EXISTS (SELECT 1 FROM product_template WHERE default_code = upper(trim(p_sku)) AND active = TRUE) THEN
        v_fields := array_append(v_fields, 'sku');
        v_errors := array_append(v_errors, 'SKU already exists');
    END IF;
    
    -- Name validation
    IF p_name IS NULL OR length(trim(p_name)) < 5 THEN
        v_fields := array_append(v_fields, 'name');
        v_errors := array_append(v_errors, 'Name is required and must be at least 5 characters');
    END IF;
    
    -- Price validation
    IF p_list_price IS NULL OR p_list_price <= 0 THEN
        v_fields := array_append(v_fields, 'list_price');
        v_errors := array_append(v_errors, 'List price must be greater than 0');
    END IF;
    
    IF p_standard_price IS NULL OR p_standard_price < 0 THEN
        v_fields := array_append(v_fields, 'standard_price');
        v_errors := array_append(v_errors, 'Standard price must be 0 or greater');
    ELSIF p_standard_price > p_list_price THEN
        v_fields := array_append(v_fields, 'standard_price');
        v_errors := array_append(v_errors, 'Standard price cannot be greater than list price');
    END IF;
    
    -- Barcode validation
    IF p_barcode IS NOT NULL AND p_barcode != '' THEN
        IF p_barcode !~ '^[0-9]{8,13}$' THEN
            v_fields := array_append(v_fields, 'barcode');
            v_errors := array_append(v_errors, 'Barcode must be 8-13 digits');
        ELSIF EXISTS (SELECT 1 FROM product_template WHERE barcode = p_barcode AND active = TRUE) THEN
            v_fields := array_append(v_fields, 'barcode');
            v_errors := array_append(v_errors, 'Barcode already exists');
        END IF;
    END IF;
    
    RETURN QUERY SELECT 
        array_length(v_errors, 1) IS NULL,
        v_fields,
        v_errors;
END;
$$ LANGUAGE plpgsql;
```

---

## 5. Import Process

### 5.1 Import Workflow

```python
# product_import_processor.py
"""
Product import processing workflow
"""
import pandas as pd
import psycopg2
from typing import List, Dict, Tuple
import logging

logger = logging.getLogger(__name__)

class ProductImportProcessor:
    def __init__(self, db_config: dict):
        self.conn = psycopg2.connect(**db_config)
        self.errors = []
        self.warnings = []
        self.imported = 0
        self.updated = 0
        self.failed = 0
        
    def process_file(self, file_path: str, import_type: str = 'upsert') -> dict:
        """Process product import file"""
        logger.info(f"Processing import file: {file_path}")
        
        # Read file
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        else:
            df = pd.read_excel(file_path)
        
        logger.info(f"Found {len(df)} products to import")
        
        # Validate headers
        required_columns = ['sku', 'name', 'category', 'list_price', 'standard_price']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Missing required columns: {missing_columns}")
        
        # Process each row
        for index, row in df.iterrows():
            try:
                self._process_row(row.to_dict(), import_type)
            except Exception as e:
                logger.error(f"Error processing row {index + 2}: {e}")
                self.errors.append({
                    'row': index + 2,
                    'sku': row.get('sku'),
                    'error': str(e)
                })
                self.failed += 1
        
        return self._get_summary()
    
    def _process_row(self, data: dict, import_type: str):
        """Process a single product row"""
        # Transform data
        transformed = self._transform_data(data)
        
        # Validate data
        is_valid, error_fields, error_messages = self._validate_data(transformed)
        if not is_valid:
            raise ValueError(f"Validation failed: {'; '.join(error_messages)}")
        
        # Check if product exists
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id FROM product_template WHERE default_code = %s AND active = TRUE",
            (transformed['sku'],)
        )
        existing = cursor.fetchone()
        
        if existing and import_type == 'skip':
            logger.warning(f"Skipping existing product: {transformed['sku']}")
            return
        
        if existing and import_type in ('update', 'upsert'):
            # Update existing product
            self._update_product(existing[0], transformed)
            self.updated += 1
        elif not existing and import_type in ('create', 'upsert'):
            # Create new product
            self._create_product(transformed)
            self.imported += 1
        
        self.conn.commit()
    
    def _transform_data(self, data: dict) -> dict:
        """Transform import data to database format"""
        transformed = {}
        
        # Apply field mapping
        for csv_field, config in PRODUCT_FIELD_MAPPING.items():
            if csv_field in data:
                value = data[csv_field]
                
                # Apply transform
                if 'transform' in config and value is not None:
                    transform_func = TRANSFORM_FUNCTIONS.get(config['transform'])
                    if transform_func:
                        value = transform_func(value)
                
                transformed[config['db_field']] = value
            elif config.get('required'):
                raise ValueError(f"Required field missing: {csv_field}")
            elif 'default' in config:
                transformed[config['db_field']] = config['default']
        
        return transformed
    
    def _validate_data(self, data: dict) -> Tuple[bool, List[str], List[str]]:
        """Validate transformed data"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM import_validate_product(%s, %s, %s, %s, %s)",
            (data.get('default_code'), data.get('name'), 
             data.get('list_price'), data.get('standard_price'),
             data.get('barcode'))
        )
        return cursor.fetchone()
    
    def _create_product(self, data: dict):
        """Create new product"""
        cursor = self.conn.cursor()
        
        # Lookup category
        if 'categ_id' in data and isinstance(data['categ_id'], str):
            cursor.execute("SELECT import_lookup_category(%s)", (data['categ_id'],))
            data['categ_id'] = cursor.fetchone()[0]
        
        # Insert product
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['%s'] * len(data))
        
        cursor.execute(
            f"INSERT INTO product_template ({columns}) VALUES ({placeholders}) RETURNING id",
            list(data.values())
        )
        
        product_id = cursor.fetchone()[0]
        logger.info(f"Created product: {data.get('default_code')} (ID: {product_id})")
    
    def _update_product(self, product_id: int, data: dict):
        """Update existing product"""
        cursor = self.conn.cursor()
        
        # Remove fields that shouldn't be updated
        data.pop('id', None)
        data.pop('create_date', None)
        
        # Build update statement
        set_clause = ', '.join([f"{k} = %s" for k in data.keys()])
        values = list(data.values()) + [product_id]
        
        cursor.execute(
            f"UPDATE product_template SET {set_clause} WHERE id = %s",
            values
        )
        
        logger.info(f"Updated product: {data.get('default_code')} (ID: {product_id})")
    
    def _get_summary(self) -> dict:
        """Get import summary"""
        return {
            'imported': self.imported,
            'updated': self.updated,
            'failed': self.failed,
            'total': self.imported + self.updated + self.failed,
            'errors': self.errors,
            'warnings': self.warnings
        }
```

---

## 6. Error Handling

### 6.1 Error Categories

| Error Code | Category | Description | Action |
|------------|----------|-------------|--------|
| VAL-001 | Validation | Required field missing | Skip record, log error |
| VAL-002 | Validation | Invalid data format | Skip record, log error |
| VAL-003 | Validation | Duplicate SKU | Update existing or skip |
| VAL-004 | Validation | Invalid category | Create category or skip |
| SYS-001 | System | Database connection error | Retry, then fail |
| SYS-002 | System | Timeout | Retry with smaller batch |

### 6.2 Error Log Format

```sql
-- Import error log table
CREATE TABLE product_import_error_log (
    id SERIAL PRIMARY KEY,
    import_batch_id VARCHAR(50),
    row_number INTEGER,
    sku VARCHAR(50),
    error_code VARCHAR(20),
    error_message TEXT,
    raw_data JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Function to log import errors
CREATE OR REPLACE FUNCTION log_import_error(
    p_batch_id VARCHAR,
    p_row_number INTEGER,
    p_sku VARCHAR,
    p_error_code VARCHAR,
    p_error_message TEXT,
    p_raw_data JSONB
)
RETURNS void AS $$
BEGIN
    INSERT INTO product_import_error_log (
        import_batch_id, row_number, sku, error_code, error_message, raw_data
    ) VALUES (p_batch_id, p_row_number, p_sku, p_error_code, p_error_message, p_raw_data);
END;
$$ LANGUAGE plpgsql;
```

---

## 7. API Import

### 7.1 REST API Endpoint

```python
# api_product_import.py
"""
FastAPI endpoint for product import
"""
from fastapi import FastAPI, File, UploadFile, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
import uuid
import os

app = FastAPI()

@app.post("/api/v1/products/import")
async def import_products(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    import_type: str = 'upsert',
    skip_validation: bool = False
):
    """
    Import products from CSV/Excel file
    
    - **file**: CSV or Excel file with product data
    - **import_type**: upsert, create, update, or skip
    - **skip_validation**: Skip validation (not recommended)
    """
    # Validate file type
    if not file.filename.endswith(('.csv', '.xlsx', '.xls')):
        raise HTTPException(400, "Invalid file type. Only CSV and Excel files are allowed.")
    
    # Generate batch ID
    batch_id = str(uuid.uuid4())
    
    # Save file
    file_path = f"/tmp/import_{batch_id}_{file.filename}"
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    
    # Process import in background
    background_tasks.add_task(process_import_async, batch_id, file_path, import_type)
    
    return JSONResponse({
        "batch_id": batch_id,
        "status": "processing",
        "message": "Import started. Check status using the batch ID.",
        "check_status_url": f"/api/v1/products/import/{batch_id}/status"
    })

@app.get("/api/v1/products/import/{batch_id}/status")
async def get_import_status(batch_id: str):
    """Get import status and results"""
    # Query import status from database
    # Return status, progress, and any errors
    pass
```

---

## 8. Bulk Import

### 8.1 High-Volume Import Strategy

```python
# bulk_product_import.py
"""
High-volume product import using batch processing
"""
import psycopg2
from psycopg2.extras import execute_batch
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

class BulkProductImporter:
    def __init__(self, db_config: dict, batch_size: int = 1000):
        self.db_config = db_config
        self.batch_size = batch_size
        
    def import_large_file(self, file_path: str, max_workers: int = 4):
        """Import large product file using parallel processing"""
        
        # Read file in chunks
        chunk_iterator = pd.read_csv(
            file_path, 
            chunksize=self.batch_size,
            iterator=True
        )
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = []
            chunk_number = 0
            
            for chunk in chunk_iterator:
                chunk_number += 1
                future = executor.submit(
                    self._process_chunk, 
                    chunk, 
                    chunk_number
                )
                futures.append(future)
            
            # Wait for all chunks to complete
            results = [f.result() for f in futures]
        
        # Aggregate results
        total_imported = sum(r['imported'] for r in results)
        total_errors = sum(r['errors'] for r in results)
        
        return {
            'total_imported': total_imported,
            'total_errors': total_errors,
            'chunks_processed': chunk_number
        }
    
    def _process_chunk(self, df: pd.DataFrame, chunk_number: int) -> dict:
        """Process a single chunk"""
        conn = psycopg2.connect(**self.db_config)
        cursor = conn.cursor()
        
        imported = 0
        errors = 0
        
        try:
            # Prepare batch data
            products = []
            for _, row in df.iterrows():
                try:
                    product_data = self._transform_row(row)
                    products.append(product_data)
                except Exception as e:
                    errors += 1
                    logger.error(f"Row transform error: {e}")
            
            # Batch insert
            if products:
                columns = products[0].keys()
                query = f"""
                    INSERT INTO product_template ({', '.join(columns)})
                    VALUES ({', '.join(['%s'] * len(columns))})
                    ON CONFLICT (default_code) DO UPDATE SET
                    {', '.join([f"{col} = EXCLUDED.{col}" for col in columns if col != 'default_code'])}
                """
                
                execute_batch(cursor, query, [tuple(p.values()) for p in products])
                conn.commit()
                imported = len(products)
                
        except Exception as e:
            conn.rollback()
            logger.error(f"Chunk {chunk_number} error: {e}")
            errors += len(df)
        finally:
            cursor.close()
            conn.close()
        
        return {'imported': imported, 'errors': errors}
```

---

**Document End**
