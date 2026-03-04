# Disaster Recovery Plan
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-012-DRP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Operations Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Confidential - Internal Use Only |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Ops Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Ops Lead | Complete DRP | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [DR Strategy Overview](#2-dr-strategy-overview)
3. [Risk Assessment](#3-risk-assessment)
4. [DR Architecture](#4-dr-architecture)
5. [Activation Procedures](#5-activation-procedures)
6. [Recovery Procedures](#6-recovery-procedures)
7. [Communication Plan](#7-communication-plan)
8. [Testing and Maintenance](#8-testing-and-maintenance)
9. [Appendices](#9-appendices)

---

## 1. Introduction

### 1.1 Purpose

This Disaster Recovery Plan (DRP) defines the procedures for recovering the Smart Distribution E-Commerce Platform in the event of a catastrophic failure or disaster.

### 1.2 DR Objectives

| Metric | Target | Definition |
|--------|--------|------------|
| Recovery Time Objective (RTO) | 4 hours | Maximum acceptable downtime |
| Recovery Point Objective (RPO) | 1 hour | Maximum acceptable data loss |
| Recovery Level Objective | Full | Level of service recovery |

### 1.3 Scope

This plan covers recovery of:
- E-Commerce website and applications
- Database systems
- Infrastructure and networking
- Third-party integrations
- Customer data and transactions

---

## 2. DR Strategy Overview

### 2.1 DR Strategies by Component

| Component | Strategy | RTO | RPO | Notes |
|-----------|----------|-----|-----|-------|
| Database | Hot Standby + PITR | 1 hour | 15 min | Async replication |
| Application | Multi-AZ deployment | 30 min | 0 | Auto-failover |
| Files/Assets | S3 Cross-Region | 2 hours | 1 hour | S3 replication |
| Configuration | Git + S3 | 1 hour | 24 hours | Version controlled |

### 2.2 DR Site Specifications

| Attribute | Production | DR Site |
|-----------|------------|---------|
| Region | ap-southeast-1 (Singapore) | ap-south-1 (Mumbai) |
| Environment | Active | Warm Standby |
| Database | Primary | Hot Standby |
| Compute | Full capacity | 50% capacity |
| Storage | 2 TB | 2 TB (replicated) |
| Network | Multi-AZ | Single AZ |

---

## 3. Risk Assessment

### 3.1 Identified Risks

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| Data Center Failure | Low | Critical | Multi-AZ + DR site |
| Database Corruption | Low | Critical | Backups + PITR |
| Cyber Attack | Medium | High | Security controls + backups |
| Natural Disaster | Low | Critical | Geographic separation |
| Human Error | Medium | Medium | Change management |
| Third-party Outage | Medium | Medium | Alternative providers |

### 3.2 Disaster Scenarios

#### Scenario 1: Primary Database Failure

**Trigger:** Database server crash or corruption
**Impact:** Cannot process orders, login, or access data
**Response:** Activate standby database

#### Scenario 2: Complete Data Center Failure

**Trigger:** Region-wide outage
**Impact:** All services unavailable
**Response:** Activate DR site

#### Scenario 3: Ransomware Attack

**Trigger:** Malware encryption of data
**Impact:** Data encrypted, systems compromised
**Response:** Isolate, restore from clean backups

---

## 4. DR Architecture

### 4.1 High-Level Architecture

```
PRODUCTION (Singapore)                    DR (Mumbai)
┌─────────────────────┐                  ┌─────────────────────┐
│  Load Balancer      │                  │  Load Balancer      │
│  (Active)           │                  │  (Standby)          │
└──────────┬──────────┘                  └──────────┬──────────┘
           │                                        │
    ┌──────┴──────┐                          ┌──────┴──────┐
    │             │                          │             │
┌───▼───┐   ┌────▼────┐                 ┌───▼───┐   ┌────▼────┐
│ Web   │   │  Web    │                 │ Web   │   │  Web    │
│ -01   │   │  -02    │                 │ -DR   │   │  (spare)│
└───┬───┘   └────┬────┘                 └───┬───┘   └────┬────┘
    │            │                          │            │
    └──────┬─────┘                          └──────┬─────┘
           │                                        │
┌──────────▼──────────┐                  ┌──────────▼──────────┐
│  Database Primary   │◀────Streaming───▶│  Database Standby   │
│  (Read/Write)       │    Replication   │  (Read/Standby)     │
└─────────────────────┘                  └─────────────────────┘
           │                                        │
           │         S3 Cross-Region Replication    │
           └──────────────────┬─────────────────────┘
                              │
                    ┌─────────▼─────────┐
                    │   S3 Buckets      │
                    │  (Backups/WAL)    │
                    └───────────────────┘
```

### 4.2 Replication Setup

#### Database Replication

```bash
# Primary server configuration
# postgresql.conf
wal_level = replica
max_wal_senders = 3
wal_keep_size = 1GB
archive_mode = on
archive_command = 'aws s3 cp %p s3://sd-backups/wal/%f'

# pg_hba.conf
host replication replicator 10.0.2.11/32 scram-sha-256

# Standby server configuration
# postgresql.auto.conf
primary_conninfo = 'host=10.0.2.10 port=5432 user=replicator'
restore_command = 'aws s3 cp s3://sd-backups/wal/%f %p'
standby_mode = on
```

#### S3 Cross-Region Replication

```bash
# Enable CRR for backup buckets
aws s3api put-bucket-replication \
    --bucket sd-backups-singapore \
    --replication-configuration '{
        "Rules": [{
            "ID": "DRReplication",
            "Status": "Enabled",
            "Priority": 1,
            "DeleteMarkerReplication": { "Status": "Disabled" },
            "Destination": {
                "Bucket": "arn:aws:s3:::sd-backups-mumbai"
            }
        }]
    }'
```

---

## 5. Activation Procedures

### 5.1 DR Activation Levels

| Level | Condition | Action | Authority |
|-------|-----------|--------|-----------|
| Level 1 | Minor incident | Monitor, prepare | Operations |
| Level 2 | Major incident | Standby ready | Operations Manager |
| Level 3 | Critical incident | Activate DR | CTO |
| Level 4 | Catastrophic | Full DR mode | Executive |

### 5.2 Activation Decision Tree

```
                    Incident Detected
                           │
                           ▼
              ┌────────────────────────┐
              │  Can be resolved       │
              │  within RTO (4 hours)? │
              └───────────┬────────────┘
                          │
              ┌───────────┴───────────┐
              │                       │
             YES                     NO
              │                       │
              ▼                       ▼
    Normal Recovery         ┌──────────────────┐
    Procedures              │  ACTIVATE DR     │
                            └──────────────────┘
```

### 5.3 Activation Checklist

| # | Task | Responsible | Status |
|---|------|-------------|--------|
| 1 | Declare disaster | Operations Manager | ☐ |
| 2 | Notify DR team | Operations Manager | ☐ |
| 3 | Assess scope | Technical Lead | ☐ |
| 4 | Decision to activate | CTO | ☐ |
| 5 | Notify stakeholders | Communications | ☐ |
| 6 | Begin recovery procedures | DR Team | ☐ |

---

## 6. Recovery Procedures

### 6.1 Database Failover

```bash
#!/bin/bash
# database_failover.sh

echo "=== DATABASE FAILOVER PROCEDURE ==="
echo "Time: $(date)"

# Step 1: Verify primary is down
echo "Step 1: Checking primary database status..."
if pg_isready -h 10.0.2.10 -p 5432; then
    echo "WARNING: Primary is still accessible. Aborting failover."
    exit 1
fi

# Step 2: Promote standby
echo "Step 2: Promoting standby to primary..."
ssh postgres@10.0.2.11 "
    /usr/lib/postgresql/15/bin/pg_ctl promote -D /var/lib/postgresql/15/main
"

# Step 3: Verify promotion
echo "Step 3: Verifying promotion..."
sleep 5
if ssh postgres@10.0.2.11 "psql -c 'SELECT pg_is_in_recovery();'" | grep -q "f"; then
    echo "Standby successfully promoted to primary"
else
    echo "ERROR: Promotion failed"
    exit 1
fi

# Step 4: Update connection strings
echo "Step 4: Updating application connections..."
# Update PgBouncer, application configs

# Step 5: Restart applications
echo "Step 5: Restarting applications..."
sudo systemctl restart odoo

echo "=== FAILOVER COMPLETE ==="
```

### 6.2 Full Site Recovery

```bash
#!/bin/bash
# full_site_recovery.sh

echo "=== FULL SITE RECOVERY PROCEDURE ==="

# Phase 1: Infrastructure
phase1() {
    echo "Phase 1: Infrastructure Setup"
    
    # Start DR VPC and networking
    aws ec2 start-instances --instance-ids i-dr-web01 i-dr-web02 i-dr-db01
    
    # Wait for instances
    aws ec2 wait instance-running --instance-ids i-dr-web01 i-dr-web02 i-dr-db01
    
    # Update load balancer targets
    aws elbv2 register-targets \
        --target-group-arn arn:aws:elasticloadbalancing:ap-south-1:xxx \
        --targets Id=i-dr-web01 Id=i-dr-web02
}

# Phase 2: Database Recovery
phase2() {
    echo "Phase 2: Database Recovery"
    
    # Download latest backup from S3
    LATEST_BACKUP=$(aws s3 ls s3://sd-backups-mumbai/database/ | sort | tail -1 | awk '{print $4}')
    aws s3 cp s3://sd-backups-mumbai/database/$LATEST_BACKUP /tmp/
    
    # Restore database
    sudo -u postgres dropdb --if-exists smart_dist
    sudo -u postgres createdb -O odoo smart_dist
    pg_restore -d smart_dist /tmp/$LATEST_BACKUP
    
    # Apply WAL archives for PITR (if needed)
    # ...
}

# Phase 3: Application Recovery
phase3() {
    echo "Phase 3: Application Recovery"
    
    # Download filestore from S3
    aws s3 sync s3://sd-backups-mumbai/filestore/latest/ /opt/odoo/filestore/
    
    # Restore configurations
    aws s3 cp s3://sd-backups-mumbai/config/ /etc/odoo/ --recursive
    
    # Fix permissions
    chown -R odoo:odoo /opt/odoo/
    
    # Start services
    sudo systemctl start odoo
    sudo systemctl start nginx
}

# Phase 4: Verification
phase4() {
    echo "Phase 4: Verification"
    
    # Health checks
    curl -f http://localhost:8069/web/health
    
    # Database connectivity
    psql -h localhost -U odoo -d smart_dist -c "SELECT count(*) FROM res_users;"
    
    # Update DNS
    # Route53 failover routing
}

# Execute phases
phase1
phase2
phase3
phase4

echo "=== RECOVERY COMPLETE ==="
```

### 6.3 Recovery Time Estimates

| Component | Estimated Recovery Time | Priority |
|-----------|------------------------|----------|
| Database | 1 hour | 1 (Critical) |
| Core Application | 30 minutes | 1 (Critical) |
| Web Servers | 30 minutes | 1 (Critical) |
| Filestore | 2 hours | 2 (High) |
| Integrations | 2 hours | 2 (High) |
| Monitoring | 1 hour | 3 (Medium) |
| Analytics | 4 hours | 4 (Low) |

---

## 7. Communication Plan

### 7.1 Notification Matrix

| Stakeholder | Level 1 | Level 2 | Level 3 | Level 4 |
|-------------|---------|---------|---------|---------|
| Operations Team | Immediate | Immediate | Immediate | Immediate |
| Management | 30 min | Immediate | Immediate | Immediate |
| Customers | N/A | 1 hour | Immediate | Immediate |
| Vendors | 2 hours | 1 hour | Immediate | Immediate |
| Media | N/A | N/A | 4 hours | Immediate |

### 7.2 Communication Templates

#### Internal Notification

```
SUBJECT: [DISASTER RECOVERY ACTIVATED] Smart Distribution E-Commerce

Disaster Recovery has been activated at [TIME] due to [REASON].

Current Status:
- Impact: [DESCRIPTION]
- Estimated Recovery: [TIME]
- DR Site: [STATUS]

Next Update: [TIME]

DR Team Lead: [NAME]
Emergency Hotline: [NUMBER]
```

#### Customer Notification

```
SUBJECT: Service Interruption - Smart Distribution

Dear Customer,

We are currently experiencing technical difficulties with our 
e-commerce platform. Our team is working to restore services.

Expected Resolution: [TIME]
Alternative Ordering: Please call [PHONE] or email [EMAIL]

We apologize for the inconvenience.

Smart Distribution Team
```

---

## 8. Testing and Maintenance

### 8.1 DR Test Schedule

| Test Type | Frequency | Duration | Scope |
|-----------|-----------|----------|-------|
| Tabletop Exercise | Quarterly | 2 hours | Paper walkthrough |
| Component Test | Monthly | 4 hours | Single component |
| Partial Failover | Quarterly | 1 day | Database + App |
| Full DR Drill | Annually | 2 days | Complete failover |

### 8.2 DR Test Checklist

| # | Test Item | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Backup restoration | Successful restore | |
| 2 | Database failover | < 1 hour | |
| 3 | Application startup | All services up | |
| 4 | Data integrity | No corruption | |
| 5 | User access | Can login | |
| 6 | Order processing | Functional | |
| 7 | Payment processing | Functional | |
| 8 | Failback procedure | Successful | |

### 8.3 Plan Maintenance

| Activity | Frequency | Responsible |
|----------|-----------|-------------|
| Review and update | Quarterly | DR Team |
| Contact list update | Monthly | Operations |
| Backup verification | Monthly | DBA |
| Architecture review | Annually | Architects |
| Full test execution | Annually | DR Team |

---

## 9. Appendices

### Appendix A: Emergency Contacts

| Role | Name | Phone | Email |
|------|------|-------|-------|
| DR Team Lead | [Name] | +880-XXXX | dr@smartdistributionbd.com |
| Operations Manager | [Name] | +880-XXXX | ops@smartdistributionbd.com |
| CTO | [Name] | +880-XXXX | cto@smartdistributionbd.com |
| AWS Support | - | - | Support Console |

### Appendix B: System Credentials Location

| System | Location | Access Method |
|--------|----------|---------------|
| AWS | AWS Secrets Manager | IAM Role |
| Database | HashiCorp Vault | Token |
| Applications | Kubernetes Secrets | kubectl |

### Appendix C: Runbook Index

| Runbook ID | Title | Purpose |
|------------|-------|---------|
| RB-001 | Database Failover | Promote standby to primary |
| RB-002 | Site Recovery | Full DR site activation |
| RB-003 | Data Corruption | Restore from clean backup |
| RB-004 | Failback | Return to primary site |

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026  
**Distribution:** Operations, Management, DR Team

---
*End of Disaster Recovery Plan*
