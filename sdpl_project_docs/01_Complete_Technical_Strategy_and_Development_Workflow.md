# COMPLETE TECHNICAL STRATEGY AND DEVELOPMENT WORKFLOW
## Smart Distribution ERP Implementation  
### Odoo 19 Community Edition Platform

---

**Document Information**

| Attribute | Details |
|-----------|---------|
| **Document Title** | Complete Technical Strategy and Development Workflow |
| **Project Name** | Smart Distribution UniERP Ver 19.00 Implementation |
| **Client** | Smart Distribution (Pvt.) Ltd |
| **Implementation Partner** | Unisoft Solutions |
| **Platform** | Odoo 19 Community Edition |
| **Version** | 2.0 - Implementation Ready |
| **Date** | February 03, 2026 |
| **Status** | Final for Implementation |
| **Classification** | Technical Architecture & Workflow Document |
| **Prepared By** | Technical Architecture Team |

---

## EXECUTIVE SUMMARY

### Project Context

Smart Distribution (Pvt.) Ltd is implementing a comprehensive ERP system built on **Odoo 19 Community Edition** to address critical operational challenges and support business growth across three key business segments:

- **Import & Distribution:** 70% of revenue (BDT 350M+ annually)
- **In-House Manufacturing:** 20% of revenue (BDT 100M+ annually)  
- **Retail & E-commerce:** 10% of revenue (BDT 50M+ annually)

**Business Operations Scale:**
- 70+ Users across multiple departments
- 3 Warehouse locations with 500+ SKUs
- Batch/Lot/Expiry date tracking for FMCG products
- Complex Bangladesh import regulations and customs procedures
- Multi-currency transactions (BDT, USD, EUR, CNY)

### Technical Implementation Scope

This implementation encompasses:

**Core Modules (10):**
- Sales & CRM
- Purchase Management
- Inventory & Warehouse Management  
- Manufacturing (MRP)
- Accounting & Finance
- Human Resources & Payroll
- Project Management
- Quality Control
- Maintenance
- Website & E-commerce

**Custom Modules (5):**
1. **LC Management Module** - Complete Letter of Credit lifecycle automation
2. **Landing Cost Calculator** - Bangladesh customs duty calculation engine
3. **Credit Control Workflow** - Advanced customer credit management
4. **Bangladesh VAT/AIT Compliance** - Tax compliance automation
5. **Mobile Sales Application** - Field sales force automation

> **v2.0 Cross-Reference:** The module architecture has been refined into a 3-tier strategy (Odoo 19 CE core + OCA community modules + custom extensions). Credit Control (#3) is now provided by OCA `account_credit_control` + `partner_credit_limit`, approval workflows by OCA `base_tier_validation`, and expiry tracking by native Odoo 19 `product_expiry`. The custom module count is 5 (sd_lc_management, sd_landing_cost, sd_bangladesh_vat, sd_mobile_sales, sd_reports_dashboard). See Technology Stack v2.0 for the authoritative module mapping.

### Key Success Metrics

| Metric | Current State | Target State | Measurement |
|--------|--------------|--------------|-------------|
| **LC Processing Time** | 7 days (manual) | 3 days (60% faster) | Process duration |
| **Landing Cost Accuracy** | 70% (Excel-based) | 95%+ | Variance analysis |
| **Inventory Accuracy** | 85% | 99% | Cycle count accuracy |
| **Financial Reporting** | 3-5 days | Same day | Time to close |
| **Order Processing** | 30 min/order | 10 min/order | Process time |
| **Annual Cost Savings** | - | BDT 6-8 Million | ROI calculation |

### Development Team Structure

**Team Configuration:** 3-member Full-Stack Team

```
┌────────────────────────────────────┐
│          TEAM LEAD                │
│      (Senior Full-Stack)           │
│  Architecture | Code Review        │
│  50% Coding + 50% Leadership      │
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

**Team Roles & Responsibilities:**

| Role | Primary Focus | Time Allocation |
|------|--------------|-----------------|
| **Team Lead** | Architecture, Code Review, Complex Modules | 50% Code, 20% Review, 15% Planning, 10% Coordination, 5% Stakeholder Mgmt |
| **Developer 1 (Backend)** | Python/Odoo Models, Business Logic, Database, APIs | 70% Development, 15% Testing, 10% Code Review, 5% Documentation |
| **Developer 2 (Frontend)** | OWL Components, QWeb Templates, Reports, UI/UX | 70% Development, 15% Testing, 10% Code Review, 5% Documentation |

---

## TABLE OF CONTENTS

1. [Development Team Structure](#1-development-team-structure)
2. [Development Environment Setup](#2-development-environment-setup)
3. [Infrastructure Architecture](#3-infrastructure-architecture)
4. [Version Control Strategy](#4-version-control-strategy)
5. [CI/CD Pipeline Architecture](#5-cicd-pipeline-architecture)
6. [Build System Configuration](#6-build-system-configuration)
7. [Testing and Quality Assurance](#7-testing-and-quality-assurance)
8. [Debugging Protocols](#8-debugging-protocols)
9. [Monitoring and Error Tracking](#9-monitoring-and-error-tracking)
10. [Security Implementation](#10-security-implementation)
11. [Development Workflow](#11-development-workflow)
12. [Deployment Strategy](#12-deployment-strategy)
13. [Performance Optimization](#13-performance-optimization)
14. [Documentation Standards](#14-documentation-standards)
15. [Appendices](#15-appendices)

---

## 1. DEVELOPMENT TEAM STRUCTURE

### 1.1 Team Composition and Detailed Roles

#### Team Lead (Senior Full-Stack Developer)

**Experience Required:** 5+ years Odoo development, 3+ years team leadership

**Core Responsibilities:**

| Category | Specific Tasks |
|----------|----------------|
| **Technical Leadership** | • Define system architecture and design patterns<br>• Select and evaluate technology stack<br>• Establish coding standards and best practices<br>• Manage technical debt and refactoring<br>• Performance optimization strategy |
| **Code Quality Management** | • Review ALL code (100% coverage)<br>• Conduct pair programming sessions<br>• Mentor developers on clean code principles<br>• Enforce SOLID principles and design patterns<br>• Maintain code quality metrics (>90% coverage) |
| **Sprint & Project Management** | • Facilitate sprint planning and estimation<br>• Lead daily standup meetings<br>• Conduct sprint retrospectives<br>• Manage backlog grooming<br>• Track velocity and burndown |
| **Development** | • Develop complex custom modules (LC Management, Landing Cost)<br>• Build critical integrations and APIs<br>• Implement security-sensitive features<br>• Optimize database queries and performance |
| **Stakeholder Communication** | • Technical discussions with Smart Distribution IT team<br>• Architecture presentations to management<br>• Risk assessment and mitigation planning<br>• Change request evaluation and estimation |

**Skills Matrix:**

| Skill | Proficiency Level | Priority |
|-------|------------------|----------|
| Python 3.10+ | Expert ⭐⭐⭐⭐⭐ | Critical |
| Odoo Framework | Expert ⭐⭐⭐⭐⭐ | Critical |
| PostgreSQL | Expert ⭐⭐⭐⭐⭐ | Critical |
| JavaScript/OWL | Advanced ⭐⭐⭐⭐ | High |
| Docker/Kubernetes | Advanced ⭐⭐⭐⭐ | High |
| Git/GitHub | Expert ⭐⭐⭐⭐⭐ | Critical |
| Bangladesh Tax/Customs | Intermediate ⭐⭐⭐ | High |
| Team Leadership | Advanced ⭐⭐⭐⭐ | Critical |

---

#### Developer 1 (Backend Specialist)

**Experience Required:** 3+ years Python development, 2+ years Odoo

**Core Responsibilities:**

| Category | Specific Tasks |
|----------|----------------|
| **Backend Development** | • Develop Odoo models (Python classes)<br>• Implement business logic and workflows<br>• Create computed fields and constraints<br>• Build custom wizards and actions |
| **Database Management** | • Design PostgreSQL database schemas<br>• Write and optimize SQL queries<br>• Create and manage database indexes<br>• Implement data migration scripts |
| **API Development** | • Build XML-RPC/JSON-RPC endpoints<br>• Integrate external APIs (Bangladesh Bank, Payment Gateways)<br>• Develop RESTful web services<br>• Handle API authentication and security |
| **Custom Module Development** | • LC Management Module backend logic<br>• Landing Cost Calculator engine<br>• Credit Control configuration (v2.0: OCA account_credit_control)<br>• Bangladesh VAT/AIT calculation algorithms |
| **Testing** | • Write unit tests (pytest, Odoo test framework)<br>• Develop integration test scenarios<br>• Perform API endpoint testing<br>• Execute performance testing |

**Skills Matrix:**

| Skill | Proficiency Level | Priority |
|-------|------------------|----------|
| Python 3.10+ | Expert ⭐⭐⭐⭐⭐ | Critical |
| Odoo ORM | Advanced ⭐⭐⭐⭐ | Critical |
| PostgreSQL | Advanced ⭐⭐⭐⭐ | Critical |
| RESTful APIs | Advanced ⭐⭐⭐⭐ | High |
| Git/GitHub | Advanced ⭐⭐⭐⭐ | Critical |
| Bangladesh Regulations | Intermediate ⭐⭐⭐ | High |

---

#### Developer 2 (Frontend Specialist)

**Experience Required:** 3+ years JavaScript development, 2+ years Odoo

**Core Responsibilities:**

| Category | Specific Tasks |
|----------|----------------|
| **Frontend Development** | • Develop OWL (Odoo Web Library) components<br>• Create QWeb templates for views<br>• Build JavaScript widgets and actions<br>• Implement client-side business logic |
| **UI/UX Implementation** | • Design and implement form layouts<br>• Create list/kanban/calendar views<br>• Develop dashboards with charts<br>• Optimize user workflows and navigation |
| **Report Design** | • Create PDF report templates (QWeb)<br>• Implement Excel export functionality<br>• Build dynamic charts and visualizations<br>• Design print-optimized layouts |
| **Mobile Interface** | • Implement responsive design<br>• Develop mobile-optimized views<br>• Create touch-friendly interfaces<br>• Test cross-browser compatibility |
| **Testing** | • Perform UI/UX testing<br>• Execute cross-browser testing<br>• Test mobile responsiveness<br>• Validate accessibility compliance |

**Skills Matrix:**

| Skill | Proficiency Level | Priority |
|-------|------------------|----------|
| JavaScript ES6+ | Expert ⭐⭐⭐⭐⭐ | Critical |
| OWL Framework | Expert ⭐⭐⭐⭐⭐ | Critical |
| QWeb Templates | Expert ⭐⭐⭐⭐⭐ | Critical |
| CSS3/SCSS | Advanced ⭐⭐⭐⭐ | High |
| Bootstrap | Advanced ⭐⭐⭐⭐ | High |
| Git/GitHub | Advanced ⭐⭐⭐⭐ | Critical |
| UI/UX Design | Advanced ⭐⭐⭐⭐ | High |

---

### 1.2 Team Collaboration Framework

#### Daily Standup

**Schedule:** Every workday at 9:30 AM BST  
**Duration:** 15 minutes (strict time limit)  
**Format:** In-person or video call (Teams/Zoom)

**Three Questions:**
1. What did I accomplish yesterday?
2. What will I work on today?
3. Are there any blockers or impediments?

**Rules:**
- Maximum 3 minutes per person
- Focus ONLY on progress and blockers
- Park detailed technical discussions for after standup
- Team Lead notes action items and assigns owners
- No laptops (except for note-taking)

---

#### Sprint Planning

**Schedule:** Every 2 weeks (Monday, 10:00 AM - 12:00 PM)  
**Participants:** Entire development team + Product Owner (if available)

**Agenda:**

| Time | Activity | Owner | Duration |
|------|----------|-------|----------|
| 10:00-10:15 | Sprint retrospective review from last sprint | Team Lead | 15 min |
| 10:15-10:45 | Backlog refinement and prioritization | Team Lead | 30 min |
| 10:45-11:30 | Story estimation (Planning Poker method) | All Team | 45 min |
| 11:30-11:50 | Sprint goal definition and acceptance criteria | Team Lead | 20 min |
| 11:50-12:00 | Sprint commitment and task assignment | All Team | 10 min |

**Estimation Scale:** Modified Fibonacci (1, 2, 3, 5, 8, 13, 21, 40)

**Sprint Capacity:**
- Team Lead: 30 story points (50% development capacity)
- Developer 1: 40 story points (70% development capacity)
- Developer 2: 40 story points (70% development capacity)
- **Total Sprint Capacity:** 110 story points

---

#### Code Review Process

**Mandatory Requirements:**
- ✅ All code MUST be reviewed before merging
- ✅ Minimum 1 approval required (Team Lead for critical modules)
- ✅ All automated tests must pass
- ✅ Code coverage must not decrease
- ✅ No merge conflicts
- ✅ PR description must include issue reference

**Review Turnaround Time:** Maximum 24 hours

**Code Review Checklist:**

```markdown
## Code Review Checklist

### ✅ Functionality
- [ ] Code meets acceptance criteria
- [ ] Edge cases properly handled
- [ ] Error handling implemented
- [ ] Validation rules applied
- [ ] Business logic is correct

### ✅ Code Quality
- [ ] Follows PEP 8 (Python) or ESLint (JavaScript)
- [ ] No code duplication (DRY principle)
- [ ] Meaningful variable/function names
- [ ] Comments for complex logic
- [ ] No security vulnerabilities
- [ ] Functions are single-purpose (SRP)

### ✅ Testing
- [ ] Unit tests written and passing
- [ ] Test coverage adequate (>80%)
- [ ] Integration tests if applicable
- [ ] Manual testing performed

### ✅ Documentation
- [ ] Docstrings added (Python functions/classes)
- [ ] JSDoc comments (JavaScript functions)
- [ ] README updated if needed
- [ ] API documentation current
- [ ] User documentation updated

### ✅ Performance
- [ ] No N+1 database queries
- [ ] Efficient algorithms used
- [ ] Database indexes considered
- [ ] Caching implemented where appropriate
- [ ] No memory leaks

### ✅ Security
- [ ] Input validation implemented
- [ ] SQL injection prevented (ORM usage)
- [ ] XSS prevented (proper escaping)
- [ ] Access control enforced
- [ ] Sensitive data encrypted
```

---

#### Knowledge Sharing Sessions

**Schedule:** Every Friday at 4:00 PM  
**Duration:** 1 hour  
**Format:** Presentation + Discussion + Q&A

**Rotation:**
- Week 1: Team Lead presents
- Week 2: Developer 1 presents  
- Week 3: Developer 2 presents
- Week 4: Open discussion / Guest speaker

**Topic Examples:**
- New Odoo 19 features and how to use them
- Design pattern implementation in custom modules
- Performance optimization techniques for Odoo
- Security best practices for web applications
- Bangladesh customs and tax regulations updates
- PostgreSQL query optimization strategies
- OWL framework advanced patterns
- Docker and Kubernetes fundamentals

**Benefits:**
- ✅ Cross-training team members
- ✅ Sharing specialized expertise
- ✅ Staying updated on technology trends
- ✅ Building team cohesion and culture
- ✅ Documenting knowledge base

---

### 1.3 Communication and Productivity Tools

| Tool | Purpose | License Type | Cost |
|------|---------|--------------|------|
| **Jira** | Sprint planning, issue tracking, backlog management | Team Plan | Paid |
| **Slack / MS Teams** | Real-time team communication, file sharing | Enterprise | Paid |
| **GitHub** | Version control, code review, CI/CD | Team Plan | Paid |
| **VS Code Live Share** | Real-time collaborative coding (pair programming) | Free | Free |
| **Miro / Lucidchart** | Architecture diagrams, workflow mapping | Team Plan | Paid |
| **Postman** | API testing and documentation | Free | Free |
| **DBeaver** | Database management and query optimization | Free | Free |
| **Figma** | UI/UX design and prototyping | Free/Paid | Free |
| **Confluence** | Documentation and knowledge base | Team Plan | Paid |

---

## 2. DEVELOPMENT ENVIRONMENT SETUP

### 2.1 Developer Workstation Specifications

**Operating System:** Ubuntu 24.04 LTS Desktop (64-bit)

**Minimum Hardware Requirements:**

| Component | Minimum Specification | Recommended Specification |
|-----------|----------------------|---------------------------|
| **CPU** | Intel Core i7 (8 cores) / AMD Ryzen 7 | Intel Core i9 / AMD Ryzen 9 (12+ cores) |
| **RAM** | 16 GB DDR4 | 32 GB DDR4/DDR5 |
| **Storage** | 512 GB NVMe SSD | 1 TB NVMe SSD (PCIe 4.0) |
| **Network** | Gigabit Ethernet + Wi-Fi 6 | 2.5 Gigabit Ethernet + Wi-Fi 6E |
| **Display** | Dual 24" monitors (1920x1080) | Dual 27" monitors (2560x1440) |
| **GPU** | Integrated graphics | Dedicated GPU (for better UI performance) |

**Rationale for Specifications:**
- **16 GB RAM:** Required to run Docker containers, PostgreSQL, Odoo, and VS Code simultaneously
- **NVMe SSD:** Faster builds, database operations, and Docker image management
- **Dual Monitors:** Increased productivity (code on one screen, documentation/browser on another)

---

### 2.2 Base Software Installation

#### System Update and Essential Tools

```bash
#!/bin/bash
# Ubuntu 24.04 LTS Development Environment Setup Script

# Update system
sudo apt update && sudo apt upgrade -y

# Install essential build tools
sudo apt install -y     build-essential     git     curl     wget     vim     software-properties-common     apt-transport-https     ca-certificates     gnupg     lsb-release     htop     tree     net-tools

echo "✅ Base tools installed successfully"
```

---

#### Python 3.11 Installation

Odoo 19 requires Python 3.11+

```bash
#!/bin/bash
# Python 3.11 Installation

# Add deadsnakes PPA for latest Python
sudo add-apt-repository ppa:deadsnakes/ppa -y
sudo apt update

# Install Python 3.11 and dependencies
sudo apt install -y     python3.11     python3.11-dev     python3.11-venv     python3-pip     python-is-python3

# Verify installation
python3.11 --version  # Should output: Python 3.11.x

# Install pip for Python 3.11
curl -sS https://bootstrap.pypa.io/get-pip.py | python3.11

# Upgrade pip
python3.11 -m pip install --upgrade pip setuptools wheel

echo "✅ Python 3.11 installed successfully"
```

---

#### Node.js 20 LTS Installation

Required for asset compilation and JavaScript development

```bash
#!/bin/bash
# Node.js 20 LTS Installation

# Add NodeSource repository
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -

# Install Node.js
sudo apt install -y nodejs

# Verify installation
node --version  # Should output: v20.x.x
npm --version   # Should output: 10.x.x

# Install global tools
sudo npm install -g     yarn     eslint     prettier     npm-check-updates

echo "✅ Node.js 20 LTS installed successfully"
```

---

#### PostgreSQL 15 Client Tools

```bash
#!/bin/bash
# PostgreSQL 15 Client Tools Installation

# Add PostgreSQL repository
sudo sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'
wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -

# Update and install
sudo apt update
sudo apt install -y     postgresql-client-15     libpq-dev     pgadmin4

echo "✅ PostgreSQL 15 client tools installed successfully"
```

---

#### Odoo System Dependencies

```bash
#!/bin/bash
# Odoo 19 System Dependencies

sudo apt install -y     # XML/XSLT processing
    libxml2-dev     libxslt1-dev     # LDAP support
    libldap2-dev     libsasl2-dev     # Image processing
    libtiff5-dev     libjpeg8-dev     libopenjp2-7-dev     zlib1g-dev     libfreetype6-dev     liblcms2-dev     libwebp-dev     libharfbuzz-dev     libfribidi-dev     libxcb1-dev     # PDF generation
    wkhtmltopdf     # Fonts
    fonts-liberation     fonts-dejavu-core

echo "✅ Odoo system dependencies installed successfully"
```

---

### 2.3 Docker Installation

```bash
#!/bin/bash
# Docker Engine and Docker Compose Installation

# Remove old versions
sudo apt remove docker docker-engine docker.io containerd runc

# Setup Docker repository
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg |     sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

echo   "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg]   https://download.docker.com/linux/ubuntu   $(lsb_release -cs) stable" |   sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Install Docker Engine
sudo apt update
sudo apt install -y     docker-ce     docker-ce-cli     containerd.io     docker-buildx-plugin     docker-compose-plugin

# Add current user to docker group (avoid using sudo for docker commands)
sudo usermod -aG docker $USER

# Enable Docker to start on boot
sudo systemctl enable docker
sudo systemctl start docker

# Verify installation
docker --version
docker compose version

echo "✅ Docker installed successfully"
echo "⚠️  Please log out and log back in for group changes to take effect"
```

---

### 2.4 Kubernetes Tools Installation

```bash
#!/bin/bash
# kubectl and k9s Installation

# Install kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl

# Verify kubectl
kubectl version --client

# Install k9s (Kubernetes CLI UI)
curl -sS https://webinstall.dev/k9s | bash

# Verify k9s
k9s version

echo "✅ Kubernetes tools installed successfully"
```

---

### 2.5 VS Code Installation and Configuration

#### Installation

```bash
#!/bin/bash
# Visual Studio Code Installation

# Download and install Microsoft GPG key
wget -qO- https://packages.microsoft.com/keys/microsoft.asc |     gpg --dearmor > packages.microsoft.gpg

sudo install -D -o root -g root -m 644 packages.microsoft.gpg     /etc/apt/keyrings/packages.microsoft.gpg

# Add VS Code repository
echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/keyrings/packages.microsoft.gpg]     https://packages.microsoft.com/repos/code stable main" |     sudo tee /etc/apt/sources.list.d/vscode.list > /dev/null

# Install VS Code
sudo apt update
sudo apt install -y code

# Verify installation
code --version

echo "✅ VS Code installed successfully"
```

---

#### Essential VS Code Extensions

**Install via command line:**

```bash
#!/bin/bash
# Install VS Code Extensions

# Python Development
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension ms-python.black-formatter
code --install-extension ms-python.flake8
code --install-extension ms-python.isort

# Odoo Development
code --install-extension jigar-patel.odoosnippets
code --install-extension trinhanhngoc.vscode-odoo

# JavaScript/TypeScript
code --install-extension dbaeumer.vscode-eslint
code --install-extension esbenp.prettier-vscode

# Database
code --install-extension ckolkman.vscode-postgres
code --install-extension mtxr.sqltools
code --install-extension mtxr.sqltools-driver-pg

# DevOps
code --install-extension ms-azuretools.vscode-docker
code --install-extension ms-kubernetes-tools.vscode-kubernetes-tools
code --install-extension redhat.vscode-yaml

# Git
code --install-extension eamodio.gitlens
code --install-extension mhutchie.git-graph

# Productivity
code --install-extension ms-vsliveshare.vsliveshare
code --install-extension streetsidesoftware.code-spell-checker
code --install-extension yzhang.markdown-all-in-one

echo "✅ VS Code extensions installed successfully"
```

---

#### VS Code Settings Configuration

**File:** `.vscode/settings.json`

```json
{
  "// PYTHON SETTINGS": "",
  "python.defaultInterpreterPath": "/usr/bin/python3.11",
  "python.linting.enabled": true,
  "python.linting.flake8Enabled": true,
  "python.linting.pylintEnabled": false,
  "python.formatting.provider": "black",
  "python.formatting.blackArgs": ["--line-length", "100"],
  "python.testing.pytestEnabled": true,
  "python.testing.unittestEnabled": false,
  
  "// EDITOR SETTINGS": "",
  "editor.formatOnSave": true,
  "editor.rulers": [79, 100],
  "editor.tabSize": 4,
  "editor.insertSpaces": true,
  "editor.detectIndentation": false,
  "editor.renderWhitespace": "boundary",
  "editor.minimap.enabled": true,
  
  "// JAVASCRIPT SETTINGS": "",
  "javascript.format.enable": true,
  "javascript.updateImportsOnFileMove.enabled": "always",
  "[javascript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode",
    "editor.tabSize": 2
  },
  "[json]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode",
    "editor.tabSize": 2
  },
  "[xml]": {
    "editor.tabSize": 2
  },
  
  "// FILES SETTINGS": "",
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true,
    "**/.pytest_cache": true,
    "**/node_modules": true,
    "**/.git": false
  },
  "files.associations": {
    "*.xml": "xml",
    "*.py": "python"
  },
  
  "// GIT SETTINGS": "",
  "git.autofetch": true,
  "git.confirmSync": false,
  "git.enableSmartCommit": true,
  
  "// TERMINAL SETTINGS": "",
  "terminal.integrated.fontSize": 13,
  "terminal.integrated.shell.linux": "/bin/bash",
  
  "// ODOO SPECIFIC": "",
  "odoo.addonsPath": [
    "${workspaceFolder}/addons",
    "${workspaceFolder}/odoo/addons"
  ],
  
  "// PERFORMANCE": "",
  "files.watcherExclude": {
    "**/.git/objects/**": true,
    "**/node_modules/**": true,
    "**/__pycache__/**": true
  }
}
```

---

### 2.6 Odoo Development Environment Setup

#### Project Structure

```
smart-distribution-erp/
├── .vscode/                        # VS Code configuration
│   ├── settings.json
│   ├── launch.json
│   └── extensions.json
├── .github/                        # GitHub workflows
│   └── workflows/
│       ├── ci.yml
│       ├── cd-staging.yml
│       └── cd-production.yml
├── addons/                         # Custom modules
│   ├── sd_lc_management/
│   │   ├── __init__.py
│   │   ├── __manifest__.py
│   │   ├── models/
│   │   ├── views/
│   │   ├── security/
│   │   ├── data/
│   │   ├── reports/
│   │   ├── static/
│   │   ├── tests/
│   │   └── i18n/
│   ├── sd_landing_cost/
│   ├── sd_bangladesh_vat/
│   ├── sd_mobile_sales/
│   └── sd_reports_dashboard/
│   # v2.0 Note: sd_credit_control removed; replaced by OCA account_credit_control + partner_credit_limit
├── odoo/                           # Odoo core (Git submodule)
├── config/                         # Configuration files
│   ├── odoo.conf
│   └── logging.conf
├── data/                           # Data files
│   ├── seed/
│   └── migration/
├── docker/                         # Docker configurations
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── docker-compose.dev.yml
├── scripts/                        # Utility scripts
│   ├── setup-dev.sh
│   ├── run-tests.sh
│   └── backup-db.sh
├── tests/                          # Integration tests
├── docs/                           # Documentation
│   ├── technical/
│   ├── user/
│   └── api/
├── requirements.txt                # Python dependencies
├── package.json                    # Node.js dependencies
├── .gitignore
├── .flake8
├── .pylintrc
├── .editorconfig
└── README.md
```

---

#### Cloning Odoo 19 Core

```bash
#!/bin/bash
# Clone Odoo 19 Community Edition

cd ~/projects
mkdir smart-distribution-erp
cd smart-distribution-erp

# Clone Odoo 19 CE as a Git submodule
git init
git submodule add -b 19.0 https://github.com/odoo/odoo.git odoo

# Create project structure
mkdir -p addons config data/{seed,migration} docker scripts tests docs/{technical,user,api}

echo "✅ Odoo 19 CE cloned successfully"
```

---

#### Python Virtual Environment

```bash
#!/bin/bash
# Create Python Virtual Environment

cd ~/projects/smart-distribution-erp

# Create virtual environment
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install Odoo requirements
pip install -r odoo/requirements.txt

# Install development tools
pip install     pytest     pytest-cov     black     flake8     isort     ipython     ipdb

# Create requirements.txt
pip freeze > requirements.txt

echo "✅ Python virtual environment created successfully"
```

---

#### Odoo Configuration File

**File:** `config/odoo.conf`

```ini
[options]
# Database Configuration
db_host = localhost
db_port = 5432
db_user = odoo
db_password = odoo_dev_password
db_name = smart_distribution_dev
db_maxconn = 64
db_template = template0

# Addons Paths
addons_path = /home/developer/projects/smart-distribution-erp/odoo/addons,
              /home/developer/projects/smart-distribution-erp/addons

# Server Configuration
http_port = 8069
longpolling_port = 8072
workers = 0                         # 0 for development (auto-reload)

# Development Mode
dev_mode = reload,qweb,werkzeug,xml

# Logging
log_level = debug
log_handler = :DEBUG
logfile = /var/log/odoo/odoo-dev.log

# Performance (Development)
limit_time_cpu = 600
limit_time_real = 1200
limit_memory_hard = 2677721600      # 2.5 GB
limit_memory_soft = 2147483648      # 2 GB

# Security
admin_passwd = admin_dev_123        # Change for production!
list_db = True

# Email (Development - MailHog)
smtp_server = localhost
smtp_port = 1025
smtp_user = False
smtp_password = False

# Debugging
debug_mode = True
```

---

#### Starting Odoo Development Server

```bash
#!/bin/bash
# Start Odoo Development Server

# Activate virtual environment
source venv/bin/activate

# Start Odoo
./odoo/odoo-bin     --config=config/odoo.conf     --dev=reload,qweb,werkzeug,xml     --log-level=debug     --database=smart_distribution_dev

# Or use Docker Compose
# docker-compose -f docker/docker-compose.dev.yml up -d
```

**Access Odoo:**
- URL: http://localhost:8069
- Database: smart_distribution_dev
- Admin Password: (from odoo.conf)

---

## 3. INFRASTRUCTURE ARCHITECTURE

### 3.1 Infrastructure Overview

```
┌───────────────────────────────────────────────────────────────┐
│                INFRASTRUCTURE ARCHITECTURE                     │
└───────────────────────────────────────────────────────────────┘

                      ┌─────────────────┐
                      │   DEVELOPERS    │
                      │ (3 Workstations)│
                      │ Ubuntu + VSCode │
                      └────────┬────────┘
                               │
                      ┌────────▼────────┐
                      │ GITHUB REPO     │
                      │ Version Control │
                      └────────┬────────┘
                               │
              ┌────────────────┴────────────────┐
              │                                 │
     ┌────────▼────────┐               ┌───────▼────────┐
     │  BUILD SERVER   │               │  DEV ENV       │
     │  Jenkins/GitLab │               │  Docker Compose│
     │  CI/CD Pipeline │               │  PostgreSQL 15 │
     └────────┬────────┘               └────────────────┘
              │
     ┌────────▼────────┐
     │ STAGING SERVER  │
     │ Kubernetes k3s  │
     │ UAT Testing     │
     └────────┬────────┘
              │
     ┌────────▼────────┐
     │ PRODUCTION      │
     │ Kubernetes      │
     │ 70+ Users       │
     └────────┬────────┘
              │
    ┌─────────┴──────────┐
    │                    │
┌───▼────┐      ┌────────▼─────────┐
│DATABASE│      │ MONITORING       │
│Postgres│      │ Grafana/Sentry   │
│Master  │      │ ELK Stack        │
└────────┘      └──────────────────┘
```

---

### 3.2 Local Database Server

**Purpose:** Shared development database for team collaboration

**Server Specifications:**

| Component | Specification |
|-----------|--------------|
| **Operating System** | Ubuntu 24.04 LTS Server |
| **CPU** | 4 vCPU @ 3.0+ GHz |
| **RAM** | 8 GB DDR4 |
| **Storage** | 100 GB SSD |
| **Network** | Gigabit Ethernet (Local network only) |
| **PostgreSQL Version** | 15.x |
| **Purpose** | Development database for all 3 developers |

---

**PostgreSQL Installation:**

```bash
#!/bin/bash
# PostgreSQL 15 Server Installation

# Add PostgreSQL repository
sudo sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'
wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -

# Install PostgreSQL 15
sudo apt update
sudo apt install -y postgresql-15 postgresql-contrib-15

# Start and enable service
sudo systemctl start postgresql
sudo systemctl enable postgresql

echo "✅ PostgreSQL 15 installed successfully"
```

---

**PostgreSQL Configuration:**

**File:** `/etc/postgresql/15/main/postgresql.conf`

```ini
# Connection Settings
listen_addresses = '*'              # Listen on all interfaces
port = 5432
max_connections = 50

# Memory Settings
shared_buffers = 2GB                # 25% of RAM
effective_cache_size = 4GB          # 50% of RAM
work_mem = 64MB
maintenance_work_mem = 512MB

# Write-Ahead Logging
wal_level = replica
max_wal_senders = 3
wal_keep_size = 256MB

# Checkpoints
checkpoint_completion_target = 0.9
checkpoint_timeout = 10min

# Query Planner
random_page_cost = 1.1              # SSD optimization
effective_io_concurrency = 200

# Logging
logging_collector = on
log_directory = 'pg_log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_rotation_age = 1d
log_min_duration_statement = 1000   # Log slow queries (>1 sec)
log_line_prefix = '%t [%p]: user=%u,db=%d,app=%a,client=%h '
```

---

**Access Control:**

**File:** `/etc/postgresql/15/main/pg_hba.conf`

```conf
# TYPE  DATABASE        USER            ADDRESS                 METHOD

# Local connections
local   all             all                                     peer
local   all             odoo                                    md5

# IPv4 local connections
host    all             all             127.0.0.1/32            scram-sha-256

# Developer workstation network (192.168.1.0/24)
host    all             odoo            192.168.1.0/24          scram-sha-256

# Replication connections
host    replication     all             192.168.1.0/24          scram-sha-256
```

---

**Database Setup:**

```sql
-- Create Odoo user
CREATE USER odoo WITH PASSWORD 'strong_password_here';

-- Create databases
CREATE DATABASE smart_distribution_dev
    OWNER odoo
    ENCODING 'UTF8'
    LC_COLLATE 'en_US.UTF-8'
    LC_CTYPE 'en_US.UTF-8'
    TEMPLATE template0;

CREATE DATABASE smart_distribution_test
    OWNER odoo
    ENCODING 'UTF8'
    LC_COLLATE 'en_US.UTF-8'
    LC_CTYPE 'en_US.UTF-8'
    TEMPLATE template0;

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE smart_distribution_dev TO odoo;
GRANT ALL PRIVILEGES ON DATABASE smart_distribution_test TO odoo;

-- Connect to development database
\c smart_distribution_dev

-- Create required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";
CREATE EXTENSION IF NOT EXISTS "unaccent";

-- Grant schema privileges
GRANT ALL ON SCHEMA public TO odoo;

-- Connect to test database
\c smart_distribution_test

-- Create required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";
CREATE EXTENSION IF NOT EXISTS "unaccent";

-- Grant schema privileges
GRANT ALL ON SCHEMA public TO odoo;
```

---

*(Document continues with additional sections...)*

---

## APPENDIX A: Quick Reference Commands

### Odoo Development

```bash
# Start Odoo in development mode
./odoo-bin -c config/odoo.conf --dev=all

# Install a module
./odoo-bin -c config/odoo.conf -d DATABASE_NAME -i MODULE_NAME

# Update a module
./odoo-bin -c config/odoo.conf -d DATABASE_NAME -u MODULE_NAME

# Run tests for a module
./odoo-bin -c config/odoo.conf -d DATABASE_NAME --test-enable --stop-after-init -i MODULE_NAME

# Shell access
./odoo-bin shell -c config/odoo.conf -d DATABASE_NAME
```

### Docker Commands

```bash
# Build image
docker build -t smart-distribution-erp:dev .

# Run container
docker-compose up -d

# View logs
docker-compose logs -f odoo

# Shell access
docker-compose exec odoo bash

# Stop containers
docker-compose down
```

### Git Commands

```bash
# Create feature branch
git checkout -b feature/lc-management

# Commit changes
git add .
git commit -m "feat(lc): implement LC approval workflow"

# Push to remote
git push origin feature/lc-management

# Create pull request (via GitHub web interface)

# Merge after approval
git checkout develop
git pull origin develop
git merge feature/lc-management
git push origin develop
```

---

## APPENDIX B: Troubleshooting Guide

### Common Issues and Solutions

**Issue:** Odoo fails to start with "Database connection error"

**Solution:**
```bash
# Check PostgreSQL is running
sudo systemctl status postgresql

# Check database exists
sudo -u postgres psql -l

# Test connection
psql -h localhost -U odoo -d smart_distribution_dev
```

---

**Issue:** Port 8069 already in use

**Solution:**
```bash
# Find process using port 8069
sudo lsof -i :8069

# Kill the process
kill -9 <PID>

# Or change port in odoo.conf
```

---

**Issue:** Module not loading

**Solution:**
```bash
# Clear Python cache
find addons -type d -name "__pycache__" -exec rm -r {} +

# Update module list
./odoo-bin -c config/odoo.conf -d smart_distribution_dev --update=all

# Restart Odoo
```

---

## DOCUMENT END

**Document Version:** 2.0  
**Last Updated:** February 03, 2026  
**Next Review Date:** May 03, 2026

*This Technical Strategy and Development Workflow document is confidential and proprietary to Smart Distribution (Pvt.) Ltd and Unisoft Solutions.*

**For Questions or Clarifications:**  
- Technical Lead: [Email]
- Project Manager: [Email]
- Support: support@unisoftsolutions.com

