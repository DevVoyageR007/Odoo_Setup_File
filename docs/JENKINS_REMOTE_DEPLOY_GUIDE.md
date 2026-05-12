# Jenkins CI/CD — Remote Server Deployment Guide
## Deploy Odoo to a Different Server (No Docker Hub Required)

This guide covers deploying your Docker image to a **remote server** without using Docker Hub or any registry. The image is transferred directly via SCP.

---

## Architecture

```
┌─────────────────────┐                ┌─────────────────────────┐
│   Jenkins Server     │                │   Deployment Server      │
│   (182.160.110.105)  │                │   (your remote server)   │
│                      │                │                          │
│  ┌────────────────┐  │   SCP (tar)    │  ┌────────────────────┐  │
│  │  Jenkins       │──┼───────────────▶│  │  Docker load       │  │
│  │  Container     │  │                │  │  (from tar file)   │  │
│  │                │  │                │  └────────┬───────────┘  │
│  │  1. Pull code  │  │                │           │              │
│  │  2. Build image│  │                │  ┌────────▼───────────┐  │
│  │  3. docker save│  │                │  │  Run container     │  │
│  │  4. scp image  │──┼──SSH──────────▶│  │  Update modules    │  │
│  └────────────────┘  │                │  └────────────────────┘  │
│                      │                │                          │
│                      │                │  ┌────────────────────┐  │
│                      │                │  │  PostgreSQL         │  │
│                      │                │  │  localhost:5432     │  │
│                      │                │  └────────────────────┘  │
└─────────────────────┘                └─────────────────────────┘
```

**No Docker Hub, no registry, no external service.** Just SSH + SCP.

---

## Step 1: Set Up SSH Access from Jenkins to Remote Server

Jenkins needs SSH access to transfer the image and run commands on the remote server.

### 1a. Generate SSH key inside Jenkins container:

```bash
# Run a shell inside Jenkins container
docker exec -it -u root jenkins-blueocean bash

# Generate SSH key (no passphrase)
ssh-keygen -t rsa -b 4096 -f /var/jenkins_home/.ssh/id_rsa -N ""

# Display the public key
cat /var/jenkins_home/.ssh/id_rsa.pub

# Copy the output, then exit
exit
```

### 1b. Add the public key to the remote server:

```bash
# On the REMOTE deployment server:
# Paste the Jenkins public key into authorized_keys
echo "PASTE_THE_PUBLIC_KEY_HERE" >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
```

### 1c. Test the SSH connection:

```bash
# From Jenkins container
docker exec -it jenkins-blueocean ssh REMOTE_USER@REMOTE_SERVER_IP

# If it asks "Are you sure you want to continue connecting?", type yes
# If you get a shell on the remote server, it works. Type exit.
```

### 1d. Test SCP file transfer:

```bash
# Create a test file and transfer it
docker exec jenkins-blueocean bash -c "echo test > /tmp/test.txt"
docker exec jenkins-blueocean scp /tmp/test.txt REMOTE_USER@REMOTE_SERVER_IP:/tmp/test.txt

# Verify on the remote server
ssh REMOTE_USER@REMOTE_SERVER_IP "cat /tmp/test.txt"
# Should print: test
```

---

## Step 2: Prepare the Remote Server

### 2a. Install Docker on the remote server:

```bash
# If Docker is not installed
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER
```

### 2b. Create the odoo.conf on the remote server:

```bash
sudo mkdir -p /opt/jenkins
sudo nano /opt/jenkins/odoo.conf
```

Paste the production config (adjust DB credentials and port):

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

### 2c. Create the Docker volume for filestore:

```bash
docker volume create odoo-filestore
```

### 2d. Install PostgreSQL on the remote server:

```bash
sudo apt install postgresql postgresql-contrib
sudo -u postgres createuser -s distribution19
sudo -u postgres psql -c "ALTER USER distribution19 WITH PASSWORD 'distribution19';"
sudo -u postgres createdb -O distribution19 Jenkin_TEST
```

---

## Step 3: Configure the Jenkinsfile

The file `Jenkinsfile.remote` is already created in the project root.

Update these values in the file:

```groovy
REMOTE_HOST      = 'YOUR_REMOTE_SERVER_IP'   // Your remote server IP
REMOTE_USER      = 'root'                     // SSH user on remote server
```

### How the image transfer works:

```
Jenkins server                     Remote server
─────────────                      ─────────────
docker build → image
docker save → .tar file
scp .tar ─────────────────────────▶ /tmp/.tar
                                   docker load ← .tar
                                   docker run ← image
```

No registry needed. The image tar file is transferred directly via SCP.

---

## Step 4: Configure Jenkins Job for Remote Deploy

You can have **two separate Jenkins jobs** — one for local, one for remote:

### Create a new pipeline job:
1. Go to **Jenkins Dashboard > New Item**
2. Name: `Smart-Distribution-ERP-Remote`
3. Type: **Pipeline** → Click **OK**

### Configure:
- **Build Triggers:** Poll SCM → `*/2 * * * *`
- **Pipeline Definition:** Pipeline script from SCM
- **Repository URL:** `https://github.com/Unisoftltd/usl_smart_distribution_erp.git`
- **Credentials:** `github-creds`
- **Branch:** `*/jihad_dev`
- **Script Path:** `Jenkinsfile.remote`  ← **This is the key difference**
- **Lightweight checkout:** Yes

Click **Save**.

---

## Step 5: Test the Remote Pipeline

1. Click **Build Now** on the remote job
2. Watch the console output — it should:
   - Build the image on the Jenkins server
   - Save image as tar and SCP to remote server
   - SSH into the remote server
   - Load the image and run the container
   - Update modules

---

## Pipeline Stages

```
┌──────────────────────────────────────────────────────────────┐
│                    REMOTE DEPLOY FLOW                         │
│                                                              │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐ │
│  │  1. Jenkins  │────▶│  2. Build    │────▶│  3. Save &   │ │
│  │  pulls code  │     │  Docker image│     │  SCP to      │ │
│  └──────────────┘     └──────────────┘     │  remote      │ │
│                                            └──────┬───────┘ │
│  ┌──────────────┐     ┌──────────────┐           │         │
│  │  6. Verify   │◀───│  5. Health   │◀──────────┘         │
│  │  deployment  │     │  check       │                     │
│  └──────────────┘     └──────────────┘                     │
│                           ▲                                  │
│  ┌──────────────┐     ┌──┴───────────┐                     │
│  │  8. Cleanup  │◀───│  7. Update   │                     │
│  │  old images  │     │  modules     │                     │
│  └──────────────┘     └──────────────┘                     │
└──────────────────────────────────────────────────────────────┘
```

| Stage | Where it runs | What it does |
|-------|--------------|-------------|
| Checkout | Jenkins server | Pulls code from Git |
| Detect Changes | Jenkins server | Finds changed custom_addons |
| Build Image | Jenkins server | Builds Docker image |
| Transfer Image | Jenkins → Remote | `docker save` → SCP → `docker load` |
| Deploy Remote | Remote server (via SSH) | Runs container |
| Health Check | Jenkins → Remote | Checks `/web/health` on remote |
| Update Modules | Remote server (via SSH) | Runs `-u` on changed modules |
| Verify | Jenkins → Remote | Final health check |
| Cleanup | Both servers | Removes old images and tar files |

---

## Switching Between Local and Remote

| File | Use for | Script Path in Jenkins |
|------|---------|----------------------|
| `Jenkinsfile` | Deploy on same server as Jenkins | `Jenkinsfile` |
| `Jenkinsfile.remote` | Deploy on a different server via SCP | `Jenkinsfile.remote` |

Just change the **Script Path** in your Jenkins job config to switch.

---

## Important Notes

- **Image size** — Your Odoo image is ~1.5GB+ as a tar file. SCP transfer time depends on your network speed between the two servers.
- **Disk space** — Both servers need enough space for the tar file during transfer. It gets cleaned up automatically.
- **SSH key** — The private key lives only inside the Jenkins container. Never share it.
- **No external services** — Everything stays between your two servers. No Docker Hub, no registry.

---

## Troubleshooting

### SSH connection refused
```bash
# Check SSH is running on remote server
sudo systemctl status sshd

# Check firewall allows SSH
sudo ufw allow 22
```

### SCP transfer too slow
```bash
# Check network speed between servers
iperf3 -c REMOTE_SERVER_IP

# The tar file is large (~1.5GB+). Expect:
# - Same datacenter: 10-30 seconds
# - Different locations: 2-10 minutes
```

### Not enough disk space on remote
```bash
# Check disk space
df -h

# The tar file needs space in /tmp during transfer
# Clean up if needed:
docker system prune -a
```

### Container starts but health check fails
```bash
# Check Odoo logs on remote
ssh REMOTE_USER@REMOTE_SERVER_IP 'docker logs sd_erp --tail 100'

# Check if port is open from Jenkins server
curl -f http://REMOTE_IP:8819/web/health
```

### docker load fails on remote
```bash
# Check if the tar file arrived
ssh REMOTE_USER@REMOTE_SERVER_IP 'ls -lh /tmp/odoo-image-*.tar'

# Manually load and check
ssh REMOTE_USER@REMOTE_SERVER_IP 'docker load -i /tmp/odoo-image-1.tar'
```
