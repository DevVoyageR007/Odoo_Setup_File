# Test Data Management Strategy
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-005-TDMS |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Lead / Data Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Test Data Requirements](#2-test-data-requirements)
3. [Test Data Categories](#3-test-data-categories)
4. [Data Generation Strategy](#4-data-generation-strategy)
5. [Data Masking and Privacy](#5-data-masking-and-privacy)
6. [Test Data Lifecycle](#6-test-data-lifecycle)
7. [Data Management Tools](#7-data-management-tools)

---

## 1. Introduction

### 1.1 Purpose

This document defines the strategy for managing test data throughout the Smart Distribution E-Commerce project lifecycle. It ensures that appropriate data is available for all testing activities while maintaining data privacy and consistency.

### 1.2 Scope

- Test data identification and classification
- Data generation methods (synthetic, masked production, manual)
- Data storage and versioning
- Data refresh and cleanup procedures
- Data privacy compliance

---

## 2. Test Data Requirements

### 2.1 Data Volume Requirements

| Test Type | Product Records | Customer Records | Order Records | Data Refresh |
|-----------|----------------|------------------|---------------|--------------|
| Unit Tests | 10-20 | 5-10 | 10-20 | Per test |
| Integration Tests | 50-100 | 50-100 | 100-200 | Daily |
| E2E Tests | 50-100 | 20-50 | 50-100 | Weekly |
| Performance Tests | 500+ | 10,000+ | 100,000+ | Per run |
| UAT | 190 (full catalog) | 100-200 | 500-1000 | Weekly |

### 2.2 Data Complexity Matrix

| Data Entity | Complexity | Dependencies | Generation Method |
|-------------|-----------|--------------|-------------------|
| Products | Medium | Categories, Suppliers | Factory + Fixtures |
| Customers | High | Orders, Addresses | Faker + Templates |
| Orders | High | Products, Customers, Payments | Scenario-based |
| Inventory | Medium | Products, Warehouses | Calculated |
| Payments | High | Orders, External APIs | Recorded + Mocked |
| Marketplace Data | High | Platform-specific formats | Platform mocks |

---

## 3. Test Data Categories

### 3.1 Static Reference Data

**Product Catalog:**
```json
{
  "reference_products": [
    {
      "sku": "NANNY-WIPES-80",
      "name": "Nannys Baby Wipes 80pcs",
      "category": "Baby Care",
      "price": 250.00,
      "cost": 180.00,
      "stock": 500,
      "weight": 0.5,
      "active": true
    },
    {
      "sku": "SC-ADULT-L",
      "name": "SmartCare Adult Diapers Large",
      "category": "Adult Care",
      "price": 450.00,
      "cost": 320.00,
      "stock": 200,
      "weight": 1.2,
      "active": true
    }
  ]
}
```

**Categories:**
- Baby Care (35% of SKUs)
- Adult Care (15% of SKUs)
- Household (25% of SKUs)
- Food & Beverage (15% of SKUs)
- Oral Care (8% of SKUs)
- Medical Supplies (2% of SKUs)

### 3.2 Dynamic Transactional Data

**Order Scenarios:**

| Scenario | Description | Data Pattern |
|----------|-------------|--------------|
| Single Item | One product, single quantity | 30% of orders |
| Multi-Item | 3-5 products | 40% of orders |
| Bulk Order | 10+ items, B2B | 10% of orders |
| Recurring | Reorder from history | 20% of orders |

### 3.3 Edge Case Data

```python
# Edge case test data definitions
EDGE_CASES = {
    "phone_numbers": [
        "+8801712345678",    # Standard format
        "01712345678",        # Without country code
        "8801712345678",      # Without plus
        "+880 1712 345 678",  # With spaces
        "017-1234-5678",      # With dashes
        "",                    # Empty
        "12345",              # Too short
        "abcdefghij",         # Non-numeric
    ],
    "order_amounts": [
        0.01,      # Minimum
        50.00,     # Small order
        500.00,    # Average order
        5000.00,   # Large order
        999999.99, # Maximum
    ],
    "stock_levels": [
        0,         # Out of stock
        1,         # Last item
        5,         # Low stock
        100,       # Normal stock
        9999,      # Maximum
    ]
}
```

---

## 4. Data Generation Strategy

### 4.1 Factory Pattern Implementation

```python
# tests/factories.py
import factory
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('en_BD')  # Bangladesh locale

class CustomerFactory(factory.Factory):
    class Meta:
        model = dict
    
    id = factory.Sequence(lambda n: n)
    name = factory.LazyAttribute(lambda x: fake.name())
    phone = factory.LazyAttribute(lambda x: f'+8801{fake.random_int(100000000, 999999999)}')
    email = factory.LazyAttribute(lambda x: fake.email())
    created_at = factory.LazyAttribute(lambda x: fake.date_time_this_year())
    
    @factory.post_generation
    def addresses(obj, create, extracted, **kwargs):
        if not create:
            return
        obj['addresses'] = [AddressFactory() for _ in range(fake.random_int(1, 3))]

class AddressFactory(factory.Factory):
    class Meta:
        model = dict
    
    type = factory.Iterator(['shipping', 'billing'])
    street = factory.LazyAttribute(lambda x: fake.street_address())
    area = factory.LazyAttribute(lambda x: fake.random_element([
        'Dhanmondi', 'Gulshan', 'Banani', 'Uttara', 'Mirpur'
    ]))
    city = factory.LazyAttribute(lambda x: fake.random_element([
        'Dhaka', 'Chittagong', 'Sylhet', 'Khulna', 'Rajshahi'
    ]))
    postal_code = factory.LazyAttribute(lambda x: fake.postcode())

class ProductFactory(factory.Factory):
    class Meta:
        model = dict
    
    id = factory.Sequence(lambda n: n)
    sku = factory.Sequence(lambda n: f'SKU-{n:05d}')
    name = factory.LazyAttribute(lambda x: f"{fake.company()} {fake.random_element(['Wipes', 'Diapers', 'Spray', 'Drink'])}")
    category_id = factory.LazyAttribute(lambda x: fake.random_int(1, 6))
    price = factory.LazyAttribute(lambda x: fake.random_int(50, 5000))
    cost = factory.LazyAttribute(lambda obj: int(obj.price * 0.7))
    stock_quantity = factory.LazyAttribute(lambda x: fake.random_int(0, 1000))
    weight = factory.LazyAttribute(lambda x: round(fake.random.uniform(0.1, 5.0), 2))
    active = True

class OrderFactory(factory.Factory):
    class Meta:
        model = dict
    
    id = factory.Sequence(lambda n: n)
    customer_id = factory.SubFactory(CustomerFactory)
    order_date = factory.LazyAttribute(lambda x: fake.date_time_this_month())
    status = factory.Iterator(['draft', 'confirmed', 'shipped', 'delivered', 'cancelled'])
    
    @factory.post_generation
    def items(obj, create, extracted, **kwargs):
        if not create:
            return
        num_items = fake.random_int(1, 5)
        obj['items'] = [OrderItemFactory(order_id=obj['id']) for _ in range(num_items)]
        obj['total_amount'] = sum(item['subtotal'] for item in obj['items'])
    
    @factory.post_generation
    def payment(obj, create, extracted, **kwargs):
        if not create:
            return
        obj['payment'] = PaymentFactory(order_id=obj['id'])

class OrderItemFactory(factory.Factory):
    class Meta:
        model = dict
    
    id = factory.Sequence(lambda n: n)
    product_id = factory.SubFactory(ProductFactory)
    quantity = factory.LazyAttribute(lambda x: fake.random_int(1, 10))
    unit_price = factory.LazyAttribute(lambda x: fake.random_int(50, 5000))
    subtotal = factory.LazyAttribute(lambda obj: obj.quantity * obj.unit_price)

class PaymentFactory(factory.Factory):
    class Meta:
        model = dict
    
    id = factory.Sequence(lambda n: n)
    method = factory.Iterator(['bkash', 'nagad', 'card', 'cod'])
    amount = factory.LazyAttribute(lambda x: fake.random_int(100, 10000))
    status = factory.Iterator(['pending', 'completed', 'failed', 'refunded'])
    transaction_id = factory.LazyAttribute(lambda x: fake.uuid4())
```

### 4.2 Scenario-Based Data Generation

```python
# tests/scenarios/order_scenarios.py

class OrderScenarioGenerator:
    """Generate realistic order scenarios for testing"""
    
    SCENARIOS = {
        'new_customer_small_order': {
            'customer_type': 'new',
            'items_count': (1, 2),
            'payment_method': ['bkash', 'cod'],
            'delivery_zone': 'inside_dhaka'
        },
        'returning_customer_bulk': {
            'customer_type': 'returning',
            'items_count': (5, 10),
            'payment_method': ['bkash', 'card'],
            'delivery_zone': 'inside_dhaka'
        },
        'vip_customer_express': {
            'customer_type': 'vip',
            'items_count': (3, 5),
            'payment_method': ['card'],
            'delivery_zone': 'inside_dhaka',
            'express_delivery': True
        },
        'outside_dhaka_cod': {
            'customer_type': 'new',
            'items_count': (2, 4),
            'payment_method': ['cod'],
            'delivery_zone': 'outside_dhaka'
        }
    }
    
    def generate(self, scenario_name, count=1):
        scenario = self.SCENARIOS[scenario_name]
        orders = []
        
        for _ in range(count):
            customer = self._generate_customer(scenario['customer_type'])
            items = self._generate_items(scenario['items_count'])
            
            order = {
                'customer': customer,
                'items': items,
                'payment_method': random.choice(scenario['payment_method']),
                'delivery_zone': scenario['delivery_zone'],
                'total': sum(item['subtotal'] for item in items)
            }
            orders.append(order)
        
        return orders
```

### 4.3 Performance Test Data

```python
# tests/performance/data_generator.py
import uuid
import random
from concurrent.futures import ThreadPoolExecutor

class PerformanceDataGenerator:
    """Generate large volume test data for performance testing"""
    
    def __init__(self):
        self.batch_size = 10000
    
    def generate_customers(self, count=100000):
        """Generate customer records in batches"""
        def generate_batch(start, size):
            return [
                {
                    'id': start + i,
                    'name': f'Customer {start + i}',
                    'phone': f'+8801{random.randint(100000000, 999999999)}',
                    'email': f'customer{start + i}@test.com',
                    'registration_date': self._random_date()
                }
                for i in range(size)
            ]
        
        customers = []
        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = []
            for i in range(0, count, self.batch_size):
                batch_size = min(self.batch_size, count - i)
                futures.append(executor.submit(generate_batch, i, batch_size))
            
            for future in futures:
                customers.extend(future.result())
        
        return customers
    
    def generate_orders(self, count=1000000, customers=None):
        """Generate order records with references"""
        orders = []
        
        for i in range(count):
            customer = random.choice(customers) if customers else None
            orders.append({
                'id': i + 1,
                'customer_id': customer['id'] if customer else random.randint(1, 100000),
                'order_date': self._random_date(),
                'total_amount': random.randint(100, 10000),
                'status': random.choice(['completed', 'pending', 'cancelled']),
                'items_count': random.randint(1, 10)
            })
        
        return orders
```

---

## 5. Data Masking and Privacy

### 5.1 PII Identification

| Data Element | Classification | Masking Rule |
|-------------|---------------|--------------|
| Customer Name | PII | Faker replacement |
| Phone Number | PII | Format-preserving fake |
| Email Address | PII | Domain substitution |
| Physical Address | PII | Random address |
| Payment Card | Sensitive | Tokenization |
| Transaction ID | Reference | Keep as-is |

### 5.2 Masking Implementation

```python
# utils/data_masking.py
import hashlib
import re
from faker import Faker

fake = Faker()

class DataMasker:
    """Mask sensitive data for test environments"""
    
    @staticmethod
    def mask_phone(phone: str) -> str:
        """Mask phone number while preserving format"""
        # Keep country code, randomize rest
        if phone.startswith('+880'):
            return f'+8801{fake.random_int(100000000, 999999999)}'
        elif phone.startswith('01'):
            return f'01{fake.random_int(100000000, 999999999)}'
        return phone
    
    @staticmethod
    def mask_email(email: str) -> str:
        """Mask email while preserving domain for testing"""
        username = fake.user_name()
        domain = email.split('@')[-1] if '@' in email else 'test.com'
        return f'{username}@{domain}'
    
    @staticmethod
    def mask_name(name: str) -> str:
        """Replace name with fake name"""
        return fake.name()
    
    @staticmethod
    def mask_address(address: str) -> str:
        """Generate fake address"""
        return f"{fake.building_number()} {fake.street_name()}, {fake.city()}"
    
    @staticmethod
    def tokenize_card(card_number: str) -> str:
        """Tokenize credit card number"""
        # Keep last 4 digits, hash rest
        if len(card_number) >= 4:
            last4 = card_number[-4:]
            token = hashlib.sha256(card_number[:-4].encode()).hexdigest()[:12]
            return f"{token}...{last4}"
        return "TOKENIZED"
    
    @classmethod
    def mask_record(cls, record: dict, fields: list) -> dict:
        """Mask specified fields in a record"""
        masked = record.copy()
        
        field_maskers = {
            'phone': cls.mask_phone,
            'email': cls.mask_email,
            'name': cls.mask_name,
            'address': cls.mask_address,
            'card_number': cls.tokenize_card
        }
        
        for field in fields:
            if field in masked and field in field_maskers:
                masked[field] = field_maskers[field](masked[field])
        
        return masked
```

### 5.3 Data Sanitization Pipeline

```python
# scripts/sanitize_production_data.py

def sanitize_production_dump(input_file: str, output_file: str):
    """
    Sanitize production database dump for test environment use
    """
    masker = DataMasker()
    
    # Fields to mask per table
    masking_rules = {
        'res_partner': ['name', 'phone', 'email', 'street', 'street2'],
        'res_users': ['login', 'password'],
        'payment_transaction': ['card_number', 'card_holder'],
        'sale_order': ['client_order_ref']  # May contain customer info
    }
    
    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            # Parse SQL INSERT statements
            for table, fields in masking_rules.items():
                if f"INSERT INTO {table}" in line:
                    line = mask_sql_insert(line, table, fields, masker)
            
            outfile.write(line)

def mask_sql_insert(line: str, table: str, fields: list, masker: DataMasker) -> str:
    """Mask sensitive data in SQL INSERT statement"""
    # Implementation depends on SQL parsing
    # This is a simplified example
    return line  # Actual implementation would parse and mask
```

---

## 6. Test Data Lifecycle

### 6.1 Data States

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Create    │───►│   Use       │───►│  Refresh    │───►│   Archive   │
│  (Generate) │    │  (Execute)  │    │  (Update)   │    │  (Store)    │
└─────────────┘    └─────────────┘    └─────────────┘    └──────┬──────┘
                                                                 │
                                                                 ▼
                                                          ┌─────────────┐
                                                          │   Purge     │
                                                          │  (Delete)   │
                                                          └─────────────┘
```

### 6.2 Refresh Schedule

| Environment | Data Source | Refresh Frequency | Retention |
|-------------|-------------|-------------------|-----------|
| Local/Dev | Generated | Per test run | Ephemeral |
| CI/CD | Fixtures | Per build | Ephemeral |
| Test/SIT | Masked prod | Weekly | 7 days |
| Staging | Masked prod | Weekly | 30 days |
| Performance | Generated | Per test | Ephemeral |
| UAT | Production-like | Weekly | Until UAT complete |

### 6.3 Data Cleanup Procedures

```bash
#!/bin/bash
# scripts/cleanup-test-data.sh

ENVIRONMENT=$1

case $ENVIRONMENT in
  "local")
    # Clean local test databases
    docker-compose -f docker-compose.test.yml down -v
    echo "Local test data cleaned"
    ;;
    
  "test")
    # Clean test environment
    psql -h $TEST_DB_HOST -U $TEST_DB_USER -d $TEST_DB_NAME <<EOF
      -- Truncate transaction tables
      TRUNCATE sale_order, sale_order_line, payment_transaction, 
                 stock_picking, account_move;
      
      -- Reset sequences
      ALTER SEQUENCE sale_order_id_seq RESTART WITH 1000000;
EOF
    echo "Test environment data cleaned"
    ;;
    
  "staging")
    # Soft delete or archive
    psql -h $STAGING_DB_HOST -U $STAGING_DB_USER -d $STAGING_DB_NAME <<EOF
      -- Archive old orders
      INSERT INTO archived_orders SELECT * FROM sale_order 
      WHERE create_date < NOW() - INTERVAL '30 days';
      
      -- Delete from main table
      DELETE FROM sale_order 
      WHERE create_date < NOW() - INTERVAL '30 days';
EOF
    echo "Staging environment data archived"
    ;;
esac
```

---

## 7. Data Management Tools

### 7.1 Tool Stack

| Purpose | Tool | Usage |
|---------|------|-------|
| Data Generation | factory_boy, Faker | Synthetic data creation |
| Data Masking | Custom + Faker | PII anonymization |
| Data Versioning | Git LFS | Large dataset storage |
| Data Validation | Great Expectations | Quality checks |
| Data Migration | Alembic | Schema changes |
| Data Seeding | Django fixtures, SQL | Initial data load |

### 7.2 Data Validation

```python
# tests/validators/data_quality.py
import great_expectations as gx

def validate_customer_data(dataset):
    """Validate customer data quality"""
    
    # Phone number format
    dataset.expect_column_values_to_match_regex(
        column='phone',
        regex=r'^\+?8801[0-9]{8,9}$'
    )
    
    # Email format
    dataset.expect_column_values_to_match_regex(
        column='email',
        regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    )
    
    # No null names
    dataset.expect_column_values_to_not_be_null('name')
    
    # Unique phone numbers
    dataset.expect_column_values_to_be_unique('phone')
    
    return dataset.validate()
```

---

**End of Test Data Management Strategy Document**
