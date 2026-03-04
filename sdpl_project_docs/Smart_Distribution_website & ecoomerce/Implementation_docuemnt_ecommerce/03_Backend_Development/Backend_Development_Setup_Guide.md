# Backend Development Setup Guide

**Document ID:** SD-BE-015  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [System Requirements](#1-system-requirements)
2. [Development Environment Options](#2-development-environment-options)
3. [Native Ubuntu Setup](#3-native-ubuntu-setup)
4. [Docker Setup](#4-docker-setup)
5. [Windows WSL2 Setup](#5-windows-wsl2-setup)
6. [Project Setup](#6-project-setup)
7. [IDE Configuration](#7-ide-configuration)
8. [Testing Setup](#8-testing-setup)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. System Requirements

### 1.1 Hardware Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | 4 cores | 8 cores |
| RAM | 8 GB | 16 GB |
| Storage | 50 GB SSD | 100 GB SSD |
| Network | 10 Mbps | 100 Mbps |

### 1.2 Software Requirements

| Software | Version | Purpose |
|----------|---------|---------|
| Python | 3.11+ | Runtime |
| PostgreSQL | 15.x | Database |
| Redis | 7.x | Cache/Queue |
| Node.js | 18.x+ | Frontend build |
| Git | 2.40+ | Version control |

---

## 2. Development Environment Options

### 2.1 Setup Comparison

| Method | Complexity | Performance | Best For |
|--------|-----------|-------------|----------|
| Native Ubuntu | Medium | Excellent | Primary development |
| Docker | Low | Good | Quick setup, CI/CD |
| WSL2 | Medium | Good | Windows users |

---

## 3. Native Ubuntu Setup

### 3.1 System Update

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install basic tools
sudo apt install -y git wget curl vim build-essential
```

### 3.2 Python Installation

```bash
# Install Python 3.11
sudo apt install -y python3.11 python3.11-dev python3.11-venv python3-pip

# Set Python 3.11 as default
sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.11 1

# Install pip packages
pip3 install --upgrade pip setuptools wheel
```

### 3.3 PostgreSQL Installation

```bash
# Install PostgreSQL 15
sudo sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'
wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -
sudo apt update
sudo apt install -y postgresql-15 postgresql-client-15 postgresql-contrib-15

# Start PostgreSQL
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Create odoo user
sudo -u postgres createuser -s $USER
sudo -u postgres createdb $USER
```

### 3.4 Redis Installation

```bash
# Install Redis
sudo apt install -y redis-server

# Start Redis
sudo systemctl start redis
sudo systemctl enable redis

# Verify
redis-cli ping  # Should return PONG
```

### 3.5 Odoo Installation

```bash
# Create directory structure
mkdir -p ~/projects/odoo19
cd ~/projects/odoo19

# Clone Odoo 19
git clone https://github.com/odoo/odoo.git --branch 19.0 --depth 1

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Odoo dependencies
pip install -r odoo/requirements.txt

# Install additional dependencies
pip install requests pillow python-slugify pyjwt celery redis
```

### 3.6 Configuration

```bash
# Create config directory
mkdir -p ~/.config/odoo

# Create Odoo configuration file
cat > ~/.config/odoo/odoo.conf << 'EOF'
[options]
addons_path = /home/$USER/projects/odoo19/odoo/addons,/home/$USER/projects/odoo19/custom_addons
admin_passwd = admin
csv_internal_sep = ,
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 8192
limit_time_cpu = 600
limit_time_real = 1200
list_db = True
log_db = False
log_handler = [':INFO']
log_level = info
max_cron_threads = 2
osv_memory_age_limit = 1.0
osv_memory_count_limit = False
smtp_password = False
smtp_port = 25
smtp_server = localhost
smtp_ssl = False
smtp_user = False
cache = 8192
pg_path = None
pidfile = None
proxy_mode = False
reportgz = False
secure_cert_file = server.cert
secure_pkey_file = server.pkey
server_wide_modules = None
static_http_document_root = None
static_http_enable = False
static_http_url_prefix = None
test_commit = False
test_enable = False
test_file = False
test_report_directory = False
timezone = False
translate_modules = ['all']
unaccent = False
without_demo = False
workers = 0
xmlrpc = True
xmlrpc_interface = 
xmlrpc_port = 8069
xmlrpcs = True
xmlrpcs_interface = 
xmlrpcs_port = 8071
EOF
```

---

## 4. Docker Setup

### 4.1 Docker Compose Configuration

```yaml
# docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8069:8069"
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=odoo
      - REDIS_HOST=redis
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./custom_addons:/mnt/extra-addons
    depends_on:
      - db
      - redis

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=odoo
      - POSTGRES_USER=odoo
      - PGDATA=/var/lib/postgresql/data/pgdata
    volumes:
      - odoo-db-data:/var/lib/postgresql/data/pgdata

  redis:
    image: redis:7-alpine
    volumes:
      - redis-data:/data

  celery:
    build: .
    command: celery -A config.celery worker -l info
    volumes:
      - ./custom_addons:/mnt/extra-addons
    depends_on:
      - db
      - redis

volumes:
  odoo-web-data:
  odoo-db-data:
  redis-data:
```

### 4.2 Dockerfile

```dockerfile
FROM python:3.11-slim

# Install dependencies
RUN apt-get update && apt-get install -y \
    git \
    gcc \
    libpq-dev \
    libxml2-dev \
    libxslt1-dev \
    libldap2-dev \
    libsasl2-dev \
    libtiff5-dev \
    libjpeg62-turbo-dev \
    libopenjp2-7-dev \
    zlib1g-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    libxcb1-dev \
    && rm -rf /var/lib/apt/lists/*

# Clone Odoo
RUN git clone https://github.com/odoo/odoo.git --branch 19.0 --depth 1 /opt/odoo

# Install Python dependencies
WORKDIR /opt/odoo
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install celery redis requests pillow

# Set up addons path
RUN mkdir -p /mnt/extra-addons
ENV PYTHONPATH=/opt/odoo:$PYTHONPATH

EXPOSE 8069

CMD ["python", "odoo-bin", "-c", "/etc/odoo/odoo.conf"]
```

---

## 5. Windows WSL2 Setup

### 5.1 WSL2 Installation

```powershell
# In PowerShell as Administrator
wsl --install -d Ubuntu-24.04

# Restart and complete Ubuntu setup
# Then follow Native Ubuntu Setup steps
```

### 5.2 Windows Terminal Configuration

```json
// settings.json for Windows Terminal
{
    "profiles": {
        "list": [
            {
                "name": "Odoo Dev",
                "commandline": "wsl.exe -d Ubuntu-24.04",
                "startingDirectory": "//wsl$/Ubuntu-24.04/home/user/projects/odoo19",
                "icon": "%USERPROFILE%\\odoo-icon.png"
            }
        ]
    }
}
```

---

## 6. Project Setup

### 6.1 Clone Project Repository

```bash
# Create project directory
mkdir -p ~/projects/smart-distribution
cd ~/projects/smart-distribution

# Clone custom modules
git clone <repository-url> custom_addons

# Directory structure
mkdir -p custom_addons/{sd_ecommerce_website,sd_marketplace_integration,sd_payment_bd,sd_courier_integration,sd_inventory_sync}
```

### 6.2 Database Initialization

```bash
# Create database
createdb smart_distribution_dev

# Initialize Odoo
python odoo/odoo-bin -d smart_distribution_dev -i base --stop-after-init

# Install custom modules
python odoo/odoo-bin -d smart_distribution_dev -i sd_ecommerce_website,sd_marketplace_integration,sd_payment_bd,sd_courier_integration,sd_inventory_sync --stop-after-init
```

---

## 7. IDE Configuration

### 7.1 VS Code Setup

```json
// .vscode/settings.json
{
    "python.defaultInterpreterPath": "~/projects/odoo19/venv/bin/python",
    "python.analysis.extraPaths": [
        "~/projects/odoo19/odoo",
        "~/projects/odoo19/custom_addons"
    ],
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true,
    "files.associations": {
        "*.xml": "xml",
        "*.csv": "csv"
    }
}
```

### 7.2 PyCharm Setup

1. Open Project
2. Configure Python Interpreter (venv)
3. Add odoo and custom_addons to PYTHONPATH
4. Configure Odoo run configuration:
   - Script: `odoo/odoo-bin`
   - Parameters: `-c ~/.config/odoo/odoo.conf`
   - Working directory: `~/projects/odoo19`

---

## 8. Testing Setup

### 8.1 Test Database

```bash
# Create test database
createdb smart_distribution_test

# Run tests
python odoo/odoo-bin -d smart_distribution_test --test-enable -i sd_ecommerce_website --stop-after-init
```

### 8.2 Coverage Setup

```bash
# Install coverage
pip install coverage pytest-cov

# Run with coverage
coverage run --source=custom_addons/sd_ecommerce_website odoo/odoo-bin -d test_db --test-enable -i sd_ecommerce_website --stop-after-init
coverage report -m
coverage html
```

---

## 9. Troubleshooting

### 9.1 Common Issues

| Issue | Solution |
|-------|----------|
| Port already in use | `sudo lsof -t -i tcp:8069 | xargs kill -9` |
| Permission denied | `sudo chown -R $USER:$USER ~/projects/odoo19` |
| Database connection failed | Check PostgreSQL is running: `sudo service postgresql status` |
| Module not found | Check addons_path in odoo.conf |
| Import error | Activate virtual environment: `source venv/bin/activate` |

### 9.2 Useful Commands

```bash
# Start Odoo
python odoo/odoo-bin -c ~/.config/odoo/odoo.conf

# Update module
python odoo/odoo-bin -c ~/.config/odoo/odoo.conf -d smart_distribution_dev -u sd_ecommerce_website

# Reset database
psql -c "DROP DATABASE IF EXISTS smart_distribution_dev;"
psql -c "CREATE DATABASE smart_distribution_dev;"

# View logs
tail -f ~/.local/share/Odoo/odoo.log
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Backend Development Setup Guide*
