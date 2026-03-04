# Python Coding Standards - PEP8 and Odoo

**Document ID:** SD-BE-016  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [PEP 8 Compliance](#2-pep-8-compliance)
3. [Odoo-Specific Conventions](#3-odoo-specific-conventions)
4. [Code Layout](#4-code-layout)
5. [Naming Conventions](#5-naming-conventions)
6. [Documentation](#6-documentation)
7. [Type Hints](#7-type-hints)
8. [Linting and Formatting](#8-linting-and-formatting)
9. [Code Review Checklist](#9-code-review-checklist)

---

## 1. Introduction

This document establishes Python coding standards for the Smart Distribution E-Commerce project, combining PEP 8 guidelines with Odoo-specific conventions.

### 1.1 Standards Hierarchy

1. PEP 8 - Python Style Guide
2. OCA Guidelines - Odoo Community Association
3. Project-Specific Conventions

---

## 2. PEP 8 Compliance

### 2.1 Line Length

```python
# Maximum 88 characters (Black formatter default)
# Good
def calculate_total(self, price, quantity, discount):
    return (price * quantity) * (1 - discount)

# Bad - too long
def calculate_total(self, price, quantity, discount, tax_rate, shipping_cost, handling_fee):
    return ((price * quantity) * (1 - discount) * (1 + tax_rate)) + shipping_cost + handling_fee
```

### 2.2 Indentation

```python
# Use 4 spaces per indentation level
class MyClass:
    def my_method(self):
        if condition:
            do_something()
            for item in items:
                process(item)
```

### 2.3 Imports

```python
# Correct import order:
# 1. Standard library
import os
import sys
from datetime import datetime

# 2. Third party
import requests
from PIL import Image

# 3. Odoo
from odoo import models, fields, api
from odoo.exceptions import ValidationError

# 4. Local
from . import utils
from .constants import MAX_SIZE
```

---

## 3. Odoo-Specific Conventions

### 3.1 Model Definition

```python
class SaleOrder(models.Model):
    """
    Sale Order - E-Commerce Extension
    
    Extends base sale.order with e-commerce specific fields.
    """
    
    _inherit = 'sale.order'
    _description = 'Sales Order - E-Commerce Extension'
    
    # Fields first
    ecommerce_channel = fields.Selection([
        ('d2c', 'D2C Website'),
        ('rokomari', 'Rokomari'),
    ], string='Channel')
    
    # Then compute methods
    @api.depends('order_line')
    def _compute_total_weight(self):
        for order in self:
            order.total_weight = sum(
                line.product_id.weight * line.product_uom_qty
                for line in order.order_line
            )
```

### 3.2 Method Order in Models

```python
class MyModel(models.Model):
    # 1. Private attributes
    _name = 'my.model'
    _description = 'My Model'
    
    # 2. Default methods
    @api.model
    def default_get(self, fields):
        return super().default_get(fields)
    
    # 3. Fields
    name = fields.Char()
    
    # 4. Compute and search methods
    @api.depends('name')
    def _compute_display_name(self):
        pass
    
    # 5. Constraints
    @api.constrains('name')
    def _check_name(self):
        pass
    
    # 6. CRUD methods
    @api.model_create_multi
    def create(self, vals_list):
        return super().create(vals_list)
    
    # 7. Action methods
    def action_confirm(self):
        pass
    
    # 8. Business methods
    def process_order(self):
        pass
```

---

## 4. Code Layout

### 4.1 Blank Lines

```python
# Two blank lines between top-level definitions
class ClassOne:
    pass


class ClassTwo:
    pass


# One blank line between methods
class MyClass:
    def method_one(self):
        pass
    
    def method_two(self):
        pass
```

### 4.2 Whitespace

```python
# Good
result = (value1 + value2) * (value3 - value4)
my_list = [1, 2, 3, 4]
my_dict = {'key': 'value', 'key2': 'value2'}

# Bad
result=(value1+value2)*(value3-value4)
my_list=[1,2,3,4]
my_dict = {'key':'value','key2':'value2'}
```

---

## 5. Naming Conventions

### 5.1 Naming Summary

| Type | Convention | Example |
|------|-----------|---------|
| Class | PascalCase | `SaleOrder`, `ProductTemplate` |
| Method/Function | snake_case | `create_order`, `validate_email` |
| Variable | snake_case | `order_line`, `customer_id` |
| Constant | UPPER_SNAKE_CASE | `MAX_RETRIES`, `DEFAULT_TIMEOUT` |
| Private | _leading_underscore | `_validate_input` |

### 5.2 Model Naming

```python
# New models
class EcommerceOrder(models.Model):
    _name = 'sd.ecommerce.order'

# Inherited models (no _name)
class SaleOrder(models.Model):
    _inherit = 'sale.order'
```

### 5.3 Method Naming

```python
# Compute methods
def _compute_field_name(self):
    pass

# Onchange methods
def _onchange_field_name(self):
    pass

# Constraint methods
def _check_constraint_name(self):
    pass

# Action methods
def action_method_name(self):
    pass

# Cron methods
def cron_method_name(self):
    pass
```

---

## 6. Documentation

### 6.1 Docstring Format (Google Style)

```pythonndef process_payment(self, amount, method):
    """
    Process customer payment.
    
    Args:
        amount (float): Payment amount in BDT.
        method (str): Payment method code.
    
    Returns:
        dict: Payment result with status and reference.
    
    Raises:
        ValidationError: If payment amount is invalid.
    
    Example:
        >>> order.process_payment(1000.0, 'bkash')
        {'status': 'success', 'ref': 'PAY123'}
    """
```

### 6.2 Inline Comments

```python
# Good: Explain WHY, not WHAT
# Reduce stock by safety buffer to prevent overselling
available_qty = max(0, qty_available - safety_stock)

# Bad: Obvious comment
# Set x to 1
x = 1
```

---

## 7. Type Hints

### 7.1 Type Hint Usage

```python
from typing import List, Dict, Optional, Union

def process_orders(
    self,
    order_ids: List[int],
    priority: str = 'normal'
) -> Dict[str, Union[bool, str]]:
    """Process multiple orders."""
    result = {'success': True, 'message': ''}
    
    for order_id in order_ids:
        order: Optional[models.Model] = self.browse(order_id)
        if order.exists():
            order.action_process()
    
    return result
```

---

## 8. Linting and Formatting

### 8.1 Tools Configuration

```ini
# .flake8
[flake8]
max-line-length = 88
extend-ignore = E203, W503
exclude = .git,__pycache__,build,dist,*.egg-info
```

```toml
# pyproject.toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
exclude = '''
/(
    \.git
  | \.venv
  | build
  | dist
)/
'''
```

### 8.2 Pre-commit Hooks

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files

  - repo: https://github.com/psf/black
    rev: 24.1.1
    hooks:
      - id: black
        language_version: python3.11

  - repo: https://github.com/pycqa/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
```

---

## 9. Code Review Checklist

### 9.1 Pre-Submission

- [ ] Code follows PEP 8 style
- [ ] Odoo conventions followed
- [ ] All imports organized
- [ ] Docstrings added
- [ ] No debug code
- [ ] No print statements (use logging)
- [ ] Type hints where appropriate
- [ ] No hardcoded values

### 9.2 Quality Checks

- [ ] Methods are focused and small
- [ ] No code duplication (DRY)
- [ ] Proper error handling
- [ ] Security considerations
- [ ] Performance optimized

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Python Coding Standards Document*
