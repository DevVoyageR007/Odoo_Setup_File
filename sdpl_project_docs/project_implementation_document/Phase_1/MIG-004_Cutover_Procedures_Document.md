# CUTOVER PROCEDURES DOCUMENT
## Smart Distribution ERP Implementation
### MIG-004 | Phase 1: Pre-UAT Requirements

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MIG-004 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Data Migration Specialist |
| Date | February 04, 2026 |
| Priority | High |
| Related Documents | MIG-001, MIG-002, MIG-003, FND-006 |
| Review Cycle | Pre-Go-Live Review |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Cutover Strategy](#2-cutover-strategy)
3. [Pre-Cutover Phase](#3-pre-cutover-phase)
4. [Cutover Execution Plan](#4-cutover-execution-plan)
5. [Hour-by-Hour Runbook](#5-hour-by-hour-runbook)
6. [Parallel Run Procedures](#6-parallel-run-procedures)
7. [Go/No-Go Decision Framework](#7-gono-go-decision-framework)
8. [Rollback Procedures](#8-rollback-procedures)
9. [Communication Plan](#9-communication-plan)
10. [Post-Cutover Support](#10-post-cutover-support)
11. [Checklists](#11-checklists)
12. [Risk Mitigation](#12-risk-mitigation)
13. [Sign-off Requirements](#13-sign-off-requirements)
14. [Appendices](#14-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document defines the detailed procedures for the Smart Distribution ERP cutover from legacy systems (Excel, Tally ERP 9) to Odoo 19 Community Edition. It provides a comprehensive execution plan for the 48-hour cutover window, including rollback procedures and contingency plans.

### 1.2 Cutover Objectives

| Objective | Description | Success Criteria |
|-----------|-------------|------------------|
| Zero Data Loss | All critical data migrated | 100% data integrity |
| Minimal Downtime | Business continuity | < 48-hour window |
| Smooth Transition | Users operational | Day 1 productivity |
| Risk Mitigation | Contingency plans ready | Rollback tested |

### 1.3 Key Dates

| Milestone | Date | Time | Duration |
|-----------|------|------|----------|
| Transaction Freeze | Friday, June 28, 2026 | 6:00 PM | - |
| Cutover Start | Friday, June 28, 2026 | 6:00 PM | - |
| Cutover End | Sunday, June 30, 2026 | 6:00 PM | 48 hours |
| Go-Live | Monday, July 1, 2026 | 8:00 AM | - |
| Parallel Run End | Friday, July 5, 2026 | 5:00 PM | 1 week |

---

## 2. CUTOVER STRATEGY

### 2.1 Big Bang Approach

Smart Distribution will implement a **Big Bang** cutover strategy:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    CUTOVER STRATEGY: BIG BANG                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   BEFORE CUTOVER                 CUTOVER WEEKEND             AFTER       │
│   ──────────────                 ───────────────             ─────       │
│                                                                          │
│   ┌──────────┐                  ┌────────────────┐         ┌──────────┐ │
│   │  LEGACY  │   Transaction   │   MIGRATION    │  Go-Live │   ODOO   │ │
│   │ SYSTEMS  │ →   Freeze   →  │   EXECUTION    │    →     │    19    │ │
│   │ (Active) │                 │  (48 hours)    │          │ (Active) │ │
│   └──────────┘                 └────────────────┘          └──────────┘ │
│                                                                          │
│   Week 26                      Weekend                      Week 27+     │
│   Fri 6PM                      Sat-Sun                      Mon 8AM      │
│                                                                          │
│   Key Characteristics:                                                   │
│   • All modules go live simultaneously                                   │
│   • All users switch at the same time                                   │
│   • Clean break from legacy systems                                     │
│   • 1-week parallel run for reference only                              │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Cutover Scope

| Module | Cutover Scope | Go-Live Day 1 |
|--------|---------------|---------------|
| Sales | Full functionality | New orders in Odoo |
| Purchase | Full functionality | New POs in Odoo |
| Inventory | Full functionality | All stock in Odoo |
| Accounting | Full functionality | All entries in Odoo |
| LC Management | Full functionality | Open LCs migrated |
| Manufacturing | Full functionality | Work orders in Odoo |
| HR/Payroll | Full functionality | All employees active |

### 2.3 Cutover Team Structure

```
┌─────────────────────────────────────────────────────────────────────────┐
│                       CUTOVER TEAM STRUCTURE                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                        ┌───────────────────┐                             │
│                        │   CUTOVER LEAD    │                             │
│                        │  (Project Manager)│                             │
│                        └─────────┬─────────┘                             │
│                                  │                                       │
│      ┌───────────────────────────┼───────────────────────────┐          │
│      │                           │                           │          │
│  ┌───┴───────────┐    ┌─────────┴─────────┐    ┌───────────┴───┐       │
│  │   TECHNICAL   │    │    MIGRATION      │    │   BUSINESS    │       │
│  │     LEAD      │    │      LEAD         │    │    LEAD       │       │
│  └───────┬───────┘    └────────┬──────────┘    └───────┬───────┘       │
│          │                     │                       │                │
│    ┌─────┴─────┐         ┌─────┴─────┐           ┌─────┴─────┐         │
│    │ DBA       │         │ Data Team │           │ Finance   │         │
│    │ DevOps    │         │ QA Team   │           │ Sales     │         │
│    │ Support   │         │           │           │ Operations│         │
│    └───────────┘         └───────────┘           └───────────┘         │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.4 Team Responsibilities

| Role | Responsibility | Assigned To | Contact |
|------|---------------|-------------|---------|
| Cutover Lead | Overall coordination | Project Manager | +880-XXXXXXXXX |
| Technical Lead | Infrastructure, Database | Unisoft Tech Lead | +880-XXXXXXXXX |
| Migration Lead | Data migration execution | Unisoft Data Lead | +880-XXXXXXXXX |
| Business Lead | Business validation | Finance Director | +880-XXXXXXXXX |
| DBA | Database backup/restore | Unisoft DBA | +880-XXXXXXXXX |
| QA Lead | Validation execution | Unisoft QA | +880-XXXXXXXXX |
| Finance Rep | Financial sign-off | Accounts Manager | +880-XXXXXXXXX |
| Sales Rep | Sales validation | Sales Manager | +880-XXXXXXXXX |
| Warehouse Rep | Inventory validation | Warehouse Manager | +880-XXXXXXXXX |

---

## 3. PRE-CUTOVER PHASE

### 3.1 Pre-Cutover Timeline (Weeks 20-26)

| Week | Phase | Key Activities | Owner | Deliverable |
|------|-------|----------------|-------|-------------|
| 20 | Preparation | Data quality assessment | Migration Lead | Quality report |
| 21 | Cleansing | Source data cleansing | Data Stewards | Clean data |
| 22 | Mock #1 | First mock migration | Migration Lead | Test results |
| 23 | Master Data | Master data migration | Migration Lead | Masters loaded |
| 24 | Validation | Master data validation | QA Lead | Sign-off |
| 25 | Opening | Opening balance migration | Finance Director | Balances loaded |
| 26 | Final | Final preparation, Mock #2 | Cutover Lead | Go/No-Go decision |

### 3.2 Week 26 - Final Preparation

```
WEEK 26 DETAILED SCHEDULE
=========================

Monday (June 23):
─────────────────
[ ] 09:00 - Final data cleansing review
[ ] 11:00 - Cutover team briefing
[ ] 14:00 - Infrastructure readiness check
[ ] 16:00 - Communication plan review

Tuesday (June 24):
─────────────────
[ ] 09:00 - Mock Migration #2 start
[ ] 14:00 - Mock validation
[ ] 17:00 - Mock results review

Wednesday (June 25):
───────────────────
[ ] 09:00 - Issue resolution from Mock #2
[ ] 11:00 - User training refresher
[ ] 14:00 - Support team briefing
[ ] 16:00 - Rollback procedure test

Thursday (June 26):
──────────────────
[ ] 09:00 - Final system configuration
[ ] 11:00 - Pre-cutover checklist review
[ ] 14:00 - Go/No-Go assessment meeting
[ ] 16:00 - Stakeholder communication

Friday (June 27):
────────────────
[ ] 09:00 - Day-before checklist
[ ] 11:00 - Team assignments finalized
[ ] 14:00 - Final backup of production
[ ] 16:00 - Pre-cutover meeting
[ ] 18:00 - CUTOVER BEGINS
```

### 3.3 Pre-Cutover Checklist

```
PRE-CUTOVER CHECKLIST (T-7 Days)
================================

TECHNICAL READINESS:
[ ] Production environment operational
[ ] Disaster recovery tested
[ ] Network connectivity verified
[ ] Odoo performance baseline established
[ ] Monitoring tools configured
[ ] Support portal accessible
[ ] SSL certificates valid

DATA READINESS:
[ ] Master data 100% loaded
[ ] Opening balances reconciled
[ ] Data validation passed
[ ] Reconciliation reports signed off
[ ] Source data archived

USER READINESS:
[ ] All users trained
[ ] User accounts created in Odoo
[ ] Roles and permissions assigned
[ ] Quick reference guides distributed
[ ] Help desk staffed

BUSINESS READINESS:
[ ] Business processes documented
[ ] Workarounds for cutover period defined
[ ] Customer communication sent
[ ] Vendor communication sent
[ ] Bank notifications completed

DOCUMENTATION:
[ ] Cutover runbook finalized
[ ] Rollback procedures tested
[ ] Contact list updated
[ ] Escalation matrix defined
```

### 3.4 T-72 Hours Checklist

```
T-72 HOURS CHECKLIST (Tuesday)
==============================

INFRASTRUCTURE:
[ ] Server health check completed
[ ] Database size and performance verified
[ ] Backup systems tested
[ ] Network bandwidth confirmed
[ ] Load balancers configured

DATA:
[ ] Final source data freeze reminder sent
[ ] Data extraction scripts tested
[ ] Transformation scripts verified
[ ] Loading scripts ready

TEAM:
[ ] All team members confirmed available
[ ] On-call schedules finalized
[ ] War room location confirmed
[ ] Catering arranged for weekend

COMMUNICATION:
[ ] Internal stakeholders notified
[ ] External partners notified
[ ] Go-live announcement prepared
```

---

## 4. CUTOVER EXECUTION PLAN

### 4.1 Cutover Window Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    48-HOUR CUTOVER WINDOW                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   FRIDAY 6PM                    SATURDAY                   SUNDAY        │
│   ──────────                    ────────                   ──────        │
│                                                                          │
│   ├────────┼────────┼────────┼────────┼────────┼────────┼────────┤     │
│   6PM  12AM  6AM  12PM  6PM  12AM  6AM  12PM  6PM                       │
│   │       │       │       │       │       │       │                     │
│   │ FREEZE│ EXTRACT│ LOAD  │ VALID │ RECON │ FINAL │ GO-LIVE           │
│   │       │ TRANS │       │       │       │       │                     │
│   │       │       │       │       │       │       │                     │
│   Phase 1  Phase 2  Phase 3  Phase 4  Phase 5  Phase 6                  │
│   (6 hrs)  (6 hrs)  (6 hrs)  (6 hrs)  (12 hrs) (12 hrs)                │
│                                                                          │
│   Critical Path: Freeze → Extract → Transform → Load → Validate         │
│   Point of No Return: Sunday 2:00 PM                                     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Phase Descriptions

| Phase | Duration | Start | End | Key Activities |
|-------|----------|-------|-----|----------------|
| Phase 1 | 6 hours | Fri 6PM | Sat 12AM | Freeze, Backup, Final Extract |
| Phase 2 | 6 hours | Sat 12AM | Sat 6AM | Transform, Cleanse, Validate |
| Phase 3 | 6 hours | Sat 6AM | Sat 12PM | Load to Odoo |
| Phase 4 | 6 hours | Sat 12PM | Sat 6PM | Post-Load Validation |
| Phase 5 | 12 hours | Sat 6PM | Sun 6AM | Reconciliation, Issue Resolution |
| Phase 6 | 12 hours | Sun 6AM | Sun 6PM | Final Validation, Go/No-Go |

---

## 5. HOUR-BY-HOUR RUNBOOK

### 5.1 Phase 1: Freeze & Backup (Friday 6PM - Saturday 12AM)

```
PHASE 1: FREEZE & BACKUP
========================

18:00 (6:00 PM) - CUTOVER BEGINS
────────────────────────────────
[ ] Cutover Lead: Announce cutover start
[ ] Technical Lead: Disable legacy system write access
[ ] All: Join war room / communication channel
[ ] Migration Lead: Confirm team readiness

18:30 (6:30 PM) - TRANSACTION FREEZE
────────────────────────────────────
[ ] Sales: Confirm no pending orders
[ ] Purchase: Confirm no pending POs
[ ] Finance: Confirm no pending transactions
[ ] Warehouse: Confirm no pending movements
[ ] All Users: Log out of legacy systems

19:00 (7:00 PM) - LEGACY BACKUP
───────────────────────────────
[ ] DBA: Full backup of Excel files
    Command: robocopy \\server\data D:\backup\cutover_%date% /MIR
[ ] DBA: Full backup of Tally data
    Path: C:\Tally.ERP9\Data\{company}\
[ ] DBA: Verify backup integrity
[ ] DBA: Store backup in secure location

20:00 (8:00 PM) - ODOO PRE-CUTOVER BACKUP
─────────────────────────────────────────
[ ] DBA: Full PostgreSQL backup
    Command: pg_dump -Fc smart_distribution_prod > backup_pre_cutover.dump
[ ] DBA: Verify backup file size and integrity
[ ] DBA: Copy backup to offsite storage

21:00 (9:00 PM) - FINAL DATA EXTRACTION
───────────────────────────────────────
[ ] Migration Lead: Start Excel extraction scripts
    Command: python extract_excel.py --all --output D:\migration\extracted
[ ] Migration Lead: Start Tally extraction
    Command: python extract_tally.py --all --output D:\migration\tally

22:00 (10:00 PM) - EXTRACTION VERIFICATION
──────────────────────────────────────────
[ ] QA Lead: Verify record counts
[ ] QA Lead: Compare with expected counts
[ ] Migration Lead: Generate extraction report
[ ] Cutover Lead: Review extraction status

23:00 (11:00 PM) - EXTRACTION SIGN-OFF
──────────────────────────────────────
[ ] Migration Lead: Document extraction results
[ ] Business Lead: Confirm source data complete
[ ] Cutover Lead: Approve to proceed to Phase 2

23:30 (11:30 PM) - PHASE 1 CHECKPOINT
─────────────────────────────────────
[ ] Status: PHASE 1 COMPLETE / ISSUES
[ ] Next: Proceed to Phase 2 / Address Issues
```

### 5.2 Phase 2: Transform (Saturday 12AM - 6AM)

```
PHASE 2: TRANSFORM & CLEANSE
============================

00:00 (12:00 AM) - TRANSFORMATION START
───────────────────────────────────────
[ ] Migration Lead: Start transformation pipeline
    Command: python transform_data.py --config cutover_config.yaml
[ ] QA Lead: Monitor transformation logs

01:00 (1:00 AM) - CUSTOMER DATA TRANSFORM
─────────────────────────────────────────
[ ] Verify customer count matches source
[ ] Verify all mandatory fields populated
[ ] Document any transformation issues

02:00 (2:00 AM) - VENDOR DATA TRANSFORM
───────────────────────────────────────
[ ] Verify vendor count matches source
[ ] Verify all mandatory fields populated
[ ] Document any transformation issues

03:00 (3:00 AM) - PRODUCT DATA TRANSFORM
────────────────────────────────────────
[ ] Verify product count matches source
[ ] Verify all mandatory fields populated
[ ] Document any transformation issues

04:00 (4:00 AM) - FINANCIAL DATA TRANSFORM
──────────────────────────────────────────
[ ] Verify AR records match source
[ ] Verify AP records match source
[ ] Verify opening stock matches physical count

05:00 (5:00 AM) - PRE-LOAD VALIDATION
─────────────────────────────────────
[ ] QA Lead: Run pre-load validation
    Command: python pre_load_validator.py --all
[ ] QA Lead: Review validation results
[ ] Migration Lead: Address critical errors
[ ] Cutover Lead: Approve to proceed to Phase 3

05:30 (5:30 AM) - PHASE 2 CHECKPOINT
────────────────────────────────────
[ ] Status: PHASE 2 COMPLETE / ISSUES
[ ] Transformation success rate: ____%
[ ] Critical errors: ____
[ ] Next: Proceed to Phase 3 / Address Issues
```

### 5.3 Phase 3: Load (Saturday 6AM - 12PM)

```
PHASE 3: LOAD TO ODOO
=====================

06:00 (6:00 AM) - LOADING START
───────────────────────────────
[ ] Technical Lead: Verify Odoo system ready
[ ] DBA: Disable Odoo scheduled actions
[ ] Migration Lead: Start loading pipeline
    Command: python load_odoo.py --config cutover_config.yaml

07:00 (7:00 AM) - MASTER DATA LOADING
─────────────────────────────────────
[ ] Load customers (200+ records)
    Expected time: 30 minutes
[ ] Load vendors (100+ records)
    Expected time: 20 minutes
[ ] Load products (135+ SKUs)
    Expected time: 40 minutes

08:00 (8:00 AM) - MASTER DATA VERIFICATION
──────────────────────────────────────────
[ ] QA Lead: Verify customer count
[ ] QA Lead: Verify vendor count
[ ] QA Lead: Verify product count
[ ] Document any loading issues

09:00 (9:00 AM) - OPENING BALANCE LOADING
─────────────────────────────────────────
[ ] Load GL opening balances
[ ] Load AR opening invoices
[ ] Load AP opening bills
[ ] Load bank opening balances

10:00 (10:00 AM) - INVENTORY LOADING
────────────────────────────────────
[ ] Load opening stock quantities
[ ] Create lot/batch records
[ ] Verify inventory adjustment

11:00 (11:00 AM) - POST-LOAD CHECKS
───────────────────────────────────
[ ] QA Lead: Run post-load validation
    Command: python post_load_validator.py --db smart_distribution_prod
[ ] QA Lead: Review validation results
[ ] Migration Lead: Document any issues

11:30 (11:30 AM) - PHASE 3 CHECKPOINT
─────────────────────────────────────
[ ] Status: PHASE 3 COMPLETE / ISSUES
[ ] Records loaded: ____
[ ] Load success rate: ____%
[ ] Next: Proceed to Phase 4 / Address Issues
```

### 5.4 Phase 4: Validation (Saturday 12PM - 6PM)

```
PHASE 4: POST-LOAD VALIDATION
=============================

12:00 (12:00 PM) - VALIDATION START
───────────────────────────────────
[ ] QA Lead: Begin comprehensive validation
[ ] Finance Rep: Begin financial validation
[ ] Warehouse Rep: Begin inventory validation

13:00 (1:00 PM) - RECORD COUNT VALIDATION
─────────────────────────────────────────
Entity              Expected    Actual      Status
─────────────────────────────────────────────────
Customers           ________    ________    [PASS/FAIL]
Vendors             ________    ________    [PASS/FAIL]
Products            ________    ________    [PASS/FAIL]
Employees           ________    ________    [PASS/FAIL]
Accounts            ________    ________    [PASS/FAIL]
Stock Lines         ________    ________    [PASS/FAIL]

14:00 (2:00 PM) - TRIAL BALANCE VALIDATION
──────────────────────────────────────────
[ ] Generate trial balance in Odoo
[ ] Compare with source trial balance
[ ] Document variances

Source Trial Balance:
  Total Debits:  BDT ________________
  Total Credits: BDT ________________

Odoo Trial Balance:
  Total Debits:  BDT ________________
  Total Credits: BDT ________________

Variance: BDT ________________ [ACCEPTABLE/INVESTIGATE]

15:00 (3:00 PM) - SUBLEDGER RECONCILIATION
──────────────────────────────────────────
AR Reconciliation:
  AR Subledger Total:    BDT ________________
  AR Control Account:    BDT ________________
  Variance:              BDT ________________ [OK/INVESTIGATE]

AP Reconciliation:
  AP Subledger Total:    BDT ________________
  AP Control Account:    BDT ________________
  Variance:              BDT ________________ [OK/INVESTIGATE]

16:00 (4:00 PM) - INVENTORY RECONCILIATION
──────────────────────────────────────────
[ ] Compare stock value in Odoo vs source
[ ] Verify lot/batch numbers
[ ] Spot check 10% of products

Stock Reconciliation:
  Source Stock Value:    BDT ________________
  Odoo Stock Value:      BDT ________________
  Variance:              BDT ________________ [OK/INVESTIGATE]

17:00 (5:00 PM) - VALIDATION SUMMARY
────────────────────────────────────
[ ] QA Lead: Compile validation results
[ ] Migration Lead: Review issues
[ ] Cutover Lead: Assess readiness

17:30 (5:30 PM) - PHASE 4 CHECKPOINT
────────────────────────────────────
[ ] Status: PHASE 4 COMPLETE / ISSUES
[ ] Validation pass rate: ____%
[ ] Critical issues: ____
[ ] Next: Proceed to Phase 5 / Address Issues
```

### 5.5 Phase 5: Reconciliation (Saturday 6PM - Sunday 6AM)

```
PHASE 5: RECONCILIATION & ISSUE RESOLUTION
==========================================

18:00 (6:00 PM) - ISSUE TRIAGE
──────────────────────────────
[ ] Cutover Lead: Review all open issues
[ ] Categorize: Critical / High / Medium / Low
[ ] Assign resolution owners
[ ] Set target resolution times

Critical Issues (Must resolve before go-live):
#   Issue Description                   Owner       Target
─────────────────────────────────────────────────────────
1   ________________________________   ________   ________
2   ________________________________   ________   ________
3   ________________________________   ________   ________

19:00 (7:00 PM) - ISSUE RESOLUTION
──────────────────────────────────
[ ] Teams work on assigned issues
[ ] Hourly status updates to Cutover Lead
[ ] Escalate if needed

22:00 (10:00 PM) - CRITICAL ISSUE REVIEW
────────────────────────────────────────
[ ] Review status of critical issues
[ ] Determine if additional resources needed
[ ] Update Go/No-Go assessment

00:00 (12:00 AM) - MIDNIGHT STATUS
──────────────────────────────────
[ ] All team leads: Status update
[ ] Cutover Lead: Go/No-Go preliminary assessment
[ ] Plan for remaining work

03:00 (3:00 AM) - FINAL RECONCILIATION
──────────────────────────────────────
[ ] Re-run any failed validations
[ ] Verify issue resolutions
[ ] Prepare final reconciliation report

05:30 (5:30 AM) - PHASE 5 CHECKPOINT
────────────────────────────────────
[ ] Status: PHASE 5 COMPLETE / ISSUES
[ ] Critical issues resolved: ____/____
[ ] Go/No-Go recommendation: ____________
[ ] Next: Proceed to Phase 6 / ROLLBACK
```

### 5.6 Phase 6: Final Validation & Go-Live (Sunday 6AM - 6PM)

```
PHASE 6: FINAL VALIDATION & GO-LIVE
===================================

06:00 (6:00 AM) - FINAL VALIDATION
──────────────────────────────────
[ ] Run complete validation suite
[ ] Generate final reconciliation report
[ ] Business lead final review

08:00 (8:00 AM) - BUSINESS PROCESS TESTING
──────────────────────────────────────────
[ ] Create test sales order - verify workflow
[ ] Create test purchase order - verify workflow
[ ] Post test journal entry - verify posting
[ ] Process test inventory movement - verify stock

10:00 (10:00 AM) - STEERING COMMITTEE BRIEFING
──────────────────────────────────────────────
Attendees: MD, Finance Director, Project Manager
[ ] Present final migration status
[ ] Present reconciliation results
[ ] Present open issues (if any)
[ ] Request Go/No-Go decision

11:00 (11:00 AM) - GO/NO-GO DECISION
────────────────────────────────────

┌─────────────────────────────────────────┐
│          GO/NO-GO DECISION              │
├─────────────────────────────────────────┤
│                                         │
│  Decision: [ ] GO    [ ] NO-GO          │
│                                         │
│  Authorized by: _____________________   │
│  Date/Time: _________________________   │
│                                         │
│  Conditions (if any):                   │
│  ____________________________________   │
│  ____________________________________   │
│                                         │
└─────────────────────────────────────────┘

IF GO:
──────
[ ] 12:00 PM - Enable scheduled actions
[ ] 13:00 PM - Final system configuration
[ ] 14:00 PM - User access verification
[ ] 15:00 PM - Support team final briefing
[ ] 16:00 PM - Go-live communication sent
[ ] 17:00 PM - System ready for Monday
[ ] 18:00 PM - CUTOVER COMPLETE

IF NO-GO:
─────────
[ ] Initiate rollback procedure (Section 8)
[ ] Communicate to stakeholders
[ ] Schedule debrief meeting
```

---

## 6. PARALLEL RUN PROCEDURES

### 6.1 Parallel Run Overview

| Aspect | Description |
|--------|-------------|
| Duration | 1 week (July 1-5, 2026) |
| Purpose | Verification and user familiarization |
| Legacy Access | Read-only reference |
| Primary System | Odoo 19 |
| Support | On-site Unisoft team |

### 6.2 Parallel Run Activities

```
PARALLEL RUN WEEK (July 1-5, 2026)
==================================

DAILY ACTIVITIES:
─────────────────
[ ] Morning: Daily standup (9:00 AM)
[ ] Noon: Issue triage (12:00 PM)
[ ] Evening: Status report (5:00 PM)

MONDAY (July 1) - GO-LIVE DAY:
──────────────────────────────
[ ] 08:00 - War room active
[ ] 08:30 - First transactions in Odoo
[ ] 09:00 - Support team on floor
[ ] 12:00 - First day issues review
[ ] 17:00 - Day 1 summary

TUESDAY (July 2):
─────────────────
[ ] Process normal business operations
[ ] Address Day 1 issues
[ ] User support sessions

WEDNESDAY (July 3):
───────────────────
[ ] Process normal business operations
[ ] Training reinforcement sessions
[ ] Issue backlog review

THURSDAY (July 4):
──────────────────
[ ] Process normal business operations
[ ] Prepare for first week-end close
[ ] User feedback collection

FRIDAY (July 5):
────────────────
[ ] First weekly close process
[ ] Parallel run assessment
[ ] Go/No-Go for full cutover
[ ] Legacy system decommission decision
```

### 6.3 Parallel Run Validation

| Check | Frequency | Owner | Action if Failed |
|-------|-----------|-------|------------------|
| Transaction count match | Daily | QA Lead | Investigate |
| Balance reconciliation | Daily | Finance | Investigate |
| Inventory accuracy | Daily | Warehouse | Investigate |
| User feedback review | Daily | Support Lead | Address |
| System performance | Hourly | Technical Lead | Optimize |

---

## 7. GO/NO-GO DECISION FRAMEWORK

### 7.1 Decision Criteria

| Category | Criteria | Weight | Threshold |
|----------|----------|--------|-----------|
| Data Integrity | All validations passed | 30% | 100% pass |
| Financial Accuracy | Trial balance correct | 25% | 100% match |
| System Stability | No critical bugs | 20% | Zero critical |
| User Readiness | Users trained and ready | 15% | 95% ready |
| Support Readiness | Support team staffed | 10% | 100% staffed |

### 7.2 Decision Matrix

```
GO/NO-GO DECISION MATRIX
========================

                    DATA INTEGRITY
                    ┌─────────────────────────────────┐
                    │   PASS (100%)  │  FAIL (<100%) │
    ┌───────────────┼────────────────┼───────────────┤
    │ PASS (100%)   │      GO        │   CONDITIONAL │
F   ├───────────────┼────────────────┼───────────────┤
I   │ FAIL          │   CONDITIONAL  │    NO-GO      │
N   │ (Trial Bal)   │   (Fix within  │               │
A   │               │    2 hours)    │               │
N   └───────────────┴────────────────┴───────────────┘
C
E

CONDITIONAL GO Criteria:
────────────────────────
- Issue has known workaround
- Issue can be fixed within 4 hours
- Business agrees to proceed
- Risk is documented and accepted

AUTOMATIC NO-GO Triggers:
─────────────────────────
- Data loss detected
- Financial discrepancy > BDT 10,000
- Critical system failure
- Security vulnerability discovered
```

### 7.3 Decision Authority

| Decision | Authority | Backup |
|----------|-----------|--------|
| GO | Managing Director | Finance Director |
| CONDITIONAL GO | Finance Director + PM | Managing Director |
| NO-GO | Any Steering Committee member | - |
| ROLLBACK | Project Manager | Technical Lead |

---

## 8. ROLLBACK PROCEDURES

### 8.1 Rollback Decision Points

| Time | Decision Point | Rollback Option |
|------|----------------|-----------------|
| Sat 12AM | Post-extraction | Full rollback |
| Sat 6AM | Post-transform | Full rollback |
| Sat 12PM | Post-load | Database restore |
| Sat 6PM | Post-validation | Database restore |
| Sun 2PM | Point of no return | Limited rollback |
| Post Go-Live | Production issues | Emergency procedures |

### 8.2 Full Rollback Procedure

```
FULL ROLLBACK PROCEDURE
=======================

DECISION: Rollback authorized by ___________________
TIME: _________________

Step 1: STOP ALL MIGRATION ACTIVITIES (5 minutes)
────────────────────────────────────────────────
[ ] Announce rollback decision
[ ] Stop all running scripts
[ ] Notify all team members

Step 2: DOCUMENT CURRENT STATE (15 minutes)
───────────────────────────────────────────
[ ] Screenshot current status
[ ] Export error logs
[ ] Document migration progress
[ ] Note reason for rollback

Step 3: RESTORE ODOO DATABASE (30 minutes)
──────────────────────────────────────────
[ ] Stop Odoo services:
    sudo systemctl stop odoo

[ ] Drop current database:
    sudo -u postgres dropdb smart_distribution_prod

[ ] Restore pre-cutover backup:
    sudo -u postgres pg_restore -d smart_distribution_prod backup_pre_cutover.dump

[ ] Restart Odoo:
    sudo systemctl start odoo

[ ] Verify Odoo accessible

Step 4: VERIFY LEGACY SYSTEMS (15 minutes)
──────────────────────────────────────────
[ ] Verify Excel files accessible
[ ] Verify Tally data accessible
[ ] Enable write access to legacy

Step 5: COMMUNICATE (10 minutes)
────────────────────────────────
[ ] Notify all users
[ ] Notify management
[ ] Schedule debrief meeting

Step 6: POST-ROLLBACK (Variable)
────────────────────────────────
[ ] Conduct root cause analysis
[ ] Document lessons learned
[ ] Plan remediation
[ ] Schedule new cutover date

TOTAL ESTIMATED ROLLBACK TIME: 1-2 hours
```

### 8.3 Partial Rollback (Post-Load)

```
PARTIAL ROLLBACK PROCEDURE
==========================

Use when: Specific entity/module has issues, but others are OK

Step 1: IDENTIFY SCOPE
──────────────────────
[ ] Identify affected entity/module
[ ] Determine impact on related data
[ ] Decide rollback scope

Step 2: DELETE AFFECTED RECORDS
───────────────────────────────
-- Example: Rollback customer migration
DELETE FROM res_partner
WHERE create_date >= '2026-06-28 18:00:00'
AND customer_rank > 0;

-- Example: Rollback AR opening
DELETE FROM account_move
WHERE ref LIKE 'OPEN-%'
AND move_type = 'out_invoice';

Step 3: RE-MIGRATE
──────────────────
[ ] Fix source data issues
[ ] Re-run migration for affected entity
[ ] Validate re-migrated data

Step 4: CONTINUE CUTOVER
────────────────────────
[ ] Resume cutover schedule
[ ] Document incident
```

### 8.4 Post-Go-Live Emergency Rollback

```
POST-GO-LIVE EMERGENCY ROLLBACK
===============================

TRIGGER: Critical business impact discovered post go-live

Step 1: ASSESS IMPACT (15 minutes)
──────────────────────────────────
[ ] Identify affected business processes
[ ] Quantify impact (transactions, users)
[ ] Determine if rollback necessary
[ ] Get management approval for rollback

Step 2: BACKUP CURRENT STATE (30 minutes)
─────────────────────────────────────────
[ ] Backup all data created since go-live
    pg_dump -Fc smart_distribution_prod > backup_post_golive.dump
[ ] Export new transactions to Excel

Step 3: RESTORE PRE-CUTOVER STATE (30 minutes)
──────────────────────────────────────────────
[ ] Follow Full Rollback Procedure (8.2)
[ ] Restore pre-cutover backup

Step 4: RESTORE NEW TRANSACTIONS (Variable)
───────────────────────────────────────────
[ ] Manually enter critical transactions in legacy
[ ] Or maintain in Excel until next cutover

Step 5: COMMUNICATE
───────────────────
[ ] Full communication to all stakeholders
[ ] Update customers/vendors if needed
[ ] Schedule emergency debrief
```

---

## 9. COMMUNICATION PLAN

### 9.1 Communication Matrix

| Audience | Message | Channel | Timing | Owner |
|----------|---------|---------|--------|-------|
| All Employees | Cutover announcement | Email + Notice | T-7 days | PM |
| All Employees | Transaction freeze | Email + SMS | T-24 hours | PM |
| All Employees | Go-live announcement | Email + Notice | Go-live day | PM |
| Management | Status updates | WhatsApp group | Every 4 hours | PM |
| IT Team | Technical updates | Slack/Teams | Real-time | Tech Lead |
| Key Users | Detailed instructions | Email + Training | T-3 days | Support Lead |
| Customers | System unavailability | Email | T-7 days | Sales Manager |
| Vendors | System unavailability | Email | T-7 days | Purchase Manager |
| Bank | Contact update | Letter | T-14 days | Finance |

### 9.2 Communication Templates

#### 9.2.1 Pre-Cutover Announcement

```
Subject: Smart Distribution ERP Go-Live - Important Notice

Dear Team,

We are pleased to announce that Smart Distribution will be transitioning
to our new Odoo ERP system on July 1, 2026.

KEY DATES:
- Transaction Freeze: Friday, June 28, 2026, 6:00 PM
- System Unavailable: June 28-30, 2026 (weekend)
- Go-Live: Monday, July 1, 2026, 8:00 AM

WHAT YOU NEED TO DO:
1. Complete all pending transactions by Friday 5:00 PM
2. Do not enter new transactions after Friday 6:00 PM
3. Attend the refresher training session on Thursday
4. Report to your supervisor on Monday for Odoo access

For questions, contact the IT Help Desk.

Thank you for your cooperation.

Best regards,
Project Management Team
```

#### 9.2.2 Go-Live Announcement

```
Subject: Smart Distribution ERP - WE ARE LIVE!

Dear Team,

We are pleased to announce that our new Odoo ERP system is now LIVE!

EFFECTIVE IMMEDIATELY:
- All transactions must be entered in Odoo
- Legacy systems are for reference only
- Support team is available on every floor

GETTING HELP:
- Help Desk: Extension 100
- On-site Support: Look for Unisoft team members
- Quick Reference: Posted at your workstation

FIRST DAY TIPS:
1. Log in using your assigned credentials
2. Follow the Quick Reference Guide
3. Ask for help if needed - it's expected!

Welcome to our new system!

Best regards,
Project Management Team
```

### 9.3 Escalation Matrix

| Level | Contact | When to Escalate |
|-------|---------|------------------|
| L1 | Help Desk | User questions, minor issues |
| L2 | Technical Lead | System issues, bugs |
| L3 | Project Manager | Process issues, major impact |
| L4 | Steering Committee | Critical decisions, rollback |

---

## 10. POST-CUTOVER SUPPORT

### 10.1 Support Structure

```
POST-CUTOVER SUPPORT STRUCTURE
==============================

                    ┌───────────────────┐
                    │  SUPPORT MANAGER  │
                    │  (Unisoft Lead)   │
                    └─────────┬─────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
┌───────┴───────┐   ┌────────┴────────┐   ┌───────┴───────┐
│   FLOOR       │   │    TECHNICAL    │   │   BUSINESS    │
│   SUPPORT     │   │    SUPPORT      │   │   SUPPORT     │
│ (2 persons)   │   │  (2 persons)    │   │  (1 person)   │
└───────────────┘   └─────────────────┘   └───────────────┘
     │                      │                    │
Sales Floor           IT Room              Finance Dept
Warehouse                                  Management

SUPPORT HOURS:
- Week 1: 8:00 AM - 8:00 PM (extended)
- Week 2: 8:00 AM - 6:00 PM (normal)
- After: Regular IT support hours
```

### 10.2 Support Schedule

| Week | Days | Hours | Coverage |
|------|------|-------|----------|
| Week 1 | Mon-Sat | 8AM-8PM | Full team on-site |
| Week 2 | Mon-Fri | 8AM-6PM | Reduced team |
| Week 3 | Mon-Fri | 9AM-5PM | Remote + on-call |
| Week 4+ | Mon-Fri | 9AM-5PM | Remote support |

### 10.3 Issue Tracking

| Priority | Response Time | Resolution Time | Example |
|----------|---------------|-----------------|---------|
| Critical | 15 minutes | 4 hours | System down |
| High | 1 hour | 8 hours | Key process blocked |
| Medium | 4 hours | 24 hours | Workaround available |
| Low | 24 hours | 1 week | Enhancement request |

### 10.4 Daily Operations Checklist (Week 1)

```
DAILY OPERATIONS CHECKLIST - WEEK 1
===================================

MORNING (8:00 AM):
[ ] System health check
[ ] Review overnight issues
[ ] User login verification
[ ] Daily standup meeting

MIDDAY (12:00 PM):
[ ] Issue triage meeting
[ ] Performance check
[ ] User feedback review

EVENING (5:00 PM):
[ ] Day summary report
[ ] Issue status update
[ ] Next day planning
[ ] Management briefing

END OF DAY:
[ ] Backup verification
[ ] System monitoring setup
[ ] On-call handover
```

---

## 11. CHECKLISTS

### 11.1 Master Cutover Checklist

```
MASTER CUTOVER CHECKLIST
========================

PRE-CUTOVER (T-7 to T-1):
─────────────────────────
[ ] All pre-requisites met (see Section 3.3)
[ ] Cutover team confirmed
[ ] War room setup complete
[ ] Communication sent to all stakeholders
[ ] Backup systems verified
[ ] Rollback procedure tested
[ ] Support team briefed

CUTOVER DAY (Friday):
─────────────────────
[ ] Transaction freeze enforced
[ ] Legacy backups completed
[ ] Data extraction completed
[ ] Extraction verified

CUTOVER (Saturday):
───────────────────
[ ] Transformation completed
[ ] Loading completed
[ ] Validation completed
[ ] Issues resolved

CUTOVER (Sunday):
─────────────────
[ ] Final reconciliation completed
[ ] Go/No-Go decision made
[ ] System configured for go-live
[ ] Communication sent

GO-LIVE (Monday):
─────────────────
[ ] System accessible to all users
[ ] First transactions processed
[ ] Support team deployed
[ ] Issues tracked and addressed

POST GO-LIVE (Week 1):
──────────────────────
[ ] Daily operations stable
[ ] User adoption acceptable
[ ] Critical issues resolved
[ ] Parallel run completed
```

### 11.2 Technical Checklist

```
TECHNICAL CUTOVER CHECKLIST
===========================

INFRASTRUCTURE:
[ ] Server health: CPU < 70%, Memory < 80%
[ ] Database: Space available > 50GB
[ ] Network: Latency < 100ms
[ ] Load balancer: Configured and tested
[ ] SSL: Valid certificate installed
[ ] Firewall: Ports 80, 443, 8069 open

DATABASE:
[ ] PostgreSQL version: 15+
[ ] Database size: Adequate for growth
[ ] Backup: Full backup completed
[ ] Restore: Tested successfully
[ ] Replication: Configured (if applicable)

APPLICATION:
[ ] Odoo version: 19.0 Community
[ ] Modules: All required installed
[ ] Custom modules: Tested
[ ] Scheduled actions: Configured
[ ] Email server: Configured

SECURITY:
[ ] User accounts: Created
[ ] Passwords: Distributed securely
[ ] Roles: Assigned correctly
[ ] 2FA: Enabled for admin users
```

### 11.3 Business Checklist

```
BUSINESS CUTOVER CHECKLIST
==========================

SALES:
[ ] Customer masters loaded
[ ] Pricelists configured
[ ] Sales team access verified
[ ] Order workflow tested
[ ] Invoice workflow tested

PURCHASE:
[ ] Vendor masters loaded
[ ] Payment terms configured
[ ] Purchase team access verified
[ ] PO workflow tested
[ ] Bill workflow tested

WAREHOUSE:
[ ] Products loaded
[ ] Locations configured
[ ] Opening stock loaded
[ ] Receipt workflow tested
[ ] Delivery workflow tested

FINANCE:
[ ] Chart of accounts loaded
[ ] Opening balances loaded
[ ] Bank accounts configured
[ ] Journal entries tested
[ ] Reports working

HR:
[ ] Employees loaded
[ ] Departments configured
[ ] Leave types configured
[ ] Payroll structure configured
```

---

## 12. RISK MITIGATION

### 12.1 Risk Register

| Risk ID | Risk Description | Probability | Impact | Mitigation | Owner |
|---------|------------------|-------------|--------|------------|-------|
| R01 | Data migration errors | Medium | High | Multiple validations | Migration Lead |
| R02 | System downtime extended | Low | High | Performance testing | Tech Lead |
| R03 | User resistance | Medium | Medium | Training, support | Support Lead |
| R04 | Network issues | Low | High | Redundant connection | IT Manager |
| R05 | Key person unavailable | Low | Medium | Backup personnel | PM |
| R06 | Data loss | Very Low | Critical | Multiple backups | DBA |
| R07 | Integration failures | Medium | Medium | API testing | Tech Lead |
| R08 | Performance issues | Medium | Medium | Load testing | Tech Lead |

### 12.2 Contingency Plans

| Risk | Contingency | Trigger | Action |
|------|-------------|---------|--------|
| Data errors | Partial rollback | >5% error rate | Rollback entity, re-migrate |
| Extended downtime | Parallel operations | >8 hours delay | Manual processes |
| System crash | Restore backup | System unresponsive | Restore, investigate |
| Network failure | Switch to backup | Primary network down | Use backup ISP |

---

## 13. SIGN-OFF REQUIREMENTS

### 13.1 Sign-off Points

| Phase | Sign-off Required | Authority | Document |
|-------|-------------------|-----------|----------|
| Pre-cutover complete | Yes | PM + Business Lead | Pre-cutover sign-off |
| Data extraction | Yes | Migration Lead | Extraction report |
| Data loading | Yes | QA Lead | Loading report |
| Validation | Yes | Finance Director | Validation report |
| Go/No-Go | Yes | Managing Director | Decision form |
| Go-Live | Yes | PM | Go-live certificate |
| Cutover complete | Yes | Steering Committee | Completion certificate |

### 13.2 Final Cutover Sign-off Form

```
=============================================================================
                    CUTOVER COMPLETION SIGN-OFF
=============================================================================

Project: Smart Distribution ERP Implementation
Cutover Date: June 28-30, 2026
Go-Live Date: July 1, 2026

CUTOVER SUMMARY
───────────────
Cutover Start:    ____________________
Cutover End:      ____________________
Total Duration:   ____________________ hours

DATA MIGRATION STATUS
─────────────────────
Entity              Records     Status
───────────────────────────────────────
Customers           ________    [PASS/FAIL]
Vendors             ________    [PASS/FAIL]
Products            ________    [PASS/FAIL]
Employees           ________    [PASS/FAIL]
Chart of Accounts   ________    [PASS/FAIL]
Opening Stock       ________    [PASS/FAIL]
AR Opening          ________    [PASS/FAIL]
AP Opening          ________    [PASS/FAIL]

FINANCIAL RECONCILIATION
────────────────────────
Trial Balance:      [BALANCED/UNBALANCED]
AR Reconciliation:  [PASSED/FAILED]
AP Reconciliation:  [PASSED/FAILED]
Stock Reconciliation: [PASSED/FAILED]

OPEN ISSUES
───────────
# of Critical:  ____
# of High:      ____
# of Medium:    ____
# of Low:       ____

All critical issues have been resolved: [ ] YES  [ ] NO

APPROVALS
─────────
By signing below, we confirm that the cutover has been completed
successfully and the system is ready for production use.

Migration Lead:    _________________________ Date: _____________
Technical Lead:    _________________________ Date: _____________
Finance Director:  _________________________ Date: _____________
Project Manager:   _________________________ Date: _____________
Managing Director: _________________________ Date: _____________

=============================================================================
```

---

## 14. APPENDICES

### 14.1 Appendix A: Contact List

| Role | Name | Phone | Email | Availability |
|------|------|-------|-------|--------------|
| Project Manager | | | | 24/7 cutover |
| Technical Lead | | | | 24/7 cutover |
| Migration Lead | | | | 24/7 cutover |
| DBA | | | | 24/7 cutover |
| Finance Director | | | | On-call |
| Managing Director | | | | On-call |

### 14.2 Appendix B: War Room Location

```
WAR ROOM SETUP
==============

Location: Smart Distribution Head Office, 3rd Floor Conference Room

Equipment:
- 2 x Projectors (Odoo system, Status dashboard)
- Whiteboard for issue tracking
- Network access for all team laptops
- Phone line for conference calls
- Refreshments station

Seating:
- Migration Lead: Center
- Technical Lead: Left
- QA Lead: Right
- Support stations: Around perimeter
```

### 14.3 Appendix C: Glossary

| Term | Definition |
|------|------------|
| Big Bang | All-at-once cutover strategy |
| Freeze | Period when no transactions allowed |
| Go/No-Go | Decision to proceed or rollback |
| Point of No Return | After which rollback is not feasible |
| Parallel Run | Both systems operating simultaneously |
| War Room | Central command location during cutover |

### 14.4 Appendix D: Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Migration Lead | Initial release |

---

**END OF DOCUMENT**
