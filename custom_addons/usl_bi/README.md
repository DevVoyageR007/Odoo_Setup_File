# usl_bi — Business Intelligence & Analytics

**Technical Name:** Business Intelligence Dashboards & Analytics
**Version:** 19.0.1.0.0
**Category:** UniSoft/BI
**Layer:** L0 (Foundation / standalone root)
**License:** AGPL-3
**Author:** UniSoft Systems Limited

## Purpose

Enterprise-wide analytics module providing 10 role-based dashboards, a self-service report builder, DORA engineering metrics, SaaS subscription metrics, scheduled report distribution via email, and embedded Grafana panels with Keycloak SSO. All dashboards support drill-down from KPI widgets to underlying Odoo records.

## Dependencies

### Required Odoo Modules

| Module | Purpose |
|---|---|
| `base` | Core Odoo framework |
| `mail` | Email delivery for scheduled report distribution |
| `web` | OWL framework for dashboard rendering and drag-and-drop report builder |


### Required Python Libraries

| Library | Purpose |
|---|---|
| `openpyxl` | Excel (xlsx) export |
| `requests` | HTTP client for external API pulls |

### External Services

| Service | Purpose | Data Refresh |
|---|---|---|
| Apache DevLake | DORA four-key metrics (Lead Time, Deploy Freq, CFR, MTTR) per Practice/Team | Hourly |
| Kill Bill | SaaS metrics (MRR, ARR, Churn, NRR, LTV, CAC, MRR Waterfall) | Hourly |
| Kiwi TCMS | Test coverage, pass rates, defect leakage | Hourly |
| Prometheus | System health and performance metrics | Every 5 minutes |
| Grafana + Keycloak | Embedded dashboard panels with SSO authentication | Configurable (default 300s) |

## Key Models

### Abstract Framework

| Model | Technical Name | Description |
|---|---|---|
| Dashboard Base | `usl.bi.dashboard.base` | Abstract model providing the widget registry, generic data-source abstraction (`_query_model`, `_query_aggregate`), and data-freshness checks (`_check_data_freshness`). All role dashboards and widgets delegate to this base for data operations. |

### Concrete Models

| Model | Technical Name | Description |
|---|---|---|
| Dashboard | `usl.bi.dashboard` | Persisted dashboard configuration record. Stores the dashboard type (executive, financial, project, sales, hr, engineering_dora, saas, customer_success, practice_scorecard, programme, system_health, or custom), refresh interval, role-group binding, cross-company flag, and an ordered list of child widgets. Inherits `mail.thread` for chatter. |
| Dashboard Widget | `usl.bi.dashboard.widget` | Configurable KPI widget that queries any Odoo model via `query_model` with a JSON `query_domain`, optionally aggregating a field via `aggregate_operation` (sum, avg, count, min, max). Supports 7 chart types: Big Number (KPI), Bar, Line, Pie, List/Table, Gauge, and Progress Bar. Stores a cached computed value with staleness tracking (stale after 2 hours). Includes drill-down configuration (`drill_down_model`, `drill_down_domain`, `drill_down_action`) for one-click navigation to filtered record lists. |
| Custom Report | `usl.bi.custom.report` | Saved report created via the self-service report builder wizard. Stores the base model, selected fields (JSON), filter domain (JSON), group-by fields (JSON), sort criteria, chart type, and sharing settings. Supports on-demand execution and export. Inherits `mail.thread`. |
| Scheduled Report | `usl.bi.scheduled.report` | Report distribution configuration. Links to a source dashboard or custom report, defines a schedule (daily/weekly/monthly/quarterly with configurable day and hour), a recipient list (partners, groups, or extra email addresses), export format (PDF, Excel, CSV), and email subject/body. Includes a state machine (active / paused / error) with tracking and last-run audit fields. Inherits `mail.thread` and `mail.activity.mixin`. |
| Grafana Config | `usl.bi.grafana.config` | Per-company Grafana embed configuration. Stores the base URL, dashboard embed URL, Keycloak client ID and realm, SSO toggle, and auto-refresh interval in seconds. Provides a `get_iframe_html()` method that returns an `<iframe>` snippet for embedding in Odoo dashboard views. |

### Transient (Wizard) Models

| Wizard | Technical Name | Description |
|---|---|---|
| Report Builder | `usl.bi.report.builder.wizard` | Self-service report builder: choose a base model, select fields, define filters, group-by, sort, and chart type. Offers a live preview action and a save action that creates a `usl.bi.custom.report` record. |
| Export | `usl.bi.export.wizard` | Multi-format export wizard. Accepts a dashboard or custom report reference, an export format (CSV, Excel, PDF), and optional chart inclusion. Generates the file as an `ir.attachment` and returns a download action. Delegates to openpyxl for Excel, stdlib csv for CSV, and QWeb `_render_qweb_pdf` for PDF. |

## Security & Access Groups

### Core BI Groups (hierarchical)

| Group | XML ID | Implies | Access |
|---|---|---|---|
| BI Viewer | `group_usl_bi_viewer` | `base.group_user` | Read-only access to assigned dashboards, widgets, custom reports, and scheduled reports. |
| BI Analyst | `group_usl_bi_analyst` | `group_usl_bi_viewer` | Viewer + can create/edit custom reports, export data, and use the report builder. |
| BI Administrator | `group_usl_bi_admin` | `group_usl_bi_analyst` | Full CRUD on all BI models, including scheduled reports and Grafana configuration. |

### Role-Based Dashboard Access Groups

| Group | XML ID | Implies | Purpose |
|---|---|---|---|
| BI — Executive Dashboard | `group_usl_bi_executive` | `group_usl_bi_viewer` | Visible to GM/CTO roles |
| BI — Financial Dashboard | `group_usl_bi_financial` | `group_usl_bi_viewer` | Visible to AM/Finance roles |

### Model Access Control (10 ACL Entries)

| Model | Viewer | Analyst | Admin |
|---|---|---|---|
| `usl.bi.dashboard` | Read | Read | Full CRUD |
| `usl.bi.dashboard.widget` | Read | Read | Full CRUD |
| `usl.bi.custom.report` | Read | Create/Read/Write | Full CRUD |
| `usl.bi.scheduled.report` | Read | Read | Full CRUD |
| `usl.bi.grafana.config` | — | — | Full CRUD |

### Record Rules (Company Scoping)

All four persistent models (dashboard, widget, custom report, scheduled report) are scoped by `company_id` via `ir.rule` entries applied to the BI Viewer group. The domain `[('company_id', 'in', company_ids)]` ensures multi-company isolation. Cross-company consolidated views are governed by the `include_inter_company` boolean on the dashboard record.

## Menus & Navigation

```
Business Intelligence (top-level menu, icon: usl_bi)
├── Dashboards (list/form of usl.bi.dashboard)
├── Custom Reports (list/form of usl.bi.custom.report)
├── Build Report (wizard, Analyst+ only)
├── Scheduled Reports (list/form, Admin only)
└── Configuration (Admin only)
    ├── Grafana (usl.bi.grafana.config)
    └── KPI Widgets (list/form of usl.bi.dashboard.widget)
```

The top-level menu is visible to all BI Viewer group members. The Build Report menu is restricted to BI Analysts. Scheduled Reports and Configuration submenus are restricted to BI Administrators.

## Configuration

### 1. Install Order

`usl_bi` is an L0 (foundation layer) module. It must be installed as part of Wave 1 (core dashboards: Executive, Financial, Project, Sales) and Wave 3 (full dashboards: HR, Engineering DORA, SaaS, Customer Success, Practice Scorecard, Programme). Wire dashboard data sources only after the operational modules (M1–M21) they reference are live.

```bash
# Recommended install sequence
python odoo-bin -d <database> -i usl_bi --test-enable --test-tags=usl_bi
```

### 2. User Group Assignment

Assign BI roles to Odoo users:

| Dashboard | Target Role | Group to Assign |
|---|---|---|
| Executive | GM, CTO | `group_usl_bi_executive` |
| Financial | AM, Finance | `group_usl_bi_financial` |
| Project | PM | `group_usl_bi_viewer` |
| Sales | BDM | `group_usl_bi_viewer` |
| HR | HR Manager | `group_usl_bi_viewer` |
| Engineering DORA | CTO, Practice Head, Tech Lead | `group_usl_bi_viewer` |
| SaaS | CSM | `group_usl_bi_viewer` |
| Customer Success | CSM | `group_usl_bi_viewer` |
| Practice Scorecard | Practice Head | `group_usl_bi_viewer` |
| Programme | Programme Director | `group_usl_bi_viewer` |

Additionally, assign `group_usl_bi_analyst` to users who need to build custom reports, and `group_usl_bi_admin` to users who manage scheduled reports and Grafana configuration.

### 3. External Service Credentials

Store the following in Odoo system parameters or the Grafana Config record:

| Parameter | Description |
|---|---|
| DevLake REST endpoint + token | DORA metrics API |
| Kill Bill analytics API key | SaaS subscription analytics |
| Kiwi TCMS API token | Test coverage and quality metrics |
| Prometheus URL | System health metrics endpoint |
| Grafana embed URL | Dashboard panel iframe source |
| Keycloak client ID + realm | SSO authentication for Grafana embed |

### 5. Scheduled Reports

Configure scheduled report recipients and cadences via the Scheduled Reports menu (Admin only):

1. Create a new scheduled report record.
2. Select the source dashboard or custom report.
3. Set the frequency (daily/weekly/monthly/quarterly), day, and hour.
4. Add recipient partners, groups, or extra email addresses.
5. Choose the export format (PDF, Excel, CSV).
6. Optionally customize the email subject and body.
7. The report dispatcher cron job runs hourly; use **Run Now** for on-demand delivery.

### 6. Cross-Company Views

For consolidated multi-company reporting, set `include_inter_company = True` on the dashboard record. The record rules still apply company scoping; cross-company visibility requires appropriate `company_ids` on the user.

## Usage Guide

### Viewing a Dashboard

1. Navigate to **Business Intelligence > Dashboards**.
2. Click on a dashboard to open its form view.
3. The dashboard renders all active widgets in a responsive grid layout.
4. Use the **Refresh** button to recompute all widget data.
5. Use the **Export** button to download dashboard data in PDF, Excel, or CSV format.

### Drilling Down from a KPI Widget

1. On any dashboard, click a KPI widget (Big Number or chart).
2. A filtered list view opens showing the underlying records (e.g., `account.move`, `project.project`, `crm.lead`).
3. The filter domain is defined by the widget's `drill_down_domain` (falls back to `query_domain`).

### Building a Custom Report (Self-Service)

1. Navigate to **Business Intelligence > Build Report**.
2. Enter a report name and select the base Odoo model (e.g., `account.move`).
3. Enter the JSON field list (e.g., `["name","amount_total","state"]`).
4. Enter the JSON filter domain (e.g., `[["state","=","posted"]]`).
5. Optionally set group-by fields, sort order, and chart type.
6. Click **Preview** to see the live data without saving.
7. Click **Save Report** to persist the report. It will appear under **Custom Reports**.

### Executing and Exporting a Custom Report

1. Navigate to **Business Intelligence > Custom Reports**.
2. Open a saved report and click **Execute Report** to view the data.
3. Click **Export** and choose CSV, Excel, or PDF format to download.

### Managing Scheduled Reports

1. Navigate to **Business Intelligence > Scheduled Reports** (Admin only).
2. Create or edit a schedule. The **Next Run** field is auto-computed.
3. Use **Pause** / **Resume** to control the schedule.
4. Use **Run Now** to send the report immediately; a notification confirms delivery.

### Configuring Grafana Embed

1. Navigate to **Business Intelligence > Configuration > Grafana**.
2. Set the Grafana base URL, dashboard embed URL, Keycloak client ID, and realm.
3. Enable SSO if using Keycloak for authentication.
4. Set the auto-refresh interval (default 300 seconds = 5 minutes, matching Prometheus pull cadence).
5. The `get_iframe_html()` method generates the embed snippet; dashboards with `dashboard_type = system_health` render the iframe.

## Scheduled Actions

| Action | Cron ID | Frequency | Purpose |
|---|---|---|---|
| Dispatch Scheduled Reports | `cron_usl_bi_dispatch_reports` | Hourly | Iterates all active scheduled reports whose `next_run` has elapsed and executes delivery. |
| Data Freshness Check | `cron_usl_bi_data_freshness_check` | Hourly | Flags widgets where `last_computed` is older than 2 hours. Logs a warning for any stale widgets found. |
| OSS Data Pull | `cron_usl_bi_oss_data_pull` | Hourly | Refreshes all widgets with `refresh_interval_override = "hourly"`. Covers DevLake DORA metrics, Kill Bill SaaS metrics, and Kiwi TCMS quality metrics. |

## Data Refresh Strategy

| Source | Mechanism | Cadence |
|---|---|---|
| Odoo ORM (operational data) | Direct `search_read` / ORM queries | Real-time (on dashboard open or manual refresh) |
| DevLake / Kill Bill / Kiwi TCMS | `_cron_pull_oss_data()` — widget-level recompute | Hourly |
| Prometheus / Grafana | Grafana iframe with auto-refresh interval | Every 5 minutes (configurable) |
| Manual refresh | Dashboard header **Refresh** button or widget **Refresh** action | On demand |

## Testing

The module includes 30 unit tests across 3 test classes. All tests are tagged `post_install` and `usl_bi`.

| Test Class | File | Tests | Coverage |
|---|---|---|---|
| `TestBIDashboard` | `test_bi_dashboard.py` | 12 | Dashboard creation, uniqueness constraint, widgets, drill-down action, data source abstraction, refresh, freshness check |
| `TestBIWidget` | `test_bi_widget.py` | 8 | Widget creation, title uniqueness per dashboard, data computation and caching, value formatting (millions/thousands), staleness tracking, invalid JSON domain handling |
| `TestBIScheduledReport` | `test_bi_scheduled_report.py` | 9 | Scheduled report creation, uniqueness, state machine transitions, next-run computation, recipient collection, run-now with no recipients, custom report creation and execution |

Run the full test suite:

```bash
python odoo-bin -d <test_db> --test-enable --stop-after-init \
    -i usl_bi --test-tags=usl_bi
```

## Known Issues & Limitations

1. **Spec Gap — Implicit Dependencies (Spec Anomaly #1):** The manifest declares only `base`, `mail`, and `web` as dependencies, however the module conceptually reports on all operational modules M1–M21 via SQL/ORM queries. Seeded widgets reference models such as `account.move`, `project.project`, `crm.lead`, `hr.employee`, `usl.saas.subscription`, `usl.deployment.audit`, `usl.csm.health`, and `usl.sdd.practice`. If these upstream modules are not installed, the corresponding widgets will fail silently and display a zero value. There is no install-time enforcement that these data-source modules are present.

2. **Sensitive-Field Access Control Not Implemented:** The spec calls for field-level and record-level restrictions on sensitive financial/HR KPI widgets (P&L, salary-cost, headcount). Currently, widget data computation runs as the current user; any user with BI Viewer access who can reach a dashboard will see whatever the ORM returns. Widget-level visibility rules per role group are not yet enforced.

3. **Keycloak SSO Role Mapping:** The Grafana embed configuration supports Keycloak SSO parameters, but role mapping between Keycloak roles and BI dashboard groups is not yet integrated. Grafana iframe embedding relies on the configured `embed_url` and assumes authentication is handled externally.

4. **Audit Trail:** The spec mandates audit logging for dashboard views, exports, and scheduled-report deliveries. This is not yet implemented. The `mail.thread` inheritance provides basic chatter tracking but does not cover the full audit requirements.

5. **Incomplete Test Coverage:** Two acceptance-gate tests remain unimplemented: `test_devlake_data_refresh` (T5.5 — verify DORA metrics update hourly) and `test_export_excel` (T5.6 — verify dashboard export produces correct Excel data). These are marked as pending tasks in the spec.

6. **Incomplete Grafana Integration:** Tasks T4.1 (configure Grafana data sources for Prometheus, PostgreSQL, DevLake), T4.2 (build Grafana dashboards for infrastructure monitoring), and T4.4 (build system health dashboard) are not yet complete. Only the iframe embed mechanism (T4.3) is implemented.

7. **External Adapter Integration:** DevLake REST adapter, Kill Bill analytics API, and Kiwi TCMS API integration tasks are marked as incomplete in the spec. The hourly OSS data pull cron job is wired and ready, but the actual API clients in upstream adapter modules must be functional for DORA/SaaS/QE dashboards to render meaningful data.

8. **Excel Export Requires openpyxl:** Excel export will raise a `UserError` if the `openpyxl` library is not installed in the Odoo Python environment. Ensure `openpyxl` is available in `requirements.txt` or the deployment's pip configuration.

9. **PDF Generation Dependency:** PDF export delegates to Odoo's `ir.actions.report._render_qweb_pdf()`, which depends on `reportlab`. This is typically available via the base Odoo installation but may need verification in minimal container deployments.

10. **Next-Run Calculation Simplicity:** The `_compute_next_run` method uses simplified date arithmetic for monthly/quarterly schedules. Edge cases around month-end days (29, 30, 31) and leap years may produce unexpected next-run dates. The implementation caps day-of-month at 28 for these boundary cases.

11. **Widget Query Performance:** Widget queries execute synchronously during dashboard load. For dashboards with many widgets or widgets querying large tables without proper indexing, the 4-second Executive Dashboard load target may not be met in large production databases. No query result caching across dashboard loads is implemented beyond the per-widget `cached_value` field.

## Change Log

| Version | Date | Notes |
|---|---|---|
| 19.0.1.0.0 | 2026-06-24 | Initial release: 5 concrete models + 1 abstract base, 2 wizards, 10 seeded dashboards, 3 cron jobs, 5 security groups, 10 ACL entries, 4 record rules, OWL dashboard renderer, 30 unit tests, Bangla translations. |
