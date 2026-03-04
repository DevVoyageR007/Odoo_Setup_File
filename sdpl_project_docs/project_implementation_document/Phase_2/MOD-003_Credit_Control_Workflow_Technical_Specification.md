# OCA CREDIT CONTROL - CONFIGURATION & CUSTOMIZATION GUIDE
## Smart Distribution ERP Implementation
### MOD-003 | Phase 2: Module Technical Specifications

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | MOD-003 |
| Version | 2.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | March 01, 2026 |
| Priority | Critical |
| Supersedes | MOD-003 v1.0 (February 03, 2026) |

---

> **v2.0 CHANGE NOTE**
>
> This document replaces the original MOD-003 v1.0 "Credit Control Workflow Module - Technical Specification," which specified a fully custom `sd_credit_control` Odoo module (~4,500 lines of custom code covering credit limits, approval workflows, aging analysis, commitment tracking, and dunning).
>
> Under the v2.0 Technology Stack alignment, **all credit control functionality is now delivered by proven OCA (Odoo Community Association) modules** rather than custom development. This approach reduces implementation risk, lowers maintenance burden, and leverages community-tested code.
>
> **Key changes:**
> - Custom `sd_credit_control` module is **removed entirely**
> - `account_credit_control` (OCA/credit-control) replaces custom dunning and follow-up logic
> - `partner_credit_limit` (OCA/credit-control) replaces custom credit limit fields on `res.partner`
> - `base_tier_validation` (OCA/server-ux) replaces the custom multi-level approval workflow
> - `account_financial_report` (OCA/account-financial-reporting) replaces the custom aging report
> - This document is now a **Configuration & Customization Guide**, not a development specification
>
> Refer to the **Technology Stack v2.0 document** as the authoritative source for all module and version decisions.

---

## TABLE OF CONTENTS

1. [Overview](#1-overview)
2. [Module Installation](#2-module-installation)
3. [Configuration Guide](#3-configuration-guide)
4. [Sales Integration](#4-sales-integration)
5. [Approval Workflow](#5-approval-workflow)
6. [Reports](#6-reports)
7. [Email Templates](#7-email-templates)
8. [Security Groups](#8-security-groups)
9. [Customization Points](#9-customization-points)
10. [Data Migration](#10-data-migration)
11. [Testing](#11-testing)
12. [Completion Criteria](#12-completion-criteria)

---

## 1. OVERVIEW

### 1.1 Architecture Decision

The v1.0 specification proposed a monolithic custom module (`sd_credit_control`) covering credit limits, exposure calculation, multi-level approval, commitment tracking, aging analysis, and dunning letters. The v2.0 architecture replaces this with a composition of four OCA modules, each handling a focused domain:

| Business Requirement | v1.0 (Custom) | v2.0 (OCA) |
|---------------------|---------------|-------------|
| Credit limit per partner | `sd_credit_control` (res.partner extension) | `partner_credit_limit` |
| Credit policies & follow-up levels | Custom state machine and cron jobs | `account_credit_control` |
| Dunning letters | Custom email templates | `account_credit_control` (built-in) |
| Multi-level credit exception approval | Custom `credit.approval` model | `base_tier_validation` |
| Aged receivable/payable reports | Custom `credit.aging` SQL view | `account_financial_report` |
| SO credit check on confirmation | Custom `action_confirm()` override | `partner_credit_limit` (native check) |
| Commitment tracking | Custom `credit.commitment` model | Odoo Activities (`mail.activity`) |

### 1.2 Benefits of OCA Approach

| Benefit | Details |
|---------|---------|
| Reduced development effort | Configuration over custom code; estimated 70% reduction in dev hours |
| Community maintenance | Modules maintained by OCA with regular updates for each Odoo version |
| Proven stability | Battle-tested across hundreds of production deployments |
| Upgrade safety | OCA modules follow Odoo migration patterns; custom code requires manual porting |
| Extensibility | Clean extension points via inheritance when Smart Distribution needs customization |

### 1.3 Dependencies

| Module | OCA Repository | Odoo Version | Purpose |
|--------|---------------|-------------|---------|
| `account_credit_control` | OCA/credit-control | 17.0 / 18.0 | Credit policies, follow-up levels, dunning |
| `partner_credit_limit` | OCA/credit-control | 17.0 / 18.0 | Per-partner credit limits on `res.partner` |
| `base_tier_validation` | OCA/server-ux | 17.0 / 18.0 | Multi-tier approval framework |
| `account_financial_report` | OCA/account-financial-reporting | 17.0 / 18.0 | Aged receivable/payable reports |
| `sale` | Odoo core | 17.0 / 18.0 | Sales order management |
| `account` | Odoo core | 17.0 / 18.0 | Invoicing and accounting |
| `mail` | Odoo core | 17.0 / 18.0 | Email and activity framework |

---

## 2. MODULE INSTALLATION

### 2.1 Prerequisites

Before installing the OCA credit control modules, ensure:

1. Odoo 17.0 or 18.0 Community/Enterprise is installed and running
2. Python 3.10+ environment is active
3. PostgreSQL 15+ is the database backend
4. The `sale`, `account`, and `mail` core modules are already installed
5. Git is available on the server for cloning OCA repositories

### 2.2 Cloning OCA Repositories

```bash
# Navigate to your custom addons directory
cd /opt/odoo/custom-addons

# Clone the credit-control repository
git clone --branch 17.0 --depth 1 \
    https://github.com/OCA/credit-control.git

# Clone the server-ux repository (for base_tier_validation)
git clone --branch 17.0 --depth 1 \
    https://github.com/OCA/server-ux.git

# Clone the account-financial-reporting repository
git clone --branch 17.0 --depth 1 \
    https://github.com/OCA/account-financial-reporting.git
```

### 2.3 Updating Odoo Addons Path

Add the cloned directories to the Odoo configuration file:

```ini
# /etc/odoo/odoo.conf
[options]
addons_path = /opt/odoo/odoo/addons,
    /opt/odoo/custom-addons/credit-control,
    /opt/odoo/custom-addons/server-ux,
    /opt/odoo/custom-addons/account-financial-reporting,
    /opt/odoo/custom-addons/sd_customizations
```

### 2.4 Installing Modules

```bash
# Update the module list first
./odoo-bin -c /etc/odoo/odoo.conf -d smartdist_db --update base --stop-after-init

# Install all four OCA modules in one pass
./odoo-bin -c /etc/odoo/odoo.conf -d smartdist_db \
    -i partner_credit_limit,account_credit_control,base_tier_validation,account_financial_report \
    --stop-after-init
```

Alternatively, install via the Odoo UI: Apps > Update Apps List > search for each module > Install.

### 2.5 Dependency Resolution

Some OCA modules have their own dependencies that will be auto-installed. Key transitive dependencies include:

| Module | Auto-installed With |
|--------|-------------------|
| `base_tier_validation_formula` | Optional; install if you need formula-based approval routing |
| `account_credit_control_dunning_fees` | Optional; install if dunning fees are required |
| `date_range` | Required by `account_financial_report` |
| `report_xlsx` | Required by `account_financial_report` for Excel export |

---

## 3. CONFIGURATION GUIDE

### 3.1 Partner Credit Limits (`partner_credit_limit`)

Once installed, `partner_credit_limit` adds credit limit enforcement fields to `res.partner`.

**Configuration steps:**

1. Navigate to **Contacts > [Customer] > Sales & Purchases tab**
2. Set the **Credit Limit** field (in BDT for Smart Distribution)
3. Enable **Credit Limit Blocking** at the company level:
   - Settings > Accounting > check "Credit Limit on Partners"

**Bangladesh-specific credit tiers (recommended defaults):**

| Customer Category | Suggested Credit Limit (BDT) | Review Frequency |
|-------------------|------------------------------|------------------|
| New Customer | 50,000 | After 3 months |
| Regular (< 1 year) | 100,000 | Quarterly |
| Established (1-3 years) | 500,000 | Quarterly |
| Strategic (3+ years) | 1,000,000 | Semi-annually |
| Key Account | Per negotiation | Monthly |

**Bulk-setting credit limits via CSV import:**

1. Export current partners: Contacts > List view > Export (select `id`, `name`, `credit_limit`)
2. Edit the CSV with new credit limit values
3. Re-import: Contacts > Import Records > upload CSV

### 3.2 Credit Control Policies (`account_credit_control`)

Credit control policies define the follow-up sequence for overdue invoices.

**Creating a credit control policy:**

1. Navigate to **Accounting > Configuration > Credit Control > Credit Control Policies**
2. Click **Create** and define:
   - **Name**: e.g., "Smart Distribution Standard Policy"
   - **Account Type**: Receivable
   - **Follow-up Lines**: define escalation levels (see below)

**Recommended follow-up levels for Smart Distribution:**

| Level | Name | Delay (Days) | Channel | Action |
|-------|------|-------------|---------|--------|
| 1 | Friendly Reminder | 7 days overdue | Email | Automated email reminder |
| 2 | First Follow-up | 15 days overdue | Email + Letter | Formal follow-up email |
| 3 | Urgent Follow-up | 30 days overdue | Email + Phone | Email + manual call task |
| 4 | Final Notice | 45 days overdue | Email + Letter | Final notice before escalation |
| 5 | Collection Action | 60 days overdue | Manual | Escalate to management |

**Setting up each follow-up line:**

1. In the policy form, click **Add a line** under Credit Control Lines
2. For each level, configure:
   - **Level**: sequential number (1, 2, 3...)
   - **Due Days**: number of days past invoice due date
   - **Channel**: Email, Letter, or Manual
   - **Email Template**: select or create the dunning email template
   - **Custom Message**: optional per-level text

### 3.3 Payment Terms

Configure standard payment terms used by Smart Distribution:

| Payment Term | Description | Use Case |
|-------------|-------------|----------|
| Immediate Payment | Due on invoice date | COD customers |
| Net 15 | Due in 15 days | New customers |
| Net 30 | Due in 30 days | Regular customers |
| Net 45 | Due in 45 days | Established customers |
| Net 60 | Due in 60 days | Strategic accounts |

Navigate to **Accounting > Configuration > Payment Terms** to create or modify these.

### 3.4 Running Credit Control

The credit control process is executed periodically:

1. Navigate to **Accounting > Credit Control > Run Credit Control**
2. Select the **Policy** and **Date** (typically today)
3. Click **Generate Credit Lines**
4. Review the generated lines -- each line represents a partner/invoice that has reached a follow-up level
5. Send communications (email/letter) from the generated lines
6. Optionally, schedule a **cron job** for automated daily runs:
   - Settings > Technical > Automation > Scheduled Actions
   - Create: "Run Credit Control Daily" with model `credit.control.run`

---

## 4. SALES INTEGRATION

### 4.1 Credit Check on Sales Order Confirmation

The `partner_credit_limit` module provides automatic credit checking when a sales order is confirmed. The standard behavior:

1. Sales user creates a quotation and clicks **Confirm**
2. The system computes the partner's current receivable balance
3. If (receivable balance + SO amount) > partner credit limit, the confirmation is **blocked** with a warning
4. A user with the appropriate override permission can force-confirm the order

**Key configuration:**

- Ensure `credit_limit` is set on each partner (see Section 3.1)
- The check uses `partner.credit` (Odoo's built-in receivable field from `account`) plus the current SO amount
- COD orders (Immediate Payment term) naturally pass because they do not increase receivable exposure

### 4.2 Exposure Calculation

The OCA approach uses Odoo's native `res.partner.credit` field, which is computed from posted invoices with residual amounts. This covers:

| Component | Source | OCA Handling |
|-----------|--------|-------------|
| Outstanding invoices | `account.move` (posted, not fully paid) | `partner.credit` (built-in computed field) |
| Credit notes | `account.move` (credit notes) | Automatically netted in `partner.credit` |
| Pending SO value | `sale.order` (confirmed, not invoiced) | See Section 9.2 for optional extension |

**Note:** Odoo's standard `partner.credit` does NOT include undelivered/uninvoiced SO values. If Smart Distribution requires this (as specified in v1.0), a small extension module is needed. See Section 9.2.

### 4.3 COD Customer Handling

For customers on Cash on Delivery terms, credit checks are effectively bypassed because:

1. The payment term is "Immediate Payment" (due date = invoice date)
2. COD invoices are expected to be paid before or at delivery
3. These orders do not accumulate long-term receivable balances

No special configuration is needed beyond assigning the correct payment term to COD customers.

---

## 5. APPROVAL WORKFLOW

### 5.1 Overview: `base_tier_validation`

The `base_tier_validation` module from OCA/server-ux provides a generic, configurable multi-tier approval framework. Instead of the custom `credit.approval` model from v1.0, we configure tier validation rules on the `sale.order` model to require approval when credit limits are exceeded.

### 5.2 Installing Tier Validation on Sale Orders

A small glue module (`sd_sale_tier_validation`) is needed to register `sale.order` with the tier validation framework:

```python
# sd_sale_tier_validation/__manifest__.py
{
    "name": "Smart Distribution - Sale Order Tier Validation",
    "version": "17.0.1.0.0",
    "category": "Sales",
    "depends": ["sale", "base_tier_validation"],
    "data": [
        "data/tier_definition_data.xml",
    ],
    "license": "LGPL-3",
}
```

```python
# sd_sale_tier_validation/models/sale_order.py
from odoo import models

class SaleOrder(models.Model):
    _name = "sale.order"
    _inherit = ["sale.order", "tier.validation"]
    _state_from = ["draft", "sent"]
    _state_to = ["sale"]
    _tier_validation_manual_config = False
```

### 5.3 Defining Tier Validation Rules

Navigate to **Settings > Technical > Tier Validations > Tier Definitions** and create rules:

| Rule Name | Model | Reviewer | Condition (Domain) | Sequence |
|-----------|-------|----------|-------------------|----------|
| Credit Officer Approval | sale.order | Group: Credit Control Officer | `[("amount_total", ">", 50000)]` | 10 |
| Credit Manager Approval | sale.order | Group: Credit Control Manager | `[("amount_total", ">", 200000)]` | 20 |
| Finance Director Approval | sale.order | Group: Finance Director | `[("amount_total", ">", 500000)]` | 30 |

**How it works at runtime:**

1. Sales user clicks **Confirm** on a quotation
2. `base_tier_validation` intercepts the state change and evaluates tier definitions
3. If any rule's domain matches, the SO is placed in a "pending approval" state
4. The designated reviewer receives a notification (Odoo activity + email)
5. The reviewer opens the SO and clicks **Validate** (or **Reject**)
6. Once all required tiers are validated, the SO proceeds to "confirmed"

### 5.4 Approval Matrix (Smart Distribution)

| SO Amount (BDT) | Required Approvals | Approvers |
|-----------------|-------------------|-----------|
| 0 - 50,000 | None (auto-confirm) | -- |
| 50,001 - 200,000 | 1 tier | Credit Control Officer |
| 200,001 - 500,000 | 2 tiers | Credit Officer + Credit Manager |
| > 500,000 | 3 tiers | Credit Officer + Credit Manager + Finance Director |

### 5.5 Emergency Overrides

For emergency credit overrides, the Finance Director or Managing Director can:

1. Open the pending SO
2. Click **Validate** to approve their tier
3. Add a note in the chatter explaining the emergency justification

The `base_tier_validation` module logs all approvals with user, timestamp, and comments, providing a full audit trail equivalent to the custom `credit.approval` model from v1.0.

---

## 6. REPORTS

### 6.1 Aged Receivable Report (`account_financial_report`)

The `account_financial_report` module provides a comprehensive aged partner balance report that replaces the custom `credit.aging` SQL view from v1.0.

**Running the report:**

1. Navigate to **Accounting > Reporting > Aged Partner Balance**
2. Configure the wizard:
   - **Date At**: report as-of date (default: today)
   - **Target Moves**: Posted entries only
   - **Partner Type**: Receivable (for customer aging)
   - **Aging Method**: Due date (recommended) or Invoice date
3. Click **Print** for PDF or **Export (XLSX)** for Excel

**Standard aging buckets:**

| Bucket | Range | Maps to v1.0 |
|--------|-------|-------------|
| Not Due | Before due date | "Current" |
| 1-30 | 1-30 days overdue | "Current" |
| 31-60 | 31-60 days overdue | "Bucket 1" |
| 61-90 | 61-90 days overdue | "Bucket 2" |
| 91-120 | 91-120 days overdue | "Bucket 3" |
| 120+ | Over 120 days | "Over 120" |

The report provides grouping by partner, with subtotals per aging bucket and grand totals.

### 6.2 Credit Control Report

The `account_credit_control` module generates its own report of follow-up actions:

1. Navigate to **Accounting > Credit Control > Credit Control Lines**
2. Use filters to view by policy, level, partner, or date
3. Export to Excel for management review

### 6.3 Custom Dashboard (Optional)

If Smart Distribution needs a unified credit control dashboard, create a custom dashboard action that aggregates:

- Partners approaching credit limit (SQL view or computed filter)
- Overdue invoice summary (from `account_financial_report`)
- Pending credit approvals (from `base_tier_validation` pending reviews)
- Recent dunning actions (from `account_credit_control` lines)

See Section 9.4 for implementation guidance.

---

## 7. EMAIL TEMPLATES

### 7.1 Dunning Letter Templates

The `account_credit_control` module uses Odoo's standard `mail.template` system for dunning emails. Configure templates for each follow-up level.

**Creating a dunning template:**

1. Navigate to **Settings > Technical > Email > Templates**
2. Create a new template with:
   - **Name**: "Credit Control - Level 1 Reminder"
   - **Applies to**: Credit Control Line (`credit.control.line`)
   - **Subject**: `Reminder: Invoice ${object.invoice_id.name} is overdue`

**Example template body (Level 1 - Friendly Reminder):**

```html
<div style="font-family: Arial, sans-serif;">
    <p>Dear ${object.partner_id.name},</p>

    <p>This is a friendly reminder that the following invoice is now overdue:</p>

    <table style="border-collapse: collapse; width: 100%;">
        <tr>
            <td style="padding: 8px; border: 1px solid #ddd;"><strong>Invoice</strong></td>
            <td style="padding: 8px; border: 1px solid #ddd;">${object.invoice_id.name}</td>
        </tr>
        <tr>
            <td style="padding: 8px; border: 1px solid #ddd;"><strong>Due Date</strong></td>
            <td style="padding: 8px; border: 1px solid #ddd;">${object.invoice_id.invoice_date_due}</td>
        </tr>
        <tr>
            <td style="padding: 8px; border: 1px solid #ddd;"><strong>Amount Due</strong></td>
            <td style="padding: 8px; border: 1px solid #ddd;">BDT ${object.invoice_id.amount_residual}</td>
        </tr>
    </table>

    <p>Please arrange payment at your earliest convenience.</p>

    <p>Regards,<br/>Smart Distribution<br/>Finance Department</p>
</div>
```

**Recommended templates per level:**

| Level | Template Name | Tone | Key Content |
|-------|--------------|------|-------------|
| 1 | Friendly Reminder | Polite | Invoice details, gentle nudge |
| 2 | First Follow-up | Firm | Outstanding balance, payment request |
| 3 | Urgent Follow-up | Urgent | Overdue summary, consequences warning |
| 4 | Final Notice | Formal | Legal notice tone, deadline for payment |
| 5 | Collection Escalation | Internal | Management escalation (internal email) |

### 7.2 Approval Notification Templates

The `base_tier_validation` module sends notifications through Odoo's activity system. Configure email templates for:

- **Approval Request**: Sent when a SO needs tier validation
- **Approved**: Sent when all tiers are validated
- **Rejected**: Sent when a tier reviewer rejects

These are handled by Odoo's built-in notification preferences (Settings > Users > Preferences > Notification).

---

## 8. SECURITY GROUPS

### 8.1 OCA Module Security Groups

Each OCA module introduces its own security groups. Map them to Smart Distribution's organizational roles:

| OCA Group | Module | Smart Distribution Role | Access Level |
|-----------|--------|------------------------|-------------|
| Credit Control User | `account_credit_control` | Sales Officer | View credit control lines for own partners |
| Credit Control Manager | `account_credit_control` | Credit Manager | Run credit control, manage policies |
| Tier Reviewer | `base_tier_validation` | Credit Officer / Manager | Approve/reject tier validation requests |
| Accounting Manager | `account` (core) | Finance Director | Full access to financial reports |

### 8.2 Role-to-Group Mapping

| Smart Distribution Role | Odoo Groups to Assign |
|------------------------|----------------------|
| Sales Officer | Sales / User, Credit Control User |
| Sales Manager | Sales / Manager, Credit Control User |
| Credit Control Officer | Credit Control User, Tier Reviewer |
| Credit Control Manager | Credit Control Manager, Tier Reviewer |
| Finance Director | Accounting / Adviser, Credit Control Manager, Tier Reviewer |
| Managing Director | Full Administration Access |

### 8.3 Record Rules

The OCA modules come with sensible default record rules. Additional rules for Smart Distribution:

| Rule Name | Model | Domain | Groups |
|-----------|-------|--------|--------|
| SO own team only | sale.order | `[("team_id.member_ids", "in", [user.id])]` | Sales / User |
| Credit lines own company | credit.control.line | `[("company_id", "in", company_ids)]` | Credit Control User |

Configure record rules via **Settings > Technical > Security > Record Rules**.

---

## 9. CUSTOMIZATION POINTS

### 9.1 When to Extend OCA Modules

The OCA modules cover 80-90% of Smart Distribution's requirements out of the box. Custom extensions should only be written for:

1. Including pending SO value in credit exposure (Section 9.2)
2. Bangladesh-specific credit terms or regulations (Section 9.3)
3. A unified credit control dashboard (Section 9.4)
4. Custom credit scoring logic (Section 9.5)

All customizations should be placed in a separate module (e.g., `sd_credit_control_ext`) that depends on the OCA modules. **Never modify OCA module code directly.**

### 9.2 Extended Exposure Calculation (Including Pending SOs)

Odoo's native `partner.credit` only includes posted invoice balances. To replicate the v1.0 behavior of including confirmed-but-undelivered SO values:

```python
# sd_credit_control_ext/models/res_partner.py

from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = "res.partner"

    pending_so_amount = fields.Monetary(
        string="Pending SO Amount",
        compute="_compute_pending_so_amount",
        currency_field="currency_id",
        help="Total amount of confirmed SOs not yet fully invoiced.",
    )

    total_credit_exposure = fields.Monetary(
        string="Total Credit Exposure",
        compute="_compute_pending_so_amount",
        currency_field="currency_id",
        help="Outstanding receivables + pending SO value.",
    )

    @api.depends("sale_order_ids.state", "sale_order_ids.amount_total",
                 "sale_order_ids.invoice_status")
    def _compute_pending_so_amount(self):
        for partner in self:
            pending = sum(
                so.amount_total
                for so in partner.sale_order_ids
                if so.state == "sale" and so.invoice_status != "invoiced"
            )
            partner.pending_so_amount = pending
            partner.total_credit_exposure = partner.credit + pending
```

To use this in the credit check, override the credit limit validation:

```python
# sd_credit_control_ext/models/sale_order.py

from odoo import models, _
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        for order in self:
            partner = order.partner_id.commercial_partner_id
            if partner.credit_limit and partner.credit_limit > 0:
                new_exposure = partner.total_credit_exposure + order.amount_total
                if new_exposure > partner.credit_limit:
                    if not self.env.user.has_group(
                        "account_credit_control.group_credit_control_manager"
                    ):
                        raise UserError(_(
                            "Credit limit exceeded for %(partner)s.\n"
                            "Credit Limit: %(limit)s BDT\n"
                            "Current Exposure: %(exposure)s BDT\n"
                            "This Order: %(order_amt)s BDT\n"
                            "Please request credit approval.",
                            partner=partner.name,
                            limit=partner.credit_limit,
                            exposure=partner.total_credit_exposure,
                            order_amt=order.amount_total,
                        ))
        return super().action_confirm()
```

### 9.3 Bangladesh-Specific Credit Terms

Smart Distribution operates in Bangladesh with BDT currency. Specific adaptations:

**Interest on overdue invoices:**

If Bangladeshi commercial practice requires charging interest on overdue balances, use the optional OCA module `account_credit_control_dunning_fees` or create a custom extension:

```python
# sd_credit_control_ext/models/credit_control_line.py

from odoo import models, fields


class CreditControlLine(models.Model):
    _inherit = "credit.control.line"

    overdue_interest_rate = fields.Float(
        string="Interest Rate (%)",
        help="Annual interest rate for overdue invoices per Bangladesh regulations.",
    )

    overdue_interest_amount = fields.Monetary(
        string="Interest Amount",
        compute="_compute_overdue_interest",
        currency_field="currency_id",
    )

    def _compute_overdue_interest(self):
        for line in self:
            if line.invoice_id and line.overdue_interest_rate:
                days_overdue = (
                    fields.Date.today() - line.invoice_id.invoice_date_due
                ).days
                if days_overdue > 0:
                    daily_rate = line.overdue_interest_rate / 365 / 100
                    line.overdue_interest_amount = (
                        line.balance_due * daily_rate * days_overdue
                    )
                else:
                    line.overdue_interest_amount = 0
            else:
                line.overdue_interest_amount = 0
```

**Bangla-language dunning templates:**

Create duplicate email templates with Bangla text for customers who prefer communications in Bangla. Use the partner's `lang` field to select the appropriate template in the credit control policy.

### 9.4 Credit Control Dashboard (Optional Extension)

To provide a unified view similar to the v1.0 dashboard:

```xml
<!-- sd_credit_control_ext/views/credit_dashboard.xml -->
<odoo>
    <!-- Dashboard Action -->
    <record id="action_credit_dashboard" model="ir.actions.act_window">
        <field name="name">Credit Control Dashboard</field>
        <field name="res_model">res.partner</field>
        <field name="view_mode">list,form</field>
        <field name="domain">[
            ('customer_rank', '>', 0),
            ('credit_limit', '>', 0)
        ]</field>
        <field name="context">{
            'search_default_over_credit': 1
        }</field>
    </record>

    <!-- Search view with credit filters -->
    <record id="view_partner_credit_search" model="ir.ui.view">
        <field name="name">res.partner.credit.search</field>
        <field name="model">res.partner</field>
        <field name="inherit_id" ref="base.view_res_partner_filter"/>
        <field name="arch" type="xml">
            <xpath expr="//search" position="inside">
                <filter string="Over Credit Limit" name="over_credit"
                        domain="[('credit', '>', 'credit_limit')]"/>
                <filter string="Near Limit (80%+)" name="near_limit"
                        domain="[('credit', '>=', 0.8 * credit_limit)]"/>
            </xpath>
        </field>
    </record>

    <!-- Menu entry -->
    <menuitem id="menu_credit_dashboard"
              name="Credit Dashboard"
              parent="account.menu_finance"
              action="action_credit_dashboard"
              sequence="25"/>
</odoo>
```

### 9.5 Custom Credit Scoring (Optional)

If Smart Distribution wants to retain the v1.0 payment behavior scoring, implement it as a computed field on `res.partner`:

```python
# sd_credit_control_ext/models/res_partner_scoring.py

from odoo import models, fields, api


class ResPartnerScoring(models.Model):
    _inherit = "res.partner"

    payment_score = fields.Integer(
        string="Payment Score",
        compute="_compute_payment_score",
        store=True,
        help="Score 0-100 based on payment history. Higher is better.",
    )

    risk_category = fields.Selection(
        [
            ("low", "Low Risk"),
            ("medium", "Medium Risk"),
            ("high", "High Risk"),
        ],
        string="Risk Category",
        compute="_compute_payment_score",
        store=True,
    )

    @api.depends("invoice_ids.payment_state", "invoice_ids.invoice_date_due")
    def _compute_payment_score(self):
        for partner in self:
            paid_invoices = partner.invoice_ids.filtered(
                lambda i: i.move_type == "out_invoice"
                and i.payment_state == "paid"
                and i.state == "posted"
            )
            if not paid_invoices:
                partner.payment_score = 50
                partner.risk_category = "medium"
                continue

            avg_days = sum(
                (inv.payment_date - inv.invoice_date_due).days
                for inv in paid_invoices
                if inv.payment_date and inv.invoice_date_due
            ) / len(paid_invoices)

            if avg_days <= 0:
                partner.payment_score = 100
            elif avg_days <= 15:
                partner.payment_score = 80
            elif avg_days <= 30:
                partner.payment_score = 60
            elif avg_days <= 60:
                partner.payment_score = 40
            else:
                partner.payment_score = 20

            if partner.payment_score >= 70:
                partner.risk_category = "low"
            elif partner.payment_score >= 40:
                partner.risk_category = "medium"
            else:
                partner.risk_category = "high"
```

---

## 10. DATA MIGRATION

### 10.1 Migration Scope

If Smart Distribution was running the v1.0 custom `sd_credit_control` module in any environment (dev, staging), the following data needs migration:

| v1.0 Source | v2.0 Target | Migration Method |
|-------------|-------------|-----------------|
| `res.partner.credit_limit` (custom field) | `res.partner.credit_limit` (OCA field) | Field is compatible; verify values |
| `credit.approval` records | Chatter messages on `sale.order` | Export approval history as notes |
| `credit.commitment` records | `mail.activity` records | Convert commitments to activities |
| `credit.aging` SQL view | Drop; replaced by `account_financial_report` | No data migration needed |
| Custom email templates | New `mail.template` records | Recreate templates per Section 7 |

### 10.2 Migration Script

```python
# scripts/migrate_v1_to_v2.py
"""
Migration script: sd_credit_control v1.0 -> OCA credit control v2.0
Run via: odoo shell < migrate_v1_to_v2.py
"""

def migrate_credit_limits(env):
    """
    Verify credit limit values are preserved.
    Both v1.0 and OCA use res.partner.credit_limit, so values should persist.
    This script validates and logs any discrepancies.
    """
    partners = env["res.partner"].search([("credit_limit", ">", 0)])
    print(f"Found {len(partners)} partners with credit limits set.")
    for partner in partners:
        print(f"  {partner.name}: BDT {partner.credit_limit:,.2f}")


def migrate_approval_history(env):
    """
    Convert credit.approval records to chatter messages on sale.order.
    This preserves the audit trail from v1.0.
    """
    if "credit.approval" not in env:
        print("credit.approval model not found -- skipping.")
        return

    approvals = env["credit.approval"].search([])
    print(f"Migrating {len(approvals)} approval records to SO chatter...")

    for appr in approvals:
        if appr.sale_order_id:
            body = (
                f"<p><strong>Migrated Credit Approval (v1.0)</strong></p>"
                f"<ul>"
                f"<li>Reference: {appr.name}</li>"
                f"<li>Status: {appr.state}</li>"
                f"<li>Requested Amount: BDT {appr.requested_amount:,.2f}</li>"
                f"<li>Approved By: {appr.approved_by.name if appr.approved_by else 'N/A'}</li>"
                f"<li>Date: {appr.approved_date or appr.create_date}</li>"
                f"<li>Notes: {appr.approval_notes or 'None'}</li>"
                f"</ul>"
            )
            appr.sale_order_id.message_post(body=body, message_type="comment")

    print("Approval history migration complete.")


def migrate_commitments(env):
    """
    Convert credit.commitment records to mail.activity records.
    """
    if "credit.commitment" not in env:
        print("credit.commitment model not found -- skipping.")
        return

    commitments = env["credit.commitment"].search([("state", "=", "pending")])
    print(f"Migrating {len(commitments)} pending commitments to activities...")

    activity_type = env.ref("mail.mail_activity_data_todo")
    for comm in commitments:
        if comm.partner_id:
            env["mail.activity"].create({
                "res_model_id": env.ref("base.model_res_partner").id,
                "res_id": comm.partner_id.id,
                "activity_type_id": activity_type.id,
                "summary": f"[Migrated] {comm.commitment_type}: {comm.description}",
                "date_deadline": comm.due_date,
                "user_id": comm.assigned_to.id if comm.assigned_to else env.user.id,
            })

    print("Commitment migration complete.")


# Execute
migrate_credit_limits(env)
migrate_approval_history(env)
migrate_commitments(env)
env.cr.commit()
print("All migrations complete.")
```

### 10.3 Post-Migration Cleanup

After migration is verified:

1. Uninstall `sd_credit_control` module if it was installed
2. Remove the module directory from the addons path
3. Run `odoo-bin -c odoo.conf --update all` to clean up orphaned references
4. Verify all credit limits are intact via the partner list view

---

## 11. TESTING

### 11.1 Integration Test Plan

| Test ID | Test Case | Steps | Expected Result | Priority |
|---------|-----------|-------|----------------|----------|
| TC-CC-001 | Credit limit blocks SO confirmation | 1. Set partner credit limit to BDT 50,000. 2. Create SO for BDT 60,000. 3. Click Confirm. | SO confirmation is blocked with credit limit warning. | Critical |
| TC-CC-002 | SO within credit limit auto-confirms | 1. Set partner credit limit to BDT 100,000. 2. Create SO for BDT 30,000. 3. Click Confirm. | SO is confirmed without blocking. | Critical |
| TC-CC-003 | Tier validation approval flow | 1. Create SO exceeding tier threshold. 2. Submit for confirmation. 3. Log in as Credit Officer. 4. Approve the tier. | SO moves to confirmed after approval. | Critical |
| TC-CC-004 | Tier validation rejection | 1. Create SO exceeding tier threshold. 2. Submit. 3. Reject as Credit Officer. | SO remains in draft/sent state. Rejection logged. | High |
| TC-CC-005 | Credit control policy execution | 1. Create overdue invoice (15+ days). 2. Run Credit Control. | Credit control line generated at Level 2. | Critical |
| TC-CC-006 | Dunning email delivery | 1. Generate credit control lines. 2. Send emails. | Email sent with correct template to partner. | High |
| TC-CC-007 | Aged receivable report accuracy | 1. Create invoices with various due dates. 2. Run Aged Partner Balance report. | Buckets match expected aging (0-30, 31-60, etc.). | Critical |
| TC-CC-008 | COD order bypasses credit check | 1. Set partner payment term to Immediate. 2. Create large SO. 3. Confirm. | SO confirms regardless of credit limit. | High |
| TC-CC-009 | Credit limit bulk import | 1. Prepare CSV with partner credit limits. 2. Import via Contacts. | All credit limits updated correctly. | Medium |
| TC-CC-010 | Multi-tier approval escalation | 1. Create SO for BDT 600,000. 2. Verify 3-tier approval required. | All three tiers must approve before confirmation. | High |
| TC-CC-011 | Payment reduces exposure | 1. Post invoice. 2. Register payment. 3. Check partner credit. | `partner.credit` decreases by payment amount. | Critical |
| TC-CC-012 | Security group access control | 1. Log in as Sales Officer. 2. Attempt to run credit control. | Access denied (Credit Control Manager only). | High |

### 11.2 Automated Test Template

```python
# sd_credit_control_ext/tests/test_credit_control_integration.py

from odoo.tests.common import TransactionCase
from odoo.exceptions import UserError


class TestOCACreditControl(TransactionCase):
    """Integration tests for OCA credit control configuration."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env["res.partner"].create({
            "name": "Test Customer BD",
            "credit_limit": 100000.0,
            "customer_rank": 1,
        })
        cls.product = cls.env["product.product"].create({
            "name": "Test Product",
            "type": "consu",
            "list_price": 10000.0,
        })

    def _create_sale_order(self, amount_qty=1):
        return self.env["sale.order"].create({
            "partner_id": self.partner.id,
            "order_line": [(0, 0, {
                "product_id": self.product.id,
                "product_uom_qty": amount_qty,
                "price_unit": 10000.0,
            })],
        })

    def test_within_credit_limit(self):
        """SO within credit limit should confirm without error."""
        order = self._create_sale_order(amount_qty=5)  # BDT 50,000
        order.action_confirm()
        self.assertEqual(order.state, "sale")

    def test_exceeds_credit_limit(self):
        """SO exceeding credit limit should be blocked."""
        order = self._create_sale_order(amount_qty=15)  # BDT 150,000
        with self.assertRaises(UserError):
            order.action_confirm()

    def test_credit_limit_zero_no_block(self):
        """Partner with no credit limit (0) should not be blocked."""
        self.partner.credit_limit = 0
        order = self._create_sale_order(amount_qty=50)
        # Behavior depends on configuration: no limit = no check
        order.action_confirm()
        self.assertEqual(order.state, "sale")

    def test_payment_reduces_credit(self):
        """Registering a payment should reduce partner credit exposure."""
        invoice = self.env["account.move"].create({
            "move_type": "out_invoice",
            "partner_id": self.partner.id,
            "invoice_line_ids": [(0, 0, {
                "product_id": self.product.id,
                "quantity": 5,
                "price_unit": 10000.0,
            })],
        })
        invoice.action_post()
        credit_before = self.partner.credit
        self.assertEqual(credit_before, 50000.0)

        # Register payment
        payment = self.env["account.payment"].create({
            "partner_id": self.partner.id,
            "amount": 50000.0,
            "payment_type": "inbound",
            "partner_type": "customer",
        })
        payment.action_post()
        # Reconcile (simplified)
        self.partner.invalidate_recordset(["credit"])
        self.assertLess(self.partner.credit, credit_before)
```

### 11.3 Manual Testing Checklist

- [ ] Install all four OCA modules without errors
- [ ] Create a credit control policy with 5 follow-up levels
- [ ] Set credit limits on 10 test partners
- [ ] Confirm SOs within and exceeding limits -- verify blocking behavior
- [ ] Run credit control and verify line generation
- [ ] Send dunning emails and verify delivery
- [ ] Run aged partner balance report -- verify bucket accuracy
- [ ] Test tier validation approval and rejection
- [ ] Verify security groups restrict access appropriately
- [ ] Test data migration script on staging environment

---

## 12. COMPLETION CRITERIA

### 12.1 Configuration Verification Checklist

| # | Criterion | Verification Method | Status |
|---|-----------|-------------------|--------|
| 1 | All four OCA modules installed and running | Apps list shows installed status | [ ] |
| 2 | Credit control policy created with 5 follow-up levels | Policy form review | [ ] |
| 3 | Credit limits set for all active customers | Partner list filtered by `credit_limit > 0` | [ ] |
| 4 | Payment terms configured (Immediate, Net 15/30/45/60) | Payment Terms list | [ ] |
| 5 | Tier validation rules defined for SO approval | Tier Definitions list | [ ] |
| 6 | Dunning email templates created (5 levels) | Email Templates list | [ ] |
| 7 | Security groups mapped to Smart Distribution roles | User form review | [ ] |
| 8 | Aged Partner Balance report runs correctly | Generate report with test data | [ ] |
| 9 | Credit check blocks SO when limit exceeded | Functional test TC-CC-001 | [ ] |
| 10 | Credit check allows SO within limit | Functional test TC-CC-002 | [ ] |
| 11 | Tier validation approval workflow complete | Functional test TC-CC-003 | [ ] |
| 12 | Dunning emails sent correctly | Functional test TC-CC-006 | [ ] |
| 13 | Data migration script tested on staging | Migration log review | [ ] |
| 14 | All 12 integration test cases passed | Test execution report | [ ] |
| 15 | User acceptance testing signed off by Credit Control team | UAT sign-off document | [ ] |

### 12.2 Go-Live Readiness

Before going live with OCA credit control:

1. **Data**: All partner credit limits verified and loaded
2. **Configuration**: Credit control policy active with correct follow-up levels
3. **Templates**: All dunning email templates reviewed and approved by management
4. **Security**: All user roles assigned correct security groups
5. **Training**: Credit Control team trained on new workflow (OCA modules vs. custom)
6. **Rollback Plan**: Snapshot of database before cutover; ability to revert to v1.0 if needed
7. **Monitoring**: First two weeks of daily review of credit control line generation

---

**End of Document**

*MOD-003 v2.0 -- OCA Credit Control Configuration & Customization Guide*
*Smart Distribution ERP Implementation -- Phase 2*
