# Data Validation Rules

**Document ID:** DB-013  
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
| 1.0 | Feb 8, 2026 | DB Team | Complete Rules | Pending |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Validation Framework](#2-validation-framework)
3. [Product Data Validation](#3-product-data-validation)
4. [Order Data Validation](#4-order-data-validation)
5. [Customer Data Validation](#5-customer-data-validation)
6. [Inventory Data Validation](#6-inventory-data-validation)
7. [Custom Validation Rules](#7-custom-validation-rules)
8. [Validation Implementation](#8-validation-implementation)

---

## 1. Executive Summary

### 1.1 Purpose
This document defines comprehensive data validation rules for the Smart Distribution E-Commerce platform to ensure data integrity, consistency, and compliance across all database entities.

### 1.2 Validation Levels

| Level | Scope | Responsibility | Timing |
|-------|-------|---------------|--------|
| Application | Business rules | Application layer | Pre-submission |
| Database | Constraints | Database | Insert/Update |
| API | External integration | API Gateway | Request validation |
| ETL | Data migration | ETL Pipeline | Data loading |

---

## 2. Validation Framework

### 2.1 Validation Rule Structure

```sql
-- Central validation rules table
CREATE TABLE validation_rules (
    id SERIAL PRIMARY KEY,
    rule_code VARCHAR(20) UNIQUE NOT NULL,
    entity_type VARCHAR(50) NOT NULL,
    field_name VARCHAR(100),
    rule_type VARCHAR(50) NOT NULL,
    rule_config JSONB NOT NULL,
    error_message VARCHAR(255) NOT NULL,
    error_code VARCHAR(20),
    severity VARCHAR(20) DEFAULT 'error', -- error, warning, info
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Validation log table
CREATE TABLE validation_log (
    id SERIAL PRIMARY KEY,
    entity_type VARCHAR(50) NOT NULL,
    entity_id INTEGER,
    rule_code VARCHAR(20) REFERENCES validation_rules(rule_code),
    field_name VARCHAR(100),
    field_value TEXT,
    error_message TEXT,
    severity VARCHAR(20),
    validated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    validated_by VARCHAR(100)
);
```

### 2.2 Rule Types

```sql
-- Insert validation rules
INSERT INTO validation_rules (rule_code, entity_type, field_name, rule_type, rule_config, error_message, error_code, severity) VALUES
-- Required field validation
('PROD-001', 'product', 'name', 'required', '{}', 'Product name is required', 'VAL-001', 'error'),
('PROD-002', 'product', 'default_code', 'required', '{}', 'Product SKU is required', 'VAL-001', 'error'),

-- Length validation
('PROD-003', 'product', 'name', 'length', '{"min": 3, "max": 500}', 'Product name must be 3-500 characters', 'VAL-002', 'error'),
('PROD-004', 'product', 'default_code', 'length', '{"min": 3, "max": 50}', 'SKU must be 3-50 characters', 'VAL-002', 'error'),

-- Pattern validation
('PROD-005', 'product', 'default_code', 'pattern', '{"regex": "^[A-Z0-9\\-]+$"}', 'SKU must contain only uppercase letters, numbers, and hyphens', 'VAL-003', 'error'),
('PROD-006', 'product', 'barcode', 'pattern', '{"regex": "^[0-9]{8,13}$"}', 'Barcode must be 8-13 digits', 'VAL-003', 'error'),

-- Range validation
('PROD-007', 'product', 'list_price', 'range', '{"min": 0.01, "max": 1000000}', 'Price must be between 0.01 and 1,000,000', 'VAL-004', 'error'),
('PROD-008', 'product', 'standard_price', 'range', '{"min": 0, "max": 1000000}', 'Cost price must be between 0 and 1,000,000', 'VAL-004', 'error'),

-- Uniqueness validation
('PROD-009', 'product', 'default_code', 'unique', '{"case_sensitive": false}', 'SKU must be unique', 'VAL-005', 'error'),
('PROD-010', 'product', 'barcode', 'unique', '{}', 'Barcode must be unique', 'VAL-005', 'error'),

-- Cross-field validation
('PROD-011', 'product', 'standard_price', 'less_than', '{"field": "list_price"}', 'Cost price cannot exceed selling price', 'VAL-006', 'error'),

-- Reference validation
('PROD-012', 'product', 'categ_id', 'reference', '{"table": "product_category", "column": "id"}', 'Invalid category', 'VAL-007', 'error'),

-- Customer validation rules
('CUST-001', 'customer', 'name', 'required', '{}', 'Customer name is required', 'VAL-001', 'error'),
('CUST-002', 'customer', 'phone', 'required_if', '{"field": "email", "condition": "null"}', 'Either phone or email is required', 'VAL-001', 'error'),
('CUST-003', 'customer', 'phone', 'pattern', '{"regex": "^\\+88[0-9]{11}$"}', 'Phone must be in format +8801XXXXXXXXX', 'VAL-003', 'error'),
('CUST-004', 'customer', 'email', 'pattern', '{"regex": "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$"}', 'Invalid email format', 'VAL-003', 'warning'),

-- Order validation rules
('ORD-001', 'order', 'customer_phone', 'required', '{}', 'Customer phone is required', 'VAL-001', 'error'),
('ORD-002', 'order', 'total_amount', 'range', '{"min": 0.01}', 'Order total must be greater than 0', 'VAL-004', 'error'),
('ORD-003', 'order', 'channel_id', 'reference', '{"table": "ecommerce_channel"}', 'Invalid channel', 'VAL-007', 'error'),

-- Inventory validation
('INV-001', 'inventory', 'quantity', 'range', '{"min": 0}', 'Quantity cannot be negative', 'VAL-004', 'error'),
('INV-002', 'inventory', 'reserved_quantity', 'less_than_equal', '{"field": "quantity"}', 'Reserved quantity cannot exceed available quantity', 'VAL-006', 'error');
```

---

## 3. Product Data Validation

### 3.1 Product Validation Matrix

| Field | Required | Type | Validation Rules |
|-------|----------|------|------------------|
| name | Yes | String | 3-500 chars, no special chars |
| default_code | Yes | String | 3-50 chars, uppercase, unique |
| categ_id | Yes | Integer | Valid category reference |
| list_price | Yes | Decimal | > 0, < 1,000,000 |
| standard_price | Yes | Decimal | ≥ 0, < 1,000,000, ≤ list_price |
| barcode | No | String | 8-13 digits, unique |
| weight | No | Decimal | ≥ 0, < 1000 |
| qty_available | No | Integer | ≥ 0 |

### 3.2 Product Validation Functions

```sql
-- Comprehensive product validation
CREATE OR REPLACE FUNCTION validate_product(
    p_name VARCHAR,
    p_default_code VARCHAR,
    p_categ_id INTEGER,
    p_list_price NUMERIC,
    p_standard_price NUMERIC,
    p_barcode VARCHAR DEFAULT NULL,
    p_weight NUMERIC DEFAULT NULL,
    p_product_id INTEGER DEFAULT NULL
)
RETURNS TABLE (
    is_valid BOOLEAN,
    errors JSONB
) AS $$
DECLARE
    v_errors JSONB := '[]'::JSONB;
BEGIN
    -- Name validation
    IF p_name IS NULL OR trim(p_name) = '' THEN
        v_errors := v_errors || '{"field": "name", "code": "PROD-001", "message": "Product name is required"}'::JSONB;
    ELSIF length(trim(p_name)) < 3 THEN
        v_errors := v_errors || '{"field": "name", "code": "PROD-003", "message": "Product name must be at least 3 characters"}'::JSONB;
    ELSIF length(trim(p_name)) > 500 THEN
        v_errors := v_errors || '{"field": "name", "code": "PROD-003", "message": "Product name cannot exceed 500 characters"}'::JSONB;
    END IF;
    
    -- SKU validation
    IF p_default_code IS NULL OR trim(p_default_code) = '' THEN
        v_errors := v_errors || '{"field": "default_code", "code": "PROD-002", "message": "SKU is required"}'::JSONB;
    ELSIF length(trim(p_default_code)) < 3 THEN
        v_errors := v_errors || '{"field": "default_code", "code": "PROD-004", "message": "SKU must be at least 3 characters"}'::JSONB;
    ELSIF NOT (trim(p_default_code) ~ '^[A-Z0-9\-]+$') THEN
        v_errors := v_errors || '{"field": "default_code", "code": "PROD-005", "message": "SKU must contain only uppercase letters, numbers, and hyphens"}'::JSONB;
    ELSIF EXISTS (
        SELECT 1 FROM product_template 
        WHERE upper(trim(default_code)) = upper(trim(p_default_code))
        AND id IS DISTINCT FROM p_product_id
        AND active = TRUE
    ) THEN
        v_errors := v_errors || '{"field": "default_code", "code": "PROD-009", "message": "SKU already exists"}'::JSONB;
    END IF;
    
    -- Category validation
    IF p_categ_id IS NULL THEN
        v_errors := v_errors || '{"field": "categ_id", "code": "PROD-012", "message": "Category is required"}'::JSONB;
    ELSIF NOT EXISTS (SELECT 1 FROM product_category WHERE id = p_categ_id) THEN
        v_errors := v_errors || '{"field": "categ_id", "code": "PROD-012", "message": "Invalid category"}'::JSONB;
    END IF;
    
    -- Price validation
    IF p_list_price IS NULL OR p_list_price <= 0 THEN
        v_errors := v_errors || '{"field": "list_price", "code": "PROD-007", "message": "Price must be greater than 0"}'::JSONB;
    ELSIF p_list_price > 1000000 THEN
        v_errors := v_errors || '{"field": "list_price", "code": "PROD-007", "message": "Price cannot exceed 1,000,000"}'::JSONB;
    END IF;
    
    IF p_standard_price IS NULL OR p_standard_price < 0 THEN
        v_errors := v_errors || '{"field": "standard_price", "code": "PROD-008", "message": "Cost price cannot be negative"}'::JSONB;
    ELSIF p_standard_price > COALESCE(p_list_price, 0) THEN
        v_errors := v_errors || '{"field": "standard_price", "code": "PROD-011", "message": "Cost price cannot exceed selling price"}'::JSONB;
    END IF;
    
    -- Barcode validation
    IF p_barcode IS NOT NULL AND p_barcode != '' THEN
        IF NOT (p_barcode ~ '^[0-9]{8,13}$') THEN
            v_errors := v_errors || '{"field": "barcode", "code": "PROD-006", "message": "Barcode must be 8-13 digits"}'::JSONB;
        ELSIF EXISTS (
            SELECT 1 FROM product_template 
            WHERE barcode = p_barcode 
            AND id IS DISTINCT FROM p_product_id
            AND active = TRUE
        ) THEN
            v_errors := v_errors || '{"field": "barcode", "code": "PROD-010", "message": "Barcode already exists"}'::JSONB;
        END IF;
    END IF;
    
    -- Weight validation
    IF p_weight IS NOT NULL AND (p_weight < 0 OR p_weight > 1000) THEN
        v_errors := v_errors || '{"field": "weight", "code": "VAL-004", "message": "Weight must be between 0 and 1000 kg"}'::JSONB;
    END IF;
    
    RETURN QUERY SELECT 
        jsonb_array_length(v_errors) = 0,
        v_errors;
END;
$$ LANGUAGE plpgsql;
```

---

## 4. Order Data Validation

### 4.1 Order Validation Matrix

| Field | Required | Type | Validation Rules |
|-------|----------|------|------------------|
| customer_name | Yes | String | 2-200 chars |
| customer_phone | Yes | String | Valid BD format |
| customer_email | No | String | Valid email format |
| delivery_address | Yes | String | 10-500 chars |
| delivery_city | Yes | String | Valid city name |
| total_amount | Yes | Decimal | > 0 |
| channel_id | Yes | Integer | Valid channel |

### 4.2 Order Validation Functions

```sql
-- Order validation function
CREATE OR REPLACE FUNCTION validate_order(
    p_customer_name VARCHAR,
    p_customer_phone VARCHAR,
    p_customer_email VARCHAR,
    p_delivery_address TEXT,
    p_delivery_city VARCHAR,
    p_total_amount NUMERIC,
    p_channel_id INTEGER,
    p_order_lines JSONB DEFAULT NULL
)
RETURNS TABLE (
    is_valid BOOLEAN,
    errors JSONB
) AS $$
DECLARE
    v_errors JSONB := '[]'::JSONB;
    v_line_count INTEGER;
    v_line_total NUMERIC;
BEGIN
    -- Customer name validation
    IF p_customer_name IS NULL OR trim(p_customer_name) = '' THEN
        v_errors := v_errors || '{"field": "customer_name", "message": "Customer name is required"}'::JSONB;
    ELSIF length(trim(p_customer_name)) < 2 THEN
        v_errors := v_errors || '{"field": "customer_name", "message": "Name must be at least 2 characters"}'::JSONB;
    END IF;
    
    -- Phone validation
    IF p_customer_phone IS NULL OR trim(p_customer_phone) = '' THEN
        v_errors := v_errors || '{"field": "customer_phone", "message": "Phone is required"}'::JSONB;
    ELSIF NOT (p_customer_phone ~ '^\+88[0-9]{11}$') THEN
        v_errors := v_errors || '{"field": "customer_phone", "message": "Invalid phone format. Use: +8801XXXXXXXXX"}'::JSONB;
    END IF;
    
    -- Email validation (if provided)
    IF p_customer_email IS NOT NULL AND p_customer_email != '' THEN
        IF NOT (p_customer_email ~ '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$') THEN
            v_errors := v_errors || '{"field": "customer_email", "message": "Invalid email format"}'::JSONB;
        END IF;
    END IF;
    
    -- Address validation
    IF p_delivery_address IS NULL OR trim(p_delivery_address) = '' THEN
        v_errors := v_errors || '{"field": "delivery_address", "message": "Delivery address is required"}'::JSONB;
    ELSIF length(trim(p_delivery_address)) < 10 THEN
        v_errors := v_errors || '{"field": "delivery_address", "message": "Address must be at least 10 characters"}'::JSONB;
    END IF;
    
    -- City validation
    IF p_delivery_city IS NULL OR trim(p_delivery_city) = '' THEN
        v_errors := v_errors || '{"field": "delivery_city", "message": "City is required"}'::JSONB;
    END IF;
    
    -- Total amount validation
    IF p_total_amount IS NULL OR p_total_amount <= 0 THEN
        v_errors := v_errors || '{"field": "total_amount", "message": "Order total must be greater than 0"}'::JSONB;
    END IF;
    
    -- Channel validation
    IF p_channel_id IS NULL THEN
        v_errors := v_errors || '{"field": "channel_id", "message": "Channel is required"}'::JSONB;
    ELSIF NOT EXISTS (SELECT 1 FROM ecommerce_channel WHERE id = p_channel_id AND is_active = TRUE) THEN
        v_errors := v_errors || '{"field": "channel_id", "message": "Invalid or inactive channel"}'::JSONB;
    END IF;
    
    -- Order lines validation
    IF p_order_lines IS NOT NULL THEN
        v_line_count := jsonb_array_length(p_order_lines);
        
        IF v_line_count = 0 THEN
            v_errors := v_errors || '{"field": "order_lines", "message": "Order must have at least one item"}'::JSONB;
        ELSE
            -- Validate each line
            SELECT COALESCE(SUM((line->>'line_total')::NUMERIC), 0)
            INTO v_line_total
            FROM jsonb_array_elements(p_order_lines) AS line;
            
            IF abs(v_line_total - p_total_amount) > 0.01 THEN
                v_errors := v_errors || jsonb_build_object(
                    'field', 'total_amount',
                    'message', format('Order total (%s) does not match sum of line items (%s)', p_total_amount, v_line_total)
                );
            END IF;
        END IF;
    END IF;
    
    RETURN QUERY SELECT 
        jsonb_array_length(v_errors) = 0,
        v_errors;
END;
$$ LANGUAGE plpgsql;
```

---

## 5. Customer Data Validation

### 5.1 Customer Validation Matrix

| Field | Required | Type | Validation Rules |
|-------|----------|------|------------------|
| name | Yes | String | 2-200 chars |
| phone | Conditional | String | Valid BD format or NULL |
| email | Conditional | String | Valid email or NULL |
| street | Yes | String | 5-200 chars |
| city | Yes | String | Valid city |
| postal_code | No | String | 4 digits or NULL |

### 5.2 Customer Validation Functions

```sql
-- Customer validation with phone/email requirement
CREATE OR REPLACE FUNCTION validate_customer(
    p_name VARCHAR,
    p_phone VARCHAR,
    p_email VARCHAR,
    p_street VARCHAR,
    p_city VARCHAR,
    p_postal_code VARCHAR DEFAULT NULL
)
RETURNS TABLE (
    is_valid BOOLEAN,
    errors JSONB
) AS $$
DECLARE
    v_errors JSONB := '[]'::JSONB;
BEGIN
    -- Name validation
    IF p_name IS NULL OR trim(p_name) = '' THEN
        v_errors := v_errors || '{"field": "name", "message": "Name is required"}'::JSONB;
    ELSIF length(trim(p_name)) < 2 THEN
        v_errors := v_errors || '{"field": "name", "message": "Name must be at least 2 characters"}'::JSONB;
    END IF;
    
    -- Phone or email required
    IF (p_phone IS NULL OR p_phone = '') AND (p_email IS NULL OR p_email = '') THEN
        v_errors := v_errors || '{"field": "contact", "message": "Either phone or email is required"}'::JSONB;
    END IF;
    
    -- Phone validation
    IF p_phone IS NOT NULL AND p_phone != '' THEN
        IF NOT (p_phone ~ '^\+88[0-9]{11}$') THEN
            v_errors := v_errors || '{"field": "phone", "message": "Invalid phone format. Use: +8801XXXXXXXXX"}'::JSONB;
        END IF;
    END IF;
    
    -- Email validation
    IF p_email IS NOT NULL AND p_email != '' THEN
        IF NOT (p_email ~ '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$') THEN
            v_errors := v_errors || '{"field": "email", "message": "Invalid email format"}'::JSONB;
        END IF;
    END IF;
    
    -- Address validation
    IF p_street IS NULL OR trim(p_street) = '' THEN
        v_errors := v_errors || '{"field": "street", "message": "Street address is required"}'::JSONB;
    ELSIF length(trim(p_street)) < 5 THEN
        v_errors := v_errors || '{"field": "street", "message": "Street must be at least 5 characters"}'::JSONB;
    END IF;
    
    -- City validation
    IF p_city IS NULL OR trim(p_city) = '' THEN
        v_errors := v_errors || '{"field": "city", "message": "City is required"}'::JSONB;
    END IF;
    
    -- Postal code validation
    IF p_postal_code IS NOT NULL AND p_postal_code != '' THEN
        IF NOT (p_postal_code ~ '^[0-9]{4}$') THEN
            v_errors := v_errors || '{"field": "postal_code", "message": "Postal code must be 4 digits"}'::JSONB;
        END IF;
    END IF;
    
    RETURN QUERY SELECT 
        jsonb_array_length(v_errors) = 0,
        v_errors;
END;
$$ LANGUAGE plpgsql;
```

---

## 6. Inventory Data Validation

### 6.1 Stock Validation Rules

```sql
-- Stock quantity validation trigger
CREATE OR REPLACE FUNCTION validate_stock_quantity()
RETURNS TRIGGER AS $$
BEGIN
    -- Ensure quantity is not negative
    IF NEW.quantity < 0 THEN
        RAISE EXCEPTION 'VAL-INV-001: Stock quantity cannot be negative';
    END IF;
    
    -- Ensure reserved quantity doesn't exceed available
    IF NEW.reserved_quantity > NEW.quantity THEN
        RAISE EXCEPTION 'VAL-INV-002: Reserved quantity (%) cannot exceed available quantity (%)', 
            NEW.reserved_quantity, NEW.quantity;
    END IF;
    
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_validate_stock
    BEFORE INSERT OR UPDATE ON stock_quant
    FOR EACH ROW
    EXECUTE FUNCTION validate_stock_quantity();

-- Inventory adjustment validation
CREATE OR REPLACE FUNCTION validate_inventory_adjustment(
    p_product_id INTEGER,
    p_warehouse_id INTEGER,
    p_adjustment_qty NUMERIC,
    p_reason VARCHAR
)
RETURNS BOOLEAN AS $$
DECLARE
    v_current_qty NUMERIC;
    v_new_qty NUMERIC;
BEGIN
    -- Get current quantity
    SELECT COALESCE(SUM(quantity), 0) INTO v_current_qty
    FROM stock_quant
    WHERE product_id = p_product_id AND warehouse_id = p_warehouse_id;
    
    v_new_qty := v_current_qty + p_adjustment_qty;
    
    -- Validate adjustment won't make negative
    IF v_new_qty < 0 THEN
        RAISE EXCEPTION 'VAL-INV-003: Adjustment would result in negative stock (current: %, adjustment: %)', 
            v_current_qty, p_adjustment_qty;
    END IF;
    
    -- Validate reason provided for negative adjustment
    IF p_adjustment_qty < 0 AND (p_reason IS NULL OR p_reason = '') THEN
        RAISE EXCEPTION 'VAL-INV-004: Reason is required for negative adjustments';
    END IF;
    
    RETURN TRUE;
END;
$$ LANGUAGE plpgsql;
```

---

## 7. Custom Validation Rules

### 7.1 Bangladesh-Specific Validations

```sql
-- Validate Bangladesh phone number
CREATE OR REPLACE FUNCTION is_valid_bd_phone(p_phone TEXT)
RETURNS BOOLEAN AS $$
BEGIN
    RETURN p_phone ~ '^\+88[0-9]{11}$';
END;
$$ LANGUAGE plpgsql IMMUTABLE;

-- Validate Bangladesh postal code
CREATE OR REPLACE FUNCTION is_valid_bd_postal_code(p_code TEXT)
RETURNS BOOLEAN AS $$
BEGIN
    RETURN p_code ~ '^[0-9]{4}$';
END;
$$ LANGUAGE plpgsql IMMUTABLE;

-- Validate delivery zone
CREATE OR REPLACE FUNCTION is_valid_delivery_zone(p_city VARCHAR, p_zone VARCHAR)
RETURNS BOOLEAN AS $$
BEGIN
    RETURN EXISTS (
        SELECT 1 FROM ecommerce_delivery_zone
        WHERE name = p_city OR p_zone = ANY(areas)
    );
END;
$$ LANGUAGE plpgsql;

-- Validate NID/BIN format
CREATE OR REPLACE FUNCTION is_valid_bd_nid(p_nid TEXT)
RETURNS BOOLEAN AS $$
BEGIN
    -- NID can be 10, 13, or 17 digits
    RETURN p_nid ~ '^[0-9]{10}$' OR p_nid ~ '^[0-9]{13}$' OR p_nid ~ '^[0-9]{17}$';
END;
$$ LANGUAGE plpgsql IMMUTABLE;
```

### 7.2 Business Logic Validation

```sql
-- Validate minimum order amount for COD
CREATE OR REPLACE FUNCTION validate_cod_order(
    p_amount NUMERIC,
    p_customer_id INTEGER
)
RETURNS BOOLEAN AS $$
DECLARE
    v_max_cod NUMERIC;
    v_customer_tier VARCHAR;
BEGIN
    -- Get COD limit from settings
    SELECT value::NUMERIC INTO v_max_cod
    FROM ecommerce_system_parameter
    WHERE key = 'order.cod.max_amount';
    
    v_max_cod := COALESCE(v_max_cod, 10000);
    
    -- Check customer tier for higher limits
    SELECT customer_tier INTO v_customer_tier
    FROM md_customer_master
    WHERE partner_id = p_customer_id;
    
    IF v_customer_tier = 'vip' THEN
        v_max_cod := v_max_cod * 2;  -- VIP gets 2x limit
    END IF;
    
    IF p_amount > v_max_cod THEN
        RAISE EXCEPTION 'VAL-BIZ-001: COD not available for orders above % BDT', v_max_cod;
    END IF;
    
    RETURN TRUE;
END;
$$ LANGUAGE plpgsql;

-- Validate product can be sold
CREATE OR REPLACE FUNCTION validate_product_saleable(p_product_id INTEGER)
RETURNS BOOLEAN AS $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM product_template
        WHERE id = p_product_id
        AND active = TRUE
        AND sale_ok = TRUE
        AND website_published = TRUE
    ) THEN
        RAISE EXCEPTION 'VAL-BIZ-002: Product is not available for sale';
    END IF;
    
    RETURN TRUE;
END;
$$ LANGUAGE plpgsql;
```

---

## 8. Validation Implementation

### 8.1 Application-Level Validation

```python
# validators.py
from typing import Any, Dict, List, Tuple
import re

class DataValidator:
    def __init__(self):
        self.errors = []
    
    def required(self, value: Any, field_name: str) -> bool:
        """Validate field is not empty"""
        if value is None or (isinstance(value, str) and value.strip() == ''):
            self.errors.append(f"{field_name}: Required field is empty")
            return False
        return True
    
    def length(self, value: str, field_name: str, min_len: int = None, max_len: int = None) -> bool:
        """Validate string length"""
        if value is None:
            return True
        
        str_len = len(str(value))
        if min_len and str_len < min_len:
            self.errors.append(f"{field_name}: Must be at least {min_len} characters")
            return False
        if max_len and str_len > max_len:
            self.errors.append(f"{field_name}: Cannot exceed {max_len} characters")
            return False
        return True
    
    def pattern(self, value: str, field_name: str, regex: str, message: str = None) -> bool:
        """Validate against regex pattern"""
        if value is None or value == '':
            return True
        
        if not re.match(regex, str(value)):
            self.errors.append(message or f"{field_name}: Invalid format")
            return False
        return True
    
    def range_value(self, value: float, field_name: str, min_val: float = None, max_val: float = None) -> bool:
        """Validate numeric range"""
        if value is None:
            return True
        
        if min_val is not None and value < min_val:
            self.errors.append(f"{field_name}: Must be at least {min_val}")
            return False
        if max_val is not None and value > max_val:
            self.errors.append(f"{field_name}: Cannot exceed {max_val}")
            return False
        return True
    
    def bd_phone(self, value: str, field_name: str = 'phone') -> bool:
        """Validate Bangladesh phone number"""
        if value is None or value == '':
            return True
        
        pattern = r'^\+88[0-9]{11}$'
        return self.pattern(
            value, field_name, pattern,
            f"{field_name}: Must be in format +8801XXXXXXXXX"
        )
    
    def email(self, value: str, field_name: str = 'email') -> bool:
        """Validate email format"""
        if value is None or value == '':
            return True
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return self.pattern(value, field_name, pattern, f"{field_name}: Invalid email format")
    
    def is_valid(self) -> bool:
        """Check if all validations passed"""
        return len(self.errors) == 0
    
    def get_errors(self) -> List[str]:
        """Get all validation errors"""
        return self.errors

# Usage example
def validate_product_data(data: Dict) -> Tuple[bool, List[str]]:
    validator = DataValidator()
    
    validator.required(data.get('name'), 'name')
    validator.length(data.get('name'), 'name', min_len=3, max_len=500)
    
    validator.required(data.get('sku'), 'sku')
    validator.length(data.get('sku'), 'sku', min_len=3, max_len=50)
    validator.pattern(data.get('sku'), 'sku', r'^[A-Z0-9\-]+$', 'SKU must be uppercase alphanumeric')
    
    validator.range_value(data.get('price'), 'price', min_val=0.01, max_val=1000000)
    validator.range_value(data.get('cost'), 'cost', min_val=0, max_val=1000000)
    
    if data.get('cost', 0) > data.get('price', 0):
        validator.errors.append('cost: Cannot exceed selling price')
    
    return validator.is_valid(), validator.get_errors()
```

### 8.2 Batch Validation

```sql
-- Batch validate products before import
CREATE OR REPLACE FUNCTION batch_validate_products(
    p_products JSONB
)
RETURNS TABLE (
    row_number INTEGER,
    sku VARCHAR,
    is_valid BOOLEAN,
    errors JSONB
) AS $$
DECLARE
    v_product JSONB;
    v_row INTEGER := 0;
    v_validation_result RECORD;
BEGIN
    FOR v_product IN SELECT * FROM jsonb_array_elements(p_products)
    LOOP
        v_row := v_row + 1;
        
        SELECT * INTO v_validation_result FROM validate_product(
            v_product->>'name',
            v_product->>'sku',
            (v_product->>'categ_id')::INTEGER,
            (v_product->>'list_price')::NUMERIC,
            (v_product->>'standard_price')::NUMERIC,
            v_product->>'barcode',
            (v_product->>'weight')::NUMERIC,
            (v_product->>'id')::INTEGER
        );
        
        row_number := v_row;
        sku := v_product->>'sku';
        is_valid := v_validation_result.is_valid;
        errors := v_validation_result.errors;
        
        RETURN NEXT;
    END LOOP;
END;
$$ LANGUAGE plpgsql;

-- Usage:
-- SELECT * FROM batch_validate_products('[{"name": "Test", "sku": "TEST-001", ...}, {...}]'::JSONB);
```

---

**Document End**
