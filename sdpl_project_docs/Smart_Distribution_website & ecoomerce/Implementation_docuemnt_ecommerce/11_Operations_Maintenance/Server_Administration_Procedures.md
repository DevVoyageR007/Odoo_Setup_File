# Server Administration Procedures
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-008-SAP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Infrastructure Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use - Restricted |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Infra Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Infra Lead | Complete procedures | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Server Inventory](#2-server-inventory)
3. [Server Provisioning](#3-server-provisioning)
4. [Server Configuration](#4-server-configuration)
5. [Server Maintenance](#5-server-maintenance)
6. [Server Monitoring](#6-server-monitoring)
7. [Security Hardening](#7-security-hardening)
8. [Backup and Recovery](#8-backup-and-recovery)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. Introduction

### 1.1 Purpose

This document provides detailed procedures for administering the server infrastructure of the Smart Distribution E-Commerce Platform.

### 1.2 Server Environment Overview

| Environment | Purpose | Infrastructure |
|-------------|---------|----------------|
| Production | Live customer-facing | AWS EC2 + EKS |
| Staging | Pre-production testing | AWS EC2 |
| Development | Development work | AWS EC2 (smaller) |
| DR | Disaster recovery | AWS (different region) |

---

## 2. Server Inventory

### 2.1 Production Server List

| Server Name | Role | IP Address | Instance Type | OS | Status |
|-------------|------|------------|---------------|-----|--------|
| sd-prod-web-01 | Web Server | 10.0.1.10 | t3.large | Ubuntu 24.04 | |
| sd-prod-web-02 | Web Server | 10.0.1.11 | t3.large | Ubuntu 24.04 | |
| sd-prod-web-03 | Web Server | 10.0.1.12 | t3.large | Ubuntu 24.04 | |
| sd-prod-app-01 | Application Server | 10.0.1.20 | t3.xlarge | Ubuntu 24.04 | |
| sd-prod-db-01 | Database Primary | 10.0.2.10 | r6g.xlarge | Ubuntu 24.04 | |
| sd-prod-db-02 | Database Replica | 10.0.2.11 | r6g.xlarge | Ubuntu 24.04 | |
| sd-prod-cache-01 | Redis Cache | 10.0.2.20 | t3.medium | Ubuntu 24.04 | |
| sd-prod-lb-01 | Load Balancer | 10.0.1.5 | t3.medium | Ubuntu 24.04 | |

### 2.2 Server Specifications

#### Web Server Specifications
- vCPU: 2 cores
- Memory: 8 GB RAM
- Storage: 50 GB SSD (root) + 100 GB SSD (data)
- Network: 5 Gbps
- OS: Ubuntu 24.04 LTS

#### Application Server Specifications
- vCPU: 4 cores
- Memory: 16 GB RAM
- Storage: 50 GB SSD (root) + 200 GB SSD (data)
- Network: 10 Gbps
- OS: Ubuntu 24.04 LTS

#### Database Server Specifications
- vCPU: 4 cores
- Memory: 32 GB RAM
- Storage: 100 GB SSD (root) + 500 GB SSD (data)
- Network: 10 Gbps
- OS: Ubuntu 24.04 LTS

---

## 3. Server Provisioning

### 3.1 New Server Provisioning Procedure

#### Prerequisites
- AWS Access with IAM permissions for EC2
- Valid SSH key pair
- VPC, Subnet, Security Group information
- Approved hostname

#### Step-by-Step Provisioning

```bash
#!/bin/bash
# provision_server.sh
SERVER_NAME="sd-prod-web-03"
INSTANCE_TYPE="t3.large"
SUBNET_ID="subnet-xxxxx"
SECURITY_GROUP="sg-xxxxx"
KEY_NAME="sd-production-key"
AMI_ID="ami-xxxxx"

echo "Provisioning Server: $SERVER_NAME"

# Launch EC2 instance
INSTANCE_ID=$(aws ec2 run-instances \
    --image-id $AMI_ID \
    --instance-type $INSTANCE_TYPE \
    --key-name $KEY_NAME \
    --security-group-ids $SECURITY_GROUP \
    --subnet-id $SUBNET_ID \
    --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=$SERVER_NAME}]" \
    --query 'Instances[0].InstanceId' \
    --output text)

echo "Instance ID: $INSTANCE_ID"
aws ec2 wait instance-running --instance-ids $INSTANCE_ID
aws ec2 describe-instances --instance-ids $INSTANCE_ID
```

#### Post-Provisioning Checklist
- [ ] Verify instance running
- [ ] Test SSH connectivity
- [ ] Update DNS records
- [ ] Run hardening script
- [ ] Install monitoring agent
- [ ] Configure backups
- [ ] Update inventory documentation

---

## 4. Server Configuration

### 4.1 Initial Server Setup

```bash
#!/bin/bash
# initial_server_setup.sh
set -e

# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install essential packages
sudo apt-get install -y curl wget vim htop tmux git unzip jq \
    net-tools traceroute dnsutils ncdu tree

# Configure timezone
sudo timedatectl set-timezone Asia/Dhaka

# Configure hostname
sudo hostnamectl set-hostname $HOSTNAME
```

### 4.2 Network Configuration

#### Static IP Configuration
```yaml
# /etc/netplan/00-installer-config.yaml
network:
  version: 2
  ethernets:
    eth0:
      dhcp4: no
      addresses:
        - 10.0.1.10/24
      gateway4: 10.0.1.1
      nameservers:
        addresses:
          - 10.0.0.2
          - 8.8.8.8
```

Apply configuration:
```bash
sudo netplan apply
```

#### Firewall Configuration
```bash
#!/bin/bash
# configure_ufw.sh
sudo ufw --force reset
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw limit 22/tcp comment 'SSH'
sudo ufw allow 80/tcp comment 'HTTP'
sudo ufw allow 443/tcp comment 'HTTPS'
sudo ufw allow from 10.0.1.0/24 to any port 8069 comment 'Odoo internal'
sudo ufw allow from 10.0.1.0/24 to any port 5432 comment 'PostgreSQL internal'
sudo ufw --force enable
sudo ufw status verbose
```

---

## 5. Server Maintenance

### 5.1 Routine Maintenance Tasks

#### Daily Tasks
| Task | Command | Time |
|------|---------|------|
| Check disk space | `df -h` | 08:00 |
| Check memory usage | `free -h` | 08:00 |
| Check load average | `uptime` | 08:00 |

#### Weekly Tasks
| Task | Command | Day |
|------|---------|-----|
| Update packages | `sudo apt-get update && upgrade` | Sunday |
| Review user accounts | `cat /etc/passwd` | Monday |
| Check failed logins | `grep "Failed password" /var/log/auth.log` | Monday |

#### Monthly Tasks
| Task | Command | Schedule |
|------|---------|----------|
| Security updates | `sudo apt-get dist-upgrade` | First Sunday |
| Certificate expiry check | `openssl s_client -connect` | Week 3 |

### 5.2 Package Management

```bash
# Update package list
sudo apt-get update

# Upgrade all packages
sudo apt-get upgrade -y

# Remove unused packages
sudo apt-get autoremove -y
sudo apt-get autoclean

# Search for packages
apt-cache search [package-name]

# Hold a package
sudo apt-mark hold [package-name]
```

---

## 6. Server Monitoring

### 6.1 Node Exporter Installation

```bash
#!/bin/bash
# install_node_exporter.sh
NODE_EXPORTER_VERSION="1.7.0"

cd /tmp
wget https://github.com/prometheus/node_exporter/releases/download/v${NODE_EXPORTER_VERSION}/node_exporter-${NODE_EXPORTER_VERSION}.linux-amd64.tar.gz
tar xvfz node_exporter-${NODE_EXPORTER_VERSION}.linux-amd64.tar.gz
sudo mv node_exporter-${NODE_EXPORTER_VERSION}.linux-amd64/node_exporter /usr/local/bin/
rm -rf node_exporter-*

# Create systemd service
sudo tee /etc/systemd/system/node_exporter.service << 'EOF'
[Unit]
Description=Node Exporter
After=network.target

[Service]
User=node_exporter
Group=node_exporter
Type=simple
ExecStart=/usr/local/bin/node_exporter
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo useradd --no-create-home --shell /bin/false node_exporter
sudo systemctl daemon-reload
sudo systemctl enable node_exporter
sudo systemctl start node_exporter
```

### 6.2 Performance Monitoring Commands

```bash
# CPU monitoring
htop
mpstat -P ALL 1

# Memory monitoring
free -h
vmstat 1 10

# Disk monitoring
iostat -x 1 10
df -h

# Network monitoring
ss -tuln
netstat -tuln

# Process monitoring
ps aux --sort=-%cpu | head -20
```

---

## 7. Security Hardening

### 7.1 Server Hardening Script

```bash
#!/bin/bash
# server_hardening.sh
set -e

echo "Server Hardening"

# SSH Hardening
sudo tee /etc/ssh/sshd_config.d/hardening.conf << 'EOF'
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
MaxAuthTries 3
ClientAliveInterval 300
X11Forwarding no
LogLevel VERBOSE
EOF

sudo systemctl restart sshd

# Kernel Hardening
sudo tee -a /etc/sysctl.conf << 'EOF'
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.all.send_redirects = 0
fs.suid_dumpable = 0
EOF

sudo sysctl -p

# Install fail2ban
sudo apt-get install -y fail2ban
sudo tee /etc/fail2ban/jail.local << 'EOF'
[DEFAULT]
bantime = 3600
findtime = 600
maxretry = 3

[sshd]
enabled = true
port = ssh
maxretry = 3
EOF

sudo systemctl enable fail2ban
sudo systemctl restart fail2ban
```

### 7.2 Security Monitoring

```bash
# Check for failed login attempts
sudo grep "Failed password" /var/log/auth.log | tail -20

# List currently logged in users
who
last

# Check for listening ports
sudo ss -tulnp

# Check for SUID files
sudo find / -perm -4000 -type f 2>/dev/null
```

---

## 8. Backup and Recovery

### 8.1 Server Configuration Backup

```bash
#!/bin/bash
# backup_server_config.sh
DATE=$(date +%Y%m%d_%H%M%S)
HOSTNAME=$(hostname)
BACKUP_DIR="/backup/config/${HOSTNAME}"
S3_BUCKET="s3://sd-backups/server-configs"

sudo mkdir -p $BACKUP_DIR

# Backup critical configuration
sudo tar -czf $BACKUP_DIR/etc_${DATE}.tar.gz \
    /etc/ssh/sshd_config \
    /etc/ufw/ \
    /etc/nginx/ \
    /etc/odoo/ \
    /etc/postgresql/ \
    2>/dev/null

# Backup user list
sudo getent passwd > $BACKUP_DIR/passwd_${DATE}.txt
sudo dpkg --get-selections > $BACKUP_DIR/packages_${DATE}.txt

# Upload to S3
tar -czf /backup/${HOSTNAME}_config_${DATE}.tar.gz -C /backup/config ${HOSTNAME}
aws s3 cp /backup/${HOSTNAME}_config_${DATE}.tar.gz $S3_BUCKET/
```

### 8.2 Server Recovery Procedures

```bash
#!/bin/bash
# server_recovery.sh
BACKUP_FILE="$1"

# Download backup if needed
if [[ $BACKUP_FILE == s3://* ]]; then
    aws s3 cp $BACKUP_FILE /tmp/config_backup.tar.gz
    BACKUP_FILE="/tmp/config_backup.tar.gz"
fi

# Extract backup
sudo tar -xzf $BACKUP_FILE -C /

# Restore packages
sudo dpkg --set-selections < /backup/config/packages_*.txt
sudo apt-get dselect-upgrade -y

# Restart services
sudo systemctl restart sshd
sudo systemctl restart nginx
```

---

## 9. Troubleshooting

### 9.1 Boot Issues

```bash
# Check boot log
sudo journalctl -b

# Check for filesystem errors
sudo fsck -n /dev/xvda1

# Check disk space
df -h
```

### 9.2 Network Issues

```bash
# Check network interface
ip addr show

# Check routing
ip route show

# Test connectivity
ping 8.8.8.8

# Check DNS
nslookup google.com

# Check firewall
sudo ufw status verbose
```

### 9.3 Performance Issues

```bash
# Check resource usage
htop
vmstat 1 10

# Check for high CPU processes
ps aux --sort=-%cpu | head -20

# Check disk I/O
iostat -x 1 10

# Check for swapping
vmstat -s | grep -i swap
```

---

**Document Owner:** Infrastructure Team  
**Next Review Date:** May 8, 2026

---
*End of Server Administration Procedures*
