# Jenkins CI/CD Pipeline Setup Guide
## Smart Distribution ERP (Odoo 19)

This guide walks you through setting up a complete CI/CD pipeline where:
- Jenkins runs **inside a Docker container**
- Jenkins builds, deploys, and updates your Odoo app
- Only changed modules get updated on each deploy

---

## Prerequisites

- [x] Jenkins running as a Docker container on your server
- [x] Docker installed on the host server
- [x] Git repository: `https://github.com/Unisoftltd/usl_smart_distribution_erp.git`
- [x] PostgreSQL running on the host (localhost:5432)

---

## Step 1: Run Jenkins Container with Docker Access

Since Jenkins is inside Docker, it needs access to the **host's Docker daemon** to build and run containers. You do this by mounting the Docker socket.

### If Jenkins is already running — recreate it:

```bash
docker stop jenkins-blueocean && docker rm jenkins-blueocean

docker run -d \
    --name jenkins-blueocean \
    --restart unless-stopped \
    -p 8080:8080 \
    -p 50000:50000 \
    -v jenkins-data:/var/jenkins_home \
    -v jenkins-docker-certs:/certs/client:ro \
    -v /var/run/docker.sock:/var/run/docker.sock \
    -v /usr/bin/docker:/usr/bin/docker \
    -v /opt/jenkins:/opt/jenkins \
    -e TZ=Asia/Dhaka \
    myjenkins-blueocean:2.555.1-1
```

### What each mount does:

| Mount | Purpose |
|-------|---------|
| `-v jenkins-data:/var/jenkins_home` | Persists Jenkins data (jobs, plugins, config) |
| `-v jenkins-docker-certs:/certs/client:ro` | Docker TLS certificates (existing) |
| `-v /var/run/docker.sock:/var/run/docker.sock` | Lets Jenkins control the host's Docker daemon |
| `-v /usr/bin/docker:/usr/bin/docker` | Gives Jenkins the `docker` CLI binary |
| `-v /opt/jenkins:/opt/jenkins` | Shares the odoo.conf file with Jenkins |

### Fix Docker socket permissions:

The Jenkins container runs as user `jenkins` (UID 1000), but the Docker socket is owned by root. Fix this:

```bash
# Option A: Quick fix — make Docker socket accessible
sudo chmod 666 /var/run/docker.sock

# Option B: Fix from inside the Jenkins container
docker exec -u root jenkins-blueocean chmod 666 /var/run/docker.sock
```

### Verify Jenkins can run Docker:

```bash
# Test from inside Jenkins container
docker exec jenkins-blueocean docker ps
```

You should see a list of running containers (including Jenkins itself). If this works, you're good.

---

## Step 2: Install Required Jenkins Plugins

Go to **Manage Jenkins > Plugins > Available Plugins** and install:

| Plugin | Purpose |
|--------|---------|
| **Pipeline** | Declarative pipeline support |
| **Git** | Git SCM integration |

That's it. Just these two for polling-based setup.

After installing, click **Restart Jenkins when no jobs are running**.

---

## Step 3: Prepare the Server Config File

Your `odoo.conf` needs to exist on the **host server** at `/opt/jenkins/odoo.conf`. Jenkins will mount this into the Odoo container.

```bash
# On the HOST SERVER (not inside Jenkins container):
sudo mkdir -p /opt/jenkins

# Copy your odoo.conf there (use the one from your repo or create production version)
sudo nano /opt/jenkins/odoo.conf
```

Paste this (adjust for your production DB):

```ini
[options]
addons_path = /opt/odoo/addons,
              /opt/odoo/odoo/addons,
              /opt/odoo/oca_addons/web,
              /opt/odoo/oca_addons/account-financial-reporting,
              /opt/odoo/oca_addons/mis-builder,
              /opt/odoo/oca_addons/account-reconcile,
              /opt/odoo/oca_addons/account-payment,
              /opt/odoo/oca_addons/account-invoicing,
              /opt/odoo/oca_addons/credit-control,
              /opt/odoo/oca_addons/sale-workflow,
              /opt/odoo/oca_addons/purchase-workflow,
              /opt/odoo/oca_addons/server-ux,
              /opt/odoo/oca_addons/stock-logistics-workflow,
              /opt/odoo/oca_addons/manufacture,
              /opt/odoo/oca_addons/reporting-engine,
              /opt/odoo/oca_addons/partner-contact,
              /opt/odoo/oca_addons/brand,
              /opt/odoo/oca_addons/server-tools,
              /opt/odoo/oca_addons/queue,
              /opt/odoo/oca_addons/server-auth,
              /opt/odoo/marketplace_addons,
              /opt/odoo/custom_addons

admin_passwd = YOUR_SECURE_ADMIN_PASSWORD
db_host = localhost
db_port = 5432
db_user = distribution19
db_password = distribution19
http_port = 8019
data_dir = /var/lib/odoo
limit_time_cpu = 12000000
limit_time_real = 120000000
limit_memory_hard = 3368706371
limit_memory_soft = 2831835734
log_level = info
log_db = False
```

```bash
sudo chmod 644 /opt/jenkins/odoo.conf
```

> **Important:** This file is mounted into the Jenkins container at `/opt/jenkins/` (from Step 1).
> Jenkins then mounts it into the Odoo container during deployment.

---

## Step 4: Add GitHub Credentials in Jenkins

1. Go to **Manage Jenkins > Credentials > System > Global credentials (unrestricted)**
2. Click **Add Credentials**
   - Kind: **Username with password**
   - Username: Your GitHub username
   - Password: Your **GitHub Personal Access Token** (not password)
   - ID: `github-creds`
3. Click **Create**

**To create a GitHub PAT:**
GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token → select scope: `repo`

---

## Step 5: Create the Jenkins Pipeline Job

1. Go to **Jenkins Dashboard > New Item**
2. Enter name: `Smart-Distribution-ERP`
3. Select **Pipeline** and click **OK**

### Configure the job:

**Build Triggers:**
- Check **Poll SCM** → Schedule: `*/2 * * * *`

**Pipeline section:**
- Definition: **Pipeline script from SCM**
- SCM: **Git**
- Repository URL: `https://github.com/Unisoftltd/usl_smart_distribution_erp.git`
- Credentials: Select `github-creds` (created in Step 4)
- Branch: `*/jihad_dev` (or whichever branch you want to auto-deploy from)
- Script Path: `Jenkinsfile`
- Lightweight checkout: Yes

4. Click **Save**

---

## Step 6: Push the Jenkinsfile to Your Repo

The `Jenkinsfile` must be in the root of your Git repository. It's already created in your project — just commit and push it:

```bash
# From your local machine
git add Jenkinsfile
git commit -m "Add Jenkins CI/CD pipeline"
git push origin jihad_dev
```

Jenkins will pull this file from the repo each time it runs.

---

## Step 7: Test the Pipeline

### Manual trigger (first time):
1. Go to the pipeline job in Jenkins
2. Click **Build Now**
3. Click the build number → **Console Output** to watch it run

### Automatic trigger:
1. Make any commit and push to the target branch
2. Within 2 minutes, Jenkins will detect the change and start the pipeline
3. Check Jenkins dashboard for the build status

---

## Step 8: Verify Deployment

After a successful pipeline run:

```bash
# On the HOST SERVER:

# Check container is running
docker ps | grep sd_erp

# Check Odoo health endpoint
curl -f http://localhost:8019/web/health

# Check Odoo logs
docker logs sd_erp --tail 50

# Check which image is running
docker inspect sd_erp | grep Image
```

---

## How It All Works Together

```
┌─────────────────────────────────────────────────────────┐
│                      HOST SERVER                        │
│                                                         │
│  ┌─────────────┐     ┌──────────────────────────────┐  │
│  │  PostgreSQL  │     │     Docker Daemon            │  │
│  │  localhost:  │     │     /var/run/docker.sock     │  │
│  │  5432        │     │                              │  │
│  └──────┬───────┘     │  ┌────────────────────────┐ │  │
│         │             │  │  Jenkins Container     │ │  │
│         │             │  │  (mounted socket)      │ │  │
│         │             │  │                        │ │  │
│         │             │  │  - Polls Git every 2m  │ │  │
│         │             │  │  - Builds Odoo image   │ │  │
│         │             │  │  - Runs sd_erp container│ │  │
│         │             │  │  - Updates modules     │ │  │
│         │             │  └────────────────────────┘ │  │
│         │             │                              │  │
│         │             │  ┌────────────────────────┐ │  │
│         ├─────────────┼─▶│  Odoo Container        │ │  │
│         │             │  │  (sd_erp, port 8019)   │ │  │
│         │             │  └────────────────────────┘ │  │
│         │             └──────────────────────────────┘  │
│         │                                               │
│  ┌──────┴───────┐     ┌───────────────────┐            │
│  │ /opt/jenkins/ │     │  GitHub Repo      │            │
│  │  odoo.conf    │     │  ( polled )       │            │
│  └──────────────┘     └───────────────────┘            │
└─────────────────────────────────────────────────────────┘
```

### Pipeline Stages:

| Stage | What it does |
|-------|-------------|
| **Checkout** | Pulls latest code from Git |
| **Detect Changes** | Compares commits to find which `custom_addons/*` modules changed |
| **Build Image** | Builds new Docker image tagged with build number |
| **Stop Old Container** | Gracefully stops and removes the running `sd_erp` container |
| **Run Container** | Starts a new container with the fresh image |
| **Health Check** | Waits up to 5 minutes for Odoo's `/web/health` endpoint |
| **Update Modules** | Runs `-u module1,module2` on changed modules only |
| **Verify Deployment** | Final health check after module update and restart |
| **Cleanup** | Removes old Docker images (keeps last 3 builds) |

---

## Rollback Strategy

The pipeline **automatically attempts rollback** on failure:
1. Stops the failed container
2. Re-runs the last known good image (`latest` tag)

### Manual rollback:
```bash
# Find previous image builds
docker images usl-smart-distribution-erp

# Rollback to a specific build
docker stop sd_erp && docker rm sd_erp
docker run -d \
    --name sd_erp \
    --network host \
    --restart unless-stopped \
    -e TZ=Asia/Dhaka \
    -v odoo-filestore:/var/lib/odoo \
    -v /opt/jenkins/odoo.conf:/etc/odoo/odoo.conf:ro \
    usl-smart-distribution-erp:BUILD_NUMBER
```

---

## Troubleshooting

### "permission denied while trying to connect to the Docker daemon"
```bash
# Fix socket permissions
sudo chmod 666 /var/run/docker.sock

# Or restart Jenkins container with the fix
docker exec -u root jenkins-blueocean chmod 666 /var/run/docker.sock
```

### "docker: not found" inside Jenkins
```bash
# The docker binary path might differ. Find it:
which docker

# Recreate Jenkins with correct path:
# Replace /usr/bin/docker with the output of `which docker`
```

### Port 8019 already in use
```bash
# Find what's using it
sudo lsof -i :8019
# Stop old container
docker stop sd_erp
```

### Module update fails
```bash
# Check Odoo logs for the error
docker logs sd_erp --tail 200

# Manually update a specific module
docker exec sd_erp python3 odoo-bin \
    -c /etc/odoo/odoo.conf \
    -d distribution19 \
    -u sd_accounting \
    --stop-after-init
docker restart sd_erp
```

### Database connection fails
```bash
# Verify PostgreSQL is running on the host
sudo systemctl status postgresql

# Test connection
psql -h localhost -U distribution19 -d distribution19
```

---

## Security Notes

- **Never commit `odoo.conf` with production credentials** to the repo
- The `/opt/jenkins/odoo.conf` is server-only — not in Git
- Use Jenkins Credentials store for GitHub PATs
- The Docker socket mount gives Jenkins full Docker access — make sure only trusted users can modify Jenkins jobs
- Consider adding authentication to Jenkins (Manage Jenkins > Security)
