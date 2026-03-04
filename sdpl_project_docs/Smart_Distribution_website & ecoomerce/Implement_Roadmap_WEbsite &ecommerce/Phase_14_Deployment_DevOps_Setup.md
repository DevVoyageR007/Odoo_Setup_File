# Phase 14: Production Deployment & DevOps Setup

**Duration:** Week 15 (5 days, 40 hours)
**Target Completion:** End of Week 15

---

## Phase Overview

### Objective

Set up production infrastructure on Ubuntu 24.04 LTS servers, configure Nginx reverse proxy, implement Docker containerization for Next.js frontend, migrate to production PostgreSQL database, configure SSL certificates, set up CI/CD pipeline with GitHub Actions, implement monitoring with Prometheus and Grafana, configure centralized logging with Loki, set up DNS and domain configuration, and create comprehensive deployment documentation for production readiness.

### Key Deliverables

- [ ] Production Ubuntu 24.04 LTS servers configured
- [ ] Nginx reverse proxy with SSL/TLS
- [ ] Docker containers for frontend and services
- [ ] Production PostgreSQL database migrated
- [ ] Redis cluster for caching and sessions
- [ ] SSL certificates (Let's Encrypt) configured
- [ ] CI/CD pipeline (GitHub Actions) operational
- [ ] Prometheus monitoring collecting metrics
- [ ] Grafana dashboards for visualization
- [ ] Loki centralized logging
- [ ] DNS configuration completed
- [ ] Domain mapping and redirects
- [ ] Automated deployment scripts
- [ ] Rollback procedures documented

### Success Criteria

- Production servers accessible and secure
- Nginx serving traffic efficiently
- Docker containers running stably
- Database migrated without data loss
- SSL/TLS A+ rating on SSLLabs
- CI/CD deploying automatically on merge
- Prometheus collecting all metrics
- Grafana dashboards showing real-time data
- Logs centralized and searchable
- DNS resolving correctly
- Zero-downtime deployment working
- Rollback tested successfully
- Uptime > 99.9%
- Deployment documentation complete

### Total Hours

**40 hours** across 10 milestones over 1 week

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 13 completed (optimization and security)
- [ ] All testing passed
- [ ] Production servers provisioned
- [ ] Domain registered and DNS accessible
- [ ] SSL certificates ready
- [ ] GitHub repository set up
- [ ] Production credentials secured

### Required Infrastructure

**Servers:**
- 1x Application Server (4 CPU, 16GB RAM)
- 1x Database Server (4 CPU, 16GB RAM, SSD)
- 1x Load Balancer / Reverse Proxy (2 CPU, 4GB RAM)
- Optional: Separate Redis and monitoring server

**Services:**
- Ubuntu 24.04 LTS
- PostgreSQL 16
- Redis 7.x
- Nginx 1.24+
- Docker 24.x
- Node.js 20 LTS
- Python 3.11

### Required Accounts

- Domain registrar access
- CloudFlare account
- GitHub account
- Docker Hub account
- Sentry account
- Backup storage (AWS S3/Wasabi)

---

## Milestones

### Milestone 14.1: Production Server Setup (Ubuntu 24.04)

**Objective:** Provision and configure production Ubuntu 24.04 LTS servers with security hardening, user management, and base software installation.

**Tasks:**

1. Initial server setup
   ```bash
   # Update system
   sudo apt update && sudo apt upgrade -y

   # Install essential packages
   sudo apt install -y build-essential git curl wget vim htop net-tools \
     software-properties-common apt-transport-https ca-certificates \
     gnupg lsb-release ufw fail2ban

   # Create deployment user
   sudo adduser --disabled-password --gecos "" deployer
   sudo usermod -aG sudo deployer

   # Configure SSH key authentication
   sudo su - deployer
   mkdir -p ~/.ssh
   chmod 700 ~/.ssh
   echo "your-public-key" >> ~/.ssh/authorized_keys
   chmod 600 ~/.ssh/authorized_keys
   ```

2. Harden SSH configuration
   ```bash
   sudo vim /etc/ssh/sshd_config

   # Make these changes:
   PermitRootLogin no
   PasswordAuthentication no
   PubkeyAuthentication yes
   Port 2222  # Change default port
   MaxAuthTries 3
   LoginGraceTime 30

   sudo systemctl restart sshd
   ```

3. Configure firewall
   ```bash
   sudo ufw default deny incoming
   sudo ufw default allow outgoing
   sudo ufw allow 2222/tcp comment 'SSH'
   sudo ufw allow 80/tcp comment 'HTTP'
   sudo ufw allow 443/tcp comment 'HTTPS'
   sudo ufw allow from 10.0.0.0/24 to any port 5432 comment 'PostgreSQL internal'
   sudo ufw enable
   ```

4. Install and configure Fail2ban
   ```bash
   sudo cp /etc/fail2ban/jail.conf /etc/fail2ban/jail.local

   sudo cat >> /etc/fail2ban/jail.local << 'EOF'
[sshd]
enabled = true
port = 2222
maxretry = 3
findtime = 600
bantime = 3600

[nginx-limit-req]
enabled = true
filter = nginx-limit-req
port = http,https
logpath = /var/log/nginx/error.log
maxretry = 5
EOF

   sudo systemctl enable fail2ban
   sudo systemctl start fail2ban
   ```

5. Set up automatic security updates
   ```bash
   sudo apt install -y unattended-upgrades
   sudo dpkg-reconfigure -plow unattended-upgrades
   ```

6. Configure system limits
   ```bash
   sudo cat >> /etc/security/limits.conf << 'EOF'
*  soft  nofile  65536
*  hard  nofile  65536
*  soft  nproc   32768
*  hard  nproc   32768
EOF
   ```

7. Install monitoring agents
8. Set up NTP for time synchronization
9. Create deployment directories
10. Document server configuration

**Technologies Used:**
- Ubuntu 24.04 LTS
- ufw firewall
- Fail2ban
- SSH hardening
- System optimization

**Time Estimate:** 4 hours

**Success Criteria:**
- All servers accessible via SSH key only
- Firewall configured correctly
- Fail2ban protecting services
- Automatic updates enabled
- System limits configured
- Documentation complete

**Validation Steps:**
```bash
# Test SSH
ssh deployer@server-ip -p 2222

# Check firewall
sudo ufw status verbose

# Check Fail2ban
sudo fail2ban-client status

# Verify updates
sudo unattended-upgrade --dry-run
```

---

### Milestone 14.2: Nginx Reverse Proxy Configuration

**Objective:** Configure Nginx as reverse proxy with SSL/TLS, load balancing, caching, and security headers.

**Tasks:**

1. Install Nginx
   ```bash
   sudo apt install -y nginx
   sudo systemctl enable nginx
   ```

2. Configure Nginx for Next.js
   ```nginx
   # /etc/nginx/sites-available/smartdistribution
   upstream nextjs_app {
       server 127.0.0.1:3000;
       keepalive 64;
   }

   upstream odoo_backend {
       server 127.0.0.1:8069;
       keepalive 64;
   }

   # HTTP to HTTPS redirect
   server {
       listen 80;
       listen [::]:80;
       server_name smartdistribution.com.bd www.smartdistribution.com.bd;

       location /.well-known/acme-challenge/ {
           root /var/www/certbot;
       }

       location / {
           return 301 https://$server_name$request_uri;
       }
   }

   # HTTPS server
   server {
       listen 443 ssl http2;
       listen [::]:443 ssl http2;
       server_name smartdistribution.com.bd www.smartdistribution.com.bd;

       # SSL Configuration
       ssl_certificate /etc/letsencrypt/live/smartdistribution.com.bd/fullchain.pem;
       ssl_certificate_key /etc/letsencrypt/live/smartdistribution.com.bd/privkey.pem;
       ssl_protocols TLSv1.2 TLSv1.3;
       ssl_ciphers HIGH:!aNULL:!MD5;
       ssl_prefer_server_ciphers on;
       ssl_session_cache shared:SSL:10m;
       ssl_session_timeout 10m;

       # Security Headers
       add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
       add_header X-Frame-Options "SAMEORIGIN" always;
       add_header X-Content-Type-Options "nosniff" always;
       add_header X-XSS-Protection "1; mode=block" always;
       add_header Referrer-Policy "strict-origin-when-cross-origin" always;

       # Gzip compression
       gzip on;
       gzip_vary on;
       gzip_min_length 1024;
       gzip_types text/plain text/css text/xml text/javascript application/javascript application/xml+rss application/json;

       # Next.js frontend
       location / {
           proxy_pass http://nextjs_app;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
           proxy_cache_bypass $http_upgrade;
       }

       # Odoo API backend
       location /api {
           proxy_pass http://odoo_backend;
           proxy_http_version 1.1;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;

           # Rate limiting
           limit_req zone=api_limit burst=20 nodelay;
       }

       # Static files caching
       location ~* \.(jpg|jpeg|png|gif|ico|css|js|woff|woff2|ttf|svg)$ {
           expires 1y;
           add_header Cache-Control "public, immutable";
           access_log off;
       }

       # Logs
       access_log /var/log/nginx/smartdist_access.log combined;
       error_log /var/log/nginx/smartdist_error.log warn;
   }
   ```

3. Configure rate limiting
   ```nginx
   # /etc/nginx/nginx.conf
   http {
       # Rate limiting zones
       limit_req_zone $binary_remote_addr zone=api_limit:10m rate=100r/m;
       limit_req_zone $binary_remote_addr zone=login_limit:10m rate=5r/m;

       # Connection limiting
       limit_conn_zone $binary_remote_addr zone=addr:10m;
   }
   ```

4. Enable site and test configuration
   ```bash
   sudo ln -s /etc/nginx/sites-available/smartdistribution /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl reload nginx
   ```

5. Set up SSL with Let's Encrypt (handled in next milestone)

**Technologies Used:**
- Nginx 1.24+
- HTTP/2
- SSL/TLS
- Reverse proxy
- Caching

**Time Estimate:** 3 hours

**Success Criteria:**
- Nginx serving traffic
- Reverse proxy working
- Security headers set
- Gzip compression enabled
- Rate limiting active
- SSL ready for certificates

---

### Milestone 14.3: SSL/TLS Certificate Configuration

**Objective:** Obtain and configure Let's Encrypt SSL certificates with auto-renewal and achieve A+ rating.

**Tasks:**

1. Install Certbot
   ```bash
   sudo apt install -y certbot python3-certbot-nginx
   ```

2. Obtain SSL certificate
   ```bash
   sudo certbot --nginx -d smartdistribution.com.bd -d www.smartdistribution.com.bd \
     --email admin@smartdistribution.com.bd \
     --agree-tos \
     --no-eff-email \
     --redirect
   ```

3. Test auto-renewal
   ```bash
   sudo certbot renew --dry-run
   ```

4. Set up auto-renewal cron
   ```bash
   sudo crontab -e

   # Add:
   0 3 * * * certbot renew --quiet --post-hook "systemctl reload nginx"
   ```

5. Configure OCSP stapling
6. Test SSL configuration
   ```bash
   # Test with SSLLabs
   # https://www.ssllabs.com/ssltest/analyze.html?d=smartdistribution.com.bd
   ```

**Technologies Used:**
- Let's Encrypt
- Certbot
- SSL/TLS 1.3
- OCSP stapling

**Time Estimate:** 2 hours

**Success Criteria:**
- SSL certificates obtained
- HTTPS working correctly
- Auto-renewal configured
- SSLLabs A+ rating achieved
- HSTS enabled

---

### Milestone 14.4: Docker Containerization

**Objective:** Containerize Next.js frontend and supporting services using Docker with Docker Compose orchestration.

**Tasks:**

1. Install Docker
   ```bash
   # Add Docker repository
   curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

   echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

   sudo apt update
   sudo apt install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

   # Add user to docker group
   sudo usermod -aG docker $USER
   ```

2. Create Dockerfile for Next.js
   ```dockerfile
   # Dockerfile
   FROM node:20-alpine AS base

   # Dependencies
   FROM base AS deps
   WORKDIR /app

   COPY package.json package-lock.json ./
   RUN npm ci

   # Builder
   FROM base AS builder
   WORKDIR /app

   COPY --from=deps /app/node_modules ./node_modules
   COPY . .

   ENV NEXT_TELEMETRY_DISABLED 1
   RUN npm run build

   # Runner
   FROM base AS runner
   WORKDIR /app

   ENV NODE_ENV production
   ENV NEXT_TELEMETRY_DISABLED 1

   RUN addgroup --system --gid 1001 nodejs
   RUN adduser --system --uid 1001 nextjs

   COPY --from=builder /app/public ./public
   COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
   COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

   USER nextjs

   EXPOSE 3000

   ENV PORT 3000
   ENV HOSTNAME "0.0.0.0"

   CMD ["node", "server.js"]
   ```

3. Create docker-compose.yml
   ```yaml
   version: '3.8'

   services:
     frontend:
       build:
         context: ./nextjs-frontend
         dockerfile: Dockerfile
       container_name: smartdist_frontend
       ports:
         - "3000:3000"
       environment:
         - NEXT_PUBLIC_API_URL=http://odoo:8069
         - NODE_ENV=production
       restart: unless-stopped
       networks:
         - smartdist_network

     redis:
       image: redis:7-alpine
       container_name: smartdist_redis
       ports:
         - "6379:6379"
       volumes:
         - redis_data:/data
       restart: unless-stopped
       networks:
         - smartdist_network

     nginx:
       image: nginx:alpine
       container_name: smartdist_nginx
       ports:
         - "80:80"
         - "443:443"
       volumes:
         - ./nginx/nginx.conf:/etc/nginx/nginx.conf
         - ./nginx/sites:/etc/nginx/sites-available
         - /etc/letsencrypt:/etc/letsencrypt
       restart: unless-stopped
       networks:
         - smartdist_network

   networks:
     smartdist_network:
       driver: bridge

   volumes:
     redis_data:
   ```

4. Build and run containers
   ```bash
   docker compose up -d --build
   ```

5. Set up health checks
6. Configure log rotation for containers

**Technologies Used:**
- Docker 24.x
- Docker Compose
- Multi-stage builds
- Alpine Linux

**Time Estimate:** 4 hours

**Success Criteria:**
- Containers building successfully
- Services running stably
- Health checks passing
- Logs accessible
- Auto-restart configured

---

### Milestone 14.5: Production PostgreSQL Migration

**Objective:** Set up production PostgreSQL database with replication, backups, and migrate data from development.

**Tasks:**

1. Install PostgreSQL 16
   ```bash
   sudo apt install -y postgresql-16 postgresql-contrib-16

   sudo systemctl enable postgresql
   sudo systemctl start postgresql
   ```

2. Configure PostgreSQL for production
   ```bash
   sudo vim /etc/postgresql/16/main/postgresql.conf

   # Performance tuning
   max_connections = 200
   shared_buffers = 4GB
   effective_cache_size = 12GB
   maintenance_work_mem = 1GB
   work_mem = 16MB
   random_page_cost = 1.1
   effective_io_concurrency = 200
   wal_buffers = 16MB
   max_wal_size = 4GB
   ```

3. Create production database
   ```bash
   sudo -u postgres psql << 'EOF'
   CREATE DATABASE smart_distribution_prod;
   CREATE USER odoo_prod WITH PASSWORD 'secure_password_here';
   GRANT ALL PRIVILEGES ON DATABASE smart_distribution_prod TO odoo_prod;
   \c smart_distribution_prod
   GRANT ALL ON SCHEMA public TO odoo_prod;
   EOF
   ```

4. Migrate data from development
   ```bash
   # Dump development database
   pg_dump smart_distribution > smart_dist_dev.sql

   # Restore to production
   psql -U odoo_prod -d smart_distribution_prod < smart_dist_dev.sql
   ```

5. Set up automated backups
6. Configure connection pooling with PgBouncer

**Technologies Used:**
- PostgreSQL 16
- PgBouncer
- pg_dump/pg_restore

**Time Estimate:** 4 hours

**Success Criteria:**
- PostgreSQL installed and running
- Database migrated successfully
- Backups configured
- Connection pooling working
- Performance tuned

---

### Milestone 14.6: CI/CD Pipeline with GitHub Actions

**Objective:** Set up automated CI/CD pipeline for continuous integration and deployment using GitHub Actions.

**Tasks:**

1. Create GitHub Actions workflow
   ```yaml
   # .github/workflows/deploy-production.yml
   name: Deploy to Production

   on:
     push:
       branches: [ main ]
     workflow_dispatch:

   jobs:
     test:
       runs-on: ubuntu-latest

       steps:
       - uses: actions/checkout@v3

       - name: Set up Python
         uses: actions/setup-python@v4
         with:
           python-version: '3.11'

       - name: Run Python tests
         run: |
           pip install pytest pytest-cov
           pytest

       - name: Set up Node.js
         uses: actions/setup-node@v3
         with:
           node-version: '20'

       - name: Run frontend tests
         working-directory: ./nextjs-frontend
         run: |
           npm ci
           npm test

     deploy:
       needs: test
       runs-on: ubuntu-latest
       if: github.ref == 'refs/heads/main'

       steps:
       - uses: actions/checkout@v3

       - name: Deploy to production
         env:
           SSH_PRIVATE_KEY: ${{ secrets.SSH_PRIVATE_KEY }}
           SERVER_IP: ${{ secrets.SERVER_IP }}
         run: |
           echo "$SSH_PRIVATE_KEY" > key.pem
           chmod 600 key.pem

           ssh -i key.pem -o StrictHostKeyChecking=no deployer@$SERVER_IP << 'EOF'
             cd /opt/smartdistribution
             git pull origin main
             docker compose down
             docker compose up -d --build
             docker compose ps
           EOF

       - name: Health check
         run: |
           sleep 30
           curl -f https://smartdistribution.com.bd/api/health || exit 1

       - name: Notify deployment
         if: always()
         uses: 8398a7/action-slack@v3
         with:
           status: ${{ job.status }}
           webhook_url: ${{ secrets.SLACK_WEBHOOK }}
   ```

2. Set up GitHub secrets
3. Configure deployment keys
4. Test deployment pipeline
5. Set up rollback procedure

**Technologies Used:**
- GitHub Actions
- SSH deployment
- Docker deployment
- Health checks

**Time Estimate:** 4 hours

**Success Criteria:**
- CI/CD pipeline running
- Tests executed on push
- Deployment automated
- Health checks passing
- Rollback tested

---

### Milestone 14.7: Monitoring with Prometheus & Grafana

**Objective:** Set up comprehensive monitoring with Prometheus for metrics collection and Grafana for visualization.

**Tasks:**

1. Install Prometheus
2. Configure Prometheus exporters
3. Install Grafana
4. Create Grafana dashboards
5. Set up alerting rules
6. Configure alert notifications

**Technologies Used:**
- Prometheus
- Grafana
- Node Exporter
- PostgreSQL Exporter
- Nginx Exporter

**Time Estimate:** 5 hours

**Success Criteria:**
- Prometheus collecting metrics
- Grafana dashboards operational
- Alerts configured
- Real-time monitoring working

---

### Milestone 14.8: Centralized Logging with Loki

**Objective:** Implement centralized logging using Grafana Loki for log aggregation and analysis.

**Tasks:**

1. Install Loki
2. Configure Promtail for log collection
3. Set up log retention policies
4. Create log dashboards in Grafana
5. Set up log-based alerts

**Technologies Used:**
- Grafana Loki
- Promtail
- Log aggregation

**Time Estimate:** 3 hours

**Success Criteria:**
- Logs centralized
- Search working
- Retention configured
- Dashboards showing logs

---

### Milestone 14.9: DNS Configuration & Domain Mapping

**Objective:** Configure DNS records, domain mapping, and redirects for production domain.

**Tasks:**

1. Configure DNS A records
2. Set up www redirect
3. Configure MX records for email
4. Set up SPF, DKIM, DMARC
5. Configure subdomain routing
6. Test DNS propagation

**Technologies Used:**
- DNS management
- CloudFlare
- Email configuration

**Time Estimate:** 2 hours

**Success Criteria:**
- Domain resolving correctly
- www redirect working
- Email configured
- SSL certificates valid
- Subdomains routed

---

### Milestone 14.10: Deployment Documentation & Procedures

**Objective:** Create comprehensive deployment documentation, runbooks, and disaster recovery procedures.

**Tasks:**

1. Document deployment process
2. Create rollback procedures
3. Write disaster recovery plan
4. Document monitoring and alerts
5. Create troubleshooting guide
6. Set up on-call rotation
7. Conduct deployment dry run
8. Train operations team

**Technologies Used:**
- Documentation tools
- Runbook templates
- Disaster recovery planning

**Time Estimate:** 9 hours

**Success Criteria:**
- Documentation complete
- Procedures tested
- Team trained
- Dry run successful
- Sign-off obtained

---

## Phase Completion Checklist

- [ ] Production servers configured
- [ ] Nginx reverse proxy operational
- [ ] SSL/TLS certificates active
- [ ] Docker containers running
- [ ] Database migrated successfully
- [ ] CI/CD pipeline automated
- [ ] Prometheus monitoring collecting
- [ ] Grafana dashboards live
- [ ] Loki logging centralized
- [ ] DNS configured correctly
- [ ] Deployment scripts working
- [ ] Documentation complete
- [ ] Team trained
- [ ] Backups automated
- [ ] Production ready

## Next Steps

- **Phase 15:** UAT, training, and go-live
- Conduct user acceptance testing
- Train all users
- Execute soft launch
- Monitor and optimize

**Phase 14 Total Duration:** 40 hours (Week 15)
**Phase 14 Completion:** End of Week 15
