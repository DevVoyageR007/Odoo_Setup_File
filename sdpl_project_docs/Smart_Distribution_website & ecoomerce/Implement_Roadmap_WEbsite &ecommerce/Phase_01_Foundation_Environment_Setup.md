# Phase 1: Foundation & Environment Setup

**Duration:** Week 1 (5 days, 40 hours)
**Target Completion:** End of Week 1

---

## Phase Overview

### Objective

Establish a fully functional local development environment for Smart Distribution E-Commerce project, including Linux system configuration, installation of all required software (Node.js, Python, PostgreSQL, Redis, Odoo 19 CE, Docker), project scaffolding for both backend and frontend, and setup of development tools for efficient coding, testing, and version control.

### Key Deliverables

- [ ] Linux development environment fully configured
- [ ] PostgreSQL 15.6 and Redis 7.2 running
- [ ] Odoo 19 CE installed with custom modules directory
- [ ] Next.js 14 frontend project initialized
- [ ] Docker environment configured
- [ ] Git repository with proper structure
- [ ] Development tools (VSCode, Postman, testing frameworks) configured
- [ ] All services verified and functional

### Success Criteria

- Odoo starts without errors and loads successfully
- PostgreSQL and Redis services running stably
- Next.js dev server runs with hot reload
- Docker can build and run containers
- Git repository initialized with proper .gitignore
- All verification tests pass

---

## Prerequisites

### Before Starting This Phase

- [ ] Hardware meets minimum requirements (16GB RAM, 4+ cores CPU, 256GB SSD)
- [ ] Ubuntu 24.04 LTS installed or accessible
- [ ] Stable internet connection for downloads
- [ ] Administrator/sudo access to the system
- [ ] Developer Preparation Guide reviewed

### Required Access

- GitHub account for version control
- Terminal access (bash/zsh)
- Text editor (for config files)

---

## Milestones

### Milestone 1.1: Linux System Configuration & Essential Tools

**Objective:** Configure Ubuntu Linux system and install essential build tools, utilities, and system libraries required for development.

**Tasks:**

1. Update system packages and upgrade all installed packages
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

2. Install essential build tools
   ```bash
   sudo apt install -y build-essential curl wget git vim software-properties-common
   ```

3. Install system utilities for monitoring and debugging
   ```bash
   sudo apt install -y htop tree net-tools dnsutils
   ```

4. Install libraries required for Odoo compilation
   ```bash
   sudo apt install -y libsasl2-dev python3-dev libldap2-dev libssl-dev
   sudo apt install -y libxml2-dev libxslt1-dev libjpeg-dev libpq-dev
   ```

5. Configure system locale and timezone
   ```bash
   sudo locale-gen en_US.UTF-8
   sudo timedatectl set-timezone Asia/Dhaka
   ```

6. Increase file watch limit for development (Odoo and Next.js)
   ```bash
   echo "fs.inotify.max_user_watches=524288" | sudo tee -a /etc/sysctl.conf
   sudo sysctl -p
   ```

7. Configure firewall (UFW) for development ports
   ```bash
   sudo ufw allow 8069/tcp  # Odoo
   sudo ufw allow 3000/tcp  # Next.js
   sudo ufw allow 5432/tcp  # PostgreSQL
   sudo ufw allow 6379/tcp  # Redis
   sudo ufw enable
   ```

8. Install fonts for PDF generation (Odoo reports)
   ```bash
   sudo apt install -y fonts-liberation fonts-dejavu-core
   ```

9. Verify system resources
   ```bash
   free -h  # Check RAM
   df -h    # Check disk space
   nproc    # Check CPU cores
   ```

10. Create project directory structure
    ```bash
    mkdir -p ~/projects/smart_distribution/{config,logs,backups}
    ```

**Technologies Used:**
- Ubuntu 24.04 LTS
- APT package manager
- Bash shell

**Time Estimate:** 2 hours

**Success Criteria:**
- All packages installed without errors
- System resources adequate (16GB RAM, 100GB+ free disk)
- Firewall configured and active
- Project directory structure created

**Validation Steps:**
```bash
# Verify build tools
gcc --version
make --version
git --version

# Verify system resources
free -h | grep "Mem:"
df -h | grep "/dev"

# Verify firewall
sudo ufw status

# Verify project structure
tree -L 2 ~/projects/smart_distribution
```

**Troubleshooting Tips:**
- If `apt update` fails, check `/etc/apt/sources.list` for correct repository URLs
- If disk space is low, clean up with `sudo apt autoremove` and `sudo apt clean`
- If UFW conflicts with existing firewall, disable conflicting service first

---

### Milestone 1.2: Git Installation & Configuration

**Objective:** Install Git version control system and configure it for the Smart Distribution project with proper user settings and repository structure.

**Tasks:**

1. Install Git from official repository
   ```bash
   sudo apt install -y git
   ```

2. Verify Git installation
   ```bash
   git --version  # Should show 2.40+
   ```

3. Configure Git user information
   ```bash
   git config --global user.name "Your Full Name"
   git config --global user.email "your.email@example.com"
   ```

4. Configure Git editor (VSCode)
   ```bash
   git config --global core.editor "code --wait"
   ```

5. Configure Git to use main as default branch
   ```bash
   git config --global init.defaultBranch main
   ```

6. Configure Git line endings for cross-platform compatibility
   ```bash
   git config --global core.autocrlf input
   ```

7. Enable Git credential caching (1 hour)
   ```bash
   git config --global credential.helper 'cache --timeout=3600'
   ```

8. Configure Git aliases for productivity
   ```bash
   git config --global alias.st status
   git config --global alias.co checkout
   git config --global alias.br branch
   git config --global alias.ci commit
   git config --global alias.lg "log --oneline --graph --all --decorate"
   ```

9. Initialize Git repository for the project
   ```bash
   cd ~/projects/smart_distribution
   git init
   ```

10. Create comprehensive .gitignore file
    ```bash
    cat > ~/projects/smart_distribution/.gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
*.egg
*.egg-info/
dist/
build/
.pytest_cache/
.coverage
htmlcov/
.tox/

# Odoo specific
odoo/filestore/
odoo/sessions/
*.log
*.pid

# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.pnpm-debug.log*
.next/
out/
build/
dist/

# Environment variables
.env
.env*.local
.env.production

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Database
*.sql
*.db
*.sqlite3
postgresql/

# Backups
backups/
*.backup
*.bak

# Logs
logs/
*.log

# Secrets
*.pem
*.key
secrets/
credentials/

# Temporary files
tmp/
temp/
*.tmp

# Coverage reports
coverage/
.nyc_output/

# Documentation builds
docs/_build/
EOF
    ```

**Technologies Used:**
- Git 2.40+

**Time Estimate:** 1 hour

**Success Criteria:**
- Git installed and version verified
- Global Git configuration complete
- Repository initialized in project directory
- .gitignore file created and comprehensive

**Validation Steps:**
```bash
# Verify Git installation
git --version

# Verify Git configuration
git config --list --global

# Verify repository initialization
cd ~/projects/smart_distribution
git status

# Test Git with initial commit
git add .gitignore
git commit -m "Initial commit: Add .gitignore"
git log
```

**Troubleshooting Tips:**
- If Git commands fail, ensure Git is in PATH: `which git`
- If user.name or user.email not set, Git will fail on first commit
- If .gitignore not working, ensure file is in repository root

---

### Milestone 1.3: Node.js & npm Installation via nvm

**Objective:** Install Node.js 20 LTS using Node Version Manager (nvm) for flexible version management and configure npm for the project.

**Tasks:**

1. Install nvm (Node Version Manager)
   ```bash
   curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash
   ```

2. Load nvm into current shell session
   ```bash
   export NVM_DIR="$HOME/.nvm"
   [ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
   [ -s "$NVM_DIR/bash_completion" ] && \. "$NVM_DIR/bash_completion"
   ```

3. Verify nvm installation
   ```bash
   nvm --version
   ```

4. Install Node.js 20 LTS
   ```bash
   nvm install 20
   ```

5. Set Node.js 20 as default version
   ```bash
   nvm alias default 20
   nvm use default
   ```

6. Verify Node.js and npm installation
   ```bash
   node --version  # Should show v20.x.x
   npm --version   # Should show 10.x.x
   ```

7. Update npm to latest version
   ```bash
   npm install -g npm@latest
   ```

8. Configure npm to avoid permission issues
   ```bash
   mkdir -p ~/.npm-global
   npm config set prefix '~/.npm-global'
   echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.bashrc
   source ~/.bashrc
   ```

9. Install essential global npm packages
   ```bash
   npm install -g yarn
   npm install -g pnpm
   npm install -g lighthouse
   npm install -g npm-check-updates
   ```

10. Verify npm global packages
    ```bash
    npm list -g --depth=0
    ```

**Technologies Used:**
- nvm 0.39.7
- Node.js 20 LTS
- npm 10.x

**Time Estimate:** 1.5 hours

**Success Criteria:**
- nvm installed and functional
- Node.js 20 LTS installed and set as default
- npm updated to latest version
- Global npm packages installed without errors

**Validation Steps:**
```bash
# Verify nvm
nvm --version
nvm list

# Verify Node.js and npm
node --version
npm --version

# Verify global packages
yarn --version
lighthouse --version

# Test npm by creating a test package
mkdir ~/test-npm && cd ~/test-npm
npm init -y
npm install lodash
node -e "const _ = require('lodash'); console.log(_.VERSION);"
cd ~ && rm -rf ~/test-npm
```

**Troubleshooting Tips:**
- If nvm command not found, reload shell: `source ~/.bashrc`
- If npm permission errors, ensure ~/.npm-global is in PATH
- If Node.js version incorrect, run `nvm use 20`
- If global package installation fails, check npm prefix: `npm config get prefix`

---

### Milestone 1.4: Python 3.11 Installation via pyenv

**Objective:** Install Python 3.11.8 using pyenv for version management and configure it for Odoo development.

**Tasks:**

1. Install pyenv dependencies
   ```bash
   sudo apt install -y make build-essential libssl-dev zlib1g-dev \
   libbz2-dev libreadline-dev libsqlite3-dev wget curl llvm \
   libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev \
   libffi-dev liblzma-dev
   ```

2. Install pyenv via installer script
   ```bash
   curl https://pyenv.run | bash
   ```

3. Configure shell for pyenv
   ```bash
   echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
   echo 'export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
   echo 'eval "$(pyenv init --path)"' >> ~/.bashrc
   echo 'eval "$(pyenv init -)"' >> ~/.bashrc
   source ~/.bashrc
   ```

4. Verify pyenv installation
   ```bash
   pyenv --version
   ```

5. Install Python 3.11.8
   ```bash
   pyenv install 3.11.8
   ```

6. Set Python 3.11.8 as global default
   ```bash
   pyenv global 3.11.8
   ```

7. Verify Python installation
   ```bash
   python --version  # Should show Python 3.11.8
   python3 --version
   ```

8. Upgrade pip to latest version
   ```bash
   pip install --upgrade pip setuptools wheel
   ```

9. Verify pip installation
   ```bash
   pip --version  # Should show pip 24.x
   ```

10. Install essential Python development tools
    ```bash
    pip install virtualenv black flake8 pylint ipython
    ```

**Technologies Used:**
- pyenv 2.3+
- Python 3.11.8
- pip 24.x

**Time Estimate:** 2 hours (Python compilation takes time)

**Success Criteria:**
- pyenv installed and functional
- Python 3.11.8 compiled and installed
- Python 3.11.8 set as global default
- pip upgraded and development tools installed

**Validation Steps:**
```bash
# Verify pyenv
pyenv --version
pyenv versions

# Verify Python
python --version
which python

# Verify pip
pip --version
pip list

# Test Python installation
python -c "import sys; print(f'Python {sys.version}')"
python -c "import ssl; print('SSL support: OK')"
python -c "import zlib; print('zlib support: OK')"

# Test pip by installing and importing a package
pip install requests
python -c "import requests; print(f'requests {requests.__version__}')"
```

**Troubleshooting Tips:**
- If Python compilation fails, ensure all dependencies installed
- If pyenv command not found, reload shell: `source ~/.bashrc`
- If Python version incorrect, run `pyenv global 3.11.8`
- If SSL certificate errors during compilation, install `ca-certificates` package
- Python 3.11.8 compilation may take 10-20 minutes on slower systems

---

### Milestone 1.5: PostgreSQL 15.6 Installation & Configuration

**Objective:** Install PostgreSQL 15.6 database server, create database and user for Odoo, and configure for optimal development performance.

**Tasks:**

1. Add PostgreSQL APT repository
   ```bash
   sudo sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'
   wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -
   ```

2. Update package lists and install PostgreSQL 15
   ```bash
   sudo apt update
   sudo apt install -y postgresql-15 postgresql-contrib-15 postgresql-client-15
   ```

3. Start and enable PostgreSQL service
   ```bash
   sudo systemctl start postgresql
   sudo systemctl enable postgresql
   ```

4. Verify PostgreSQL installation and service status
   ```bash
   sudo systemctl status postgresql
   psql --version  # Should show PostgreSQL 15.6
   ```

5. Create PostgreSQL user for Odoo
   ```bash
   sudo -u postgres createuser -s -P odoo
   # Enter password: odoo (or your preferred password)
   ```

6. Create database for Smart Distribution
   ```bash
   sudo -u postgres createdb -O odoo -E UTF8 -T template0 smart_distribution
   ```

7. Grant necessary privileges
   ```bash
   sudo -u postgres psql -c "ALTER USER odoo CREATEDB;"
   ```

8. Configure PostgreSQL for development (pg_hba.conf)
   ```bash
   sudo nano /etc/postgresql/15/main/pg_hba.conf
   # Add or modify this line:
   # local   all             all                                     md5
   # host    all             all             127.0.0.1/32            md5
   ```

9. Configure PostgreSQL performance settings (postgresql.conf)
   ```bash
   sudo nano /etc/postgresql/15/main/postgresql.conf
   # Recommended settings for 16GB RAM system:
   # shared_buffers = 4GB
   # effective_cache_size = 12GB
   # maintenance_work_mem = 1GB
   # checkpoint_completion_target = 0.9
   # wal_buffers = 16MB
   # default_statistics_target = 100
   # random_page_cost = 1.1
   # effective_io_concurrency = 200
   # work_mem = 64MB
   ```

10. Restart PostgreSQL to apply configuration changes
    ```bash
    sudo systemctl restart postgresql
    ```

11. Test PostgreSQL connection
    ```bash
    psql -U odoo -d smart_distribution -h localhost -c "SELECT version();"
    ```

12. Create initial schema version tracking table
    ```bash
    psql -U odoo -d smart_distribution -h localhost << EOF
CREATE TABLE IF NOT EXISTS schema_version (
    id SERIAL PRIMARY KEY,
    version VARCHAR(50) NOT NULL,
    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO schema_version (version) VALUES ('0.0.1-initial');
EOF
    ```

**Technologies Used:**
- PostgreSQL 15.6
- psql client

**Time Estimate:** 1.5 hours

**Success Criteria:**
- PostgreSQL 15.6 installed and running
- Database `smart_distribution` created with UTF8 encoding
- User `odoo` created with superuser privileges
- Connection successful from localhost
- Performance tuning applied

**Validation Steps:**
```bash
# Verify PostgreSQL service
sudo systemctl status postgresql | grep "active (running)"

# Verify PostgreSQL version
psql --version

# Test connection and list databases
psql -U odoo -d postgres -h localhost -c "\l"

# Test connection to smart_distribution database
psql -U odoo -d smart_distribution -h localhost -c "\dt"

# Verify configuration
psql -U odoo -d postgres -h localhost -c "SHOW shared_buffers;"
psql -U odoo -d postgres -h localhost -c "SHOW effective_cache_size;"

# Test create table (and drop it)
psql -U odoo -d smart_distribution -h localhost << EOF
CREATE TABLE test_table (id SERIAL PRIMARY KEY, name VARCHAR(100));
INSERT INTO test_table (name) VALUES ('Test');
SELECT * FROM test_table;
DROP TABLE test_table;
EOF
```

**Troubleshooting Tips:**
- If PostgreSQL fails to start, check logs: `sudo tail -f /var/log/postgresql/postgresql-15-main.log`
- If connection refused, ensure PostgreSQL listening on localhost: `sudo netstat -plunt | grep 5432`
- If authentication fails, verify pg_hba.conf settings and reload: `sudo systemctl reload postgresql`
- If performance settings too high, scale down based on available RAM
- If UTF8 encoding issues, ensure locale is set: `locale -a | grep en_US`

---

### Milestone 1.6: Redis 7.2 Installation & Configuration

**Objective:** Install Redis 7.2 in-memory data store for session management and API caching, and configure it for optimal performance.

**Tasks:**

1. Add Redis APT repository
   ```bash
   curl -fsSL https://packages.redis.io/gpg | sudo gpg --dearmor -o /usr/share/keyrings/redis-archive-keyring.gpg
   echo "deb [signed-by=/usr/share/keyrings/redis-archive-keyring.gpg] https://packages.redis.io/deb $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/redis.list
   ```

2. Update package lists and install Redis
   ```bash
   sudo apt update
   sudo apt install -y redis
   ```

3. Start and enable Redis service
   ```bash
   sudo systemctl start redis-server
   sudo systemctl enable redis-server
   ```

4. Verify Redis installation and service status
   ```bash
   sudo systemctl status redis-server
   redis-server --version  # Should show Redis v=7.2.x
   ```

5. Test Redis connection
   ```bash
   redis-cli ping  # Should return PONG
   ```

6. Configure Redis for development (redis.conf)
   ```bash
   sudo nano /etc/redis/redis.conf
   # Recommended settings:
   # bind 127.0.0.1
   # protected-mode yes
   # port 6379
   # maxmemory 2gb
   # maxmemory-policy allkeys-lru
   # save 900 1
   # save 300 10
   # save 60 10000
   ```

7. Restart Redis to apply configuration
   ```bash
   sudo systemctl restart redis-server
   ```

8. Configure Redis for session storage (separate database)
   ```bash
   redis-cli CONFIG SET databases 16
   ```

9. Test Redis operations
   ```bash
   redis-cli SET test_key "Hello Smart Distribution"
   redis-cli GET test_key
   redis-cli DEL test_key
   ```

10. Install Redis Python client for Odoo
    ```bash
    pip install redis hiredis
    ```

11. Test Redis from Python
    ```bash
    python << EOF
import redis
r = redis.Redis(host='localhost', port=6379, db=0)
r.set('test', 'connection successful')
print(r.get('test').decode('utf-8'))
r.delete('test')
print("Redis Python client: OK")
EOF
    ```

**Technologies Used:**
- Redis 7.2
- redis-cli
- redis-py (Python client)

**Time Estimate:** 1 hour

**Success Criteria:**
- Redis 7.2 installed and running
- Redis accessible via localhost:6379
- Redis Python client installed and functional
- Basic operations (SET/GET/DEL) working

**Validation Steps:**
```bash
# Verify Redis service
sudo systemctl status redis-server | grep "active (running)"

# Verify Redis version
redis-server --version

# Test Redis CLI
redis-cli ping
redis-cli INFO server | grep redis_version

# Test Redis performance
redis-cli --intrinsic-latency 100

# Test multiple databases
redis-cli -n 0 SET key0 "db0"
redis-cli -n 1 SET key1 "db1"
redis-cli -n 0 GET key0
redis-cli -n 1 GET key1
redis-cli -n 0 DEL key0
redis-cli -n 1 DEL key1

# Monitor Redis commands (run in separate terminal, Ctrl+C to stop)
redis-cli MONITOR
```

**Troubleshooting Tips:**
- If Redis fails to start, check logs: `sudo tail -f /var/log/redis/redis-server.log`
- If connection refused, verify Redis listening: `sudo netstat -plunt | grep 6379`
- If Python client import fails, reinstall: `pip install --force-reinstall redis`
- If memory issues, reduce maxmemory in redis.conf
- If persistence issues, check disk space and permissions on `/var/lib/redis`

---

### Milestone 1.7: Odoo 19 CE Installation & Configuration

**Objective:** Clone Odoo 19 Community Edition source code, create Python virtual environment, install dependencies, and configure Odoo for Smart Distribution project.

**Tasks:**

1. Navigate to project directory
   ```bash
   cd ~/projects/smart_distribution
   ```

2. Clone Odoo 19 CE from GitHub
   ```bash
   git clone https://github.com/odoo/odoo.git --depth 1 --branch 19.0 --single-branch odoo
   ```

3. Verify Odoo version
   ```bash
   cd odoo
   git branch
   cat odoo/__init__.py | grep "version_info"
   ```

4. Create Python virtual environment for Odoo
   ```bash
   python -m venv venv
   ```

5. Activate virtual environment
   ```bash
   source venv/bin/activate
   ```

6. Upgrade pip, setuptools, and wheel
   ```bash
   pip install --upgrade pip setuptools wheel
   ```

7. Install Odoo Python dependencies
   ```bash
   pip install -r requirements.txt
   ```

8. Install additional development dependencies
   ```bash
   pip install black flake8 pytest pytest-odoo ipython watchdog
   ```

9. Install wkhtmltopdf for PDF generation
   ```bash
   wget https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-2/wkhtmltox_0.12.6.1-2.jammy_amd64.deb
   sudo apt install -y ./wkhtmltox_0.12.6.1-2.jammy_amd64.deb
   rm wkhtmltox_0.12.6.1-2.jammy_amd64.deb
   ```

10. Create custom modules directory
    ```bash
    mkdir -p ~/projects/smart_distribution/custom_modules
    ```

11. Create Odoo configuration file
    ```bash
    mkdir -p ~/projects/smart_distribution/config
    cat > ~/projects/smart_distribution/config/odoo.conf << EOF
[options]
; Basic Configuration
admin_passwd = admin123
db_host = localhost
db_port = 5432
db_user = odoo
db_password = odoo
db_name = smart_distribution
db_sslmode = prefer

; Server Configuration
http_port = 8069
http_interface = 0.0.0.0
proxy_mode = False
workers = 2
max_cron_threads = 1

; Logging
logfile = /home/$(whoami)/projects/smart_distribution/logs/odoo.log
log_level = info
log_handler = :INFO

; Custom Modules
addons_path = /home/$(whoami)/projects/smart_distribution/odoo/addons,/home/$(whoami)/projects/smart_distribution/custom_modules

; Performance
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 8192
limit_time_cpu = 600
limit_time_real = 1200
limit_time_real_cron = 300

; Session & Cache
session_store = redis
redis_host = localhost
redis_port = 6379
redis_dbindex = 1
redis_pass = False

; File Storage
data_dir = /home/$(whoami)/projects/smart_distribution/odoo/filestore

; Development
dev_mode = reload,qweb,werkzeug,xml
EOF
    ```

12. Create logs directory
    ```bash
    mkdir -p ~/projects/smart_distribution/logs
    ```

13. Test Odoo startup (initialization mode)
    ```bash
    cd ~/projects/smart_distribution/odoo
    source venv/bin/activate
    ./odoo-bin -c ../config/odoo.conf --stop-after-init
    deactivate
    ```

14. Verify Odoo configuration
    ```bash
    ./odoo-bin -c ../config/odoo.conf --version
    ```

**Technologies Used:**
- Odoo 19 Community Edition
- Python 3.11.8 virtual environment
- wkhtmltopdf 0.12.6

**Time Estimate:** 3 hours (including dependency installation)

**Success Criteria:**
- Odoo 19 CE source code cloned successfully
- Virtual environment created and dependencies installed
- odoo.conf configuration file created
- Odoo starts in initialization mode without errors
- wkhtmltopdf installed for PDF generation

**Validation Steps:**
```bash
# Verify Odoo directory structure
cd ~/projects/smart_distribution
tree -L 2 -I 'venv|node_modules'

# Verify Python virtual environment
source odoo/venv/bin/activate
python --version
pip list | grep -i odoo
deactivate

# Verify Odoo binary
cd odoo
./odoo-bin --version

# Verify wkhtmltopdf
wkhtmltopdf --version

# Test Odoo initialization (should create database structure)
source venv/bin/activate
./odoo-bin -c ../config/odoo.conf -d smart_distribution --stop-after-init --init base
deactivate

# Verify database was initialized
psql -U odoo -d smart_distribution -h localhost -c "\dt" | head -20

# Check Odoo logs
tail -n 50 ~/projects/smart_distribution/logs/odoo.log
```

**Troubleshooting Tips:**
- If Git clone fails, check network connection or use HTTPS instead of SSH
- If pip install fails with compilation errors, ensure all system dependencies installed (Milestone 1.1)
- If PostgreSQL connection fails, verify credentials in odoo.conf match database user
- If Redis connection fails, ensure Redis service running and accessible
- If wkhtmltopdf not found, add to PATH or specify path in odoo.conf
- If "ModuleNotFoundError" during startup, activate venv before running odoo-bin
- If port 8069 already in use, change http_port in odoo.conf

---

### Milestone 1.8: Next.js 14 Frontend Project Initialization

**Objective:** Create Next.js 14 frontend project with TypeScript, TailwindCSS, and essential dependencies for the Smart Distribution e-commerce website.

**Tasks:**

1. Navigate to project directory
   ```bash
   cd ~/projects/smart_distribution
   ```

2. Create Next.js 14 project with TypeScript and App Router
   ```bash
   npx create-next-app@14 frontend --typescript --tailwind --app --src-dir --import-alias "@/*"
   ```

3. Navigate to frontend directory
   ```bash
   cd frontend
   ```

4. Install state management and data fetching libraries
   ```bash
   npm install zustand @tanstack/react-query axios
   ```

5. Install form handling and validation libraries
   ```bash
   npm install react-hook-form zod @hookform/resolvers
   ```

6. Install UI component library (shadcn/ui)
   ```bash
   npx shadcn-ui@latest init
   # Configuration:
   # - TypeScript: Yes
   # - Style: Default
   # - Base color: Slate
   # - CSS variables: Yes
   # - Tailwind config: Yes
   # - Components directory: @/components
   # - Utilities: @/lib/utils
   ```

7. Install essential shadcn/ui components
   ```bash
   npx shadcn-ui@latest add button input card dropdown-menu dialog toast
   npx shadcn-ui@latest add select label textarea checkbox radio-group
   npx shadcn-ui@latest add alert badge separator skeleton
   ```

8. Install additional dependencies
   ```bash
   npm install next-auth@beta clsx tailwind-merge class-variance-authority
   npm install date-fns lucide-react
   ```

9. Install development dependencies
   ```bash
   npm install -D @types/node @types/react @types/react-dom
   npm install -D eslint-config-prettier prettier prettier-plugin-tailwindcss
   ```

10. Create environment variables file
    ```bash
    cat > .env.local << EOF
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8069/api
NEXT_PUBLIC_SITE_URL=http://localhost:3000

# NextAuth Configuration
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-secret-key-change-in-production-min-32-chars

# Feature Flags
NEXT_PUBLIC_ENABLE_PWA=true
NEXT_PUBLIC_ENABLE_ANALYTICS=false
EOF
    ```

11. Create .env.example template
    ```bash
    cat > .env.example << EOF
# API Configuration
NEXT_PUBLIC_API_URL=
NEXT_PUBLIC_SITE_URL=

# NextAuth Configuration
NEXTAUTH_URL=
NEXTAUTH_SECRET=

# Feature Flags
NEXT_PUBLIC_ENABLE_PWA=
NEXT_PUBLIC_ENABLE_ANALYTICS=
EOF
    ```

12. Create Prettier configuration
    ```bash
    cat > .prettierrc << EOF
{
  "semi": true,
  "trailingComma": "es5",
  "singleQuote": true,
  "printWidth": 100,
  "tabWidth": 2,
  "useTabs": false,
  "plugins": ["prettier-plugin-tailwindcss"]
}
EOF
    ```

13. Update next.config.js with optimizations
    ```bash
    cat > next.config.js << 'EOF'
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  images: {
    remotePatterns: [
      {
        protocol: 'http',
        hostname: 'localhost',
        port: '8069',
        pathname: '/web/image/**',
      },
    ],
  },
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8069/api/:path*',
      },
    ];
  },
};

module.exports = nextConfig;
EOF
    ```

14. Create basic directory structure
    ```bash
    mkdir -p src/app/api
    mkdir -p src/components/layout
    mkdir -p src/components/ui
    mkdir -p src/lib
    mkdir -p src/hooks
    mkdir -p src/stores
    mkdir -p src/types
    mkdir -p src/utils
    mkdir -p public/images
    mkdir -p public/icons
    ```

15. Test Next.js development server
    ```bash
    npm run dev
    # Should start on http://localhost:3000
    # Press Ctrl+C to stop
    ```

**Technologies Used:**
- Next.js 14
- React 18
- TypeScript 5
- TailwindCSS 3
- shadcn/ui
- Zustand (state management)
- React Query (data fetching)
- React Hook Form + Zod (forms & validation)

**Time Estimate:** 2 hours

**Success Criteria:**
- Next.js 14 project created with TypeScript and App Router
- All dependencies installed without errors
- shadcn/ui configured and components installed
- Environment variables configured
- Development server starts successfully
- Hot Module Replacement (HMR) working

**Validation Steps:**
```bash
# Verify Next.js project structure
cd ~/projects/smart_distribution/frontend
tree -L 2 -I 'node_modules'

# Verify dependencies
npm list --depth=0

# Verify environment variables
cat .env.local

# Test development server
npm run dev &
sleep 10
curl http://localhost:3000 | head -20
kill %1

# Verify TypeScript configuration
npx tsc --showConfig

# Test build (optional, takes time)
npm run build

# Verify build output
ls -la .next

# Check for linting errors
npm run lint
```

**Troubleshooting Tips:**
- If create-next-app fails, ensure Node.js 20 is active: `node --version`
- If npm install fails, try clearing cache: `npm cache clean --force`
- If port 3000 already in use, kill process: `sudo lsof -ti:3000 | xargs kill -9`
- If shadcn-ui init fails, manually create components.json
- If TypeScript errors, ensure @types packages installed
- If HMR not working, check file watcher limits (Milestone 1.1, Task 6)

---

### Milestone 1.9: Docker Environment Setup

**Objective:** Install Docker and Docker Compose, create Dockerfiles for Odoo and Next.js, and configure docker-compose for local development.

**Tasks:**

1. Verify Docker installation (should be done in Developer Preparation)
   ```bash
   docker --version
   docker compose version
   ```

2. Test Docker functionality
   ```bash
   docker run hello-world
   ```

3. Create Dockerfile for Odoo backend
   ```bash
   cd ~/projects/smart_distribution
   cat > Dockerfile.odoo << 'EOF'
FROM python:3.11-slim-bookworm

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    DEBIAN_FRONTEND=noninteractive

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    postgresql-client \
    libpq-dev \
    libxml2-dev \
    libxslt1-dev \
    libldap2-dev \
    libsasl2-dev \
    libssl-dev \
    libjpeg-dev \
    zlib1g-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    fonts-liberation \
    && rm -rf /var/lib/apt/lists/*

# Create Odoo user
RUN useradd -ms /bin/bash odoo

# Set working directory
WORKDIR /opt/odoo

# Copy requirements and install Python dependencies
COPY odoo/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy Odoo source code
COPY --chown=odoo:odoo odoo/ .

# Copy custom modules
COPY --chown=odoo:odoo custom_modules/ /opt/custom_modules/

# Copy configuration
COPY --chown=odoo:odoo config/odoo.conf /etc/odoo/odoo.conf

# Create directories
RUN mkdir -p /var/log/odoo /var/lib/odoo && \
    chown -R odoo:odoo /var/log/odoo /var/lib/odoo

# Switch to odoo user
USER odoo

# Expose port
EXPOSE 8069

# Start Odoo
CMD ["python", "odoo-bin", "-c", "/etc/odoo/odoo.conf"]
EOF
    ```

4. Create Dockerfile for Next.js frontend
   ```bash
   cat > frontend/Dockerfile << 'EOF'
FROM node:20-alpine AS base

# Install dependencies only when needed
FROM base AS deps
RUN apk add --no-cache libc6-compat
WORKDIR /app

COPY package*.json ./
RUN npm ci

# Rebuild the source code only when needed
FROM base AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .

# Build Next.js
RUN npm run build

# Production image, copy all files and run next
FROM base AS runner
WORKDIR /app

ENV NODE_ENV=production

RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs

COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs

EXPOSE 3000

ENV PORT=3000
ENV HOSTNAME="0.0.0.0"

CMD ["node", "server.js"]
EOF
    ```

5. Create docker-compose.yml for local development
   ```bash
   cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  postgres:
    image: postgres:15.6
    container_name: sd_postgres
    environment:
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: odoo
      POSTGRES_DB: smart_distribution
      POSTGRES_HOST_AUTH_METHOD: md5
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - smart_distribution_network
    restart: unless-stopped

  redis:
    image: redis:7.2-alpine
    container_name: sd_redis
    command: redis-server --maxmemory 2gb --maxmemory-policy allkeys-lru
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    networks:
      - smart_distribution_network
    restart: unless-stopped

  odoo:
    build:
      context: .
      dockerfile: Dockerfile.odoo
    container_name: sd_odoo
    depends_on:
      - postgres
      - redis
    ports:
      - "8069:8069"
    volumes:
      - ./custom_modules:/opt/custom_modules
      - ./config:/etc/odoo
      - ./logs:/var/log/odoo
      - odoo_filestore:/var/lib/odoo
    environment:
      - HOST=postgres
      - USER=odoo
      - PASSWORD=odoo
    networks:
      - smart_distribution_network
    restart: unless-stopped

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: sd_frontend
    depends_on:
      - odoo
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://odoo:8069/api
      - NEXT_PUBLIC_SITE_URL=http://localhost:3000
    networks:
      - smart_distribution_network
    restart: unless-stopped

networks:
  smart_distribution_network:
    driver: bridge

volumes:
  postgres_data:
  redis_data:
  odoo_filestore:
EOF
    ```

6. Create .dockerignore files
   ```bash
   cat > .dockerignore << 'EOF'
.git
.gitignore
*.md
.vscode
.idea
__pycache__
*.pyc
*.log
venv/
env/
*.egg-info
.pytest_cache
.coverage
htmlcov/
EOF

   cat > frontend/.dockerignore << 'EOF'
.git
.gitignore
*.md
.vscode
.idea
node_modules
.next
out
.env*.local
npm-debug.log*
yarn-debug.log*
.DS_Store
EOF
    ```

7. Test Docker Compose configuration
   ```bash
   docker compose config
   ```

8. Build Docker images (optional for now, used in deployment)
   ```bash
   # docker compose build  # Uncomment to test build
   ```

9. Create docker-compose.dev.yml for development overrides
   ```bash
   cat > docker-compose.dev.yml << 'EOF'
version: '3.8'

services:
  odoo:
    command: python odoo-bin -c /etc/odoo/odoo.conf --dev=all
    volumes:
      - ./odoo:/opt/odoo
      - ./custom_modules:/opt/custom_modules
    environment:
      - LOG_LEVEL=debug

  frontend:
    command: npm run dev
    volumes:
      - ./frontend:/app
      - /app/node_modules
    environment:
      - NODE_ENV=development
EOF
    ```

10. Create helper scripts for Docker commands
    ```bash
    cat > docker-dev.sh << 'EOF'
#!/bin/bash
# Helper script for Docker development commands

case "$1" in
  up)
    docker compose up -d
    ;;
  down)
    docker compose down
    ;;
  restart)
    docker compose restart
    ;;
  logs)
    docker compose logs -f ${2:-}
    ;;
  build)
    docker compose build ${2:-}
    ;;
  shell-odoo)
    docker exec -it sd_odoo bash
    ;;
  shell-frontend)
    docker exec -it sd_frontend sh
    ;;
  psql)
    docker exec -it sd_postgres psql -U odoo -d smart_distribution
    ;;
  redis-cli)
    docker exec -it sd_redis redis-cli
    ;;
  *)
    echo "Usage: $0 {up|down|restart|logs|build|shell-odoo|shell-frontend|psql|redis-cli}"
    exit 1
    ;;
esac
EOF

    chmod +x docker-dev.sh
    ```

**Technologies Used:**
- Docker 24.x
- Docker Compose 2.x
- Multi-stage Dockerfile builds

**Time Estimate:** 2 hours

**Success Criteria:**
- Docker and Docker Compose installed and functional
- Dockerfiles created for Odoo and Next.js
- docker-compose.yml configured with all services
- Docker Compose configuration validated
- Helper scripts created for common commands

**Validation Steps:**
```bash
# Verify Docker
docker --version
docker compose version
docker ps

# Verify Docker Compose configuration
cd ~/projects/smart_distribution
docker compose config

# Test Docker images (pull base images)
docker pull python:3.11-slim-bookworm
docker pull node:20-alpine
docker pull postgres:15.6
docker pull redis:7.2-alpine

# List Docker images
docker images

# Test helper script
./docker-dev.sh
```

**Troubleshooting Tips:**
- If Docker permission denied, ensure user in docker group and relogin
- If Docker Compose config invalid, check YAML indentation
- If build fails, check Dockerfile syntax and base image availability
- If ports conflict, change port mappings in docker-compose.yml
- If volumes not persisting, check Docker volume permissions
- For production deployment, use docker-compose.yml without dev overrides

**Note:** Docker containers will be fully utilized in Phase 14 (Deployment). For local development in Phases 1-13, native installation is preferred for faster iteration.

---

### Milestone 1.10: Development Tools & VSCode Configuration

**Objective:** Install and configure VSCode with essential extensions, set up Postman for API testing, configure linting and formatting tools, and create a productive development workspace.

**Tasks:**

1. Verify VSCode installation
   ```bash
   code --version
   ```

2. Install essential VSCode extensions via CLI
   ```bash
   code --install-extension ms-python.python
   code --install-extension ms-python.vscode-pylance
   code --install-extension ms-python.black-formatter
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
   code --install-extension streetsidesoftware.code-spell-checker
   code --install-extension ms-vscode.live-server
   ```

3. Create VSCode workspace file
   ```bash
   cd ~/projects/smart_distribution
   cat > smart-distribution.code-workspace << 'EOF'
{
  "folders": [
    {
      "path": ".",
      "name": "Smart Distribution Root"
    },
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
    "python.defaultInterpreterPath": "${workspaceFolder:Odoo Backend}/venv/bin/python",
    "python.formatting.provider": "black",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": false,
    "python.linting.flake8Enabled": true,
    "python.linting.flake8Args": ["--max-line-length=120"],
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
      "source.fixAll.eslint": true
    },
    "[python]": {
      "editor.defaultFormatter": "ms-python.black-formatter",
      "editor.formatOnSave": true,
      "editor.rulers": [120]
    },
    "[javascript]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "[typescript]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "[typescriptreact]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "[json]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "files.exclude": {
      "**/__pycache__": true,
      "**/*.pyc": true,
      "**/.pytest_cache": true,
      "**/node_modules": true,
      "**/.next": true
    },
    "search.exclude": {
      "**/node_modules": true,
      "**/venv": true,
      "**/.next": true
    },
    "files.watcherExclude": {
      "**/node_modules/**": true,
      "**/venv/**": true,
      "**/.next/**": true
    },
    "editor.minimap.enabled": true,
    "editor.suggestSelection": "first",
    "editor.tabSize": 4,
    "[javascript][typescript][typescriptreact]": {
      "editor.tabSize": 2
    },
    "terminal.integrated.defaultProfile.linux": "bash",
    "git.enableSmartCommit": true,
    "git.confirmSync": false,
    "tailwindCSS.experimental.classRegex": [
      ["cva\\(([^)]*)\\)", "[\"'`]([^\"'`]*).*?[\"'`]"]
    ]
  },
  "extensions": {
    "recommendations": [
      "ms-python.python",
      "ms-python.vscode-pylance",
      "ms-python.black-formatter",
      "dbaeumer.vscode-eslint",
      "esbenp.prettier-vscode",
      "bradlc.vscode-tailwindcss",
      "ms-azuretools.vscode-docker",
      "eamodio.gitlens",
      "dsznajder.es7-react-js-snippets"
    ]
  }
}
EOF
    ```

4. Create VSCode settings.json for user-level settings
   ```bash
   mkdir -p ~/.config/Code/User
   cat > ~/.config/Code/User/settings.json << 'EOF'
{
  "workbench.colorTheme": "Default Dark+",
  "editor.fontSize": 14,
  "editor.fontFamily": "'Fira Code', 'Droid Sans Mono', 'monospace'",
  "editor.fontLigatures": true,
  "editor.lineNumbers": "on",
  "editor.renderWhitespace": "selection",
  "editor.rulers": [80, 120],
  "files.autoSave": "afterDelay",
  "files.autoSaveDelay": 1000,
  "terminal.integrated.fontSize": 13,
  "workbench.startupEditor": "welcomePage"
}
EOF
    ```

5. Install Postman for API testing
   ```bash
   sudo snap install postman
   ```

6. Create Postman collection template (to be imported)
   ```bash
   cat > ~/projects/smart_distribution/postman_collection.json << 'EOF'
{
  "info": {
    "name": "Smart Distribution API",
    "description": "API endpoints for Smart Distribution E-Commerce",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "variable": [
    {
      "key": "base_url",
      "value": "http://localhost:8069/api",
      "type": "string"
    }
  ],
  "item": [
    {
      "name": "Health Check",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "{{base_url}}/health",
          "host": ["{{base_url}}"],
          "path": ["health"]
        }
      }
    }
  ]
}
EOF
    ```

7. Install Python linting and formatting tools globally
   ```bash
   pip install black flake8 pylint mypy
   ```

8. Create .flake8 configuration
   ```bash
   cat > ~/projects/smart_distribution/.flake8 << 'EOF'
[flake8]
max-line-length = 120
exclude = venv,.git,__pycache__,.next,node_modules
ignore = E203,W503
EOF
    ```

9. Create pyproject.toml for Black configuration
   ```bash
   cat > ~/projects/smart_distribution/pyproject.toml << 'EOF'
[tool.black]
line-length = 120
target-version = ['py311']
include = '\.pyi?$'
exclude = '''
/(
    \.git
  | \.venv
  | venv
  | node_modules
  | __pycache__
)/
'''
EOF
    ```

10. Install Chrome extensions for development
    ```bash
    # Instructions to install manually:
    echo "Install the following Chrome extensions:"
    echo "1. React Developer Tools: https://chrome.google.com/webstore/detail/react-developer-tools/fmkadmapgofadopljbjfkapdkoienihi"
    echo "2. JSON Formatter: https://chrome.google.com/webstore/detail/json-formatter/bcjindcccaagfpapjjmafapmmgkkhgoa"
    echo "3. Wappalyzer: https://chrome.google.com/webstore/detail/wappalyzer/gppongmhjkpfnbhagpmjfkannfbllamg"
    echo "4. Lighthouse: Built into Chrome DevTools"
    ```

11. Create README.md for quick reference
    ```bash
    cat > ~/projects/smart_distribution/README.md << 'EOF'
# Smart Distribution E-Commerce Platform

## Quick Start

### Start Odoo Backend
```bash
cd ~/projects/smart_distribution/odoo
source venv/bin/activate
./odoo-bin -c ../config/odoo.conf
```

### Start Next.js Frontend
```bash
cd ~/projects/smart_distribution/frontend
npm run dev
```

### Access Applications
- Odoo Backend: http://localhost:8069
- Next.js Frontend: http://localhost:3000
- PostgreSQL: localhost:5432 (user: odoo, db: smart_distribution)
- Redis: localhost:6379

### Useful Commands
```bash
# Check PostgreSQL
psql -U odoo -d smart_distribution -h localhost

# Check Redis
redis-cli ping

# View Odoo logs
tail -f ~/projects/smart_distribution/logs/odoo.log

# Run tests (backend)
cd odoo && source venv/bin/activate && pytest ../custom_modules

# Run tests (frontend)
cd frontend && npm test
```

## Project Structure
```
smart_distribution/
├── odoo/                 # Odoo 19 CE source code
├── custom_modules/       # Custom Odoo modules
├── frontend/             # Next.js 14 frontend
├── config/               # Configuration files
├── logs/                 # Application logs
├── backups/              # Database backups
└── docker-compose.yml    # Docker orchestration
```

## Documentation
See `Implement_Roadmap_WEbsite &ecommerce/` for detailed implementation roadmap.
EOF
    ```

12. Open workspace in VSCode
    ```bash
    code ~/projects/smart_distribution/smart-distribution.code-workspace
    ```

**Technologies Used:**
- Visual Studio Code
- Postman
- Black (Python formatter)
- flake8 (Python linter)
- ESLint (JavaScript linter)
- Prettier (JavaScript formatter)

**Time Estimate:** 1.5 hours

**Success Criteria:**
- VSCode installed with all essential extensions
- Workspace configuration created and functional
- Postman installed and collection template created
- Python and JavaScript linting/formatting configured
- Chrome extensions noted for manual installation
- README.md created for quick reference

**Validation Steps:**
```bash
# Verify VSCode
code --version
code --list-extensions

# Verify Postman
postman --version || snap info postman

# Verify Python tools
black --version
flake8 --version

# Test VSCode workspace
code ~/projects/smart_distribution/smart-distribution.code-workspace

# Test Python formatting
cd ~/projects/smart_distribution/odoo
source venv/bin/activate
echo "def hello_world( ):
    print( 'Hello World' )" > test_format.py
black test_format.py
cat test_format.py
rm test_format.py
deactivate

# Test flake8
echo "import os
import sys
def test():
    x=1+2
    return x" > test_lint.py
flake8 test_lint.py
rm test_lint.py
```

**Troubleshooting Tips:**
- If VSCode extensions fail to install, check internet connection and retry
- If Python tools not found, ensure virtual environment activated
- If Postman installation fails via Snap, download .deb from website
- If workspace not opening, check file path in .code-workspace file
- If formatting on save not working, reload VSCode window

---

## Phase Completion Checklist

Before proceeding to Phase 2, ensure all milestones are complete:

- [ ] Milestone 1.1: Linux system configured with essential tools
- [ ] Milestone 1.2: Git installed and configured
- [ ] Milestone 1.3: Node.js 20 LTS installed via nvm
- [ ] Milestone 1.4: Python 3.11.8 installed via pyenv
- [ ] Milestone 1.5: PostgreSQL 15.6 running and database created
- [ ] Milestone 1.6: Redis 7.2 running and accessible
- [ ] Milestone 1.7: Odoo 19 CE installed with dependencies
- [ ] Milestone 1.8: Next.js 14 project initialized
- [ ] Milestone 1.9: Docker environment configured
- [ ] Milestone 1.10: Development tools and VSCode configured

### Integration Testing

Run the following tests to verify the entire environment:

```bash
# Test 1: PostgreSQL Connection
psql -U odoo -d smart_distribution -h localhost -c "SELECT version();"

# Test 2: Redis Connection
redis-cli ping

# Test 3: Odoo Startup
cd ~/projects/smart_distribution/odoo
source venv/bin/activate
./odoo-bin -c ../config/odoo.conf --stop-after-init
deactivate

# Test 4: Next.js Dev Server
cd ~/projects/smart_distribution/frontend
npm run dev &
sleep 10
curl http://localhost:3000
kill %1

# Test 5: Docker Compose Validation
cd ~/projects/smart_distribution
docker compose config

# Test 6: Git Repository
git status
git log
```

### Documentation Updates

- [ ] README.md created in project root
- [ ] .gitignore configured and tested
- [ ] Environment variables documented in .env.example files
- [ ] VSCode workspace saved and functional

### Git Commits

Commit your Phase 1 work:

```bash
cd ~/projects/smart_distribution
git add .
git commit -m "Phase 1 Complete: Foundation & Environment Setup

- Configured Ubuntu Linux development environment
- Installed Node.js 20 LTS via nvm
- Installed Python 3.11.8 via pyenv
- Configured PostgreSQL 15.6 and Redis 7.2
- Installed Odoo 19 CE with dependencies
- Initialized Next.js 14 frontend project
- Configured Docker environment
- Set up development tools and VSCode workspace

All services verified and functional."
```

---

## Next Steps

**Proceed to Phase 2: Database Schema & Odoo Core Modules**

Phase 2 will cover:
- Designing e-commerce database schema
- Creating custom Odoo modules
- Extending Odoo models for products, orders, and customers
- Data seeding and integration testing

**Prerequisites for Phase 2:**
- All Phase 1 milestones completed
- Odoo starts successfully without errors
- PostgreSQL database accessible
- Custom modules directory ready

---

**Phase 1 Completion Time:** 40 hours (Week 1)
**Document Version:** 1.0
**Last Updated:** February 9, 2026
