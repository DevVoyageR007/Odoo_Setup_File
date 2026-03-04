# AI Agent Prompt: Comprehensive Audit & Revision of Implementation Documents

## Smart Distribution ERP — v2.0 Technology Stack Alignment

> **Purpose:** This file is a self-contained instruction set for an AI agent. It provides all context, rules, file inventories, known issues, and verification steps needed to audit and revise every document in the `project_implementation_document/` folder for alignment with the v2.0 Technology Stack.
>
> **Created:** 2026-03-01
> **Scope:** 76+ markdown documents across 7 subdirectories (Phase_0 through Phase_6 + root)

---

## TABLE OF CONTENTS

1. [Mission Statement](#1-mission-statement)
2. [Project Context & v2.0 Changes](#2-project-context--v20-changes)
3. [Reference Documents (Source of Truth)](#3-reference-documents-source-of-truth)
4. [Complete Document Inventory](#4-complete-document-inventory)
5. [Audit Checklist (Per-Document)](#5-audit-checklist-per-document)
6. [Known Issues (Pre-Identified)](#6-known-issues-pre-identified)
7. [Search Patterns & Replacement Rules](#7-search-patterns--replacement-rules)
8. [Revision Rules & Standards](#8-revision-rules--standards)
9. [Execution Strategy](#9-execution-strategy)
10. [Post-Revision Verification](#10-post-revision-verification)

---

## 1. MISSION STATEMENT

You are an AI agent tasked with auditing and revising all implementation documents for the **Smart Distribution ERP** project. The project's authoritative Technology Stack document was revised from v1.0 to v2.0 on March 01, 2026, introducing a **3-tier module strategy** that fundamentally changes the module architecture. Your job is to ensure every implementation document in `project_implementation_document/` is consistent with this v2.0 architecture.

### Your Three Objectives

1. **AUDIT** — Read every document. Identify references to deprecated modules, wrong module counts, stale dependency lists, outdated model names, and missing OCA module context.
2. **REVISE** — Fix all issues found. Apply the standardized v2.0 update note format. Replace deprecated references with correct OCA/native equivalents.
3. **VERIFY** — Run codebase-wide searches to confirm zero remaining active deprecated references.

### Constraints

- **Never delete content that serves as historical/migration context.** Annotate it instead.
- **Never modify code examples that use retained custom modules** (`sd_lc_management`, `sd_landing_cost`, `sd_bangladesh_vat`, `sd_mobile_sales`, `sd_reports`). These are still valid.
- **Always preserve the original document structure** (headers, section numbering, tables). Add v2.0 notes; don't restructure.
- **Reference the Technology Stack v2.0** as the authoritative source in every update note.

---

## 2. PROJECT CONTEXT & v2.0 CHANGES

### 2.1 The 3-Tier Module Strategy (v2.0)

The v2.0 architecture organizes all modules into three tiers:

| Tier | Description | Count | License | Cost |
|------|-------------|-------|---------|------|
| **Tier 1** | Odoo 19 CE Core | ~30 native modules | LGPL-3 | Free |
| **Tier 2A** | OCA Community Modules | 46 modules | AGPL-3/LGPL-3 | Free |
| **Tier 2B** | Free Marketplace Modules | 8 modules | Various | Free |
| **Tier 3** | Custom Development | 5 modules | Proprietary | Dev cost |
| **Total** | | **~89 modules** | | **Zero license cost** |

### 2.2 Three Custom Modules Eliminated (v1.0 → v2.0)

These modules existed in v1.0 but were **removed** in v2.0, replaced by OCA or native Odoo alternatives:

| Eliminated Module (v1.0) | Replacement (v2.0) | Source | Repository |
|--------------------------|-------------------|--------|------------|
| `sd_credit_control` | `account_credit_control` + `partner_credit_limit` | OCA | OCA/credit-control |
| `sd_approval_workflow` | `base_tier_validation` + `sale_tier_validation` + `purchase_tier_validation` | OCA | OCA/server-ux, OCA/sale-workflow, OCA/purchase-workflow |
| `sd_expiry_alert` | Native `product_expiry` module | Odoo 19 CE Core | Built-in |

### 2.3 Five Custom Modules Retained (v2.0)

These remain as Tier 3 custom development:

| Module | RFP Ref | Purpose | Priority |
|--------|---------|---------|----------|
| `sd_lc_management` | RFP 9.1 | Letter of Credit Management (Bangladesh banking) | Critical |
| `sd_landing_cost` | RFP 9.2 | Landing Cost Calculator (customs duty cascading) | Critical |
| `sd_bangladesh_vat` | RFP 6.6.7 | VAT/AIT/NBR Compliance (Mushak forms, electronic filing) | Critical |
| `sd_mobile_sales` | RFP 5.7 | Mobile Sales PWA (offline orders, GPS, field sales) | High |
| `sd_reports` | — | Bangladesh-specific reports (Mushak, NBR, bank LC) | High |

### 2.4 Key OCA Modules (Tier 2A Highlights)

| OCA Module | Repository | Replaces/Provides |
|------------|-----------|-------------------|
| `account_credit_control` | OCA/credit-control | Credit policies, dunning letters, follow-up levels |
| `partner_credit_limit` | OCA/credit-control | Per-partner credit limit enforcement |
| `base_tier_validation` | OCA/server-ux | Generic multi-tier approval framework |
| `sale_tier_validation` | OCA/sale-workflow | Sale order tier approvals |
| `purchase_tier_validation` | OCA/purchase-workflow | Purchase order tier approvals |
| `account_financial_report` | OCA/account-financial-reporting | Aged receivable/payable (30/60/90) |
| `mis_builder` | OCA/mis-builder | Management Information System reports |
| `report_xlsx` | OCA/reporting-engine | Excel report generation |
| `stock_barcodes` | OCA/stock-logistics-barcode | Barcode scanning for warehouse |
| `web_responsive` | OCA/web | Responsive web interface |
| `auditlog` | OCA/server-tools | Field-level audit trail |
| `connector` | OCA/connector | External system integration framework |
| `base_rest` | OCA/rest-framework | REST API framework |
| `dms` | OCA/dms | Document management system |
| `password_security` | OCA/server-auth | Password policy enforcement |
| `queue_job` | OCA/queue | Async job processing |

### 2.5 Key Marketplace Modules (Tier 2B)

| Module | Publisher | Purpose |
|--------|-----------|---------|
| `om_account_accountant` | Odoo Mates | Full accounting dashboard |
| `base_accounting_kit` | Cybrosys | Accounting toolkit |
| `accounting_pdf_reports` | Cybrosys | PDF financial reports |
| `ohrms_core` | Cybrosys (OpenHRMS) | HR management core |
| `hrms_dashboard` | Cybrosys (OpenHRMS) | HR dashboard |
| `ohrms_loan` | Cybrosys (OpenHRMS) | Employee loan management |
| `hr_payroll_community` | Cybrosys (OpenHRMS) | Payroll processing |
| `backend_theme_v19` | Various | Backend UI theme |

### 2.6 Module Count Changes

| Context | v1.0 Count | v2.0 Count |
|---------|-----------|-----------|
| Custom modules | 7, 8, or 11 (varies by document) | **5** |
| OCA modules | 0 (not mentioned) | **46** |
| Marketplace modules | 0 (not mentioned) | **8** |
| Total project modules | 7-11 | **~89** (5 custom + 46 OCA + 8 marketplace + ~30 core) |

### 2.7 Deprecated Model Names

These Odoo model names no longer exist in v2.0:

| Deprecated Model | Was In Module | v2.0 Equivalent |
|-----------------|--------------|-----------------|
| `sd.credit.limit` | `sd_credit_control` | `res.partner` (credit_limit field via `partner_credit_limit`) |
| `sd.credit.approval` | `sd_credit_control` | `tier.review` (via `base_tier_validation`) |
| `sd.credit.exposure` | `sd_credit_control` | `credit.control.line` (via `account_credit_control`) |
| `sd.expiry.alert` | `sd_expiry_alert` | `stock.lot` (expiration fields via native `product_expiry`) |
| `sd.approval.request` | `sd_approval_workflow` | `tier.review` (via `base_tier_validation`) |

---

## 3. REFERENCE DOCUMENTS (Source of Truth)

All implementation documents must align with these authoritative references located in `primary_doc/`:

| Document | Version | Date | Authority Level | Path |
|----------|---------|------|-----------------|------|
| **Comprehensive Technology Stack** | **2.0** | Mar 01, 2026 | **PRIMARY — Module architecture** | `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` |
| Business Requirements Document (BRD) | 1.0 | Feb 01, 2026 | Functional requirements baseline | `primary_doc/Smart_Distribution_ERP_BRD.md` |
| User Requirements Document (URD) | 1.0 | Feb 01, 2026 | User-level detailed requirements | `primary_doc/Smart_Distribution_ERP_URD.md` |
| Request for Proposal (RFP) | 1.0 | Feb 01, 2026 | Technical & scope baseline | `primary_doc/Smart_Distribution_ERP_RFP_Document.md` |
| Technical Strategy & Dev Workflow | 1.0 | Mar 01, 2026 | Development methodology | `primary_doc/Smart_Distribution_Technical_Strategy_and_Development_Workflow.md` |

### Key Sections in Technology Stack v2.0 to Reference

- **Section 2.1:** 3-Tier Module Architecture (the core v2.0 change)
- **Section 5:** Module Catalog with all 46 OCA + 8 Marketplace + 5 Custom
- **Section 18:** RFP/BRD/URD Compliance Matrix
- **Appendix A:** Complete Technology Inventory (4 sub-tables)
- **Appendix D:** OCA Repository Reference Guide (23 repos)
- **Appendix E:** Module Installation & Dependency Matrix (11-phase install order)
- **Appendix F:** Custom vs OCA Module Decision Log (build-vs-adopt rationale)

---

## 4. COMPLETE DOCUMENT INVENTORY

### Legend for Status Column

| Status | Meaning | Action Required |
|--------|---------|-----------------|
| **REVISED** | Already has v2.0 update notes from prior revision pass | Verify only — spot-check accuracy |
| **NEEDS FIX** | Contains confirmed active deprecated references | Fix the specific issues listed |
| **CLEAN** | No deprecated references found; aligned with v2.0 | Spot-check only — no action expected |
| **REVIEW** | May need minor v2.0 context additions | Read and assess |

---

### 4.1 Root-Level Documents (4 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 1 | AUDIT_REPORT_Implementation_Documents.md | — | 1.0 | REVIEW | Correctly states "5 custom modules" but doesn't flag TEST-001 inconsistency |
| 2 | COMPREHENSIVE_AUDIT_REPORT.md | — | 1.0 | REVIEW | Doesn't explicitly state v2.0 module count; could benefit from v2.0 context |
| 3 | MISSING_DOCUMENTS_LIST.md | — | 1.0 | CLEAN | No deprecated references |
| 4 | MISSING_DOCUMENTS_SEQUENTIAL_LIST.md | — | 1.0 | CLEAN | No deprecated references |

---

### 4.2 Phase 0 — Integration & Future Module Specs (7 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 5 | INT-001_E-Commerce_Platform_Integration_Specification.md | INT-001 | 1.0 | CLEAN | None |
| 6 | INT-002_Payment_Gateway_Integration_Specification.md | INT-002 | 1.0 | CLEAN | None |
| 7 | INT-003_Bangladesh_Bank_Exchange_Rate_API_Integration.md | INT-003 | 1.0 | CLEAN | None |
| 8 | INT-004_SMS_Gateway_Integration_Specification.md | INT-004 | 1.0 | CLEAN | None |
| 9 | MOD-009_Manufacturing_Module_Technical_Specification.md | MOD-009 | 1.0 | CLEAN | None |
| 10 | MOD-010_E-Commerce_Module_Technical_Specification.md | MOD-010 | 1.0 | CLEAN | None |
| 11 | MOD-011_HR_Module_Customizations_Technical_Specification.md | MOD-011 | 1.0 | CLEAN | None |

---

### 4.3 Phase 1 — Foundation & Migration (12 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 12 | COMP-001_Bangladesh_Customs_Regulations_Reference_Guide.md | COMP-001 | 1.0 | CLEAN | None |
| 13 | COMP-002_VAT_Act_Compliance_Checklist.md | COMP-002 | 1.0 | CLEAN | None |
| 14 | COMP-003_Audit_Trail_Configuration_Guide.md | COMP-003 | 1.0 | CLEAN | None |
| 15 | FND-001_System_Architecture_Document.md | FND-001 | **2.0** | **REVISED** | Already updated for 3-tier strategy |
| 16 | FND-002_Security_Architecture_Guide.md | FND-002 | 1.0 | CLEAN | None |
| 17 | FND-003_Development_Environment_Setup.md | FND-003 | 1.0 | CLEAN | None |
| 18 | FND-004_Infrastructure_Architecture.md | FND-004 | 1.0 | CLEAN | None |
| 19 | FND-005_Performance_Optimization_Guide.md | FND-005 | 1.0 | CLEAN | None |
| 20 | FND-006_Data_Migration_Strategy.md | FND-006 | 1.0 | REVIEW | No deprecated refs in header; verify full document for migration script references |
| 21 | FND-007_Project_Management_Agile_Workflow.md | FND-007 | 1.0 | CLEAN | None |
| 22 | FND-008_Code_Review_QA_Standards.md | FND-008 | 1.0 | CLEAN | None |
| 23 | MIG-001_Master_Data_Import_Templates.md | MIG-001 | 1.0 | **REVISED** | Has v2.0 note (line 20) on field mappings and OCA modules |
| 24 | MIG-002_Historical_Data_Migration_Procedures.md | MIG-002 | 1.0 | CLEAN | None |
| 25 | MIG-003_Data_Validation_Rules_Document.md | MIG-003 | 1.0 | CLEAN | None |
| 26 | MIG-004_Cutover_Procedures_Document.md | MIG-004 | 1.0 | CLEAN | None |

---

### 4.4 Phase 2 — Core Module Development (8 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 27 | MOD-001_LC_Management_Technical_Specification.md | MOD-001 | 1.0 | CLEAN | Retained custom module — no changes needed |
| 28 | MOD-002_Landing_Cost_Calculator_Technical_Specification.md | MOD-002 | 1.0 | CLEAN | Retained custom module — no changes needed |
| 29 | MOD-003_Credit_Control_Workflow_Technical_Specification.md | MOD-003 | **2.0** | **REVISED** | Complete rewrite to OCA config guide; verify code examples in Sections 9.2-9.5 use `sd_credit_control_ext` naming (acceptable as extension module name) |
| 30 | MOD-004_Bangladesh_VAT_AIT_Compliance_Technical_Specification.md | MOD-004 | 1.0 | CLEAN | Retained custom module — no changes needed |
| 31 | MOD-005_Mobile_Sales_Application_Technical_Specification.md | MOD-005 | 1.0 | CLEAN | Retained custom module — no changes needed |
| 32 | MOD-006_Sales_Module_Customizations.md | MOD-006 | 1.0 | CLEAN | Uses correct `credit_limit` field naming; no deprecated refs |
| 33 | MOD-007_Purchase_Module_Customizations.md | MOD-007 | 1.0 | **REVISED** | Line 114: dependency updated with v2.0 comment; Line 1720: manifest updated |
| 34 | MOD-008_Inventory_Module_Customizations.md | MOD-008 | 1.0 | CLEAN | Uses correct `expiry_alert_level` naming; no deprecated `sd_expiry_alert` |

---

### 4.5 Phase 3 — Configuration & Standards (22 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 35 | CFG-001_Odoo_Configuration_Templates.md | CFG-001 | 1.0 | CLEAN | None |
| 36 | CFG-002_Bangladesh_Chart_of_Accounts_XML.md | CFG-002 | 1.0 | CLEAN | None |
| 37 | CFG-003_User_Permissions_Matrix.md | CFG-003 | 1.0 | **REVISED** | Has v2.0 note (line 11); OCA security groups mapped |
| 38 | CFG-004_System_Parameters_Configuration_Guide.md | CFG-004 | 1.0 | **NEEDS FIX** | Lines 318-344, 794, 814: `sd.credit.limit.*` and `sd.credit.approval.*` parameter keys reference deprecated models. These are `ir.config_parameter` keys that need v2.0 annotation explaining they map to OCA module configuration |
| 39 | DB-001_Complete_Database_Schema_Design.md | DB-001 | 1.0 | **NEEDS FIX** | Line ~50: Module scope list says "LC Management, Landing Cost, Credit Control, Bangladesh VAT compliance" — missing "Mobile Sales" and "Reports". Credit Control should note it's now OCA-provided |
| 40 | DB-002_Data_Dictionary.md | DB-002 | 1.0 | **REVISED** | Has v2.0 notes (lines 15, 399, 1784, 1793, 1861) |
| 41 | DEV-001_Python_Coding_Standards.md | DEV-001 | 1.0 | CLEAN | Lines 200, 229, 236-238: `sd_lc_management` used as import/naming example — (C) historical context, valid |
| 42 | DEV-002_JavaScript_OWL_Coding_Standards.md | DEV-002 | 1.0 | CLEAN | Lines 216, 419, 575, 623, 707-728: `sd_lc_management` used as component examples — (C) historical context, valid |
| 43 | DEV-003_Database_Design_Naming_Standards.md | DEV-003 | 1.0 | CLEAN | Line 679: `sd_lc_management` field naming example — (C) historical context, valid |
| 44 | DEV-004_Git_Workflow_Branching_Strategy.md | DEV-004 | 1.0 | CLEAN | None |
| 45 | DEV-005_API_Design_Documentation_Standards.md | DEV-005 | 1.0 | CLEAN | None |
| 46 | DEV-006_UIUX_Design_Standards_Guidelines.md | DEV-006 | 1.0 | CLEAN | Lines 500-510: `sd_lc_management` icon path example — (C) historical context, valid |
| 47 | DEV-007_Testing_Standards_Methodologies.md | DEV-007 | 1.0 | CLEAN | Multiple lines: `sd_lc_management`, `sd_landing_cost` in test examples — (C) historical context, valid |
| 48 | DEV-008_Documentation_Standards_Templates.md | DEV-008 | 1.0 | CLEAN | None |
| 49 | ODOO-001_Product_Categories_Initial_Data.md | ODOO-001 | 1.0 | CLEAN | None |
| 50 | ODOO-002_Unit_of_Measures_Configuration.md | ODOO-002 | 1.0 | CLEAN | None |
| 51 | ODOO-003_Payment_Terms_Configuration.md | ODOO-003 | 1.0 | CLEAN | None |
| 52 | ODOO-004_Tax_Configuration_VAT_AIT_Rates.md | ODOO-004 | 1.0 | CLEAN | None |
| 53 | ODOO-005_Warehouse_Locations_Setup.md | ODOO-005 | 1.0 | CLEAN | None |
| 54 | ODOO-006_Sequence_Number_Configuration.md | ODOO-006 | 1.0 | **NEEDS FIX** | Line 475: `sd.credit.approval` sequence code references a deprecated model. Update to reference OCA `tier.review` or annotate as migration-only |
| 55 | ODOO-007_Email_Templates_Configuration.md | ODOO-007 | 1.0 | **NEEDS FIX** | Line 376: `sd.credit.approval` model reference in email template action button. Update to reference OCA `credit.control.line` or annotate |
| 56 | DEV-001_Python_Coding_Standards.md | — | — | — | (Duplicate entry; see #41) |

---

### 4.6 Phase 4 — Testing & QA (8 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 57 | TEST-001_Master_Test_Plan.md | TEST-001 | 1.0 | **NEEDS FIX** | **Line 54: States "15 custom modules + 10 core Odoo modules" — must be corrected to "5 custom modules + 46 OCA modules + 8 marketplace modules + Odoo 19 CE core modules"** |
| 58 | TEST-002_Unit_Test_Cases.md | TEST-002 | 1.0 | **REVISED** | Has v2.0 note (line 14); coverage targets updated |
| 59 | TEST-003_Integration_Test_Scenarios.md | TEST-003 | 1.0 | CLEAN | No deprecated references found |
| 60 | TEST-004_UAT_Plan_and_Scripts.md | TEST-004 | 1.0 | CLEAN | No deprecated references found |
| 61 | TEST-005_Performance_Testing_Plan.md | TEST-005 | 1.0 | CLEAN | No deprecated references found |
| 62 | TEST-006_Security_Testing_Plan.md | TEST-006 | 1.0 | CLEAN | No deprecated references found |
| 63 | TEST-007_Regression_Testing_Plan.md | TEST-007 | 1.0 | CLEAN | No deprecated references found |
| 64 | TEST-008_Test_Data_Management_Plan.md | TEST-008 | 1.0 | CLEAN | No deprecated references found |

---

### 4.7 Phase 5 — Deployment & DevOps (5 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 65 | CICD-001_Pipeline_Configuration_Guide.md | CICD-001 | 1.0 | **REVISED** | Has v2.0 note; pipeline modules updated |
| 66 | CICD-002_Docker_Kubernetes_Deployment_Guide.md | CICD-002 | 1.0.0 | **REVISED** | Has v2.0 note; Dockerfile COPY commands updated |
| 67 | DEPLOY-001_Deployment_Runbook.md | DEPLOY-001 | 1.0 | **REVISED** | Has v2.0 note; all 6 deprecated occurrences replaced |
| 68 | DEPLOY-002_Infrastructure_as_Code.md | DEPLOY-002 | 1.0 | CLEAN | No deprecated references found |
| 69 | DEPLOY-003_Database_Migration_Upgrade_Guide.md | DEPLOY-003 | 1.0 | **REVISED** | Has v2.0 note; bash variables updated |
| 70 | DEPLOY-004_Backup_Disaster_Recovery_Plan.md | DEPLOY-004 | 1.0 | CLEAN | No deprecated references found |
| 71 | DEPLOY-005_Monitoring_Alerting_Setup_Guide.md | DEPLOY-005 | 1.0 | CLEAN | No deprecated references found |

---

### 4.8 Phase 6 — Training, User Docs & Operations (6 files)

| # | File Name | Doc ID | Current Version | Status | Known Issues |
|---|-----------|--------|----------------|--------|--------------|
| 72 | OPS-001_Operations_Maintenance_Guide.md | OPS-001 | 1.0 | CLEAN | No deprecated references found |
| 73 | TRAIN-001_Training_Presentation_Slides.md | TRAIN-001 | 1.0 | **REVISED** | Has v2.0 note for trainers on OCA module references |
| 74 | TRAIN-002_Video_Training_Scripts.md | TRAIN-002 | 1.0 | **REVISED** | Has v2.0 note for video producers on OCA modules |
| 75 | USER-001_End_User_Manual_Complete_Guide.md | USER-001 | 1.0 | CLEAN | No deprecated references found |
| 76 | USER-002_Administrator_Manual.md | USER-002 | 1.0 | **REVISED** | Has v2.0 note in module overview section |
| 77 | USER-003_Quick_Reference_Guides.md | USER-003 | 1.0 | CLEAN | No deprecated references found |

---

### 4.9 Status Summary

| Status | Count | % |
|--------|-------|---|
| **REVISED** (already has v2.0 notes) | 14 | 18% |
| **NEEDS FIX** (confirmed deprecated active references) | 5 | 7% |
| **REVIEW** (may need minor additions) | 3 | 4% |
| **CLEAN** (no issues found) | 55 | 71% |
| **Total** | **77** | 100% |

---

## 5. AUDIT CHECKLIST (Per-Document)

For **every** document, perform these checks in order:

### Check 1: Deprecated Module Name References

Search for these exact strings. If found in active (non-historical) context, flag for revision:

```
sd_credit_control
sd_approval_workflow
sd_expiry_alert
```

**Exemptions:** References inside v2.0 update notes, changelog entries, migration appendices, or comparison tables (v1.0 vs v2.0) are acceptable.

### Check 2: Deprecated Model Name References

Search for these Odoo model names:

```
sd.credit.limit
sd.credit.approval
sd.credit.exposure
sd.expiry.alert
sd.approval.request
```

If found in active XML, Python, or configuration context (not historical), flag for revision.

### Check 3: Wrong Module Counts

Search for these patterns (case-insensitive):

```
7 custom module
8 custom module
11 custom module
15 custom module
7 modules
8 modules
11 modules
15 modules
```

Correct count is **5 custom modules** (+ 46 OCA + 8 marketplace).

### Check 4: Stale Dependency Lists

Check any `__manifest__.py` snippets, dependency tables, or `depends` lists for:
- `sd_credit_control` in depends → replace with `account_credit_control, partner_credit_limit`
- `sd_approval_workflow` in depends → replace with `base_tier_validation`
- `sd_expiry_alert` in depends → replace with `product_expiry` (or remove if native)

### Check 5: Missing OCA Module Context

For documents that describe credit control, approval workflows, or expiry tracking functionality:
- Verify they reference the OCA module names, not custom module names
- Verify they point to `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0

### Check 6: Security Group References

Search for these deprecated security group patterns:

```
sd_credit_control.group_credit_control
sd_approval_workflow.group_approval
sd_expiry_alert.group_expiry
group_sd_credit
```

Replace with OCA equivalents:
- `account_credit_control.group_credit_control_user`
- `account_credit_control.group_credit_control_manager`
- (Approval groups use `base_tier_validation` tier definitions, not security groups)

### Check 7: General Quality

- Is the document version header present and accurate?
- Is the document status (Draft/Final) appropriate?
- Are cross-references to other documents correct?
- Are code examples syntactically valid for Odoo 19?

---

## 6. KNOWN ISSUES (Pre-Identified)

These are confirmed issues found during the audit exploration. Fix these first as they are guaranteed to need revision.

### 6.1 CRITICAL — TEST-001_Master_Test_Plan.md

**Path:** `project_implementation_document/Phase_4/TEST-001_Master_Test_Plan.md`
**Line:** 54
**Current Text:** "15 custom modules + 10 core Odoo modules"
**Required Fix:** Change to "5 custom modules + 46 OCA community modules + 8 marketplace modules + Odoo 19 CE core modules"
**Also:** Add a v2.0 update note at the top of the document explaining the 3-tier module strategy.

### 6.2 HIGH — CFG-004_System_Parameters_Configuration_Guide.md

**Path:** `project_implementation_document/Phase_3/CFG-004_System_Parameters_Configuration_Guide.md`
**Lines:** 318, 324, 330, 338, 344, 794, 814
**Issue:** Contains `ir.config_parameter` keys using `sd.credit.limit.*` and `sd.credit.approval.*` prefixes that reference deprecated models.
**Required Fix:** Add a v2.0 annotation block before the credit-related parameter section explaining:
- These parameter keys are retained for backward compatibility
- In v2.0, credit control is managed by OCA `account_credit_control` + `partner_credit_limit`
- Approval workflows use OCA `base_tier_validation`
- New installations should use OCA module configuration instead of these parameters

### 6.3 HIGH — ODOO-006_Sequence_Number_Configuration.md

**Path:** `project_implementation_document/Phase_3/ODOO-006_Sequence_Number_Configuration.md`
**Line:** 475
**Issue:** Sequence code `sd.credit.approval` references a deprecated model.
**Required Fix:** Either:
- (a) Replace with OCA equivalent sequence (if OCA `base_tier_validation` uses sequences), OR
- (b) Annotate with a v2.0 note explaining: "This sequence is retained for data migration reference. In v2.0, credit approvals use OCA `base_tier_validation` which manages its own approval sequences via `tier.review` model."

### 6.4 HIGH — ODOO-007_Email_Templates_Configuration.md

**Path:** `project_implementation_document/Phase_3/ODOO-007_Email_Templates_Configuration.md`
**Line:** 376
**Issue:** Email template action button references `sd.credit.approval` model.
**Required Fix:** Either:
- (a) Replace with OCA `credit.control.line` model reference (for credit follow-up emails), OR
- (b) Annotate with a v2.0 note explaining: "This template is retained for reference. In v2.0, credit control emails are managed by OCA `account_credit_control` module's built-in email templates."

### 6.5 MEDIUM — DB-001_Complete_Database_Schema_Design.md

**Path:** `project_implementation_document/Phase_3/DB-001_Complete_Database_Schema_Design.md`
**Line:** ~50
**Issue:** Module scope list says "LC Management, Landing Cost, Credit Control, Bangladesh VAT compliance" — missing "Mobile Sales" and "Reports". Also, "Credit Control" is now OCA-provided, not custom.
**Required Fix:**
- Update the module scope list to: "LC Management, Landing Cost, Bangladesh VAT, Mobile Sales, Reports (5 Tier 3 custom modules)"
- Add v2.0 note: "Credit Control database objects are managed by OCA `account_credit_control` + `partner_credit_limit` modules."
- Search the full document for any `sd_credit_control` table/model references and annotate them.

### 6.6 LOW — Root Audit Reports

**Path:** `project_implementation_document/AUDIT_REPORT_Implementation_Documents.md`
**Issue:** Correctly states "5 custom modules" but could benefit from a v2.0 context note.
**Required Fix:** Optional — add a brief v2.0 note at the top.

**Path:** `project_implementation_document/COMPREHENSIVE_AUDIT_REPORT.md`
**Issue:** Doesn't explicitly clarify v2.0 module architecture.
**Required Fix:** Optional — add a brief v2.0 note at the top.

---

## 7. SEARCH PATTERNS & REPLACEMENT RULES

### 7.1 Global Search Patterns

Run these searches across ALL `.md` files in `project_implementation_document/`:

| # | Search Pattern (regex) | What It Finds | Expected Action |
|---|----------------------|---------------|-----------------|
| 1 | `sd_credit_control` | Deprecated custom module name | Replace with OCA module names or annotate |
| 2 | `sd_approval_workflow` | Deprecated custom module name | Replace with `base_tier_validation` or annotate |
| 3 | `sd_expiry_alert` | Deprecated custom module name | Replace with `product_expiry` or annotate |
| 4 | `sd\.credit\.limit` | Deprecated Odoo model name | Replace with `res.partner` (credit_limit field) or annotate |
| 5 | `sd\.credit\.approval` | Deprecated Odoo model name | Replace with `tier.review` or annotate |
| 6 | `sd\.credit\.exposure` | Deprecated Odoo model name | Replace with `credit.control.line` or annotate |
| 7 | `sd\.expiry\.alert` | Deprecated Odoo model name | Replace with `stock.lot` (expiration fields) or annotate |
| 8 | `sd\.approval\.request` | Deprecated Odoo model name | Replace with `tier.review` or annotate |
| 9 | `\b(7\|8\|11\|15)\s+[Cc]ustom\s+[Mm]odule` | Wrong module counts | Correct to "5 custom modules" |
| 10 | `group_sd_credit` | Deprecated security group | Replace with OCA group name |
| 11 | `group_sd_approval` | Deprecated security group | Replace with OCA group name |

### 7.2 Context-Sensitive Replacement Rules

**DO replace** when the reference is:
- In a dependency list, manifest, or import statement
- In an active XML record, view, or security rule
- In a deployment command, Docker COPY, or CI/CD pipeline
- In a module count statement, scope definition, or project overview
- In a test target or coverage metric

**DO NOT replace** when the reference is:
- Inside a v2.0 update note (already annotated)
- In a changelog or version history table
- In a migration/cutover procedure (historical reference is needed)
- In a v1.0 vs v2.0 comparison table
- In code examples for retained custom modules (sd_lc_management, etc.)

**When in doubt:** Add an annotation rather than deleting. Use this format:

```
> **v2.0 Note:** [Explanation of what changed and why]
```

---

## 8. REVISION RULES & STANDARDS

### 8.1 Standard v2.0 Update Note Format

Add this blockquote near the top of the document (after the Document Control table, before Section 1):

```markdown
> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy.
> Custom `sd_credit_control` replaced by OCA `account_credit_control` + `partner_credit_limit`;
> `sd_approval_workflow` replaced by OCA `base_tier_validation`;
> `sd_expiry_alert` replaced by native Odoo 19 `product_expiry`.
> See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for full module catalog.
```

**Variations:**
- If the document only touches ONE of the three deprecated modules, include only the relevant replacement line.
- If the document is completely clean (no deprecated refs) but would benefit from v2.0 context, use a shorter note:

```markdown
> **v2.0 Note:** This document aligns with the v2.0 3-tier module strategy
> (5 custom + 46 OCA + 8 marketplace modules).
> See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.
```

### 8.2 When to Add a Full v2.0 Note vs Skip

| Document Type | When to Add Full Note | When to Skip |
|---------------|----------------------|--------------|
| Module specs (MOD-xxx) | If the module is affected by v2.0 changes | If it's a retained custom module with no deprecated refs |
| Configuration (CFG-xxx, ODOO-xxx) | If it contains deprecated model/group references | If it only configures core Odoo features |
| Testing (TEST-xxx) | If it references deprecated modules or wrong counts | If test scenarios are module-agnostic |
| Deployment (DEPLOY-xxx, CICD-xxx) | If deployment commands reference deprecated modules | If it's infrastructure-only (servers, networks) |
| Training (TRAIN-xxx, USER-xxx) | If it instructs users about credit control or approvals | If it covers generic Odoo usage |
| Standards (DEV-xxx) | Generally skip (coding standards are module-agnostic) | Unless they contain deprecated module examples |
| Compliance (COMP-xxx) | Generally skip (regulatory docs are module-agnostic) | Unless they reference specific module names |
| Migration (MIG-xxx) | If migration scripts reference deprecated tables | If they handle generic data import |

### 8.3 Version Bumping Rules

- If you add a v2.0 update note, **do NOT change the document version number** (keep it at 1.0). The v2.0 note is an addendum, not a full revision.
- If you perform a **complete rewrite** of a document (like MOD-003 was rewritten), change the version to 2.0.
- If the document already says Version 2.0 (like FND-001), leave it as-is.

### 8.4 Handling Code Examples

- **Python `__manifest__.py` depends lists:** Replace deprecated module names directly.
- **XML security rules, views, actions:** Replace deprecated `ref=` attributes directly.
- **Python import statements:** Replace deprecated module imports directly.
- **Configuration parameter keys (`ir.config_parameter`):** Do NOT rename the keys (would break existing databases). Instead, annotate with a v2.0 note explaining the keys are retained for compatibility.

---

## 9. EXECUTION STRATEGY

### Phase 1: Fix Known Issues (5 documents)

Process the pre-identified issues from Section 6 first. These have confirmed line numbers and exact fixes:

1. **TEST-001** — Fix module count (line 54) + add v2.0 note
2. **CFG-004** — Add v2.0 annotation block for credit parameter section
3. **ODOO-006** — Annotate deprecated sequence code (line 475)
4. **ODOO-007** — Annotate deprecated email template model (line 376)
5. **DB-001** — Update module scope list + add v2.0 note

### Phase 2: Verify Already-Revised Documents (14 documents)

Spot-check each REVISED document to confirm:
- v2.0 note is present and accurate
- No remaining active deprecated references were missed
- Replacement module names are correct

Documents: FND-001, MIG-001, MOD-003, MOD-007, CFG-003, DB-002, TEST-002, DEPLOY-001, DEPLOY-003, CICD-001, CICD-002, TRAIN-001, TRAIN-002, USER-002

### Phase 3: Full Scan of CLEAN Documents (55 documents)

Run the full search pattern list (Section 7.1) against each CLEAN document to confirm they truly have no issues. For each:
- If deprecated references found → fix them and add v2.0 note
- If no issues found → mark as verified, move on

### Phase 4: Review Documents (3 documents)

Read these documents fully and decide if they need a v2.0 context note:
- AUDIT_REPORT_Implementation_Documents.md
- COMPREHENSIVE_AUDIT_REPORT.md
- FND-006_Data_Migration_Strategy.md

### Phase 5: Final Verification

Run the verification searches from Section 10. Report results.

---

## 10. POST-REVISION VERIFICATION

After all revisions are complete, run these searches across the entire `project_implementation_document/` directory:

### Verification Search 1: No Active Deprecated Module References

```bash
# Should return ONLY results inside v2.0 notes, changelogs, migration sections, or comparison tables
grep -rn "sd_credit_control" project_implementation_document/ --include="*.md"
grep -rn "sd_approval_workflow" project_implementation_document/ --include="*.md"
grep -rn "sd_expiry_alert" project_implementation_document/ --include="*.md"
```

**Expected:** All matches are in historical/annotated context. Zero active references.

### Verification Search 2: No Wrong Module Counts

```bash
grep -rn -E "\b(7|8|11|15)\s+[Cc]ustom\s+[Mm]odule" project_implementation_document/ --include="*.md"
```

**Expected:** Zero matches (or only in historical comparison context).

### Verification Search 3: No Active Deprecated Model Names

```bash
grep -rn "sd\.credit\.limit\b" project_implementation_document/ --include="*.md"
grep -rn "sd\.credit\.approval\b" project_implementation_document/ --include="*.md"
grep -rn "sd\.expiry\.alert\b" project_implementation_document/ --include="*.md"
```

**Expected:** All matches are annotated with v2.0 notes or in migration/compatibility context.

### Verification Search 4: v2.0 Notes Present Where Needed

```bash
grep -rn "v2.0 Update\|v2.0 Note" project_implementation_document/ --include="*.md"
```

**Expected:** At least 19 matches (14 existing + 5 new from Phase 1 fixes).

### Final Report Template

After verification, produce a summary:

```
## Revision Completion Report

| Metric | Count |
|--------|-------|
| Total documents audited | 77 |
| Documents revised (new in this pass) | X |
| Documents verified (already revised) | 14 |
| Documents confirmed clean | X |
| Remaining active deprecated refs | 0 |
| Wrong module counts remaining | 0 |
```

---

## APPENDIX A: FILE PATH QUICK REFERENCE

All paths relative to `project_implementation_document/`:

```
project_implementation_document/
├── AUDIT_REPORT_Implementation_Documents.md
├── COMPREHENSIVE_AUDIT_REPORT.md
├── MISSING_DOCUMENTS_LIST.md
├── MISSING_DOCUMENTS_SEQUENTIAL_LIST.md
├── AI_AGENT_AUDIT_AND_REVISION_PROMPT.md          ← THIS FILE
├── Phase_0/
│   ├── INT-001_E-Commerce_Platform_Integration_Specification.md
│   ├── INT-002_Payment_Gateway_Integration_Specification.md
│   ├── INT-003_Bangladesh_Bank_Exchange_Rate_API_Integration.md
│   ├── INT-004_SMS_Gateway_Integration_Specification.md
│   ├── MOD-009_Manufacturing_Module_Technical_Specification.md
│   ├── MOD-010_E-Commerce_Module_Technical_Specification.md
│   └── MOD-011_HR_Module_Customizations_Technical_Specification.md
├── Phase_1/
│   ├── COMP-001_Bangladesh_Customs_Regulations_Reference_Guide.md
│   ├── COMP-002_VAT_Act_Compliance_Checklist.md
│   ├── COMP-003_Audit_Trail_Configuration_Guide.md
│   ├── FND-001_System_Architecture_Document.md                    [REVISED]
│   ├── FND-002_Security_Architecture_Guide.md
│   ├── FND-003_Development_Environment_Setup.md
│   ├── FND-004_Infrastructure_Architecture.md
│   ├── FND-005_Performance_Optimization_Guide.md
│   ├── FND-006_Data_Migration_Strategy.md                         [REVIEW]
│   ├── FND-007_Project_Management_Agile_Workflow.md
│   ├── FND-008_Code_Review_QA_Standards.md
│   ├── MIG-001_Master_Data_Import_Templates.md                    [REVISED]
│   ├── MIG-002_Historical_Data_Migration_Procedures.md
│   ├── MIG-003_Data_Validation_Rules_Document.md
│   └── MIG-004_Cutover_Procedures_Document.md
├── Phase_2/
│   ├── MOD-001_LC_Management_Technical_Specification.md
│   ├── MOD-002_Landing_Cost_Calculator_Technical_Specification.md
│   ├── MOD-003_Credit_Control_Workflow_Technical_Specification.md  [REVISED v2.0]
│   ├── MOD-004_Bangladesh_VAT_AIT_Compliance_Technical_Specification.md
│   ├── MOD-005_Mobile_Sales_Application_Technical_Specification.md
│   ├── MOD-006_Sales_Module_Customizations.md
│   ├── MOD-007_Purchase_Module_Customizations.md                   [REVISED]
│   └── MOD-008_Inventory_Module_Customizations.md
├── Phase_3/
│   ├── CFG-001_Odoo_Configuration_Templates.md
│   ├── CFG-002_Bangladesh_Chart_of_Accounts_XML.md
│   ├── CFG-003_User_Permissions_Matrix.md                          [REVISED]
│   ├── CFG-004_System_Parameters_Configuration_Guide.md            [NEEDS FIX]
│   ├── DB-001_Complete_Database_Schema_Design.md                   [NEEDS FIX]
│   ├── DB-002_Data_Dictionary.md                                   [REVISED]
│   ├── DEV-001_Python_Coding_Standards.md
│   ├── DEV-002_JavaScript_OWL_Coding_Standards.md
│   ├── DEV-003_Database_Design_Naming_Standards.md
│   ├── DEV-004_Git_Workflow_Branching_Strategy.md
│   ├── DEV-005_API_Design_Documentation_Standards.md
│   ├── DEV-006_UIUX_Design_Standards_Guidelines.md
│   ├── DEV-007_Testing_Standards_Methodologies.md
│   ├── DEV-008_Documentation_Standards_Templates.md
│   ├── ODOO-001_Product_Categories_Initial_Data.md
│   ├── ODOO-002_Unit_of_Measures_Configuration.md
│   ├── ODOO-003_Payment_Terms_Configuration.md
│   ├── ODOO-004_Tax_Configuration_VAT_AIT_Rates.md
│   ├── ODOO-005_Warehouse_Locations_Setup.md
│   ├── ODOO-006_Sequence_Number_Configuration.md                   [NEEDS FIX]
│   └── ODOO-007_Email_Templates_Configuration.md                   [NEEDS FIX]
├── Phase_4/
│   ├── TEST-001_Master_Test_Plan.md                                [NEEDS FIX]
│   ├── TEST-002_Unit_Test_Cases.md                                 [REVISED]
│   ├── TEST-003_Integration_Test_Scenarios.md
│   ├── TEST-004_UAT_Plan_and_Scripts.md
│   ├── TEST-005_Performance_Testing_Plan.md
│   ├── TEST-006_Security_Testing_Plan.md
│   ├── TEST-007_Regression_Testing_Plan.md
│   └── TEST-008_Test_Data_Management_Plan.md
├── Phase_5/
│   ├── CICD-001_Pipeline_Configuration_Guide.md                    [REVISED]
│   ├── CICD-002_Docker_Kubernetes_Deployment_Guide.md              [REVISED]
│   ├── DEPLOY-001_Deployment_Runbook.md                            [REVISED]
│   ├── DEPLOY-002_Infrastructure_as_Code.md
│   ├── DEPLOY-003_Database_Migration_Upgrade_Guide.md              [REVISED]
│   ├── DEPLOY-004_Backup_Disaster_Recovery_Plan.md
│   └── DEPLOY-005_Monitoring_Alerting_Setup_Guide.md
└── Phase_6/
    ├── OPS-001_Operations_Maintenance_Guide.md
    ├── TRAIN-001_Training_Presentation_Slides.md                   [REVISED]
    ├── TRAIN-002_Video_Training_Scripts.md                         [REVISED]
    ├── USER-001_End_User_Manual_Complete_Guide.md
    ├── USER-002_Administrator_Manual.md                            [REVISED]
    └── USER-003_Quick_Reference_Guides.md
```

---

## APPENDIX B: OCA MODULE INSTALLATION ORDER (from Technology Stack v2.0 Appendix E)

For reference when updating deployment and configuration documents:

| Phase | Modules | Dependencies |
|-------|---------|-------------|
| 1 | Odoo CE core (sale, purchase, stock, account, mrp, hr) | Base |
| 2 | base_tier_validation, queue_job, connector, base_rest | base |
| 3 | web_responsive, web_advanced_search, web_dialog_size | web |
| 4 | account_financial_report, mis_builder, account_reconciliation_widget | account |
| 5 | account_credit_control, partner_credit_limit, sale_tier_validation, purchase_tier_validation | account, base_tier_validation |
| 6 | sale_order_type, sale_order_line_sequence, purchase_discount | sale, purchase |
| 7 | stock_barcodes, stock_barcodes_gs1, stock_picking_batch_extended | stock |
| 8 | report_xlsx, report_xlsx_helper | base |
| 9 | auditlog, date_range, dms, password_security | base |
| 10 | om_account_accountant, OpenHRMS suite, backend_theme_v19 | account, hr |
| 11 | sd_lc_management, sd_landing_cost, sd_bangladesh_vat, sd_mobile_sales, sd_reports | All above |

---

## APPENDIX C: GLOSSARY

| Term | Definition |
|------|-----------|
| **OCA** | Odoo Community Association — non-profit maintaining 250+ open-source module repositories |
| **Tier 1** | Odoo 19 CE Core modules (native, included with Odoo) |
| **Tier 2A** | OCA Community Modules (free, AGPL-3/LGPL-3 licensed) |
| **Tier 2B** | Free Marketplace Modules (from partners like Cybrosys, Odoo Mates) |
| **Tier 3** | Custom Development modules (proprietary, built by Unisoft) |
| **BRD** | Business Requirements Document |
| **URD** | User Requirements Document |
| **RFP** | Request for Proposal |
| **FEFO** | First Expiry First Out (inventory management strategy) |
| **HS Code** | Harmonized System code (customs classification) |
| **NBR** | National Board of Revenue (Bangladesh tax authority) |
| **BDT** | Bangladeshi Taka (currency) |
| **Mushak** | Bangladesh VAT form series |
| **LC** | Letter of Credit (trade finance instrument) |
| **PWA** | Progressive Web App |

---

**END OF AI AGENT PROMPT**
