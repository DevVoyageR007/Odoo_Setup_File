# AGENTS.md - Smart Distribution ERP Implementation

> **Document Purpose:** This file contains essential context for AI coding agents working on the Smart Distribution ERP project. Read this document first before making any changes to understand the project structure, conventions, and requirements.

---

## 1. Project Overview

### 1.1 What is this Project?

This is a comprehensive **Enterprise Resource Planning (ERP) system implementation** project for **Smart Distribution (Pvt.) Ltd**, a leading FMCG (Fast-Moving Consumer Goods) import, distribution, and manufacturing company based in Dhaka, Bangladesh.

**Key Facts:**
- **Client:** Smart Distribution (Pvt.) Ltd
- **Implementation Partner:** Unisoft Solutions
- **Platform:** Odoo 19 Community Edition (Zero License Cost)
- **Project Name:** Smart Distribution UniERP Ver 19.00 Implementation
- **Project Start:** April 2026 (Target)
- **Implementation Timeline:** 8 months
- **Budget:** BDT 5.8 Million (one-time) + BDT 800,000 annual maintenance

### 1.2 Business Context

Smart Distribution operates across three business segments:

| Segment | Revenue Share | Description |
|---------|--------------|-------------|
| **Import & Distribution** | 70% (BDT 350M+) | Exclusive distributor for international brands (Cyprus, Turkey, Malaysia, Indonesia, Pakistan) |
| **In-House Manufacturing** | 20% (BDT 100M+) | SmartCare Wet Wipes, Ermani Air Fresheners |
| **Retail & E-commerce** | 10% (BDT 50M+) | Direct sales, partnerships with Rokomari, Othoba, Foodpanda |

**Operational Scale:**
- 70+ users across multiple departments
- 3 warehouse locations
- 500+ SKUs with batch/lot/expiry tracking
- Multi-currency operations (BDT, USD, EUR, CNY)
- Complex Bangladesh import regulations and customs procedures

### 1.3 Project Objectives

The ERP implementation aims to:
- **60% reduction** in LC (Letter of Credit) processing time (7 days → 3 days)
- **95%+ accuracy** in landed cost calculations (currently 70% with Excel)
- **99% inventory accuracy** across all warehouses
- **Same-day financial reporting** (currently 7-10 days)
- Support **3x business growth** over 5 years

---

## 2. Technology Stack

### 2.1 Core Platform

| Component | Technology | Version | License |
|-----------|-----------|---------|---------|
| **ERP Platform** | Odoo Community Edition | 19 | AGPL-3 |
| **Programming Language** | Python | 3.11+ | PSF License |
| **Database** | PostgreSQL | 15 | PostgreSQL License |
| **Operating System** | Ubuntu Server LTS | 24.04 | GPL |
| **Web Server** | Nginx | Latest | BSD 2-Clause |
| **Caching** | Redis | Latest | BSD License |
| **Containerization** | Docker + Kubernetes | Latest | Apache 2.0 |

### 2.2 Frontend Technologies

| Technology | Purpose |
|-----------|---------|
| **OWL Framework 2.x** | Odoo's JavaScript framework for web client |
| **QWeb Templates** | XML-based templating engine |
| **Bootstrap 4.x** | UI component library |
| **Chart.js** | Data visualization |
| **SCSS/CSS** | Styling |

### 2.3 Backend Technologies

| Technology | Purpose |
|-----------|---------|
| **Python 3.11** | Server-side business logic |
| **Odoo ORM** | Object-Relational Mapping |
| **PostgreSQL** | Primary data store |
| **XML-RPC/JSON-RPC** | API protocols |
| **REST API** | External integrations |

### 2.4 Infrastructure & DevOps

| Technology | Purpose |
|-----------|---------|
| **Docker** | Containerization |
| **Kubernetes** | Container orchestration |
| **GitHub Actions** | CI/CD pipeline |
| **Prometheus + Grafana** | Monitoring and observability |
| **Sentry** | Error tracking |

---

## 3. Project Structure

### 3.1 Directory Organization

```
c:\software_project\Smart_Distribution_ERP ver 2\
│
├── AGENTS.md                              # This file - AI agent context
│
├── # Core Requirement Documents
├── Smart_Distribution_ERP_RFP_Document.md         # Request for Proposal
├── Smart_Distribution_ERP_BRD.md                  # Business Requirements Document
├── Smart_Distribution_ERP_URD.md                  # User Requirements Document
├── erp_customization_requirements.md              # Customization requirements
│
├── # Technical Strategy Documents
├── Smart_Distribution_Comprehensive_Technology_Stack.md
├── Smart_Distribution_Technical_Strategy_and_Development_Workflow.md
├── 01_Complete_Technical_Strategy_and_Development_Workflow.md
├── 02_Implementation_Guiding_Documents_List.md
├── Implementation_Guiding_Documents_Master_List.md
│
├── # Utility Scripts
├── extract_pdf.py                         # PDF text extraction utility
├── extracted_content.txt                  # Extracted PDF content
│
├── .claude/                               # Claude-specific settings
│   └── settings.local.json
│
├── DOC/                                   # Documentation directory
│   ├── required_document-submission/      # Vendor submission documents
│   │   ├── 01_Unisoft_Company_Profile.md
│   │   ├── 02_UniERP_Ver_19_Module_List_and_Functions.md
│   │   ├── 04_UniERP_Custom_Module_Development_LC_Landing_Cost.md
│   │   └── SYS-009_Odoo_19_CE_Platform_Overview.md
│   │
│   ├── smart_distribution_business_profile.md
│   └── smart_distribution_website_analysis.md
│
├── odoo_19_doc/                           # Odoo 19 documentation
│   ├── Odoo_19_Community_Edition_Documentation_Part1.md
│   ├── Odoo_19_Community_Edition_Documentation_Part2.md
│   ├── Odoo_19_Community_Edition_Documentation_Part3.md
│   └── Odoo_19_Community_Edition_Documentation_Part4.md
│
├── project_implementation_document/       # Implementation documents by phase
│   ├── Phase_1/                           # Foundation Documents
│   │   ├── FND-001_System_Architecture_Document.md
│   │   ├── FND-002_Security_Architecture_Guide.md
│   │   ├── FND-003_Development_Environment_Setup.md
│   │   ├── FND-004_Infrastructure_Architecture.md
│   │   ├── FND-005_Performance_Optimization_Guide.md
│   │   ├── FND-006_Data_Migration_Strategy.md
│   │   ├── FND-007_Project_Management_Agile_Workflow.md
│   │   └── FND-008_Code_Review_QA_Standards.md
│   └── Phase_2/                           # Module Specifications (future)
│
└── unisoft_business_profile_book.md       # Vendor profile
```

### 3.2 Document Classification

| Category | Purpose | Location |
|----------|---------|----------|
| **Client Requirements** | RFP, BRD, URD - Source of truth for requirements | Root directory |
| **Technical Strategy** | Architecture decisions, technology stack | Root directory |
| **Vendor Documents** | Company profile, module lists, platform overview | `DOC/required_document-submission/` |
| **Odoo Documentation** | Platform-specific documentation | `odoo_19_doc/` |
| **Implementation Docs** | Phase-based technical specifications | `project_implementation_document/Phase_X/` |

---

## 4. Module Architecture

### 4.1 Core Odoo Modules (10)

| Module | Purpose | Users |
|--------|---------|-------|
| **Sales & CRM** | Lead management, quotations, sales orders | Sales team (20) |
| **Purchase Management** | Purchase orders, vendor management | Procurement (5) |
| **Inventory & Warehouse** | Multi-location stock, batch/lot tracking | Warehouse (15) |
| **Manufacturing (MRP)** | BOM, work orders, production planning | Production (10) |
| **Accounting & Finance** | GL, AP, AR, financial reporting | Finance (8) |
| **Human Resources & Payroll** | Employee management, attendance, payroll | HR (5) |
| **Project Management** | Project tracking, timesheets | Management (5) |
| **Quality Control** | Quality checks, inspections | QC (3) |
| **Maintenance** | Equipment maintenance, work orders | Maintenance (3) |
| **Website & E-commerce** | Online store, customer portal | Marketing (3) |

### 4.2 Custom Modules to Develop (5)

| Module | Description | Priority |
|--------|-------------|----------|
| **LC Management Module** | Complete Letter of Credit lifecycle automation | Critical |
| **Landing Cost Calculator** | Bangladesh customs duty calculation engine | Critical |
| **Credit Control Workflow** | Advanced customer credit management | Critical |
| **Bangladesh VAT/AIT Compliance** | Tax compliance automation (Mushak forms) | Critical |
| **Mobile Sales Application** | Field sales force automation | High |

---

## 5. Development Team Structure

### 5.1 Team Composition

**3-Member Full-Stack Team:**

```
┌────────────────────────────────────┐
│          TEAM LEAD                 │
│      (Senior Full-Stack)           │
│  Architecture | Code Review        │
│  50% Coding + 50% Leadership       │
└────────────────┬───────────────────┘
                 │
       ┌─────────┴─────────┐
       │                   │
┌──────▼──────┐       ┌────▼──────────┐
│ DEVELOPER 1  │       │ DEVELOPER 2   │
│Backend Focus │       │Frontend Focus │
│Python/ORM    │       │OWL/JS/QWeb    │
│PostgreSQL    │       │UI/UX Design   │
│API Dev       │       │Reports        │
└──────────────┘       └───────────────┘
```

### 5.2 Role Responsibilities

| Role | Primary Focus | Time Allocation |
|------|--------------|-----------------|
| **Team Lead** | Architecture, Code Review, Complex Modules | 50% Code, 20% Review, 15% Planning, 10% Coordination, 5% Stakeholder Mgmt |
| **Developer 1 (Backend)** | Python/Odoo Models, Business Logic, Database, APIs | 70% Development, 15% Testing, 10% Code Review, 5% Documentation |
| **Developer 2 (Frontend)** | OWL Components, QWeb Templates, Reports, UI/UX | 70% Development, 15% Testing, 10% Code Review, 5% Documentation |

---

## 6. Development Environment Setup

### 6.1 Recommended Setup Approaches

| Approach | Best For | Complexity | Performance |
|----------|----------|------------|-------------|
| **Native Ubuntu 24.04** | Primary development, maximum performance | Medium | Excellent |
| **Windows 11 + WSL2** | Windows-native developers, corporate environments | Medium | Very Good |
| **Docker-Only** | Quick setup, consistent environments, CI/CD | Low | Good |

**Recommendation:** Native Ubuntu 24.04 LTS is the preferred development platform.

### 6.2 System Requirements

**Minimum Workstation Specifications:**
- **CPU:** Intel Core i5 / AMD Ryzen 5 (8+ cores recommended)
- **RAM:** 16 GB minimum (32 GB recommended for database + containers)
- **Storage:** 256 GB SSD (NVMe recommended)
- **OS:** Ubuntu 24.04 LTS (preferred) or Windows 11 with WSL2

### 6.3 Software Prerequisites

```bash
# Core Development Stack
Python 3.11+          # Programming language
PostgreSQL 15         # Database
Git 2.40+             # Version control
Docker 24.x           # Containerization
Docker Compose 2.x    # Multi-container orchestration
Node.js 18.x          # Frontend build tools

# IDE (Recommended)
VS Code with extensions:
- Python extension
- Odoo snippets
- PostgreSQL tools
- Docker extension
```

### 6.4 Odoo 19 CE Installation Steps

Refer to `project_implementation_document/Phase_1/FND-003_Development_Environment_Setup.md` for detailed setup instructions.

**Quick Reference:**
1. Install Python 3.11 and pip
2. Install PostgreSQL 15 and create `odoo` user
3. Clone Odoo 19 CE repository
4. Install Python dependencies from `requirements.txt`
5. Configure `odoo.conf`
6. Initialize database and run server

---

## 7. Coding Standards and Conventions

### 7.1 Python Coding Standards

**Follow PEP 8 and OCA (Odoo Community Association) Guidelines:**

| Standard | Rule |
|----------|------|
| **Line Length** | 88 characters (Black formatter default) |
| **Indentation** | 4 spaces (no tabs) |
| **Imports** | Grouped: stdlib, third-party, odoo, local |
| **Naming** | `snake_case` for variables/functions, `PascalCase` for classes |
| **Docstrings** | Google style docstrings for all public methods |

**Example:**
```python
# Good
class LcManagement(models.Model):
    """Letter of Credit Management Module.
    
    This module handles the complete lifecycle of LCs including
    creation, amendment, and closure.
    """
    
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    
    name = fields.Char(string='LC Number', required=True)
    amount = fields.Monetary(string='LC Amount', currency_field='currency_id')
```

### 7.2 Odoo-Specific Conventions

**Model Definition:**
```python
class ResPartner(models.Model):
    _inherit = 'res.partner'  # Use _inherit for extending existing models
    
    # Fields should have clear names with proper string labels
    custom_field = fields.Char(
        string='Custom Field',
        help='Description of what this field does',
        required=True,
        index=True,  # Index fields used in searches
    )
```

**Method Naming:**
- `_compute_*` - Computed field methods
- `_onchange_*` - Onchange handlers
- `_check_*` - Constraint validation methods
- `action_*` - User-triggered actions (buttons)
- `cron_*` - Scheduled job methods

### 7.3 XML View Conventions

```xml
<!-- Use clear IDs with module prefix -->
<record id="view_lc_management_tree" model="ir.ui.view">
    <field name="name">lc.management.tree</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <tree string="LC Management">
            <!-- Fields in logical order -->
            <field name="name"/>
            <field name="partner_id"/>
            <field name="amount"/>
            <field name="state"/>
        </tree>
    </field>
</record>
```

### 7.4 Git Workflow

**Branch Naming Convention:**
```
feature/SD-001-lc-management-module
bugfix/SD-045-credit-limit-calculation
hotfix/SD-099-production-invoice-error
docs/SD-120-api-documentation-update
```

**Commit Message Format:**
```
[TYPE] Brief description (50 chars or less)

Detailed explanation if needed, wrapped at 72 characters.
Can include multiple paragraphs.

References: SD-001, SD-002
```

**Types:** `FEATURE`, `BUGFIX`, `HOTFIX`, `DOCS`, `REFACTOR`, `TEST`, `CHORE`

---

## 8. Testing Strategy

### 8.1 Testing Pyramid

| Test Type | Target Coverage | Tools |
|-----------|----------------|-------|
| **Unit Tests** | ≥ 90% | Python `unittest`, Odoo `TransactionCase` |
| **Integration Tests** | ≥ 80% | Odoo `HttpCase`, API testing |
| **End-to-End Tests** | Critical paths only | Playwright, Selenium |

### 8.2 Unit Test Example

```python
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError

class TestLcManagement(TransactionCase):
    """Test cases for LC Management module."""
    
    def setUp(self):
        super(TestLcManagement, self).setUp()
        self.LcManagement = self.env['lc.management']
        self.partner = self.env.ref('base.res_partner_1')
    
    def test_lc_creation(self):
        """Test basic LC creation."""
        lc = self.LcManagement.create({
            'name': 'LC-2026-001',
            'partner_id': self.partner.id,
            'amount': 50000.00,
            'currency_id': self.env.ref('base.USD').id,
        })
        self.assertEqual(lc.state, 'draft')
        self.assertTrue(lc.name.startswith('LC-'))
    
    def test_lc_amount_validation(self):
        """Test LC amount must be positive."""
        with self.assertRaises(ValidationError):
            self.LcManagement.create({
                'name': 'LC-2026-002',
                'partner_id': self.partner.id,
                'amount': -1000.00,  # Invalid: negative amount
            })
```

### 8.3 Running Tests

```bash
# Run all tests for a module
./odoo-bin -d smart_distribution_test --test-enable -i lc_management --stop-after-init

# Run specific test class
./odoo-bin -d smart_distribution_test --test-enable -i lc_management --test-tags /lc_management:TestLcManagement

# Run with coverage
coverage run --source=./addons/lc_management ./odoo-bin -d test_db --test-enable -i lc_management --stop-after-init
coverage report -m
```

---

## 9. Quality Assurance

### 9.1 Quality Objectives

| Objective | Target | Measurement |
|-----------|--------|-------------|
| Backend Code Coverage | ≥ 90% | coverage.py reports |
| Frontend Code Coverage | ≥ 80% | Jest/Istanbul reports |
| Code Review Turnaround | ≤ 24 hours | GitHub PR metrics |
| Critical Defect Density | 0 per release | Production defect tracking |
| Major Defect Density | ≤ 2 per 1000 LOC | QA defect reports |
| Cyclomatic Complexity | ≤ 10 per function | Pylint/ESLint analysis |
| Security Vulnerabilities | 0 critical/high | Snyk/Bandit scans |

### 9.2 Code Review Checklist

**Before Submitting PR:**
- [ ] All tests pass locally
- [ ] Code coverage meets requirements (≥90%)
- [ ] Static analysis passes (Pylint, flake8)
- [ ] Security scan clean (Bandit, Snyk)
- [ ] Documentation updated (docstrings, README)
- [ ] No hardcoded credentials or secrets
- [ ] Proper error handling implemented
- [ ] SQL queries optimized (no N+1 queries)

**Review Focus Areas:**
1. **Correctness** - Logic, edge cases, error handling
2. **Security** - Input validation, SQL injection, XSS
3. **Performance** - Query optimization, caching
4. **Maintainability** - Code clarity, comments, structure
5. **Testing** - Coverage, test quality

### 9.3 Static Analysis Tools

```bash
# Python linting
pylint --rcfile=.pylintrc addons/lc_management/
flake8 addons/lc_management/
black --check addons/lc_management/

# Security scanning
bandit -r addons/lc_management/
safety check

# Odoo-specific
oca-odoo-lint addons/lc_management/
```

---

## 10. Security Considerations

### 10.1 Security Architecture Principles

1. **Zero Trust** - Never trust, always verify
2. **Defense in Depth** - Multiple security layers
3. **Least Privilege** - Minimal permissions required
4. **Secure by Default** - Secure configurations out of the box

### 10.2 Security Requirements

| Layer | Requirements |
|-------|-------------|
| **Authentication** | Strong passwords, 2FA for admins, session timeout |
| **Authorization** | RBAC with Odoo groups, field-level access control |
| **Data Protection** | Encryption at rest (PostgreSQL TDE), TLS 1.3 in transit |
| **Input Validation** | SQL injection prevention, XSS protection, CSRF tokens |
| **Audit Logging** | All financial transactions logged, user action tracking |

### 10.3 Secure Coding Practices

**Never:**
- Use raw SQL without parameterization
- Trust user input without validation
- Store passwords or secrets in code
- Log sensitive information (PII, credentials)

**Always:**
- Use Odoo ORM for database operations
- Sanitize user inputs with `markup` or `html_escape`
- Store secrets in environment variables or Odoo config
- Use parameterized queries: `env.cr.execute("SELECT * FROM table WHERE id = %s", (id,))`

---

## 11. Deployment Architecture

### 11.1 Environment Strategy

| Environment | Purpose | URL Pattern |
|-------------|---------|-------------|
| **Development** | Local development, feature testing | localhost:8069 |
| **Staging** | Integration testing, UAT | staging.smartdistributionbd.com |
| **Production** | Live system | erp.smartdistributionbd.com |

### 11.2 Container Deployment

**Docker Compose (Development):**
```yaml
version: '3.8'
services:
  web:
    build: ./odoo
    ports:
      - "8069:8069"
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=${DB_PASSWORD}
    volumes:
      - ./addons:/mnt/extra-addons
  
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=${DB_PASSWORD}
      - POSTGRES_USER=odoo
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
```

### 11.3 Production Deployment

- **Kubernetes cluster** with 3+ worker nodes
- **Nginx Ingress Controller** with SSL termination
- **PostgreSQL** with master-slave replication
- **Redis** for session storage and caching
- **Automated backups** to S3-compatible storage

---

## 12. Key Reference Documents

### 12.1 Must-Read Documents (Priority Order)

1. **Smart_Distribution_ERP_RFP_Document.md** - Project requirements and scope
2. **Smart_Distribution_ERP_BRD.md** - Business requirements
3. **Smart_Distribution_ERP_URD.md** - User requirements and acceptance criteria
4. **erp_customization_requirements.md** - Specific customizations needed
5. **Smart_Distribution_Comprehensive_Technology_Stack.md** - Technology decisions
6. **project_implementation_document/Phase_1/FND-001_System_Architecture_Document.md** - Architecture
7. **project_implementation_document/Phase_1/FND-003_Development_Environment_Setup.md** - Dev setup
8. **project_implementation_document/Phase_1/FND-008_Code_Review_QA_Standards.md** - Quality standards

### 12.2 Document Status

| Document | Status | Location |
|----------|--------|----------|
| RFP | ✅ Complete | Root |
| BRD | ✅ Complete | Root |
| URD | ✅ Complete | Root |
| Technology Stack | ✅ Complete | Root |
| FND-001 System Architecture | ✅ Complete | Phase_1/ |
| FND-003 Development Environment | ✅ Complete | Phase_1/ |
| FND-008 Code Review Standards | ✅ Complete | Phase_1/ |
| Module Specifications | ⏳ Pending | Phase_2/ (future) |

---

## 13. Common Tasks

### 13.1 Creating a New Module

```bash
# 1. Create module structure
mkdir -p addons/sd_custom_module/{models,views,controllers,security,data,static}

# 2. Create __manifest__.py
# 3. Create __init__.py files
# 4. Define models in models/
# 5. Create views in views/
# 6. Add security rules in security/
# 7. Update module list and install
```

### 13.2 Adding a New Field to Existing Model

```python
# In models/res_partner.py
from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    # New field
    credit_limit_override = fields.Boolean(
        string='Credit Limit Override',
        help='If checked, allows exceeding credit limit',
        default=False,
        groups='account.group_account_manager',
    )
```

### 13.3 Creating a Report

```python
# In reports/lc_report.py
from odoo import models, api

class LcReport(models.AbstractModel):
    _name = 'report.sd_lc_management.report_lc_document'
    _description = 'LC Document Report'
    
    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env['lc.management'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'lc.management',
            'docs': docs,
        }
```

---

## 14. Getting Help

### 14.1 Internal Resources

- **Technical Lead:** Architecture questions, complex implementations
- **Backend Developer:** Database, API, business logic questions
- **Frontend Developer:** UI/UX, OWL framework, QWeb template questions

### 14.2 External Resources

- **Odoo Documentation:** https://www.odoo.com/documentation/19.0/
- **Odoo Community Forum:** https://www.odoo.com/forum/help-1
- **OCA Guidelines:** https://github.com/OCA/odoo-community.org/blob/master/website/Contribution/CONTRIBUTING.rst
- **Python Best Practices:** https://docs.python-guide.org/

---

## 15. Document Maintenance

**Last Updated:** 2026-02-03

**Update Frequency:** This document should be updated when:
- Technology stack changes
- New coding standards are adopted
- Project structure significantly changes
- New security requirements are added

**How to Update:**
1. Edit `AGENTS.md` directly
2. Follow the existing format and style
3. Update the "Last Updated" date
4. Commit with message: `[DOCS] Update AGENTS.md - <description>`

---

## Quick Reference Card

```
PROJECT:    Smart Distribution UniERP Ver 19.00
PLATFORM:   Odoo 19 Community Edition
LANGUAGE:   Python 3.11+
DATABASE:   PostgreSQL 15
OS:         Ubuntu 24.04 LTS
CONTAINERS: Docker + Kubernetes

TEAM SIZE:  3 (Team Lead + Backend Dev + Frontend Dev)
TIMELINE:   8 months
BUDGET:     BDT 5.8M + BDT 800K/year maintenance

CODE COVERAGE TARGET:  ≥90%
LINE LENGTH:           88 characters
PYTHON STYLE:          PEP 8 + OCA Guidelines
GIT BRANCH PREFIX:     feature/, bugfix/, hotfix/, docs/

CRITICAL MODULES:
- LC Management
- Landing Cost Calculator  
- Credit Control Workflow
- Bangladesh VAT/AIT Compliance
```

---

*This document is intended for AI coding agents working on the Smart Distribution ERP project. For questions or clarifications, refer to the key reference documents listed in Section 12.*
