# DEVELOPMENT ENVIRONMENT SETUP GUIDE
## Smart Distribution ERP Implementation
### FND-003 | Phase 1: Foundation Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | FND-003 |
| Version | 1.0 |
| Status | Final |
| Author | Senior DevOps Engineer |
| Date | February 03, 2026 |
| Reviewed By | Technical Lead |
| Approved By | Project Manager |

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Senior DevOps Engineer | Initial document creation |

---

**Distribution List**
- Development Team Lead
- Backend Developers (2)
- Frontend Developer
- QA Engineers
- DevOps Engineers

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Development Workstation Requirements](#2-development-workstation-requirements)
3. [Linux Workstation Setup (Ubuntu)](#3-linux-workstation-setup-ubuntu)
4. [Windows Workstation Setup (WSL2)](#4-windows-workstation-setup-wsl2)
5. [VS Code Installation and Configuration](#5-vs-code-installation-and-configuration)
6. [Python Environment Setup](#6-python-environment-setup)
7. [PostgreSQL Installation and Configuration](#7-postgresql-installation-and-configuration)
8. [Odoo 19 CE Installation](#8-odoo-19-ce-installation)
9. [Git and GitHub Setup](#9-git-and-github-setup)
10. [Docker and Docker Compose Setup](#10-docker-and-docker-compose-setup)
11. [Development Database Setup](#11-development-database-setup)
12. [Testing the Development Environment](#12-testing-the-development-environment)
13. [Troubleshooting Guide](#13-troubleshooting-guide)
14. [Appendices](#14-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This Development Environment Setup Guide provides comprehensive, step-by-step instructions for configuring a consistent, reproducible development environment for the Smart Distribution ERP Implementation project. The guide ensures that all team members—regardless of their primary operating system—can establish a fully functional development environment capable of supporting Odoo 19 Community Edition development, testing, and debugging activities.

The primary objectives of this document are:
- Establish standardized development environments across the entire development team
- Minimize environment-related issues and "works on my machine" problems
- Provide clear troubleshooting procedures for common setup issues
- Document configuration standards that align with production deployment practices
- Enable rapid onboarding of new team members

### 1.2 Target Audience

This guide is intended for:

| Role | Purpose |
|------|---------|
| **Development Team Lead** | Environment validation, team support, CI/CD integration |
| **Backend Developers** | Python/Odoo development environment setup |
| **Frontend Developer** | JavaScript/QWeb template development setup |
| **QA Engineers** | Testing environment configuration |
| **DevOps Engineers** | Container orchestration and deployment preparation |
| **New Team Members** | Complete onboarding environment setup |

### 1.3 Setup Approaches

This guide covers three primary development environment configurations:

| Approach | Best For | Complexity | Performance |
|----------|----------|------------|-------------|
| **Native Ubuntu 24.04** | Primary development, maximum performance | Medium | Excellent |
| **Windows 11 + WSL2** | Windows-native developers, corporate environments | Medium | Very Good |
| **Docker-Only** | Quick setup, consistent environments, CI/CD | Low | Good |

**Recommendation:** Native Ubuntu 24.04 LTS is the preferred development platform for the Smart Distribution ERP project. Windows users should use WSL2 as the secondary option. Docker-only setup is recommended for quick demonstrations or temporary development environments.

### 1.4 Prerequisites Summary

Before beginning the setup process, ensure you have:
- Administrative access to your development workstation
- Active internet connection (minimum 10 Mbps recommended)
- GitHub account with access to the Smart Distribution ERP repository
- Access to project documentation and shared drives
- Minimum 4 hours allocated for complete environment setup

---

## 2. DEVELOPMENT WORKSTATION REQUIREMENTS

### 2.1 Hardware Specifications

#### 2.1.1 Minimum Requirements

The following specifications represent the absolute minimum hardware requirements for running the Smart Distribution ERP development environment:

| Component | Minimum Specification | Justification |
|-----------|----------------------|---------------|
| **CPU** | 4 cores / 8 threads | Odoo is multi-threaded; compilation and database operations benefit from multiple cores |
| **RAM** | 16 GB DDR4 | PostgreSQL + Odoo + Browser + IDE simultaneously; memory-intensive operations |
| **Storage** | 100 GB SSD | OS, development tools, databases, Docker images, and project files |
| **Display** | 1920x1080 resolution | Multiple panels in IDE, browser debugging, documentation |
| **Network** | 10 Mbps broadband | Package downloads, Docker images, Git operations |

#### 2.1.2 Recommended Specifications

For optimal development experience and productivity:

| Component | Recommended Specification | Benefit |
|-----------|--------------------------|---------|
| **CPU** | 8+ cores / 16+ threads | Faster builds, parallel testing, smooth multitasking |
| **RAM** | 32 GB DDR4/DDR5 | Multiple Odoo instances, large databases, IDE indexing |
| **Storage** | 500 GB NVMe SSD | Fast database operations, quick Docker builds, responsive IDE |
| **Display** | Dual 2560x1440 monitors | Code on one, browser/documentation on other |
| **Network** | 50+ Mbps broadband | Rapid dependency installation, container pulls |

#### 2.1.3 Storage Breakdown

Plan your storage allocation as follows:

```
/ (root partition)          : 50 GB  - OS and system files
/home                       : 100 GB - User data, projects, virtual environments
/var/lib/postgresql         : 20 GB  - PostgreSQL databases
/var/lib/docker             : 50 GB  - Docker images and containers (if using Docker)
Swap                        : 16 GB  - Virtual memory (equal to RAM for hibernation)
```

### 2.2 Operating System Options

#### 2.2.1 Primary: Ubuntu 24.04 LTS (Noble Numbat)

Ubuntu 24.04 LTS is the **strongly recommended** operating system for Smart Distribution ERP development.

**Advantages:**
- Native compatibility with Odoo deployment stack
- Long-term support until April 2029
- Excellent PostgreSQL and Python support
- Consistent with production server environments
- No virtualization overhead

**Download:** https://ubuntu.com/download/desktop

#### 2.2.2 Alternative: Windows 11 with WSL2

For developers who require Windows for other tasks or corporate policy mandates:

**Requirements:**
- Windows 11 Pro or Enterprise (Build 22000 or later)
- WSL2 enabled with Ubuntu 24.04 distribution
- Windows Terminal for optimal experience

**Advantages:**
- Access to Windows applications alongside Linux development
- Good performance with WSL2 kernel
- Native file system integration

**Considerations:**
- Slightly higher resource usage
- Occasional file permission complexities
- Network port forwarding required for some services

#### 2.2.3 Not Recommended: macOS

While macOS can be used for Odoo development, it is **not officially supported** for this project due to:
- Deployment target mismatch (Linux servers)
- Case-insensitive file system issues
- Additional complexity in matching production environments

### 2.3 Network Requirements

#### 2.3.1 Internet Access Requirements

| Resource | URLs | Purpose |
|----------|------|---------|
| Ubuntu Repositories | archive.ubuntu.com, security.ubuntu.com | OS updates and packages |
| PostgreSQL APT | apt.postgresql.org | Database installation |
| GitHub | github.com | Source code repository |
| Docker Hub | hub.docker.com | Container images |
| PyPI | pypi.org | Python packages |
| Node.js | deb.nodesource.com | Node.js installation |
| VS Code | code.visualstudio.com | IDE download and extensions |
| Odoo Nightly | nightly.odoo.com | Odoo packages (if needed) |

#### 2.3.2 Corporate Network Considerations

If operating behind a corporate firewall or proxy:

1. **Configure proxy settings:**
```bash
# Add to /etc/environment
export HTTP_PROXY="http://proxy.company.com:8080"
export HTTPS_PROXY="http://proxy.company.com:8080"
export NO_PROXY="localhost,127.0.0.1,.company.com"
```

2. **Git proxy configuration:**
```bash
git config --global http.proxy http://proxy.company.com:8080
git config --global https.proxy http://proxy.company.com:8080
```

3. **Docker proxy configuration:**
Create `~/.docker/config.json`:
```json
{
  "proxies": {
    "default": {
      "httpProxy": "http://proxy.company.com:8080",
      "httpsProxy": "http://proxy.company.com:8080",
      "noProxy": "localhost,127.0.0.1"
    }
  }
}
```

#### 2.3.3 Internal Network Access

Ensure access to:
- Internal GitLab/GitHub Enterprise (if applicable)
- Shared development resources
- Internal package repositories (if configured)
- VPN for remote database access (if required)

---

## 3. LINUX WORKSTATION SETUP (UBUNTU)

### 3.1 Ubuntu Installation Guide

#### 3.1.1 Creating Installation Media

1. **Download Ubuntu 24.04 LTS ISO:**
   - Visit: https://ubuntu.com/download/desktop
   - Download the 64-bit ISO (approximately 5 GB)
   - Verify checksum: `sha256sum ubuntu-24.04-desktop-amd64.iso`

2. **Create Bootable USB Drive:**
   - Windows: Use Rufus (https://rufus.ie) or Ventoy
   - Linux: Use `dd` command or Startup Disk Creator
   - macOS: Use BalenaEtcher

3. **Boot from USB:**
   - Insert USB drive
   - Restart computer
   - Press F12, F10, or Escape (varies by manufacturer) for boot menu
   - Select USB drive

#### 3.1.2 Installation Steps

1. **Select Language:** English (recommended for consistency)

2. **Keyboard Layout:** Select appropriate layout

3. **Network Configuration:** Connect to network (required for updates)

4. **Updates and Other Software:**
   - Select "Normal installation"
   - Check "Download updates while installing Ubuntu"
   - Check "Install third-party software for graphics and Wi-Fi hardware"

5. **Installation Type:**
   - **Option A - Clean Install:** "Erase disk and install Ubuntu"
   - **Option B - Dual Boot:** "Install Ubuntu alongside Windows"
   - **Option C - Manual:** "Something else" (for custom partitioning)

6. **Manual Partitioning (Recommended for Developers):**
   ```
   Device          Type        Size        Mount Point
   /dev/sda1       EFI         512 MB      /boot/efi
   /dev/sda2       ext4        50 GB       /
   /dev/sda3       ext4        100 GB      /home
   /dev/sda4       swap        16 GB       [swap]
   ```

7. **User Creation:**
   - Your name: [Full Name]
   - Computer name: [hostname]-dev (e.g., john-erp-dev)
   - Username: [username]
   - Password: [strong password]
   - Select "Require my password to log in"

8. **Complete Installation:**
   - Wait for installation to complete
   - Remove USB drive when prompted
   - Press Enter to restart

### 3.2 System Updates and Configuration

#### 3.2.1 Initial System Update

After first boot, open Terminal and run:

```bash
# Update package lists
sudo apt update

# Upgrade installed packages
sudo apt upgrade -y

# Install additional updates and security patches
sudo apt dist-upgrade -y

# Remove unnecessary packages
sudo apt autoremove -y

# Clean package cache
sudo apt autoclean
```

#### 3.2.2 Essential System Packages

Install core development tools:

```bash
# Build essentials
sudo apt install -y build-essential

# Version control
sudo apt install -y git git-lfs

# Archive utilities
sudo apt install -y unzip p7zip-full

# Network tools
sudo apt install -y curl wget net-tools

# Text editors
sudo apt install -y vim nano

# System utilities
sudo apt install -y htop tree

# File synchronization
sudo apt install -y rsync
```

#### 3.2.3 Enable Universe and Multiverse Repositories

```bash
# Enable additional repositories
sudo add-apt-repository universe
sudo add-apt-repository multiverse
sudo apt update
```

### 3.3 User Account Setup

#### 3.3.1 Development User Configuration

If not using the primary account for development:

```bash
# Create development user (if needed)
sudo adduser devuser

# Add to sudo group
sudo usermod -aG sudo devuser

# Add to docker group (will be created later)
sudo usermod -aG docker devuser

# Switch to new user
su - devuser
```

#### 3.3.2 Configure Passwordless sudo (Optional)

For development convenience, you may configure passwordless sudo:

```bash
# Edit sudoers file
sudo visudo

# Add line at the end (replace 'username' with your username)
username ALL=(ALL) NOPASSWD: ALL
```

**Security Note:** Only use this on development machines, never on production servers.

### 3.4 Development Tools Installation

#### 3.4.1 Install Additional Development Tools

```bash
# Install development headers
sudo apt install -y linux-headers-$(uname -r)

# Install SSL/TLS development libraries
sudo apt install -y libssl-dev libffi-dev

# Install XML processing libraries
sudo apt install -y libxml2-dev libxslt1-dev

# Install image processing libraries
sudo apt install -y libjpeg-dev libpng-dev

# Install PDF processing libraries
sudo apt install -y libpq-dev

# Install other common libraries
sudo apt install -y zlib1g-dev libbz2-dev libreadline-dev libsqlite3-dev
```

#### 3.4.2 Configure Git Default Editor

```bash
# Set VS Code as default editor (after installation)
git config --global core.editor "code --wait"

# Or use nano
git config --global core.editor nano
```

#### 3.4.3 Configure Shell Environment

Add useful aliases to `~/.bashrc`:

```bash
# Add to ~/.bashrc
cat >> ~/.bashrc << 'EOF'

# Development aliases
alias ll='ls -alF'
alias la='ls -A'
alias l='ls -CF'
alias ..='cd ..'
alias ...='cd ../..'

# Odoo development aliases
alias odoostart='~/odoo/odoo-bin -c ~/.odoorc'
alias odoo-shell='~/odoo/odoo-bin shell -c ~/.odoorc'
alias odoo-log='tail -f ~/odoo/logs/odoo.log'

# Docker aliases
alias dps='docker ps'
alias dlogs='docker logs -f'
alias dcup='docker-compose up -d'
alias dcdown='docker-compose down'

# Git aliases
alias gs='git status'
alias ga='git add'
alias gc='git commit'
alias gp='git push'
alias gl='git pull'
EOF

# Reload shell configuration
source ~/.bashrc
```

---

## 4. WINDOWS WORKSTATION SETUP (WSL2)

### 4.1 WSL2 Installation

#### 4.1.1 Enable WSL2

Open PowerShell as Administrator and run:

```powershell
# Enable WSL
wsl --install

# Or manually enable required Windows features
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart

# Restart computer
Restart-Computer
```

#### 4.1.2 Set WSL2 as Default Version

After restart, open PowerShell as Administrator:

```powershell
# Set WSL2 as default
wsl --set-default-version 2

# Verify WSL version
wsl --version
```

#### 4.1.3 Install Ubuntu 24.04

**Option A - Microsoft Store:**
1. Open Microsoft Store
2. Search for "Ubuntu 24.04 LTS"
3. Click Install

**Option B - Command Line:**
```powershell
# Install Ubuntu 24.04
wsl --install -d Ubuntu-24.04

# Or if already installed, list available distributions
wsl --list --online
```

#### 4.1.4 Initial Ubuntu Configuration

1. **Launch Ubuntu:**
   - From Start Menu: "Ubuntu 24.04 LTS"
   - Or run `wsl` in PowerShell

2. **Create User Account:**
   ```bash
   # Enter username when prompted
   Enter new UNIX username: devuser
   
   # Enter password (twice for confirmation)
   New password: ********
   Retype new password: ********
   ```

3. **Update Ubuntu:**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

### 4.2 Windows Terminal Configuration

#### 4.2.1 Install Windows Terminal

From Microsoft Store or:
```powershell
# Install via winget
winget install Microsoft.WindowsTerminal
```

#### 4.2.2 Configure Windows Terminal

Open Windows Terminal settings (Ctrl+,) and add Ubuntu profile:

```json
{
  "profiles": {
    "defaults": {
      "font": {
        "face": "Cascadia Code",
        "size": 12
      },
      "startingDirectory": "//wsl$/Ubuntu-24.04/home/devuser"
    },
    "list": [
      {
        "guid": "{...}",
        "name": "Ubuntu 24.04",
        "source": "Windows.Terminal.Wsl",
        "startingDirectory": "//wsl$/Ubuntu-24.04/home/devuser/projects",
        "colorScheme": "One Half Dark",
        "font": {
          "face": "JetBrains Mono",
          "size": 11
        }
      }
    ]
  }
}
```

#### 4.2.3 Set Ubuntu as Default Profile

In Windows Terminal settings:
1. Find the GUID of your Ubuntu profile
2. Set as `defaultProfile` at the root of settings.json

### 4.3 File System Considerations

#### 4.3.1 Project Location Strategy

**Recommended:** Store project files in WSL2 file system for best performance:

```bash
# Create projects directory in WSL
mkdir -p ~/projects/smart-distribution-erp
cd ~/projects/smart-distribution-erp

# Projects in WSL: /home/devuser/projects/
# Access from Windows: \\wsl$\Ubuntu-24.04\home\devuser\projects\
```

**Avoid:** Storing projects in Windows file system (`/mnt/c/`) due to:
- Significantly slower file I/O
- Permission issues with executable files
- Potential line ending problems

#### 4.3.2 Cross-Platform File Access

Access WSL files from Windows:
- File Explorer: `\\wsl$\Ubuntu-24.04\home\devuser\`
- VS Code: Use "Remote - WSL" extension
- PowerShell: `cd \\wsl$\Ubuntu-24.04\home\devuser`

Access Windows files from WSL:
```bash
# Windows C: drive is mounted at
cd /mnt/c/

# Windows user profile
cd /mnt/c/Users/YourUsername/
```

### 4.4 Port Forwarding

#### 4.4.1 Access WSL Services from Windows

WSL2 automatically forwards ports, but you can explicitly configure:

```powershell
# In Windows PowerShell (Administrator)
# Add firewall rule for Odoo
New-NetFirewallRule -DisplayName "Odoo Development" -Direction Inbound -LocalPort 8069,8072 -Protocol TCP -Action Allow

# Add firewall rule for PostgreSQL
New-NetFirewallRule -DisplayName "PostgreSQL Dev" -Direction Inbound -LocalPort 5432 -Protocol TCP -Action Allow
```

#### 4.4.2 Access Windows Services from WSL

Windows host is accessible via:
```bash
# Access Windows localhost from WSL
curl http://$(cat /etc/resolv.conf | grep nameserver | awk '{print $2}'):8080

# Or use host.docker.internal (also works in WSL)
curl http://host.docker.internal:8080
```

#### 4.4.3 Persistent Port Forwarding Script

Create `~/scripts/wsl-port-forward.ps1`:
```powershell
# PowerShell script to forward WSL ports to Windows
$ports = @(8069, 8072, 5432, 8080)
$wslAddress = wsl hostname -I | awk '{print $1}'

foreach ($port in $ports) {
    netsh interface portproxy delete v4tov4 listenport=$port listenaddress=0.0.0.0
    netsh interface portproxy add v4tov4 listenport=$port listenaddress=0.0.0.0 connectport=$port connectaddress=$wslAddress
}
```

---

## 5. VS CODE INSTALLATION AND CONFIGURATION

### 5.1 VS Code Installation

#### 5.1.1 Install VS Code on Ubuntu

```bash
# Download and install VS Code
wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
sudo install -D -o root -g root -m 644 packages.microsoft.gpg /etc/apt/keyrings/packages.microsoft.gpg
sudo sh -c 'echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/keyrings/packages.microsoft.gpg] https://packages.microsoft.com/repos/code stable main" > /etc/apt/sources.list.d/vscode.list'
rm -f packages.microsoft.gpg

# Update and install
sudo apt update
sudo apt install -y code
```

#### 5.1.2 Install VS Code on Windows

```powershell
# Using winget
winget install Microsoft.VisualStudioCode

# Or download from https://code.visualstudio.com/download
```

#### 5.1.3 WSL Integration

For WSL2 users, install the Remote - WSL extension:

```bash
# From WSL terminal
code --install-extension ms-vscode-remote.remote-wsl

# Or launch from WSL
code .
```

### 5.2 Essential Extensions List

#### 5.2.1 Install Extensions via Command Line

```bash
# Core Python Development
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension ms-python.debugpy

# Odoo Development
code --install-extension odoo.odoo

# Version Control
code --install-extension eamodio.gitlens

# Container Development
code --install-extension ms-vscode-remote.remote-containers
code --install-extension ms-azuretools.vscode-docker

# Database
code --install-extension cweijan.vscode-postgresql-client2

# JavaScript/Web Development
code --install-extension dbaeumer.vscode-eslint
code --install-extension esbenp.prettier-vscode
code --install-extension ritwickdey.LiveServer

# API Testing
code --install-extension rangav.vscode-thunder-client

# XML Support
code --install-extension redhat.vscode-xml

# Additional Productivity
code --install-extension pkief.material-icon-theme
code --install-extension johnpapa.vscode-peacock
code --install-extension christian-kohler.path-intellisense
code --install-extension yzhang.markdown-all-in-one
```

#### 5.2.2 Extension Details

| Extension | Publisher | Purpose |
|-----------|-----------|---------|
| Python | Microsoft | Python language support, IntelliSense, debugging |
| Pylance | Microsoft | Advanced Python language server |
| Odoo | Odoo | Odoo-specific snippets and syntax highlighting |
| GitLens | GitKraken | Enhanced Git integration |
| Docker | Microsoft | Dockerfile syntax, container management |
| PostgreSQL | Weijan Chen | Database browser and query tool |
| ESLint | Microsoft | JavaScript/TypeScript linting |
| Prettier | Prettier | Code formatting |
| Thunder Client | Thunder Client | REST API testing |
| XML | Red Hat | XML editing and validation |

### 5.3 Odoo-Specific Configuration

#### 5.3.1 Workspace Settings

Create `.vscode/settings.json` in your project root:

```json
{
  // Python configuration
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
  "python.analysis.typeCheckingMode": "basic",
  "python.analysis.autoImportCompletions": true,
  
  // Odoo-specific settings
  "python.analysis.extraPaths": [
    "${workspaceFolder}/odoo",
    "${workspaceFolder}/odoo/addons",
    "${workspaceFolder}/custom_addons"
  ],
  
  // File associations
  "files.associations": {
    "*.xml": "xml",
    "*.csv": "csv",
    "*.po": "po",
    "*.pot": "po"
  },
  
  // Odoo XML schema validation
  "xml.fileAssociations": [
    {
      "pattern": "**/*.xml",
      "systemId": "https://raw.githubusercontent.com/odoo/odoo/17.0/odoo/import_xml.rng"
    }
  ],
  
  // Search exclusions
  "search.exclude": {
    "**/node_modules": true,
    "**/.git": true,
    "**/venv": true,
    "**/__pycache__": true,
    "**/*.pyc": true,
    "**/odoo": true
  },
  
  // Editor settings
  "editor.rulers": [79, 120],
  "editor.formatOnSave": true,
  "editor.tabSize": 4,
  "editor.insertSpaces": true,
  "files.trimTrailingWhitespace": true,
  "files.insertFinalNewline": true,
  
  // Python formatting
  "python.formatting.provider": "black",
  "python.formatting.blackArgs": ["--line-length", "100"],
  
  // Python linting
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.linting.flake8Enabled": true,
  "python.linting.mypyEnabled": false,
  
  // Exclude from file watcher
  "files.watcherExclude": {
    "**/.git/objects/**": true,
    "**/.git/subtree-cache/**": true,
    "**/node_modules/*/**": true,
    "**/venv/**": true,
    "**/__pycache__/**": true
  }
}
```

### 5.4 Python Environment Configuration

#### 5.4.1 Select Python Interpreter

1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS)
2. Type "Python: Select Interpreter"
3. Choose the interpreter in your virtual environment:
   - `~/projects/smart-distribution-erp/venv/bin/python`

#### 5.4.2 Configure Python Linting

```json
// .vscode/settings.json additions
{
  "python.linting.pylintArgs": [
    "--load-plugins",
    "pylint_odoo",
    "--rcfile",
    "${workspaceFolder}/.pylintrc"
  ],
  "python.linting.flake8Args": [
    "--max-line-length=100",
    "--ignore=E203,W503"
  ],
  "python.analysis.diagnosticSeverityOverrides": {
    "reportMissingImports": "warning"
  }
}
```

### 5.5 Debugging Configuration

#### 5.5.1 Create Debug Configuration

Create `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Odoo: Run",
      "type": "debugpy",
      "request": "launch",
      "stopOnEntry": false,
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}",
      "python": "${workspaceFolder}/venv/bin/python",
      "program": "${workspaceFolder}/odoo/odoo-bin",
      "args": [
        "--config=${workspaceFolder}/odoo.conf",
        "--dev=all"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/odoo"
      }
    },
    {
      "name": "Odoo: Run (No Update)",
      "type": "debugpy",
      "request": "launch",
      "stopOnEntry": false,
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}",
      "python": "${workspaceFolder}/venv/bin/python",
      "program": "${workspaceFolder}/odoo/odoo-bin",
      "args": [
        "--config=${workspaceFolder}/odoo.conf",
        "--dev=all",
        "--no-update"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/odoo"
      }
    },
    {
      "name": "Odoo: Shell",
      "type": "debugpy",
      "request": "launch",
      "stopOnEntry": false,
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}",
      "python": "${workspaceFolder}/venv/bin/python",
      "program": "${workspaceFolder}/odoo/odoo-bin",
      "args": [
        "shell",
        "--config=${workspaceFolder}/odoo.conf"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/odoo"
      }
    },
    {
      "name": "Odoo: Test Module",
      "type": "debugpy",
      "request": "launch",
      "stopOnEntry": false,
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}",
      "python": "${workspaceFolder}/venv/bin/python",
      "program": "${workspaceFolder}/odoo/odoo-bin",
      "args": [
        "--config=${workspaceFolder}/odoo.conf",
        "--test-enable",
        "--stop-after-init",
        "-i", "smart_distribution_base"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/odoo"
      }
    },
    {
      "name": "Python: Current File",
      "type": "debugpy",
      "request": "launch",
      "program": "${file}",
      "console": "integratedTerminal",
      "python": "${workspaceFolder}/venv/bin/python"
    }
  ]
}
```

#### 5.5.2 Debugging Odoo

1. Set breakpoints by clicking in the left gutter
2. Select "Odoo: Run" from the debug panel
3. Press F5 to start debugging
4. Use F10 (step over), F11 (step into), F5 (continue)

### 5.6 Keyboard Shortcuts

#### 5.6.1 Custom Keybindings

Create `.vscode/keybindings.json`:

```json
[
  {
    "key": "ctrl+shift+o",
    "command": "workbench.action.quickOpen"
  },
  {
    "key": "ctrl+shift+r",
    "command": "workbench.action.debug.start",
    "when": "debuggersAvailable && debugState == 'inactive'"
  },
  {
    "key": "ctrl+shift+s",
    "command": "workbench.action.debug.stop",
    "when": "inDebugMode"
  },
  {
    "key": "ctrl+shift+t",
    "command": "thunder-client.new-request"
  },
  {
    "key": "ctrl+shift+g",
    "command": "gitlens.toggleFileBlame"
  }
]
```

---

## 6. PYTHON ENVIRONMENT SETUP

### 6.1 Python 3.11 Installation

#### 6.1.1 Install Python 3.11 on Ubuntu 24.04

Ubuntu 24.04 comes with Python 3.12 by default. Install Python 3.11 alongside:

```bash
# Add deadsnakes PPA for Python versions
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update

# Install Python 3.11 and development packages
sudo apt install -y python3.11 python3.11-dev python3.11-venv

# Install pip for Python 3.11
sudo apt install -y python3-pip

# Verify installation
python3.11 --version
# Output: Python 3.11.x
```

#### 6.1.2 Alternative: Build Python 3.11 from Source

If PPA is not available:

```bash
# Install build dependencies
sudo apt install -y build-essential libssl-dev zlib1g-dev \
    libbz2-dev libreadline-dev libsqlite3-dev curl \
    libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev

# Download Python 3.11 source
cd /tmp
wget https://www.python.org/ftp/python/3.11.8/Python-3.11.8.tgz
tar -xzf Python-3.11.8.tgz
cd Python-3.11.8

# Configure and build
./configure --prefix=/usr/local/opt/python-3.11 --enable-optimizations
make -j$(nproc)

# Install
sudo make altinstall

# Add to PATH
echo 'export PATH="/usr/local/opt/python-3.11/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### 6.2 Virtual Environment Creation

#### 6.2.1 Create Project Directory Structure

```bash
# Create main project directory
mkdir -p ~/projects/smart-distribution-erp
cd ~/projects/smart-distribution-erp

# Create subdirectories
mkdir -p odoo
cd odoo
mkdir -p custom_addons
mkdir -p enterprise_addons  # If using Enterprise
mkdir -p config
mkdir -p logs
mkdir -p filestore
```

#### 6.2.2 Create Python Virtual Environment

```bash
# Navigate to project directory
cd ~/projects/smart-distribution-erp

# Create virtual environment with Python 3.11
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Verify Python version
python --version
# Output: Python 3.11.x

# Verify pip is available
pip --version
```

#### 6.2.3 Virtual Environment Activation

Add convenience aliases to `~/.bashrc`:

```bash
# Add to ~/.bashrc
cat >> ~/.bashrc << 'EOF'

# Smart Distribution ERP project aliases
alias erp-cd='cd ~/projects/smart-distribution-erp'
alias erp-activate='source ~/projects/smart-distribution-erp/venv/bin/activate'
alias erp-start='cd ~/projects/smart-distribution-erp && source venv/bin/activate && ./odoo/odoo-bin -c odoo.conf'
EOF

source ~/.bashrc
```

### 6.3 pip Configuration

#### 6.3.1 Upgrade pip and Install wheel

```bash
# Activate virtual environment
source ~/projects/smart-distribution-erp/venv/bin/activate

# Upgrade pip to latest version
pip install --upgrade pip

# Install wheel for faster package installation
pip install wheel

# Install setuptools
pip install --upgrade setuptools
```

#### 6.3.2 Configure pip Mirrors (Optional)

For faster downloads in certain regions:

```bash
# Create pip configuration directory
mkdir -p ~/.config/pip

# Create configuration file
cat > ~/.config/pip/pip.conf << 'EOF'
[global]
timeout = 120
retries = 5
trusted-host = pypi.python.org pypi.org files.pythonhosted.org

# Use Tsinghua mirror for China (uncomment if needed)
# index-url = https://pypi.tuna.tsinghua.edu.cn/simple
# trusted-host = pypi.tuna.tsinghua.edu.cn
EOF
```

### 6.4 Required Python Packages

#### 6.4.1 Create requirements.txt

Create `~/projects/smart-distribution-erp/requirements.txt`:

```txt
# =============================================================================
# Smart Distribution ERP - Python Requirements
# Odoo 19 Community Edition Dependencies
# =============================================================================

# -----------------------------------------------------------------------------
# Core Odoo Dependencies
# -----------------------------------------------------------------------------
Babel==2.12.1
chardet==5.2.0
cryptography==41.0.7
decorator==5.1.1
docutils==0.20.1
freezegun==1.2.2
gevent==23.9.1
# greenlet is automatically installed by gevent
idna==3.4
Jinja2==3.1.3
# libxml2-python is installed via system package
lxml==4.9.4
MarkupSafe==2.1.5
num2words==0.5.13
ofxparse==0.21
passlib==1.7.4
Pillow==10.2.0
polib==1.2.0
psutil==5.9.8
psycopg2-binary==2.9.9
pydot==2.0.0
# pylibmc - optional, for memcached
pyparsing==3.1.1
PyPDF2==3.0.1
pyserial==3.5
python-dateutil==2.8.2
python-ldap==3.4.4
python-stdnum==1.19
pytz==2024.1
pyusb==1.2.1
qrcode==7.4.2
reportlab==4.0.9
requests==2.31.0
rjsmin==1.2.1
# simplejson - optional, for better JSON performance
urllib3==2.2.0
vobject==0.9.7
Werkzeug==3.0.1
xlrd==2.0.1
XlsxWriter==3.1.9
xlwt==1.3.0
zeep==4.2.1

# -----------------------------------------------------------------------------
# Web and Server Dependencies
# -----------------------------------------------------------------------------
# WSGI server
waitress==2.1.2

# Caching
redis==5.0.1

# Session management
itsdangerous==2.1.2

# Static files
whitenoise==6.6.0

# -----------------------------------------------------------------------------
# PDF Processing
# -----------------------------------------------------------------------------
# wkhtmltopdf is a system dependency, but we need its wrapper
pdfkit==1.0.0

# Additional PDF libraries
pymupdf==1.23.8

# -----------------------------------------------------------------------------
# Image Processing
# -----------------------------------------------------------------------------
# Pillow is already included above
opencv-python==4.9.0.80

# -----------------------------------------------------------------------------
# Data Processing
# -----------------------------------------------------------------------------
pandas==2.1.4
numpy==1.26.3
openpyxl==3.1.2

# -----------------------------------------------------------------------------
# API and Integration
# -----------------------------------------------------------------------------
# For REST API integrations
httpx==0.26.0

# GraphQL support (if needed)
# graphene==3.3

# Webhooks
webhooks==0.4.2

# -----------------------------------------------------------------------------
# Development and Testing Dependencies
# -----------------------------------------------------------------------------
pytest==7.4.4
pytest-cov==4.1.0
pytest-odoo==1.0.0
coverage==7.4.1

# -----------------------------------------------------------------------------
# Code Quality Tools
# -----------------------------------------------------------------------------
black==24.1.1
flake8==7.0.0
pylint==3.0.3
pylint-odoo==9.1.2
isort==5.13.2
mccabe==0.7.0
pycodestyle==2.11.1
pyflakes==3.2.0

# Pre-commit hooks
pre-commit==3.6.0

# -----------------------------------------------------------------------------
# Documentation
# -----------------------------------------------------------------------------
Sphinx==7.2.6
sphinx-rtd-theme==2.0.0

# -----------------------------------------------------------------------------
# Deployment and Operations
# -----------------------------------------------------------------------------
supervisor==4.2.5
gunicorn==21.2.0

# -----------------------------------------------------------------------------
# Monitoring and Logging
# -----------------------------------------------------------------------------
sentry-sdk==1.39.2
structlog==24.1.0

# -----------------------------------------------------------------------------
# Smart Distribution ERP Custom Dependencies
# -----------------------------------------------------------------------------
# Add any custom dependencies here
# barcode generation
python-barcode==0.15.1

# QR code (already included above as qrcode)
# Additional utilities
python-magic==0.4.27
phonenumbers==8.13.28
```

#### 6.4.2 Install Requirements

```bash
# Activate virtual environment
cd ~/projects/smart-distribution-erp
source venv/bin/activate

# Install all requirements
pip install -r requirements.txt

# Verify key packages
python -c "import psycopg2; print(psycopg2.__version__)"
python -c "import PIL; print(PIL.__version__)"
python -c "import lxml; print(lxml.__version__)"
```

### 6.5 Development Dependencies

#### 6.5.1 Install Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit

# Create pre-commit configuration
cat > ~/projects/smart-distribution-erp/.pre-commit-config.yaml << 'EOF'
# Pre-commit hooks for Smart Distribution ERP
# Install: pre-commit install
# Update: pre-commit autoupdate

repos:
  # General file checks
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
        args: ['--maxkb=500']
      - id: check-merge-conflict
      - id: check-json
      - id: check-toml
      - id: debug-statements
      - id: mixed-line-ending

  # Python formatting
  - repo: https://github.com/psf/black
    rev: 24.1.1
    hooks:
      - id: black
        language_version: python3.11
        args: ['--line-length=100']

  # Python import sorting
  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
        args: ['--profile', 'black', '--line-length', '100']

  # Python linting
  - repo: https://github.com/pycqa/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
        args: ['--max-line-length=100', '--ignore=E203,W503']

  # XML formatting
  - repo: https://github.com/pre-commit/mirrors-prettier
    rev: v3.1.0
    hooks:
      - id: prettier
        types_or: [xml, json, yaml]

  # Odoo specific checks (if available)
  # - repo: https://github.com/OCA/oca-addons-repo-template
  #   rev: main
  #   hooks:
  #     - id: oca-gen-addon-readme
  #     - id: oca-gen-addon-icon
EOF

# Install hooks
cd ~/projects/smart-distribution-erp
pre-commit install
```

#### 6.5.2 Configure Code Quality Tools

Create `.flake8` configuration:

```ini
[flake8]
max-line-length = 100
ignore = E203, W503, E501
exclude =
    .git,
    __pycache__,
    venv,
    odoo,
    .eggs,
    *.egg-info,
    build,
    dist
max-complexity = 15
select = B,C,E,F,W,T4,B9
```

Create `pyproject.toml` for Black and isort:

```toml
[tool.black]
line-length = 100
target-version = ['py311']
include = '\.pyi?$'
exclude = '''
/(
    \.git
  | \.venv
  | venv
  | odoo
  | build
  | dist
)/
'''

[tool.isort]
profile = "black"
line_length = 100
multi_line_output = 3
include_trailing_comma = true
force_grid_wrap = 0
use_parentheses = true
ensure_newline_before_comments = true
skip = ["venv", "odoo"]

[tool.pytest.ini_options]
minversion = "7.0"
addopts = "-ra -q --tb=short"
testpaths = [
    "custom_addons",
]
python_files = "test_*.py"
python_classes = "Test*"
python_functions = "test_*"
```



---

## 7. POSTGRESQL INSTALLATION AND CONFIGURATION

### 7.1 PostgreSQL 15 Installation

#### 7.1.1 Install PostgreSQL on Ubuntu

```bash
# Add PostgreSQL APT repository
sudo sh -c 'echo "deb https://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list'

# Import repository signing key
wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | sudo apt-key add -

# Update package lists
sudo apt update

# Install PostgreSQL 15
sudo apt install -y postgresql-15 postgresql-client-15 postgresql-contrib-15

# Install additional extensions
sudo apt install -y postgresql-15-postgis-3 postgresql-15-pgaudit

# Verify installation
psql --version
# Output: psql (PostgreSQL) 15.x
```

#### 7.1.2 Verify PostgreSQL Service

```bash
# Check PostgreSQL service status
sudo systemctl status postgresql

# Should show: active (running)

# Enable auto-start on boot
sudo systemctl enable postgresql

# Restart if needed
sudo systemctl restart postgresql
```

### 7.2 Database Creation

#### 7.2.1 Create Development Database

```bash
# Switch to postgres user
sudo -u postgres psql

# In PostgreSQL prompt:
-- Create database for development
CREATE DATABASE smart_distribution_dev;

-- Verify creation
\l

-- Exit
\q
```

#### 7.2.2 Create Test Database

```bash
# Create test database
sudo -u postgres psql -c "CREATE DATABASE smart_distribution_test;"

# Verify
sudo -u postgres psql -c "\l"
```

### 7.3 User and Permission Setup

#### 7.3.1 Create Odoo Database User

```bash
# Create user with privileges
sudo -u postgres createuser -s -r -d odoo

# Set password for odoo user
sudo -u postgres psql -c "ALTER USER odoo WITH PASSWORD 'odoo_dev_password_2026';"

# Alternative: interactive creation
sudo -u postgres createuser --interactive
# Enter name of role: odoo
# Shall the new role be a superuser? y
```

#### 7.3.2 Grant Database Permissions

```bash
# Grant privileges to odoo user
sudo -u postgres psql << 'EOF'
-- Grant all privileges on development database
GRANT ALL PRIVILEGES ON DATABASE smart_distribution_dev TO odoo;
GRANT ALL PRIVILEGES ON DATABASE smart_distribution_test TO odoo;

-- Grant schema permissions
\c smart_distribution_dev
GRANT ALL ON SCHEMA public TO odoo;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO odoo;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO odoo;

\c smart_distribution_test
GRANT ALL ON SCHEMA public TO odoo;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO odoo;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO odoo;

\q
EOF
```

#### 7.3.3 Configure pg_hba.conf for Local Development

```bash
# Backup original configuration
sudo cp /etc/postgresql/15/main/pg_hba.conf /etc/postgresql/15/main/pg_hba.conf.backup

# Edit pg_hba.conf
sudo nano /etc/postgresql/15/main/pg_hba.conf

# Replace the content with:
```

Add/modify these lines in `pg_hba.conf`:

```conf
# TYPE  DATABASE        USER            ADDRESS                 METHOD

# Local connections
local   all             postgres                                peer
local   all             all                                     md5

# IPv4 local connections:
host    all             all             127.0.0.1/32            md5

# IPv6 local connections:
host    all             all             ::1/128                 md5

# Allow replication connections from localhost
local   replication     all                                     peer
host    replication     all             127.0.0.1/32            md5
host    replication     all             ::1/128                 md5
```

```bash
# Reload PostgreSQL configuration
sudo systemctl reload postgresql

# Test connection
psql -h localhost -U odoo -d smart_distribution_dev -c "SELECT version();"
# Enter password: odoo_dev_password_2026
```

### 7.4 pgAdmin 4 Installation

#### 7.4.1 Install pgAdmin 4 Web

```bash
# Install pgAdmin 4
sudo apt install -y pgadmin4 pgadmin4-apache2

# Configure pgAdmin (web mode)
sudo /usr/pgadmin4/bin/setup-web.sh

# Enter email: dev@smartdistribution.local
# Enter password: pgadmin_secure_2026
```

#### 7.4.2 Access pgAdmin 4

1. Open browser: `http://localhost/pgadmin4`
2. Login with credentials set during setup
3. Add new server:
   - General → Name: `Smart Distribution Dev`
   - Connection → Host: `localhost`
   - Connection → Port: `5432`
   - Connection → Database: `smart_distribution_dev`
   - Connection → Username: `odoo`
   - Connection → Password: `odoo_dev_password_2026`

#### 7.4.3 Alternative: pgAdmin 4 Desktop

```bash
# Install desktop version
sudo apt install -y pgadmin4-desktop

# Launch
pgadmin4
```

### 7.5 PostgreSQL Configuration for Development

#### 7.5.1 Optimize postgresql.conf

```bash
# Backup original
sudo cp /etc/postgresql/15/main/postgresql.conf /etc/postgresql/15/main/postgresql.conf.backup

# Edit configuration
sudo nano /etc/postgresql/15/main/postgresql.conf
```

Add/modify these settings:

```conf
# =============================================================================
# PostgreSQL Configuration for Odoo Development
# =============================================================================

# -----------------------------------------------------------------------------
# CONNECTIONS AND AUTHENTICATION
# -----------------------------------------------------------------------------
listen_addresses = 'localhost'
max_connections = 200

# -----------------------------------------------------------------------------
# MEMORY SETTINGS (Adjust based on your 16GB/32GB RAM)
# -----------------------------------------------------------------------------
# For 16GB RAM:
shared_buffers = 4GB
effective_cache_size = 12GB
maintenance_work_mem = 512MB
work_mem = 20MB

# For 32GB RAM, use:
# shared_buffers = 8GB
# effective_cache_size = 24GB
# maintenance_work_mem = 1GB
# work_mem = 40MB

# -----------------------------------------------------------------------------
# WRITE AHEAD LOG
# -----------------------------------------------------------------------------
wal_level = replica
wal_buffers = 16MB
max_wal_size = 2GB
min_wal_size = 512MB
checkpoint_completion_target = 0.9

# -----------------------------------------------------------------------------
# QUERY PLANNER
# -----------------------------------------------------------------------------
random_page_cost = 1.1
effective_io_concurrency = 200

# -----------------------------------------------------------------------------
# LOGGING (Development)
# -----------------------------------------------------------------------------
logging_collector = on
log_directory = 'log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_rotation_age = 1d
log_rotation_size = 100MB
log_min_duration_statement = 1000
log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '
log_checkpoints = on
log_connections = on
log_disconnections = on
log_lock_waits = on

# -----------------------------------------------------------------------------
# LOCALE AND FORMATTING
# -----------------------------------------------------------------------------
datestyle = 'iso, mdy'
timezone = 'UTC'
lc_messages = 'en_US.UTF-8'
lc_monetary = 'en_US.UTF-8'
lc_numeric = 'en_US.UTF-8'
lc_time = 'en_US.UTF-8'

default_text_search_config = 'pg_catalog.english'
```

```bash
# Create log directory
sudo mkdir -p /var/lib/postgresql/15/main/log
sudo chown postgres:postgres /var/lib/postgresql/15/main/log

# Restart PostgreSQL
sudo systemctl restart postgresql

# Verify new settings
sudo -u postgres psql -c "SHOW shared_buffers;"
```

---

## 8. ODOO 19 CE INSTALLATION

### 8.1 Download Odoo 19 Source Code

#### 8.1.1 Clone Odoo Repository

```bash
# Navigate to project directory
cd ~/projects/smart-distribution-erp

# Clone Odoo 19 Community Edition
git clone --depth 1 --branch 19.0 https://github.com/odoo/odoo.git

# Alternative: Clone with full history (if you need to browse history)
# git clone --branch 19.0 https://github.com/odoo/odoo.git

# Verify clone
ls -la odoo/
```

#### 8.1.2 Create Directory Structure

```bash
# Create custom addons directory
mkdir -p custom_addons

# Create enterprise addons directory (if you have Enterprise license)
mkdir -p enterprise_addons

# Create configuration directory
mkdir -p config

# Create logs directory
mkdir -p logs

# Create filestore directory
mkdir -p filestore

# Set proper permissions
chmod 755 logs
chmod 755 filestore
```

### 8.2 Odoo Dependencies Installation

#### 8.2.1 Install System Dependencies

```bash
# Install Odoo system dependencies
sudo apt install -y \
    libxml2-dev \
    libxslt1-dev \
    libevent-dev \
    libsasl2-dev \
    libldap2-dev \
    libpq-dev \
    libpng-dev \
    libjpeg-dev \
    libfreetype6-dev \
    zlib1g-dev \
    libxmlsec1-dev \
    libxmlsec1-openssl

# Install wkhtmltopdf for PDF reports
sudo apt install -y wkhtmltopdf

# If wkhtmltopdf has issues with headless mode, install this version:
wget https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltox_0.12.6.1-3.jammy_amd64.deb
sudo dpkg -i wkhtmltox_0.12.6.1-3.jammy_amd64.deb
sudo apt-get install -f
rm wkhtmltox_0.12.6.1-3.jammy_amd64.deb
```

#### 8.2.2 Install Node.js and npm (for frontend assets)

```bash
# Add NodeSource repository for Node.js 20
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -

# Install Node.js
sudo apt install -y nodejs

# Verify installation
node --version
# Output: v20.x.x
npm --version
# Output: 10.x.x

# Install build tools
sudo apt install -y build-essential

# Install Less and Less plugins (for Odoo styling)
sudo npm install -g less less-plugin-clean-css

# Install rtlcss (for RTL support)
sudo npm install -g rtlcss
```

### 8.3 Odoo Configuration File Setup

#### 8.3.1 Create Main Configuration File

Create `~/projects/smart-distribution-erp/odoo.conf`:

```ini
; =============================================================================
; Odoo 19 Community Edition Configuration
; Smart Distribution ERP Development Environment
; =============================================================================

[options]
; -----------------------------------------------------------------------------
; ADMIN SETTINGS
; -----------------------------------------------------------------------------
; Master password for database management
admin_passwd = master_admin_2026_secure

; -----------------------------------------------------------------------------
; DATABASE SETTINGS
; -----------------------------------------------------------------------------
; Database host
; Use /var/run/postgresql for Unix socket connection
db_host = localhost

; Database port (0 = use default)
db_port = 5432

; Database user
db_user = odoo

; Database password
db_password = odoo_dev_password_2026

; Maximum number of database connections per Odoo worker
db_maxconn = 64

; Filter for database names (safety measure)
; Allows only databases starting with 'smart_'
dbfilter = ^smart_.*$

; List of databases to load (comma-separated)
; Leave empty to use dbfilter
db_name = smart_distribution_dev

; -----------------------------------------------------------------------------
; SERVER SETTINGS
; -----------------------------------------------------------------------------
; IP addresses to bind to (empty = all interfaces)
; For development, bind to localhost only for security
xmlrpc_interface = 127.0.0.1
netrpc_interface = 127.0.0.1

; HTTP port
xmlrpc_port = 8069

; Longpolling port (for live chat)
longpolling_port = 8072

; Number of workers (0 = multithreading mode for development)
; For development, use 0 (multithreading)
; For production, use (2 * CPU_cores) + 1
workers = 0

; Maximum requests per worker before restart (0 = unlimited)
limit_request = 8192

; Maximum virtual memory per worker
limit_memory_soft = 2147483648
limit_memory_hard = 2684354560

; Maximum CPU time per request
limit_time_cpu = 600

; Maximum real time per request
limit_time_real = 1200

; Maximum file descriptors per worker
limit_file_descriptors = 4096

; -----------------------------------------------------------------------------
; LOGGING SETTINGS
; -----------------------------------------------------------------------------
; Log level (values: debug, debug_sql, debug_rpc, debug_rpc_answer, info, 
;                   warn, test, error, critical)
log_level = debug

; Log file path (empty = stdout)
logfile = /home/devuser/projects/smart-distribution-erp/logs/odoo.log

; Log handler configuration
; Format: 'module:level'
log_handler = [':DEBUG'], ['odoo.http.rpc.request']:DEBUG, ['odoo.http.rpc.response']:DEBUG, ['odoo.sql_db']:INFO

; Enable syslog
; syslog = False

; Enable PostgreSQL logging
; log_db = False

; -----------------------------------------------------------------------------
; ADDONS PATHS
; -----------------------------------------------------------------------------
; Comma-separated list of directories containing addons
; Order matters: custom addons should override standard ones
addons_path = /home/devuser/projects/smart-distribution-erp/custom_addons,
              /home/devuser/projects/smart-distribution-erp/enterprise_addons,
              /home/devuser/projects/smart-distribution-erp/odoo/addons

; -----------------------------------------------------------------------------
; FILESTORE AND DATA
; -----------------------------------------------------------------------------
; Filestore directory for attachments
data_dir = /home/devuser/projects/smart-distribution-erp/filestore

; Maximum file size for uploads (in bytes)
; 500MB = 524288000
limit_upload_size = 524288000

; -----------------------------------------------------------------------------
; SESSION SETTINGS
; -----------------------------------------------------------------------------
; Session timeout (in seconds)
session_timeout = 604800

; Session cookie name
session_cookie_name = session_id

; -----------------------------------------------------------------------------
; EMAIL SETTINGS (Development - disabled)
; -----------------------------------------------------------------------------
; SMTP server
; smtp_server = localhost
; smtp_port = 25
; smtp_user = False
; smtp_password = False
; smtp_ssl = False

; -----------------------------------------------------------------------------
; PERFORMANCE SETTINGS
; -----------------------------------------------------------------------------
; Enable auto-reload of Python files (development only)
; Requires inotify support
auto_reload = True

; Maximum CSV import size (in bytes)
import_partial = 

; Maximum number of records to import/export in batch
max_cron_threads = 2

; -----------------------------------------------------------------------------
; SECURITY SETTINGS
; -----------------------------------------------------------------------------
; Enable CSV export (security risk in some cases)
csv_internal_sep = ,

; Report path
report_path = /tmp

; -----------------------------------------------------------------------------
; DEVELOPMENT-SPECIFIC SETTINGS
; -----------------------------------------------------------------------------
; Development mode (enables auto-reload and debugging features)
; Can also be enabled via command line: --dev=all
; dev_mode = all

; Enable testing mode
test_enable = False

; Test tags to run
test_tags = None

; Stop after tests
stop_after_init = False

; Translate modules
translate_modules = ['all']

; Language
language = en_US

; -----------------------------------------------------------------------------
; ENTERPRISE SETTINGS (if using Enterprise)
; -----------------------------------------------------------------------------
; Path to enterprise addons
; enterprise_addons = /home/devuser/projects/smart-distribution-erp/enterprise_addons
```

#### 8.3.2 Secure Configuration File

```bash
# Set proper permissions on config file
chmod 600 ~/projects/smart-distribution-erp/odoo.conf
```

### 8.4 Custom Addons Directory Setup

#### 8.4.1 Create Smart Distribution Module Structure

```bash
# Navigate to custom addons
cd ~/projects/smart-distribution-erp/custom_addons

# Create Smart Distribution base module
mkdir -p smart_distribution_base
mkdir -p smart_distribution_base/models
mkdir -p smart_distribution_base/views
mkdir -p smart_distribution_base/security
mkdir -p smart_distribution_base/data
mkdir -p smart_distribution_base/static/description

# Create __init__.py
cat > smart_distribution_base/__init__.py << 'EOF'
# -*- coding: utf-8 -*-

from . import models
EOF

# Create __manifest__.py
cat > smart_distribution_base/__manifest__.py << 'EOF'
# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution ERP Base',
    'version': '1.0.0',
    'category': 'Distribution',
    'summary': 'Base module for Smart Distribution ERP',
    'description': """
        Smart Distribution ERP Base Module
        ==================================
        This module provides the foundation for the Smart Distribution ERP system.
        
        Features:
        - Company configuration for distribution business
        - Base models and fields
        - Security groups
        - Menu structure
    """,
    'author': 'Smart Distribution Team',
    'website': 'https://smartdistribution.local',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu_views.xml',
    ],
    'demo': [
        'demo/demo_data.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
    'sequence': 1,
}
EOF

# Create models directory
cat > smart_distribution_base/models/__init__.py << 'EOF'
# -*- coding: utf-8 -*-

from . import company
EOF

cat > smart_distribution_base/models/company.py << 'EOF'
# -*- coding: utf-8 -*-

from odoo import models, fields, api


class ResCompany(models.Model):
    _inherit = 'res.company'
    
    distribution_license = fields.Char(string='Distribution License Number')
    warehouse_count = fields.Integer(string='Number of Warehouses', default=1)
    enable_multi_warehouse = fields.Boolean(string='Enable Multi-Warehouse', default=False)
EOF

# Create security directory
cat > smart_distribution_base/security/ir.model.access.csv << 'EOF'
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
EOF

# Create views directory
cat > smart_distribution_base/views/menu_views.xml << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data>
        <!-- Smart Distribution Main Menu -->
        <menuitem id="menu_smart_distribution_root"
                  name="Smart Distribution"
                  sequence="10"
                  web_icon="smart_distribution_base,static/description/icon.png"/>
        
        <!-- Dashboard Submenu -->
        <menuitem id="menu_smart_distribution_dashboard"
                  name="Dashboard"
                  parent="menu_smart_distribution_root"
                  sequence="10"/>
        
        <!-- Operations Submenu -->
        <menuitem id="menu_smart_distribution_operations"
                  name="Operations"
                  parent="menu_smart_distribution_root"
                  sequence="20"/>
        
        <!-- Inventory Submenu -->
        <menuitem id="menu_smart_distribution_inventory"
                  name="Inventory"
                  parent="menu_smart_distribution_root"
                  sequence="30"/>
        
        <!-- Sales Submenu -->
        <menuitem id="menu_smart_distribution_sales"
                  name="Sales"
                  parent="menu_smart_distribution_root"
                  sequence="40"/>
        
        <!-- Configuration Submenu -->
        <menuitem id="menu_smart_distribution_config"
                  name="Configuration"
                  parent="menu_smart_distribution_root"
                  sequence="100"/>
    </data>
</odoo>
EOF

# Create icon placeholder
touch smart_distribution_base/static/description/icon.png

# Create README
cat > smart_distribution_base/README.md << 'EOF'
# Smart Distribution ERP Base Module

This is the base module for the Smart Distribution ERP system.

## Installation

1. Place this folder in your addons directory
2. Update the apps list
3. Install the module

## Dependencies

- base
- mail
EOF

echo "Smart Distribution Base module structure created successfully!"
```

### 8.5 Odoo Service Creation (Optional)

#### 8.5.1 Create Systemd Service (for development convenience)

```bash
# Create systemd service file
sudo tee /etc/systemd/system/odoo-dev.service << 'EOF'
[Unit]
Description=Odoo 19 Development Server
Documentation=https://www.odoo.com/documentation/19.0/
After=network.target postgresql.service

[Service]
Type=simple
User=devuser
Group=devuser

# Working directory
WorkingDirectory=/home/devuser/projects/smart-distribution-erp

# Environment
Environment="PATH=/home/devuser/projects/smart-distribution-erp/venv/bin:/usr/local/bin:/usr/bin:/bin"
Environment="PYTHONPATH=/home/devuser/projects/smart-distribution-erp/odoo"
Environment="ODOO_RC=/home/devuser/projects/smart-distribution-erp/odoo.conf"

# Start command
ExecStart=/home/devuser/projects/smart-distribution-erp/venv/bin/python \
    /home/devuser/projects/smart-distribution-erp/odoo/odoo-bin \
    -c /home/devuser/projects/smart-distribution-erp/odoo.conf \
    --dev=all

# Restart policy
Restart=always
RestartSec=10

# Resource limits
LimitNOFILE=65536

[Install]
WantedBy=multi-user.target
EOF

# Reload systemd
sudo systemctl daemon-reload

# Enable service (but don't start yet - database needs to be created first)
sudo systemctl enable odoo-dev.service

# Start service (after database creation)
# sudo systemctl start odoo-dev.service

# Check status
# sudo systemctl status odoo-dev.service
```

### 8.6 First Run and Database Initialization

#### 8.6.1 Initialize Database

```bash
# Navigate to project directory
cd ~/projects/smart-distribution-erp

# Activate virtual environment
source venv/bin/activate

# Initialize database with base module
# This creates all base tables and installs essential modules
./odoo/odoo-bin \
    -c odoo.conf \
    --database=smart_distribution_dev \
    --init=base \
    --stop-after-init \
    --log-level=info

# Wait for initialization to complete (5-10 minutes on first run)
# You should see: "Initiating shutdown" and "Server stopped" at the end
```

#### 8.6.2 Start Odoo in Development Mode

```bash
# Start Odoo with auto-reload enabled
./odoo/odoo-bin \
    -c odoo.conf \
    --dev=all \
    --log-level=debug

# Alternative: Use the full command with explicit parameters
# ./odoo/odoo-bin \
#     --database=smart_distribution_dev \
#     --db_user=odoo \
#     --db_password=odoo_dev_password_2026 \
#     --db_host=localhost \
#     --db_port=5432 \
#     --addons-path=./custom_addons,./odoo/addons \
#     --xmlrpc-port=8069 \
#     --dev=all \
#     --log-level=debug
```

#### 8.6.3 Access Odoo Web Interface

1. Open browser: `http://localhost:8069`
2. You should see the Odoo database selector
3. Select `smart_distribution_dev` database
4. Login with default credentials:
   - Email: `admin`
   - Password: `admin`

#### 8.6.4 Change Default Admin Password

**IMPORTANT:** Change the default admin password immediately:

1. Log in with `admin` / `admin`
2. Go to Settings → Users & Companies → Users
3. Click on "Administrator"
4. Click "Change Password"
5. Enter new secure password
6. Save

---

## 9. GIT AND GITHUB SETUP

### 9.1 Git Installation and Configuration

#### 9.1.1 Verify Git Installation

```bash
# Git should already be installed from Section 3.2.2
git --version
# Output: git version 2.40.x or higher
```

#### 9.1.2 Configure Git User

```bash
# Set global user name
git config --global user.name "Your Full Name"

# Set global email
git config --global user.email "your.email@smartdistribution.local"

# Set default branch name
git config --global init.defaultBranch main

# Set default editor
git config --global core.editor "code --wait"

# Enable automatic line ending handling
git config --global core.autocrlf input

# Enable color output
git config --global color.ui auto

# Configure push behavior
git config --global push.default simple

# Configure pull behavior (rebase instead of merge)
git config --global pull.rebase true

# Configure credential helper
git config --global credential.helper cache
git config --global credential.helper 'cache --timeout=3600'

# Verify configuration
git config --global --list
```

#### 9.1.3 Configure Git Aliases

```bash
# Add useful aliases
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.last "log -1 HEAD --stat"
git config --global alias.unstage "reset HEAD --"
git config --global alias.visual "!gitk"
```

### 9.2 SSH Key Generation and Setup

#### 9.2.1 Generate SSH Key

```bash
# Generate new SSH key (Ed25519 algorithm recommended)
ssh-keygen -t ed25519 -C "your.email@smartdistribution.local"

# If Ed25519 is not supported, use RSA:
# ssh-keygen -t rsa -b 4096 -C "your.email@smartdistribution.local"

# When prompted:
# Enter file: Press Enter (accept default)
# Enter passphrase: Enter a secure passphrase (recommended)

# Start SSH agent
eval "$(ssh-agent -s)"

# Add key to agent
ssh-add ~/.ssh/id_ed25519
```

#### 9.2.2 Add SSH Key to GitHub

```bash
# Copy SSH public key to clipboard
cat ~/.ssh/id_ed25519.pub
# Copy the output

# Or use xclip (if installed)
# sudo apt install xclip
# xclip -selection clipboard < ~/.ssh/id_ed25519.pub
```

1. Go to GitHub → Settings → SSH and GPG keys
2. Click "New SSH key"
3. Title: "Smart Distribution ERP Dev Workstation"
4. Key type: Authentication Key
5. Paste the copied public key
6. Click "Add SSH key"

#### 9.2.3 Test SSH Connection

```bash
# Test connection to GitHub
ssh -T git@github.com

# You should see:
# Hi username! You've successfully authenticated, but GitHub does not provide shell access.
```

### 9.3 GitHub Account Setup

#### 9.3.1 Configure GitHub Access

Ensure you have access to:
- Smart Distribution ERP organization/repository
- Required repositories (if multiple)
- Team permissions

#### 9.3.2 Configure GitHub CLI (Optional)

```bash
# Install GitHub CLI
type -p curl >/dev/null || sudo apt install curl -y
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg \
&& sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg \
&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
&& sudo apt update \
&& sudo apt install gh -y

# Authenticate
gh auth login
# Follow prompts: GitHub.com, SSH, yes to login

# Verify
gh auth status
```

### 9.4 Repository Cloning

#### 9.4.1 Clone Smart Distribution ERP Repository

```bash
# Navigate to projects directory
cd ~/projects

# Clone the main repository (replace with actual repository URL)
git clone git@github.com:smart-distribution/smart-distribution-erp.git

# Or if using HTTPS:
# git clone https://github.com/smart-distribution/smart-distribution-erp.git

# Navigate to repository
cd smart-distribution-erp

# Check remote URLs
git remote -v

# Verify repository structure
ls -la
```

#### 9.4.2 Add Odoo as Upstream (if needed)

```bash
# Add official Odoo repository as upstream
git remote add upstream https://github.com/odoo/odoo.git

# Fetch upstream branches
git fetch upstream

# Verify
git remote -v
```

### 9.5 Git Workflow Setup

#### 9.5.1 Configure Branch Protection Locally

```bash
# Configure git to prevent accidental force pushes
git config --global alias.pushf "push --force-with-lease"

# Configure pre-push hook (if custom hooks directory)
mkdir -p ~/.git-hooks
git config --global core.hooksPath ~/.git-hooks

# Create pre-push hook
cat > ~/.git-hooks/pre-push << 'EOF'
#!/bin/bash

# Prevent push to main branch directly
protected_branch='main'
current_branch=$(git symbolic-ref HEAD | sed -e 's,.*/\(.*\),\1,')

if [ $protected_branch = $current_branch ]
then
    echo "Direct push to main branch is not allowed"
    echo "Please create a feature branch and submit a pull request"
    exit 1
fi

exit 0
EOF

chmod +x ~/.git-hooks/pre-push
```

#### 9.5.2 Git Ignore Template

Create/update `.gitignore` in project root:

```gitignore
# =============================================================================
# Smart Distribution ERP - Git Ignore
# =============================================================================

# -----------------------------------------------------------------------------
# Python
# -----------------------------------------------------------------------------
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# -----------------------------------------------------------------------------
# Virtual Environment
# -----------------------------------------------------------------------------
venv/
ENV/
env/
.venv

# -----------------------------------------------------------------------------
# IDEs
# -----------------------------------------------------------------------------
.idea/
.vscode/
*.swp
*.swo
*~
.DS_Store

# -----------------------------------------------------------------------------
# Odoo Specific
# -----------------------------------------------------------------------------
# Filestore
filestore/

# Logs
logs/
*.log

# Sessions
sessions/

# Attachments (if stored locally)
*~
*.swp

# Odoo configuration with passwords
odoo.conf.backup
*.conf.bak

# -----------------------------------------------------------------------------
# Database
# -----------------------------------------------------------------------------
*.dump
*.sql
*.sqlite
*.db

# -----------------------------------------------------------------------------
# Testing
# -----------------------------------------------------------------------------
.coverage
.tox/
.pytest_cache/
htmlcov/

# -----------------------------------------------------------------------------
# Environment
# -----------------------------------------------------------------------------
.env
.env.local
.env.*.local

# -----------------------------------------------------------------------------
# Documentation Build
# -----------------------------------------------------------------------------
docs/_build/

# -----------------------------------------------------------------------------
# Node.js (if any frontend build tools)
# -----------------------------------------------------------------------------
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# -----------------------------------------------------------------------------
# Temporary Files
# -----------------------------------------------------------------------------
tmp/
temp/
*.tmp
*.temp
```



---

## 10. DOCKER AND DOCKER COMPOSE SETUP

### 10.1 Docker Installation

#### 10.1.1 Install Docker Engine on Ubuntu

```bash
# Remove any old versions
for pkg in docker.io docker-doc docker-compose docker-compose-v2 podman-docker containerd runc; do sudo apt remove $pkg; done

# Update package index
sudo apt update

# Install prerequisites
sudo apt install -y ca-certificates curl gnupg

# Add Docker's official GPG key
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg

# Add Docker repository
echo \
  "deb [arch="$(dpkg --print-architecture)" signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  "$(. /etc/os-release && echo "$VERSION_CODENAME")" stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Update package index again
sudo apt update

# Install Docker Engine
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Verify installation
sudo docker --version
# Output: Docker version 24.x.x

sudo docker compose version
# Output: Docker Compose version v2.x.x
```

#### 10.1.2 Configure Docker for Non-Root User

```bash
# Create docker group (if not exists)
sudo groupadd docker 2>/dev/null || true

# Add current user to docker group
sudo usermod -aG docker $USER

# Apply group membership (logout and login, or use):
newgrp docker

# Verify
sudo docker run hello-world
```

#### 10.1.3 Configure Docker Daemon (Optional)

```bash
# Create Docker daemon configuration
sudo mkdir -p /etc/docker
sudo tee /etc/docker/daemon.json << 'EOF'
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3"
  },
  "storage-driver": "overlay2",
  "features": {
    "buildkit": true
  }
}
EOF

# Restart Docker
sudo systemctl restart docker
```

### 10.2 Docker Compose Installation

Docker Compose is now included with Docker Engine as a plugin. If you need the standalone version:

```bash
# Install standalone docker-compose (usually not needed)
sudo apt install -y docker-compose
```

### 10.3 Docker Configuration for Odoo

#### 10.3.1 Create Odoo Dockerfile

Create `~/projects/smart-distribution-erp/Dockerfile`:

```dockerfile
# =============================================================================
# Smart Distribution ERP - Odoo 19 Development Dockerfile
# =============================================================================

FROM ubuntu:24.04

# -----------------------------------------------------------------------------
# Metadata
# -----------------------------------------------------------------------------
LABEL maintainer="Smart Distribution Team <dev@smartdistribution.local>"
LABEL version="1.0"
LABEL description="Odoo 19 Development Environment"

# -----------------------------------------------------------------------------
# Environment Variables
# -----------------------------------------------------------------------------
ENV ODOO_VERSION=19.0
ENV ODOO_USER=odoo
ENV ODOO_HOME=/opt/odoo
ENV ODOO_CONFIG=/etc/odoo/odoo.conf
ENV ODOO_PORT=8069
ENV ODOO_LONGPOLLING_PORT=8072

# Prevent interactive prompts during build
ENV DEBIAN_FRONTEND=noninteractive

# -----------------------------------------------------------------------------
# System Dependencies
# -----------------------------------------------------------------------------
RUN apt-get update && apt-get install -y --no-install-recommends \
    # Build tools
    build-essential \
    gcc \
    g++ \
    make \
    # Python
    python3.11 \
    python3.11-dev \
    python3.11-venv \
    python3-pip \
    # Database
    libpq-dev \
    # XML processing
    libxml2-dev \
    libxslt1-dev \
    libxmlsec1-dev \
    libxmlsec1-openssl \
    # LDAP
    libsasl2-dev \
    libldap2-dev \
    libssl-dev \
    # Images
    libjpeg-dev \
    libpng-dev \
    libfreetype6-dev \
    zlib1g-dev \
    # Other
    git \
    curl \
    wget \
    nodejs \
    npm \
    # wkhtmltopdf dependencies
    fontconfig \
    libx11-6 \
    libxcb1 \
    libxext6 \
    libxrender1 \
    xfonts-75dpi \
    xfonts-base \
    # Cleanup
    && rm -rf /var/lib/apt/lists/*

# Install wkhtmltopdf
RUN wget -q https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltox_0.12.6.1-3.jammy_amd64.deb \
    && dpkg -i wkhtmltox_0.12.6.1-3.jammy_amd64.deb \
    && apt-get install -f -y \
    && rm wkhtmltox_0.12.6.1-3.jammy_amd64.deb

# -----------------------------------------------------------------------------
# Create Odoo User
# -----------------------------------------------------------------------------
RUN useradd -m -d ${ODOO_HOME} -U -r -s /bin/bash ${ODOO_USER} \
    && mkdir -p /var/lib/odoo /etc/odoo /var/log/odoo \
    && chown -R ${ODOO_USER}:${ODOO_USER} /var/lib/odoo /etc/odoo /var/log/odoo

# -----------------------------------------------------------------------------
# Install Node.js dependencies
# -----------------------------------------------------------------------------
RUN npm install -g less less-plugin-clean-css rtlcss

# -----------------------------------------------------------------------------
# Install Python Dependencies
# -----------------------------------------------------------------------------
COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt

# -----------------------------------------------------------------------------
# Clone Odoo Source
# -----------------------------------------------------------------------------
USER ${ODOO_USER}
RUN git clone --depth 1 --branch ${ODOO_VERSION} https://github.com/odoo/odoo.git ${ODOO_HOME}/odoo

# -----------------------------------------------------------------------------
# Copy Configuration
# -----------------------------------------------------------------------------
COPY --chown=${ODOO_USER}:${ODOO_USER} docker/odoo.conf ${ODOO_CONFIG}

# -----------------------------------------------------------------------------
# Create Directory Structure
# -----------------------------------------------------------------------------
RUN mkdir -p ${ODOO_HOME}/custom_addons \
    ${ODOO_HOME}/enterprise_addons \
    ${ODOO_HOME}/logs \
    ${ODOO_HOME}/filestore

# -----------------------------------------------------------------------------
# Expose Ports
# -----------------------------------------------------------------------------
EXPOSE ${ODOO_PORT} ${ODOO_LONGPOLLING_PORT}

# -----------------------------------------------------------------------------
# Set Working Directory
# -----------------------------------------------------------------------------
WORKDIR ${ODOO_HOME}

# -----------------------------------------------------------------------------
# Entrypoint and Command
# -----------------------------------------------------------------------------
COPY --chown=${ODOO_USER}:${ODOO_USER} docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
CMD ["odoo"]
```

#### 10.3.2 Create Docker Entrypoint Script

Create `~/projects/smart-distribution-erp/docker/entrypoint.sh`:

```bash
#!/bin/bash

# =============================================================================
# Odoo Docker Entrypoint Script
# =============================================================================

set -e

# Wait for PostgreSQL to be ready
echo "Waiting for PostgreSQL..."
until PGPASSWORD=$DB_PASSWORD psql -h "$DB_HOST" -U "$DB_USER" -d postgres -c '\q'; do
    echo "PostgreSQL is unavailable - sleeping"
    sleep 1
done
echo "PostgreSQL is up - continuing"

# Set default values
: "${DB_HOST:=db}"
: "${DB_PORT:=5432}"
: "${DB_NAME:=postgres}"
: "${DB_USER:=odoo}"
: "${DB_PASSWORD:=odoo}"

# Update configuration file with environment variables
if [ -f "$ODOO_CONFIG" ]; then
    echo "Updating Odoo configuration..."
    
    # Database settings
    sed -i "s/db_host = .*/db_host = $DB_HOST/" "$ODOO_CONFIG"
    sed -i "s/db_port = .*/db_port = $DB_PORT/" "$ODOO_CONFIG"
    sed -i "s/db_user = .*/db_user = $DB_USER/" "$ODOO_CONFIG"
    sed -i "s/db_password = .*/db_password = $DB_PASSWORD/" "$ODOO_CONFIG"
fi

# Execute the provided command
if [ "$1" = 'odoo' ]; then
    shift
    exec /opt/odoo/odoo/odoo-bin -c "$ODOO_CONFIG" "$@"
elif [ "$1" = 'odoo-shell' ]; then
    shift
    exec /opt/odoo/odoo/odoo-bin shell -c "$ODOO_CONFIG" "$@"
else
    exec "$@"
fi
```

```bash
# Make entrypoint executable
chmod +x ~/projects/smart-distribution-erp/docker/entrypoint.sh
```

### 10.4 Docker Compose Configuration

#### 10.4.1 Create Main Docker Compose File

Create `~/projects/smart-distribution-erp/docker-compose.yml`:

```yaml
# =============================================================================
# Smart Distribution ERP - Docker Compose Configuration
# Development Environment
# =============================================================================

version: '3.8'

services:
  # ---------------------------------------------------------------------------
  # PostgreSQL Database
  # ---------------------------------------------------------------------------
  db:
    image: postgres:15-alpine
    container_name: smart_distribution_db
    restart: unless-stopped
    environment:
      POSTGRES_DB: postgres
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: odoo_dev_password_2026
      PGDATA: /var/lib/postgresql/data/pgdata
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./docker/postgres/init:/docker-entrypoint-initdb.d
    ports:
      - "5432:5432"
    networks:
      - smart_distribution_network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo"]
      interval: 5s
      timeout: 5s
      retries: 5

  # ---------------------------------------------------------------------------
  # Odoo Application
  # ---------------------------------------------------------------------------
  odoo:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: smart_distribution_odoo
    restart: unless-stopped
    depends_on:
      db:
        condition: service_healthy
    environment:
      DB_HOST: db
      DB_PORT: 5432
      DB_NAME: smart_distribution_dev
      DB_USER: odoo
      DB_PASSWORD: odoo_dev_password_2026
      ODOO_RC: /etc/odoo/odoo.conf
    volumes:
      - ./custom_addons:/opt/odoo/custom_addons:rw
      - ./enterprise_addons:/opt/odoo/enterprise_addons:ro
      - odoo_data:/var/lib/odoo
      - odoo_logs:/var/log/odoo
      - ./docker/odoo.conf:/etc/odoo/odoo.conf:ro
    ports:
      - "8069:8069"
      - "8072:8072"
    networks:
      - smart_distribution_network
    command: ["odoo", "--dev=all"]

  # ---------------------------------------------------------------------------
  # pgAdmin (Database Management)
  # ---------------------------------------------------------------------------
  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: smart_distribution_pgadmin
    restart: unless-stopped
    depends_on:
      - db
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@smartdistribution.local
      PGADMIN_DEFAULT_PASSWORD: pgadmin_secure_2026
      PGADMIN_CONFIG_SERVER_MODE: 'False'
    volumes:
      - pgadmin_data:/var/lib/pgadmin
    ports:
      - "5050:80"
    networks:
      - smart_distribution_network

  # ---------------------------------------------------------------------------
  # Mailhog (Email Testing)
  # ---------------------------------------------------------------------------
  mailhog:
    image: mailhog/mailhog:latest
    container_name: smart_distribution_mailhog
    restart: unless-stopped
    ports:
      - "1025:1025"  # SMTP
      - "8025:8025"  # Web UI
    networks:
      - smart_distribution_network

# -----------------------------------------------------------------------------
# Volumes
# -----------------------------------------------------------------------------
volumes:
  postgres_data:
    driver: local
  odoo_data:
    driver: local
  odoo_logs:
    driver: local
  pgadmin_data:
    driver: local

# -----------------------------------------------------------------------------
# Networks
# -----------------------------------------------------------------------------
networks:
  smart_distribution_network:
    driver: bridge
```

#### 10.4.2 Create Docker-Specific Odoo Configuration

Create `~/projects/smart-distribution-erp/docker/odoo.conf`:

```ini
; Odoo Configuration for Docker Environment
[options]
admin_passwd = master_admin_2026_secure
db_host = db
db_port = 5432
db_user = odoo
db_password = odoo_dev_password_2026
db_maxconn = 64
dbfilter = ^smart_.*$

; Server settings
xmlrpc_interface = 
netrpc_interface = 
xmlrpc_port = 8069
longpolling_port = 8072
workers = 0

; Resource limits
limit_request = 8192
limit_memory_soft = 2147483648
limit_memory_hard = 2684354560
limit_time_cpu = 600
limit_time_real = 1200

; Logging
log_level = debug
logfile = /var/log/odoo/odoo.log

; Addons paths
addons_path = /opt/odoo/custom_addons,/opt/odoo/enterprise_addons,/opt/odoo/odoo/addons

; Filestore
data_dir = /var/lib/odoo

; Session settings
session_timeout = 604800

; Development settings
auto_reload = True
```

#### 10.4.3 Create PostgreSQL Initialization Script

Create `~/projects/smart-distribution-erp/docker/postgres/init/01-create-databases.sh`:

```bash
#!/bin/bash
set -e

# Create development database
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    CREATE DATABASE smart_distribution_dev OWNER odoo;
    CREATE DATABASE smart_distribution_test OWNER odoo;
    GRANT ALL PRIVILEGES ON DATABASE smart_distribution_dev TO odoo;
    GRANT ALL PRIVILEGES ON DATABASE smart_distribution_test TO odoo;
EOSQL

echo "Databases created successfully!"
```

```bash
chmod +x ~/projects/smart-distribution-erp/docker/postgres/init/01-create-databases.sh
```

### 10.5 Container Management Commands

#### 10.5.1 Build and Start Containers

```bash
# Navigate to project directory
cd ~/projects/smart-distribution-erp

# Build Docker images
docker-compose build

# Start all services in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f odoo
docker-compose logs -f db
```

#### 10.5.2 Common Docker Commands

```bash
# Stop all containers
docker-compose down

# Stop and remove volumes (CAUTION: deletes data)
docker-compose down -v

# Restart specific service
docker-compose restart odoo

# Scale Odoo instances (if workers > 0)
docker-compose up -d --scale odoo=2

# Execute command in running container
docker-compose exec odoo bash
docker-compose exec db psql -U odoo -d smart_distribution_dev

# View container status
docker-compose ps

# View resource usage
docker-compose top

# Update images
docker-compose pull
docker-compose up -d
```

#### 10.5.3 Initialize Database in Docker

```bash
# Initialize database with base module
docker-compose run --rm odoo \
    odoo --stop-after-init \
    --database=smart_distribution_dev \
    --init=base

# Install Smart Distribution base module
docker-compose run --rm odoo \
    odoo --stop-after-init \
    --database=smart_distribution_dev \
    --init=smart_distribution_base
```

---

## 11. DEVELOPMENT DATABASE SETUP

### 11.1 Demo Database Creation

#### 11.1.1 Create Database with Demo Data

```bash
# Using native installation
cd ~/projects/smart-distribution-erp
source venv/bin/activate

# Create database with demo data
./odoo/odoo-bin \
    -c odoo.conf \
    --database=smart_distribution_demo \
    --init=base,sale,purchase,stock,account,crm,project \
    --without-demo=False \
    --stop-after-init

# Or using Docker
docker-compose run --rm odoo \
    odoo --stop-after-init \
    --database=smart_distribution_demo \
    --init=base,sale,purchase,stock,account,crm,project \
    --without-demo=False
```

#### 11.1.2 Configure Multiple Databases

Update `odoo.conf` to support multiple databases:

```ini
[options]
; Allow selecting any database (use with caution in production)
dbfilter = .*

; Or use specific list
; db_name = smart_distribution_dev,smart_distribution_demo,smart_distribution_test
```

### 11.2 Sample Data Loading

#### 11.2.1 Create Data Loading Script

Create `~/projects/smart-distribution-erp/scripts/load_sample_data.py`:

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sample Data Loader for Smart Distribution ERP
"""

import xmlrpc.client
import sys

# Configuration
URL = 'http://localhost:8069'
DB = 'smart_distribution_dev'
USERNAME = 'admin'
PASSWORD = 'admin'

def connect():
    """Connect to Odoo XML-RPC API"""
    common = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/common')
    uid = common.authenticate(DB, USERNAME, PASSWORD, {})
    if not uid:
        print("Authentication failed!")
        sys.exit(1)
    
    models = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/object')
    return uid, models

def create_partners(uid, models):
    """Create sample partners"""
    partners = [
        {
            'name': 'Acme Distribution Corp',
            'is_company': True,
            'street': '123 Business Ave',
            'city': 'New York',
            'zip': '10001',
            'country_id': models.execute_kw(DB, uid, PASSWORD,
                'res.country', 'search', [['|', ['code', '=', 'US'], ['name', '=', 'United States']]])[0],
            'email': 'contact@acmedist.com',
            'phone': '+1-555-0100',
        },
        {
            'name': 'Global Supply Chain Ltd',
            'is_company': True,
            'street': '456 Commerce St',
            'city': 'Los Angeles',
            'zip': '90001',
            'country_id': models.execute_kw(DB, uid, PASSWORD,
                'res.country', 'search', [['|', ['code', '=', 'US'], ['name', '=', 'United States']]])[0],
            'email': 'info@globalsupply.com',
            'phone': '+1-555-0200',
        },
        {
            'name': 'Metro Retail Solutions',
            'is_company': True,
            'street': '789 Market Blvd',
            'city': 'Chicago',
            'zip': '60601',
            'country_id': models.execute_kw(DB, uid, PASSWORD,
                'res.country', 'search', [['|', ['code', '=', 'US'], ['name', '=', 'United States']]])[0],
            'email': 'orders@metrorts.com',
            'phone': '+1-555-0300',
        },
    ]
    
    partner_ids = []
    for partner_data in partners:
        try:
            partner_id = models.execute_kw(DB, uid, PASSWORD,
                'res.partner', 'create', [partner_data])
            partner_ids.append(partner_id)
            print(f"Created partner: {partner_data['name']} (ID: {partner_id})")
        except Exception as e:
            print(f"Error creating partner {partner_data['name']}: {e}")
    
    return partner_ids

def create_warehouses(uid, models):
    """Create sample warehouses"""
    # Get the first location
    location_ids = models.execute_kw(DB, uid, PASSWORD,
        'stock.location', 'search', [['usage', '=', 'internal']], {'limit': 1})
    
    if not location_ids:
        print("No internal locations found!")
        return []
    
    # Note: In a real implementation, you would create proper warehouses
    # This is simplified for demonstration
    print("Warehouses would be created here...")
    return []

def main():
    print("=" * 60)
    print("Smart Distribution ERP - Sample Data Loader")
    print("=" * 60)
    
    print(f"\nConnecting to {URL}...")
    uid, models = connect()
    print(f"Authenticated as user ID: {uid}")
    
    print("\nCreating sample partners...")
    partners = create_partners(uid, models)
    
    print("\nCreating sample warehouses...")
    warehouses = create_warehouses(uid, models)
    
    print("\n" + "=" * 60)
    print("Sample data loading completed!")
    print(f"Created {len(partners)} partners")
    print("=" * 60)

if __name__ == '__main__':
    main()
```

```bash
# Make script executable
chmod +x ~/projects/smart-distribution-erp/scripts/load_sample_data.py

# Run data loader
python3 ~/projects/smart-distribution-erp/scripts/load_sample_data.py
```

### 11.3 Database Backup/Restore

#### 11.3.1 Backup Script

Create `~/projects/smart-distribution-erp/scripts/backup_db.sh`:

```bash
#!/bin/bash
# =============================================================================
# Database Backup Script for Smart Distribution ERP
# =============================================================================

# Configuration
DB_NAME="${1:-smart_distribution_dev}"
BACKUP_DIR="${2:-$HOME/projects/smart-distribution-erp/backups}"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="${BACKUP_DIR}/${DB_NAME}_${DATE}.dump"

# Create backup directory
mkdir -p "$BACKUP_DIR"

echo "========================================"
echo "Smart Distribution ERP Database Backup"
echo "========================================"
echo "Database: $DB_NAME"
echo "Backup File: $BACKUP_FILE"
echo "========================================"

# Perform backup
echo "Starting backup..."
pg_dump -h localhost -U odoo -Fc "$DB_NAME" > "$BACKUP_FILE"

if [ $? -eq 0 ]; then
    echo "Backup completed successfully!"
    echo "File size: $(du -h "$BACKUP_FILE" | cut -f1)"
    
    # Compress backup
    echo "Compressing backup..."
    gzip "$BACKUP_FILE"
    echo "Compressed file: ${BACKUP_FILE}.gz"
    echo "Compressed size: $(du -h "${BACKUP_FILE}.gz" | cut -f1)"
    
    # Keep only last 10 backups
    echo "Cleaning up old backups..."
    ls -t "$BACKUP_DIR"/*.gz 2>/dev/null | tail -n +11 | xargs -r rm
    
    echo "========================================"
    echo "Backup process completed!"
    echo "========================================"
else
    echo "ERROR: Backup failed!"
    exit 1
fi
```

#### 11.3.2 Restore Script

Create `~/projects/smart-distribution-erp/scripts/restore_db.sh`:

```bash
#!/bin/bash
# =============================================================================
# Database Restore Script for Smart Distribution ERP
# =============================================================================

# Configuration
BACKUP_FILE="$1"
DB_NAME="${2:-smart_distribution_dev}"

if [ -z "$BACKUP_FILE" ]; then
    echo "Usage: $0 <backup_file> [database_name]"
    echo "Example: $0 backups/smart_distribution_dev_20260101_120000.dump.gz"
    exit 1
fi

if [ ! -f "$BACKUP_FILE" ]; then
    echo "ERROR: Backup file not found: $BACKUP_FILE"
    exit 1
fi

echo "========================================"
echo "Smart Distribution ERP Database Restore"
echo "========================================"
echo "Backup File: $BACKUP_FILE"
echo "Target Database: $DB_NAME"
echo "========================================"

# Warning and confirmation
echo ""
echo "WARNING: This will OVERWRITE the existing database!"
echo "All current data in '$DB_NAME' will be lost!"
echo ""
read -p "Are you sure you want to continue? (yes/no): " confirm

if [ "$confirm" != "yes" ]; then
    echo "Restore cancelled."
    exit 0
fi

# Handle compressed files
if [[ "$BACKUP_FILE" == *.gz ]]; then
    echo "Decompressing backup..."
    gunzip -k "$BACKUP_FILE" 2>/dev/null || gunzip -c "$BACKUP_FILE" > "${BACKUP_FILE%.gz}"
    BACKUP_FILE="${BACKUP_FILE%.gz}"
fi

# Drop existing database
echo "Dropping existing database (if exists)..."
dropdb -h localhost -U odoo --if-exists "$DB_NAME"

# Create new database
echo "Creating new database..."
createdb -h localhost -U odoo -O odoo "$DB_NAME"

# Restore database
echo "Restoring from backup..."
pg_restore -h localhost -U odoo -d "$DB_NAME" --no-owner --role=odoo "$BACKUP_FILE"

if [ $? -eq 0 ]; then
    echo "========================================"
    echo "Restore completed successfully!"
    echo "========================================"
else
    echo "WARNING: Restore completed with warnings."
    echo "Some errors are normal and can be ignored."
fi

# Cleanup decompressed file
if [[ "$1" == *.gz ]]; then
    rm -f "$BACKUP_FILE"
fi
```

```bash
# Make scripts executable
chmod +x ~/projects/smart-distribution-erp/scripts/*.sh

# Add to PATH
echo 'export PATH="$HOME/projects/smart-distribution-erp/scripts:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

---

## 12. TESTING THE DEVELOPMENT ENVIRONMENT

### 12.1 Environment Verification Checklist

#### 12.1.1 Pre-Flight Checks

Run this comprehensive verification checklist:

```bash
#!/bin/bash
# =============================================================================
# Development Environment Verification Script
# =============================================================================

echo "========================================"
echo "Smart Distribution ERP"
echo "Development Environment Verification"
echo "========================================"

ERRORS=0

# Function to check command
check_command() {
    if command -v "$1" &> /dev/null; then
        echo "✓ $1 is installed"
        return 0
    else
        echo "✗ $1 is NOT installed"
        ((ERRORS++))
        return 1
    fi
}

# Function to check service
check_service() {
    if systemctl is-active --quiet "$1" 2>/dev/null; then
        echo "✓ $1 service is running"
        return 0
    else
        echo "✗ $1 service is NOT running"
        ((ERRORS++))
        return 1
    fi
}

echo ""
echo "1. Checking System Tools..."
check_command git
check_command curl
check_command wget

echo ""
echo "2. Checking Python Environment..."
check_command python3.11
if check_command python3.11; then
    PYTHON_VERSION=$(python3.11 --version)
    echo "  Version: $PYTHON_VERSION"
fi

# Check virtual environment
if [ -d "$HOME/projects/smart-distribution-erp/venv" ]; then
    echo "✓ Virtual environment exists"
    if [ -n "$VIRTUAL_ENV" ]; then
        echo "✓ Virtual environment is activated"
    else
        echo "⚠ Virtual environment exists but not activated"
    fi
else
    echo "✗ Virtual environment NOT found"
    ((ERRORS++))
fi

echo ""
echo "3. Checking PostgreSQL..."
check_service postgresql
if check_service postgresql; then
    PG_VERSION=$(psql --version | head -n1)
    echo "  $PG_VERSION"
    
    # Test database connection
    if psql -h localhost -U odoo -d smart_distribution_dev -c "SELECT 1;" &>/dev/null; then
        echo "✓ Database connection successful"
    else
        echo "✗ Database connection FAILED"
        ((ERRORS++))
    fi
fi

echo ""
echo "4. Checking Odoo Installation..."
if [ -d "$HOME/projects/smart-distribution-erp/odoo" ]; then
    echo "✓ Odoo source code exists"
    ODOO_VERSION=$(cat "$HOME/projects/smart-distribution-erp/odoo/odoo/release.py" 2>/dev/null | grep "version_info" | head -n1 || echo "Version unknown")
    echo "  $ODOO_VERSION"
else
    echo "✗ Odoo source code NOT found"
    ((ERRORS++))
fi

echo ""
echo "5. Checking Custom Addons..."
if [ -d "$HOME/projects/smart-distribution-erp/custom_addons" ]; then
    echo "✓ Custom addons directory exists"
    MODULE_COUNT=$(find "$HOME/projects/smart-distribution-erp/custom_addons" -name "__manifest__.py" | wc -l)
    echo "  Modules found: $MODULE_COUNT"
else
    echo "✗ Custom addons directory NOT found"
    ((ERRORS++))
fi

echo ""
echo "6. Checking Configuration Files..."
if [ -f "$HOME/projects/smart-distribution-erp/odoo.conf" ]; then
    echo "✓ Odoo configuration file exists"
else
    echo "✗ Odoo configuration file NOT found"
    ((ERRORS++))
fi

echo ""
echo "7. Checking VS Code..."
check_command code

echo ""
echo "8. Checking Docker (Optional)..."
if check_command docker; then
    DOCKER_VERSION=$(docker --version)
    echo "  $DOCKER_VERSION"
    
    if check_command docker-compose; then
        COMPOSE_VERSION=$(docker-compose --version 2>/dev/null || docker compose version)
        echo "  $COMPOSE_VERSION"
    fi
fi

echo ""
echo "========================================"
if [ $ERRORS -eq 0 ]; then
    echo "✓ ALL CHECKS PASSED"
    echo "Your development environment is ready!"
    exit 0
else
    echo "✗ $ERRORS CHECK(S) FAILED"
    echo "Please review the errors above."
    exit 1
fi
echo "========================================"
```

Save as `~/projects/smart-distribution-erp/scripts/verify_env.sh` and run:

```bash
chmod +x ~/projects/smart-distribution-erp/scripts/verify_env.sh
~/projects/smart-distribution-erp/scripts/verify_env.sh
```

### 12.2 Create a Test Module

#### 12.2.1 Create Hello World Module

```bash
# Create test module
cd ~/projects/smart-distribution-erp/custom_addons
mkdir -p test_hello_world/models
mkdir -p test_hello_world/views
mkdir -p test_hello_world/security

# Create __init__.py
cat > test_hello_world/__init__.py << 'EOF'
# -*- coding: utf-8 -*-
from . import models
EOF

# Create __manifest__.py
cat > test_hello_world/__manifest__.py << 'EOF'
# -*- coding: utf-8 -*-
{
    'name': 'Hello World Test',
    'version': '1.0.0',
    'category': 'Test',
    'summary': 'Test module for environment verification',
    'description': """
        Simple test module to verify development environment.
    """,
    'author': 'Smart Distribution Team',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/hello_world_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
EOF

# Create models
cat > test_hello_world/models/__init__.py << 'EOF'
# -*- coding: utf-8 -*-
from . import hello_world
EOF

cat > test_hello_world/models/hello_world.py << 'EOF'
# -*- coding: utf-8 -*-

from odoo import models, fields, api


class HelloWorld(models.Model):
    _name = 'test.hello.world'
    _description = 'Hello World Test Model'
    
    name = fields.Char(string='Name', required=True)
    message = fields.Text(string='Message', default='Hello, Smart Distribution ERP!')
    active = fields.Boolean(string='Active', default=True)
    create_date = fields.Datetime(string='Created On', readonly=True)
    
    @api.model
    def get_welcome_message(self):
        """Return welcome message"""
        return {
            'message': 'Welcome to Smart Distribution ERP!',
            'status': 'success',
            'version': '19.0',
        }
EOF

# Create security
cat > test_hello_world/security/ir.model.access.csv << 'EOF'
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_test_hello_world_user,test.hello.world.user,model_test_hello_world,base.group_user,1,1,1,1
EOF

# Create views
cat > test_hello_world/views/hello_world_views.xml << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data>
        <!-- Tree View -->
        <record id="view_test_hello_world_tree" model="ir.ui.view">
            <field name="name">test.hello.world.tree</field>
            <field name="model">test.hello.world</field>
            <field name="arch" type="xml">
                <tree>
                    <field name="name"/>
                    <field name="message"/>
                    <field name="create_date"/>
                </tree>
            </field>
        </record>

        <!-- Form View -->
        <record id="view_test_hello_world_form" model="ir.ui.view">
            <field name="name">test.hello.world.form</field>
            <field name="model">test.hello.world</field>
            <field name="arch" type="xml">
                <form>
                    <sheet>
                        <group>
                            <field name="name"/>
                            <field name="message"/>
                            <field name="active"/>
                        </group>
                    </sheet>
                </form>
            </field>
        </record>

        <!-- Action -->
        <record id="action_test_hello_world" model="ir.actions.act_window">
            <field name="name">Hello World</field>
            <field name="res_model">test.hello.world</field>
            <field name="view_mode">tree,form</field>
        </record>

        <!-- Menu -->
        <menuitem id="menu_test_hello_world_root"
                  name="Hello World Test"
                  sequence="999"/>
        
        <menuitem id="menu_test_hello_world"
                  name="Test Records"
                  parent="menu_test_hello_world_root"
                  action="action_test_hello_world"
                  sequence="10"/>
    </data>
</odoo>
EOF

echo "Hello World test module created successfully!"
```

#### 12.2.2 Install and Test Module

```bash
# Start Odoo with test module installation
cd ~/projects/smart-distribution-erp
source venv/bin/activate

./odoo/odoo-bin \
    -c odoo.conf \
    --database=smart_distribution_dev \
    --init=test_hello_world \
    --stop-after-init

# Start Odoo for testing
./odoo/odoo-bin -c odoo.conf --dev=all
```

### 12.3 Run Odoo in Development Mode

#### 12.3.1 Development Mode Options

```bash
# Full development mode (auto-reload, XML debugging, etc.)
./odoo/odoo-bin -c odoo.conf --dev=all

# Specific development features
./odoo/odoo-bin -c odoo.conf --dev=reload,xml

# Available options:
# - reload: Auto-reload Python files
# - xml: XML debugging (view validation)
# - qweb: QWeb debugging
# - werkzeug: Werkzeug debugger
# - all: Enable all features
```

#### 12.3.2 Useful Development Flags

```bash
# Don't update modules on startup (faster)
./odoo/odoo-bin -c odoo.conf --dev=all --no-update

# Update specific modules only
./odoo/odoo-bin -c odoo.conf --dev=all -u test_hello_world

# Increase log level for debugging
./odoo/odoo-bin -c odoo.conf --dev=all --log-level=debug_sql

# Save database state on shutdown
./odoo/odoo-bin -c odoo.conf --dev=all --stop-after-init

# Run tests
./odoo/odoo-bin -c odoo.conf --test-enable --stop-after-init -u test_hello_world
```

### 12.4 Verify Database Connection

#### 12.4.1 Test Database Connection

```bash
# Using psql
psql -h localhost -U odoo -d smart_distribution_dev -c "SELECT version();"

# List tables
psql -h localhost -U odoo -d smart_distribution_dev -c "\dt"

# Check Odoo modules
psql -h localhost -U odoo -d smart_distribution_dev -c "SELECT name, state, latest_version FROM ir_module_module WHERE state = 'installed' ORDER BY name;"

# Check users
psql -h localhost -U odoo -d smart_distribution_dev -c "SELECT login, name FROM res_users WHERE active = true;"
```

#### 12.4.2 Test via Odoo Shell

```bash
# Start Odoo shell
./odoo/odoo-bin shell -c odoo.conf

# In the shell (Python interactive):
>>> env.cr.execute("SELECT version();")
>>> env.cr.fetchone()
>>> 
>>> # Check installed modules
>>> env['ir.module.module'].search([('state', '=', 'installed')]).mapped('name')
>>> 
>>> # Check users
>>> env['res.users'].search([]).mapped(lambda u: f"{u.login}: {u.name}")
>>> 
>>> # Exit
>>> exit()
```

### 12.5 Verify VS Code Integration

#### 12.5.1 Open Project in VS Code

```bash
# Navigate to project
cd ~/projects/smart-distribution-erp

# Open in VS Code
code .
```

#### 12.5.2 Verify Extensions

1. Press `Ctrl+Shift+X` to open Extensions panel
2. Verify these extensions are installed:
   - Python (Microsoft)
   - Pylance
   - Odoo
   - GitLens
   - Docker (if using Docker)

#### 12.5.3 Test Debugging

1. Open `custom_addons/test_hello_world/models/hello_world.py`
2. Click in the left gutter next to line 13 to set a breakpoint
3. Press `F5` or go to Run → Start Debugging
4. Select "Odoo: Run"
5. Open browser: `http://localhost:8069`
6. Log in and navigate to Hello World Test → Test Records
7. Create a new record
8. Verify debugger stops at breakpoint
9. Inspect variables in Debug panel

---

## 13. TROUBLESHOOTING GUIDE

### 13.1 Common Installation Issues

#### 13.1.1 Permission Denied Errors

**Problem:** `Permission denied` when running Odoo or scripts

**Solutions:**
```bash
# Fix ownership of project directory
sudo chown -R $USER:$USER ~/projects/smart-distribution-erp

# Fix permissions on Odoo configuration
chmod 600 ~/projects/smart-distribution-erp/odoo.conf

# Fix permissions on logs directory
chmod 755 ~/projects/smart-distribution-erp/logs

# If using system-wide Python, check user permissions
# Always use virtual environment instead
```

#### 13.1.2 Port Already in Use

**Problem:** `Address already in use` error

**Solutions:**
```bash
# Find process using port 8069
sudo lsof -i :8069
# or
sudo netstat -tulpn | grep 8069

# Kill the process
sudo kill -9 <PID>

# Or use different port
./odoo/odoo-bin -c odoo.conf --xmlrpc-port=8070
```

#### 13.1.3 Virtual Environment Issues

**Problem:** Module not found or wrong Python version

**Solutions:**
```bash
# Recreate virtual environment
rm -rf ~/projects/smart-distribution-erp/venv
python3.11 -m venv ~/projects/smart-distribution-erp/venv
source ~/projects/smart-distribution-erp/venv/bin/activate
pip install -r requirements.txt

# Verify Python path
which python
python --version
```

### 13.2 PostgreSQL Connection Issues

#### 13.2.1 Connection Refused

**Problem:** `could not connect to server: Connection refused`

**Solutions:**
```bash
# Check if PostgreSQL is running
sudo systemctl status postgresql

# Start PostgreSQL
sudo systemctl start postgresql

# Check PostgreSQL is listening
sudo netstat -tulpn | grep 5432
# or
sudo ss -tulpn | grep 5432

# Check PostgreSQL configuration
cat /etc/postgresql/15/main/postgresql.conf | grep listen_addresses

# Should show: listen_addresses = 'localhost' or '*'

# Restart PostgreSQL after config changes
sudo systemctl restart postgresql
```

#### 13.2.2 Authentication Failed

**Problem:** `FATAL: password authentication failed for user "odoo"`

**Solutions:**
```bash
# Reset odoo user password
sudo -u postgres psql -c "ALTER USER odoo WITH PASSWORD 'odoo_dev_password_2026';"

# Check pg_hba.conf
cat /etc/postgresql/15/main/pg_hba.conf

# Ensure proper authentication method
# Change 'peer' to 'md5' for localhost connections if needed

# Reload configuration
sudo systemctl reload postgresql
```

#### 13.2.3 Database Does Not Exist

**Problem:** `FATAL: database "smart_distribution_dev" does not exist`

**Solutions:**
```bash
# Create database
sudo -u postgres createdb -O odoo smart_distribution_dev

# Or with psql
sudo -u postgres psql -c "CREATE DATABASE smart_distribution_dev OWNER odoo;"

# List all databases
sudo -u postgres psql -c "\l"
```

### 13.3 Python Dependency Issues

#### 13.3.1 Package Installation Failures

**Problem:** `Failed to build wheel for ...` or compilation errors

**Solutions:**
```bash
# Update pip, setuptools, and wheel
pip install --upgrade pip setuptools wheel

# Install build dependencies
sudo apt install -y build-essential python3.11-dev

# Install specific system libraries
sudo apt install -y libpq-dev libxml2-dev libxslt1-dev libldap2-dev libsasl2-dev

# Install package with verbose output to see error
pip install -v psycopg2-binary

# Use pre-built wheel if available
pip install --only-binary :all: psycopg2-binary
```

#### 13.3.2 Version Conflicts

**Problem:** `ERROR: pip's dependency resolver...`

**Solutions:**
```bash
# Clear pip cache
pip cache purge

# Reinstall with no cache
pip install --no-cache-dir -r requirements.txt

# Force reinstall specific package
pip install --force-reinstall package_name

# Check for conflicting packages
pip check

# List installed packages with versions
pip list --format=freeze
```

#### 13.3.3 Import Errors

**Problem:** `ModuleNotFoundError: No module named '...'`

**Solutions:**
```bash
# Ensure virtual environment is activated
source ~/projects/smart-distribution-erp/venv/bin/activate

# Verify package is installed
pip list | grep package_name

# Reinstall missing package
pip install package_name

# Check Python path
python -c "import sys; print('\n'.join(sys.path))"

# Add to PYTHONPATH if needed
export PYTHONPATH="${PYTHONPATH}:~/projects/smart-distribution-erp/odoo"
```

### 13.4 Odoo Startup Issues

#### 13.4.1 Module Not Found

**Problem:** `ModuleNotFoundError: No module named 'odoo'`

**Solutions:**
```bash
# Ensure you're in the correct directory
cd ~/projects/smart-distribution-erp

# Check odoo directory exists
ls -la odoo/

# Set PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)/odoo"

# Or use absolute path
export PYTHONPATH="/home/devuser/projects/smart-distribution-erp/odoo"

# Verify
python -c "import odoo; print(odoo.__file__)"
```

#### 13.4.2 Configuration File Errors

**Problem:** Odoo fails to start with config errors

**Solutions:**
```bash
# Validate configuration file
./odoo/odoo-bin -c odoo.conf --stop-after-init

# Run without config file to test
./odoo/odoo-bin \
    --database=smart_distribution_dev \
    --db_user=odoo \
    --db_password=odoo_dev_password_2026 \
    --db_host=localhost \
    --addons-path=./custom_addons,./odoo/addons

# Check config file syntax
cat -A odoo.conf | head -20  # Check for hidden characters

# Recreate config file from template
# See Appendix A for complete template
```

#### 13.4.3 JavaScript/CSS Asset Issues

**Problem:** Web interface shows without styling or JS errors

**Solutions:**
```bash
# Ensure Node.js is installed
node --version
npm --version

# Install Less and RTLCSS
sudo npm install -g less less-plugin-clean-css rtlcss

# Restart Odoo with asset debugging
./odoo/odoo-bin -c odoo.conf --dev=all

# Clear browser cache
# Press Ctrl+Shift+R or Cmd+Shift+R

# Regenerate assets (in Odoo):
# Settings → Technical → Database Structure → Assets Bundles
# Click "Regenerate Asset Bundles"
```

### 13.5 Docker Issues

#### 13.5.1 Container Fails to Start

**Problem:** `Error response from daemon: Container ... is not running`

**Solutions:**
```bash
# View container logs
docker-compose logs odoo
docker-compose logs db

# Check container status
docker-compose ps

# Rebuild containers
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# Check for port conflicts
sudo netstat -tulpn | grep -E "8069|5432|5050"
```

#### 13.5.2 Volume Permission Issues

**Problem:** `Permission denied` inside Docker containers

**Solutions:**
```bash
# Fix ownership on host
sudo chown -R $USER:$USER ~/projects/smart-distribution-erp/custom_addons
sudo chown -R $USER:$USER ~/projects/smart-distribution-erp/filestore

# Or set user in docker-compose.yml
# user: "${UID}:${GID}"

# Rebuild with correct permissions
docker-compose down -v
docker-compose up -d
```

#### 13.5.3 Database Connection in Docker

**Problem:** Odoo container cannot connect to PostgreSQL

**Solutions:**
```bash
# Check if db container is healthy
docker-compose ps

# View PostgreSQL logs
docker-compose logs db

# Test connection manually
docker-compose exec db psql -U odoo -d smart_distribution_dev -c "SELECT 1;"

# Restart services
docker-compose restart

# Ensure network is correct
docker network ls
docker network inspect smart_distribution_network
```

### 13.6 WSL2 Specific Issues

#### 13.6.1 File Permission Issues

**Problem:** Files created in Windows appear with wrong permissions in WSL

**Solutions:**
```bash
# Add to /etc/wsl.conf
sudo tee /etc/wsl.conf << 'EOF'
[automount]
options = "metadata,umask=22,fmask=11"
EOF

# Restart WSL
wsl --shutdown
# Restart WSL from Windows

# Or fix permissions manually
sudo chown -R $(whoami):$(whoami) ~/projects/
```

#### 13.6.2 Port Already Bound in Windows

**Problem:** Port already in use by Windows service

**Solutions:**
```powershell
# In PowerShell (as Administrator)
# Stop Windows PostgreSQL if running
Stop-Service postgresql*

# Or use different ports in docker-compose.yml
ports:
  - "5433:5432"  # Map container 5432 to host 5433
```



---

## 14. APPENDICES

### Appendix A: Complete odoo.conf Template

```ini
; =============================================================================
; ODOO 19 CONFIGURATION FILE
; Smart Distribution ERP - Complete Reference
; =============================================================================
; Place this file at: ~/projects/smart-distribution-erp/odoo.conf
; Usage: ./odoo/odoo-bin -c odoo.conf
; =============================================================================

[options]

; -----------------------------------------------------------------------------
; ADMINISTRATION
; -----------------------------------------------------------------------------
; Master password for database management (REQUIRED - change immediately!)
; This is used for create/delete/backup/restore operations
admin_passwd = CHANGE_THIS_TO_SECURE_PASSWORD

; -----------------------------------------------------------------------------
; DATABASE CONFIGURATION
; -----------------------------------------------------------------------------
; Database host (use 'localhost' or '/var/run/postgresql' for Unix socket)
db_host = localhost

; Database port (0 = use default, usually 5432)
db_port = 5432

; Database user (must have CREATE DATABASE privilege)
db_user = odoo

; Database password (keep secure!)
db_password = CHANGE_THIS_TO_SECURE_PASSWORD

; Maximum connections per Odoo process (0 = unlimited)
db_maxconn = 64

; Database name filter using regex (security measure)
; Examples:
;   ^prefix_.*$   - Only databases starting with 'prefix_'
;   ^.*suffix$    - Only databases ending with 'suffix'
;   ^prod$        - Only database named exactly 'prod'
;   .*            - All databases (DANGEROUS in production!)
dbfilter = ^smart_.*$

; Default database to use (optional)
db_name = smart_distribution_dev

; Database template for new databases
db_template = template0

; -----------------------------------------------------------------------------
; SERVER NETWORK CONFIGURATION
; -----------------------------------------------------------------------------
; IP addresses to bind to for XML-RPC (empty = all interfaces)
; For development: leave empty or use 127.0.0.1 for localhost only
; For production: specify exact IP or leave empty
xmlrpc_interface = 127.0.0.1

; IP addresses to bind to for NET-RPC (legacy, usually not needed)
netrpc_interface = 127.0.0.1

; HTTP port for web interface
xmlrpc_port = 8069

; Enable HTTP (set to False to use HTTPS only)
xmlrpc = True

; Enable NET-RPC (legacy RPC protocol)
netrpc = False

; Port for longpolling (live chat, notifications)
; Must be different from xmlrpc_port
; Use 0 to disable (if using external websocket proxy)
longpolling_port = 8072

; -----------------------------------------------------------------------------
; WORKERS AND PERFORMANCE
; -----------------------------------------------------------------------------
; Number of worker processes
;   0 = multithreading mode (development only)
;   >0 = multiprocessing mode (recommended for production)
;   Formula: (2 * CPU_cores) + 1
;   Examples: 4 cores = 9 workers, 8 cores = 17 workers
workers = 0

; Maximum requests per worker before restart (0 = unlimited)
; Prevents memory leaks from affecting long-running processes
limit_request = 8192

; Maximum virtual memory per worker (soft limit in bytes)
; Default: 2048 MB
limit_memory_soft = 2147483648

; Maximum virtual memory per worker (hard limit in bytes)
; Worker will be killed if exceeded
; Default: 2560 MB
limit_memory_hard = 2684354560

; Maximum CPU time per request (in seconds)
; Default: 60
limit_time_cpu = 600

; Maximum real time per request (in seconds)
; Should be higher than cpu time (allows for I/O)
; Default: 120
limit_time_real = 1200

; Maximum file descriptors per worker
limit_file_descriptors = 4096

; -----------------------------------------------------------------------------
; LOGGING CONFIGURATION
; -----------------------------------------------------------------------------
; Log level (in order of verbosity):
;   debug, debug_sql, debug_rpc, debug_rpc_answer, info, warn, test, error, critical
log_level = debug

; Log file path (empty = stdout/stderr)
logfile = /home/devuser/projects/smart-distribution-erp/logs/odoo.log

; Log handlers configuration
; Format: 'module:level'
; Multiple handlers separated by commas
; Examples:
;   [':INFO']                          - INFO level for all modules
;   [':DEBUG']                         - DEBUG level for all modules
;   ['odoo.sql_db:DEBUG']              - SQL queries only
;   ['odoo.http.rpc.request:DEBUG']    - RPC requests
log_handler = [':DEBUG']

; Enable PostgreSQL query logging via Odoo
; Logs all SQL queries (very verbose!)
log_db = False

; PostgreSQL log level (if log_db is True)
; Values: debug, info, warning, error
log_db_level = warning

; Enable syslog logging
syslog = False

; Enable performance logging
log_level_deep = False

; -----------------------------------------------------------------------------
; ADDONS PATHS
; -----------------------------------------------------------------------------
; Comma-separated list of directories containing Odoo modules
; Order matters: first match wins, custom addons should override standard ones
; Use absolute paths or paths relative to Odoo root
addons_path = /home/devuser/projects/smart-distribution-erp/custom_addons,
              /home/devuser/projects/smart-distribution-erp/enterprise_addons,
              /home/devuser/projects/smart-distribution-erp/odoo/addons

; -----------------------------------------------------------------------------
; FILESTORE AND DATA
; -----------------------------------------------------------------------------
; Directory for filestore (attachments, binary files)
; Must be writable by Odoo user
data_dir = /home/devuser/projects/smart-distribution-erp/filestore

; Maximum file upload size (in bytes)
; Default: unlimited (0)
; 500 MB = 524288000
limit_upload_size = 524288000

; -----------------------------------------------------------------------------
; SESSION MANAGEMENT
; -----------------------------------------------------------------------------
; Session timeout in seconds (default: 7 days = 604800)
session_timeout = 604800

; Session cookie name
session_cookie_name = session_id

; -----------------------------------------------------------------------------
; EMAIL CONFIGURATION
; -----------------------------------------------------------------------------
; SMTP server address
; smtp_server = smtp.gmail.com

; SMTP server port
; smtp_port = 587

; SMTP user
; smtp_user = your_email@gmail.com

; SMTP password
; smtp_password = your_password

; Use SSL for SMTP connection
; smtp_ssl = False

; Use STARTTLS for SMTP connection
; smtp_tls = True

; -----------------------------------------------------------------------------
; INTERNATIONALIZATION
; -----------------------------------------------------------------------------
; Default language code
language = en_US

; Load translation for these languages (comma-separated)
; load_language = en_US,zh_CN,es_ES

; Translate these modules (comma-separated or 'all')
translate_modules = ['all']

; -----------------------------------------------------------------------------
; IMPORT/EXPORT
; -----------------------------------------------------------------------------
; CSV import delimiter
csv_internal_sep = ,

; Maximum import file size (in bytes)
; 0 = unlimited
csv_internal_limit = 0

; Allow partial imports (continue on errors)
import_partial = 

; -----------------------------------------------------------------------------
; SECURITY
; -----------------------------------------------------------------------------
; List of allowed hostnames for this instance
; Prevents DNS rebinding attacks
; Examples:
;   localhost,127.0.0.1
;   erp.company.com,www.erp.company.com
; proxy_mode = False

; -----------------------------------------------------------------------------
; DEVELOPMENT OPTIONS
; -----------------------------------------------------------------------------
; Development mode flags (comma-separated):
;   reload      - Auto-reload Python files on change
;   xml         - XML view debugging (validation)
;   qweb        - QWeb template debugging
;   werkzeug    - Enable Werkzeug debugger (pin protection)
;   all         - Enable all development features
; Can also be set via command line: --dev=all
dev_mode = all

; Auto-reload server on Python file changes
auto_reload = True

; Enable testing mode
test_enable = False

; Test tags to run (comma-separated)
; Examples:
;   /module      - Run all tests in module
;   /module/test - Run specific test
test_tags = None

; Stop server after tests complete
stop_after_init = False

; -----------------------------------------------------------------------------
; REPORTS
; -----------------------------------------------------------------------------
; Path for temporary report files
report_path = /tmp

; -----------------------------------------------------------------------------
; ADVANCED OPTIONS
; -----------------------------------------------------------------------------
; Server-wide modules to load (comma-separated)
; server_wide_modules = base,web

; Gevent port (for longpolling, same as longpolling_port usually)
gevent_port = 8072

; Enable gevent for longpolling
longpolling = True

; OSv memory count (for memory management)
osv_memory_count_limit = False

; Max retries on database connection failure
max_try_cron = 5

; Number of cron threads
cron_threads = 2

; Max time (seconds) between cron executions
limit_time_real_cron = 120

; -----------------------------------------------------------------------------
; ENTERPRISE SPECIFIC (if applicable)
; -----------------------------------------------------------------------------
; Path to enterprise addons
; enterprise_path = /home/devuser/projects/smart-distribution-erp/enterprise_addons

; -----------------------------------------------------------------------------
; CUSTOM OPTIONS
; -----------------------------------------------------------------------------
; Add any custom configuration options below
```

### Appendix B: requirements.txt

```txt
# =============================================================================
# Smart Distribution ERP - Complete Python Requirements
# Odoo 19 Community Edition Dependencies
# Date: 2026-02-03
# Python Version: 3.11
# =============================================================================

# -----------------------------------------------------------------------------
# CORE ODOO DEPENDENCIES
# These are required for Odoo 19 to function
# -----------------------------------------------------------------------------
Babel==2.12.1               # Internationalization utilities
chardet==5.2.0              # Character encoding detection
cryptography==41.0.7        # Cryptographic functions
decorator==5.1.1            # Function decorators
docutils==0.20.1            # Documentation utilities
freezegun==1.2.2            # Time freezing for tests
gevent==23.9.1              # Coroutine-based networking
idna==3.4                   # Internationalized domain names
Jinja2==3.1.3               # Template engine
lxml==4.9.4                 # XML and HTML processing
MarkupSafe==2.1.5           # String markup handling
num2words==0.5.13           # Number to words conversion
ofxparse==0.21              # OFX file parsing
passlib==1.7.4              # Password hashing
Pillow==10.2.0              # Image processing
polib==1.2.0                # PO file manipulation
psutil==5.9.8               # System monitoring
psycopg2-binary==2.9.9      # PostgreSQL adapter
pydot==2.0.0                # GraphViz DOT language
pyparsing==3.1.1            # Parser generator
PyPDF2==3.0.1               # PDF manipulation
pyserial==3.5               # Serial port access
python-dateutil==2.8.2      # Date utilities
python-ldap==3.4.4          # LDAP integration
python-stdnum==1.19         # Standard number validation
pytz==2024.1                # Timezone handling
pyusb==1.2.1                # USB device access
qrcode==7.4.2               # QR code generation
reportlab==4.0.9            # PDF generation
requests==2.31.0            # HTTP requests
rjsmin==1.2.1               # JavaScript minification
urllib3==2.2.0              # HTTP client
vobject==0.9.7              # vCard/iCalendar parsing
Werkzeug==3.0.1             # WSGI utilities
xlrd==2.0.1                 # Excel file reading
XlsxWriter==3.1.9           # Excel file writing
xlwt==1.3.0                 # Excel file writing (legacy)
zeep==4.2.1                 # SOAP client

# -----------------------------------------------------------------------------
# WEB SERVER AND WSGI
# -----------------------------------------------------------------------------
waitress==2.1.2             # WSGI server alternative
whitenoise==6.6.0           # Static file serving

# -----------------------------------------------------------------------------
# CACHING
# -----------------------------------------------------------------------------
redis==5.0.1                # Redis client
python-memcached==1.59      # Memcached client (optional)

# -----------------------------------------------------------------------------
# SESSION MANAGEMENT
# -----------------------------------------------------------------------------
itsdangerous==2.1.2         # Data signing

# -----------------------------------------------------------------------------
# PDF PROCESSING
# -----------------------------------------------------------------------------
pdfkit==1.0.0               # wkhtmltopdf wrapper
pymupdf==1.23.8            # MuPDF bindings (fitz)

# -----------------------------------------------------------------------------
# IMAGE PROCESSING
# -----------------------------------------------------------------------------
opencv-python==4.9.0.80     # Computer vision

# -----------------------------------------------------------------------------
# DATA PROCESSING
# -----------------------------------------------------------------------------
pandas==2.1.4               # Data analysis
numpy==1.26.3               # Numerical computing
openpyxl==3.1.2             # Modern Excel format

# -----------------------------------------------------------------------------
# API AND INTEGRATION
# -----------------------------------------------------------------------------
httpx==0.26.0               # Modern HTTP client
webhooks==0.4.2             # Webhook handling

# -----------------------------------------------------------------------------
# DEVELOPMENT AND TESTING
# -----------------------------------------------------------------------------
pytest==7.4.4               # Testing framework
pytest-cov==4.1.0           # Coverage reporting
pytest-odoo==1.0.0          # Odoo test integration
coverage==7.4.1             # Code coverage

# -----------------------------------------------------------------------------
# CODE QUALITY
# -----------------------------------------------------------------------------
black==24.1.1               # Code formatting
flake8==7.0.0               # Linting
pylint==3.0.3               # Static analysis
pylint-odoo==9.1.2          # Odoo-specific linting
isort==5.13.2               # Import sorting
mccabe==0.7.0               # Complexity checker
pycodestyle==2.11.1         # Style checker
pyflakes==3.2.0             # Error checker
pre-commit==3.6.0           # Git hooks

# -----------------------------------------------------------------------------
# DOCUMENTATION
# -----------------------------------------------------------------------------
Sphinx==7.2.6               # Documentation generator
sphinx-rtd-theme==2.0.0     # ReadTheDocs theme

# -----------------------------------------------------------------------------
# DEPLOYMENT
# -----------------------------------------------------------------------------
supervisor==4.2.5           # Process control
gunicorn==21.2.0            # WSGI HTTP server

# -----------------------------------------------------------------------------
# MONITORING AND LOGGING
# -----------------------------------------------------------------------------
sentry-sdk==1.39.2          # Sentry error tracking
structlog==24.1.0           # Structured logging

# -----------------------------------------------------------------------------
# SMART DISTRIBUTION ERP CUSTOM
# -----------------------------------------------------------------------------
python-barcode==0.15.1      # Barcode generation
python-magic==0.4.27        # File type detection
phonenumbers==8.13.28       # Phone number validation
```

### Appendix C: VS Code settings.json

```json
{
    // =============================================================================
    // VS Code Settings for Smart Distribution ERP Development
    // Place in: ~/projects/smart-distribution-erp/.vscode/settings.json
    // =============================================================================

    // -----------------------------------------------------------------------------
    // PYTHON CONFIGURATION
    // -----------------------------------------------------------------------------
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
    "python.analysis.typeCheckingMode": "basic",
    "python.analysis.autoImportCompletions": true,
    "python.analysis.completeFunctionParens": true,
    "python.analysis.extraPaths": [
        "${workspaceFolder}/odoo",
        "${workspaceFolder}/odoo/addons",
        "${workspaceFolder}/custom_addons"
    ],

    // -----------------------------------------------------------------------------
    // PYTHON LINTING
    // -----------------------------------------------------------------------------
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.linting.pylintPath": "${workspaceFolder}/venv/bin/pylint",
    "python.linting.pylintArgs": [
        "--load-plugins=pylint_odoo",
        "--rcfile=${workspaceFolder}/.pylintrc"
    ],
    "python.linting.flake8Enabled": true,
    "python.linting.flake8Path": "${workspaceFolder}/venv/bin/flake8",
    "python.linting.flake8Args": [
        "--max-line-length=100",
        "--ignore=E203,W503"
    ],
    "python.linting.mypyEnabled": false,

    // -----------------------------------------------------------------------------
    // PYTHON FORMATTING
    // -----------------------------------------------------------------------------
    "python.formatting.provider": "black",
    "python.formatting.blackPath": "${workspaceFolder}/venv/bin/black",
    "python.formatting.blackArgs": ["--line-length", "100"],
    
    // Auto-format on save
    "editor.formatOnSave": true,
    "editor.formatOnSaveMode": "file",

    // -----------------------------------------------------------------------------
    // IMPORT SORTING
    // -----------------------------------------------------------------------------
    "python.sortImports.path": "${workspaceFolder}/venv/bin/isort",
    "python.sortImports.args": ["--profile", "black"],
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    },

    // -----------------------------------------------------------------------------
    // FILE ASSOCIATIONS
    // -----------------------------------------------------------------------------
    "files.associations": {
        "*.xml": "xml",
        "*.csv": "csv",
        "*.po": "po",
        "*.pot": "po",
        "*.rst": "restructuredtext",
        "*.md": "markdown"
    },

    // -----------------------------------------------------------------------------
    // XML CONFIGURATION
    // -----------------------------------------------------------------------------
    "xml.fileAssociations": [
        {
            "pattern": "**/*.xml",
            "systemId": "https://raw.githubusercontent.com/odoo/odoo/17.0/odoo/import_xml.rng"
        }
    ],
    "xml.format.splitAttributes": true,
    "xml.format.preserveEmptyContent": true,

    // -----------------------------------------------------------------------------
    // EDITOR SETTINGS
    // -----------------------------------------------------------------------------
    "editor.rulers": [79, 100, 120],
    "editor.tabSize": 4,
    "editor.insertSpaces": true,
    "editor.detectIndentation": false,
    "editor.trimAutoWhitespace": true,
    "files.trimTrailingWhitespace": true,
    "files.insertFinalNewline": true,
    "files.trimFinalNewlines": true,

    // -----------------------------------------------------------------------------
    // SEARCH CONFIGURATION
    // -----------------------------------------------------------------------------
    "search.exclude": {
        "**/node_modules": true,
        "**/.git": true,
        "**/venv": true,
        "**/__pycache__": true,
        "**/*.pyc": true,
        "**/odoo": true,
        "**/*.egg-info": true,
        "**/build": true,
        "**/dist": true,
        "**/.pytest_cache": true,
        "**/htmlcov": true
    },

    // -----------------------------------------------------------------------------
    // FILE WATCHER
    // -----------------------------------------------------------------------------
    "files.watcherExclude": {
        "**/.git/objects/**": true,
        "**/.git/subtree-cache/**": true,
        "**/node_modules/*/**": true,
        "**/venv/**": true,
        "**/__pycache__/**": true,
        "**/odoo/**": true,
        "**/filestore/**": true
    },

    // -----------------------------------------------------------------------------
    // GIT CONFIGURATION
    // -----------------------------------------------------------------------------
    "git.confirmSync": false,
    "git.enableSmartCommit": true,
    "git.autofetch": true,
    "git.ignoreLimitWarning": true,

    // -----------------------------------------------------------------------------
    // EXTENSION SETTINGS
    // -----------------------------------------------------------------------------
    // GitLens
    "gitlens.codeLens.enabled": false,
    "gitlens.currentLine.enabled": true,
    "gitlens.hovers.currentLine.over": "line",

    // Thunder Client
    "thunder-client.codeSnippetLanguage": "python-http-client",

    // Docker
    "docker.showStartPage": false,

    // -----------------------------------------------------------------------------
    // WINDOW AND WORKBENCH
    // -----------------------------------------------------------------------------
    "workbench.editor.enablePreview": false,
    "workbench.editor.enablePreviewFromQuickOpen": false,
    "window.restoreWindows": "all",
    "window.newWindowDimensions": "inherit",

    // -----------------------------------------------------------------------------
    // TERMINAL
    // -----------------------------------------------------------------------------
    "terminal.integrated.defaultProfile.linux": "bash",
    "terminal.integrated.profiles.linux": {
        "bash": {
            "path": "bash",
            "args": ["-l"]
        }
    },
    "terminal.integrated.env.linux": {
        "PYTHONPATH": "${workspaceFolder}/odoo"
    },

    // -----------------------------------------------------------------------------
    // LANGUAGE SPECIFIC
    // -----------------------------------------------------------------------------
    "[python]": {
        "editor.formatOnSave": true,
        "editor.defaultFormatter": "ms-python.black-formatter",
        "editor.codeActionsOnSave": {
            "source.organizeImports": true
        }
    },
    "[xml]": {
        "editor.defaultFormatter": "redhat.vscode-xml",
        "editor.formatOnSave": true
    },
    "[json]": {
        "editor.defaultFormatter": "vscode.json-language-features",
        "editor.formatOnSave": true
    },
    "[javascript]": {
        "editor.defaultFormatter": "esbenp.prettier-vscode",
        "editor.formatOnSave": true
    },

    // -----------------------------------------------------------------------------
    // TELEMETRY (disable for privacy)
    // -----------------------------------------------------------------------------
    "telemetry.telemetryLevel": "off",
    "python.analysis.logLevel": "Error"
}
```

### Appendix D: Docker Compose Files

#### D.1 Development Docker Compose

```yaml
# =============================================================================
# Docker Compose - Development Environment
# File: docker-compose.yml
# =============================================================================

version: '3.8'

services:
  db:
    image: postgres:15-alpine
    container_name: smart_distribution_db
    restart: unless-stopped
    environment:
      POSTGRES_DB: postgres
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: odoo_dev_password_2026
      PGDATA: /var/lib/postgresql/data/pgdata
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./docker/postgres/init:/docker-entrypoint-initdb.d
    ports:
      - "5432:5432"
    networks:
      - smart_distribution_network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo"]
      interval: 5s
      timeout: 5s
      retries: 5

  odoo:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: smart_distribution_odoo
    restart: unless-stopped
    depends_on:
      db:
        condition: service_healthy
    environment:
      DB_HOST: db
      DB_PORT: 5432
      DB_NAME: smart_distribution_dev
      DB_USER: odoo
      DB_PASSWORD: odoo_dev_password_2026
    volumes:
      - ./custom_addons:/opt/odoo/custom_addons:rw
      - ./enterprise_addons:/opt/odoo/enterprise_addons:ro
      - odoo_data:/var/lib/odoo
      - odoo_logs:/var/log/odoo
      - ./docker/odoo.conf:/etc/odoo/odoo.conf:ro
    ports:
      - "8069:8069"
      - "8072:8072"
    networks:
      - smart_distribution_network
    command: ["odoo", "--dev=all"]

  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: smart_distribution_pgadmin
    restart: unless-stopped
    depends_on:
      - db
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@smartdistribution.local
      PGADMIN_DEFAULT_PASSWORD: pgadmin_secure_2026
      PGADMIN_CONFIG_SERVER_MODE: 'False'
    volumes:
      - pgadmin_data:/var/lib/pgadmin
    ports:
      - "5050:80"
    networks:
      - smart_distribution_network

  mailhog:
    image: mailhog/mailhog:latest
    container_name: smart_distribution_mailhog
    restart: unless-stopped
    ports:
      - "1025:1025"
      - "8025:8025"
    networks:
      - smart_distribution_network

volumes:
  postgres_data:
  odoo_data:
  odoo_logs:
  pgadmin_data:

networks:
  smart_distribution_network:
    driver: bridge
```

#### D.2 Production Docker Compose

```yaml
# =============================================================================
# Docker Compose - Production Environment
# File: docker-compose.prod.yml
# =============================================================================

version: '3.8'

services:
  db:
    image: postgres:15-alpine
    container_name: smart_distribution_db_prod
    restart: always
    environment:
      POSTGRES_DB: smart_distribution_prod
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: ${DB_PASSWORD}  # Set in .env file
      PGDATA: /var/lib/postgresql/data/pgdata
    volumes:
      - postgres_prod_data:/var/lib/postgresql/data
    networks:
      - smart_distribution_prod_network
    deploy:
      resources:
        limits:
          memory: 2G
    command: >
      postgres
      -c shared_buffers=1GB
      -c effective_cache_size=3GB
      -c maintenance_work_mem=256MB

  odoo:
    build:
      context: .
      dockerfile: Dockerfile.prod
    container_name: smart_distribution_odoo_prod
    restart: always
    depends_on:
      - db
    environment:
      DB_HOST: db
      DB_PORT: 5432
      DB_NAME: smart_distribution_prod
      DB_USER: odoo
      DB_PASSWORD: ${DB_PASSWORD}
      ODOO_RC: /etc/odoo/odoo.conf
    volumes:
      - odoo_prod_data:/var/lib/odoo
      - odoo_prod_logs:/var/log/odoo
      - ./config/odoo.prod.conf:/etc/odoo/odoo.conf:ro
    networks:
      - smart_distribution_prod_network
    deploy:
      replicas: 2
      resources:
        limits:
          memory: 4G
    command: ["odoo", "--workers=4", "--max-cron-threads=2"]

  nginx:
    image: nginx:alpine
    container_name: smart_distribution_nginx
    restart: always
    depends_on:
      - odoo
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./config/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    networks:
      - smart_distribution_prod_network

volumes:
  postgres_prod_data:
  odoo_prod_data:
  odoo_prod_logs:

networks:
  smart_distribution_prod_network:
    driver: bridge
```

### Appendix E: Quick Reference Commands

#### E.1 Daily Development Commands

```bash
# =============================================================================
# SMART DISTRIBUTION ERP - DAILY DEVELOPMENT COMMANDS
# Quick reference for common tasks
# =============================================================================

# Navigate to project
cd ~/projects/smart-distribution-erp

# Activate virtual environment
source venv/bin/activate

# Deactivate virtual environment
deactivate

# Start Odoo in development mode
./odoo/odoo-bin -c odoo.conf --dev=all

# Start Odoo on different port
./odoo/odoo-bin -c odoo.conf --dev=all --xmlrpc-port=8070

# Update specific module
./odoo/odoo-bin -c odoo.conf --dev=all -u smart_distribution_base

# Update all modules
./odoo/odoo-bin -c odoo.conf --dev=all -u all

# Install new module
./odoo/odoo-bin -c odoo.conf --dev=all -i smart_distribution_base

# Stop Odoo (in another terminal)
pkill -f "odoo-bin"

# View Odoo logs
tail -f logs/odoo.log

# Open Odoo shell
./odoo/odoo-bin shell -c odoo.conf
```

#### E.2 Git Commands

```bash
# Pull latest changes
git pull origin main

# Create new feature branch
git checkout -b feature/ERP-123-description

# Stage changes
git add filename.py
git add .  # Stage all changes

# Commit changes
git commit -m "ERP-123: Add inventory tracking module"

# Push branch
git push -u origin feature/ERP-123-description

# Switch branches
git checkout main
git checkout feature/ERP-123-description

# View status
git status

# View log
git log --oneline --graph -10

# Stash changes
git stash
git stash pop

# Reset changes
git checkout -- filename.py  # Reset file
git reset --hard HEAD  # Reset all changes (DANGEROUS!)
```

#### E.3 Database Commands

```bash
# Backup database
./scripts/backup_db.sh smart_distribution_dev

# Restore database
./scripts/restore_db.sh backups/smart_distribution_dev_20260101_120000.dump.gz

# List databases
psql -h localhost -U odoo -l

# Connect to database
psql -h localhost -U odoo -d smart_distribution_dev

# Drop database
dropdb -h localhost -U odoo smart_distribution_dev

# Create database
createdb -h localhost -U odoo -O odoo smart_distribution_dev
```

#### E.4 Docker Commands

```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f
docker-compose logs -f odoo

# Restart service
docker-compose restart odoo

# Rebuild and restart
docker-compose up -d --build

# Execute command in container
docker-compose exec odoo bash
docker-compose exec db psql -U odoo -d smart_distribution_dev

# Remove all containers and volumes (CLEAN SLATE!)
docker-compose down -v
```

#### E.5 VS Code Shortcuts

```
# General
Ctrl+Shift+P      Command Palette
Ctrl+P            Quick Open
Ctrl+Shift+F      Global Search
Ctrl+`            Toggle Terminal
Ctrl+\            Split Editor

# Editing
Ctrl+/            Toggle Comment
Alt+Shift+F       Format Document
Ctrl+D            Select Next Occurrence
Ctrl+Shift+L      Select All Occurrences
Ctrl+Shift+K      Delete Line

# Debugging
F5                Start Debugging
F10               Step Over
F11               Step Into
Shift+F11         Step Out
F9                Toggle Breakpoint

# Git (with GitLens)
Ctrl+Shift+G      Source Control
Ctrl+Shift+H      File History
```

#### E.6 Odoo URLs and Ports

| Service | URL | Description |
|---------|-----|-------------|
| Odoo Web | http://localhost:8069 | Main Odoo interface |
| Database Manager | http://localhost:8069/web/database/manager | Create/backup/restore databases |
| Longpolling | http://localhost:8072 | Live chat, notifications |
| pgAdmin | http://localhost:5050 | PostgreSQL management |
| MailHog | http://localhost:8025 | Email testing interface |

#### E.7 Useful Aliases

Add to `~/.bashrc`:

```bash
# Smart Distribution ERP
alias erp='cd ~/projects/smart-distribution-erp'
alias erp-up='cd ~/projects/smart-distribution-erp && source venv/bin/activate && ./odoo/odoo-bin -c odoo.conf --dev=all'
alias erp-shell='cd ~/projects/smart-distribution-erp && source venv/bin/activate && ./odoo/odoo-bin shell -c odoo.conf'
alias erp-logs='tail -f ~/projects/smart-distribution-erp/logs/odoo.log'
alias erp-backup='~/projects/smart-distribution-erp/scripts/backup_db.sh'
alias erp-restore='~/projects/smart-distribution-erp/scripts/restore_db.sh'

# Docker
alias dcu='docker-compose up -d'
alias dcd='docker-compose down'
alias dcl='docker-compose logs -f'
alias dcr='docker-compose restart'
alias dce='docker-compose exec'

# Git
alias gs='git status'
alias ga='git add'
alias gc='git commit'
alias gp='git push'
alias gl='git pull'
alias gb='git branch'
alias gco='git checkout'
alias glg='git log --oneline --graph --all'
```

---

## DOCUMENT END

---

**Document Control**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Senior DevOps Engineer | Initial document creation |

---

**Approval Signatures**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Technical Lead | | | |
| Project Manager | | | |
| QA Lead | | | |

---

*This document is the property of Smart Distribution ERP Implementation Project. Unauthorized distribution is prohibited.*

