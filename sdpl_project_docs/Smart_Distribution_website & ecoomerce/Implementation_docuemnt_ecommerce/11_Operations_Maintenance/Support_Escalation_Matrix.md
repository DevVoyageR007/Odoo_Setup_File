# Support Escalation Matrix
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-017-SEM |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Support Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Support Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Support Lead | Complete matrix | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Support Tiers](#2-support-tiers)
3. [Escalation Matrix](#3-escalation-matrix)
4. [Incident Severity](#4-incident-severity)
5. [Escalation Procedures](#5-escalation-procedures)
6. [Communication Protocols](#6-communication-protocols)
7. [Escalation Contacts](#7-escalation-contacts)

---

## 1. Introduction

### 1.1 Purpose

This document defines the support escalation matrix for the Smart Distribution E-Commerce Platform, ensuring timely and effective resolution of issues through proper escalation channels.

### 1.2 Scope

Covers escalation paths for:
- Technical issues
- Business-critical problems
- Security incidents
- Vendor-related issues

---

## 2. Support Tiers

### 2.1 Tier Structure

```
┌─────────────────────────────────────────────────────────────┐
│                    TIER 0 - Self-Service                     │
│           (Knowledge Base, FAQs, Automated Tools)           │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                    TIER 1 - Help Desk                        │
│         (Initial Triage, Basic Troubleshooting, FAQ)        │
│                Response Time: 15 minutes                     │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                    TIER 2 - Technical Support                │
│      (Advanced Troubleshooting, System Administration)      │
│                Response Time: 30 minutes                     │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                    TIER 3 - Engineering                      │
│       (Code Issues, Architecture, Complex Integrations)     │
│                Response Time: 1 hour                         │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                    TIER 4 - Management/External              │
│    (Vendor Escalation, Executive Decisions, Major Issues)   │
│                Response Time: 2 hours                        │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Tier Responsibilities

| Tier | Role | Responsibilities |
|------|------|------------------|
| **Tier 0** | Self-Service | Knowledge base, automated diagnostics, status pages |
| **Tier 1** | L1 Support | Ticket triage, basic troubleshooting, user guidance |
| **Tier 2** | L2 Support | System admin, database queries, configuration issues |
| **Tier 3** | Engineering | Bug fixes, code debugging, architecture issues |
| **Tier 4** | Management | Vendor management, executive decisions, major incidents |

---

## 3. Escalation Matrix

### 3.1 Technical Escalation Matrix

| Issue Category | Tier 1 | Tier 2 | Tier 3 | Tier 4 |
|----------------|--------|--------|--------|--------|
| **Login Issues** | Password reset, unlock | Account corruption, 2FA issues | Authentication system bug | Identity provider failure |
| **Order Issues** | Status check, basic queries | Database issues, stuck orders | Order processing bug | System-wide order failure |
| **Payment Issues** | Gateway status check | Transaction lookup, refunds | Payment integration bug | Gateway outage |
| **Website Issues** | Clear cache, basic checks | Server restart, config issues | Application bug | Infrastructure failure |
| **Performance** | User guidance | Resource monitoring, scaling | Performance optimization | Architecture review |
| **Integrations** | Status page check | API troubleshooting | Integration bug | Vendor escalation |
| **Data Issues** | Basic queries | Database queries, exports | Data corruption | Disaster recovery |

### 3.2 Escalation Triggers

| From Tier | Trigger | To Tier | Timeline |
|-----------|---------|---------|----------|
| Tier 0 | Self-service exhausted | Tier 1 | Immediate |
| Tier 1 | Technical knowledge required | Tier 2 | 15 minutes |
| Tier 1 | Known bug or workaround needed | Tier 2 | 15 minutes |
| Tier 1 | Customer escalation request | Tier 2 | 15 minutes |
| Tier 2 | Code-level investigation needed | Tier 3 | 30 minutes |
| Tier 2 | Infrastructure changes needed | Tier 3 | 30 minutes |
| Tier 2 | Vendor support needed | Tier 4 | 1 hour |
| Tier 3 | Executive decision required | Tier 4 | 1 hour |
| Tier 3 | Major architectural changes | Tier 4 | 2 hours |

---

## 4. Incident Severity

### 4.1 Severity Definitions

| Severity | Definition | Examples | Response Time |
|----------|------------|----------|---------------|
| **P1 - Critical** | Complete service outage, no workaround | Site down, payment system down, data loss | 15 minutes |
| **P2 - High** | Major feature impaired, partial workaround | Checkout broken, slow performance, sync failures | 30 minutes |
| **P3 - Medium** | Minor feature affected, workaround exists | Report generation slow, minor UI issues | 2 hours |
| **P4 - Low** | Cosmetic issues, no business impact | Typos, layout issues, enhancement requests | 24 hours |

### 4.2 Severity Assignment Matrix

| Impact | Urgent | High | Normal | Low |
|--------|--------|------|--------|-----|
| **Extensive** | P1 | P1 | P2 | P3 |
| **Significant** | P1 | P2 | P2 | P3 |
| **Moderate** | P2 | P2 | P3 | P4 |
| **Minor** | P2 | P3 | P4 | P4 |

---

## 5. Escalation Procedures

### 5.1 Escalation Process

```
┌─────────────────┐
│ Issue Detected  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐     ┌─────────────────┐
│ Assess Severity │────▶│ Assign Priority │
└────────┬────────┘     └────────┬────────┘
         │                       │
         └───────────┬───────────┘
                     │
                     ▼
┌─────────────────────────────────────────┐
│ Can Tier X resolve within SLA?          │
└──────────────────┬──────────────────────┘
                   │
       ┌───────────┴───────────┐
       │                       │
      YES                     NO
       │                       │
       ▼                       ▼
┌──────────────┐      ┌──────────────────┐
│ Resolve      │      │ Escalate to      │
│ Document     │      │ Tier X+1         │
└──────────────┘      │ Provide context  │
                      └──────────────────┘
```

### 5.2 Escalation Checklist

Before escalating:
- [ ] Document all troubleshooting steps taken
- [ ] Gather relevant logs and error messages
- [ ] Identify business impact
- [ ] Attempted all known workarounds
- [ ] Customer notified of escalation
- [ ] Ticket updated with escalation reason

### 5.3 Escalation Ticket Template

```
ESCALATION NOTIFICATION
=======================

Ticket ID: [TICKET_NUMBER]
Escalation From: [CURRENT_TIER]
Escalation To: [NEXT_TIER]
Date/Time: [TIMESTAMP]
Severity: [P1/P2/P3/P4]

ISSUE SUMMARY:
[Brief description of the issue]

BUSINESS IMPACT:
- Affected Users: [Number/Departments]
- Revenue Impact: [If applicable]
- Workaround Available: [Yes/No - describe]

TROUBLESHOOTING PERFORMED:
1. [Step taken and result]
2. [Step taken and result]
3. [Step taken and result]

ESCALATION REASON:
[Why this needs to be escalated]

ATTACHMENTS:
- [Log files]
- [Screenshots]
- [Error messages]

NEXT STEPS:
[Recommended actions for next tier]

Escalated By: [Name]
Contact: [Phone/Email]
```

---

## 6. Communication Protocols

### 6.1 Internal Communication

| Severity | Channel | Frequency | Audience |
|----------|---------|-----------|----------|
| P1 | Phone + Slack #incidents-crit | Every 30 min | All tiers + Management |
| P2 | Slack #incidents-high | Every 1 hour | Tier 2+3 + Manager |
| P3 | Slack #incidents-med | Every 4 hours | Tier 2 + Manager |
| P4 | Ticket comments | Daily | Assigned tier |

### 6.2 Customer Communication

| Severity | Initial Contact | Updates | Resolution |
|----------|-----------------|---------|------------|
| P1 | Immediate call | Every 30 min | Immediate call |
| P2 | 30 min email/call | Every 2 hours | Email |
| P3 | 2 hour email | Daily | Email |
| P4 | Next business day | As resolved | Email |

### 6.3 Status Update Template

```
STATUS UPDATE
=============

Ticket: [NUMBER]
Time: [TIMESTAMP]
Status: [IN PROGRESS/ESCALATED/RESOLVED]

CURRENT STATUS:
[Current state of the issue]

ACTIONS TAKEN:
[What has been done since last update]

NEXT ACTIONS:
[What will be done next]

ETA: [Estimated time to resolution]

Contact: [Support contact information]
```

---

## 7. Escalation Contacts

### 7.1 Internal Escalation Contacts

| Tier | Role | Name | Phone | Email | Hours |
|------|------|------|-------|-------|-------|
| **Tier 1** | L1 Support Lead | [Name] | +880-XXXX | l1-lead@smartdistributionbd.com | 08:00-22:00 |
| **Tier 2** | L2 Support Lead | [Name] | +880-XXXX | l2-lead@smartdistributionbd.com | 08:00-22:00 |
| **Tier 3** | Engineering Lead | [Name] | +880-XXXX | eng-lead@smartdistributionbd.com | 09:00-18:00 |
| **Tier 3** | DBA | [Name] | +880-XXXX | dba@smartdistributionbd.com | On-call |
| **Tier 3** | Infrastructure Lead | [Name] | +880-XXXX | infra@smartdistributionbd.com | On-call |
| **Tier 4** | Operations Manager | [Name] | +880-XXXX | ops.manager@smartdistributionbd.com | 24/7 |
| **Tier 4** | CTO | [Name] | +880-XXXX | cto@smartdistributionbd.com | 24/7 |

### 7.2 Vendor Escalation Contacts

| Vendor | Support Channel | Escalation Path | Emergency Contact |
|--------|----------------|-----------------|-------------------|
| **AWS** | Support Console | TAM -> Account Team | Enterprise Support |
| **CloudFlare** | Dashboard | Support Ticket -> TAM | Business Support |
| **SSLCommerz** | merchant@sslcommerz.com | Account Manager | +880-XXXX |
| **bKash** | support@bKash.com | Partner Support | +880-XXXX |
| **Pathao** | merchant@pathao.com | Partner Support | +880-XXXX |
| **Redx** | support@redx.com.bd | Account Manager | +880-XXXX |

### 7.3 Emergency Contact Tree

```
                    Emergency Declared
                           │
                           ▼
              ┌────────────────────────┐
              │   Operations Manager   │
              │   +880-XXXX-XXXXXX     │
              └───────────┬────────────┘
                          │
            ┌─────────────┼─────────────┐
            │             │             │
            ▼             ▼             ▼
    ┌───────────┐ ┌───────────┐ ┌───────────┐
    │   L2      │ │   Infra   │ │   Dev     │
    │  Support  │ │   Lead    │ │   Lead    │
    └───────────┘ └───────────┘ └───────────┘
                          │
                          ▼
                 ┌────────────────┐
                 │      CTO       │
                 │  If unresolved │
                 │   after 2 hrs  │
                 └────────────────┘
```

---

## 8. Escalation Metrics

### 8.1 Key Performance Indicators

| Metric | Target | Measurement |
|--------|--------|-------------|
| Escalation Rate | < 20% | Escalated tickets / Total tickets |
| First Contact Resolution | > 70% | Resolved at Tier 1 |
| Escalation Time | < 15 min | Time to escalate when needed |
| Resolution Time by Tier | Per SLA | Time to resolve at each tier |
| Customer Satisfaction | > 4.0/5 | Post-resolution survey |

### 8.2 Escalation Review

| Review Type | Frequency | Participants |
|-------------|-----------|--------------|
| Escalation Analysis | Weekly | Support Team |
| Process Review | Monthly | All Tiers |
| Vendor Review | Quarterly | Management |
| Training Needs | Monthly | HR + Support |

---

**Document Owner:** Support Team  
**Next Review Date:** May 8, 2026

---
*End of Support Escalation Matrix*
