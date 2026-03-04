# Developer Preparation Guide: Smart Distribution E-Commerce Implementation

## Overview

This guide provides comprehensive setup instructions for a solo full-stack developer to prepare their local development environment for the Smart Distribution E-Commerce project. The setup process takes approximately 4-6 hours and must be completed before starting Phase 1.

**Target Environment:**
- Operating System: Linux (Ubuntu 24.04 LTS preferred)
- Development Style: Local development with hot module replacement
- IDE: Visual Studio Code with extensions
- Deployment: Docker containers

---

## Table of Contents

1. [Hardware Requirements](#hardware-requirements)
2. [Software Requirements](#software-requirements)
3. [Installation Checklist](#installation-checklist)
4. [Step-by-Step Setup Guide](#step-by-step-setup-guide)
5. [Development Tools Configuration](#development-tools-configuration)
6. [Pre-Implementation Verification](#pre-implementation-verification)
7. [Knowledge Requirements](#knowledge-requirements)
8. [Useful Resources](#useful-resources)
9. [Troubleshooting](#troubleshooting)

---

## Hardware Requirements

### Minimum Requirements

| Component | Minimum Spec | Recommended Spec |
|-----------|--------------|------------------|
| **CPU** | 4 cores @ 2.5 GHz | 8 cores @ 3.0 GHz+ (Intel i7/AMD Ryzen 7) |
| **RAM** | 16 GB | 32 GB |
| **Storage** | 256 GB SSD | 500 GB+ NVMe SSD |
| **Network** | 3 Mbps stable broadband | 10+ Mbps fiber optic |
| **Display** | 1920x1080 (Full HD) | 2560x1440 or dual monitors |

### Why These Requirements?

- **CPU:** Odoo and Next.js development servers, Docker containers, database
- **RAM:** Running PostgreSQL, Redis, Odoo, Next.js dev server, VSCode, browser simultaneously
- **Storage:** Odoo source (~2 GB), node_modules (~500 MB), Docker images (~10 GB), databases (~5 GB)
- **Network:** API testing, marketplace integrations, documentation access

**Warning:** Attempting development on systems below minimum requirements will result in slow compilation, frequent crashes, and poor developer experience.

---

## Software Requirements

### Operating System

**Primary Option: Ubuntu 24.04 LTS (Noble Numbat)**
```bash
# Verify Ubuntu version
lsb_release -a
```

**Alternative Options:**
- Ubuntu 22.04 LTS (Jammy Jellyfish)
- Debian 12 (Bookworm)
- Fedora 39+
- Windows 11 with WSL2 (Ubuntu 24.04)

**Why Linux?**
- Native Docker support
- Better performance for PostgreSQL and Redis
- Odoo is optimized for Linux
- Easier deployment similarity (production = Ubuntu)

---

## Installation Checklist

### Core System Tools

- [ ] Ubuntu 24.04 LTS installed and updated
- [ ] Terminal (bash or zsh) configured
- [ ] curl and wget installed
- [ ] git 2.40+ installed
- [ ] build-essential package installed
- [ ] OpenSSH server (optional, for remote access)

### Development Environment

- [ ] Visual Studio Code installed with extensions
- [ ] Node.js 20 LTS installed via nvm
- [ ] Python 3.11.8 installed via pyenv
- [ ] Docker 24.x and Docker Compose installed
- [ ] PostgreSQL 15.6 installed and configured
- [ ] Redis 7.2 installed and configured

### Backend Tools

- [ ] Odoo 19 CE source code cloned
- [ ] Python virtualenv created for Odoo
- [ ] Odoo dependencies installed (requirements.txt)
- [ ] Celery 5.3+ installed
- [ ] PostgreSQL user and database created

### Frontend Tools

- [ ] npm/yarn package manager configured
- [ ] Next.js 14 CLI available
- [ ] React Developer Tools browser extension
- [ ] TypeScript configured globally (optional)

### Testing & Quality Tools

- [ ] pytest installed (backend testing)
- [ ] Jest configured (frontend testing)
- [ ] Playwright or Cypress installed (E2E testing)
- [ ] Lighthouse CLI installed
- [ ] ESLint and Prettier configured

### Optional Tools

- [ ] pgAdmin 4 (PostgreSQL GUI)
- [ ] Redis Commander (Redis GUI)
- [ ] Postman or Insomnia (API testing)
- [ ] DBeaver (Universal database tool)

---

## Step-by-Step Setup Guide

### Step 1: Update System

```bash
# Update package lists
sudo apt update

# Upgrade installed packages
sudo apt upgrade -y

# Install essential build tools
sudo apt install -y build-essential curl wget git vim software-properties-common

# Install additional utilities
sudo apt install -y htop tree net-tools
```

**Time Required:** 10-15 minutes

---

### Step 2: Install and Configure Git

```bash
# Install Git
sudo apt install -y git

# Verify installation
git --version  # Should show git version 2.40+

# Configure Git
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Configure Git editor (optional)
git config --global core.editor "code --wait"

# View configuration
git config --list
```

**Time Required:** 5 minutes

---

### Step 3: Install Node.js via nvm

```bash
# Install nvm (Node Version Manager)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash

# Reload shell configuration
source ~/.bashrc  # or source ~/.zshrc

# Verify nvm installation
nvm --version

# Install Node.js 20 LTS
nvm install 20

# Set Node.js 20 as default
nvm alias default 20

# Verify Node.js and npm
node --version  # Should show v20.x.x
npm --version   # Should show 10.x.x

# Update npm to latest
npm install -g npm@latest
```

**Time Required:** 10 minutes

---

### Step 4: Install Python via pyenv

```bash
# Install pyenv dependencies
sudo apt install -y make build-essential libssl-dev zlib1g-dev \
libbz2-dev libreadline-dev libsqlite3-dev wget curl llvm \
libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev \
libffi-dev liblzma-dev

# Install pyenv
curl https://pyenv.run | bash

# Add pyenv to shell configuration
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
echo 'export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
echo 'eval "$(pyenv init --path)"' >> ~/.bashrc
echo 'eval "$(pyenv init -)"' >> ~/.bashrc

# Reload shell
source ~/.bashrc

# Verify pyenv
pyenv --version

# Install Python 3.11.8
pyenv install 3.11.8

# Set Python 3.11.8 as global
pyenv global 3.11.8

# Verify Python
python --version  # Should show Python 3.11.8
pip --version     # Should show pip 24.x
```

**Time Required:** 15-20 minutes

---

### Step 5: Install PostgreSQL 15.6

```bash
# Add PostgreSQL APT repository
sudo sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'

# Import repository signing key
wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -

# Update package lists
sudo apt update

# Install PostgreSQL 15
sudo apt install -y postgresql-15 postgresql-contrib-15

# Start PostgreSQL service
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Verify installation
sudo -u postgres psql --version  # Should show PostgreSQL 15.6

# Create PostgreSQL user for Odoo
sudo -u postgres createuser -s -P odoo
# Enter password: odoo (or your preferred password)

# Create database for Smart Distribution
sudo -u postgres createdb -O odoo smart_distribution

# Test connection
psql -U odoo -d smart_distribution -h localhost
# Password: odoo
# \q to exit
```

**Time Required:** 10 minutes

**PostgreSQL Configuration (Optional Performance Tuning):**

```bash
# Edit PostgreSQL configuration
sudo nano /etc/postgresql/15/main/postgresql.conf

# Recommended settings for development (16GB RAM system):
# shared_buffers = 4GB
# effective_cache_size = 12GB
# maintenance_work_mem = 1GB
# checkpoint_completion_target = 0.9
# wal_buffers = 16MB
# default_statistics_target = 100
# random_page_cost = 1.1
# effective_io_concurrency = 200
# work_mem = 64MB
# min_wal_size = 1GB
# max_wal_size = 4GB

# Restart PostgreSQL
sudo systemctl restart postgresql
```

---

### Step 6: Install Redis 7.2

```bash
# Add Redis APT repository
curl -fsSL https://packages.redis.io/gpg | sudo gpg --dearmor -o /usr/share/keyrings/redis-archive-keyring.gpg

echo "deb [signed-by=/usr/share/keyrings/redis-archive-keyring.gpg] https://packages.redis.io/deb $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/redis.list

# Update package lists
sudo apt update

# Install Redis
sudo apt install -y redis

# Start Redis service
sudo systemctl start redis-server
sudo systemctl enable redis-server

# Verify installation
redis-server --version  # Should show Redis v=7.2.x

# Test Redis
redis-cli ping  # Should return PONG
```

**Redis Configuration (Optional):**

```bash
# Edit Redis configuration
sudo nano /etc/redis/redis.conf

# Recommended settings:
# maxmemory 2gb
# maxmemory-policy allkeys-lru
# save 900 1
# save 300 10
# save 60 10000

# Restart Redis
sudo systemctl restart redis-server
```

**Time Required:** 10 minutes

---

### Step 7: Install Docker and Docker Compose

```bash
# Install Docker dependencies
sudo apt install -y apt-transport-https ca-certificates gnupg lsb-release

# Add Docker GPG key
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# Add Docker APT repository
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Update package lists
sudo apt update

# Install Docker
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Add current user to docker group (avoid sudo for docker commands)
sudo usermod -aG docker $USER

# Log out and log back in for group changes to take effect
# Or run: newgrp docker

# Verify Docker installation
docker --version  # Should show Docker version 24.x.x
docker compose version  # Should show Docker Compose version 2.x.x

# Test Docker
docker run hello-world
```

**Time Required:** 10 minutes

---

### Step 8: Install Visual Studio Code

```bash
# Download VSCode .deb package
wget -O vscode.deb "https://code.visualstudio.com/sha/download?build=stable&os=linux-deb-x64"

# Install VSCode
sudo apt install -y ./vscode.deb

# Clean up
rm vscode.deb

# Launch VSCode
code
```

**Install Essential VSCode Extensions:**

```bash
# Install extensions via command line
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension dbaeumer.vscode-eslint
code --install-extension esbenp.prettier-vscode
code --install-extension bradlc.vscode-tailwindcss
code --install-extension ms-azuretools.vscode-docker
code --install-extension eamodio.gitlens
code --install-extension christian-kohler.path-intellisense
code --install-extension dsznajder.es7-react-js-snippets
code --install-extension formulahendry.auto-rename-tag
code --install-extension naumovs.color-highlight
code --install-extension usernamehw.errorlens
```

**Recommended VSCode Settings (settings.json):**

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter",
    "editor.formatOnSave": true
  },
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": false,
  "python.linting.flake8Enabled": true,
  "eslint.validate": ["javascript", "javascriptreact", "typescript", "typescriptreact"],
  "tailwindCSS.experimental.classRegex": [
    ["cva\\(([^)]*)\\)", "[\"'`]([^\"'`]*).*?[\"'`]"]
  ],
  "files.associations": {
    "*.xml": "html"
  }
}
```

**Time Required:** 15 minutes

---

### Step 9: Clone and Setup Odoo 19 CE

```bash
# Create project directory
mkdir -p ~/projects/smart_distribution
cd ~/projects/smart_distribution

# Clone Odoo 19 CE
git clone https://github.com/odoo/odoo.git --depth 1 --branch 19.0 --single-branch odoo

# Create Python virtual environment for Odoo
cd odoo
python -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install Odoo Python dependencies
pip install -r requirements.txt

# Install additional dependencies for development
pip install black flake8 pytest pytest-odoo ipython

# Deactivate virtual environment for now
deactivate
```

**Create Odoo Configuration File:**

```bash
# Create config directory
mkdir -p ~/projects/smart_distribution/config

# Create odoo.conf
nano ~/projects/smart_distribution/config/odoo.conf
```

**odoo.conf contents:**

```ini
[options]
; Basic Configuration
admin_passwd = admin
db_host = localhost
db_port = 5432
db_user = odoo
db_password = odoo
db_name = smart_distribution

; Server Configuration
http_port = 8069
workers = 2
max_cron_threads = 1

; Logging
logfile = /var/log/odoo/odoo.log
log_level = info

; Custom Modules
addons_path = /home/yourusername/projects/smart_distribution/odoo/addons,/home/yourusername/projects/smart_distribution/custom_modules

; Performance
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 8192
limit_time_cpu = 600
limit_time_real = 1200

; Session
session_store = redis
redis_host = localhost
redis_port = 6379
redis_dbindex = 1
redis_pass = False
```

**Note:** Replace `/home/yourusername` with your actual home directory path.

**Create log directory:**

```bash
sudo mkdir -p /var/log/odoo
sudo chown $USER:$USER /var/log/odoo
```

**Time Required:** 20-25 minutes

---

### Step 10: Create Custom Modules Directory

```bash
# Create custom modules directory
mkdir -p ~/projects/smart_distribution/custom_modules

# Create initial module structure (to be populated in Phase 2)
cd ~/projects/smart_distribution/custom_modules
mkdir -p sd_ecommerce_website
mkdir -p sd_marketplace_integration
mkdir -p sd_inventory_sync
mkdir -p sd_payment_gateway
mkdir -p sd_courier_integration
mkdir -p sd_analytics_dashboard

# Verify structure
tree -L 1 ~/projects/smart_distribution
```

**Expected output:**
```
/home/yourusername/projects/smart_distribution
├── config
├── custom_modules
└── odoo
```

**Time Required:** 5 minutes

---

### Step 11: Setup Next.js Frontend Project

```bash
# Navigate to project directory
cd ~/projects/smart_distribution

# Create Next.js 14 project with TypeScript
npx create-next-app@14 frontend --typescript --tailwind --app --src-dir --import-alias "@/*"

# Navigate to frontend directory
cd frontend

# Install additional dependencies
npm install zustand @tanstack/react-query axios react-hook-form zod @hookform/resolvers
npm install -D @types/node @types/react @types/react-dom

# Install shadcn/ui CLI
npx shadcn-ui@latest init

# Configure shadcn/ui (accept defaults or customize):
# - TypeScript: Yes
# - Style: Default
# - Base color: Slate
# - CSS variables: Yes

# Install common shadcn/ui components
npx shadcn-ui@latest add button
npx shadcn-ui@latest add input
npx shadcn-ui@latest add card
npx shadcn-ui@latest add dropdown-menu
npx shadcn-ui@latest add dialog

# Create .env.local file
cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8069/api
NEXT_PUBLIC_SITE_URL=http://localhost:3000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-secret-key-change-in-production
EOF

# Test Next.js dev server
npm run dev
# Should start on http://localhost:3000
# Press Ctrl+C to stop
```

**Time Required:** 15 minutes

---

### Step 12: Install Testing Tools

**Backend Testing (pytest):**

```bash
# Activate Odoo virtual environment
cd ~/projects/smart_distribution/odoo
source venv/bin/activate

# Install pytest and coverage tools
pip install pytest pytest-cov pytest-mock pytest-odoo coverage

# Create pytest configuration
cat > ~/projects/smart_distribution/pytest.ini << EOF
[pytest]
testpaths = custom_modules
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = --cov=custom_modules --cov-report=html --cov-report=term-missing
EOF

deactivate
```

**Frontend Testing (Jest + React Testing Library):**

```bash
cd ~/projects/smart_distribution/frontend

# Install Jest and React Testing Library
npm install -D jest jest-environment-jsdom @testing-library/react @testing-library/jest-dom @testing-library/user-event

# Create Jest configuration
cat > jest.config.js << EOF
const nextJest = require('next/jest')

const createJestConfig = nextJest({
  dir: './',
})

const customJestConfig = {
  setupFilesAfterEnv: ['<rootDir>/jest.setup.js'],
  testEnvironment: 'jest-environment-jsdom',
  moduleNameMapper: {
    '^@/(.*)$': '<rootDir>/src/$1',
  },
  collectCoverageFrom: [
    'src/**/*.{js,jsx,ts,tsx}',
    '!src/**/*.d.ts',
    '!src/**/*.stories.{js,jsx,ts,tsx}',
  ],
}

module.exports = createJestConfig(customJestConfig)
EOF

# Create Jest setup file
cat > jest.setup.js << EOF
import '@testing-library/jest-dom'
EOF

# Update package.json scripts
npm pkg set scripts.test="jest"
npm pkg set scripts.test:watch="jest --watch"
npm pkg set scripts.test:coverage="jest --coverage"
```

**E2E Testing (Playwright):**

```bash
cd ~/projects/smart_distribution/frontend

# Install Playwright
npm install -D @playwright/test

# Initialize Playwright
npx playwright install

# Create Playwright configuration
npx playwright install chromium firefox webkit
```

**Time Required:** 20 minutes

---

### Step 13: Install Additional Development Tools

**Postman (API Testing):**

```bash
# Install Postman via Snap
sudo snap install postman
```

**pgAdmin 4 (Optional - PostgreSQL GUI):**

```bash
# Add pgAdmin APT repository
curl https://www.pgadmin.org/static/packages_pgadmin_org.pub | sudo apt-key add -
sudo sh -c 'echo "deb https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/$(lsb_release -cs) pgadmin4 main" > /etc/apt/sources.list.d/pgadmin4.list'

# Update and install
sudo apt update
sudo apt install -y pgadmin4-desktop
```

**Redis Commander (Optional - Redis GUI):**

```bash
# Install via npm globally
npm install -g redis-commander

# Run Redis Commander
redis-commander
# Access at http://localhost:8081
```

**Lighthouse CLI (Performance Testing):**

```bash
npm install -g lighthouse
```

**Time Required:** 10 minutes

---

### Step 14: Configure Browser Extensions

**Google Chrome (Recommended for Development):**

1. **React Developer Tools**
   - Install from: https://chrome.google.com/webstore/detail/react-developer-tools/fmkadmapgofadopljbjfkapdkoienihi

2. **Redux DevTools** (if using Redux instead of Zustand)
   - Install from: https://chrome.google.com/webstore/detail/redux-devtools/lmhkpmbekcpmknklioeibfkpmmfibljd

3. **JSON Formatter**
   - Install from: https://chrome.google.com/webstore/detail/json-formatter/bcjindcccaagfpapjjmafapmmgkkhgoa

4. **Wappalyzer** (Technology Detection)
   - Install from: https://chrome.google.com/webstore/detail/wappalyzer/gppongmhjkpfnbhagpmjfkannfbllamg

**Time Required:** 5 minutes

---

## Development Tools Configuration

### VSCode Workspace Configuration

Create a workspace file for the project:

```bash
cat > ~/projects/smart_distribution/smart-distribution.code-workspace << EOF
{
  "folders": [
    {
      "path": "odoo",
      "name": "Odoo Backend"
    },
    {
      "path": "custom_modules",
      "name": "Custom Modules"
    },
    {
      "path": "frontend",
      "name": "Next.js Frontend"
    }
  ],
  "settings": {
    "python.defaultInterpreterPath": "odoo/venv/bin/python",
    "python.formatting.provider": "black",
    "python.linting.flake8Enabled": true,
    "editor.formatOnSave": true,
    "[python]": {
      "editor.defaultFormatter": "ms-python.black-formatter"
    },
    "[javascript]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "[typescript]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "[typescriptreact]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode"
    }
  }
}
EOF
```

**Open workspace in VSCode:**
```bash
code ~/projects/smart_distribution/smart-distribution.code-workspace
```

---

### Git Configuration for Project

```bash
cd ~/projects/smart_distribution

# Initialize Git repository (if not already done)
git init

# Create .gitignore
cat > .gitignore << EOF
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
*.egg-info/
.pytest_cache/
.coverage
htmlcov/

# Odoo
odoo/filestore/
odoo/sessions/
*.log

# Node.js
node_modules/
.next/
out/
.env*.local

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Databases
*.sql
*.db
*.sqlite3

# Secrets
*.pem
*.key
.env
secrets/
EOF

# Create initial commit
git add .
git commit -m "Initial project setup"
```

---

## Pre-Implementation Verification

### Verification Checklist

Run these commands to verify your setup:

```bash
# System Information
echo "=== System Information ==="
uname -a
lsb_release -a

# Git
echo -e "\n=== Git Version ==="
git --version

# Node.js and npm
echo -e "\n=== Node.js and npm ==="
node --version
npm --version

# Python
echo -e "\n=== Python Version ==="
python --version
pip --version

# PostgreSQL
echo -e "\n=== PostgreSQL ==="
psql --version
sudo systemctl status postgresql | grep Active

# Redis
echo -e "\n=== Redis ==="
redis-server --version
sudo systemctl status redis-server | grep Active
redis-cli ping

# Docker
echo -e "\n=== Docker ==="
docker --version
docker compose version

# VSCode
echo -e "\n=== VSCode ==="
code --version

# Odoo
echo -e "\n=== Odoo Setup ==="
ls -la ~/projects/smart_distribution/odoo/odoo-bin
source ~/projects/smart_distribution/odoo/venv/bin/activate
python -c "import odoo; print(f'Odoo version: {odoo.release.version}')"
deactivate

# Next.js
echo -e "\n=== Next.js Frontend ==="
cd ~/projects/smart_distribution/frontend
npm list next
cd ~/projects/smart_distribution
```

**Expected Results:**
- All commands should execute without errors
- PostgreSQL and Redis services should be "active (running)"
- Redis ping should return "PONG"
- Odoo version should show "19.0"
- Next.js version should show "14.x.x"

---

### Functional Testing

**Test PostgreSQL Connection:**

```bash
psql -U odoo -d smart_distribution -h localhost -c "SELECT version();"
```

**Test Redis:**

```bash
redis-cli SET test_key "Hello Redis"
redis-cli GET test_key
redis-cli DEL test_key
```

**Test Odoo Startup:**

```bash
cd ~/projects/smart_distribution/odoo
source venv/bin/activate
./odoo-bin -c ../config/odoo.conf --dev=all --stop-after-init
deactivate
```

**Test Next.js Dev Server:**

```bash
cd ~/projects/smart_distribution/frontend
npm run dev &
sleep 5
curl http://localhost:3000
kill %1  # Stop dev server
```

---

## Knowledge Requirements

### Required Skills (Must Have)

| Skill | Proficiency Level | Learning Resources |
|-------|------------------|-------------------|
| **Python 3.11+** | Intermediate | Official Python Tutorial, Real Python |
| **JavaScript/TypeScript** | Intermediate | MDN Web Docs, TypeScript Handbook |
| **React 18** | Intermediate | React Official Docs, React Tutorial |
| **Next.js 14** | Intermediate | Next.js Official Docs |
| **SQL & PostgreSQL** | Basic | PostgreSQL Tutorial, SQL Bolt |
| **RESTful API Design** | Intermediate | REST API Tutorial |
| **Git Version Control** | Intermediate | Pro Git Book, GitHub Guides |
| **Linux Command Line** | Basic | Linux Journey, Command Line Crash Course |

### Recommended Skills (Nice to Have)

| Skill | Purpose |
|-------|---------|
| **Docker Basics** | Containerization and deployment |
| **Nginx Configuration** | Reverse proxy setup |
| **Redis** | Caching strategies |
| **TailwindCSS** | Styling and responsive design |
| **Celery** | Asynchronous task processing |
| **OAuth 2.0** | Authentication flows |

### Odoo-Specific Knowledge

- **Odoo Framework Architecture:** Models, views, controllers
- **ORM (Object-Relational Mapping):** CRUD operations, domain filters
- **XML Views:** Form, tree, kanban views
- **Security:** Access rights, record rules
- **API Development:** JSON-RPC, RESTful endpoints
- **Module Development:** `__manifest__.py`, module structure

**Learning Resources:**
- Odoo 19 Official Documentation: https://www.odoo.com/documentation/19.0/
- Odoo Development Tutorials: YouTube, Udemy courses

### Next.js & React Knowledge

- **React Hooks:** useState, useEffect, useContext, custom hooks
- **Next.js App Router:** Routing, layouts, server components
- **Server-Side Rendering (SSR):** getServerSideProps, streaming
- **API Routes:** Route handlers in Next.js
- **State Management:** Zustand for client state
- **Data Fetching:** React Query (TanStack Query)

**Learning Resources:**
- Next.js Learn Tutorial: https://nextjs.org/learn
- React Official Tutorial: https://react.dev/learn

---

## Useful Resources

### Official Documentation

- **Odoo 19 CE Documentation:** https://www.odoo.com/documentation/19.0/
- **Next.js 14 Documentation:** https://nextjs.org/docs
- **React 18 Documentation:** https://react.dev/
- **TypeScript Handbook:** https://www.typescriptlang.org/docs/
- **TailwindCSS Documentation:** https://tailwindcss.com/docs
- **PostgreSQL 15 Documentation:** https://www.postgresql.org/docs/15/
- **Redis 7 Documentation:** https://redis.io/docs/

### Bangladesh-Specific Resources

- **bKash Developer Portal:** https://developer.bkash.com/
- **Nagad Developer Portal:** https://developer.nagad.com.bd/
- **SSLCommerz Developer Portal:** https://developer.sslcommerz.com/
- **Pathao Merchant API:** Contact Pathao business team
- **Redx Merchant API:** Contact Redx business team

### Community & Forums

- **Odoo Community Forum:** https://www.odoo.com/forum
- **Stack Overflow:** Questions tagged with `odoo`, `next.js`, `react`
- **Reddit:** r/Odoo, r/nextjs, r/reactjs
- **Discord:** Next.js Discord, React Discord

### Video Tutorials

- **YouTube Channels:**
  - Traversy Media (Web development)
  - The Net Ninja (React, Next.js)
  - Corey Schafer (Python)
  - Odoo Mates (Odoo development)

---

## Troubleshooting

### Common Issues & Solutions

#### Issue 1: PostgreSQL Connection Refused

**Symptoms:**
```
psycopg2.OperationalError: could not connect to server: Connection refused
```

**Solutions:**
```bash
# Check if PostgreSQL is running
sudo systemctl status postgresql

# Start PostgreSQL if stopped
sudo systemctl start postgresql

# Check if listening on port 5432
sudo netstat -plunt | grep 5432

# Verify pg_hba.conf allows local connections
sudo nano /etc/postgresql/15/main/pg_hba.conf
# Ensure this line exists:
# local   all             all                                     md5

# Restart PostgreSQL
sudo systemctl restart postgresql
```

---

#### Issue 2: Redis Connection Failed

**Symptoms:**
```
redis.exceptions.ConnectionError: Error 111 connecting to localhost:6379. Connection refused.
```

**Solutions:**
```bash
# Check if Redis is running
sudo systemctl status redis-server

# Start Redis if stopped
sudo systemctl start redis-server

# Test connection
redis-cli ping

# Check Redis logs
sudo tail -f /var/log/redis/redis-server.log
```

---

#### Issue 3: Odoo Module Not Loading

**Symptoms:**
```
ModuleNotFoundError: No module named 'odoo'
```

**Solutions:**
```bash
# Ensure virtual environment is activated
cd ~/projects/smart_distribution/odoo
source venv/bin/activate

# Verify Odoo installation
python -c "import odoo; print(odoo.__file__)"

# Reinstall Odoo dependencies if needed
pip install -r requirements.txt
```

---

#### Issue 4: Next.js Port 3000 Already in Use

**Symptoms:**
```
Error: listen EADDRINUSE: address already in use :::3000
```

**Solutions:**
```bash
# Find process using port 3000
sudo lsof -i :3000

# Kill the process
kill -9 <PID>

# Or use a different port
npm run dev -- -p 3001
```

---

#### Issue 5: npm Install Fails with Permission Errors

**Symptoms:**
```
EACCES: permission denied
```

**Solutions:**
```bash
# Fix npm permissions
sudo chown -R $USER:$GROUP ~/.npm
sudo chown -R $USER:$GROUP ~/.config

# Or reinstall Node.js via nvm (recommended)
nvm install 20
nvm use 20
```

---

#### Issue 6: Docker Permission Denied

**Symptoms:**
```
Got permission denied while trying to connect to the Docker daemon socket
```

**Solutions:**
```bash
# Add user to docker group
sudo usermod -aG docker $USER

# Log out and log back in, or run:
newgrp docker

# Verify
docker ps
```

---

#### Issue 7: VSCode Python Extension Not Detecting Virtual Environment

**Symptoms:**
- VSCode not recognizing Odoo imports

**Solutions:**
1. Press `Ctrl+Shift+P`
2. Type "Python: Select Interpreter"
3. Choose `~/projects/smart_distribution/odoo/venv/bin/python`
4. Reload VSCode window

---

### Getting Help

If you encounter issues not covered here:

1. **Check Logs:**
   - Odoo: `/var/log/odoo/odoo.log`
   - PostgreSQL: `/var/log/postgresql/`
   - Redis: `/var/log/redis/`
   - Next.js: Console output

2. **Search Documentation:**
   - Official docs for the specific technology
   - GitHub issues for known bugs

3. **Community Support:**
   - Stack Overflow with specific error messages
   - Odoo Community Forum
   - Project-specific Discord/Slack channels

4. **Document Blockers:**
   - Write down the issue and troubleshooting steps attempted
   - Share with project stakeholders if blocking progress

---

## Setup Completion Checklist

Before proceeding to Phase 1, ensure:

- [ ] Ubuntu 24.04 LTS installed and updated
- [ ] Git configured with name and email
- [ ] Node.js 20 LTS installed and verified
- [ ] Python 3.11.8 installed and verified
- [ ] PostgreSQL 15.6 running, database created
- [ ] Redis 7.2 running, connection tested
- [ ] Docker and Docker Compose installed
- [ ] VSCode installed with essential extensions
- [ ] Odoo 19 CE cloned, virtual environment created
- [ ] Odoo configuration file created
- [ ] Custom modules directory structure created
- [ ] Next.js 14 frontend project initialized
- [ ] Testing tools installed (pytest, Jest, Playwright)
- [ ] All verification tests passed
- [ ] Project workspace opened in VSCode
- [ ] Git repository initialized with .gitignore

**Estimated Total Setup Time:** 4-6 hours

---

## Next Steps

Once your development environment is ready:

1. **Read the Executive Summary** to understand project scope and objectives
2. **Review the Index** to familiarize yourself with the 15-phase roadmap
3. **Begin Phase 1: Foundation & Environment Setup**
   - Open `Phase_01_Foundation_Environment_Setup.md`
   - Follow the 10 milestones sequentially
   - Validate each milestone before proceeding

**Remember:**
- Take breaks during long compilation or installation processes
- Document any deviations from this guide
- Keep a development journal of issues and solutions
- Commit your work frequently to Git

---

**Document Version:** 1.0
**Last Updated:** February 9, 2026
**Author:** Smart Distribution Implementation Team

**Good luck with the implementation!**
