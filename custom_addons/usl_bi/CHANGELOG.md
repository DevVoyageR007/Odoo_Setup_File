# Changelog — usl_bi

## [19.0.1.7.8] — 2026-09-07

### Changed
- **The Employee Dashboard's three-KPI row fills the width** — after the
  Attendance tile was removed, "My Open Tasks", "Overdue Tasks" and
  "Pending Leave Requests" sat at quarter width with a blank grid column
  trailing on the right. A new third-width option (`33`, rendered as
  span 4 of the 12-column grid) makes the three cards fill their row;
  responsive breakpoints degrade it to half/full width. Post-migration
  `19.0.1.7.8` applies the width to the three seeded KPIs (only where
  still at 25 — an administrator's deliberate width choice is never
  overwritten).
- **Pending Leave Requests is now role-aware and lands on Time Off** —
  clicking the tile opens the real hr_holidays page instead of a
  generic hr.leave list:
  - a Time Off approver/administrator (and BI/system admin) lands on
    the approval queue ("All Time Off", pre-filtered on leaves waiting
    for approval within their allowed companies) — the KPI count is the
    number of approvals still outstanding;
  - everyone else lands on "My Time Off", whose domain
    `('user_id', '=', uid)` shows only their own requests with their
    approval state — an employee sees at a glance whether a requested
    leave was approved or is still pending.
  Both actions carry viewer-relative domains evaluated in the web
  client, so neither can leak another employee's records (the generic
  suppression of pre-configured actions for scoped viewers is bypassed
  deliberately and only for this tile). `action_drill_down()` routes
  the same way for server-side callers.

### Fixed
- **Window-action reads no longer silently fail for non-system
  viewers** — on this Odoo 19 deployment `ir.actions.act_window` reads
  are system-administrator-only, so both the new Time Off routing and
  the pre-existing configured `drill_down_action` resolution
  (`_resolve_drill_down_action`, `action_drill_down`) returned None /
  raised for every employee, approver and non-system BI admin. Action
  dicts are now read through sudo with an explicit field whitelist
  (mirroring core's `/web/action/load`), keeping the payload minimal
  and JSON-serializable.
- **Timeline and status-summary widgets honor quarter width** — their
  QWeb class maps omitted the `--small` (25) entry, so such a widget
  auto-spanned a single 1/12 grid track instead of a quarter.

## [19.0.1.7.7] — 2026-09-07

### Changed
- **HR sees everyone's data on the Employee Dashboard** — per the
  deployment requirement ("an employee sees only their own data; admin
  and HR see everyone's pending counts"), the Time Off
  "All Approver" / "Administrator" roles
  (`hr_holidays.group_hr_holidays_user` /
  `hr_holidays.group_hr_holidays_manager`) now bypass the per-employee
  scope. A bare `hr.group_hr_user` deliberately stays scoped: hr_holidays
  record rules only let them read their own leave, so an unrestricted KPI
  would render a mislabeled subset count. The bypass is also narrow in
  reach: a new `_is_bi_admin()` helper keeps the company-scope bypass
  (and shared-cache write rights) limited to system / BI administrators
  — HR users do NOT gain cross-company visibility on financial
  dashboards.
- **Attendance Records (MTD) widget removed** from the Employee
  Dashboard (hr.attendance is not maintained on this deployment).
- **CRM Dashboard removed** (dashboard + its 6 crm.lead / mail.activity
  widgets + its auto-generated menu): the `crm` module is not installed,
  so every tile rendered 0.

### Fixed
- **Count KPIs are no longer capped at 1000** — widgets with
  `aggregate_operation = count` went through `_query_model`'
  `search_read(limit=1000)`, so e.g. "Unpaid Invoices" displayed 1000
  instead of the true 7,034. Count KPIs, trend previous-period values
  and sparkline points now use exact `search_count` via
  `_query_aggregate`.
- **`_read_group` fast path worked again** — Odoo 19 returns
  `list[tuple]`; the old code read the result like a dict (`.get()`),
  failed on every call and silently fell back to in-memory aggregation
  (full record load). Now reads positionally.
- **Sparklines honour `value_multiplier`** — the mini-trend chart under
  income KPIs (credit-negative balances × -1) previously plotted raw
  negative values, contradicting the positive KPI number above it.

## [19.0.1.7.6] — 2026-09-07

### Fixed
- **Accounting KPIs now read the real data shape** — the seeded Revenue
  (MTD/YTD), Expenses (YTD), Net Income (YTD), AR/AP Aging > 90 Days,
  Overdue Invoices, Unpaid Invoices and 12-month revenue-trend widgets
  all queried `account.move` filtered on `move_type` = out_invoice /
  in_invoice. The migrated Unisoft accounting data (27k+ lines) is
  posted entirely as `entry`-type journal moves — no invoice records
  exist — so every one of those KPIs rendered 0. The widgets now
  aggregate `account.move.line` by `account_id.account_type`:
  revenue from income accounts, expenses from expense accounts,
  net income across all P&L types, aging from open
  (unreconciled) receivable/payable lines with a date_maturity → date
  fallback. Income/payable balances are credit-negative, so those
  widgets carry `value_multiplier = -1` to display positive figures.
- **Charts honour `value_multiplier`** — `_compute_chart_value` now
  applies the multiplier to every chart row (previously only the main
  KPI number was multiplied), keeping income-account trend bars
  positive and consistent with the KPI.
- Post-migration `19.0.1.7.6` applies the new configuration to
  existing widget records (matched by XML ID, falling back to
  dashboard-type + title) and clears their stale all-zero caches.
  Idempotent; CRM-dependent widgets (Sales Pipeline, Sales Dashboard
  lead KPIs) are intentionally untouched — the `crm` module is not
  installed on this deployment.

## [19.0.1.7.5] — 2026-09-02

### Changed
- **One shared dashboard per type (multi-company redesign)** — 19.0.1.7.4
  cloned each seeded dashboard into every company, which made the BI menu
  show every dashboard once PER company ("Executive Dashboard" ×3 on a
  three-company database). Dashboards are now shared records
  (`company_id = False`, the standard Odoo convention): every company's
  users open the SAME dashboard and the menu shows each dashboard once.
- **Widget data is scoped per viewer by company** — new
  `usl.bi.dashboard.widget._get_company_scope_domain()` restricts every
  widget query (KPI value, charts, trends, sparklines, timelines,
  drill-down domains) to the requesting user's allowed companies
  (`res.users.company_ids`):
  an employee with one company sees only that company's data; a user
  granted two companies sees both; GM/Chairman/HR granted all three see
  everything; BI administrators see every company. This is also the
  explicit guard for the `sudo()` model-ACL fallback path, where the
  target model's native record rules no longer apply.
- **Record rules use the shared-company pattern** —
  `['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]`
  on dashboards and widgets, so shared dashboards are readable from any
  company while company-owned dashboards stay isolated. The per-user
  assignment rule (`user_ids in user.id`) still gates non-admin access.
- The shared widget cache (`cached_value`) is only written for
  company-global views, so a company-limited computation can no longer
  poison the cache. Drill-down actions with static domains are suppressed
  for scoped users (the renderer falls back to the scoped domain).

### Fixed
- Post-migration `19.0.1.7.5` undoes the 19.0.1.7.4 per-company cloning:
  it merges each clone's user assignments into the shared template,
  deletes the clones (their menus/actions go with them) and clears the
  templates' `company_id`. Idempotent; user-built dashboards with
  distinct names are never touched.
- **BI administrators can administer dashboards again** — the
  "assigned users only" ir.rule left `perm_write/create/unlink` unset,
  and ir.rule permission fields default to TRUE, so the rule also
  restricted WRITE access for every BI Viewer — including BI
  Administrators, who inherit the viewer group. An admin could not
  assign users to a dashboard they were not themselves assigned to
  (`AccessError: write` on `usl.bi.dashboard`). Both assignment rules
  (dashboard + widget) are now explicitly read-only; write access is
  governed purely by ir.model.access.
- **Company-scope cache guard no longer trivially True** —
  `_is_global_company_view()` searched `res.company` without `sudo()`,
  so the core employee rule silently restricted the search to the
  viewer's own companies and every check returned True: a
  company-limited computation could overwrite the shared widget cache.
- **Trend comparison no longer mixes scopes** — the KPI trend
  percentage was recomputed against the SHARED cached value even for
  scoped viewers, letting a company-limited viewer reconstruct the
  all-company figure. The freshly computed scoped value is now passed
  through to `_compute_trend_data`.
- **Drill-down actions kept for company-global viewers** — pre-configured
  drill-down actions were suppressed for EVERY scoped viewer; they are
  now suppressed only when an active scope actually narrows the data
  (employee scope, or a company scope below company-global).
- **Plain-user widget queries pin the full company set** —
  `_get_dashboard_widgets` now computes non-sudo widgets with
  `allowed_company_ids = user.company_ids`, so the numbers match the
  sudo fallback even when the company switcher narrowed `env.companies`
  to a single active company.
- **Cached widget values hidden from non-admin UI** — `cached_value`
  fields/pages are now restricted to the BI Administrator group (they
  hold all-company aggregates a scoped viewer must not see).
- `get_dashboard_by_type()` prefers the shared dashboard of a type over
  some other company's owned record.

## [19.0.1.7.4] — 2026-09-02

### Fixed
- **Multi-company access error for BI Administrators** — the global
  `BI Dashboard: Company-scoped` ir.rule applied to every user (including
  admin) because its `groups` field was empty. The companion
  `administrators see all` rule sat on `group_usl_bi_admin` only, but
  Odoo ANDs applicable rules together, so the company restriction still
  blocked admin from opening dashboards in companies outside their
  `company_ids`. Switched to a Python bypass in each BI model
  (`usl.bi.dashboard`, `usl.bi.dashboard.widget`,
  `usl.bi.custom.report`, `usl.bi.scheduled.report`) via the Odoo 19
  access hooks `_check_access` / `_search` (the old `_apply_ir_rules`
  hook was removed in Odoo 18+) and dropped the ineffective `admin_all`
  XML rules.

### Added
- Post-migration `19.0.1.7.4` that:
  1. Purges the obsolete `rule_usl_bi_dashboard_admin_all` and
     `rule_usl_bi_widget_admin_all` records from existing databases.
  2. Clones the install-company default dashboards (Executive, Financial,
     Project, Sales, Management, CRM, Employee) into every other
     company that does not already have an active dashboard of that
     type, so the per-company dashboard grid is fully populated after
     upgrade.

## [19.0.1.3.0] — 2026-06-24

> **Note:** Version synced to match `__manifest__.py` (19.0.1.3.0). Detailed changes
> between 19.0.1.0.0 and 19.0.1.3.0 to be documented by the development team.

## [19.0.1.0.0] — 2026-06-24

### Added
- Initial module structure following UniSoft Platform development standards
- `usl.bi.dashboard.base` — abstract framework: widget registry, data source abstraction, EM filter builder, freshness check
- `usl.bi.dashboard` model — 10 role-based dashboards seeded as data records
- `usl.bi.dashboard.widget` model — configurable KPI widgets with aggregation, chart types, drill-down, EM-filterable flag
- `usl.bi.custom.report` model — self-service saved reports from the report builder
- `usl.bi.scheduled.report` model — report distribution with schedule, recipients, format, state machine
- `usl.bi.grafana.config` model — Grafana iframe embed with Keycloak SSO
- Report Builder wizard — drag-and-drop fields/filters/groupings with preview and save
- Export wizard — CSV, Excel (xlsx), PDF export
- 3 scheduled actions: report dispatch, data freshness check, OSS data pull
- Full security: 5 groups (Viewer, Analyst, Admin, Executive, Financial), 10 ACL entries, 4 record rules
- OWL dashboard renderer component with responsive CSS grid
- 30 unit tests across 3 test classes
- 70+ Bangla translations
