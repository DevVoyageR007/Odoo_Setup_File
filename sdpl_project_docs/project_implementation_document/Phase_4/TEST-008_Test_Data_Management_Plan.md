# TEST-008: Test Data Management Plan

## Smart Distribution ERP Implementation

---

**Document Information**

| Field | Value |
|-------|-------|
| **Document ID** | TEST-008 |
| **Version** | 1.0 |
| **Status** | Draft |
| **Author** | QA Lead / Technical Team |
| **Date** | February 2026 |
| **Review Date** | March 2026 |

---

## 1. Executive Summary

### 1.1 Purpose

This Test Data Management Plan (TDMP) defines the strategy, procedures, and tools for creating, maintaining, and securing test data for the Smart Distribution ERP Implementation project. Proper test data management ensures comprehensive testing coverage, data privacy compliance, and efficient test execution across all project phases.

### 1.2 Importance of Test Data Management

| Aspect | Impact | Risk of Poor Management |
|--------|--------|------------------------|
| **Test Coverage** | Ensures all scenarios are tested | Missing edge cases, production defects |
| **Data Privacy** | Protects sensitive information | Regulatory violations, data breaches |
| **Test Efficiency** | Enables automated and repeatable tests | Manual data setup delays, inconsistent results |
| **Defect Detection** | Realistic data reveals real issues | False positives/negatives in testing |
| **Compliance** | Meets audit and regulatory requirements | Failed audits, legal penalties |

### 1.3 Management Approach

The Smart Distribution ERP test data management follows these core principles:

1. **Synthetic Data First**: Generate realistic but artificial data using automated scripts
2. **Privacy by Design**: No production PII in test environments
3. **Version Control**: Test data sets are versioned alongside code
4. **Self-Service**: Developers and QA can regenerate test data independently
5. **Environment Isolation**: Each environment has its own data set

---

## 2. Test Data Requirements by Category

### 2.1 Master Data

Master data forms the foundation for all transactional testing:

| Data Entity | Count | Key Attributes | Refresh Frequency |
|-------------|-------|----------------|-------------------|
| **Customers** | 150 | Names, addresses, credit limits, payment terms | Per sprint |
| **Vendors** | 80 | International/local, bank details, lead times | Per sprint |
| **Products/SKUs** | 600 | Categories, prices, weights, HS codes | Per release |
| **Employees** | 75 | Departments, roles, salaries, NID | Per quarter |
| **Chart of Accounts** | 250 | Account codes, types, parent-child | As needed |
| **Warehouses/Locations** | 15 | Dhaka, Chittagong, Gazipur locations | Static |
| **Banks** | 25 | Bangladesh banks, international banks | Static |

### 2.2 Transactional Data

Transactional data supports end-to-end business process testing:

| Data Entity | Count | Purpose | Data Age Range |
|-------------|-------|---------|----------------|
| **Sales Orders** | 1,500 | Order-to-cash workflow testing | 0-180 days |
| **Purchase Orders** | 800 | Procure-to-pay workflow testing | 0-120 days |
| **Inventory Moves** | 15,000 | Stock operations, traceability | 0-90 days |
| **Manufacturing Orders** | 300 | Production planning, costing | 0-60 days |
| **Invoices** | 2,500 | Billing, payment, reconciliation | 0-180 days |
| **Payments** | 1,800 | Multi-currency, partial payments | 0-180 days |
| **Journal Entries** | 8,000 | GL posting, period closing | 0-365 days |

### 2.3 Historical Data

Historical data enables reporting and trend analysis testing:

| Data Entity | Count | Time Period | Purpose |
|-------------|-------|-------------|---------|
| **Sales History** | 5,000 records | 24 months | Trend analysis, forecasting |
| **Purchase History** | 2,500 records | 24 months | Vendor analysis, spend reporting |
| **Stock Valuation History** | 12,000 records | 12 months | Inventory reports, COGS |
| **Financial Statements** | 36 monthly | 3 years | Comparative reporting |
| **LC History** | 400 records | 18 months | LC processing analysis |

---

## 3. Detailed Test Data Requirements by Module

### 3.1 Module-wise Data Specification

| Module | Records | Data Types | Priority |
|--------|---------|------------|----------|
| **Sales & CRM** | 150 customers, 200 leads, 1,500 SOs | Customers, leads, quotations, orders, invoices, payments | High |
| **Purchase** | 80 vendors, 100 RFQs, 800 POs, 600 receipts | Vendors, price lists, RFQs, orders, receipts, vendor bills | High |
| **Inventory** | 600 SKUs, 50 lots, 15,000 moves | Products, warehouses, locations, lots/serials, moves, adjustments | High |
| **Manufacturing** | 150 BOMs, 300 MOs, 50 routings | BOMs, routings, work centers, MOs, work orders | Medium |
| **Accounting** | 250 accounts, 8,000 entries, 500 statements | Chart of accounts, journals, entries, payments, reconciliations | High |
| **LC Management** | 150 LCs, 50 amendments | LCs, amendments, documents (B/L, Invoice, CO), shipping instructions | Critical |
| **Landing Cost** | 100 shipments, 500 cost lines | HS codes, duty calculations, freight costs, insurance | Critical |
| **HR & Payroll** | 75 employees, 2,000 attendance, 450 payslips | Employees, contracts, attendance, leaves, payslips | Medium |
| **Credit Control** | 200 credit limits, 500 credit notes | Credit limits, hold rules, collection notes | High |

### 3.2 Data Volume by Environment

| Environment | Data Scale | Refresh Strategy |
|-------------|------------|------------------|
| **Development** | 20% of full set | Weekly refresh |
| **Integration Testing** | 50% of full set | Per sprint |
| **System Testing** | 100% of full set | Per release |
| **UAT** | 100% of full set | Pre-UAT setup |
| **Performance Testing** | 5x production volume | Per performance cycle |

---

## 4. Test Data Creation Strategy

### 4.1 Strategy Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    TEST DATA CREATION STRATEGY                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────┐    ┌──────────────────┐    ┌───────────┐  │
│  │ SYNTHETIC DATA  │───▶│  PRIMARY METHOD  │───▶│   85%     │  │
│  │  (Faker + Custom)│    │                  │    │           │  │
│  └─────────────────┘    └──────────────────┘    └───────────┘  │
│                                                                  │
│  ┌─────────────────┐    ┌──────────────────┐    ┌───────────┐  │
│  │  ANONYMIZED     │───▶│  IF APPROVED     │───▶│   10%     │  │
│  │ PRODUCTION DATA │    │  (Security Review)│    │           │  │
│  └─────────────────┘    └──────────────────┘    └───────────┘  │
│                                                                  │
│  ┌─────────────────┐    ┌──────────────────┐    ┌───────────┐  │
│  │  MANUAL ENTRY   │───▶│  EDGE CASES      │───▶│   5%      │  │
│  │                 │    │  SPECIFIC SCENARIOS│   │           │  │
│  └─────────────────┘    └──────────────────┘    └───────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 Synthetic Data Generation (Preferred Method)

**Advantages:**
- No privacy concerns
- Complete control over data characteristics
- Easily reproducible
- Scalable to any volume
- Supports negative and edge case testing

**Implementation:**
- Python scripts using Faker library
- Custom generators for Bangladesh-specific data
- Odoo XML-RPC API integration for direct insertion

### 4.3 Anonymized Production Data (Conditional)

**When Used:**
- Complex real-world patterns difficult to replicate
- Performance testing with production-like distributions
- Data migration validation

**Requirements:**
- Security team approval required
- All PII fields anonymized/hashed
- Financial values perturbed (±10-20%)
- Audit trail maintained

### 4.4 Manual Data Entry

**Use Cases:**
- Edge cases and boundary conditions
- Specific business scenarios
- Complex inter-module workflows
- Regulatory compliance test cases

---

## 5. Test Data Generation Scripts

### 5.1 Project Structure

```
smart_distribution_test_data/
├── config/
│   └── settings.py          # Database connections, API credentials
├── generators/
│   ├── __init__.py
│   ├── base_generator.py    # Base class for all generators
│   ├── customer_generator.py
│   ├── vendor_generator.py
│   ├── product_generator.py
│   ├── employee_generator.py
│   ├── lc_generator.py
│   └── transaction_generator.py
├── data/
│   ├── templates/           # CSV templates
│   └── lookup/              # Reference data (banks, HS codes)
├── utils/
│   ├── bangladesh_data.py   # BD-specific data helpers
│   └── odoo_client.py       # Odoo XML-RPC wrapper
├── scripts/
│   ├── generate_all.py      # Main entry point
│   ├── generate_master.py   # Master data only
│   └── generate_transactions.py
├── tests/
│   └── test_generators.py
├── requirements.txt
└── README.md
```

### 5.2 Requirements File

```text
# requirements.txt
faker>=22.0.0
xmlrpc-client>=3.12.0
requests>=2.31.0
python-dotenv>=1.0.0
psycopg2-binary>=2.9.9
pandas>=2.1.0
tqdm>=4.66.0
```

### 5.3 Bangladesh-Specific Data Module

```python
# utils/bangladesh_data.py
"""
Bangladesh-specific test data for Smart Distribution ERP.
Contains realistic addresses, phone formats, banks, and business entities.
"""

class BangladeshData:
    """Container for Bangladesh-specific test data."""
    
    # Major Cities and Areas
    CITIES = [
        "Dhaka", "Chittagong", "Khulna", "Rajshahi", "Sylhet",
        "Barisal", "Rangpur", "Comilla", "Narayanganj", "Gazipur",
        "Mymensingh", "Jessore", "Cox's Bazar", "Bogra", "Dinajpur"
    ]
    
    DHAKA_AREAS = [
        "Gulshan", "Banani", "Dhanmondi", "Mirpur", "Uttara",
        "Mohammadpur", "Motijheel", "Farmgate", "Tejgaon", "Badda",
        "Mohakhali", "Paltan", "Shyamoli", "Kallyanpur", "Jatrabari",
        "Wari", "Lalbagh", "Azimpur", "Khilgaon", "Rampura"
    ]
    
    # Street Names
    STREET_NAMES = [
        "Road", "Lane", "Avenue", "Street", "Bazar", "Market",
        "Complex", "Center", "Plaza", "Tower", "Villa", "Garden"
    ]
    
    # Bangladesh Banks
    BANKS = [
        {"name": "Dhaka Bank Limited", "swift": "DHBLBDDH", "routing": "110260522"},
        {"name": "BRAC Bank Limited", "swift": "BRAKBDDH", "routing": "110260543"},
        {"name": "Dutch-Bangla Bank Limited", "swift": "DBBLBDDH", "routing": "110260469"},
        {"name": "Eastern Bank Limited", "swift": "EBLDBDDH", "routing": "110260616"},
        {"name": "United Commercial Bank Limited", "swift": "UCBLBDDH", "routing": "110260955"},
        {"name": "Prime Bank Limited", "swift": "PRBLBDDH", "routing": "110260883"},
        {"name": "Islami Bank Bangladesh Limited", "swift": "IBBLBDDH", "routing": "110260805"},
        {"name": "Standard Chartered Bank Bangladesh", "swift": "SCBLBDDX", "routing": "110260535"},
        {"name": "HSBC Bangladesh", "swift": "HSBCBDDH", "routing": "110260553"},
        {"name": "Bank Asia Limited", "swift": "BALBBDDH", "routing": "110260433"},
        {"name": "City Bank Limited", "swift": "CIBLBDDH", "routing": "110260562"},
        {"name": "AB Bank Limited", "swift": "ABBLBDDH", "routing": "110260410"},
        {"name": "IFIC Bank Limited", "swift": "IFICBDDH", "routing": "110260672"},
        {"name": "Mercantile Bank Limited", "swift": "MBLBBDDH", "routing": "110260772"},
        {"name": "Jamuna Bank Limited", "swift": "JAMUBDDH", "routing": "110260720"},
    ]
    
    INTERNATIONAL_BANKS = [
        {"name": "Standard Chartered Bank", "swift": "SCBLUS33", "country": "USA"},
        {"name": "HSBC Bank", "swift": "HSBCGB2L", "country": "UK"},
        {"name": "Deutsche Bank", "swift": "DEUTDEFF", "country": "Germany"},
        {"name": "Bank of America", "swift": "BOFAUS3N", "country": "USA"},
        {"name": "Citibank", "swift": "CITIUS33", "country": "USA"},
        {"name": "JPMorgan Chase", "swift": "CHASUS33", "country": "USA"},
        {"name": "Barclays Bank", "swift": "BARCGB22", "country": "UK"},
        {"name": "BNP Paribas", "swift": "BNPAFRPP", "country": "France"},
        {"name": "UBS", "swift": "UBSWCHZH", "country": "Switzerland"},
        {"name": "Credit Suisse", "swift": "CRESCHZZ", "country": "Switzerland"},
    ]
    
    # Business Types
    BUSINESS_TYPES = [
        "Private Limited Company", "Public Limited Company",
        "Sole Proprietorship", "Partnership", "Limited Liability Partnership"
    ]
    
    # Trade License Categories
    TRADE_CATEGORIES = [
        "Import", "Export", "Import-Export", "Wholesale", "Retail",
        "Manufacturing", "Trading", "Distribution", "Service"
    ]
    
    # Common Bangladeshi Company Suffixes
    COMPANY_SUFFIXES = [
        "Limited", "Ltd.", "Enterprises", "Corporation", "Trading",
        "International", "Imports", "Exports", "Agency", "Services",
        "Distribution", "Trading Corporation", "Enterprise"
    ]
    
    # VAT Registration Format: BIN (Business Identification Number)
    @staticmethod
    def generate_bin():
        """Generate valid Bangladesh BIN format."""
        import random
        district_code = random.choice(['01', '02', '03', '04', '05', '06', '07', '08', '09', '10'])
        serial = ''.join([str(random.randint(0, 9)) for _ in range(7)])
        check_digit = random.randint(0, 9)
        return f"{district_code}{serial}{check_digit}"
    
    # TIN Format
    @staticmethod
    def generate_tin():
        """Generate valid Bangladesh TIN format."""
        import random
        # Format: 12-digit number starting with specific digits
        prefix = random.choice(['1', '2', '3'])
        remaining = ''.join([str(random.randint(0, 9)) for _ in range(11)])
        return f"{prefix}{remaining}"
    
    # NID Format (National ID)
    @staticmethod
    def generate_nid():
        """Generate valid Bangladesh NID format."""
        import random
        # NID is typically 10, 13, or 17 digits
        length = random.choice([10, 13, 17])
        return ''.join([str(random.randint(0, 9)) for _ in range(length)])
    
    # Mobile Number Format
    @staticmethod
    def generate_mobile():
        """Generate valid Bangladesh mobile number."""
        import random
        operators = ['013', '014', '015', '016', '017', '018', '019']
        prefix = random.choice(operators)
        suffix = ''.join([str(random.randint(0, 9)) for _ in range(8)])
        return f"+880{prefix[1:]}{suffix}"
    
    # Landline Format
    @staticmethod
    def generate_landline():
        """Generate valid Bangladesh landline number."""
        import random
        area_codes = ['02', '031', '041', '051', '071', '081', '091']
        area_code = random.choice(area_codes)
        if area_code == '02':  # Dhaka
            number = ''.join([str(random.randint(0, 9)) for _ in range(7)])
        else:
            number = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        return f"+88{area_code}{number}"
    
    # Post Codes
    POST_CODES = {
        "Dhaka": ['1200', '1205', '1206', '1207', '1208', '1209', '1210', '1212', '1213', '1215'],
        "Chittagong": ['4000', '4100', '4210'],
        "Khulna": ['9000', '9100'],
        "Rajshahi": ['6000', '6100'],
        "Sylhet": ['3100', '3200'],
    }
    
    # Trade License Number
    @staticmethod
    def generate_trade_license():
        """Generate trade license number."""
        import random
        year = random.randint(2020, 2026)
        serial = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        return f"TRADE-{year}-{serial}"


# HS Codes for Import/Export (Bangladesh Customs)
HS_CODES = [
    {"code": "3307.20.00", "description": "Personal deodorants and antiperspirants", "duty_rate": 25.0},
    {"code": "3307.30.00", "description": "Perfumed bath salts and other bath preparations", "duty_rate": 25.0},
    {"code": "3307.41.00", "description": "Agarbatti and other odoriferous preparations", "duty_rate": 25.0},
    {"code": "3307.90.00", "description": "Depilatories and other perfumery/cosmetic preparations", "duty_rate": 25.0},
    {"code": "3401.11.00", "description": "Soap and organic surface-active products", "duty_rate": 25.0},
    {"code": "3401.19.00", "description": "Soap in other forms", "duty_rate": 25.0},
    {"code": "3402.20.11", "description": "Detergent powder", "duty_rate": 25.0},
    {"code": "3923.10.00", "description": "Plastic containers for food", "duty_rate": 25.0},
    {"code": "3923.21.00", "description": "Plastic sacks and bags", "duty_rate": 25.0},
    {"code": "4818.20.00", "description": "Toilet paper and similar paper", "duty_rate": 25.0},
    {"code": "4818.30.00", "description": "Paper handkerchiefs and tissues", "duty_rate": 25.0},
    {"code": "4818.50.00", "description": "Articles of apparel and clothing accessories of paper", "duty_rate": 25.0},
    {"code": "5601.22.00", "description": "Wadding and articles of wadding", "duty_rate": 25.0},
    {"code": "9619.00.00", "description": "Sanitary towels and tampons", "duty_rate": 25.0},
]

# LC Advising/Confirming Banks
LC_BANKS = [
    "Dhaka Bank Limited",
    "BRAC Bank Limited", 
    "Dutch-Bangla Bank Limited",
    "Eastern Bank Limited",
    "Standard Chartered Bank Bangladesh",
    "HSBC Bangladesh"
]

# Port of Entries (Bangladesh)
PORTS = [
    {"code": "BDCGP", "name": "Chittagong Sea Port", "type": "sea"},
    {"code": "BDMGL", "name": "Mongla Sea Port", "type": "sea"},
    {"code": "BDDAC", "name": "Dhaka Airport", "type": "air"},
    {"code": "BDCTG", "name": "Chittagong Airport", "type": "air"},
    {"code": "BDBEN", "name": "Benapole Land Port", "type": "land"},
]

# C&F Agents
CF_AGENTS = [
    "Express C&F Agency",
    "Global Freight Solutions",
    "Bangladesh Logistics Ltd",
    "Port Link C&F",
    "Fast Track Clearing",
    "International Freight Bangladesh"
]

# Insurance Companies
INSURANCE_COMPANIES = [
    "Sadharan Bima Corporation",
    "Green Delta Insurance",
    "Pragati Insurance",
    "Pioneer Insurance",
    "Asia Insurance",
    "Bangladesh National Insurance"
]

# Shipping Lines
SHIPPING_LINES = [
    "Maersk Line",
    "Mediterranean Shipping Company (MSC)",
    "CMA CGM",
    "Hapag-Lloyd",
    "Evergreen Line",
    "COSCO Shipping",
    "ONE (Ocean Network Express)",
    "HMM (Hyundai Merchant Marine)"
]

# Product Categories (FMCG - Smart Distribution)
PRODUCT_CATEGORIES = {
    "Baby Care": ["Baby Wipes", "Baby Diapers", "Baby Lotion", "Baby Shampoo", "Baby Powder"],
    "Adult Care": ["Adult Diapers", "Sanitary Pads", "Wet Wipes", "Tissues"],
    "Household": ["Air Fresheners", "Room Sprays", "Disinfectants", "Cleaning Wipes"],
    "Personal Care": ["Body Spray", "Deodorants", "Hand Wash", "Shower Gel"],
    "Beauty": ["Facial Wipes", "Makeup Remover", "Cotton Pads"]
}

# Unit of Measures
UOMS = {
    "pieces": {"name": "Pieces", "category": "Unit"},
    "dozen": {"name": "Dozen", "category": "Unit"},
    "carton": {"name": "Carton", "category": "Box"},
    "box": {"name": "Box", "category": "Box"},
    "pack": {"name": "Pack", "category": "Packaging"},
    "kg": {"name": "Kilogram", "category": "Weight"},
    "case": {"name": "Case", "category": "Box"}
}
```

### 5.4 Base Generator Class

```python
# generators/base_generator.py
"""Base class for all test data generators."""

import random
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from faker import Faker
from utils.bangladesh_data import BangladeshData


class BaseGenerator(ABC):
    """Abstract base class for all data generators."""
    
    def __init__(self, locale: str = 'en_US', seed: Optional[int] = None):
        """Initialize the generator.
        
        Args:
            locale: Faker locale for data generation
            seed: Random seed for reproducibility
        """
        self.fake = Faker(locale)
        self.bd_data = BangladeshData()
        
        if seed:
            random.seed(seed)
            Faker.seed(seed)
        
        self.generated_records: List[Dict[str, Any]] = []
    
    @abstractmethod
    def generate(self, count: int, **kwargs) -> List[Dict[str, Any]]:
        """Generate the specified number of records.
        
        Args:
            count: Number of records to generate
            **kwargs: Additional generation parameters
            
        Returns:
            List of generated record dictionaries
        """
        pass
    
    def generate_address(self, city: Optional[str] = None) -> Dict[str, str]:
        """Generate a Bangladesh address.
        
        Returns:
            Dictionary with address components
        """
        city = city or random.choice(self.bd_data.CITIES)
        area = random.choice(self.bd_data.DHAKA_AREAS) if city == "Dhaka" else self.fake.street_name()
        street_type = random.choice(self.bd_data.STREET_NAMES)
        street_no = random.randint(1, 500)
        house_no = random.randint(1, 200)
        
        post_codes = self.bd_data.POST_CODES.get(city, ['1000'])
        post_code = random.choice(post_codes)
        
        address_lines = [
            f"House {house_no}, {street_no} {street_type}",
            f"{area}",
            f"{city}-{post_code}",
            "Bangladesh"
        ]
        
        return {
            'street': f"House {house_no}, {street_no} {street_type}, {area}",
            'street2': f"{city}-{post_code}",
            'city': city,
            'zip': post_code,
            'country': 'Bangladesh',
            'full_address': '\n'.join(address_lines)
        }
    
    def generate_contact_info(self) -> Dict[str, str]:
        """Generate Bangladesh contact information.
        
        Returns:
            Dictionary with phone, mobile, email
        """
        return {
            'phone': self.bd_data.generate_landline(),
            'mobile': self.bd_data.generate_mobile(),
            'email': self.fake.email(),
            'website': random.choice([self.fake.url(), ''])
        }
    
    def export_to_csv(self, filename: str, records: Optional[List[Dict]] = None):
        """Export generated records to CSV.
        
        Args:
            filename: Output CSV filename
            records: Records to export (uses generated_records if None)
        """
        import csv
        
        records = records or self.generated_records
        if not records:
            print("No records to export")
            return
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=records[0].keys())
            writer.writeheader()
            writer.writerows(records)
        
        print(f"Exported {len(records)} records to {filename}")
    
    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about generated data.
        
        Returns:
            Dictionary with generation statistics
        """
        return {
            'total_records': len(self.generated_records),
            'unique_values': {
                field: len(set(r.get(field) for r in self.generated_records if field in r))
                for field in (self.generated_records[0].keys() if self.generated_records else [])
            }
        }
```

### 5.5 Customer Generator

```python
# generators/customer_generator.py
"""Customer test data generator for Smart Distribution ERP."""

import random
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from generators.base_generator import BaseGenerator
from utils.bangladesh_data import BangladeshData, PRODUCT_CATEGORIES


class CustomerGenerator(BaseGenerator):
    """Generator for customer master data."""
    
    # Customer Types
    CUSTOMER_TYPES = ['individual', 'company', 'distributor', 'retailer', 'wholesaler']
    
    # Payment Terms
    PAYMENT_TERMS = [
        ('Immediate', 0),
        ('15 Days', 15),
        ('30 Days', 30),
        ('45 Days', 45),
        ('60 Days', 60),
    ]
    
    # Credit Limits (BDT)
    CREDIT_LIMITS = [0, 50000, 100000, 250000, 500000, 1000000, 2000000, 5000000]
    
    # Business Sectors
    SECTORS = [
        'Retail', 'Wholesale', 'E-commerce', 'Supermarket', 'Department Store',
        'Pharmacy', 'Beauty Store', 'Convenience Store', 'Corporate', 'Hotel/Restaurant'
    ]
    
    def __init__(self, seed: Optional[int] = None):
        super().__init__(locale='en_US', seed=seed)
        self.customer_types_weights = [20, 50, 15, 10, 5]  # Individual, Company, Distributor, Retailer, Wholesaler
    
    def generate_customer_code(self, index: int) -> str:
        """Generate unique customer code."""
        return f"CUST-{str(index).zfill(5)}"
    
    def generate_company_name(self) -> str:
        """Generate realistic Bangladeshi company name."""
        prefixes = [
            'Royal', 'Golden', 'Super', 'Prime', 'Popular', 'United', 'Modern',
            'National', 'Global', 'Asia', 'Eastern', 'New', 'City', 'Metro',
            'Smart', 'Green', 'Sunrise', 'Premium', 'Best', 'First'
        ]
        
        roots = [
            'Trading', 'Enterprise', 'Corporation', 'Agency', 'Mart', 'Store',
            'Center', 'Plaza', 'Shop', 'World', 'House', 'Point', 'Zone',
            'Corner', 'Bazaar', 'Market', 'Collection', 'Gallery', 'Hub'
        ]
        
        suffixes = ['Ltd.', 'Limited', '', 'Enterprise', 'Corporation']
        
        pattern = random.choice([
            lambda: f"{random.choice(prefixes)} {random.choice(roots)} {random.choice(suffixes)}".strip(),
            lambda: f"{self.fake.last_name()} {random.choice(roots)} {random.choice(suffixes)}".strip(),
            lambda: f"{random.choice(prefixes)} {self.fake.last_name()} & Brothers",
            lambda: f"{self.fake.last_name()} & {self.fake.last_name()} Corporation",
        ])
        
        return pattern()
    
    def generate(self, count: int, **kwargs) -> List[Dict[str, Any]]:
        """Generate customer records.
        
        Args:
            count: Number of customers to generate
            **kwargs: Additional parameters (company_ratio, distributor_ratio, etc.)
            
        Returns:
            List of customer dictionaries
        """
        customers = []
        
        for i in range(count):
            customer_type = random.choices(self.CUSTOMER_TYPES, weights=self.customer_types_weights)[0]
            
            if customer_type == 'individual':
                customer = self._generate_individual_customer(i + 1)
            else:
                customer = self._generate_business_customer(i + 1, customer_type)
            
            customers.append(customer)
        
        self.generated_records = customers
        return customers
    
    def _generate_individual_customer(self, index: int) -> Dict[str, Any]:
        """Generate an individual consumer customer."""
        gender = random.choice(['male', 'female'])
        first_name = self.fake.first_name_male() if gender == 'male' else self.fake.first_name_female()
        last_name = self.fake.last_name()
        
        payment_term = random.choice(self.PAYMENT_TERMS)
        
        return {
            'code': self.generate_customer_code(index),
            'name': f"{first_name} {last_name}",
            'customer_type': 'individual',
            'company_type': 'person',
            'gender': gender,
            'email': self.fake.email(),
            'phone': BangladeshData.generate_mobile(),
            'mobile': BangladeshData.generate_mobile(),
            'address': self.generate_address(),
            'credit_limit': 0,
            'payment_terms': payment_term[0],
            'payment_terms_days': payment_term[1],
            'customer_since': self.fake.date_between(start_date='-5y', end_date='today'),
            'is_active': random.choices([True, False], weights=[95, 5])[0],
            'sector': 'Individual Consumer',
            'vat_number': BangladeshData.generate_bin(),
            'notes': '',
        }
    
    def _generate_business_customer(self, index: int, customer_type: str) -> Dict[str, Any]:
        """Generate a business customer."""
        company_name = self.generate_company_name()
        city = random.choice(['Dhaka', 'Chittagong', 'Khulna'])
        
        payment_term = random.choices(
            self.PAYMENT_TERMS,
            weights=[5, 10, 50, 20, 15]
        )[0]
        
        credit_limit = random.choices(
            self.CREDIT_LIMITS,
            weights=[10, 15, 20, 25, 15, 10, 3, 2]
        )[0]
        
        return {
            'code': self.generate_customer_code(index),
            'name': company_name,
            'customer_type': customer_type,
            'company_type': 'company',
            'trade_name': company_name.split()[0] if ' ' in company_name else company_name,
            'email': f"info@{company_name.lower().replace(' ', '').replace('.', '').replace('&', 'and')}.com.bd",
            'phone': BangladeshData.generate_landline(),
            'mobile': BangladeshData.generate_mobile(),
            'address': self.generate_address(city),
            'credit_limit': credit_limit,
            'payment_terms': payment_term[0],
            'payment_terms_days': payment_term[1],
            'customer_since': self.fake.date_between(start_date='-10y', end_date='today'),
            'is_active': random.choices([True, False], weights=[90, 10])[0],
            'sector': random.choice(self.SECTORS),
            'vat_number': BangladeshData.generate_bin(),
            'tin_number': BangladeshData.generate_tin(),
            'trade_license': BangladeshData.generate_trade_license(),
            'contact_person': f"{self.fake.first_name()} {self.fake.last_name()}",
            'contact_person_mobile': BangladeshData.generate_mobile(),
            'notes': '',
        }
    
    def generate_csv_template(self, filename: str = 'customer_import_template.csv'):
        """Generate CSV import template for Odoo."""
        template_data = [
            {
                'name': 'Royal Trading Ltd.',
                'customer_rank': 1,
                'is_company': 'True',
                'street': 'House 45, Road 12, Gulshan',
                'city': 'Dhaka',
                'zip': '1212',
                'country': 'Bangladesh',
                'phone': '+88029876543',
                'mobile': '+8801712345678',
                'email': 'info@royaltrading.com.bd',
                'vat': '00123456789',
                'property_payment_term_id': '30 Days',
                'credit_limit': '500000',
            },
            {
                'name': 'Ahmed Enterprise',
                'customer_rank': 1,
                'is_company': 'True',
                'street': 'Plot 78, Block B, Mohammadpur',
                'city': 'Dhaka',
                'zip': '1207',
                'country': 'Bangladesh',
                'phone': '+88029123456',
                'mobile': '+8801812345678',
                'email': 'contact@ahmedenterprise.com',
                'vat': '00234567890',
                'property_payment_term_id': '45 Days',
                'credit_limit': '1000000',
            }
        ]
        
        self.export_to_csv(filename, template_data)
        return template_data


# Quick test
if __name__ == '__main__':
    gen = CustomerGenerator(seed=42)
    customers = gen.generate(10)
    
    print("Sample Customers:")
    for c in customers[:3]:
        print(f"  {c['code']}: {c['name']} ({c['customer_type']})")
        print(f"    Address: {c['address']['full_address']}")
        print(f"    Credit: BDT {c['credit_limit']:,}")
        print()
```

### 5.6 Vendor Generator

```python
# generators/vendor_generator.py
"""Vendor test data generator for Smart Distribution ERP."""

import random
from typing import List, Dict, Any, Optional
from datetime import datetime
from generators.base_generator import BaseGenerator
from utils.bangladesh_data import BangladeshData, BANKS, INTERNATIONAL_BANKS, PORTS


class VendorGenerator(BaseGenerator):
    """Generator for vendor/supplier master data."""
    
    VENDOR_TYPES = ['local', 'international', 'manufacturer', 'trader', 'agent']
    
    # Countries for international vendors
    COUNTRIES = [
        ('Turkey', 'Ankara', 'Istanbul', 'TRY'),
        ('Cyprus', 'Nicosia', 'Limassol', 'EUR'),
        ('Malaysia', 'Kuala Lumpur', 'Selangor', 'MYR'),
        ('Indonesia', 'Jakarta', 'Surabaya', 'IDR'),
        ('Pakistan', 'Islamabad', 'Karachi', 'PKR'),
        ('China', 'Beijing', 'Shanghai', 'CNY'),
        ('India', 'Delhi', 'Mumbai', 'INR'),
        ('Thailand', 'Bangkok', 'Chonburi', 'THB'),
        ('UAE', 'Dubai', 'Abu Dhabi', 'AED'),
        ('Singapore', 'Singapore', 'Singapore', 'SGD'),
    ]
    
    # Product Categories Supplied
    SUPPLY_CATEGORIES = [
        'Baby Care Products', 'Adult Care Products', 'Household Cleaning',
        'Personal Care', 'Beauty Products', 'Raw Materials',
        'Packaging Materials', 'Machinery Parts'
    ]
    
    # Payment Terms for Vendors
    VENDOR_PAYMENT_TERMS = [
        ('Advance Payment', -30),
        ('LC at Sight', 0),
        ('LC 30 Days', 30),
        ('LC 60 Days', 60),
        ('LC 90 Days', 90),
        ('TT 30 Days', 30),
        ('TT 60 Days', 60),
    ]
    
    def __init__(self, seed: Optional[int] = None):
        super().__init__(locale='en_US', seed=seed)
        self.vendor_types_weights = [40, 35, 15, 7, 3]
    
    def generate_vendor_code(self, index: int) -> str:
        """Generate unique vendor code."""
        return f"VEN-{str(index).zfill(5)}"
    
    def generate_local_vendor_name(self) -> str:
        """Generate Bangladeshi supplier name."""
        prefixes = [
            'National', 'United', 'Prime', 'Global', 'Eastern', 'Asia',
            'Popular', 'Standard', 'New', 'Modern', 'City', 'Metro'
        ]
        
        roots = [
            'Suppliers', 'Distributors', 'Traders', 'Agency', 'Enterprise',
            'Corporation', 'Imports', 'International', 'Products', 'Group'
        ]
        
        suffixes = ['Ltd.', 'Limited', 'Enterprise', 'Corporation', '']
        
        return f"{random.choice(prefixes)} {random.choice(roots)} {random.choice(suffixes)}".strip()
    
    def generate_international_vendor_name(self, country: str) -> str:
        """Generate international supplier name."""
        patterns = [
            lambda: f"{self.fake.company()} {country} Sdn Bhd" if country in ['Malaysia', 'Singapore'] else self.fake.company(),
            lambda: f"{self.fake.last_name()} {random.choice(['Group', 'Holdings', 'International'])} {country}",
            lambda: f"{random.choice(['Asia', 'Global', 'World', 'Pacific'])} {self.fake.company()} {country}",
            lambda: self.fake.company(),
        ]
        return random.choice(patterns)()
    
    def generate(self, count: int, **kwargs) -> List[Dict[str, Any]]:
        """Generate vendor records.
        
        Args:
            count: Number of vendors to generate
            **kwargs: Additional parameters
            
        Returns:
            List of vendor dictionaries
        """
        vendors = []
        
        for i in range(count):
            vendor_type = random.choices(self.VENDOR_TYPES, weights=self.vendor_types_weights)[0]
            
            if vendor_type == 'local':
                vendor = self._generate_local_vendor(i + 1)
            else:
                vendor = self._generate_international_vendor(i + 1, vendor_type)
            
            vendors.append(vendor)
        
        self.generated_records = vendors
        return vendors
    
    def _generate_local_vendor(self, index: int) -> Dict[str, Any]:
        """Generate local Bangladesh vendor."""
        company_name = self.generate_local_vendor_name()
        city = random.choice(['Dhaka', 'Chittagong', 'Narayanganj'])
        payment_term = random.choice(self.VENDOR_PAYMENT_TERMS)
        bank = random.choice(BANKS)
        
        return {
            'code': self.generate_vendor_code(index),
            'name': company_name,
            'vendor_type': 'local',
            'is_local': True,
            'country': 'Bangladesh',
            'currency': 'BDT',
            'email': f"info@{company_name.lower().replace(' ', '').replace('.', '')}.com.bd",
            'phone': BangladeshData.generate_landline(),
            'mobile': BangladeshData.generate_mobile(),
            'address': self.generate_address(city),
            'payment_terms': payment_term[0],
            'payment_terms_days': payment_term[1],
            'bank_name': bank['name'],
            'bank_swift': bank['swift'],
            'bank_routing': bank['routing'],
            'bank_account': ''.join([str(random.randint(0, 9)) for _ in range(13)]),
            'supply_categories': random.sample(self.SUPPLY_CATEGORIES, k=random.randint(1, 3)),
            'lead_time_days': random.randint(3, 14),
            'minimum_order_value': random.choice([0, 10000, 25000, 50000]),
            'is_active': random.choices([True, False], weights=[92, 8])[0],
            'vat_number': BangladeshData.generate_bin(),
            'tin_number': BangladeshData.generate_tin(),
            'trade_license': BangladeshData.generate_trade_license(),
            'contact_person': f"{self.fake.first_name()} {self.fake.last_name()}",
            'contact_person_mobile': BangladeshData.generate_mobile(),
            'vendor_since': self.fake.date_between(start_date='-8y', end_date='today'),
        }
    
    def _generate_international_vendor(self, index: int, vendor_type: str) -> Dict[str, Any]:
        """Generate international vendor."""
        country_data = random.choice(self.COUNTRIES)
        country, capital, city, currency = country_data
        
        company_name = self.generate_international_vendor_name(country)
        payment_term = random.choices(
            self.VENDOR_PAYMENT_TERMS,
            weights=[30, 40, 20, 5, 3, 1, 1]
        )[0]
        
        bank = random.choice(INTERNATIONAL_BANKS)
        port = random.choice(PORTS)
        
        # Generate international address
        address = {
            'street': f"{random.randint(1, 100)} {self.fake.street_name()}",
            'street2': f"{city}, {random.randint(10000, 99999)}",
            'city': city,
            'zip': str(random.randint(10000, 99999)),
            'country': country,
            'full_address': f"{random.randint(1, 100)} {self.fake.street_name()}, {city}, {country}"
        }
        
        return {
            'code': self.generate_vendor_code(index),
            'name': company_name,
            'vendor_type': vendor_type,
            'is_local': False,
            'country': country,
            'currency': currency,
            'email': f"sales@{company_name.lower().replace(' ', '-').replace('.', '')}.com",
            'phone': f"+{random.randint(1, 99)}-{random.randint(100000000, 999999999)}",
            'mobile': '',
            'address': address,
            'payment_terms': payment_term[0],
            'payment_terms_days': payment_term[1],
            'bank_name': bank['name'],
            'bank_swift': bank['swift'],
            'bank_country': bank['country'],
            'bank_account': ''.join([str(random.randint(0, 9)) for _ in range(10, 20)]),
            'supply_categories': random.sample(self.SUPPLY_CATEGORIES, k=random.randint(1, 4)),
            'lead_time_days': random.randint(30, 90),
            'minimum_order_value': random.choice([5000, 10000, 25000, 50000]),
            'is_active': random.choices([True, False], weights=[88, 12])[0],
            'preferred_port': port['name'],
            'incoterm': random.choice(['FOB', 'CIF', 'CFR', 'EXW']),
            'vendor_since': self.fake.date_between(start_date='-10y', end_date='today'),
            'contact_person': self.fake.name(),
            'contact_person_email': self.fake.email(),
        }


# Quick test
if __name__ == '__main__':
    gen = VendorGenerator(seed=42)
    vendors = gen.generate(10)
    
    print("Sample Vendors:")
    for v in vendors[:5]:
        print(f"  {v['code']}: {v['name']}")
        print(f"    Type: {v['vendor_type']}, Country: {v['country']}")
        print(f"    Payment: {v['payment_terms']}")
        print()
```

### 5.7 Product Generator

```python
# generators/product_generator.py
"""Product test data generator for Smart Distribution ERP."""

import random
from typing import List, Dict, Any, Optional
from decimal import Decimal, ROUND_HALF_UP
from generators.base_generator import BaseGenerator
from utils.bangladesh_data import PRODUCT_CATEGORIES, HS_CODES, UOMS


class ProductGenerator(BaseGenerator):
    """Generator for product master data."""
    
    # Product Types
    PRODUCT_TYPES = ['product', 'consu', 'service']
    
    # Tracking Types
    TRACKING_TYPES = ['none', 'lot', 'serial']
    
    # Brand Names by Category
    BRANDS = {
        'Baby Care': ['Pampers', 'Huggies', 'Johnson & Johnson', 'MamyPoko', 'SmartBaby'],
        'Adult Care': ['Depend', 'Always', 'Tena', 'SmartCare', 'Kotex'],
        'Household': ['Febreze', 'Glade', 'Air Wick', 'Lysol', 'Ermani', 'SmartClean'],
        'Personal Care': ['Nivea', 'Axe', 'Dove', 'Old Spice', 'Rexona', 'SmartFresh'],
        'Beauty': ['Neutrogena', 'Garnier', 'L\'Oreal', 'Simple', 'SmartGlow']
    }
    
    # Product Name Components
    PRODUCT_ADJECTIVES = [
        'Premium', 'Ultra', 'Advanced', 'Natural', 'Gentle', 'Soft',
        'Fresh', 'Daily', 'Essential', 'Deluxe', 'Supreme', 'Max'
    ]
    
    def __init__(self, seed: Optional[int] = None):
        super().__init__(locale='en_US', seed=seed)
    
    def generate_product_code(self, category_code: str, index: int) -> str:
        """Generate unique product code.
        
        Format: CAT-XXXX (e.g., BC-0001 for Baby Care)
        """
        return f"{category_code}-{str(index).zfill(4)}"
    
    def generate_barcode(self) -> str:
        """Generate EAN-13 barcode."""
        # First 3 digits: Country code (Bangladesh: 894)
        # Next 9 digits: Product code
        # Last digit: Check digit
        prefix = '894'
        product_code = ''.join([str(random.randint(0, 9)) for _ in range(9)])
        barcode = prefix + product_code
        
        # Calculate check digit
        total = sum(int(digit) * (3 if i % 2 else 1) for i, digit in enumerate(barcode))
        check_digit = (10 - (total % 10)) % 10
        
        return barcode + str(check_digit)
    
    def generate_product_name(self, category: str, subcategory: str) -> str:
        """Generate realistic product name."""
        brand = random.choice(self.BRANDS.get(category, ['SmartBrand']))
        
        patterns = [
            lambda: f"{brand} {subcategory}",
            lambda: f"{brand} {random.choice(self.PRODUCT_ADJECTIVES)} {subcategory}",
            lambda: f"{brand} {subcategory} {random.choice(['Pack', 'Bundle', 'Value Pack'])}",
            lambda: f"{brand} {subcategory} {random.randint(10, 100)} {random.choice(['sheets', 'wipes', 'pcs', 'ml', 'g'])}",
            lambda: f"{random.choice(self.PRODUCT_ADJECTIVES)} {subcategory} by {brand}",
        ]
        
        return random.choice(patterns)()
    
    def generate(self, count: int, **kwargs) -> List[Dict[str, Any]]:
        """Generate product records.
        
        Args:
            count: Number of products to generate
            **kwargs: Additional parameters
            
        Returns:
            List of product dictionaries
        """
        products = []
        
        # Distribute products across categories
        categories = list(PRODUCT_CATEGORIES.keys())
        
        for i in range(count):
            category = categories[i % len(categories)]
            subcategory = random.choice(PRODUCT_CATEGORIES[category])
            
            product = self._generate_product(i + 1, category, subcategory)
            products.append(product)
        
        self.generated_records = products
        return products
    
    def _generate_product(self, index: int, category: str, subcategory: str) -> Dict[str, Any]:
        """Generate a single product."""
        # Category codes for product codes
        category_codes = {
            'Baby Care': 'BC',
            'Adult Care': 'AC',
            'Household': 'HH',
            'Personal Care': 'PC',
            'Beauty': 'BE'
        }
        
        category_code = category_codes.get(category, 'OT')
        
        # Determine product type (mostly products, some services for shipping, etc.)
        product_type = random.choices(
            self.PRODUCT_TYPES,
            weights=[85, 10, 5]
        )[0]
        
        # Tracking (mostly none for FMCG, some lot tracking)
        tracking = random.choices(
            self.TRACKING_TYPES,
            weights=[60, 38, 2]
        )[0]
        
        # Sales price in BDT
        base_price = random.choice([
            50, 100, 150, 200, 250, 300, 400, 500, 750, 1000,
            1250, 1500, 2000, 2500, 3000, 5000
        ])
        
        # Cost is typically 60-80% of sale price
        cost_price = round(base_price * random.uniform(0.60, 0.80), 2)
        
        # Weight in kg
        weight = round(random.uniform(0.1, 5.0), 3)
        
        # Volume
        volume = round(random.uniform(0.001, 0.05), 4)
        
        # HS Code
        hs_code = random.choice(HS_CODES)
        
        # UOM
        uom = random.choice(['pieces', 'pack', 'carton', 'box'])
        
        # Pack quantities
        if uom == 'pieces':
            pack_qty = 1
        elif uom == 'pack':
            pack_qty = random.choice([6, 12, 24, 36, 48])
        elif uom in ['carton', 'box']:
            pack_qty = random.choice([12, 24, 48, 96, 144])
        else:
            pack_qty = 1
        
        return {
            'code': self.generate_product_code(category_code, index),
            'name': self.generate_product_name(category, subcategory),
            'barcode': self.generate_barcode(),
            'category': category,
            'subcategory': subcategory,
            'type': product_type,
            'uom': uom,
            'uom_po': uom,
            'sale_price': base_price,
            'cost_price': cost_price,
            'standard_price': cost_price,
            'weight': weight,
            'volume': volume,
            'hs_code': hs_code['code'],
            'hs_description': hs_code['description'],
            'duty_rate': hs_code['duty_rate'],
            'tracking': tracking,
            'pack_quantity': pack_qty,
            'min_stock': random.randint(10, 100),
            'max_stock': random.randint(500, 2000),
            'reorder_point': random.randint(50, 300),
            'can_be_sold': True,
            'can_be_purchased': True,
            'is_active': random.choices([True, False], weights=[95, 5])[0],
            'description': f"{subcategory} - {category}. High quality product.",
            'warranty': random.choice([0, 0, 0, 12, 24]),  # months
        }
    
    def generate_csv_template(self, filename: str = 'product_import_template.csv'):
        """Generate CSV import template for Odoo."""
        template_data = [
            {
                'name': 'SmartBaby Premium Baby Wipes 80 Sheets',
                'default_code': 'BC-0001',
                'barcode': '8941234567890',
                'categ_id': 'Baby Care',
                'type': 'product',
                'uom_id': 'Pack',
                'uom_po_id': 'Pack',
                'list_price': '150',
                'standard_price': '100',
                'weight': '0.5',
                'volume': '0.002',
                'sale_ok': 'True',
                'purchase_ok': 'True',
                'tracking': 'lot',
                'hs_code': '3401.11.00',
            },
            {
                'name': 'Ermani Air Freshener Lavender 300ml',
                'default_code': 'HH-0001',
                'barcode': '8941234567891',
                'categ_id': 'Household',
                'type': 'product',
                'uom_id': 'Pieces',
                'uom_po_id': 'Pieces',
                'list_price': '350',
                'standard_price': '250',
                'weight': '0.35',
                'volume': '0.0004',
                'sale_ok': 'True',
                'purchase_ok': 'True',
                'tracking': 'none',
                'hs_code': '3307.90.00',
            }
        ]
        
        self.export_to_csv(filename, template_data)
        return template_data


# Quick test
if __name__ == '__main__':
    gen = ProductGenerator(seed=42)
    products = gen.generate(20)
    
    print("Sample Products:")
    for p in products[:5]:
        print(f"  {p['code']}: {p['name']}")
        print(f"    Category: {p['category']}/{p['subcategory']}")
        print(f"    Price: BDT {p['sale_price']} (Cost: BDT {p['cost_price']})")
        print()
```

### 5.8 Employee Generator

```python
# generators/employee_generator.py
"""Employee test data generator for Smart Distribution ERP."""

import random
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from generators.base_generator import BaseGenerator
from utils.bangladesh_data import BangladeshData


class EmployeeGenerator(BaseGenerator):
    """Generator for employee master data."""
    
    # Departments
    DEPARTMENTS = [
        ('Management', ['Managing Director', 'Director', 'GM']),
        ('Sales', ['Sales Manager', 'Sales Executive', 'Sales Representative', 'Area Manager']),
        ('Purchase', ['Purchase Manager', 'Procurement Officer', 'Buying Assistant']),
        ('Warehouse', ['Warehouse Manager', 'Store Keeper', 'Forklift Operator', 'Picker']),
        ('Manufacturing', ['Production Manager', 'Supervisor', 'Machine Operator', 'QC Inspector']),
        ('Accounting', ['Finance Manager', 'Accountant', 'Accounts Assistant', 'Cashier']),
        ('HR', ['HR Manager', 'HR Officer', 'Recruitment Specialist']),
        ('IT', ['IT Manager', 'System Administrator', 'ERP Specialist', 'Support Technician']),
        ('Marketing', ['Marketing Manager', 'Brand Manager', 'Digital Marketing Executive']),
        ('Import/Export', ['Import Manager', 'LC Officer', 'Documentation Officer', 'C&F Coordinator']),
    ]
    
    # Employment Types
    EMPLOYMENT_TYPES = ['permanent', 'contract', 'probation', 'intern']
    
    # Gender Distribution
    GENDERS = ['male', 'female']
    
    # Marital Status
    MARITAL_STATUS = ['single', 'married', 'divorced', 'widowed']
    
    # Education Levels
    EDUCATION_LEVELS = [
        'SSC', 'HSC', 'Bachelor\'s Degree', 'Master\'s Degree',
        'MBA', 'Professional Certification', 'Diploma'
    ]
    
    # Blood Groups
    BLOOD_GROUPS = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']
    
    # Religion
    RELIGIONS = ['Islam', 'Hinduism', 'Buddhism', 'Christianity', 'Other']
    
    def __init__(self, seed: Optional[int] = None):
        super().__init__(locale='en_US', seed=seed)
        
        # Bengali first names
        self.bengali_first_names_male = [
            'Mohammad', 'Abdul', 'Md.', 'Kamal', 'Jamal', 'Rahim', 'Karim',
            'Hasan', 'Hossain', 'Ahmed', 'Ali', 'Khan', 'Rahman', 'Islam',
            'Rafiq', 'Salam', 'Nazrul', 'Shahid', 'Anwar', 'Monir'
        ]
        
        self.bengali_first_names_female = [
            'Fatema', 'Nasrin', 'Ayesha', 'Rina', 'Sultana', 'Parveen',
            'Rokeya', 'Shahnaz', 'Taslima', 'Rahima', 'Khadija', 'Selina',
            'Jahanara', 'Laila', 'Rubina', 'Nazma', 'Shirin', 'Zebunnesa'
        ]
        
        self.bengali_last_names = [
            'Ahmed', 'Ali', 'Hossain', 'Hasan', 'Islam', 'Khan', 'Rahman',
            'Siddique', 'Chowdhury', 'Haque', 'Uddin', 'Mia', 'Talukder',
            'Barua', 'Das', 'Saha', 'Karmakar', 'Biswas', 'Mollah', 'Sheikh'
        ]
    
    def generate_employee_id(self, index: int) -> str:
        """Generate unique employee ID.
        
        Format: SD-XXXX (Smart Distribution Employee Number)
        """
        return f"SD-{str(index).zfill(4)}"
    
    def generate_bengali_name(self, gender: str) -> tuple:
        """Generate Bengali-style name.
        
        Returns:
            Tuple of (full_name, first_name, last_name)
        """
        if gender == 'male':
            first = random.choice(self.bengali_first_names_male)
        else:
            first = random.choice(self.bengali_first_names_female)
        
        last = random.choice(self.bengali_last_names)
        
        # Sometimes add middle name
        if random.random() < 0.3:
            middle = random.choice(self.bengali_first_names_male if gender == 'male' else self.bengali_first_names_female)
            full = f"{first} {middle} {last}"
        else:
            full = f"{first} {last}"
            middle = ''
        
        return full, first, middle, last
    
    def generate_join_date(self, job_level: str) -> datetime:
        """Generate realistic join date based on job level."""
        # Senior staff tend to have been with company longer
        if job_level in ['Managing Director', 'Director', 'GM', 'Manager']:
            years_range = random.randint(3, 15)
        elif job_level in ['Supervisor', 'Officer']:
            years_range = random.randint(1, 8)
        else:
            years_range = random.randint(0, 5)
        
        join_date = datetime.now() - timedelta(days=years_range * 365 + random.randint(0, 365))
        return join_date
    
    def generate_salary(self, department: str, job_title: str) -> Dict[str, Any]:
        """Generate salary structure."""
        # Base salary ranges by department/level (BDT)
        salary_ranges = {
            'Management': (150000, 500000),
            'Sales': {'Manager': (80000, 150000), 'default': (25000, 60000)},
            'Purchase': {'Manager': (70000, 120000), 'default': (25000, 50000)},
            'Warehouse': {'Manager': (60000, 100000), 'default': (18000, 35000)},
            'Manufacturing': {'Manager': (80000, 140000), 'default': (20000, 45000)},
            'Accounting': {'Manager': (80000, 130000), 'default': (25000, 55000)},
            'HR': {'Manager': (70000, 120000), 'default': (25000, 50000)},
            'IT': {'Manager': (90000, 150000), 'default': (35000, 70000)},
            'Marketing': {'Manager': (70000, 130000), 'default': (28000, 55000)},
            'Import/Export': {'Manager': (80000, 140000), 'default': (30000, 60000)},
        }
        
        dept_range = salary_ranges.get(department, (30000, 60000))
        
        if isinstance(dept_range, dict):
            if 'Manager' in job_title:
                min_sal, max_sal = dept_range['Manager']
            else:
                min_sal, max_sal = dept_range['default']
        else:
            min_sal, max_sal = dept_range
        
        gross_salary = random.randint(min_sal, max_sal)
        
        # Standard Bangladesh salary components
        basic = round(gross_salary * 0.60)
        house_rent = round(gross_salary * 0.30)
        medical = round(gross_salary * 0.05)
        conveyance = gross_salary - basic - house_rent - medical
        
        return {
            'gross_salary': gross_salary,
            'basic_salary': basic,
            'house_rent_allowance': house_rent,
            'medical_allowance': medical,
            'conveyance_allowance': conveyance,
            'provident_fund': round(basic * 0.10),
        }
    
    def generate(self, count: int, **kwargs) -> List[Dict[str, Any]]:
        """Generate employee records.
        
        Args:
            count: Number of employees to generate
            **kwargs: Additional parameters
            
        Returns:
            List of employee dictionaries
        """
        employees = []
        
        # Distribute across departments
        dept_distribution = [2, 20, 5, 15, 12, 8, 4, 3, 4, 7]  # Matches 80 employees
        
        emp_index = 1
        for dept_idx, (dept_name, positions) in enumerate(self.DEPARTMENTS):
            num_in_dept = max(1, int(count * dept_distribution[dept_idx] / sum(dept_distribution)))
            
            for _ in range(num_in_dept):
                if emp_index > count:
                    break
                    
                job_title = random.choice(positions)
                gender = random.choices(self.GENDERS, weights=[70, 30])[0]
                
                employee = self._generate_employee(emp_index, dept_name, job_title, gender)
                employees.append(employee)
                emp_index += 1
        
        self.generated_records = employees
        return employees
    
    def _generate_employee(self, index: int, department: str, job_title: str, gender: str) -> Dict[str, Any]:
        """Generate a single employee record."""
        full_name, first_name, middle_name, last_name = self.generate_bengali_name(gender)
        join_date = self.generate_join_date(job_title)
        salary_info = self.generate_salary(department, job_title)
        
        employment_type = random.choices(
            self.EMPLOYMENT_TYPES,
            weights=[75, 15, 8, 2]
        )[0]
        
        birth_date = datetime.now() - timedelta(days=random.randint(18*365 + 365, 60*365))
        age = (datetime.now() - birth_date).days // 365
        
        return {
            'employee_id': self.generate_employee_id(index),
            'name': full_name,
            'first_name': first_name,
            'middle_name': middle_name,
            'last_name': last_name,
            'gender': gender.capitalize(),
            'date_of_birth': birth_date.strftime('%Y-%m-%d'),
            'age': age,
            'nid_number': BangladeshData.generate_nid(),
            'passport_number': f"A{random.randint(1000000, 9999999)}" if random.random() < 0.2 else '',
            'birth_certificate': f"{random.randint(1980, 2020)}{random.randint(1000000, 9999999)}" if age < 18 else '',
            'department': department,
            'job_title': job_title,
            'employment_type': employment_type,
            'join_date': join_date.strftime('%Y-%m-%d'),
            'email': f"{first_name.lower()}.{last_name.lower()}@smartdistributionbd.com",
            'work_phone': BangladeshData.generate_landline(),
            'mobile_phone': BangladeshData.generate_mobile(),
            'emergency_contact_name': self.generate_bengali_name(random.choice(self.GENDERS))[0],
            'emergency_contact_phone': BangladeshData.generate_mobile(),
            'address': self.generate_address(),
            'marital_status': random.choice(self.MARITAL_STATUS),
            'religion': random.choice(self.RELIGIONS),
            'blood_group': random.choice(self.BLOOD_GROUPS),
            'education': random.choice(self.EDUCATION_LEVELS),
            'is_active': random.choices([True, False], weights=[92, 8])[0],
            **salary_info
        }


# Quick test
if __name__ == '__main__':
    gen = EmployeeGenerator(seed=42)
    employees = gen.generate(20)
    
    print("Sample Employees:")
    for e in employees[:5]:
        print(f"  {e['employee_id']}: {e['name']}")
        print(f"    Dept: {e['department']}, Position: {e['job_title']}")
        print(f"    Salary: BDT {e['gross_salary']:,}")
        print()
```



### 5.9 LC (Letter of Credit) Generator

```python
# generators/lc_generator.py
"""Letter of Credit test data generator for Smart Distribution ERP."""

import random
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from generators.base_generator import BaseGenerator
from utils.bangladesh_data import (
    BangladeshData, LC_BANKS, INTERNATIONAL_BANKS, 
    PORTS, CF_AGENTS, INSURANCE_COMPANIES, SHIPPING_LINES
)


class LCGenerator(BaseGenerator):
    """Generator for Letter of Credit records."""
    
    # LC Types
    LC_TYPES = ['irrevocable', 'revocable', 'confirmed', 'unconfirmed']
    
    # LC Status Flow
    LC_STATUSES = [
        'draft', 'pending_approval', 'approved', 'opened', 'amended',
        'documents_received', 'documents_accepted', 'payment_made', 'closed'
    ]
    
    # Currencies for LC
    LC_CURRENCIES = ['USD', 'EUR', 'CNY', 'TRY', 'GBP']
    
    # Tenor Types
    TENOR_TYPES = ['sight', 'usance_30', 'usance_60', 'usance_90', 'usance_120']
    
    # Incoterms
    INCOTERMS = ['FOB', 'CFR', 'CIF', 'EXW', 'FCA', 'CPT', 'CIP', 'DAP', 'DAT', 'DDP']
    
    def __init__(self, seed: Optional[int] = None):
        super().__init__(locale='en_US', seed=seed)
    
    def generate_lc_number(self, index: int, year: int = None) -> str:
        """Generate LC number. Format: LC-YYYY-XXXXX"""
        year = year or datetime.now().year
        return f"LC-{year}-{str(index).zfill(5)}"
    
    def generate_proforma_invoice_ref(self) -> str:
        """Generate Proforma Invoice reference."""
        return f"PI-{random.randint(2020, 2026)}-{random.randint(1000, 9999)}"
    
    def generate(self, count: int, vendors: List[Dict] = None, **kwargs) -> List[Dict[str, Any]]:
        """Generate LC records."""
        lcs = []
        
        # Filter to international vendors only
        if vendors:
            intl_vendors = [v for v in vendors if not v.get('is_local', True)]
            if not intl_vendors:
                intl_vendors = vendors
        else:
            intl_vendors = []
        
        for i in range(count):
            vendor = random.choice(intl_vendors) if intl_vendors else None
            lc = self._generate_lc(i + 1, vendor)
            lcs.append(lc)
        
        self.generated_records = lcs
        return lcs
    
    def _generate_lc(self, index: int, vendor: Optional[Dict] = None) -> Dict[str, Any]:
        """Generate a single LC record."""
        
        # LC Amount (USD) - realistic FMCG import values
        amount_usd = random.choice([
            15000, 25000, 35000, 50000, 75000, 100000, 150000, 
            200000, 250000, 300000, 500000
        ])
        
        currency = vendor.get('currency', 'USD') if vendor else random.choice(self.LC_CURRENCIES)
        
        # Convert to BDT (approximate rate)
        rates = {'USD': 110, 'EUR': 120, 'CNY': 15.5, 'TRY': 3.5, 'GBP': 140}
        amount_bdt = amount_usd * rates.get(currency, 110)
        
        # LC Dates
        application_date = self.fake.date_between(start_date='-2y', end_date='today')
        
        # LC validity (typically 90-180 days from opening)
        validity_days = random.choice([60, 90, 120, 150, 180])
        expiry_date = application_date + timedelta(days=validity_days)
        
        # Shipment date (before expiry)
        latest_shipment = expiry_date - timedelta(days=15)
        
        # Banks
        advising_bank = random.choice(LC_BANKS)
        opening_bank = random.choice(BangladeshData.BANKS[:5])
        
        # Ports
        pol = random.choice(PORTS)
        pod = next((p for p in PORTS if p['type'] == 'sea'), PORTS[0])
        
        # Status
        status = random.choices(
            self.LC_STATUSES,
            weights=[5, 5, 10, 25, 10, 15, 15, 10, 5]
        )[0]
        
        # Documents list
        documents_required = random.sample([
            'Commercial Invoice', 'Bill of Lading', 'Packing List',
            'Certificate of Origin', 'Insurance Certificate', 'Inspection Certificate',
            'Beneficiary Certificate', 'GSP Certificate', 'Weight List'
        ], k=random.randint(4, 7))
        
        return {
            'lc_number': self.generate_lc_number(index),
            'pi_number': self.generate_proforma_invoice_ref(),
            'lc_type': random.choice(self.LC_TYPES),
            'status': status,
            'currency': currency,
            'amount': amount_usd,
            'amount_bdt': amount_bdt,
            'tolerance_plus': 10,
            'tolerance_minus': 10,
            'opening_bank': opening_bank['name'],
            'opening_bank_swift': opening_bank['swift'],
            'advising_bank': advising_bank,
            'vendor_name': vendor['name'] if vendor else 'International Supplier Ltd',
            'vendor_country': vendor['country'] if vendor else 'Turkey',
            'application_date': application_date.strftime('%Y-%m-%d'),
            'expiry_date': expiry_date.strftime('%Y-%m-%d'),
            'latest_shipment_date': latest_shipment.strftime('%Y-%m-%d'),
            'port_of_loading': pol['name'],
            'port_of_discharge': pod['name'],
            'incoterm': random.choice(self.INCOTERMS),
            'tenor_type': random.choice(self.TENOR_TYPES),
            'c_f_agent': random.choice(CF_AGENTS),
            'insurance_company': random.choice(INSURANCE_COMPANIES),
            'shipping_line': random.choice(SHIPPING_LINES),
            'documents_required': ', '.join(documents_required),
            'amendment_count': random.choices([0, 1, 2, 3], weights=[60, 25, 10, 5])[0],
        }


if __name__ == '__main__':
    gen = LCGenerator(seed=42)
    lcs = gen.generate(10)
    
    print("Sample LCs:")
    for lc in lcs[:5]:
        print(f"  {lc['lc_number']}: {lc['currency']} {lc['amount']:,}")
        print(f"    Vendor: {lc['vendor_name']} ({lc['vendor_country']})")
        print()
```

### 5.10 Transaction Generator

```python
# generators/transaction_generator.py
"""Transaction test data generator for Smart Distribution ERP."""

import random
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from generators.base_generator import BaseGenerator


class TransactionGenerator(BaseGenerator):
    """Generator for transactional data (SO, PO, Invoices, etc.)."""
    
    SO_STATUSES = ['draft', 'sent', 'sale', 'done', 'cancel']
    PO_STATUSES = ['draft', 'sent', 'to_approve', 'purchase', 'done', 'cancel']
    INVOICE_STATUSES = ['draft', 'posted', 'cancel']
    PAYMENT_METHODS = ['cash', 'bank_transfer', 'check', 'mobile_banking', 'lc']
    
    def __init__(self, seed: Optional[int] = None):
        super().__init__(locale='en_US', seed=seed)
    
    def generate_so_number(self, index: int, year: int = None) -> str:
        year = year or datetime.now().year
        return f"SO{year}{str(index).zfill(5)}"
    
    def generate_po_number(self, index: int, year: int = None) -> str:
        year = year or datetime.now().year
        return f"PO{year}{str(index).zfill(5)}"
    
    def generate_invoice_number(self, index: int, year: int = None) -> str:
        year = year or datetime.now().year
        return f"INV{year}{str(index).zfill(5)}"
    
    def generate_sales_orders(self, count: int, customers: List[Dict], products: List[Dict]) -> List[Dict]:
        """Generate sales orders."""
        orders = []
        
        for i in range(count):
            customer = random.choice(customers)
            order = self._generate_sales_order(i + 1, customer, products)
            orders.append(order)
        
        return orders
    
    def _generate_sales_order(self, index: int, customer: Dict, products: List[Dict]) -> Dict[str, Any]:
        """Generate a single sales order."""
        num_lines = random.randint(2, 8)
        order_lines = []
        total_amount = 0
        
        selected_products = random.sample(products, min(num_lines, len(products)))
        
        for product in selected_products:
            quantity = random.randint(1, 50)
            unit_price = product.get('sale_price', 100)
            discount = random.choice([0, 0, 0, 5, 10, 15])
            line_total = quantity * unit_price * (1 - discount/100)
            
            order_lines.append({
                'product_code': product.get('code', ''),
                'product_name': product.get('name', ''),
                'quantity': quantity,
                'uom': product.get('uom', 'pieces'),
                'unit_price': unit_price,
                'discount_percent': discount,
                'line_total': round(line_total, 2)
            })
            
            total_amount += line_total
        
        # VAT 15%
        vat_amount = total_amount * 0.15
        grand_total = total_amount + vat_amount
        
        order_date = self.fake.date_between(start_date='-1y', end_date='today')
        
        return {
            'order_number': self.generate_so_number(index),
            'customer_code': customer.get('code', ''),
            'customer_name': customer.get('name', ''),
            'order_date': order_date.strftime('%Y-%m-%d'),
            'delivery_date': (order_date + timedelta(days=random.randint(1, 7))).strftime('%Y-%m-%d'),
            'status': random.choices(self.SO_STATUSES, weights=[5, 10, 60, 20, 5])[0],
            'payment_terms': customer.get('payment_terms', '30 Days'),
            'subtotal': round(total_amount, 2),
            'vat_amount': round(vat_amount, 2),
            'total_amount': round(grand_total, 2),
            'currency': 'BDT',
            'salesperson': self.fake.name(),
            'warehouse': random.choice(['Dhaka Main', 'Chittagong', 'Gazipur']),
            'lines': order_lines,
        }
    
    def generate_purchase_orders(self, count: int, vendors: List[Dict], products: List[Dict]) -> List[Dict]:
        """Generate purchase orders."""
        orders = []
        
        for i in range(count):
            vendor = random.choice(vendors)
            order = self._generate_purchase_order(i + 1, vendor, products)
            orders.append(order)
        
        return orders
    
    def _generate_purchase_order(self, index: int, vendor: Dict, products: List[Dict]) -> Dict[str, Any]:
        """Generate a single purchase order."""
        num_lines = random.randint(2, 6)
        order_lines = []
        total_amount = 0
        
        selected_products = random.sample(products, min(num_lines, len(products)))
        
        for product in selected_products:
            quantity = random.randint(50, 500)
            unit_price = product.get('cost_price', 80)
            line_total = quantity * unit_price
            
            order_lines.append({
                'product_code': product.get('code', ''),
                'product_name': product.get('name', ''),
                'quantity': quantity,
                'uom': product.get('uom', 'pieces'),
                'unit_price': unit_price,
                'line_total': round(line_total, 2)
            })
            
            total_amount += line_total
        
        order_date = self.fake.date_between(start_date='-1y', end_date='today')
        
        return {
            'order_number': self.generate_po_number(index),
            'vendor_code': vendor.get('code', ''),
            'vendor_name': vendor.get('name', ''),
            'order_date': order_date.strftime('%Y-%m-%d'),
            'expected_date': (order_date + timedelta(days=vendor.get('lead_time_days', 30))).strftime('%Y-%m-%d'),
            'status': random.choices(self.PO_STATUSES, weights=[5, 10, 5, 55, 20, 5])[0],
            'payment_terms': vendor.get('payment_terms', 'LC at Sight'),
            'subtotal': round(total_amount, 2),
            'total_amount': round(total_amount, 2),
            'currency': vendor.get('currency', 'BDT'),
            'buyer': self.fake.name(),
            'incoterm': vendor.get('incoterm', 'CIF'),
            'lines': order_lines,
        }


if __name__ == '__main__':
    gen = TransactionGenerator(seed=42)
    print("Transaction Generator ready")
```

### 5.11 Main Generation Script

```python
# scripts/generate_all.py
"""Main script to generate all test data for Smart Distribution ERP."""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from generators.customer_generator import CustomerGenerator
from generators.vendor_generator import VendorGenerator
from generators.product_generator import ProductGenerator
from generators.employee_generator import EmployeeGenerator
from generators.lc_generator import LCGenerator
from generators.transaction_generator import TransactionGenerator


def ensure_output_dir(base_path: str):
    """Create output directories if they don't exist."""
    dirs = ['json', 'csv', 'sql']
    for d in dirs:
        os.makedirs(os.path.join(base_path, d), exist_ok=True)


def generate_all_data(output_base: str = './output', seed: int = 42):
    """Generate complete test data set."""
    
    ensure_output_dir(output_base)
    
    print("=" * 60)
    print("Smart Distribution ERP Test Data Generation")
    print("=" * 60)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Seed: {seed}")
    print()
    
    # Generate Master Data
    print("[1/6] Generating Customers...")
    customer_gen = CustomerGenerator(seed=seed)
    customers = customer_gen.generate(150)
    customer_gen.export_to_csv(f"{output_base}/csv/customers.csv")
    print(f"      Generated {len(customers)} customers")
    
    print("[2/6] Generating Vendors...")
    vendor_gen = VendorGenerator(seed=seed)
    vendors = vendor_gen.generate(80)
    vendor_gen.export_to_csv(f"{output_base}/csv/vendors.csv")
    print(f"      Generated {len(vendors)} vendors")
    
    print("[3/6] Generating Products...")
    product_gen = ProductGenerator(seed=seed)
    products = product_gen.generate(600)
    product_gen.export_to_csv(f"{output_base}/csv/products.csv")
    print(f"      Generated {len(products)} products")
    
    print("[4/6] Generating Employees...")
    employee_gen = EmployeeGenerator(seed=seed)
    employees = employee_gen.generate(75)
    employee_gen.export_to_csv(f"{output_base}/csv/employees.csv")
    print(f"      Generated {len(employees)} employees")
    
    print("[5/6] Generating LCs...")
    lc_gen = LCGenerator(seed=seed)
    lcs = lc_gen.generate(150, vendors=vendors)
    lc_gen.export_to_csv(f"{output_base}/csv/letters_of_credit.csv")
    print(f"      Generated {len(lcs)} LCs")
    
    # Generate Transactional Data
    print("[6/6] Generating Transactions...")
    trans_gen = TransactionGenerator(seed=seed)
    
    print("      - Sales Orders...")
    sales_orders = trans_gen.generate_sales_orders(1500, customers, products)
    print(f"        {len(sales_orders)} SOs")
    
    print("      - Purchase Orders...")
    purchase_orders = trans_gen.generate_purchase_orders(800, vendors, products)
    print(f"        {len(purchase_orders)} POs")
    
    print()
    print("=" * 60)
    print("Generation Complete!")
    print(f"Output Directory: {output_base}")
    print("=" * 60)


if __name__ == '__main__':
    generate_all_data('./output', 42)
```

---

## 6. Test Data Generation by Entity - SQL Scripts

### 6.1 SQL Script for Bulk Data Insertion

```sql
-- =============================================================================
-- Smart Distribution ERP Test Data - SQL Bulk Insert Scripts
-- Platform: PostgreSQL 15
-- Purpose: Bulk insert test data directly into Odoo database
-- WARNING: Use only in test environments
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. INSERT CHART OF ACCOUNTS
-- -----------------------------------------------------------------------------

BEGIN;

-- Asset Accounts
INSERT INTO account_account (company_id, code, name, user_type_id, internal_type, internal_group, reconcile, create_date)
SELECT 
    1 as company_id,
    acc.code,
    acc.name,
    (SELECT id FROM account_account_type WHERE name = acc.account_type LIMIT 1) as user_type_id,
    acc.internal_type,
    acc.internal_group,
    acc.reconcile,
    NOW() as create_date
FROM (VALUES
    ('100100', 'Cash in Hand', 'Current Assets', 'other', 'asset', false),
    ('100200', 'Bank Accounts', 'Bank and Cash', 'liquidity', 'asset', false),
    ('100300', 'Accounts Receivable', 'Receivable', 'receivable', 'asset', true),
    ('100400', 'Inventory', 'Current Assets', 'other', 'asset', false),
    ('100500', 'LC Margin Deposit', 'Current Assets', 'other', 'asset', false),
    ('110100', 'Land and Building', 'Fixed Assets', 'other', 'asset', false),
    ('110200', 'Machinery and Equipment', 'Fixed Assets', 'other', 'asset', false)
) AS acc(code, name, account_type, internal_type, internal_group, reconcile);

-- Liability Accounts
INSERT INTO account_account (company_id, code, name, user_type_id, internal_type, internal_group, reconcile, create_date)
SELECT 
    1, acc.code, acc.name,
    (SELECT id FROM account_account_type WHERE name = acc.account_type LIMIT 1),
    acc.internal_type, acc.internal_group, acc.reconcile, NOW()
FROM (VALUES
    ('200100', 'Accounts Payable', 'Payable', 'payable', 'liability', true),
    ('200200', 'LC Liability', 'Current Liabilities', 'other', 'liability', false),
    ('200300', 'VAT Payable', 'Current Liabilities', 'other', 'liability', false),
    ('200400', 'AIT Payable', 'Current Liabilities', 'other', 'liability', false),
    ('210100', 'Long Term Loans', 'Non-current Liabilities', 'other', 'liability', false)
) AS acc(code, name, account_type, internal_type, internal_group, reconcile);

COMMIT;

-- -----------------------------------------------------------------------------
-- 2. INSERT WAREHOUSES AND LOCATIONS
-- -----------------------------------------------------------------------------

BEGIN;

INSERT INTO stock_location (name, complete_name, usage, location_id, company_id, create_date)
VALUES 
    ('Dhaka Main', 'Physical Locations/Dhaka Main', 'view', NULL, 1, NOW()),
    ('Chittagong', 'Physical Locations/Chittagong', 'view', NULL, 1, NOW()),
    ('Gazipur', 'Physical Locations/Gazipur', 'view', NULL, 1, NOW()),
    ('Stock', 'Physical Locations/Dhaka Main/Stock', 'internal', 1, 1, NOW()),
    ('Transit', 'Physical Locations/Transit', 'transit', NULL, 1, NOW());

COMMIT;

-- -----------------------------------------------------------------------------
-- 3. INSERT UOMs
-- -----------------------------------------------------------------------------

BEGIN;

INSERT INTO uom_uom (name, category_id, factor, rounding, uom_type, active, create_date)
SELECT 
    uom.name,
    (SELECT id FROM uom_category WHERE name = uom.category LIMIT 1),
    uom.factor,
    0.001,
    'reference',
    true,
    NOW()
FROM (VALUES
    ('Pieces', 'Unit', 1.0),
    ('Dozen', 'Unit', 12.0),
    ('Kilogram', 'Weight', 1.0),
    ('Carton', 'Box', 1.0),
    ('Pack', 'Packaging', 1.0)
) AS uom(name, category, factor);

COMMIT;

-- -----------------------------------------------------------------------------
-- 4. CREATE SEQUENCE FOR DOCUMENT NUMBERS
-- -----------------------------------------------------------------------------

BEGIN;

CREATE SEQUENCE IF NOT EXISTS seq_lc_number START 1;
CREATE SEQUENCE IF NOT EXISTS seq_so_number START 1;
CREATE SEQUENCE IF NOT EXISTS seq_po_number START 1;

COMMIT;
```

### 6.2 SQL Script for Test Data Cleanup

```sql
-- =============================================================================
-- Smart Distribution ERP - Test Data Cleanup Script
-- WARNING: Only run in test environments!
-- =============================================================================

BEGIN;

-- Delete Transaction Data
DELETE FROM account_partial_reconcile;
DELETE FROM account_payment;
DELETE FROM account_move_line;
DELETE FROM account_move WHERE id > 0;

DELETE FROM stock_move_line;
DELETE FROM stock_move;
DELETE FROM stock_picking;
DELETE FROM purchase_order_line;
DELETE FROM purchase_order WHERE id > 0;
DELETE FROM sale_order_line;
DELETE FROM sale_order WHERE id > 0;

-- Delete LC Data
DELETE FROM lc_amendment;
DELETE FROM lc_management WHERE id > 0;

-- Reset sequences
ALTER SEQUENCE seq_lc_number RESTART WITH 1;
ALTER SEQUENCE seq_so_number RESTART WITH 1;
ALTER SEQUENCE seq_po_number RESTART WITH 1;

COMMIT;

-- Vacuum to reclaim space
VACUUM ANALYZE;
```

---

## 7. Test Data Maintenance

### 7.1 Data Refresh Strategy

| Environment | Refresh Frequency | Procedure | Responsible |
|-------------|-------------------|-----------|-------------|
| **Development** | Weekly | Automated refresh via script | Developer |
| **Integration Testing** | Per Sprint | Full dataset refresh after sprint planning | QA Lead |
| **System Testing** | Per Release | Complete regeneration before test cycle | QA Team |
| **UAT** | Per UAT Phase | Controlled refresh with stakeholder approval | Project Manager |
| **Performance Testing** | Per Cycle | Scale data as needed for test scenario | Performance Engineer |

### 7.2 Data Backup and Restore

```bash
#!/bin/bash
# backup_test_data.sh - Automated backup script for test data

DB_NAME="smart_distribution_test"
BACKUP_DIR="/backup/test_data"
RETENTION_DAYS=30
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Full database backup
pg_dump -h localhost -U odoo $DB_NAME | gzip > $BACKUP_DIR/${DB_NAME}_full_${DATE}.sql.gz

# Cleanup old backups
find $BACKUP_DIR -name "*.gz" -mtime +$RETENTION_DAYS -delete

echo "Backup completed: ${DATE}"
```

---

## 8. Test Data Security

### 8.1 Security Requirements

| Requirement | Implementation | Verification |
|-------------|----------------|--------------|
| No Production PII | Synthetic data generation | Automated scan for production patterns |
| Data Anonymization | Faker library + custom generators | Manual spot-checks |
| Financial Data Masking | Randomized values within ranges | Variance analysis |
| Access Control | Role-based access to test environments | Quarterly audit |

### 8.2 Anonymization Techniques

| Data Type | Technique | Example |
|-----------|-----------|---------|
| **Names** | Faker library generation | "John Doe" to "Mohammad Rahim" |
| **Phone Numbers** | Random generation with valid format | Real number to "+8801712345678" |
| **NID/TIN** | Random generation with check digits | Real NID to "1234567890123" |
| **Addresses** | Random selection from address pool | Real address to "House 45, Gulshan" |
| **Financial Amounts** | Perturbation (10-20%) | BDT 100,000 to BDT 95,000-115,000 |

### 8.3 Access Control Matrix

| Role | Development | Integration | System Test | UAT | Performance |
|------|-------------|-------------|-------------|-----|-------------|
| **Developer** | Full | Read | Read | None | None |
| **QA Engineer** | Read | Full | Full | Read | Full |
| **QA Lead** | Admin | Admin | Admin | Full | Admin |
| **Business Analyst** | None | Read | Read | Full | Read |

### 8.4 Data Retention Policy

| Data Type | Retention Period | Disposal Method |
|-----------|------------------|-----------------|
| Generated Test Data | Until next refresh | Secure deletion |
| Test Results with Data | 1 year | Archive then delete |
| Data Generation Logs | 2 years | Standard deletion |
| Backup Files | 30 days | Secure wipe |

---

## 9. Test Data Tools

### 9.1 Tool Inventory

| Tool | Purpose | License |
|------|---------|---------|
| **Faker** | Synthetic data generation | MIT |
| **factory_boy** | Complex object factories | MIT |
| **pandas** | Data manipulation | BSD |
| **psycopg2** | PostgreSQL access | LGPL |
| **pgAdmin** | Database management | PostgreSQL |

### 9.2 Odoo Demo Data Extension

```python
# __manifest__.py snippet for test data module
{
    'name': 'Smart Distribution Test Data',
    'version': '1.0',
    'depends': ['base', 'sale', 'purchase', 'stock', 'account'],
    'data': [
        'data/res_partner_demo.xml',
        'data/product_product_demo.xml',
        'data/sale_order_demo.xml',
    ],
    'demo': [
        'demo/smart_distribution_demo.xml',
    ],
}
```

---

## 10. Test Data Templates

### 10.1 Customer Import Template

```csv
name,is_company,street,city,zip,country_id,phone,mobile,email,vat,property_payment_term_id,credit_limit,customer_rank
Royal Trading Limited,True,"House 45, Road 12, Gulshan",Dhaka,1212,Bangladesh,+88029876543,+8801712345678,info@royaltrading.com.bd,00123456789,30 Days,500000,1
Ahmed Enterprise,True,"Plot 78, Block B, Mohammadpur",Dhaka,1207,Bangladesh,+88029123456,+8801812345678,contact@ahmedenterprise.com,00234567890,45 Days,1000000,1
Golden Distribution Ltd,True,"67 Motijheel C/A",Dhaka,1000,Bangladesh,+88029567890,+8801912345678,sales@goldendistribution.com,00345678901,15 Days,250000,1
Popular Store,True,"Shop 12, New Market",Dhaka,1205,Bangladesh,+88028654321,+8801612345678,popular@example.com,00456789012,Immediate,0,1
Modern Traders,True,"Rahimafrooz Tower, 6th Floor",Dhaka,1207,Bangladesh,+88025123456,+8801512345678,info@moderntraders.com.bd,00567890123,30 Days,750000,1
```

### 10.2 Product Import Template

```csv
name,default_code,barcode,categ_id,type,uom_id,uom_po_id,list_price,standard_price,weight,volume,sale_ok,purchase_ok,tracking,hs_code
SmartBaby Premium Baby Wipes 80 Sheets,BC-0001,8941234567890,Baby Care,product,Pack,Pack,150,100,0.5,0.002,True,True,lot,3401.11.00
SmartBaby Baby Diapers Large 56pcs,BC-0002,8941234567891,Baby Care,product,Pack,Pack,850,600,1.2,0.005,True,True,lot,9619.00.00
SmartCare Adult Diapers Medium 10pcs,AC-0001,8941234567892,Adult Care,product,Pack,Pack,450,320,0.8,0.003,True,True,lot,9619.00.00
Ermani Air Freshener Lavender 300ml,HH-0001,8941234567894,Household,product,Pieces,Pieces,350,250,0.35,0.0004,True,True,none,3307.90.00
SmartFresh Body Spray Cool 200ml,PC-0001,8941234567896,Personal Care,product,Pieces,Pieces,420,295,0.25,0.0003,True,True,none,3307.41.00
```

### 10.3 Chart of Accounts Template

```csv
 code,name,account_type,reconcile
100100,Cash in Hand,Asset Current,FALSE
100200,BRAC Bank Current Account,Bank and Cash,FALSE
100300,Accounts Receivable,Receivable,TRUE
100400,Inventory,Asset Current,FALSE
100500,LC Margin Deposit,Asset Current,FALSE
200100,Accounts Payable,Payable,TRUE
200200,LC Liability,Current Liabilities,FALSE
200300,VAT Payable,Current Liabilities,FALSE
200400,AIT Payable,Current Liabilities,FALSE
300100,Sales Revenue - Baby Care,Income,FALSE
300200,Sales Revenue - Adult Care,Income,FALSE
300300,Sales Revenue - Household,Income,FALSE
400100,Cost of Goods Sold,Expenses,FALSE
400200,Freight and Carriage,Expenses,FALSE
400300,Import Duty,Expenses,FALSE
500100,Salaries and Wages,Expenses,FALSE
500200,Rent Expense,Expenses,FALSE
```

### 10.4 LC Data Template

```csv
lc_number,pi_number,vendor_name,currency,amount,opening_bank,advising_bank,application_date,expiry_date,latest_shipment_date,port_of_loading,port_of_discharge,incoterm,tenor_type,partial_shipment,transshipment
LC-2026-00001,PI-TUR-2026-001,ABC Trading Turkey,USD,50000,Dhaka Bank Limited,BRAC Bank Limited,2026-01-15,2026-04-15,2026-03-31,Istanbul Port,Chittagong Sea Port,CIF,sight,allowed,allowed
LC-2026-00002,PI-MAL-2026-003,Global Supplies Malaysia,USD,75000,BRAC Bank Limited,Dutch-Bangla Bank Limited,2026-01-20,2026-05-20,2026-04-30,Port Klang,Chittagong Sea Port,FOB,usance_60,not_allowed,allowed
LC-2026-00003,PI-CYP-2026-002,Mediterranean Exports Ltd,EUR,45000,Eastern Bank Limited,Prime Bank Limited,2026-02-01,2026-06-01,2026-05-15,Limassol Port,Chittagong Sea Port,CFR,usance_90,allowed,allowed
LC-2026-00004,PI-CHN-2026-001,Shanghai Trading Co Ltd,CNY,250000,Standard Chartered Bank Bangladesh,HSBC Bangladesh,2026-02-10,2026-05-10,2026-04-20,Shanghai Port,Chittagong Sea Port,CIF,sight,allowed,not_allowed
LC-2026-00005,PI-IDN-2026-001,PT Indo Trading,USD,35000,Dutch-Bangla Bank Limited,BRAC Bank Limited,2026-02-15,2026-06-15,2026-05-30,Tanjung Priok,Chittagong Sea Port,FOB,usance_30,allowed,allowed
```

### 10.5 HS Code Master Template

```csv
hs_code,description,customs_duty,regulatory_duty,supplementary_duty,vat,ait,psi,remarks
3307.20.00,Personal deodorants and antiperspirants,25,0,0,15,5,Required,Adult Care Products
3307.30.00,Perfumed bath salts and other bath preparations,25,0,0,15,5,Required,Premium Beauty
3307.41.00,Agarbatti and other odoriferous preparations,25,0,0,15,5,Required,Household Air Fresheners
3307.90.00,Depilatories and other perfumery/cosmetic preparations,25,0,0,15,5,Required,General Cosmetics
3401.11.00,Soap and organic surface-active products,25,0,0,15,5,Required,Personal Care
3401.19.00,Soap in other forms,25,0,0,15,5,Required,Personal Care
4818.20.00,Toilet paper and similar paper,25,0,0,15,5,Required,Paper Products
4818.30.00,Paper handkerchiefs and tissues,25,0,0,15,5,Required,Paper Products
5601.22.00,Wadding and articles of wadding,25,0,0,15,5,Required,Raw Materials
9619.00.00,Sanitary towels and tampons,25,0,0,15,5,Required,Adult Care Products
```

---

## 11. Appendix

### 11.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | QA Lead | Initial version |

### 11.2 References

- [TEST-001] Test Strategy Document
- [FND-003] Development Environment Setup
- [FND-008] Code Review and QA Standards
- [FND-006] Data Migration Strategy

### 11.3 Glossary

| Term | Definition |
|------|------------|
| **PII** | Personally Identifiable Information |
| **LC** | Letter of Credit |
| **Faker** | Python library for generating fake data |
| **HS Code** | Harmonized System Code for customs classification |
| **NID** | National Identity Card (Bangladesh) |
| **BIN** | Business Identification Number (VAT) |
| **TIN** | Tax Identification Number |

---

*Document End*

**Smart Distribution ERP Implementation**  
**Unisoft Solutions**  
*Zero License Cost | Maximum Business Value*
