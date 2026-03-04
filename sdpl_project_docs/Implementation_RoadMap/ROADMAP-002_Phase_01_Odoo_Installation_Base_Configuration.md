# Phase 1: Odoo 19 CE Installation & Base Configuration
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-002 |
| **Version** | 1.0 |
| **Phase Number** | Phase 1 |
| **Phase Duration** | Week 2 - Week 3 (1.5 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. This phase now includes cloning 23 OCA community repositories (46 modules) and installing 8 free marketplace modules alongside Odoo 19 CE core. The `addons_path` configuration must include OCA and marketplace module directories. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0, Appendix D (OCA Repository Reference) and Appendix E (Module Installation Order).

---

## Table of Contents

1. [Phase Overview](#1-phase-overview)
2. [Milestone 1: Odoo 19 Source Code Installation](#2-milestone-1-odoo-19-source-code-installation)
3. [Milestone 2: Odoo Core Dependencies Setup](#3-milestone-2-odoo-core-dependencies-setup)
4. [Milestone 3: Database Initialization](#4-milestone-3-database-initialization)
5. [Milestone 4: Odoo Server Configuration](#5-milestone-4-odoo-server-configuration)
6. [Milestone 5: Base Module Installation](#6-milestone-5-base-module-installation)
7. [Milestone 6: Company Configuration](#7-milestone-6-company-configuration)
8. [Milestone 7: Localization Setup](#8-milestone-7-localization-setup)
9. [Milestone 8: System Settings Configuration](#9-milestone-8-system-settings-configuration)
10. [Milestone 9: Integration Testing](#10-milestone-9-integration-testing)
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
| 1 | Install Odoo 19 Community Edition from source | Critical |
| 2 | Configure all Odoo dependencies properly | Critical |
| 3 | Initialize production-ready database | Critical |
| 4 | Configure Odoo server settings | Critical |
| 5 | Install required base modules | High |
| 6 | Configure company information | High |
| 7 | Set up Bangladesh localization | High |
| 8 | Configure system-wide settings | Medium |
| 9 | Verify complete installation | Critical |
| 10 | Document installation for replication | Medium |

### 1.2 Scope Definition

#### In Scope
- Odoo 19 CE source code installation
- Python dependencies installation
- PostgreSQL database initialization
- Base module installation (account, stock, sale, purchase, mrp, hr)
- Company configuration for Smart Distribution
- Bangladesh localization (currency, date format)
- Email server configuration
- PDF generation setup
- System parameters configuration

#### Out of Scope
- Custom module development (Phase 2+)
- User creation and security (Phase 4)
- Master data entry (Phase 5)
- Production deployment (Phase 17)

### 1.3 Prerequisites & Dependencies

| Prerequisite | Status | Owner |
|--------------|--------|-------|
| Phase 0 completed | Required | Lead Dev |
| Development environment ready | Required | All Devs |
| PostgreSQL installed and running | Required | Dev 2 |
| Internet connectivity | Required | Client |
| Odoo documentation accessible | Required | All Devs |

### 1.4 Key Deliverables

| # | Deliverable | Format | Owner |
|---|-------------|--------|-------|
| 1 | Odoo 19 CE installed and running | Application | Lead Dev |
| 2 | Database initialized with base modules | Database | Dev 2 |
| 3 | Company configured | Configuration | Lead Dev |
| 4 | Server configuration file | odoo.conf | Lead Dev |
| 5 | Installation documentation | Markdown | Dev 3 |
| 6 | Test report | Document | Lead Dev |

### 1.5 Success Criteria

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Odoo starts without errors | Server logs | Zero errors |
| All base modules installed | Module list | 100% installed |
| Web interface accessible | Browser | http://localhost:8069 |
| Company info correct | Settings | Verified |
| PDF generation works | Test report | Success |
| Email sending works | Test email | Delivered |

### 1.6 Resource Allocation

| Resource | Allocation | Primary Tasks |
|----------|------------|---------------|
| Lead Developer | 100% | Installation, configuration |
| Developer 2 | 80% | Database, testing |
| Developer 3 | 60% | Documentation, UI verification |

---

## 2. Milestone 1: Odoo 19 Source Code Installation

### 2.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.1 |
| **Milestone Name** | Odoo 19 Source Code Installation |
| **Duration** | 0.5 days |
| **Start Date** | Week 2, Day 5 |
| **End Date** | Week 2, Day 5 |
| **Assigned To** | Lead Developer |
| **Dependencies** | Phase 0 complete |

### 2.2 Task 1.1: Clone Odoo 19 Repository

**Description**: Clone the official Odoo 19 CE repository from GitHub.

**Detailed Steps**:

1. **Create installation directory**
   ```bash
   # Create Odoo directory
   sudo mkdir -p /opt/odoo
   sudo chown -R $USER:$USER /opt/odoo
   cd /opt/odoo
   ```

2. **Clone Odoo 19 repository**
   ```bash
   # Clone with depth 1 for faster download
   git clone --depth 1 --branch 19.0 https://github.com/odoo/odoo.git odoo-server

   # Verify clone
   cd odoo-server
   git branch
   git log --oneline -5
   ```

3. **Verify directory structure**
   ```bash
   ls -la /opt/odoo/odoo-server/
   # Should see: addons, odoo, setup, requirements.txt, etc.
   ```

4. **Set permissions**
   ```bash
   chmod +x /opt/odoo/odoo-server/odoo-bin
   ```

**Acceptance Criteria**:
- [ ] Odoo 19 repository cloned successfully
- [ ] Directory structure verified
- [ ] Permissions set correctly
- [ ] odoo-bin executable

**Estimated Duration**: 30 minutes

**Dependencies**: Git installed

---

### 2.3 Task 1.2: Create Odoo User (Production Preparation)

**Description**: Create dedicated system user for Odoo (for production-like setup).

**Detailed Steps**:

1. **Create odoo system user**
   ```bash
   # Create user without login shell (for service)
   sudo useradd -m -d /opt/odoo -U -r -s /bin/bash odoo
   ```

2. **Set ownership**
   ```bash
   # Set ownership of Odoo directory
   sudo chown -R odoo:odoo /opt/odoo
   ```

3. **Create additional directories**
   ```bash
   # Create directories for data and logs
   sudo mkdir -p /var/log/odoo
   sudo mkdir -p /var/lib/odoo
   sudo chown -R odoo:odoo /var/log/odoo
   sudo chown -R odoo:odoo /var/lib/odoo
   ```

4. **Add developer to odoo group** (for development)
   ```bash
   sudo usermod -aG odoo $USER
   ```

**Acceptance Criteria**:
- [ ] Odoo user created
- [ ] Directories created with correct ownership
- [ ] Developer added to odoo group

**Estimated Duration**: 15 minutes

**Dependencies**: Task 1.1

---

### 2.4 Task 1.3: Verify Source Code Integrity

**Description**: Verify the integrity of Odoo source code.

**Detailed Steps**:

1. **Check Python files**
   ```bash
   # Count Python files
   find /opt/odoo/odoo-server -name "*.py" | wc -l

   # Verify no syntax errors in main files
   python3.11 -m py_compile /opt/odoo/odoo-server/odoo-bin
   ```

2. **Verify addons directory**
   ```bash
   # List standard addons
   ls /opt/odoo/odoo-server/addons/ | wc -l
   # Should be 100+ addons
   ```

3. **Check requirements file**
   ```bash
   cat /opt/odoo/odoo-server/requirements.txt
   ```

4. **Verify version**
   ```bash
   grep -r "version_info" /opt/odoo/odoo-server/odoo/release.py
   # Should show: version_info = (19, 0, ...)
   ```

**Acceptance Criteria**:
- [ ] Python files compile without errors
- [ ] Standard addons present
- [ ] Version confirmed as 19.0

**Estimated Duration**: 15 minutes

**Dependencies**: Task 1.1

---

### 2.5 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Odoo 19 source code | Directory | [ ] |
| Odoo system user | User | [ ] |
| Directory structure | Folders | [ ] |

### 2.6 Milestone Sign-off Checklist

- [ ] Odoo 19 cloned from official repository
- [ ] System user created
- [ ] Directories created with proper permissions
- [ ] Source code integrity verified

---

## 3. Milestone 2: Odoo Core Dependencies Setup

### 3.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.2 |
| **Milestone Name** | Odoo Core Dependencies Setup |
| **Duration** | 0.5 days |
| **Start Date** | Week 2, Day 5 |
| **End Date** | Week 3, Day 1 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M1.1 |

### 3.2 Task 2.1: Create Python Virtual Environment

**Description**: Create isolated Python environment for Odoo.

**Detailed Steps**:

1. **Create virtual environment**
   ```bash
   cd /opt/odoo
   python3.11 -m venv odoo-venv
   ```

2. **Activate virtual environment**
   ```bash
   source /opt/odoo/odoo-venv/bin/activate
   ```

3. **Upgrade pip**
   ```bash
   pip install --upgrade pip wheel setuptools
   ```

4. **Verify Python version**
   ```bash
   python --version
   # Should show: Python 3.11.x
   ```

5. **Create activation script**
   ```bash
   cat > /opt/odoo/activate.sh << 'EOF'
   #!/bin/bash
   source /opt/odoo/odoo-venv/bin/activate
   export ODOO_RC=/opt/odoo/config/odoo.conf
   echo "Odoo environment activated"
   EOF
   chmod +x /opt/odoo/activate.sh
   ```

**Acceptance Criteria**:
- [ ] Virtual environment created
- [ ] Python 3.11 active in venv
- [ ] pip upgraded
- [ ] Activation script created

**Estimated Duration**: 15 minutes

**Dependencies**: Python 3.11 installed

---

### 3.3 Task 2.2: Install System Dependencies

**Description**: Install system-level dependencies required by Odoo.

**Detailed Steps**:

1. **Install build dependencies**
   ```bash
   sudo apt install -y \
       build-essential \
       python3.11-dev \
       libxml2-dev \
       libxslt1-dev \
       libldap2-dev \
       libsasl2-dev \
       libtiff5-dev \
       libjpeg8-dev \
       libopenjp2-7-dev \
       zlib1g-dev \
       libfreetype6-dev \
       liblcms2-dev \
       libwebp-dev \
       libharfbuzz-dev \
       libfribidi-dev \
       libxcb1-dev \
       libpq-dev
   ```

2. **Install additional tools**
   ```bash
   sudo apt install -y \
       node-less \
       npm \
       xfonts-75dpi \
       xfonts-base
   ```

3. **Install wkhtmltopdf**
   ```bash
   # Download correct version for PDF generation
   wget https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltox_0.12.6.1-3.jammy_amd64.deb

   sudo apt install -y ./wkhtmltox_0.12.6.1-3.jammy_amd64.deb

   # Verify installation
   wkhtmltopdf --version
   wkhtmltoimage --version
   ```

4. **Install rtlcss for RTL support**
   ```bash
   sudo npm install -g rtlcss
   ```

**Acceptance Criteria**:
- [ ] All build dependencies installed
- [ ] wkhtmltopdf installed (correct version)
- [ ] rtlcss installed
- [ ] No installation errors

**Estimated Duration**: 30 minutes

**Dependencies**: Task 2.1

---

### 3.4 Task 2.3: Install Python Dependencies

**Description**: Install Python packages required by Odoo.

**Detailed Steps**:

1. **Activate virtual environment**
   ```bash
   source /opt/odoo/odoo-venv/bin/activate
   ```

2. **Install Odoo requirements**
   ```bash
   pip install -r /opt/odoo/odoo-server/requirements.txt
   ```

3. **Install additional packages**
   ```bash
   # Additional useful packages
   pip install \
       watchdog \
       pylint-odoo \
       coverage \
       pytest \
       phonenumbers \
       python-stdnum
   ```

4. **Verify installations**
   ```bash
   # Check critical packages
   pip show lxml psycopg2-binary pillow reportlab
   ```

5. **Create requirements lock file**
   ```bash
   pip freeze > /opt/odoo/requirements-lock.txt
   ```

**Acceptance Criteria**:
- [ ] All Odoo requirements installed
- [ ] Additional packages installed
- [ ] No dependency conflicts
- [ ] Lock file created

**Estimated Duration**: 20 minutes

**Dependencies**: Task 2.2

---

### 3.5 Task 2.4: Verify Dependencies

**Description**: Verify all dependencies are correctly installed.

**Detailed Steps**:

1. **Test Python imports**
   ```bash
   source /opt/odoo/odoo-venv/bin/activate

   python3 << 'EOF'
   import lxml
   import psycopg2
   import PIL
   import reportlab
   import babel
   import dateutil
   import decorator
   import docutils
   import jinja2
   import passlib
   import polib
   import psutil
   import werkzeug
   print("All critical imports successful!")
   EOF
   ```

2. **Test Odoo imports**
   ```bash
   cd /opt/odoo/odoo-server
   python3 -c "import odoo; print(f'Odoo version: {odoo.release.version}')"
   ```

3. **Test wkhtmltopdf**
   ```bash
   # Create test HTML
   echo "<h1>Test PDF</h1>" > /tmp/test.html
   wkhtmltopdf /tmp/test.html /tmp/test.pdf
   ls -la /tmp/test.pdf
   rm /tmp/test.html /tmp/test.pdf
   ```

4. **Document any issues**
   - Log any import errors
   - Note version incompatibilities
   - Create GitHub issues if needed

**Acceptance Criteria**:
- [ ] All Python imports work
- [ ] Odoo module imports work
- [ ] wkhtmltopdf generates PDF
- [ ] Issues documented

**Estimated Duration**: 20 minutes

**Dependencies**: Task 2.3

---

### 3.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Python virtual environment | Directory | [ ] |
| System dependencies | Packages | [ ] |
| Python packages | pip packages | [ ] |
| Requirements lock file | Text file | [ ] |

### 3.7 Milestone Sign-off Checklist

- [ ] Virtual environment created and working
- [ ] All system dependencies installed
- [ ] All Python packages installed
- [ ] Dependencies verified with import tests
- [ ] wkhtmltopdf working

---

## 4. Milestone 3: Database Initialization

### 4.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.3 |
| **Milestone Name** | Database Initialization |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 1 |
| **End Date** | Week 3, Day 1 |
| **Assigned To** | Developer 2 |
| **Dependencies** | M1.2, PostgreSQL installed |

### 4.2 Task 3.1: Configure PostgreSQL for Odoo

**Description**: Configure PostgreSQL settings optimized for Odoo.

**Detailed Steps**:

1. **Edit PostgreSQL configuration**
   ```bash
   sudo nano /etc/postgresql/15/main/postgresql.conf

   # Set/modify these parameters:
   # Performance
   shared_buffers = 512MB              # 25% of RAM
   effective_cache_size = 1536MB       # 75% of RAM
   maintenance_work_mem = 128MB
   work_mem = 32MB
   wal_buffers = 16MB

   # Connections
   max_connections = 100

   # Logging
   log_line_prefix = '%t [%p]: [%l-1] db=%d,user=%u,app=%a,client=%h '
   log_checkpoints = on
   log_connections = on
   log_disconnections = on
   log_lock_waits = on
   log_temp_files = 0
   ```

2. **Restart PostgreSQL**
   ```bash
   sudo systemctl restart postgresql
   sudo systemctl status postgresql
   ```

3. **Verify configuration**
   ```bash
   sudo -u postgres psql -c "SHOW shared_buffers;"
   sudo -u postgres psql -c "SHOW effective_cache_size;"
   ```

**Acceptance Criteria**:
- [ ] PostgreSQL configuration updated
- [ ] Service restarted successfully
- [ ] Configuration verified

**Estimated Duration**: 20 minutes

**Dependencies**: PostgreSQL 15 installed

---

### 4.3 Task 3.2: Create Odoo Database User

**Description**: Create PostgreSQL user for Odoo with appropriate permissions.

**Detailed Steps**:

1. **Create odoo database user**
   ```bash
   sudo -u postgres psql << 'EOF'
   -- Create odoo user
   CREATE USER odoo WITH CREATEDB ENCRYPTED PASSWORD 'strong_password_here';

   -- Grant privileges
   ALTER USER odoo WITH SUPERUSER;  -- For development only

   -- Verify
   \du odoo
   EOF
   ```

2. **Configure authentication**
   ```bash
   sudo nano /etc/postgresql/15/main/pg_hba.conf

   # Add before other rules:
   # TYPE  DATABASE        USER            ADDRESS                 METHOD
   local   all             odoo                                    md5
   host    all             odoo            127.0.0.1/32            md5
   host    all             odoo            ::1/128                 md5
   ```

3. **Reload PostgreSQL**
   ```bash
   sudo systemctl reload postgresql
   ```

4. **Test connection**
   ```bash
   psql -U odoo -h localhost -d postgres -c "SELECT version();"
   ```

**Acceptance Criteria**:
- [ ] Odoo user created
- [ ] User has CREATEDB privilege
- [ ] Authentication configured
- [ ] Connection test successful

**Estimated Duration**: 15 minutes

**Dependencies**: Task 3.1

---

### 4.4 Task 3.3: Create Smart Distribution Database

**Description**: Create the main database for Smart Distribution ERP.

**Detailed Steps**:

1. **Create database**
   ```bash
   # Using Odoo command
   source /opt/odoo/odoo-venv/bin/activate
   cd /opt/odoo/odoo-server

   # Create database with demo data disabled
   python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution --init base --stop-after-init --without-demo=all

   # Or using psql directly for empty database
   createdb -U odoo -h localhost smart_distribution
   ```

2. **Install required extensions**
   ```bash
   psql -U odoo -h localhost -d smart_distribution << 'EOF'
   CREATE EXTENSION IF NOT EXISTS unaccent;
   CREATE EXTENSION IF NOT EXISTS pg_trgm;
   EOF
   ```

3. **Verify database creation**
   ```bash
   psql -U odoo -h localhost -c "\l" | grep smart_distribution
   psql -U odoo -h localhost -d smart_distribution -c "\dx"
   ```

4. **Create backup**
   ```bash
   pg_dump -U odoo -h localhost smart_distribution > /opt/odoo/backups/sd_initial_$(date +%Y%m%d).sql
   ```

**Acceptance Criteria**:
- [ ] Database created
- [ ] Extensions installed
- [ ] Initial backup taken

**Estimated Duration**: 20 minutes

**Dependencies**: Task 3.2

---

### 4.5 Task 3.4: Create Test Database

**Description**: Create separate test database for automated testing.

**Detailed Steps**:

1. **Create test database**
   ```bash
   createdb -U odoo -h localhost smart_distribution_test
   ```

2. **Install extensions**
   ```bash
   psql -U odoo -h localhost -d smart_distribution_test << 'EOF'
   CREATE EXTENSION IF NOT EXISTS unaccent;
   CREATE EXTENSION IF NOT EXISTS pg_trgm;
   EOF
   ```

3. **Verify test database**
   ```bash
   psql -U odoo -h localhost -c "\l" | grep smart_distribution_test
   ```

**Acceptance Criteria**:
- [ ] Test database created
- [ ] Extensions installed
- [ ] Database accessible

**Estimated Duration**: 10 minutes

**Dependencies**: Task 3.2

---

### 4.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| PostgreSQL optimized configuration | Config | [ ] |
| Odoo database user | User | [ ] |
| smart_distribution database | Database | [ ] |
| smart_distribution_test database | Database | [ ] |

### 4.7 Milestone Sign-off Checklist

- [ ] PostgreSQL configured for Odoo
- [ ] Odoo user created with correct permissions
- [ ] Main database created
- [ ] Test database created
- [ ] Initial backup taken

---

## 5. Milestone 4: Odoo Server Configuration

### 5.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.4 |
| **Milestone Name** | Odoo Server Configuration |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 1 |
| **End Date** | Week 3, Day 2 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M1.2, M1.3 |

### 5.2 Task 4.1: Create Odoo Configuration File

**Description**: Create production-ready Odoo configuration file.

**Detailed Steps**:

1. **Create config directory**
   ```bash
   sudo mkdir -p /opt/odoo/config
   sudo chown odoo:odoo /opt/odoo/config
   ```

2. **Create odoo.conf**
   ```bash
   sudo tee /opt/odoo/config/odoo.conf << 'EOF'
   [options]
   ; ===========================================
   ; Smart Distribution ERP Configuration
   ; Odoo 19 Community Edition
   ; ===========================================

   ; ===== Database Settings =====
   db_host = localhost
   db_port = 5432
   db_user = odoo
   db_password = strong_password_here
   db_name = smart_distribution
   db_maxconn = 64
   db_template = template0

   ; ===== Server Settings =====
   http_port = 8069
   longpolling_port = 8072
   http_interface = 0.0.0.0
   proxy_mode = False

   ; ===== Worker Settings (Production) =====
   ; For development, keep workers = 0
   workers = 0
   max_cron_threads = 1

   ; ===== Path Settings =====
   addons_path = /opt/odoo/odoo-server/addons,/opt/odoo/custom-addons
   data_dir = /var/lib/odoo

   ; ===== Logging Settings =====
   logfile = /var/log/odoo/odoo-server.log
   log_level = info
   log_handler = :INFO
   log_db = False
   log_db_level = warning

   ; ===== Performance Settings =====
   limit_memory_hard = 2684354560
   limit_memory_soft = 2147483648
   limit_request = 8192
   limit_time_cpu = 600
   limit_time_real = 1200
   limit_time_real_cron = 0

   ; ===== Security Settings =====
   admin_passwd = $pbkdf2-sha512$25000$...
   list_db = True
   dbfilter = ^smart_distribution$

   ; ===== Email Settings =====
   smtp_server = smtp.gmail.com
   smtp_port = 587
   smtp_ssl = False
   smtp_user = False
   smtp_password = False

   ; ===== Session Settings =====
   server_wide_modules = base,web

   ; ===== Development Settings =====
   ; Uncomment for development
   ; dev_mode = reload,qweb,werkzeug,xml
   EOF
   ```

3. **Set permissions**
   ```bash
   sudo chmod 640 /opt/odoo/config/odoo.conf
   sudo chown odoo:odoo /opt/odoo/config/odoo.conf
   ```

4. **Create custom addons directory**
   ```bash
   sudo mkdir -p /opt/odoo/custom-addons
   sudo chown odoo:odoo /opt/odoo/custom-addons

   # Link to development repository
   ln -s ~/development/smart_distribution/smart-distribution-erp/custom_addons/* /opt/odoo/custom-addons/
   ```

**Acceptance Criteria**:
- [ ] Configuration file created
- [ ] All paths configured correctly
- [ ] Permissions set correctly
- [ ] Custom addons directory created

**Estimated Duration**: 30 minutes

**Dependencies**: M1.2, M1.3

---

### 5.3 Task 4.2: Create Systemd Service

**Description**: Create systemd service for Odoo.

**Detailed Steps**:

1. **Create service file**
   ```bash
   sudo tee /etc/systemd/system/odoo.service << 'EOF'
   [Unit]
   Description=Odoo 19 Smart Distribution ERP
   Documentation=https://www.odoo.com/documentation/19.0
   After=network.target postgresql.service
   Requires=postgresql.service

   [Service]
   Type=simple
   User=odoo
   Group=odoo
   ExecStart=/opt/odoo/odoo-venv/bin/python /opt/odoo/odoo-server/odoo-bin -c /opt/odoo/config/odoo.conf
   ExecStop=/bin/kill -SIGTERM $MAINPID
   Restart=on-failure
   RestartSec=5

   # Security settings
   PrivateTmp=true
   NoNewPrivileges=true

   # Resource limits
   LimitNOFILE=65536

   [Install]
   WantedBy=multi-user.target
   EOF
   ```

2. **Reload systemd**
   ```bash
   sudo systemctl daemon-reload
   ```

3. **Enable service**
   ```bash
   sudo systemctl enable odoo
   ```

4. **Start service**
   ```bash
   sudo systemctl start odoo
   ```

5. **Check status**
   ```bash
   sudo systemctl status odoo
   sudo journalctl -u odoo -f
   ```

**Acceptance Criteria**:
- [ ] Service file created
- [ ] Service enabled on boot
- [ ] Service starts successfully
- [ ] Logs accessible

**Estimated Duration**: 20 minutes

**Dependencies**: Task 4.1

---

### 5.4 Task 4.3: Create Development Configuration

**Description**: Create separate configuration for development.

**Detailed Steps**:

1. **Create development config**
   ```bash
   tee /opt/odoo/config/odoo-dev.conf << 'EOF'
   [options]
   ; Development Configuration
   db_host = localhost
   db_port = 5432
   db_user = odoo
   db_password = strong_password_here
   db_name = False
   db_maxconn = 32

   http_port = 8069
   longpolling_port = 8072

   workers = 0
   max_cron_threads = 1

   addons_path = /opt/odoo/odoo-server/addons,/opt/odoo/custom-addons

   data_dir = /var/lib/odoo

   logfile = False
   log_level = debug
   log_handler = :DEBUG

   admin_passwd = admin
   list_db = True

   ; Development mode - hot reload
   dev_mode = reload,qweb,werkzeug,xml
   EOF
   ```

2. **Create development start script**
   ```bash
   cat > /opt/odoo/start-dev.sh << 'EOF'
   #!/bin/bash
   source /opt/odoo/odoo-venv/bin/activate
   cd /opt/odoo/odoo-server
   python odoo-bin -c /opt/odoo/config/odoo-dev.conf "$@"
   EOF
   chmod +x /opt/odoo/start-dev.sh
   ```

3. **Test development mode**
   ```bash
   /opt/odoo/start-dev.sh
   # Access http://localhost:8069
   # Ctrl+C to stop
   ```

**Acceptance Criteria**:
- [ ] Development configuration created
- [ ] Start script working
- [ ] Dev mode with hot reload

**Estimated Duration**: 15 minutes

**Dependencies**: Task 4.1

---

### 5.5 Task 4.4: Configure Logging

**Description**: Set up proper logging for Odoo.

**Detailed Steps**:

1. **Create log directory**
   ```bash
   sudo mkdir -p /var/log/odoo
   sudo chown odoo:odoo /var/log/odoo
   ```

2. **Configure logrotate**
   ```bash
   sudo tee /etc/logrotate.d/odoo << 'EOF'
   /var/log/odoo/*.log {
       daily
       rotate 14
       compress
       delaycompress
       missingok
       notifempty
       create 640 odoo odoo
       postrotate
           systemctl reload odoo > /dev/null 2>&1 || true
       endscript
   }
   EOF
   ```

3. **Test logrotate**
   ```bash
   sudo logrotate -d /etc/logrotate.d/odoo
   ```

**Acceptance Criteria**:
- [ ] Log directory created
- [ ] Logrotate configured
- [ ] Logs rotating correctly

**Estimated Duration**: 15 minutes

**Dependencies**: Task 4.2

---

### 5.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Production odoo.conf | Config | [ ] |
| Development odoo-dev.conf | Config | [ ] |
| Systemd service | Service | [ ] |
| Log rotation | Config | [ ] |

### 5.7 Milestone Sign-off Checklist

- [ ] Production configuration created
- [ ] Development configuration created
- [ ] Systemd service working
- [ ] Logging configured
- [ ] Odoo accessible via browser

---

## 6. Milestone 5: Base Module Installation

### 6.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.5 |
| **Milestone Name** | Base Module Installation |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 2 |
| **End Date** | Week 3, Day 2 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M1.4 |

### 6.2 Task 5.1: Install Core Modules

**Description**: Install core Odoo modules required for the ERP.

**Detailed Steps**:

1. **Start Odoo and access database manager**
   ```bash
   sudo systemctl start odoo
   # Access http://localhost:8069/web/database/manager
   ```

2. **Install base modules via command line**
   ```bash
   source /opt/odoo/odoo-venv/bin/activate
   cd /opt/odoo/odoo-server

   # Install core modules
   python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution \
       -i base,mail,portal,web --stop-after-init
   ```

3. **Verify installation**
   ```bash
   # Check installed modules
   psql -U odoo -h localhost -d smart_distribution \
       -c "SELECT name, state FROM ir_module_module WHERE state = 'installed';"
   ```

**Acceptance Criteria**:
- [ ] Base modules installed
- [ ] No installation errors
- [ ] Modules in installed state

**Estimated Duration**: 20 minutes

**Dependencies**: M1.4

---

### 6.3 Task 5.2: Install Business Modules

**Description**: Install business modules for sales, purchase, inventory, accounting.

**Detailed Steps**:

1. **Install business modules**
   ```bash
   source /opt/odoo/odoo-venv/bin/activate
   cd /opt/odoo/odoo-server

   # Install modules in batches to handle dependencies
   python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution \
       -i sale_management,purchase,stock,account --stop-after-init

   # Install additional required modules
   python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution \
       -i mrp,hr,contacts,product --stop-after-init
   ```

2. **Install utility modules**
   ```bash
   python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution \
       -i board,calendar,mail --stop-after-init
   ```

3. **Verify all installations**
   ```bash
   psql -U odoo -h localhost -d smart_distribution -c "
   SELECT name, state
   FROM ir_module_module
   WHERE state = 'installed'
   AND name IN ('sale_management', 'purchase', 'stock', 'account', 'mrp', 'hr', 'contacts', 'product')
   ORDER BY name;"
   ```

**Acceptance Criteria**:
- [ ] Sale Management installed
- [ ] Purchase installed
- [ ] Stock/Inventory installed
- [ ] Accounting installed
- [ ] MRP installed
- [ ] HR installed

**Estimated Duration**: 30 minutes

**Dependencies**: Task 5.1

---

### 6.4 Task 5.3: Verify Module Dependencies

**Description**: Verify all module dependencies are satisfied.

**Detailed Steps**:

1. **Check for unmet dependencies**
   ```bash
   psql -U odoo -h localhost -d smart_distribution -c "
   SELECT m.name, m.state, d.name as dependency
   FROM ir_module_module m
   JOIN ir_module_module_dependency md ON m.id = md.module_id
   JOIN ir_module_module d ON md.name = d.name
   WHERE m.state = 'installed' AND d.state != 'installed';"
   ```

2. **Check for module errors**
   ```bash
   psql -U odoo -h localhost -d smart_distribution -c "
   SELECT name, state
   FROM ir_module_module
   WHERE state IN ('to install', 'to upgrade', 'to remove')
   ORDER BY name;"
   ```

3. **Verify module list**
   ```bash
   # Start Odoo and check Apps menu
   sudo systemctl restart odoo
   # Access http://localhost:8069
   # Login as admin
   # Go to Apps
   ```

**Acceptance Criteria**:
- [ ] No unmet dependencies
- [ ] No modules in error state
- [ ] All modules visible in Apps

**Estimated Duration**: 15 minutes

**Dependencies**: Task 5.2

---

### 6.5 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Core modules installed | Database | [ ] |
| Business modules installed | Database | [ ] |
| Dependency verification | Report | [ ] |

### 6.6 Milestone Sign-off Checklist

- [ ] All core modules installed
- [ ] All business modules installed
- [ ] No dependency errors
- [ ] Modules accessible via UI

---

## Milestone: OCA & Marketplace Module Installation (v2.0)

> **Reference:** Technology Stack v2.0, Appendix D (OCA Repository Reference Guide) and Appendix E (Module Installation & Dependency Matrix)

### Step 1: Create OCA Addons Directory

```bash
# Create directory structure for OCA and marketplace modules
mkdir -p /home/developer/smart-distribution-erp/oca_addons
mkdir -p /home/developer/smart-distribution-erp/marketplace_addons
```

### Step 2: Clone OCA Repositories (23 repositories, 46 modules)

```bash
cd /home/developer/smart-distribution-erp/oca_addons

# Web & UI Enhancement (11 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/web.git

# Accounting & Financial (6 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/account-financial-reporting.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/mis-builder.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/account-reconcile.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/account-payment.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/account-invoicing.git

# Credit Control (2 modules) — replaces custom sd_credit_control
git clone --branch 19.0 --depth 1 https://github.com/OCA/credit-control.git

# Sales & Purchase Workflow (5 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/sale-workflow.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/purchase-workflow.git

# Approval Framework (1 module) — replaces custom sd_approval_workflow
git clone --branch 19.0 --depth 1 https://github.com/OCA/server-ux.git

# Stock & Logistics (3 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/stock-logistics-barcode.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/stock-logistics-workflow.git

# Manufacturing Quality Control (1 module)
git clone --branch 19.0 --depth 1 https://github.com/OCA/manufacture.git

# Reporting Engine (2 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/reporting-engine.git

# Partner & Product (3 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/partner-contact.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/brand.git

# Server Tools & Utilities (5 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/server-tools.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/queue.git

# Communication (2 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/social.git

# Connector & Integration (2 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/connector.git
git clone --branch 19.0 --depth 1 https://github.com/OCA/rest-api.git

# Document Management (1 module)
git clone --branch 19.0 --depth 1 https://github.com/OCA/dms.git

# Authentication & Security (2 modules)
git clone --branch 19.0 --depth 1 https://github.com/OCA/server-auth.git
```

### Step 3: Download Marketplace Modules (8 modules, Tier 2B)

```bash
cd /home/developer/smart-distribution-erp/marketplace_addons

# Accounting Enhancement (Odoo Mates)
# Download om_account_accountant from Odoo Apps Store (free)

# Accounting Toolkit (Cybrosys)
# Download base_accounting_kit from Odoo Apps Store (free)
# Download accounting_pdf_reports from Odoo Apps Store (free)

# OpenHRMS Suite (Cybrosys)
# Download ohrms_core from Odoo Apps Store (free)
# Download hrms_dashboard from Odoo Apps Store (free)
# Download ohrms_loan from Odoo Apps Store (free)
# Download hr_payroll_community from Odoo Apps Store (free)

# Backend Theme
# Download backend_theme_v19 from Odoo Apps Store (free)
```

> **Note:** Marketplace modules are downloaded manually from the Odoo Apps Store as they are not hosted in OCA GitHub repositories. Verify each module's license (LGPL-3) before installation.

### Step 4: Install OCA Python Requirements

```bash
cd /home/developer/smart-distribution-erp

# Install OCA module dependencies
pip3 install openupgradelib      # Required by many OCA modules
pip3 install python-stdnum       # Partner validation
pip3 install xlsxwriter          # report_xlsx dependency
pip3 install phonenumbers        # Partner contact
pip3 install python-jose         # REST API authentication
```

### Step 5: Configure addons_path

Update the Odoo configuration to include OCA and marketplace module paths:

```ini
# In odoo.conf (development)
[options]
addons_path = /home/developer/smart-distribution-erp/odoo/addons,
              /home/developer/smart-distribution-erp/custom_addons,
              /home/developer/smart-distribution-erp/oca_addons/web,
              /home/developer/smart-distribution-erp/oca_addons/account-financial-reporting,
              /home/developer/smart-distribution-erp/oca_addons/mis-builder,
              /home/developer/smart-distribution-erp/oca_addons/account-reconcile,
              /home/developer/smart-distribution-erp/oca_addons/account-payment,
              /home/developer/smart-distribution-erp/oca_addons/account-invoicing,
              /home/developer/smart-distribution-erp/oca_addons/credit-control,
              /home/developer/smart-distribution-erp/oca_addons/sale-workflow,
              /home/developer/smart-distribution-erp/oca_addons/purchase-workflow,
              /home/developer/smart-distribution-erp/oca_addons/server-ux,
              /home/developer/smart-distribution-erp/oca_addons/stock-logistics-barcode,
              /home/developer/smart-distribution-erp/oca_addons/stock-logistics-workflow,
              /home/developer/smart-distribution-erp/oca_addons/manufacture,
              /home/developer/smart-distribution-erp/oca_addons/reporting-engine,
              /home/developer/smart-distribution-erp/oca_addons/partner-contact,
              /home/developer/smart-distribution-erp/oca_addons/brand,
              /home/developer/smart-distribution-erp/oca_addons/server-tools,
              /home/developer/smart-distribution-erp/oca_addons/queue,
              /home/developer/smart-distribution-erp/oca_addons/social,
              /home/developer/smart-distribution-erp/oca_addons/connector,
              /home/developer/smart-distribution-erp/oca_addons/rest-api,
              /home/developer/smart-distribution-erp/oca_addons/dms,
              /home/developer/smart-distribution-erp/oca_addons/server-auth,
              /home/developer/smart-distribution-erp/marketplace_addons
```

### Step 6: Verify OCA Module Discovery

```bash
# Restart Odoo and update module list
./odoo-bin -c config/odoo.conf -d smart_distribution_dev --update=base --stop-after-init

# Verify OCA modules are discoverable
./odoo-bin -c config/odoo.conf shell -d smart_distribution_dev <<EOF
modules = env['ir.module.module'].search([('author', 'ilike', 'OCA')])
print(f"OCA modules found: {len(modules)}")
for m in modules[:10]:
    print(f"  - {m.name}: {m.shortdesc}")
EOF
```

### Step 7: Install OCA Modules in Dependency Order

Follow the 11-phase installation order from Technology Stack v2.0 Appendix E:

```bash
# Phase 2: OCA Foundation
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i base_tier_validation,queue_job,connector,base_rest,base_name_search_improved --stop-after-init

# Phase 3: OCA Web/UI
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i web_responsive,web_advanced_search,web_dialog_size,web_m2x_options,web_listview_range_select,web_refresher,web_search_with_and,web_tree_many2one_clickable,web_environment_ribbon,web_pivot_computed_measure,web_no_bubble --stop-after-init

# Phase 4: OCA Accounting
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i account_financial_report,mis_builder,account_reconciliation_widget,account_reconcile_oca,account_payment_order,account_invoice_merge --stop-after-init

# Phase 5: OCA Credit & Approval
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i account_credit_control,partner_credit_limit,sale_tier_validation,purchase_tier_validation --stop-after-init

# Phase 6: OCA Sales & Purchase
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i sale_order_type,sale_order_line_sequence,purchase_discount --stop-after-init

# Phase 7: OCA Stock & Logistics
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i stock_barcodes,stock_barcodes_gs1,stock_picking_batch_extended,quality_control_oca --stop-after-init

# Phase 8: OCA Reporting
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i report_xlsx,report_xlsx_helper --stop-after-init

# Phase 9: OCA Utilities
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i auditlog,date_range,dms,password_security,server_action_mass_edit,partner_firstname,partner_contact_access_link,product_brand,mail_debrand,mail_tracking,auth_signup_verify_email --stop-after-init

# Phase 10: Marketplace Modules
./odoo-bin -c config/odoo.conf -d smart_distribution_dev -i om_account_accountant,base_accounting_kit,accounting_pdf_reports,ohrms_core,hrms_dashboard,ohrms_loan,hr_payroll_community,backend_theme_v19 --stop-after-init
```

### Verification Checklist

- [ ] All 23 OCA repositories cloned successfully
- [ ] All 8 marketplace modules downloaded
- [ ] OCA Python dependencies installed
- [ ] `addons_path` configured with all module directories
- [ ] Odoo discovers 46+ OCA modules in module list
- [ ] OCA modules install without errors in dependency order
- [ ] Marketplace modules install without errors
- [ ] No Enterprise-only module dependencies detected

---

## 7. Milestone 6: Company Configuration

### 7.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.6 |
| **Milestone Name** | Company Configuration |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 2 |
| **End Date** | Week 3, Day 3 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M1.5 |

### 7.2 Task 6.1: Configure Company Information

**Description**: Set up Smart Distribution company details.

**Detailed Steps**:

1. **Access company settings**
   ```
   Settings > Users & Companies > Companies
   Edit "My Company" (default)
   ```

2. **Configure company details**
   ```
   Company Name: Smart Distribution (Pvt.) Ltd
   Address:
     Street: House 123, Road 45, Block B
     City: Dhaka
     State: Dhaka Division
     ZIP: 1205
     Country: Bangladesh

   Tax ID (BIN): 001234567890
   TIN: 123456789012

   Phone: +880-2-12345678
   Mobile: +880-1700-000000
   Email: info@smartdistribution.com
   Website: www.smartdistribution.com

   Currency: BDT (Bangladesh Taka)
   ```

3. **Upload company logo**
   - Prepare logo image (PNG, recommended 128x128 or higher)
   - Upload via Settings > Companies > Edit

4. **Save configuration**

**Acceptance Criteria**:
- [ ] Company name correct
- [ ] Address complete
- [ ] Tax IDs configured
- [ ] Contact info set
- [ ] Logo uploaded

**Estimated Duration**: 20 minutes

**Dependencies**: M1.5

---

### 7.3 Task 6.2: Configure Company Banks

**Description**: Set up company bank accounts.

**Detailed Steps**:

1. **Access bank configuration**
   ```
   Contacts > Configuration > Banks
   ```

2. **Add banks**
   ```
   Bank 1:
     Name: Standard Chartered Bank
     BIC: SCBLBDDX

   Bank 2:
     Name: Dutch-Bangla Bank Limited
     BIC: DBBLBDDH

   Bank 3:
     Name: BRAC Bank Limited
     BIC: BABORDDH
   ```

3. **Configure company bank accounts**
   ```
   Settings > Users & Companies > Companies > Bank Accounts

   Account 1:
     Bank: Standard Chartered Bank
     Account Number: 01234567890123
     Account Type: Business

   Account 2:
     Bank: Dutch-Bangla Bank Limited
     Account Number: 1234567890
     Account Type: Business
   ```

**Acceptance Criteria**:
- [ ] Banks created
- [ ] Bank accounts linked to company
- [ ] Account numbers correct

**Estimated Duration**: 15 minutes

**Dependencies**: Task 6.1

---

### 7.4 Task 6.3: Configure Fiscal Year

**Description**: Set up Bangladesh fiscal year (July-June).

**Detailed Steps**:

1. **Configure fiscal year**
   ```
   Accounting > Configuration > Settings > Fiscal Periods

   Fiscal Year:
     Start Date: July 1
     End Date: June 30
   ```

2. **Create fiscal year periods** (via data import or manually)
   ```xml
   <!-- Fiscal Year Data -->
   <record id="fiscal_year_2026_2027" model="account.fiscal.year">
       <field name="name">FY 2026-2027</field>
       <field name="date_from">2026-07-01</field>
       <field name="date_to">2027-06-30</field>
   </record>
   ```

3. **Verify accounting periods**
   ```
   Accounting > Configuration > Periods
   ```

**Acceptance Criteria**:
- [ ] Fiscal year configured (July-June)
- [ ] Current fiscal year created
- [ ] Accounting periods generated

**Estimated Duration**: 15 minutes

**Dependencies**: Task 6.1

---

### 7.5 Task 6.4: Configure Report Header/Footer

**Description**: Set up company report templates.

**Detailed Steps**:

1. **Configure document layout**
   ```
   Settings > General Settings > Document Layout

   Layout: Standard
   Font: Lato
   Logo: [Company Logo]
   Colors: [Company Colors]
   Tagline: "Quality Distribution, Quality Life"
   ```

2. **Configure paper format**
   ```
   Settings > Technical > Reporting > Paper Format

   Name: Smart Distribution A4
   Paper size: A4
   Margins:
     Top: 40mm
     Bottom: 28mm
     Left: 7mm
     Right: 7mm
   Header spacing: 35mm
   Orientation: Portrait
   ```

3. **Test report generation**
   - Create a sample quotation
   - Print to PDF
   - Verify header/footer

**Acceptance Criteria**:
- [ ] Document layout configured
- [ ] Paper format set
- [ ] Reports generate correctly

**Estimated Duration**: 20 minutes

**Dependencies**: Task 6.1, wkhtmltopdf working

---

### 7.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Company configured | Configuration | [ ] |
| Banks configured | Configuration | [ ] |
| Fiscal year set | Configuration | [ ] |
| Report templates | Configuration | [ ] |

### 7.7 Milestone Sign-off Checklist

- [ ] Company information complete
- [ ] Bank accounts configured
- [ ] Fiscal year set correctly
- [ ] Reports generate with proper layout

---

## 8. Milestone 7: Localization Setup

### 8.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.7 |
| **Milestone Name** | Localization Setup |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 3 |
| **End Date** | Week 3, Day 3 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M1.6 |

### 8.2 Task 7.1: Configure Currency

**Description**: Set up BDT as main currency and configure exchange rates.

**Detailed Steps**:

1. **Verify BDT currency**
   ```
   Accounting > Configuration > Currencies

   Search for BDT (Bangladesh Taka)
   Ensure it's active
   Set as company currency
   ```

2. **Configure additional currencies**
   ```
   Activate:
   - USD (United States Dollar)
   - EUR (Euro)
   - CNY (Chinese Yuan) - for imports
   ```

3. **Configure exchange rate settings**
   ```
   Accounting > Configuration > Settings

   Multi-Currencies: Enable
   Exchange Rate Provider: Manual (Bangladesh Bank rates)
   Exchange Rate Interval: Daily
   ```

4. **Set initial exchange rates**
   ```
   Accounting > Configuration > Currencies > Rates

   Create rates for current date:
   - USD: 110.00 BDT
   - EUR: 120.00 BDT
   - CNY: 15.50 BDT
   ```

**Acceptance Criteria**:
- [ ] BDT as main currency
- [ ] Additional currencies activated
- [ ] Exchange rates configured

**Estimated Duration**: 20 minutes

**Dependencies**: M1.6

---

### 8.3 Task 7.2: Configure Date and Number Formats

**Description**: Set up Bangladesh date and number formatting.

**Detailed Steps**:

1. **Configure language settings**
   ```
   Settings > General Settings > Languages

   English (US) - Active

   Date Format: DD/MM/YYYY
   Time Format: 12-hour (AM/PM)
   First Day of Week: Sunday
   ```

2. **Configure number format**
   ```
   Settings > General Settings

   Decimal Separator: . (period)
   Thousands Separator: , (comma)
   ```

3. **Set timezone**
   ```
   Settings > General Settings > Localization

   Timezone: Asia/Dhaka (UTC+6)
   ```

**Acceptance Criteria**:
- [ ] Date format DD/MM/YYYY
- [ ] Timezone Asia/Dhaka
- [ ] Number format correct

**Estimated Duration**: 10 minutes

**Dependencies**: M1.6

---

### 8.4 Task 7.3: Configure Address Format

**Description**: Set up Bangladesh address format.

**Detailed Steps**:

1. **Configure country settings**
   ```
   Contacts > Configuration > Localization > Countries

   Find: Bangladesh
   Edit:
     Address Format:
       %(street)s
       %(street2)s
       %(city)s, %(state_name)s %(zip)s
       %(country_name)s
   ```

2. **Add Bangladesh states/divisions**
   ```
   Contacts > Configuration > Localization > Fed. States

   Create/Verify:
   - Dhaka Division (DAK)
   - Chittagong Division (CTG)
   - Rajshahi Division (RAJ)
   - Khulna Division (KHU)
   - Sylhet Division (SYL)
   - Rangpur Division (RAN)
   - Barisal Division (BAR)
   - Mymensingh Division (MYM)
   ```

**Acceptance Criteria**:
- [ ] Address format configured
- [ ] All divisions/states added

**Estimated Duration**: 15 minutes

**Dependencies**: M1.6

---

### 8.5 Task 7.4: Configure Phone Formats

**Description**: Set up Bangladesh phone number validation.

**Detailed Steps**:

1. **Configure phone format**
   ```
   The phonenumbers library handles validation
   Bangladesh format: +880-XX-XXXXXXXX
   Mobile: +880-1X-XXXXXXXX
   ```

2. **Test phone validation**
   - Create a test contact
   - Enter Bangladesh phone number
   - Verify formatting

**Acceptance Criteria**:
- [ ] Phone numbers format correctly
- [ ] Validation works

**Estimated Duration**: 10 minutes

**Dependencies**: phonenumbers package installed

---

### 8.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Currency configuration | Configuration | [ ] |
| Date/Number formats | Configuration | [ ] |
| Address formats | Configuration | [ ] |
| Phone formats | Configuration | [ ] |

### 8.7 Milestone Sign-off Checklist

- [ ] BDT as primary currency
- [ ] Exchange rates configured
- [ ] Date format DD/MM/YYYY
- [ ] Timezone Asia/Dhaka
- [ ] Bangladesh address format
- [ ] States/Divisions configured

---

## 9. Milestone 8: System Settings Configuration

### 9.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.8 |
| **Milestone Name** | System Settings Configuration |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 3 |
| **End Date** | Week 3, Day 4 |
| **Assigned To** | Lead Developer |
| **Dependencies** | M1.7 |

### 9.2 Task 8.1: Configure General Settings

**Description**: Configure system-wide general settings.

**Detailed Steps**:

1. **Access general settings**
   ```
   Settings > General Settings
   ```

2. **Configure users settings**
   ```
   Users:
     - User Default Rights: Internal User
     - Customer Account: On invitation
   ```

3. **Configure permissions**
   ```
   Developer Mode: Enable (for configuration)
   Multi-Company: Disabled (single company)
   ```

4. **Configure integrations**
   ```
   Google OAuth: [Configure if needed]
   Unsplash: Disabled
   Google Spreadsheet: Disabled
   ```

**Acceptance Criteria**:
- [ ] General settings configured
- [ ] User defaults set
- [ ] Integrations configured

**Estimated Duration**: 15 minutes

**Dependencies**: M1.7

---

### 9.3 Task 8.2: Configure Email Settings

**Description**: Set up outgoing email server.

**Detailed Steps**:

1. **Configure outgoing mail server**
   ```
   Settings > Technical > Email > Outgoing Mail Servers

   Create:
     Description: Smart Distribution SMTP
     SMTP Server: smtp.gmail.com (or company SMTP)
     SMTP Port: 587
     Connection Security: TLS
     Username: noreply@smartdistribution.com
     Password: [App Password]
   ```

2. **Configure company email**
   ```
   Settings > Users & Companies > Companies

   Edit Smart Distribution:
     Email: info@smartdistribution.com
   ```

3. **Test email**
   ```
   Settings > Technical > Email > Outgoing Mail Servers
   Click "Test Connection"
   ```

4. **Configure email aliases** (if using catchall)
   ```
   Settings > General Settings > Alias Domain

   Alias Domain: smartdistribution.com
   ```

**Acceptance Criteria**:
- [ ] SMTP server configured
- [ ] Connection test successful
- [ ] Company email set

**Estimated Duration**: 20 minutes

**Dependencies**: SMTP credentials

---

### 9.4 Task 8.3: Configure System Parameters

**Description**: Set up critical system parameters.

**Detailed Steps**:

1. **Access system parameters**
   ```
   Settings > Technical > Parameters > System Parameters
   ```

2. **Configure/Create parameters**
   ```
   # Company Parameters
   sd.company.bin: 001234567890
   sd.company.tin: 123456789012
   sd.company.trade_license: TL-2024-12345

   # VAT Parameters (to be used by custom modules)
   sd_vat.standard_rate: 0.15
   sd_vat.zero_rate: 0.00

   # AIT Parameters
   sd_ait.goods_with_tin: 0.05
   sd_ait.goods_without_tin: 0.075
   sd_ait.services_with_tin: 0.075
   sd_ait.services_without_tin: 0.10

   # System Parameters
   web.base.url: http://localhost:8069
   mail.catchall.domain: smartdistribution.com
   mail.default.from: noreply@smartdistribution.com
   ```

3. **Verify parameters**
   ```bash
   psql -U odoo -h localhost -d smart_distribution -c "
   SELECT key, value
   FROM ir_config_parameter
   WHERE key LIKE 'sd%' OR key LIKE 'mail%' OR key = 'web.base.url'
   ORDER BY key;"
   ```

**Acceptance Criteria**:
- [ ] All system parameters created
- [ ] Parameters accessible
- [ ] Values correct

**Estimated Duration**: 20 minutes

**Dependencies**: M1.7

---

### 9.5 Task 8.4: Configure Scheduled Actions

**Description**: Set up automated scheduled actions.

**Detailed Steps**:

1. **Review default scheduled actions**
   ```
   Settings > Technical > Automation > Scheduled Actions
   ```

2. **Configure key actions**
   ```
   Mail: Fetchmail Service
     - Interval: 15 minutes
     - Active: Yes (if using incoming mail)

   Partner: Update Partner Autocomplete
     - Interval: 1 day
     - Active: No (unless needed)

   Currency: Update Exchange Rates
     - Interval: 1 day
     - Active: Yes
   ```

3. **Disable unnecessary actions**
   - Review all actions
   - Disable those not needed

**Acceptance Criteria**:
- [ ] Scheduled actions reviewed
- [ ] Necessary actions enabled
- [ ] Unnecessary actions disabled

**Estimated Duration**: 15 minutes

**Dependencies**: M1.7

---

### 9.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| General settings | Configuration | [ ] |
| Email configuration | Configuration | [ ] |
| System parameters | Configuration | [ ] |
| Scheduled actions | Configuration | [ ] |

### 9.7 Milestone Sign-off Checklist

- [ ] General settings configured
- [ ] Email server working
- [ ] System parameters created
- [ ] Scheduled actions configured

---

## 10. Milestone 9: Integration Testing

### 10.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.9 |
| **Milestone Name** | Integration Testing |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 4 |
| **End Date** | Week 3, Day 4 |
| **Assigned To** | Developer 2 |
| **Dependencies** | M1.8 |

### 10.2 Task 9.1: Test User Interface

**Description**: Verify all UI components work correctly.

**Detailed Steps**:

1. **Test login functionality**
   - Access http://localhost:8069
   - Login as admin
   - Verify dashboard loads

2. **Test navigation**
   - Access all main menus
   - Verify sub-menus load
   - Check for JavaScript errors

3. **Test responsiveness**
   - Resize browser
   - Test on different screen sizes

4. **Document issues**
   - Log any UI problems
   - Create GitHub issues

**Acceptance Criteria**:
- [ ] Login works
- [ ] All menus accessible
- [ ] No JavaScript errors
- [ ] Issues documented

**Estimated Duration**: 30 minutes

**Dependencies**: M1.8

---

### 10.3 Task 9.2: Test Core Functionality

**Description**: Test core business functionality.

**Detailed Steps**:

1. **Test contact creation**
   ```
   Contacts > Create
   Enter test data
   Save
   Verify saved correctly
   ```

2. **Test product creation**
   ```
   Inventory > Products > Create
   Enter test product
   Save
   Verify saved correctly
   ```

3. **Test sales order**
   ```
   Sales > Orders > Create
   Add test product
   Confirm
   Verify workflow
   ```

4. **Test purchase order**
   ```
   Purchase > Orders > Create
   Add test product
   Confirm
   Verify workflow
   ```

5. **Clean up test data**
   - Delete test records
   - Or mark as test

**Acceptance Criteria**:
- [ ] Contact creation works
- [ ] Product creation works
- [ ] Sales workflow works
- [ ] Purchase workflow works

**Estimated Duration**: 45 minutes

**Dependencies**: M1.8

---

### 10.4 Task 9.3: Test Report Generation

**Description**: Test PDF report generation.

**Detailed Steps**:

1. **Test quotation report**
   - Create sales order
   - Print Quotation
   - Verify PDF generates

2. **Test invoice report**
   - Create invoice
   - Print Invoice
   - Verify PDF generates

3. **Test delivery slip**
   - Create delivery order
   - Print Delivery Slip
   - Verify PDF generates

4. **Verify report content**
   - Company logo appears
   - Header/Footer correct
   - Data displays properly

**Acceptance Criteria**:
- [ ] Quotation PDF works
- [ ] Invoice PDF works
- [ ] Delivery PDF works
- [ ] Layout correct

**Estimated Duration**: 30 minutes

**Dependencies**: M1.8, wkhtmltopdf

---

### 10.5 Task 9.4: Test Email Functionality

**Description**: Test email sending capabilities.

**Detailed Steps**:

1. **Test email notification**
   - Create sales order
   - Send by email
   - Verify delivery

2. **Test email formatting**
   - Check email content
   - Verify attachments

3. **Test mass mailing** (if needed)
   - Configure test list
   - Send test campaign

**Acceptance Criteria**:
- [ ] Emails send successfully
- [ ] Content formatted correctly
- [ ] Attachments work

**Estimated Duration**: 20 minutes

**Dependencies**: Email server configured

---

### 10.6 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| UI test results | Report | [ ] |
| Functionality test results | Report | [ ] |
| Report test results | Report | [ ] |
| Email test results | Report | [ ] |

### 10.7 Milestone Sign-off Checklist

- [ ] All UI tests passed
- [ ] Core functionality working
- [ ] Reports generate correctly
- [ ] Email functionality working

---

## 11. Milestone 10: Phase Review & Sign-off

### 11.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M1.10 |
| **Milestone Name** | Phase Review & Sign-off |
| **Duration** | 0.5 days |
| **Start Date** | Week 3, Day 5 |
| **End Date** | Week 3, Day 5 |
| **Assigned To** | Lead Developer, PM |
| **Dependencies** | M1.9 |

### 11.2 Task 10.1: Create Test Report

**Description**: Document all testing results.

**Detailed Steps**:

1. **Compile test results**
   ```markdown
   # Phase 1 Test Report

   ## Environment
   - Odoo Version: 19.0
   - Database: smart_distribution
   - Date: [Date]

   ## Test Results

   | Test Case | Status | Notes |
   |-----------|--------|-------|
   | Odoo startup | Pass | |
   | Web interface | Pass | |
   | Contact creation | Pass | |
   | Product creation | Pass | |
   | Sales order | Pass | |
   | Purchase order | Pass | |
   | PDF generation | Pass | |
   | Email sending | Pass | |

   ## Issues Found
   - [List any issues]

   ## Recommendations
   - [List any recommendations]
   ```

2. **Review with team**
3. **Update documentation**

**Acceptance Criteria**:
- [ ] Test report created
- [ ] Results documented
- [ ] Issues logged

**Estimated Duration**: 1 hour

**Dependencies**: M1.9

---

### 11.3 Task 10.2: Create Phase Completion Report

**Description**: Document phase completion status.

**Detailed Steps**:

1. **Create completion report**
   ```markdown
   # Phase 1 Completion Report

   ## Summary
   - Phase: 1 - Odoo Installation & Base Configuration
   - Duration: Week 2-3
   - Status: Complete

   ## Deliverables

   | Deliverable | Status |
   |-------------|--------|
   | Odoo 19 CE installed | Complete |
   | Database initialized | Complete |
   | Base modules installed | Complete |
   | Company configured | Complete |
   | Localization complete | Complete |

   ## Metrics
   - Tasks completed: 100%
   - Tests passed: 100%
   - Issues: 0 critical

   ## Sign-off
   - Lead Developer: ________
   - PM: ________
   ```

2. **Obtain sign-offs**
3. **Archive documentation**

**Acceptance Criteria**:
- [ ] Completion report created
- [ ] Sign-offs obtained
- [ ] Documentation archived

**Estimated Duration**: 1 hour

**Dependencies**: Task 10.1

---

### 11.4 Task 10.3: Prepare for Phase 2

**Description**: Prepare for Core Module Development phase.

**Detailed Steps**:

1. **Verify prerequisites for Phase 2**
   - Odoo running stable
   - Development environment ready
   - Git repository accessible

2. **Review Phase 2 requirements**
   - Read Phase 2 roadmap
   - Identify dependencies
   - Note questions

3. **Update project plan**
   - Mark Phase 1 complete
   - Begin Phase 2 planning

**Acceptance Criteria**:
- [ ] Prerequisites verified
- [ ] Phase 2 reviewed
- [ ] Project plan updated

**Estimated Duration**: 30 minutes

**Dependencies**: Task 10.2

---

### 11.5 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Test report | Document | [ ] |
| Completion report | Document | [ ] |
| Phase 2 preparation | Document | [ ] |

### 11.6 Milestone Sign-off Checklist

- [ ] All tests documented
- [ ] Completion report signed
- [ ] Ready for Phase 2

---

## 12. Phase Dependencies Matrix

| Milestone | Depends On | Required For |
|-----------|------------|--------------|
| M1.1 | Phase 0 | M1.2 |
| M1.2 | M1.1 | M1.3, M1.4 |
| M1.3 | M1.2, PostgreSQL | M1.4, M1.5 |
| M1.4 | M1.2, M1.3 | M1.5 |
| M1.5 | M1.4 | M1.6, M1.7 |
| M1.6 | M1.5 | M1.7 |
| M1.7 | M1.6 | M1.8 |
| M1.8 | M1.7 | M1.9 |
| M1.9 | M1.8 | M1.10 |
| M1.10 | M1.9 | Phase 2 |

---

## 13. Risk Assessment & Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Dependency conflicts | Medium | High | Use virtual environment, test thoroughly |
| wkhtmltopdf issues | Medium | Medium | Use exact version, test PDF generation |
| PostgreSQL configuration | Low | High | Follow documentation, backup frequently |
| Permission errors | Low | Medium | Check ownership, use correct user |
| Module installation failures | Low | High | Install in sequence, check logs |

---

## 14. Quality Gates & Checkpoints

| Checkpoint | Criteria | Owner |
|------------|----------|-------|
| After M1.2 | All dependencies installed | Lead Dev |
| After M1.4 | Odoo starts and runs | Lead Dev |
| After M1.6 | Company configured | Lead Dev |
| After M1.8 | All settings complete | Lead Dev |
| After M1.10 | All tests pass | Dev 2 |

---

## 15. Testing Requirements

| Test Type | Scope | Owner |
|-----------|-------|-------|
| Installation test | Odoo starts | Lead Dev |
| Module test | All modules installed | Lead Dev |
| UI test | Web interface works | Dev 3 |
| Functionality test | Core features work | Dev 2 |
| Report test | PDFs generate | Dev 2 |
| Email test | Emails send | Dev 2 |

---

## 16. Documentation Requirements

| Document | Status | Owner |
|----------|--------|-------|
| Installation guide | Required | Lead Dev |
| Configuration guide | Required | Lead Dev |
| Test report | Required | Dev 2 |
| Phase completion report | Required | PM |

---

## 17. Phase Completion Criteria

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Odoo running | Service status | Active |
| Modules installed | Module count | All required |
| Company configured | Settings complete | 100% |
| Tests passing | Test report | 100% pass |
| Documentation | Documents created | Complete |
| Sign-off | Approvals | Obtained |

---

## Appendices

### Appendix A: Module List

| Module | Technical Name | Required |
|--------|---------------|----------|
| Base | base | Yes |
| Mail | mail | Yes |
| Portal | portal | Yes |
| Web | web | Yes |
| Sales Management | sale_management | Yes |
| Purchase | purchase | Yes |
| Inventory | stock | Yes |
| Accounting | account | Yes |
| Manufacturing | mrp | Yes |
| Human Resources | hr | Yes |
| Contacts | contacts | Yes |
| Products | product | Yes |

### Appendix B: Configuration Checklist

```markdown
[ ] Odoo 19 CE installed
[ ] Python 3.11 virtual environment
[ ] All dependencies installed
[ ] PostgreSQL configured
[ ] Database created
[ ] Base modules installed
[ ] Company configured
[ ] Currency BDT set
[ ] Fiscal year configured
[ ] Email server configured
[ ] System parameters set
[ ] All tests passed
```

### Appendix C: Useful Commands

```bash
# Start Odoo
sudo systemctl start odoo

# Stop Odoo
sudo systemctl stop odoo

# View logs
sudo journalctl -u odoo -f

# Restart Odoo
sudo systemctl restart odoo

# Update module
python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution -u module_name --stop-after-init

# Install module
python odoo-bin -c /opt/odoo/config/odoo.conf -d smart_distribution -i module_name --stop-after-init

# Access Odoo shell
python odoo-bin shell -c /opt/odoo/config/odoo.conf -d smart_distribution
```

---

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| --------------- | ----------- | ---------------------- | -------- |
| RFP 8.1 | Odoo 19 CE Platform — Zero License Cost | Odoo CE source installation, all modules free | Full |
| RFP 7.1.2 | Technology Stack Requirements | Python 3.11, PostgreSQL 15, Node.js 20 LTS | Full |
| RFP 7.2 | Hosting & Infrastructure | Development server configuration | Foundation |
| RFP 7.3 | Performance Requirements | PostgreSQL tuning, Redis cache setup | Foundation |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ----------------------- |
| FND-001 | System Architecture Document | 3-tier module architecture this installation enables |
| FND-003 | Development Environment Setup | Detailed workstation and tool configuration |
| FND-004 | Infrastructure Architecture | Server specifications and network topology |
| CICD-001 | Pipeline Configuration Guide | GitHub Actions pipeline initialized in this phase |
| CICD-002 | Docker & Kubernetes Deployment Guide | Container infrastructure setup |

---

**END OF PHASE 1 DOCUMENT**
