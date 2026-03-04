# Phase 0: Project Initialization & Environment Setup
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-001 |
| **Version** | 1.0 |
| **Phase Number** | Phase 0 |
| **Phase Duration** | Week 1 - Week 2 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## Table of Contents

1. [Phase Overview](#1-phase-overview)
2. [Milestone 1: Project Kickoff & Team Onboarding](#2-milestone-1-project-kickoff--team-onboarding)
3. [Milestone 2: Development Workstation Setup](#3-milestone-2-development-workstation-setup)
4. [Milestone 3: Version Control Configuration](#4-milestone-3-version-control-configuration)
5. [Milestone 4: Database Server Setup](#5-milestone-4-database-server-setup)
6. [Milestone 5: Development Environment Configuration](#6-milestone-5-development-environment-configuration)
7. [Milestone 6: Docker & Containerization Setup](#7-milestone-6-docker--containerization-setup)
8. [Milestone 7: IDE & Development Tools Configuration](#8-milestone-7-ide--development-tools-configuration)
9. [Milestone 8: CI/CD Pipeline Setup](#9-milestone-8-cicd-pipeline-setup)
10. [Milestone 9: Documentation & Wiki Setup](#10-milestone-9-documentation--wiki-setup)
11. [Milestone 10: Phase Review & Sign-off](#11-milestone-10-phase-review--sign-off)
12. [Phase Dependencies Matrix](#12-phase-dependencies-matrix)
13. [Risk Assessment & Mitigation](#13-risk-assessment--mitigation)
14. [Quality Gates & Checkpoints](#14-quality-gates--checkpoints)
15. [Testing Requirements](#15-testing-requirements)
16. [Documentation Requirements](#16-documentation-requirements)
17. [Phase Completion Criteria](#17-phase-completion-criteria)

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Complete project kickoff and team onboarding | Critical |
| 2 | Set up development workstations for all team members | Critical |
| 3 | Configure version control system (Git/GitHub) | Critical |
| 4 | Set up local database servers (PostgreSQL) | Critical |
| 5 | Configure development environment (Docker, Odoo) | Critical |
| 6 | Set up IDE and development tools | High |
| 7 | Establish CI/CD pipeline | High |
| 8 | Create project documentation structure | Medium |
| 9 | Establish communication channels | Medium |
| 10 | Complete environment verification testing | Critical |

### 1.2 Scope Definition

#### In Scope
- Development workstation setup (3 workstations)
- Git/GitHub repository creation and configuration
- Local PostgreSQL database server installation
- Docker and Docker Compose configuration
- VSCode IDE setup with extensions
- CI/CD pipeline with GitHub Actions
- Project documentation wiki setup
- Team communication channel setup

#### Out of Scope
- Production server setup (Phase 17)
- Odoo module development (Phase 2+)
- Data migration (Phase 17)
- User training (Phase 17)

### 1.3 Prerequisites & Dependencies

| Prerequisite | Status | Owner |
|--------------|--------|-------|
| Hardware procured (3 workstations) | Required | Client |
| Internet connectivity | Required | Client |
| GitHub organization account | Required | Unisoft |
| Project kickoff meeting scheduled | Required | PM |
| Team members identified | Required | PM |

### 1.4 Key Deliverables

| # | Deliverable | Format | Owner |
|---|-------------|--------|-------|
| 1 | Configured development workstations (3) | Hardware | All Devs |
| 2 | GitHub repository with branch structure | Repository | Lead Dev |
| 3 | Docker development environment | docker-compose.yml | Lead Dev |
| 4 | Local PostgreSQL servers | Database | Dev 2 |
| 5 | VSCode with extensions | IDE Config | Dev 3 |
| 6 | CI/CD pipeline | GitHub Actions | Lead Dev |
| 7 | Project wiki structure | GitHub Wiki | PM |
| 8 | Environment verification report | Document | Lead Dev |

### 1.5 Success Criteria

| Criteria | Measurement | Target |
|----------|-------------|--------|
| All workstations operational | Count | 3/3 |
| Git repository accessible | Team access | 100% |
| Docker environment runs | docker-compose up | Success |
| Database connectivity | Connection test | Success |
| CI pipeline runs | Test build | Pass |
| All tools installed | Checklist | 100% |

### 1.6 Resource Allocation

| Resource | Allocation | Primary Tasks |
|----------|------------|---------------|
| Lead Developer | 100% | Architecture, Git, CI/CD |
| Developer 2 | 100% | Database, Docker setup |
| Developer 3 | 100% | IDE, tools, documentation |
| Project Manager | 50% | Kickoff, communication |

---

## 2. Milestone 1: Project Kickoff & Team Onboarding

### 2.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.1 |
| **Milestone Name** | Project Kickoff & Team Onboarding |
| **Duration** | 2 days |
| **Start Date** | Week 1, Day 1 |
| **End Date** | Week 1, Day 2 |
| **Assigned To** | PM, Lead Developer |
| **Dependencies** | None |

### 2.2 Task 1.1: Project Kickoff Meeting

**Description**: Conduct formal project kickoff meeting with all stakeholders.

**Detailed Steps**:

1. **Prepare kickoff presentation**
   ```
   Agenda:
   1. Project overview and objectives
   2. Scope and deliverables
   3. Timeline and milestones
   4. Team introductions
   5. Roles and responsibilities
   6. Communication plan
   7. Q&A session
   ```

2. **Schedule meeting**
   - Date: Week 1, Day 1
   - Duration: 2 hours
   - Attendees: All team + client stakeholders

3. **Conduct kickoff**
   - Present project plan
   - Review requirements (RFP, BRD, URD)
   - Address questions
   - Document action items

4. **Post-meeting follow-up**
   - Distribute meeting minutes
   - Share presentation
   - Assign action items

**Acceptance Criteria**:
- [ ] Kickoff meeting conducted
- [ ] Meeting minutes distributed
- [ ] Action items assigned
- [ ] All stakeholders aligned on project goals

**Estimated Duration**: 4 hours

**Dependencies**: None

---

### 2.3 Task 1.2: Team Onboarding - Access Provisioning

**Description**: Provision all necessary access for development team members.

**Detailed Steps**:

1. **GitHub access**
   ```bash
   # Create GitHub organization
   Organization: smart-distribution-erp

   # Create teams
   - sd-developers (Write access)
   - sd-reviewers (Write access)
   - sd-admins (Admin access)

   # Add team members
   - Lead Developer -> sd-admins
   - Developer 2 -> sd-developers
   - Developer 3 -> sd-developers
   ```

2. **Communication tools**
   ```
   - Slack/Teams workspace: Smart Distribution ERP
   - Channels:
     - #general
     - #development
     - #code-review
     - #bugs
     - #random
   ```

3. **Project management tools**
   ```
   - GitHub Projects board
   - Columns: Backlog, To Do, In Progress, Review, Done
   ```

4. **Documentation access**
   ```
   - GitHub Wiki (read/write)
   - Google Drive shared folder
   - Confluence (if available)
   ```

**Acceptance Criteria**:
- [ ] All team members have GitHub access
- [ ] Communication channels created
- [ ] Project board accessible
- [ ] Documentation folders shared

**Estimated Duration**: 2 hours

**Dependencies**: None

---

### 2.4 Task 1.3: Project Documentation Review

**Description**: Review all project documentation with the development team.

**Detailed Steps**:

1. **Review RFP document**
   ```
   Focus areas:
   - Project scope
   - Timeline (8 months)
   - Budget (BDT 5.8M)
   - Technical requirements
   - Deliverables
   ```

2. **Review BRD document**
   ```
   Focus areas:
   - Business processes
   - Functional requirements
   - Integration requirements
   - Compliance requirements
   ```

3. **Review URD document**
   ```
   Focus areas:
   - User roles
   - Use cases
   - UI/UX requirements
   - Accessibility requirements
   ```

4. **Review Technology Stack**
   ```
   Focus areas:
   - Odoo 19 CE specifics
   - Python 3.11 requirements
   - PostgreSQL 15 features
   - Docker/Kubernetes setup
   ```

5. **Document questions and clarifications**
   - Log all questions in GitHub Issues
   - Tag with "question" label
   - Assign to appropriate stakeholder

**Acceptance Criteria**:
- [ ] All documents reviewed by team
- [ ] Questions documented
- [ ] Clarifications obtained
- [ ] Team understanding validated

**Estimated Duration**: 4 hours

**Dependencies**: Task 1.1

---

### 2.5 Task 1.4: Development Standards Workshop

**Description**: Conduct workshop to establish coding standards and practices.

**Detailed Steps**:

1. **Python coding standards**
   ```python
   # Review PEP 8 guidelines
   # Establish project-specific rules:
   - Line length: 120 characters
   - Imports: isort configuration
   - Docstrings: Google style
   - Type hints: Required for public methods
   ```

2. **Odoo development guidelines**
   ```python
   # Review Odoo guidelines
   # Establish:
   - Module naming: sd_module_name
   - Model naming: sd.model.name
   - XML ID format: sd_module_name.element_type_name
   - View naming conventions
   ```

3. **Git workflow**
   ```
   # Review branching strategy
   - main: Production-ready
   - develop: Integration
   - feature/*: Feature branches
   - bugfix/*: Bug fixes
   - hotfix/*: Critical fixes

   # Commit message format
   <type>(<scope>): <subject>
   ```

4. **Code review process**
   ```
   - All PRs require 1 approval
   - CI must pass
   - No merge without review
   - Use GitHub PR template
   ```

5. **Document standards**
   - Create CONTRIBUTING.md
   - Create CODE_STYLE.md
   - Create PULL_REQUEST_TEMPLATE.md

**Acceptance Criteria**:
- [ ] Coding standards documented
- [ ] Git workflow agreed
- [ ] Code review process defined
- [ ] Standards documents created

**Estimated Duration**: 3 hours

**Dependencies**: Task 1.3

---

### 2.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Kickoff meeting minutes | Document | [ ] |
| Team access provisioned | Configuration | [ ] |
| Documentation review completed | Checklist | [ ] |
| Development standards document | Markdown | [ ] |

### 2.7 Milestone Sign-off Checklist

- [ ] Kickoff meeting conducted successfully
- [ ] All team members have required access
- [ ] Project documentation reviewed
- [ ] Development standards established
- [ ] Team aligned on project goals

---

## 3. Milestone 2: Development Workstation Setup

### 3.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.2 |
| **Milestone Name** | Development Workstation Setup |
| **Duration** | 2 days |
| **Start Date** | Week 1, Day 2 |
| **End Date** | Week 1, Day 3 |
| **Assigned To** | All Developers |
| **Dependencies** | M0.1 |

### 3.2 Task 2.1: Operating System Installation

**Description**: Install and configure Linux operating system on all workstations.

**Detailed Steps**:

1. **Download Ubuntu 24.04 LTS**
   ```bash
   # Download ISO from official source
   wget https://releases.ubuntu.com/24.04/ubuntu-24.04-desktop-amd64.iso
   ```

2. **Create bootable USB**
   ```bash
   # Using dd command
   sudo dd if=ubuntu-24.04-desktop-amd64.iso of=/dev/sdX bs=4M status=progress

   # Or use Rufus on Windows
   ```

3. **Install Ubuntu**
   ```
   Installation options:
   - Minimal installation
   - Download updates during installation
   - Install third-party software
   - Disk: Use entire disk (or dual boot if needed)
   - Timezone: Asia/Dhaka
   - Username: developer
   ```

4. **Post-installation updates**
   ```bash
   # Update system
   sudo apt update && sudo apt upgrade -y

   # Install essential packages
   sudo apt install -y build-essential curl wget git vim htop
   ```

5. **Configure system settings**
   ```bash
   # Set hostname
   sudo hostnamectl set-hostname sd-dev-01

   # Configure firewall
   sudo ufw enable
   sudo ufw allow ssh
   sudo ufw allow 8069/tcp
   sudo ufw allow 5432/tcp
   ```

**Acceptance Criteria**:
- [ ] Ubuntu 24.04 LTS installed
- [ ] System updated
- [ ] Essential packages installed
- [ ] Firewall configured

**Estimated Duration**: 2 hours per workstation

**Dependencies**: Hardware available

---

### 3.3 Task 2.2: Python Environment Setup

**Description**: Install and configure Python 3.11 development environment.

**Detailed Steps**:

1. **Install Python 3.11**
   ```bash
   # Add deadsnakes PPA
   sudo add-apt-repository ppa:deadsnakes/ppa
   sudo apt update

   # Install Python 3.11
   sudo apt install -y python3.11 python3.11-venv python3.11-dev python3.11-distutils

   # Set as default (optional)
   sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.11 1
   ```

2. **Install pip**
   ```bash
   # Install pip
   curl -sS https://bootstrap.pypa.io/get-pip.py | python3.11

   # Verify installation
   python3.11 -m pip --version
   ```

3. **Install development tools**
   ```bash
   # Install development packages
   pip install --user pipx
   pipx ensurepath

   # Install common tools
   pipx install black
   pipx install isort
   pipx install flake8
   pipx install mypy
   pipx install pytest
   pipx install coverage
   ```

4. **Create global pip configuration**
   ```bash
   # Create pip.conf
   mkdir -p ~/.config/pip
   cat > ~/.config/pip/pip.conf << 'EOF'
   [global]
   timeout = 60
   index-url = https://pypi.org/simple
   trusted-host = pypi.org

   [install]
   user = true
   EOF
   ```

5. **Verify installation**
   ```bash
   # Check versions
   python3.11 --version
   pip --version
   black --version
   isort --version
   flake8 --version
   ```

**Acceptance Criteria**:
- [ ] Python 3.11 installed and accessible
- [ ] pip configured correctly
- [ ] Development tools installed
- [ ] All tools working correctly

**Estimated Duration**: 1 hour per workstation

**Dependencies**: Task 2.1

---

### 3.4 Task 2.3: Node.js Installation

**Description**: Install Node.js for frontend build tools.

**Detailed Steps**:

1. **Install Node.js 20 LTS**
   ```bash
   # Add NodeSource repository
   curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -

   # Install Node.js
   sudo apt install -y nodejs

   # Verify installation
   node --version
   npm --version
   ```

2. **Configure npm**
   ```bash
   # Set npm prefix for global packages
   mkdir -p ~/.npm-global
   npm config set prefix '~/.npm-global'

   # Add to PATH
   echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.bashrc
   source ~/.bashrc
   ```

3. **Install global packages**
   ```bash
   # Install useful global packages
   npm install -g npm@latest
   npm install -g eslint
   npm install -g prettier
   npm install -g nodemon
   ```

4. **Verify installation**
   ```bash
   # Check all installed
   node --version
   npm --version
   eslint --version
   prettier --version
   ```

**Acceptance Criteria**:
- [ ] Node.js 20 LTS installed
- [ ] npm configured
- [ ] Global packages installed
- [ ] All tools working

**Estimated Duration**: 30 minutes per workstation

**Dependencies**: Task 2.1

---

### 3.5 Task 2.4: System Dependencies Installation

**Description**: Install all system-level dependencies required for Odoo development.

**Detailed Steps**:

1. **Install Odoo dependencies**
   ```bash
   # Install system packages required by Odoo
   sudo apt install -y \
       libxml2-dev libxslt1-dev libldap2-dev libsasl2-dev \
       libssl-dev libjpeg-dev libpng-dev zlib1g-dev \
       libfreetype6-dev liblcms2-dev libwebp-dev \
       libharfbuzz-dev libfribidi-dev libxcb1-dev \
       wkhtmltopdf
   ```

2. **Install wkhtmltopdf (correct version)**
   ```bash
   # Download specific version for PDF generation
   wget https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltox_0.12.6.1-3.jammy_amd64.deb

   # Install
   sudo apt install -y ./wkhtmltox_0.12.6.1-3.jammy_amd64.deb

   # Verify
   wkhtmltopdf --version
   ```

3. **Install additional tools**
   ```bash
   # Install additional useful tools
   sudo apt install -y \
       htop \
       tmux \
       tree \
       jq \
       unzip \
       zip \
       rsync \
       net-tools
   ```

4. **Configure system limits**
   ```bash
   # Increase file descriptor limits
   sudo tee -a /etc/security/limits.conf << 'EOF'
   * soft nofile 65536
   * hard nofile 65536
   EOF

   # Apply without reboot
   ulimit -n 65536
   ```

**Acceptance Criteria**:
- [ ] All Odoo dependencies installed
- [ ] wkhtmltopdf working correctly
- [ ] Additional tools installed
- [ ] System limits configured

**Estimated Duration**: 45 minutes per workstation

**Dependencies**: Task 2.1

---

### 3.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Ubuntu 24.04 LTS installed (3 workstations) | System | [ ] |
| Python 3.11 configured | Environment | [ ] |
| Node.js 20 installed | Environment | [ ] |
| System dependencies installed | Packages | [ ] |

### 3.7 Milestone Sign-off Checklist

- [ ] All 3 workstations have Ubuntu 24.04 LTS
- [ ] Python 3.11 installed and configured
- [ ] Node.js 20 LTS installed
- [ ] All system dependencies installed
- [ ] System limits configured

---

## 4. Milestone 3: Version Control Configuration

### 4.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.3 |
| **Milestone Name** | Version Control Configuration |
| **Duration** | 1 day |
| **Start Date** | Week 1, Day 3 |
| **End Date** | Week 1, Day 3 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M0.2 |

### 4.2 Task 3.1: Git Installation and Configuration

**Description**: Install and configure Git on all workstations.

**Detailed Steps**:

1. **Install Git**
   ```bash
   # Install Git
   sudo apt install -y git

   # Verify installation
   git --version
   ```

2. **Configure Git globally**
   ```bash
   # Set user information
   git config --global user.name "Developer Name"
   git config --global user.email "developer@unisoft-bd.com"

   # Set default branch name
   git config --global init.defaultBranch main

   # Configure line endings
   git config --global core.autocrlf input

   # Set default editor
   git config --global core.editor "code --wait"

   # Configure merge tool
   git config --global merge.tool vscode
   git config --global mergetool.vscode.cmd 'code --wait $MERGED'

   # Configure diff tool
   git config --global diff.tool vscode
   git config --global difftool.vscode.cmd 'code --wait --diff $LOCAL $REMOTE'

   # Enable color output
   git config --global color.ui auto

   # Set pull behavior
   git config --global pull.rebase false
   ```

3. **Generate SSH key**
   ```bash
   # Generate ED25519 key
   ssh-keygen -t ed25519 -C "developer@unisoft-bd.com" -f ~/.ssh/id_ed25519

   # Start SSH agent
   eval "$(ssh-agent -s)"

   # Add key to agent
   ssh-add ~/.ssh/id_ed25519

   # Display public key (add to GitHub)
   cat ~/.ssh/id_ed25519.pub
   ```

4. **Configure SSH for GitHub**
   ```bash
   # Create SSH config
   cat >> ~/.ssh/config << 'EOF'
   Host github.com
       HostName github.com
       User git
       IdentityFile ~/.ssh/id_ed25519
       IdentitiesOnly yes
   EOF

   # Set permissions
   chmod 600 ~/.ssh/config
   ```

5. **Test GitHub connection**
   ```bash
   # Test SSH connection
   ssh -T git@github.com
   # Expected: Hi username! You've successfully authenticated...
   ```

**Acceptance Criteria**:
- [ ] Git installed on all workstations
- [ ] Git configured with correct settings
- [ ] SSH keys generated
- [ ] GitHub SSH connection working

**Estimated Duration**: 30 minutes per workstation

**Dependencies**: Task 2.1

---

### 4.3 Task 3.2: GitHub Repository Setup

**Description**: Create and configure the main GitHub repository.

**Detailed Steps**:

1. **Create GitHub organization**
   ```
   Organization name: smart-distribution-erp
   Billing email: billing@unisoft-bd.com
   Plan: Free (or Team if needed)
   ```

2. **Create main repository**
   ```
   Repository name: smart-distribution-erp
   Description: Smart Distribution ERP - Odoo 19 CE Implementation
   Visibility: Private
   Initialize with:
     - README.md
     - .gitignore (Python)
     - License: LGPL-3.0
   ```

3. **Configure repository settings**
   ```
   Settings:
   - Default branch: main
   - Require pull request reviews: Yes
   - Require status checks: Yes
   - Include administrators: No
   - Allow merge commits: Yes
   - Allow squash merging: Yes
   - Allow rebase merging: No
   - Automatically delete head branches: Yes
   ```

4. **Create branch protection rules**
   ```
   Branch: main
   Rules:
   - Require pull request before merging
   - Require approvals: 1
   - Require status checks to pass
   - Require conversation resolution
   - Do not allow bypassing

   Branch: develop
   Rules:
   - Require pull request before merging
   - Require approvals: 1
   - Require status checks to pass
   ```

5. **Create initial branches**
   ```bash
   # Clone repository
   git clone git@github.com:smart-distribution-erp/smart-distribution-erp.git
   cd smart-distribution-erp

   # Create develop branch
   git checkout -b develop
   git push -u origin develop

   # Return to main
   git checkout main
   ```

**Acceptance Criteria**:
- [ ] GitHub organization created
- [ ] Repository created with correct settings
- [ ] Branch protection rules configured
- [ ] Initial branches created

**Estimated Duration**: 1 hour

**Dependencies**: Task 3.1

---

### 4.4 Task 3.3: Repository Structure Setup

**Description**: Create the initial repository structure.

**Detailed Steps**:

1. **Create directory structure**
   ```bash
   # Clone and enter repository
   cd smart-distribution-erp

   # Create directory structure
   mkdir -p {custom_addons,config,scripts,tests,docs,.github/workflows}
   # v2.0: 5 Custom Modules (Tier 3) — sd_credit_control, sd_approval_workflow, sd_expiry_alert removed
   mkdir -p custom_addons/{sd_lc_management,sd_landing_cost}
   mkdir -p custom_addons/{sd_bangladesh_vat,sd_mobile_sales}
   mkdir -p custom_addons/sd_reports
   ```

   > **v2.0 OCA Module Installation**
   > After setting up custom module directories, clone OCA modules:
   > ```bash
   > # Create OCA addons directory
   > mkdir -p /opt/odoo19/oca_addons
   >
   > # Clone required OCA repositories (Tier 2A)
   > cd /opt/odoo19/oca_addons
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/web.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/account-financial-reporting.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/credit-control.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/server-ux.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/sale-workflow.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/purchase-workflow.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/reporting-engine.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/server-tools.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/stock-logistics-barcode.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/stock-logistics-workflow.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/mis-builder.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/account-reconcile.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/account-payment.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/account-invoicing.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/partner-contact.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/brand.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/queue.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/social.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/connector.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/rest-api.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/dms.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/server-auth.git
   > git clone --branch 19.0 --depth 1 https://github.com/OCA/manufacture.git
   >
   > # Update odoo.conf addons_path to include OCA
   > # addons_path = /opt/odoo19/odoo/addons,/opt/odoo19/custom_addons,/opt/odoo19/oca_addons/web,/opt/odoo19/oca_addons/credit-control,...
   > ```

2. **Create .gitignore**
   ```bash
   cat > .gitignore << 'EOF'
   # Python
   __pycache__/
   *.py[cod]
   *$py.class
   *.so
   .Python
   env/
   venv/
   .venv/
   ENV/

   # Odoo
   *.pyc
   filestore/
   sessions/
   *.log

   # IDE
   .idea/
   .vscode/
   *.swp
   *.swo
   *.sublime-workspace
   *.sublime-project

   # OS
   .DS_Store
   Thumbs.db
   *~

   # Environment
   .env
   .env.local
   .env.*.local
   *.local

   # Database
   *.sql
   *.dump
   *.backup

   # Node
   node_modules/
   npm-debug.log
   yarn-error.log

   # Build
   dist/
   build/
   *.egg-info/
   .eggs/

   # Testing
   .coverage
   htmlcov/
   .pytest_cache/
   .tox/

   # Docker
   docker-compose.override.yml
   EOF
   ```

3. **Create README.md**
   ```bash
   cat > README.md << 'EOF'
   # Smart Distribution ERP

   Enterprise Resource Planning solution for Smart Distribution (Pvt.) Ltd built on Odoo 19 Community Edition.

   ## Overview

   This project implements a comprehensive ERP system for FMCG distribution operations in Bangladesh, including:

   - Letter of Credit (LC) Management
   - Landing Cost Calculator
   - Credit Control System
   - Bangladesh VAT/AIT Compliance
   - Multi-warehouse Inventory Management
   - E-commerce Integration
   - Manufacturing Extension
   - HR Extension
   - Executive Dashboards

   ## Technology Stack

   - **ERP Framework**: Odoo 19 Community Edition
   - **Backend**: Python 3.11+
   - **Database**: PostgreSQL 15+
   - **Cache**: Redis 7.x
   - **Web Server**: Nginx
   - **Containerization**: Docker & Docker Compose

   ## Project Structure (v2.0 — 3-Tier Module Strategy)

   ```
   smart-distribution-erp/
   ├── custom_addons/          # Tier 3: 5 Custom Odoo modules
   │   ├── sd_lc_management/   # LC Management
   │   ├── sd_landing_cost/    # Landing Cost Calculator
   │   ├── sd_bangladesh_vat/  # Bangladesh VAT/AIT
   │   ├── sd_mobile_sales/    # Mobile Sales
   │   └── sd_reports/         # Reports
   ├── oca_addons/             # Tier 2A: 46 OCA Community modules
   ├── config/                 # Configuration files
   ├── scripts/                # Utility scripts
   ├── tests/                  # Test files
   ├── docs/                   # Documentation
   └── .github/                # GitHub Actions
   ```

   ## Getting Started

   ### Prerequisites

   - Ubuntu 24.04 LTS
   - Python 3.11+
   - PostgreSQL 15+
   - Docker & Docker Compose
   - Git

   ### Development Setup

   1. Clone the repository:
      ```bash
      git clone git@github.com:smart-distribution-erp/smart-distribution-erp.git
      cd smart-distribution-erp
      ```

   2. Start development environment:
      ```bash
      docker-compose up -d
      ```

   3. Access Odoo:
      - URL: http://localhost:8069
      - Database: sd_dev

   ## Development

   See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

   ## License

   This project is licensed under LGPL-3.0 - see the [LICENSE](LICENSE) file.

   ## Authors

   - Unisoft Systems Ltd

   ## Client

   - Smart Distribution (Pvt.) Ltd
   EOF
   ```

4. **Create CONTRIBUTING.md**
   ```bash
   cat > CONTRIBUTING.md << 'EOF'
   # Contributing Guidelines

   ## Development Workflow

   1. Create a feature branch from `develop`:
      ```bash
      git checkout develop
      git pull origin develop
      git checkout -b feature/SD-XXX-description
      ```

   2. Make your changes and commit:
      ```bash
      git add .
      git commit -m "feat(module): description"
      ```

   3. Push and create PR:
      ```bash
      git push -u origin feature/SD-XXX-description
      ```

   4. Create Pull Request to `develop` branch

   ## Commit Message Format

   ```
   <type>(<scope>): <subject>

   <body>

   <footer>
   ```

   ### Types
   - **feat**: New feature
   - **fix**: Bug fix
   - **docs**: Documentation
   - **style**: Formatting
   - **refactor**: Code restructuring
   - **test**: Adding tests
   - **chore**: Maintenance

   ## Code Style

   - Follow PEP 8 for Python code
   - Use 4 spaces for indentation
   - Maximum line length: 120 characters
   - Use meaningful variable names

   ## Pull Request Process

   1. Ensure CI passes
   2. Update documentation if needed
   3. Request review from at least 1 team member
   4. Squash commits before merging

   ## Module Development

   See [docs/development.md](docs/development.md) for Odoo module development guidelines.
   EOF
   ```

5. **Commit and push**
   ```bash
   git add .
   git commit -m "chore: initial repository structure"
   git push origin main
   ```

**Acceptance Criteria**:
- [ ] Directory structure created
- [ ] .gitignore configured
- [ ] README.md created
- [ ] CONTRIBUTING.md created
- [ ] Initial commit pushed

**Estimated Duration**: 1 hour

**Dependencies**: Task 3.2

---

### 4.5 Task 3.4: GitHub Templates Setup

**Description**: Create GitHub issue and PR templates.

**Detailed Steps**:

1. **Create issue templates**
   ```bash
   mkdir -p .github/ISSUE_TEMPLATE

   # Bug report template
   cat > .github/ISSUE_TEMPLATE/bug_report.md << 'EOF'
   ---
   name: Bug Report
   about: Report a bug to help us improve
   title: '[BUG] '
   labels: bug
   assignees: ''
   ---

   ## Bug Description
   A clear description of the bug.

   ## Steps to Reproduce
   1. Go to '...'
   2. Click on '...'
   3. See error

   ## Expected Behavior
   What you expected to happen.

   ## Actual Behavior
   What actually happened.

   ## Screenshots
   If applicable, add screenshots.

   ## Environment
   - OS: [e.g., Ubuntu 24.04 LTS]
   - Browser: [e.g., Chrome 120]
   - Odoo Version: [e.g., 19.0]

   ## Additional Context
   Any other relevant information.
   EOF

   # Feature request template
   cat > .github/ISSUE_TEMPLATE/feature_request.md << 'EOF'
   ---
   name: Feature Request
   about: Suggest a new feature
   title: '[FEATURE] '
   labels: enhancement
   assignees: ''
   ---

   ## Feature Description
   A clear description of the feature.

   ## Business Value
   Why is this feature needed?

   ## Proposed Solution
   How should this work?

   ## Alternative Solutions
   Other approaches considered.

   ## Additional Context
   Any other relevant information.
   EOF
   ```

2. **Create PR template**
   ```bash
   cat > .github/PULL_REQUEST_TEMPLATE.md << 'EOF'
   ## Description
   Brief description of changes.

   ## Related Issue
   Fixes #(issue number)

   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Refactoring
   - [ ] Other (describe)

   ## Changes Made
   - Change 1
   - Change 2

   ## Testing
   - [ ] Unit tests added/updated
   - [ ] Manual testing completed

   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-review completed
   - [ ] Documentation updated
   - [ ] No new warnings
   - [ ] Tests pass locally
   EOF
   ```

3. **Commit templates**
   ```bash
   git add .github/
   git commit -m "chore: add GitHub issue and PR templates"
   git push origin main
   ```

**Acceptance Criteria**:
- [ ] Bug report template created
- [ ] Feature request template created
- [ ] PR template created
- [ ] Templates committed

**Estimated Duration**: 30 minutes

**Dependencies**: Task 3.3

---

### 4.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Git configured on all workstations | Configuration | [ ] |
| GitHub repository created | Repository | [ ] |
| Repository structure created | Directory | [ ] |
| GitHub templates created | Markdown | [ ] |

### 4.7 Milestone Sign-off Checklist

- [ ] Git installed and configured on all workstations
- [ ] SSH keys added to GitHub
- [ ] Repository created with proper settings
- [ ] Branch protection rules configured
- [ ] Initial structure committed
- [ ] Templates in place

---

## 5. Milestone 4: Database Server Setup

### 5.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.4 |
| **Milestone Name** | Database Server Setup |
| **Duration** | 1 day |
| **Start Date** | Week 1, Day 4 |
| **End Date** | Week 1, Day 4 |
| **Assigned To** | Developer 2 |
| **Dependencies** | M0.2 |

### 5.2 Task 4.1: PostgreSQL Installation

**Description**: Install PostgreSQL 15 on all development workstations.

**Detailed Steps**:

1. **Add PostgreSQL repository**
   ```bash
   # Import repository key
   wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -

   # Add repository
   echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" | sudo tee /etc/apt/sources.list.d/pgdg.list

   # Update package list
   sudo apt update
   ```

2. **Install PostgreSQL 15**
   ```bash
   # Install PostgreSQL
   sudo apt install -y postgresql-15 postgresql-client-15 postgresql-contrib-15

   # Verify installation
   psql --version
   ```

3. **Start and enable service**
   ```bash
   # Start PostgreSQL
   sudo systemctl start postgresql

   # Enable on boot
   sudo systemctl enable postgresql

   # Check status
   sudo systemctl status postgresql
   ```

4. **Verify installation**
   ```bash
   # Check cluster status
   pg_lsclusters

   # Expected output:
   # Ver Cluster Port Status Owner    Data directory
   # 15  main    5432 online postgres /var/lib/postgresql/15/main
   ```

**Acceptance Criteria**:
- [ ] PostgreSQL 15 installed
- [ ] Service running
- [ ] Service enabled on boot
- [ ] Cluster status verified

**Estimated Duration**: 30 minutes per workstation

**Dependencies**: Task 2.1

---

### 5.3 Task 4.2: PostgreSQL Configuration

**Description**: Configure PostgreSQL for Odoo development.

**Detailed Steps**:

1. **Create Odoo database user**
   ```bash
   # Switch to postgres user
   sudo -u postgres psql

   # Create odoo user
   CREATE USER odoo WITH CREATEDB PASSWORD 'odoo_dev_password';

   # Grant superuser for development (optional)
   ALTER USER odoo WITH SUPERUSER;

   # Exit psql
   \q
   ```

2. **Configure pg_hba.conf**
   ```bash
   # Edit authentication configuration
   sudo nano /etc/postgresql/15/main/pg_hba.conf

   # Add these lines (before other rules):
   # TYPE  DATABASE        USER            ADDRESS                 METHOD
   local   all             odoo                                    md5
   host    all             odoo            127.0.0.1/32            md5
   host    all             odoo            ::1/128                 md5
   ```

3. **Configure postgresql.conf**
   ```bash
   # Edit main configuration
   sudo nano /etc/postgresql/15/main/postgresql.conf

   # Set these parameters for development:
   listen_addresses = 'localhost'
   port = 5432
   max_connections = 100

   # Memory settings (adjust based on RAM)
   shared_buffers = 256MB
   effective_cache_size = 768MB
   maintenance_work_mem = 64MB
   work_mem = 16MB

   # Logging
   logging_collector = on
   log_directory = 'pg_log'
   log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
   log_statement = 'ddl'
   ```

4. **Restart PostgreSQL**
   ```bash
   # Restart service
   sudo systemctl restart postgresql

   # Verify status
   sudo systemctl status postgresql
   ```

5. **Test connection**
   ```bash
   # Test connection as odoo user
   psql -U odoo -h localhost -d postgres -c "SELECT version();"
   ```

**Acceptance Criteria**:
- [ ] Odoo user created
- [ ] Authentication configured
- [ ] PostgreSQL settings optimized
- [ ] Connection test successful

**Estimated Duration**: 30 minutes per workstation

**Dependencies**: Task 4.1

---

### 5.4 Task 4.3: Development Database Creation

**Description**: Create development database for Odoo.

**Detailed Steps**:

1. **Create development database**
   ```bash
   # Create database
   createdb -U odoo -h localhost sd_dev

   # Verify creation
   psql -U odoo -h localhost -c "\l" | grep sd_dev
   ```

2. **Create test database**
   ```bash
   # Create test database
   createdb -U odoo -h localhost sd_test

   # Verify creation
   psql -U odoo -h localhost -c "\l" | grep sd_test
   ```

3. **Install required extensions**
   ```bash
   # Connect to development database
   psql -U odoo -h localhost -d sd_dev

   # Install extensions
   CREATE EXTENSION IF NOT EXISTS unaccent;
   CREATE EXTENSION IF NOT EXISTS pg_trgm;

   # Exit
   \q

   # Repeat for test database
   psql -U odoo -h localhost -d sd_test -c "CREATE EXTENSION IF NOT EXISTS unaccent;"
   psql -U odoo -h localhost -d sd_test -c "CREATE EXTENSION IF NOT EXISTS pg_trgm;"
   ```

4. **Verify extensions**
   ```bash
   # List extensions
   psql -U odoo -h localhost -d sd_dev -c "\dx"
   ```

**Acceptance Criteria**:
- [ ] Development database created
- [ ] Test database created
- [ ] Required extensions installed
- [ ] Extensions verified

**Estimated Duration**: 15 minutes

**Dependencies**: Task 4.2

---

### 5.5 Task 4.4: pgAdmin Installation

**Description**: Install pgAdmin for database management.

**Detailed Steps**:

1. **Install pgAdmin**
   ```bash
   # Add pgAdmin repository
   curl -fsS https://www.pgadmin.org/static/packages_pgadmin_org.pub | sudo gpg --dearmor -o /usr/share/keyrings/packages-pgadmin-org.gpg

   echo "deb [signed-by=/usr/share/keyrings/packages-pgadmin-org.gpg] https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/$(lsb_release -cs) pgadmin4 main" | sudo tee /etc/apt/sources.list.d/pgadmin4.list

   sudo apt update
   sudo apt install -y pgadmin4-desktop
   ```

2. **Configure pgAdmin**
   ```
   # Launch pgAdmin
   # Add new server:
   Name: SD Development
   Host: localhost
   Port: 5432
   Username: odoo
   Password: odoo_dev_password
   Save password: Yes
   ```

3. **Verify connection**
   - Connect to server
   - Browse to sd_dev database
   - Verify extensions visible

**Acceptance Criteria**:
- [ ] pgAdmin installed
- [ ] Server connection configured
- [ ] Connection verified

**Estimated Duration**: 20 minutes per workstation

**Dependencies**: Task 4.2

---

### 5.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| PostgreSQL 15 installed | Service | [ ] |
| Odoo user configured | Database user | [ ] |
| Development databases created | Database | [ ] |
| pgAdmin installed | Application | [ ] |

### 5.7 Milestone Sign-off Checklist

- [ ] PostgreSQL 15 running on all workstations
- [ ] Odoo user created with correct permissions
- [ ] sd_dev and sd_test databases created
- [ ] Required extensions installed
- [ ] pgAdmin connected successfully

---

## 6. Milestone 5: Development Environment Configuration

### 6.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.5 |
| **Milestone Name** | Development Environment Configuration |
| **Duration** | 1 day |
| **Start Date** | Week 1, Day 4 |
| **End Date** | Week 1, Day 5 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M0.4 |

### 6.2 Task 5.1: Odoo Source Code Setup

**Description**: Download and configure Odoo 19 source code.

**Detailed Steps**:

1. **Create directory structure**
   ```bash
   # Create development directory
   mkdir -p ~/development/smart_distribution
   cd ~/development/smart_distribution
   ```

2. **Clone Odoo 19**
   ```bash
   # Clone Odoo repository
   git clone --depth 1 --branch 19.0 https://github.com/odoo/odoo.git

   # Verify clone
   ls -la odoo/
   ```

3. **Create Python virtual environment**
   ```bash
   # Create venv
   python3.11 -m venv venv

   # Activate venv
   source venv/bin/activate

   # Verify Python version
   python --version
   ```

4. **Install Odoo requirements**
   ```bash
   # Upgrade pip
   pip install --upgrade pip wheel setuptools

   # Install Odoo requirements
   pip install -r odoo/requirements.txt

   # Install additional development tools
   pip install watchdog pylint-odoo coverage pytest
   ```

5. **Link custom addons**
   ```bash
   # Clone project repository
   git clone git@github.com:smart-distribution-erp/smart-distribution-erp.git

   # Create symlink
   ln -s ~/development/smart_distribution/smart-distribution-erp/custom_addons custom_addons
   ```

6. **Verify setup**
   ```bash
   # Test Odoo startup
   python odoo/odoo-bin --help
   ```

**Acceptance Criteria**:
- [ ] Odoo 19 source cloned
- [ ] Virtual environment created
- [ ] Requirements installed
- [ ] Custom addons linked

**Estimated Duration**: 45 minutes per workstation

**Dependencies**: Task 4.3

---

### 6.3 Task 5.2: Odoo Configuration File

**Description**: Create Odoo configuration file for development.

**Detailed Steps**:

1. **Create config directory**
   ```bash
   mkdir -p ~/development/smart_distribution/config
   ```

2. **Create odoo.conf**
   ```bash
   cat > ~/development/smart_distribution/config/odoo.conf << 'EOF'
   [options]
   ; Database settings
   db_host = localhost
   db_port = 5432
   db_user = odoo
   db_password = odoo_dev_password
   db_name = sd_dev
   db_maxconn = 64

   ; Server settings
   http_port = 8069
   longpolling_port = 8072
   workers = 0
   max_cron_threads = 1

   ; Paths (v2.0: includes OCA addons for Tier 2A modules)
   addons_path = /home/developer/development/smart_distribution/odoo/addons,/home/developer/development/smart_distribution/custom_addons,/home/developer/development/smart_distribution/oca_addons/*
   data_dir = /home/developer/development/smart_distribution/data

   ; Logging
   log_level = debug
   log_handler = :DEBUG
   logfile = /home/developer/development/smart_distribution/logs/odoo.log

   ; Development settings
   dev_mode = reload,qweb,werkzeug,xml

   ; Performance (Development)
   limit_memory_hard = 2684354560
   limit_memory_soft = 2147483648
   limit_request = 8192
   limit_time_cpu = 600
   limit_time_real = 1200

   ; Security
   admin_passwd = admin_dev_password
   list_db = True
   EOF
   ```

3. **Create directories**
   ```bash
   mkdir -p ~/development/smart_distribution/{data,logs}
   ```

4. **Test configuration**
   ```bash
   cd ~/development/smart_distribution
   source venv/bin/activate

   # Start Odoo with config
   python odoo/odoo-bin -c config/odoo.conf
   ```

5. **Initialize database**
   ```bash
   # Initialize sd_dev database
   python odoo/odoo-bin -c config/odoo.conf -d sd_dev -i base --stop-after-init
   ```

**Acceptance Criteria**:
- [ ] Configuration file created
- [ ] Directories created
- [ ] Odoo starts successfully
- [ ] Database initialized

**Estimated Duration**: 30 minutes per workstation

**Dependencies**: Task 5.1

---

### 6.4 Task 5.3: Redis Installation

**Description**: Install Redis for session management and caching.

**Detailed Steps**:

1. **Install Redis**
   ```bash
   # Install Redis
   sudo apt install -y redis-server

   # Start Redis
   sudo systemctl start redis-server

   # Enable on boot
   sudo systemctl enable redis-server

   # Verify
   redis-cli ping
   # Expected: PONG
   ```

2. **Configure Redis**
   ```bash
   # Edit configuration
   sudo nano /etc/redis/redis.conf

   # Set:
   bind 127.0.0.1
   port 6379
   maxmemory 256mb
   maxmemory-policy allkeys-lru
   ```

3. **Restart Redis**
   ```bash
   sudo systemctl restart redis-server
   sudo systemctl status redis-server
   ```

4. **Test Redis**
   ```bash
   redis-cli
   SET test "Hello"
   GET test
   DEL test
   quit
   ```

**Acceptance Criteria**:
- [ ] Redis installed
- [ ] Redis configured
- [ ] Redis running
- [ ] Connection test successful

**Estimated Duration**: 15 minutes per workstation

**Dependencies**: Task 2.1

---

### 6.5 Task 5.4: Environment Variables Configuration

**Description**: Set up environment variables for development.

**Detailed Steps**:

1. **Create .env file**
   ```bash
   cat > ~/development/smart_distribution/.env << 'EOF'
   # Odoo Environment Variables
   ODOO_RC=/home/developer/development/smart_distribution/config/odoo.conf

   # Database
   PGHOST=localhost
   PGPORT=5432
   PGUSER=odoo
   PGPASSWORD=odoo_dev_password
   PGDATABASE=sd_dev

   # Redis
   REDIS_HOST=localhost
   REDIS_PORT=6379

   # Development
   ODOO_DEV_MODE=reload,qweb,werkzeug,xml
   EOF
   ```

2. **Add to shell profile**
   ```bash
   # Add to .bashrc
   echo 'set -a; source ~/development/smart_distribution/.env; set +a' >> ~/.bashrc

   # Reload
   source ~/.bashrc
   ```

3. **Create development scripts**
   ```bash
   mkdir -p ~/development/smart_distribution/scripts

   # Start script
   cat > ~/development/smart_distribution/scripts/start.sh << 'EOF'
   #!/bin/bash
   cd ~/development/smart_distribution
   source venv/bin/activate
   python odoo/odoo-bin -c config/odoo.conf
   EOF

   # Make executable
   chmod +x ~/development/smart_distribution/scripts/start.sh
   ```

4. **Create shell aliases**
   ```bash
   cat >> ~/.bashrc << 'EOF'
   # Smart Distribution Development Aliases
   alias sd-start='~/development/smart_distribution/scripts/start.sh'
   alias sd-activate='cd ~/development/smart_distribution && source venv/bin/activate'
   alias sd-log='tail -f ~/development/smart_distribution/logs/odoo.log'
   alias sd-shell='cd ~/development/smart_distribution && source venv/bin/activate && python odoo/odoo-bin shell -c config/odoo.conf -d sd_dev'
   EOF

   source ~/.bashrc
   ```

**Acceptance Criteria**:
- [ ] Environment file created
- [ ] Shell profile updated
- [ ] Scripts created
- [ ] Aliases configured

**Estimated Duration**: 20 minutes per workstation

**Dependencies**: Task 5.2

---

### 6.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Odoo 19 source configured | Directory | [ ] |
| odoo.conf created | Config file | [ ] |
| Redis installed | Service | [ ] |
| Environment configured | Scripts | [ ] |

### 6.7 Milestone Sign-off Checklist

- [ ] Odoo 19 source code set up
- [ ] Virtual environment with all requirements
- [ ] Configuration file working
- [ ] Redis installed and running
- [ ] Development scripts created
- [ ] Odoo starts and connects to database

---

## 7. Milestone 6: Docker & Containerization Setup

### 7.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.6 |
| **Milestone Name** | Docker & Containerization Setup |
| **Duration** | 1 day |
| **Start Date** | Week 1, Day 5 |
| **End Date** | Week 1, Day 5 |
| **Assigned To** | Developer 2 |
| **Dependencies** | M0.5 |

### 7.2 Task 6.1: Docker Installation

**Description**: Install Docker and Docker Compose.

**Detailed Steps**:

1. **Install Docker**
   ```bash
   # Install prerequisites
   sudo apt install -y apt-transport-https ca-certificates curl gnupg lsb-release

   # Add Docker GPG key
   curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

   # Add Docker repository
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

   # Install Docker
   sudo apt update
   sudo apt install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
   ```

2. **Configure Docker user**
   ```bash
   # Add user to docker group
   sudo usermod -aG docker $USER

   # Apply group change (or logout/login)
   newgrp docker
   ```

3. **Verify installation**
   ```bash
   # Check Docker version
   docker --version

   # Check Docker Compose version
   docker compose version

   # Run test container
   docker run hello-world
   ```

4. **Configure Docker daemon**
   ```bash
   # Create daemon configuration
   sudo mkdir -p /etc/docker
   sudo tee /etc/docker/daemon.json << 'EOF'
   {
     "log-driver": "json-file",
     "log-opts": {
       "max-size": "10m",
       "max-file": "3"
     },
     "storage-driver": "overlay2"
   }
   EOF

   # Restart Docker
   sudo systemctl restart docker
   ```

**Acceptance Criteria**:
- [ ] Docker installed
- [ ] Docker Compose installed
- [ ] User can run docker commands
- [ ] Test container runs

**Estimated Duration**: 30 minutes per workstation

**Dependencies**: Task 2.1

---

### 7.3 Task 6.2: Docker Compose Configuration

**Description**: Create Docker Compose configuration for development.

**Detailed Steps**:

1. **Create docker-compose.yml**
   ```bash
   cd ~/development/smart_distribution

   cat > docker-compose.yml << 'EOF'
   version: '3.8'

   services:
     odoo:
       image: odoo:19.0
       container_name: sd_odoo_dev
       depends_on:
         - postgres
         - redis
       ports:
         - "8069:8069"
         - "8072:8072"
       volumes:
         - ./custom_addons:/mnt/extra-addons:ro
         - ./config/docker-odoo.conf:/etc/odoo/odoo.conf:ro
         - odoo-data:/var/lib/odoo
       environment:
         - HOST=postgres
         - USER=odoo
         - PASSWORD=odoo_dev_password
       command: --dev=reload,qweb,werkzeug,xml
       networks:
         - sd_network

     postgres:
       image: postgres:15
       container_name: sd_postgres_dev
       environment:
         - POSTGRES_USER=odoo
         - POSTGRES_PASSWORD=odoo_dev_password
         - POSTGRES_DB=postgres
       ports:
         - "5433:5432"
       volumes:
         - postgres-data:/var/lib/postgresql/data
       networks:
         - sd_network

     redis:
       image: redis:7-alpine
       container_name: sd_redis_dev
       ports:
         - "6380:6379"
       volumes:
         - redis-data:/data
       networks:
         - sd_network

     pgadmin:
       image: dpage/pgadmin4:latest
       container_name: sd_pgadmin_dev
       environment:
         - PGADMIN_DEFAULT_EMAIL=admin@smartdistribution.com
         - PGADMIN_DEFAULT_PASSWORD=admin
         - PGADMIN_LISTEN_PORT=5050
       ports:
         - "5050:5050"
       networks:
         - sd_network
       depends_on:
         - postgres

   volumes:
     odoo-data:
     postgres-data:
     redis-data:

   networks:
     sd_network:
       driver: bridge
   EOF
   ```

2. **Create Docker-specific Odoo config**
   ```bash
   cat > config/docker-odoo.conf << 'EOF'
   [options]
   db_host = postgres
   db_port = 5432
   db_user = odoo
   db_password = odoo_dev_password
   db_maxconn = 64

   http_port = 8069
   longpolling_port = 8072
   workers = 0
   max_cron_threads = 1

   addons_path = /mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons
   data_dir = /var/lib/odoo

   log_level = debug
   dev_mode = reload,qweb,werkzeug,xml

   admin_passwd = admin_docker_password
   list_db = True
   EOF
   ```

3. **Test Docker setup**
   ```bash
   # Start all services
   docker compose up -d

   # Check status
   docker compose ps

   # View logs
   docker compose logs -f odoo
   ```

4. **Create Docker management scripts**
   ```bash
   # Start script
   cat > scripts/docker-start.sh << 'EOF'
   #!/bin/bash
   cd ~/development/smart_distribution
   docker compose up -d
   echo "Services started. Access Odoo at http://localhost:8069"
   EOF

   # Stop script
   cat > scripts/docker-stop.sh << 'EOF'
   #!/bin/bash
   cd ~/development/smart_distribution
   docker compose down
   echo "Services stopped."
   EOF

   # Logs script
   cat > scripts/docker-logs.sh << 'EOF'
   #!/bin/bash
   cd ~/development/smart_distribution
   docker compose logs -f odoo
   EOF

   chmod +x scripts/docker-*.sh
   ```

**Acceptance Criteria**:
- [ ] docker-compose.yml created
- [ ] Docker Odoo config created
- [ ] All services start
- [ ] Odoo accessible at localhost:8069

**Estimated Duration**: 45 minutes

**Dependencies**: Task 6.1

---

### 7.4 Task 6.3: Development Dockerfile

**Description**: Create custom Dockerfile for development.

**Detailed Steps**:

1. **Create Dockerfile**
   ```bash
   cat > Dockerfile << 'EOF'
   FROM odoo:19.0

   USER root

   # Install additional development dependencies
   RUN apt-get update && apt-get install -y \
       vim \
       curl \
       git \
       && rm -rf /var/lib/apt/lists/*

   # Install Python development tools
   RUN pip3 install --no-cache-dir \
       pylint-odoo \
       watchdog \
       coverage \
       pytest

   # Create custom addons directory
   RUN mkdir -p /mnt/extra-addons && chown -R odoo:odoo /mnt/extra-addons

   USER odoo

   # Set environment variables
   ENV ODOO_RC=/etc/odoo/odoo.conf

   EXPOSE 8069 8072

   CMD ["odoo", "--dev=reload,qweb,werkzeug,xml"]
   EOF
   ```

2. **Update docker-compose for custom image**
   ```bash
   # Add build context to docker-compose.yml
   # Under odoo service, change:
   # image: odoo:19.0
   # to:
   # build: .
   ```

3. **Build custom image**
   ```bash
   docker compose build odoo
   ```

**Acceptance Criteria**:
- [ ] Dockerfile created
- [ ] Custom image builds
- [ ] Development tools included

**Estimated Duration**: 30 minutes

**Dependencies**: Task 6.2

---

### 7.5 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Docker installed | Software | [ ] |
| docker-compose.yml | Config | [ ] |
| Custom Dockerfile | Docker | [ ] |
| Management scripts | Scripts | [ ] |

### 7.6 Milestone Sign-off Checklist

- [ ] Docker and Docker Compose installed
- [ ] All containers start successfully
- [ ] Odoo accessible via Docker
- [ ] Database accessible via pgAdmin
- [ ] Development scripts working

---

## 8. Milestone 7: IDE & Development Tools Configuration

### 8.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.7 |
| **Milestone Name** | IDE & Development Tools Configuration |
| **Duration** | 1 day |
| **Start Date** | Week 2, Day 1 |
| **End Date** | Week 2, Day 1 |
| **Assigned To** | Developer 3 |
| **Dependencies** | M0.5 |

### 8.2 Task 7.1: VSCode Installation

**Description**: Install and configure Visual Studio Code.

**Detailed Steps**:

1. **Install VSCode**
   ```bash
   # Download and install
   wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
   sudo install -o root -g root -m 644 packages.microsoft.gpg /etc/apt/trusted.gpg.d/
   sudo sh -c 'echo "deb [arch=amd64] https://packages.microsoft.com/repos/vscode stable main" > /etc/apt/sources.list.d/vscode.list'

   sudo apt update
   sudo apt install -y code
   ```

2. **Verify installation**
   ```bash
   code --version
   ```

**Acceptance Criteria**:
- [ ] VSCode installed
- [ ] Launches correctly

**Estimated Duration**: 15 minutes per workstation

**Dependencies**: Task 2.1

---

### 8.3 Task 7.2: VSCode Extensions Installation

**Description**: Install required VSCode extensions.

**Detailed Steps**:

1. **Install Python extensions**
   ```bash
   code --install-extension ms-python.python
   code --install-extension ms-python.vscode-pylance
   code --install-extension ms-python.debugpy
   ```

2. **Install Odoo extensions**
   ```bash
   code --install-extension mstuttgart.odoo-snippets
   code --install-extension trinhanhngoc.vscode-odoo
   ```

3. **Install Git extensions**
   ```bash
   code --install-extension eamodio.gitlens
   code --install-extension mhutchie.git-graph
   ```

4. **Install Docker extensions**
   ```bash
   code --install-extension ms-azuretools.vscode-docker
   code --install-extension ms-vscode-remote.remote-containers
   ```

5. **Install database extensions**
   ```bash
   code --install-extension cweijan.vscode-postgresql-client2
   ```

6. **Install XML/formatting extensions**
   ```bash
   code --install-extension redhat.vscode-xml
   code --install-extension esbenp.prettier-vscode
   code --install-extension dbaeumer.vscode-eslint
   ```

7. **Install utility extensions**
   ```bash
   code --install-extension humao.rest-client
   code --install-extension streetsidesoftware.code-spell-checker
   code --install-extension wayou.vscode-todo-highlight
   ```

8. **Verify extensions**
   ```bash
   code --list-extensions
   ```

**Acceptance Criteria**:
- [ ] All extensions installed
- [ ] Extensions functional

**Estimated Duration**: 20 minutes per workstation

**Dependencies**: Task 7.1

---

### 8.4 Task 7.3: VSCode Settings Configuration

**Description**: Configure VSCode settings for the project.

**Detailed Steps**:

1. **Create workspace settings**
   ```bash
   mkdir -p ~/development/smart_distribution/.vscode

   cat > ~/development/smart_distribution/.vscode/settings.json << 'EOF'
   {
     // Python settings
     "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
     "python.analysis.typeCheckingMode": "basic",
     "python.linting.enabled": true,
     "python.linting.pylintEnabled": true,
     "python.linting.pylintArgs": [
       "--load-plugins=pylint_odoo",
       "--rcfile=${workspaceFolder}/.pylintrc"
     ],
     "python.formatting.provider": "black",
     "python.formatting.blackArgs": [
       "--line-length=120"
     ],

     // Editor settings
     "editor.formatOnSave": true,
     "editor.rulers": [120],
     "editor.tabSize": 4,
     "editor.insertSpaces": true,
     "editor.trimAutoWhitespace": true,
     "files.trimTrailingWhitespace": true,
     "files.insertFinalNewline": true,

     // File associations
     "files.associations": {
       "*.xml": "xml"
     },

     // XML settings
     "xml.format.splitAttributes": true,

     // Git settings
     "git.autofetch": true,

     // Terminal settings
     "terminal.integrated.defaultProfile.linux": "bash",

     // Search exclusions
     "search.exclude": {
       "**/node_modules": true,
       "**/venv": true,
       "**/__pycache__": true,
       "**/odoo": true
     }
   }
   EOF
   ```

2. **Create launch configuration**
   ```bash
   cat > ~/development/smart_distribution/.vscode/launch.json << 'EOF'
   {
     "version": "0.2.0",
     "configurations": [
       {
         "name": "Odoo: Start Server",
         "type": "debugpy",
         "request": "launch",
         "program": "${workspaceFolder}/odoo/odoo-bin",
         "args": [
           "-c", "${workspaceFolder}/config/odoo.conf"
         ],
         "cwd": "${workspaceFolder}",
         "console": "integratedTerminal",
         "justMyCode": false
       },
       {
         "name": "Odoo: Update Module",
         "type": "debugpy",
         "request": "launch",
         "program": "${workspaceFolder}/odoo/odoo-bin",
         "args": [
           "-c", "${workspaceFolder}/config/odoo.conf",
           "-u", "${input:moduleName}",
           "--stop-after-init"
         ],
         "cwd": "${workspaceFolder}",
         "console": "integratedTerminal"
       },
       {
         "name": "Odoo: Run Tests",
         "type": "debugpy",
         "request": "launch",
         "program": "${workspaceFolder}/odoo/odoo-bin",
         "args": [
           "-c", "${workspaceFolder}/config/odoo.conf",
           "--test-enable",
           "--test-tags", "${input:testTags}",
           "--stop-after-init"
         ],
         "cwd": "${workspaceFolder}",
         "console": "integratedTerminal"
       }
     ],
     "inputs": [
       {
         "id": "moduleName",
         "type": "promptString",
         "description": "Module name to update"
       },
       {
         "id": "testTags",
         "type": "promptString",
         "description": "Test tags to run"
       }
     ]
   }
   EOF
   ```

3. **Create extensions recommendations**
   ```bash
   cat > ~/development/smart_distribution/.vscode/extensions.json << 'EOF'
   {
     "recommendations": [
       "ms-python.python",
       "ms-python.vscode-pylance",
       "mstuttgart.odoo-snippets",
       "eamodio.gitlens",
       "ms-azuretools.vscode-docker",
       "redhat.vscode-xml",
       "esbenp.prettier-vscode",
       "humao.rest-client"
     ]
   }
   EOF
   ```

**Acceptance Criteria**:
- [ ] Settings configured
- [ ] Launch configurations working
- [ ] Extensions recommended

**Estimated Duration**: 30 minutes

**Dependencies**: Task 7.2

---

### 8.5 Task 7.4: Linting Configuration

**Description**: Configure linting tools for code quality.

**Detailed Steps**:

1. **Create .pylintrc**
   ```bash
   cat > ~/development/smart_distribution/.pylintrc << 'EOF'
   [MASTER]
   load-plugins=pylint_odoo

   [ODOOLINT]
   readme_template_url="https://github.com/OCA/maintainer-tools/blob/master/template/module/README.rst"

   [MESSAGES CONTROL]
   disable=
       manifest-required-author,
       missing-readme,
       file-not-used,
       consider-merging-classes-inherited

   [FORMAT]
   max-line-length=120

   [SIMILARITIES]
   min-similarity-lines=8
   EOF
   ```

2. **Create .flake8**
   ```bash
   cat > ~/development/smart_distribution/.flake8 << 'EOF'
   [flake8]
   max-line-length = 120
   exclude =
       .git,
       __pycache__,
       venv,
       odoo
   ignore =
       E501,
       W503
   EOF
   ```

3. **Create pyproject.toml**
   ```bash
   cat > ~/development/smart_distribution/pyproject.toml << 'EOF'
   [tool.black]
   line-length = 120
   target-version = ['py311']
   include = '\.pyi?$'
   exclude = '''
   /(
       \.git
       | \.hg
       | \.mypy_cache
       | \.tox
       | \.venv
       | venv
       | _build
       | buck-out
       | build
       | dist
       | odoo
   )/
   '''

   [tool.isort]
   profile = "black"
   line_length = 120
   skip = ["venv", "odoo"]
   known_odoo = ["odoo"]
   sections = ["FUTURE", "STDLIB", "THIRDPARTY", "ODOO", "FIRSTPARTY", "LOCALFOLDER"]

   [tool.pytest.ini_options]
   testpaths = ["tests"]
   python_files = "test_*.py"
   EOF
   ```

**Acceptance Criteria**:
- [ ] Pylint configured
- [ ] Flake8 configured
- [ ] Black configured
- [ ] isort configured

**Estimated Duration**: 20 minutes

**Dependencies**: Task 7.3

---

### 8.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| VSCode installed | Software | [ ] |
| Extensions installed | Extensions | [ ] |
| Workspace settings | JSON | [ ] |
| Linting configuration | Config files | [ ] |

### 8.7 Milestone Sign-off Checklist

- [ ] VSCode installed on all workstations
- [ ] All required extensions installed
- [ ] Workspace settings configured
- [ ] Debugging configurations working
- [ ] Linting tools configured

---

## 9. Milestone 8: CI/CD Pipeline Setup

### 9.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.8 |
| **Milestone Name** | CI/CD Pipeline Setup |
| **Duration** | 1 day |
| **Start Date** | Week 2, Day 2 |
| **End Date** | Week 2, Day 2 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M0.3, M0.6 |

### 9.2 Task 8.1: GitHub Actions Workflow

**Description**: Create CI/CD pipeline using GitHub Actions.

**Detailed Steps**:

1. **Create CI workflow**
   ```bash
   mkdir -p .github/workflows

   cat > .github/workflows/ci.yml << 'EOF'
   name: CI

   on:
     push:
       branches: [main, develop]
     pull_request:
       branches: [main, develop]

   jobs:
     lint:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4

         - name: Set up Python
           uses: actions/setup-python@v5
           with:
             python-version: '3.11'

         - name: Install dependencies
           run: |
             python -m pip install --upgrade pip
             pip install flake8 black isort pylint-odoo

         - name: Run flake8
           run: flake8 custom_addons --count --show-source --statistics

         - name: Run black check
           run: black --check custom_addons

         - name: Run isort check
           run: isort --check-only custom_addons

     test:
       runs-on: ubuntu-latest
       needs: lint

       services:
         postgres:
           image: postgres:15
           env:
             POSTGRES_USER: odoo
             POSTGRES_PASSWORD: odoo
             POSTGRES_DB: test_db
           ports:
             - 5432:5432
           options: >-
             --health-cmd pg_isready
             --health-interval 10s
             --health-timeout 5s
             --health-retries 5

       steps:
         - uses: actions/checkout@v4

         - name: Set up Python
           uses: actions/setup-python@v5
           with:
             python-version: '3.11'

         - name: Install system dependencies
           run: |
             sudo apt-get update
             sudo apt-get install -y libldap2-dev libsasl2-dev

         - name: Clone Odoo
           run: |
             git clone --depth 1 --branch 19.0 https://github.com/odoo/odoo.git

         - name: Install Odoo requirements
           run: |
             pip install -r odoo/requirements.txt
             pip install coverage pytest

         - name: Run tests
           run: |
             python odoo/odoo-bin -c tests/test_odoo.conf -d test_db --test-enable --stop-after-init -i sd_core
           env:
             PGHOST: localhost
             PGUSER: odoo
             PGPASSWORD: odoo
   EOF
   ```

2. **Create test configuration**
   ```bash
   mkdir -p tests

   cat > tests/test_odoo.conf << 'EOF'
   [options]
   db_host = localhost
   db_port = 5432
   db_user = odoo
   db_password = odoo
   db_name = test_db
   addons_path = odoo/addons,custom_addons,oca_addons/*
   test_enable = True
   stop_after_init = True
   EOF
   ```

3. **Commit workflow**
   ```bash
   git add .github/workflows tests/
   git commit -m "ci: add GitHub Actions CI workflow"
   git push origin main
   ```

**Acceptance Criteria**:
- [ ] CI workflow created
- [ ] Lint job configured
- [ ] Test job configured
- [ ] Pipeline runs successfully

**Estimated Duration**: 2 hours

**Dependencies**: Task 3.4

---

### 9.3 Task 8.2: Pre-commit Hooks

**Description**: Set up pre-commit hooks for code quality.

**Detailed Steps**:

1. **Install pre-commit**
   ```bash
   pip install pre-commit
   ```

2. **Create pre-commit config**
   ```bash
   cat > .pre-commit-config.yaml << 'EOF'
   repos:
     - repo: https://github.com/pre-commit/pre-commit-hooks
       rev: v4.5.0
       hooks:
         - id: trailing-whitespace
         - id: end-of-file-fixer
         - id: check-yaml
         - id: check-xml
         - id: check-added-large-files
           args: ['--maxkb=1000']
         - id: check-merge-conflict
         - id: debug-statements

     - repo: https://github.com/psf/black
       rev: 24.2.0
       hooks:
         - id: black
           args: ['--line-length=120']

     - repo: https://github.com/pycqa/isort
       rev: 5.13.2
       hooks:
         - id: isort
           args: ['--profile=black', '--line-length=120']

     - repo: https://github.com/pycqa/flake8
       rev: 7.0.0
       hooks:
         - id: flake8
           args: ['--max-line-length=120']
           exclude: ^odoo/

     - repo: https://github.com/OCA/pylint-odoo
       rev: v9.0.5
       hooks:
         - id: pylint_odoo
           args: ['--disable=manifest-required-author,missing-readme']
   EOF
   ```

3. **Install hooks**
   ```bash
   pre-commit install
   ```

4. **Test hooks**
   ```bash
   pre-commit run --all-files
   ```

5. **Commit configuration**
   ```bash
   git add .pre-commit-config.yaml
   git commit -m "chore: add pre-commit hooks"
   git push origin main
   ```

**Acceptance Criteria**:
- [ ] Pre-commit installed
- [ ] Hooks configured
- [ ] Hooks run on commit
- [ ] All checks pass

**Estimated Duration**: 1 hour

**Dependencies**: Task 8.1

---

### 9.4 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| CI workflow | YAML | [ ] |
| Test configuration | Config | [ ] |
| Pre-commit hooks | YAML | [ ] |

### 9.5 Milestone Sign-off Checklist

- [ ] GitHub Actions CI workflow running
- [ ] Lint checks pass
- [ ] Test job configured
- [ ] Pre-commit hooks installed
- [ ] All developers have hooks

---

## 10. Milestone 9: Documentation & Wiki Setup

### 10.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.9 |
| **Milestone Name** | Documentation & Wiki Setup |
| **Duration** | 0.5 days |
| **Start Date** | Week 2, Day 3 |
| **End Date** | Week 2, Day 3 |
| **Assigned To** | Developer 3 |
| **Dependencies** | M0.3 |

### 10.2 Task 9.1: GitHub Wiki Setup

**Description**: Create project wiki structure.

**Detailed Steps**:

1. **Enable wiki in repository settings**
   - Go to repository Settings
   - Enable Wiki feature

2. **Create wiki structure**
   ```
   Wiki pages:
   - Home
   - Getting-Started
   - Development-Guidelines
   - Module-Development
   - Testing-Guide
   - Deployment-Guide
   - Troubleshooting
   - API-Reference
   ```

3. **Create Home page**
   ```markdown
   # Smart Distribution ERP Wiki

   Welcome to the Smart Distribution ERP project wiki.

   ## Quick Links

   - [[Getting Started]]
   - [[Development Guidelines]]
   - [[Module Development]]
   - [[Testing Guide]]
   - [[Deployment Guide]]
   - [[Troubleshooting]]

   ## Project Overview

   Smart Distribution ERP is built on Odoo 19 CE for FMCG distribution operations in Bangladesh.

   ## Team

   - Lead Developer
   - Developer 2
   - Developer 3
   ```

4. **Create Getting Started page**
   - Document setup steps
   - Link to relevant sections

**Acceptance Criteria**:
- [ ] Wiki enabled
- [ ] Structure created
- [ ] Basic pages populated

**Estimated Duration**: 2 hours

**Dependencies**: Task 3.2

---

### 10.3 Task 9.2: Project Documentation Structure

**Description**: Create documentation directory structure.

**Detailed Steps**:

1. **Create docs structure**
   ```bash
   mkdir -p docs/{api,modules,guides,architecture}

   # Create index file
   cat > docs/README.md << 'EOF'
   # Smart Distribution ERP Documentation

   ## Contents

   - [Architecture](architecture/README.md)
   - [Module Development](modules/README.md)
   - [API Reference](api/README.md)
   - [Guides](guides/README.md)

   ## Quick Links

   - [Getting Started](guides/getting-started.md)
   - [Development Setup](guides/development-setup.md)
   - [Contributing](../CONTRIBUTING.md)
   EOF
   ```

2. **Commit documentation**
   ```bash
   git add docs/
   git commit -m "docs: add documentation structure"
   git push origin main
   ```

**Acceptance Criteria**:
- [ ] Documentation structure created
- [ ] Index files created
- [ ] Committed to repository

**Estimated Duration**: 1 hour

**Dependencies**: Task 9.1

---

### 10.4 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| GitHub Wiki | Wiki | [ ] |
| Documentation structure | Directory | [ ] |

### 10.5 Milestone Sign-off Checklist

- [ ] Wiki enabled and structured
- [ ] Documentation directory created
- [ ] Basic documentation in place

---

## 11. Milestone 10: Phase Review & Sign-off

### 11.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M0.10 |
| **Milestone Name** | Phase Review & Sign-off |
| **Duration** | 0.5 days |
| **Start Date** | Week 2, Day 4 |
| **End Date** | Week 2, Day 4 |
| **Assigned To** | Lead Developer, PM |
| **Dependencies** | M0.1-M0.9 |

### 11.2 Task 10.1: Environment Verification

**Description**: Verify all development environments are working.

**Detailed Steps**:

1. **Create verification checklist**
   ```markdown
   # Environment Verification Checklist

   ## Workstation 1 (Lead Developer)
   - [ ] Ubuntu 24.04 LTS installed
   - [ ] Python 3.11 working
   - [ ] Git configured
   - [ ] PostgreSQL running
   - [ ] Docker working
   - [ ] VSCode configured
   - [ ] Odoo starts
   - [ ] CI pipeline access

   ## Workstation 2 (Developer 2)
   [Same checklist]

   ## Workstation 3 (Developer 3)
   [Same checklist]
   ```

2. **Run verification tests**
   - Start Odoo on each workstation
   - Run sample test
   - Push test commit
   - Verify CI runs

3. **Document any issues**
   - Log in GitHub Issues
   - Assign for resolution

**Acceptance Criteria**:
- [ ] All workstations verified
- [ ] All tests pass
- [ ] Issues documented

**Estimated Duration**: 2 hours

**Dependencies**: M0.1-M0.9

---

### 11.3 Task 10.2: Phase Completion Report

**Description**: Create phase completion report.

**Detailed Steps**:

1. **Create report**
   ```markdown
   # Phase 0 Completion Report

   ## Summary
   - Phase: 0 - Project Initialization & Environment Setup
   - Duration: Week 1-2
   - Status: Complete

   ## Deliverables

   | Deliverable | Status | Notes |
   |-------------|--------|-------|
   | 3 Workstations configured | Complete | |
   | GitHub repository | Complete | |
   | Docker environment | Complete | |
   | CI/CD pipeline | Complete | |
   | Documentation | Complete | |

   ## Metrics
   - Tasks completed: X/X
   - Issues raised: X
   - Issues resolved: X

   ## Risks Identified
   - [List any risks]

   ## Recommendations
   - [List recommendations]

   ## Sign-off
   - Lead Developer: _________ Date: _____
   - Project Manager: _________ Date: _____
   ```

2. **Review with team**
   - Present report
   - Gather feedback
   - Update as needed

3. **Obtain sign-offs**
   - Lead Developer
   - Project Manager
   - Client (if required)

**Acceptance Criteria**:
- [ ] Report created
- [ ] Team reviewed
- [ ] Sign-offs obtained

**Estimated Duration**: 2 hours

**Dependencies**: Task 10.1

---

### 11.4 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Verification checklist | Document | [ ] |
| Completion report | Document | [ ] |
| Sign-off forms | Document | [ ] |

### 11.5 Milestone Sign-off Checklist

- [ ] All environments verified
- [ ] Completion report created
- [ ] Sign-offs obtained
- [ ] Ready for Phase 1

---

## 12. Phase Dependencies Matrix

| Milestone | Depends On | Required For |
|-----------|------------|--------------|
| M0.1 | - | M0.2, M0.3 |
| M0.2 | M0.1 | M0.3, M0.4, M0.5 |
| M0.3 | M0.2 | M0.5, M0.8, M0.9 |
| M0.4 | M0.2 | M0.5 |
| M0.5 | M0.4 | M0.6, M0.7 |
| M0.6 | M0.5 | M0.8 |
| M0.7 | M0.5 | M0.10 |
| M0.8 | M0.3, M0.6 | M0.10 |
| M0.9 | M0.3 | M0.10 |
| M0.10 | M0.1-M0.9 | Phase 1 |

---

## 13. Risk Assessment & Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Hardware delays | Low | High | Order early, have backup plan |
| Internet issues | Medium | Medium | Offline installation packages |
| Tool incompatibility | Low | Medium | Test on one machine first |
| Team availability | Low | High | Clear scheduling, backup resources |
| Software licensing | Low | Medium | Use open-source alternatives |

---

## 14. Quality Gates & Checkpoints

| Checkpoint | Criteria | Owner |
|------------|----------|-------|
| Day 2 | Kickoff complete, access granted | PM |
| Day 4 | Workstations configured | Dev Team |
| Day 6 | Git and Docker working | Lead Dev |
| Day 8 | IDE and CI configured | Dev 3 |
| Day 10 | All verified, sign-off | Lead Dev |

---

## 15. Testing Requirements

| Test Type | Scope | Owner |
|-----------|-------|-------|
| Environment test | Odoo starts on each machine | All Devs |
| Git test | Clone, commit, push works | All Devs |
| Docker test | All containers start | Dev 2 |
| CI test | Pipeline runs successfully | Lead Dev |
| Database test | Connection and CRUD | Dev 2 |

---

## 16. Documentation Requirements

| Document | Status | Owner |
|----------|--------|-------|
| Setup guide | Required | Lead Dev |
| Git workflow guide | Required | Lead Dev |
| Docker guide | Required | Dev 2 |
| IDE configuration | Required | Dev 3 |
| Troubleshooting FAQ | Optional | All |

---

## 17. Phase Completion Criteria

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Workstations ready | Count | 3/3 |
| Git repository accessible | Team access | 100% |
| Docker environment runs | docker-compose up | Success |
| Odoo starts | Web access | Success |
| CI pipeline | Test run | Pass |
| Documentation | Pages created | > 80% |
| Sign-off | Approvals | Complete |

---

## Appendices

### Appendix A: Hardware Specifications

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | Intel i5 | Intel i7 |
| RAM | 16 GB | 32 GB |
| Storage | 256 GB SSD | 512 GB NVMe |
| Display | 1920x1080 | 2560x1440 |

### Appendix B: Software Versions

| Software | Version |
|----------|---------|
| Ubuntu | 24.04 LTS |
| Python | 3.11.x |
| PostgreSQL | 15.x |
| Docker | 24.x |
| Node.js | 20.x LTS |
| Git | 2.x |

### Appendix C: Useful Commands

```bash
# Start Odoo development server
cd ~/development/smart_distribution
source venv/bin/activate
python odoo/odoo-bin -c config/odoo.conf

# Docker commands
docker compose up -d      # Start all services
docker compose down       # Stop all services
docker compose logs -f    # View logs

# Git commands
git status
git add .
git commit -m "message"
git push origin branch

# Database commands
psql -U odoo -h localhost -d sd_dev
```

---

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| --------------- | ----------- | ---------------------- | -------- |
| RFP 7.1.2 | Technology Stack (Python 3.11, PostgreSQL 15, Ubuntu 24.04) | Full environment setup | Full |
| RFP 8.1 | Odoo 19 CE — Zero License Cost | Odoo CE source installation | Full |
| RFP 7.2 | Hosting & Infrastructure Requirements | Development workstation setup, Docker containerization | Foundation |
| RFP 7.4 | Security Requirements | SSH key setup, firewall configuration, Git security | Foundation |
| BRD 6.2 | Availability and Reliability (99.5% uptime) | Docker HA foundation, CI/CD pipeline setup | Foundation |
| BRD 6.3 | Security Requirements | Development environment security hardening | Foundation |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ------------ | ---------------- | ------------------------ |
| FND-001 | System Architecture Document | Defines 3-tier module architecture this setup enables |
| FND-003 | Development Environment Setup | Detailed workstation configuration procedures |
| FND-004 | Infrastructure Architecture | Server specifications and network design |
| CICD-001 | Pipeline Configuration Guide | GitHub Actions pipeline this phase initializes |
| CICD-002 | Docker & Kubernetes Deployment Guide | Container infrastructure this phase sets up |

---

**END OF PHASE 0 DOCUMENT**
