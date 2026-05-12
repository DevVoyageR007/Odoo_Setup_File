# Jenkins CI/CD — Remote Deployment via Docker Hub
## Use Docker Hub as a Registry for Remote Deployment

This guide covers deploying to a remote server using **Docker Hub** as the image registry.

---

## Architecture

```
┌─────────────────────┐                  ┌─────────────────────────┐
│   Jenkins Server     │                  │   Deployment Server      │
│   (182.160.110.105)  │                  │   (your remote server)   │
│                      │                  │                          │
│  ┌────────────────┐  │   Docker Hub     │  ┌────────────────────┐  │
│  │  Jenkins       │──┼──push──▶🐳──────┼──│  docker pull       │  │
│  │  Container     │  │                  │  └────────┬───────────┘  │
│  │                │  │                  │           │              │
│  │  1. Pull code  │  │                  │  ┌────────▼───────────┐  │
│  │  2. Build image│  │                  │  │  Run container     │  │
│  │  3. Push image │──┼─────────────────▶│  │  Update modules    │  │
│  └────────────────┘  │                  │  └────────────────────┘  │
└─────────────────────┘                  └─────────────────────────┘
```

**Advantage over SCP:** Faster on slow networks — Docker Hub handles the transfer, and `docker pull` only downloads changed layers.

---

## Step 1: Create a Docker Hub Account & Repository

1. Create account at https://hub.docker.com (if you don't have one)
2. Click **Create Repository**
3. Name: `usl-smart-distribution-erp`
4. Visibility: **Private** (recommended — your image contains custom code)
5. Note your **Docker Hub username**

---

## Step 2: Add Docker Hub Credentials in Jenkins

1. Go to **Manage Jenkins > Credentials > System > Global credentials**
2. Click **Add Credentials**
   - Kind: **Username with password**
   - Username: Your Docker Hub username
   - Password: Your Docker Hub **Access Token** (not your password)
   - ID: `docker-hub-creds`

**To create an Access Token:**
Docker Hub → Account Settings → Security → New Access Token → Read & Write

---

## Step 3: Login to Docker Hub on the Remote Server

```bash
# On the REMOTE deployment server:
docker login
# Enter Docker Hub username and Access Token
```

This is needed so the remote server can pull your private image.

---

## Step 4: Set Up SSH Access from Jenkins to Remote Server

### 4a. Generate SSH key inside Jenkins container:

```bash
docker exec -it -u root jenkins-blueocean bash

# Generate SSH key (no passphrase)
ssh-keygen -t rsa -b 4096 -f /var/jenkins_home/.ssh/id_rsa -N ""

# Display the public key
cat /var/jenkins_home/.ssh/id_rsa.pub

# Copy the output, then exit
exit
```

### 4b. Add the public key to the remote server:

```bash
# On the REMOTE deployment server:
echo "PASTE_THE_PUBLIC_KEY_HERE" >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
```

### 4c. Test the SSH connection:

```bash
docker exec -it jenkins-blueocean ssh REMOTE_USER@REMOTE_SERVER_IP
# Type yes if asked, then exit
```

---

## Step 5: Prepare the Remote Server

### 5a. Install Docker:

```bash
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER
```

### 5b. Create the odoo.conf:

```bash
sudo mkdir -p /opt/jenkins
sudo nano /opt/jenkins/odoo.conf
```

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
db_name = Jenkin_TEST
http_port = 8819
data_dir = /var/lib/odoo
limit_time_cpu = 12000000
limit_time_real = 120000000
limit_memory_hard = 3368706371
limit_memory_soft = 2831835734
log_level = info
log_db = False
```

### 5c. Create volume and PostgreSQL:

```bash
docker volume create odoo-filestore

sudo apt install postgresql postgresql-contrib
sudo -u postgres createuser -s distribution19
sudo -u postgres psql -c "ALTER USER distribution19 WITH PASSWORD 'distribution19';"
sudo -u postgres createdb -O distribution19 Jenkin_TEST
```

---

## Step 6: Configure the Jenkinsfile

The file `Jenkinsfile.remote_registry` is already created in the project root.

Update these values:

```groovy
DOCKER_REGISTRY = 'your-dockerhub-username'   // Your Docker Hub username
REMOTE_HOST     = 'YOUR_REMOTE_SERVER_IP'     // Remote server IP
REMOTE_USER     = 'root'                       // SSH user on remote server
```

---

## Step 7: Configure Jenkins Job

1. Go to **Jenkins Dashboard > New Item**
2. Name: `Smart-Distribution-ERP-Registry`
3. Type: **Pipeline** → Click **OK**
4. Configure:
   - **Build Triggers:** Poll SCM → `*/2 * * * *`
   - **Pipeline Definition:** Pipeline script from SCM
   - **Repository URL:** `https://github.com/Unisoftltd/usl_smart_distribution_erp.git`
   - **Credentials:** `github-creds`
   - **Branch:** `*/jihad_dev`
   - **Script Path:** `Jenkinsfile.remote_registry`
   - **Lightweight checkout:** Yes
5. Click **Save**

---

## All Three Deployment Methods

| File | Method | When to use |
|------|--------|------------|
| `Jenkinsfile` | Same server (local) | Jenkins and Odoo on same machine |
| `Jenkinsfile.remote` | SCP transfer (no registry) | Remote server, no Docker Hub account |
| `Jenkinsfile.remote_registry` | Docker Hub registry | Remote server, faster on slow networks |

Just change the **Script Path** in your Jenkins job config to switch between them.

---

## Troubleshooting

### Docker Hub push fails
```bash
# Test login manually
docker login -u YOUR_USERNAME
# Use Access Token, not password
```

### Remote server can't pull image
```bash
# Login on remote server
docker login

# Make sure the repository is accessible
docker pull your-username/usl-smart-distribution-erp:latest
```

### Image too large for Docker Hub free plan
- Docker Hub free: unlimited public repos, 1 private repo
- If you need multiple private repos, use the SCP method instead (`Jenkinsfile.remote`)
