# Phase 8: Credit Control — OCA Module Integration & Configuration
## Smart Distribution ERP Implementation Roadmap

> **v2.0 Update (March 01, 2026):** This document has been completely rewritten. The original v1.0 specified a custom `sd_credit_control` module. Under the v2.0 3-tier module strategy, credit control is now provided by **OCA community modules** (`account_credit_control` + `partner_credit_limit`), eliminating the need for custom development. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for the authoritative module catalog.

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-009 |
| **Version** | 2.0 |
| **Phase Number** | Phase 8 |
| **Phase Duration** | Week 14 - Week 15 (1.5 weeks — reduced from 2 weeks in v1.0) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Revised Date** | 2026-03-01 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Developer 2 |
| **v1.0 → v2.0 Change** | Replaced custom `sd_credit_control` module with OCA `account_credit_control` + `partner_credit_limit` |

---

## 1. Phase Overview

### 1.1 Approach Change Summary

| Aspect | v1.0 (Old) | v2.0 (Current) |
|--------|-----------|----------------|
| **Implementation** | Custom `sd_credit_control` module (~2,000 lines Python) | OCA module installation + configuration |
| **Credit Limits** | Custom `sd.credit.limit` model | OCA `partner_credit_limit` (extends `res.partner`) |
| **Credit Policies** | Custom workflow | OCA `account_credit_control` policies + follow-up levels |
| **Approval Workflow** | Custom `sd.credit.approval` model | OCA `base_tier_validation` framework |
| **Aging Reports** | Custom aging computation | OCA `account_financial_report` (Aged Receivable/Payable) |
| **Development Effort** | ~2 weeks custom coding | ~1.5 weeks install + configure + test |
| **Maintenance** | Internal team | OCA community + internal configuration |

### 1.2 Phase Objectives (v2.0)

| # | Objective | Priority | OCA Module |
|---|-----------|----------|------------|
| 1 | Install and configure OCA credit control modules | Critical | account_credit_control, partner_credit_limit |
| 2 | Configure credit policies and follow-up levels | Critical | account_credit_control |
| 3 | Set up partner credit limits for existing customers | Critical | partner_credit_limit |
| 4 | Configure approval workflow for credit exceptions | High | base_tier_validation |
| 5 | Integrate credit checks with Sales Order confirmation | High | Native Odoo + OCA |
| 6 | Configure aging reports (30/60/90 day) | High | account_financial_report |
| 7 | Set up automated payment reminder emails | Medium | account_credit_control |
| 8 | Test credit control flow end-to-end | Critical | All |
| 9 | Train users on credit control operations | Medium | — |

### 1.3 OCA Modules Required

| Module | OCA Repository | License | Purpose |
|--------|---------------|---------|---------|
| `account_credit_control` | OCA/credit-control | AGPL-3 | Credit control policies, follow-up levels, dunning letters |
| `partner_credit_limit` | OCA/credit-control | AGPL-3 | Per-partner credit limit enforcement on `res.partner` |
| `base_tier_validation` | OCA/server-ux | AGPL-3 | Multi-tier approval framework for credit exceptions |
| `account_financial_report` | OCA/account-financial-reporting | AGPL-3 | Aged Receivable/Payable reports (30/60/90 day) |

---

## 2. Milestone 1: OCA Module Installation

### 2.1 Installation Steps

```bash
# Ensure OCA repositories are cloned (should be done in Phase 0)
cd /opt/odoo19/oca_addons

# Verify credit-control repository exists
ls credit-control/account_credit_control/
ls credit-control/partner_credit_limit/

# Verify server-ux repository exists (for base_tier_validation)
ls server-ux/base_tier_validation/

# Verify account-financial-reporting repository exists
ls account-financial-reporting/account_financial_report/

# Install OCA module Python dependencies
pip3 install -r credit-control/requirements.txt 2>/dev/null || true
pip3 install -r server-ux/requirements.txt 2>/dev/null || true
pip3 install -r account-financial-reporting/requirements.txt 2>/dev/null || true

# Verify addons_path in odoo.conf includes OCA paths
grep addons_path /etc/odoo/odoo.conf
```

### 2.2 Module Installation via Odoo

```bash
# Install modules via CLI (recommended for production)
/opt/odoo19/odoo-bin -c /etc/odoo/odoo.conf -d smart_distribution \
    -i partner_credit_limit,account_credit_control,base_tier_validation,account_financial_report \
    --stop-after-init

# Verify installation
/opt/odoo19/odoo-bin -c /etc/odoo/odoo.conf -d smart_distribution \
    --stop-after-init -u account_credit_control
```

### 2.3 Post-Installation Verification

| Check | Expected Result | Method |
|-------|----------------|--------|
| `partner_credit_limit` installed | Module in Apps list, `res.partner` has `credit_limit` field | Settings → Apps → search |
| `account_credit_control` installed | Credit Control menu appears under Accounting | Accounting → Credit Control |
| `base_tier_validation` installed | Tier Validation menu appears | Settings → Technical → Tier Validations |
| `account_financial_report` installed | Financial reports available | Accounting → Reports → Financial Reports |

---

## 3. Milestone 2: Credit Policy Configuration

### 3.1 Configure Credit Control Policies

Navigate to: **Accounting → Configuration → Credit Control → Credit Control Policies**

Create the following policies for Smart Distribution:

| Policy Name | Description | Follow-up Levels |
|-------------|-------------|-----------------|
| **Standard Credit Policy** | Default for regular customers | 3 levels (reminder, warning, legal) |
| **VIP Credit Policy** | For high-value distributors | 4 levels (gentle reminder, follow-up, escalation, legal) |
| **Strict Credit Policy** | For new/risky customers | 2 levels (warning, immediate block) |

### 3.2 Follow-up Levels Configuration

**Standard Credit Policy — Follow-up Levels:**

| Level | Days Overdue | Action | Email Template | Responsible |
|-------|-------------|--------|---------------|-------------|
| Level 1 | 7 days | Email reminder | Payment Reminder — Friendly | Sales Team |
| Level 2 | 30 days | Email warning + manual call | Payment Warning — Formal | Credit Controller |
| Level 3 | 60 days | Email + legal notice | Payment Notice — Final | Finance Manager |

### 3.3 Partner Credit Limits Setup

Navigate to: **Contacts → [Customer] → Sales & Purchases tab → Credit Limit**

```
For each customer, configure:
├── Credit Limit (BDT amount)
├── Credit Control Policy (select from configured policies)
├── Use Partner Credit Limit: ✅ Enabled
└── Insurance Credit Limit (optional)
```

**Bulk Import via CSV:**

```csv
id,name,credit_limit,property_payment_term_id/id
partner_001,ABC Distributors,500000,account.account_payment_term_30days
partner_002,XYZ Traders,250000,account.account_payment_term_15days
partner_003,MNO Enterprise,1000000,account.account_payment_term_30days
```

---

## 4. Milestone 3: Sales Order Credit Check Integration

### 4.1 Credit Check on Sales Order Confirmation

The OCA `partner_credit_limit` module automatically checks credit limits when a Sales Order is confirmed. Configure the behavior:

Navigate to: **Settings → Accounting → Credit Limit**

| Setting | Value | Purpose |
|---------|-------|---------|
| Credit Limit Check | ✅ Enabled | Block SO confirmation when limit exceeded |
| Check on Draft SO | ☐ Disabled | Only check on confirmation |
| Warning vs Block | Block | Prevent confirmation (not just warn) |

### 4.2 Approval Workflow for Credit Exceptions

Configure `base_tier_validation` for credit exception approvals:

Navigate to: **Settings → Technical → Tier Validations → Tier Definitions**

Create a tier validation rule:

| Field | Value |
|-------|-------|
| **Model** | Sale Order (sale.order) |
| **Name** | Credit Limit Exception Approval |
| **Review Type** | Individual |
| **Reviewer** | Finance Manager group |
| **Definition Domain** | `[('credit_limit_exceeded', '=', True)]` |
| **Sequence** | 10 |
| **Approve Sequence** | 1 |

For multi-level approval (orders exceeding 2x credit limit):

| Level | Reviewer | Condition |
|-------|----------|-----------|
| Level 1 | Credit Controller | Credit exceeded by up to 50% |
| Level 2 | Finance Manager | Credit exceeded by 50-100% |
| Level 3 | CFO / Director | Credit exceeded by >100% |

---

## 5. Milestone 4: Aging Analysis & Reports

### 5.1 Aged Receivable Reports (OCA account_financial_report)

Navigate to: **Accounting → Reports → Partner Reports → Aged Partner Balance**

Configure for Smart Distribution:

| Parameter | Value |
|-----------|-------|
| Date | Current date |
| Aging Type | By due date |
| Periods | 30 days |
| Number of Periods | 4 (0-30, 31-60, 61-90, 90+) |
| Partner Filter | Receivable accounts |
| Show Move Line Details | ✅ |

### 5.2 Credit Control Reports

Navigate to: **Accounting → Reports → Credit Control → Credit Control Analysis**

This provides:
- Outstanding receivables by customer
- Credit utilization percentage
- Overdue aging buckets (30/60/90/90+)
- Payment history and trends

---

## 6. Milestone 5: Automated Payment Reminders

### 6.1 Credit Control Email Templates

The OCA `account_credit_control` module includes configurable email templates for each follow-up level.

Customize templates at: **Settings → Technical → Email Templates**

**Template: Payment Reminder — Friendly (Level 1)**
```
Subject: Payment Reminder — Invoice ${object.ref}
Body:
Dear ${object.partner_id.name},

This is a friendly reminder that the following invoice(s) are overdue:

${object.move_line_ids_summary}

Total outstanding: ${object.balance_due} BDT

Please arrange payment at your earliest convenience.

Best regards,
Smart Distribution Finance Team
```

### 6.2 Automated Credit Control Run

Navigate to: **Accounting → Credit Control → Run Credit Control**

Schedule: Configure as a **Scheduled Action** to run daily or weekly:

| Field | Value |
|-------|-------|
| **Action Name** | Run Credit Control |
| **Model** | Credit Control Run |
| **Interval** | 1 Week (or 1 Day for strict policies) |
| **Next Execution** | Monday 08:00 AM |

---

## 7. Milestone 6: Testing & Validation

### 7.1 Test Scenarios

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|----------------|
| 1 | Credit limit enforcement | Create SO exceeding customer credit limit → Confirm | SO blocked, approval request created |
| 2 | Credit approval workflow | Submit approval request → Finance Manager approves | SO confirmed after approval |
| 3 | Credit hold | Put customer on credit hold → Try to create SO | SO creation blocked with warning |
| 4 | Payment reminder | Run credit control on overdue invoices | Reminder emails sent per policy |
| 5 | Aged receivable report | Generate Aged Partner Balance | Correct aging buckets displayed |
| 6 | Credit limit update | Update partner credit limit | Future SOs use new limit |
| 7 | Multi-level approval | SO exceeds 2x credit limit | Escalated to Finance Manager/CFO |
| 8 | Partial payment | Customer pays partial amount → Re-check credit | Available credit updated |

### 7.2 Integration Test with Sales Module

| Integration Point | Test | Expected |
|-------------------|------|----------|
| SO → Credit Check | Confirm SO for customer at 95% utilization | Warning displayed |
| SO → Credit Block | Confirm SO for customer at 110% utilization | SO blocked |
| Invoice → Credit Update | Post invoice for customer | Receivable updated in credit status |
| Payment → Credit Release | Register payment | Available credit increases |

### 7.3 Test Coverage Targets

| Component | Target | Method |
|-----------|--------|--------|
| OCA module configuration | 100% | Manual verification checklist |
| Credit policy workflows | 100% | End-to-end test scenarios |
| Integration with Sales | 100% | Automated + manual tests |
| Email templates | 100% | Template rendering test |
| Reports accuracy | 95% | Cross-check with accounting data |

---

## 8. Milestone 7: User Training

### 8.1 Training Plan

| Role | Training Topics | Duration |
|------|----------------|----------|
| **Finance Manager** | Credit policy configuration, approval workflows, credit control reports | 2 hours |
| **Credit Controller** | Daily credit monitoring, customer hold/release, dunning letter management | 3 hours |
| **Sales Team** | Understanding credit status on customers, handling credit blocks, requesting exceptions | 1 hour |
| **System Admin** | Module configuration, scheduled actions, email template management | 2 hours |

---

## 9. Phase Completion Criteria

| Criteria | Target | Status |
|----------|--------|--------|
| OCA modules installed and configured | 4 modules | ☐ |
| Credit policies created | 3 policies | ☐ |
| Follow-up levels configured | 3-4 per policy | ☐ |
| Partner credit limits set | All active customers | ☐ |
| Approval workflow operational | Multi-level | ☐ |
| Aging reports verified | 30/60/90/90+ | ☐ |
| Automated reminders scheduled | Weekly run | ☐ |
| All test cases passed | 8/8 | ☐ |
| User training completed | 4 roles | ☐ |

---

## 10. Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| OCA module not compatible with Odoo 19 | Verify 19.0 branch exists before Phase 8 starts; maintain internal fork if needed |
| Credit limit field conflicts with custom fields | Audit existing `res.partner` customizations before installation |
| Email delivery issues | Test email configuration in staging before enabling automated reminders |
| Performance with large customer base | Index credit limit fields; schedule credit control runs during off-hours |

---

## 11. Module Dependency Chain

```text
partner_credit_limit
└── Depends on: base, account

account_credit_control
├── Depends on: base, account, mail
└── Works with: partner_credit_limit

base_tier_validation
└── Depends on: base
    └── Used by: Credit exception approval on sale.order

account_financial_report
└── Depends on: account
    └── Provides: Aged Receivable/Payable reports
```

---

## Appendix: Migration from Custom sd_credit_control (If Previously Deployed)

If the v1.0 custom `sd_credit_control` module was partially implemented during development, follow these steps to migrate:

| Step | Action | Command/Procedure |
|------|--------|-------------------|
| 1 | Export custom credit limit data | `SELECT partner_id, credit_limit FROM sd_credit_limit` |
| 2 | Uninstall sd_credit_control | Settings → Apps → sd_credit_control → Uninstall |
| 3 | Install OCA modules | See Section 2.2 above |
| 4 | Import credit limits to res.partner | Update `credit_limit` field on `res.partner` records |
| 5 | Verify data integrity | Compare exported data with imported limits |

---

**END OF PHASE 8 DOCUMENT (v2.0)**
