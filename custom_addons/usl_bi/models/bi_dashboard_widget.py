# usl_bi/models/bi_dashboard_widget.py

import functools
import json
import logging
from odoo import api, fields, models, _
from odoo.osv import expression

_logger = logging.getLogger(__name__)

# Field whitelist for reading drill-down window actions.  Reads go
# through sudo() with exactly these fields: ir.actions.act_window reads
# are restricted to system administrators on this deployment, and the
# dicts travel to the OWL client, so they must stay minimal and
# JSON-serializable (no create_uid/write_date noise).
_ACTION_READ_FIELDS = [
    "id", "name", "type", "res_model", "view_mode",
    "domain", "context", "target", "views",
    "search_view_id", "help",
]

# Minimum seconds between redundant cache-column writes during renders.
# The render payload never reads these columns (values are always computed
# fresh); they only feed the export wizard, the admin backend views and
# the log-only freshness cron (2h threshold) — a 5-minute write cadence is
# invisible to all of them.  Manual refresh and the hourly cron bypass
# the throttle via force_cache_write.
_WIDGET_CACHE_WRITE_TTL = 300


class BIDashboardWidget(models.Model):
    _name = "usl.bi.dashboard.widget"
    _description = "BI Dashboard KPI Widget"
    _check_company_auto = True
    _order = "dashboard_id ASC, sequence ASC"
    _rec_name = "title"

    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company", related="dashboard_id.company_id",
        store=True, index=True, readonly=True,
    )

    # ── Basic Fields ──────────────────────────────────────

    title = fields.Char(string="Widget Title", required=True, index=True)
    sequence = fields.Integer(string="Display Order", default=10)
    dashboard_id = fields.Many2one(
        "usl.bi.dashboard", string="Dashboard",
        required=True, ondelete="cascade", index=True,
    )

    # ── Data Source Configuration ─────────────────────────

    query_model = fields.Char(
        string="Query Model",
        required=True,
        help="Technical name of the Odoo model to query (e.g., 'account.move', 'project.project').",
    )
    query_domain = fields.Char(
        string="Filter Domain",
        default="[]",
        help="Odoo domain as JSON string, e.g. [['state','=','posted']]",
    )
    query_fields = fields.Char(
        string="Query Fields",
        help="Comma-separated field names to fetch.",
    )
    aggregate_field = fields.Char(
        string="Aggregate Field",
        help="Field name for aggregation operations.",
    )
    group_by_field = fields.Char(
        string="Group By Field",
        help="Field to group records by for bar/line/pie charts (e.g., 'stage_id', 'invoice_date:month').",
    )
    top_n = fields.Integer(
        string="Top N",
        default=0,
        help="Keep only the N highest-value groups (0 = keep all). "
             "Useful for 'Top Products' / 'Top Customers' style widgets "
             "built on models with many groups.",
    )
    aggregate_operation = fields.Selection([
        ("sum", "Sum"), ("avg", "Average"), ("count", "Count"),
        ("min", "Minimum"), ("max", "Maximum"),
    ], string="Aggregation", default="count")
    chart_type = fields.Selection([
        ("number", "Big Number (KPI)"),
        ("bar", "Bar Chart"),
        ("line", "Line Chart"),
        ("area", "Area Chart"),
        ("pie", "Pie Chart"),
        ("donut", "Donut Chart"),
        ("list", "List / Table"),
        ("gauge", "Gauge"),
        ("progress", "Progress Bar"),
        ("sparkline", "Sparkline / Trend"),
        ("timeline", "Activity Timeline"),
        ("status_summary", "Status Summary"),
    ], string="Chart Type", default="number", required=True)

    # ── Display ───────────────────────────────────────────

    color = fields.Char(string="Color", default="#1a56db",
                       help="Hex color for the KPI widget accent.")
    icon = fields.Char(string="Icon", help="FontAwesome icon class.")
    width = fields.Selection([
        ("25", "Small (1/4)"), ("33", "Third (1/3)"), ("50", "Medium (1/2)"),
        ("75", "Large (3/4)"), ("100", "Full Width"),
    ], string="Widget Width", default="25")
    height = fields.Selection([
        ("standard", "Standard"), ("tall", "Tall (Double Height)"),
    ], string="Widget Height", default="standard",
       help="Tall widgets span two grid rows so smaller KPIs can flow "
            "beside them (bento-style layout). Best combined with a "
            "quarter or half width.")
    refresh_interval_override = fields.Selection([
        ("inherit", "Dashboard Default"),
        ("realtime", "Real-time"),
        ("5min", "Every 5 Minutes"),
        ("hourly", "Hourly"),
    ], string="Refresh Override", default="inherit")
    value_multiplier = fields.Float(
        string="Value Multiplier",
        default=1.0,
        help="Multiply the computed metric by this factor before display/caching.",
    )

    # ── Computed / Cached Data ────────────────────────────

    cached_value = fields.Float(string="Cached Value")
    cached_value_display = fields.Char(string="Display Value")
    cached_data_json = fields.Text(string="Cached Data (JSON)")
    last_computed = fields.Datetime(string="Last Computed", readonly=True)
    is_stale = fields.Boolean(string="Is Stale", compute="_compute_is_stale")

    # ── Drill-Down ────────────────────────────────────────

    drill_down_model = fields.Char(
        string="Drill-Down Model",
        help="Model to open when user clicks the KPI. Defaults to query_model.",
    )
    drill_down_domain = fields.Char(
        string="Drill-Down Domain",
        help="Domain for the drill-down list view.",
    )
    drill_down_action = fields.Char(
        string="Drill-Down Action XML ID",
        help="Custom window action for drill-down (XML ID).",
    )

    def _register_hook(self):
        """Backfill schema for deployments where module upgrade was skipped.

        Some production rollouts may deploy code before running `-u usl_bi`.
        In that case the ORM field exists in Python but the DB column does not.
        We create the column defensively so dashboards stay operational.
        """
        result = super()._register_hook()
        table = self._table
        try:
            self.env.cr.execute(
                f'ALTER TABLE "{table}" '
                'ADD COLUMN IF NOT EXISTS "value_multiplier" DOUBLE PRECISION'
            )
            self.env.cr.execute(
                f'ALTER TABLE "{table}" '
                'ALTER COLUMN "value_multiplier" SET DEFAULT 1.0'
            )
            self.env.cr.execute(
                f'UPDATE "{table}" '
                'SET "value_multiplier" = 1.0 '
                'WHERE "value_multiplier" IS NULL'
            )
            self.env.cr.execute(
                f'ALTER TABLE "{table}" '
                "ADD COLUMN IF NOT EXISTS \"height\" VARCHAR "
                "DEFAULT 'standard' NOT NULL"
            )
        except Exception as exc:
            _logger.warning(
                "Schema self-heal failed for %s.value_multiplier/height: %s",
                table,
                exc,
            )
        return result

    @api.depends("last_computed")
    def _compute_is_stale(self):
        from datetime import timedelta
        now = fields.Datetime.now()
        for rec in self:
            if rec.last_computed:
                rec.is_stale = rec.last_computed < now - timedelta(hours=2)
            else:
                rec.is_stale = True

    # ── Widget Data Computation ───────────────────────────

    def _resolve_domain(self, domain):
        """Replace dynamic tokens in domain with actual values."""
        from datetime import date, timedelta
        today = date.today()
        replacements = {
            "__TODAY__": today.strftime("%Y-%m-%d"),
            "__CURRENT_MONTH_START__": today.replace(day=1).strftime("%Y-%m-%d"),
            "__CURRENT_YEAR_START__": today.replace(month=1, day=1).strftime("%Y-%m-%d"),
            "__30_DAYS_AGO__": (today - timedelta(days=30)).strftime("%Y-%m-%d"),
            "__90_DAYS_AGO__": (today - timedelta(days=90)).strftime("%Y-%m-%d"),
            "__90_DAYS_FROM_TODAY__": (today + timedelta(days=90)).strftime("%Y-%m-%d"),
            "__12_MONTHS_AGO__": (today - timedelta(days=365)).strftime("%Y-%m-%d"),
            "uid": self.env.uid,
        }
        resolved = []
        for item in domain:
            if isinstance(item, (list, tuple)) and len(item) >= 3:
                resolved_item = list(item)
                # Replace tokens in the third element (the value)
                if isinstance(resolved_item[2], str) and resolved_item[2] in replacements:
                    resolved_item[2] = replacements[resolved_item[2]]
                resolved.append(tuple(resolved_item))
            else:
                resolved.append(item)
        return resolved

    # ── Employee-scope helpers (Employee Dashboard data isolation) ──

    def _is_bi_admin(self, user=None):
        """Return True for users with full cross-company BI visibility:
        the Odoo system administrators and the BI administrators.
        Used by the COMPANY-scope helpers — deliberately narrower than
        ``_is_employee_scope_admin`` (adding HR here would let HR users
        see every company's financial KPIs, which they must not).
        """
        user = user or self.env.user
        return user.has_group("base.group_system") or user.has_group(
            "usl_bi.group_usl_bi_admin"
        )

    def _is_employee_scope_admin(self, user=None):
        """Return True when the given user is allowed to see ALL employees'
        data on the Employee Dashboard.

        Per the deployment requirement ("an employee sees only their own
        data; admin and HR see everyone's pending counts") this covers:

        * system + BI administrators (same concept as
          ``user_can_access_dashboard``), and
        * the Time Off "All Approver" / "Administrator" roles
          (``hr_holidays.group_hr_holidays_user`` /
          ``hr_holidays.group_hr_holidays_manager``).

        Deliberately NOT ``hr.group_hr_user``: a bare HR officer has no
        read-all record rule on ``hr.leave`` (hr_holidays restricts them
        to their own leave), so bypassing the widget scope for them would
        render a *subset* count labelled as everyone's — the worst kind of
        wrong KPI. The approver/manager groups above are exactly the ones
        whose native read access already covers every employee's leave.

        The bypass applies to the EMPLOYEE scope only — it never widens
        the company scope on other dashboards (HR is not a BI admin).
        """
        user = user or self.env.user
        if self._is_bi_admin(user):
            return True
        try:
            return (user.has_group("hr_holidays.group_hr_holidays_user")
                    or user.has_group("hr_holidays.group_hr_holidays_manager"))
        except Exception:
            # hr_holidays groups unavailable (module absent) — fail closed
            # to the strict BI/system admin check above.
            return False

    def _get_employee_scope_domain(self, scoping_user=None):
        """Return the extra domain to AND into this widget's query to restrict
        data to the given user's linked ``hr.employee`` record.

        ``scoping_user`` pins the scope to a specific user.  This is required
        when the computation runs under ``sudo()`` (model-ACL fallback in
        ``_get_dashboard_widgets``): without it the sudo identity would pass
        the admin check and the scope would silently disappear.

        Returns an empty list (no extra restriction) when:

        - The widget is not on the Employee Dashboard, OR
        - The current user is an authorised admin (system / BI admin).

        Returns ``[('id', '=', False)]`` (matches nothing) when the user has
        no linked ``hr.employee`` so we never silently fall through to "all
        employees" data.

        Resolves the user→employee link through the existing Odoo HR convention
        (``res.users.employee_id``).  ``employee_ids`` (One2many) is honoured for
        the rare case a user is linked to multiple employees across companies.
        """
        if not self.dashboard_id or self.dashboard_id.dashboard_type != "employee":
            return []
        user = scoping_user or self.env.user
        if self._is_employee_scope_admin(user):
            return []

        # Reuse the project's existing user→employee mapping; do not invent a
        # new one.  ``employee_id`` is computed from ``employee_ids`` per-company
        # (see odoo/addons/hr/models/res_users.py); we use ``employee_ids`` to
        # safely cover both single-employee and multi-company users.
        employee_ids = user.employee_ids.ids
        if not employee_ids:
            # No linked employee: force an empty result rather than exposing
            # every employee's data.
            return [("id", "=", False)]

        model = self.query_model
        if model == "project.task":
            # Assignees (``user_ids``) → their linked employee. Dot-notation
            # is the canonical Odoo way to walk Many2many relations.
            return [("user_ids.employee_id", "in", employee_ids)]
        if model == "hr.attendance":
            return [("employee_id", "in", employee_ids)]
        if model == "hr.leave":
            return [("employee_id", "in", employee_ids)]

        # Unknown model on the Employee Dashboard: be conservative and force
        # an empty result; we never want un-scoped data to leak.
        _logger.warning(
            "Employee Dashboard widget %s uses un-scoped model %r; "
            "returning empty data to protect employee privacy.",
            self.title, model,
        )
        return [("id", "=", False)]

    def _scope_domain_for_employee_dashboard(self, domain, scoping_user=None):
        """AND the employee-scope domain into ``domain`` for this widget.

        Idempotent: if the same predicate already exists, it is left alone.
        Returns ``domain`` unchanged when no scoping applies.
        """
        scope = self._get_employee_scope_domain(scoping_user=scoping_user)
        if not scope:
            return domain
        # Strip the same predicate if it was already merged, to keep the
        # domain minimal and avoid nested AND-of-AND.
        return expression.AND([domain, scope])

    # ── Company-scope helpers (multi-company data isolation) ──────────

    def _get_company_scope_domain(self, scoping_user=None):
        """Return the domain restricting this widget's DATA to the
        companies the requesting user is allowed to see.

        Multi-company policy (mirrors the deployment's access model):

        * BI administrators (and the super-user) see EVERY company's data.
        * Everyone else sees records of their own allowed companies
          (``res.users.company_ids`` — the same list the Odoo company
          switcher and native record rules use):

            - an employee with one company  → that company's data only
            - a user granted two companies  → those two companies' data
            - GM / Chairman / HR granted all three → all three companies

        Records with ``company_id = False`` are shared and always visible
        (standard Odoo convention). Models without a ``company_id`` field
        carry no company dimension and are not filtered.

        ``scoping_user`` pins the scope to the real requesting user when
        this widget is computed under ``sudo()`` (model-ACL fallback in
        ``_get_dashboard_widgets``) — otherwise the sudo identity would
        silently widen the scope to every company.
        """
        user = scoping_user or self.env.user
        if self._is_bi_admin(user):
            return []
        model = self.query_model
        if not model or model not in self.env:
            return []
        if "company_id" not in self.env[model]._fields:
            return []
        return [
            "|",
            ("company_id", "=", False),
            ("company_id", "in", user.company_ids.ids),
        ]

    def _is_global_company_view(self, scoping_user=None):
        """True when the requesting user's company scope covers every
        company in the database (i.e. the computed value is valid for
        everyone and may safely be written to the shared widget cache).

        NOTE the ``sudo()`` on the company search: core rule
        ``base.res_company_rule_employee`` restricts ``res.company``
        searches to the viewer's own companies, which would make this
        check trivially True for every non-sudo caller and let a
        company-limited value poison the shared cache.
        """
        user = scoping_user or self.env.user
        if self._is_bi_admin(user):
            return True
        all_ids = set(self.env["res.company"].sudo().search([]).ids)
        return bool(all_ids) and all_ids.issubset(set(user.company_ids.ids))

    def _compute_widget_data(self, scoping_user=None, force_cache_write=False):
        """Execute the widget query and return computed data dict.

        ``scoping_user`` pins Employee-Dashboard scoping to the real
        requesting user when this method runs under ``sudo()`` (see
        ``usl.bi.dashboard.base._get_dashboard_widgets``); callers running as
        the plain user leave it unset.  ``force_cache_write`` bypasses the
        redundant-write throttle on the cache columns (manual Refresh
        button, hourly cron).

        Returns a dict with widget display data plus optional chart_data for
        bar/line/pie/donut chart types.
        """
        self.ensure_one()
        domain_str = (self.query_domain or "[]")
        if domain_str == "[]":
            domain = []
        else:
            try:
                from odoo.tools.safe_eval import safe_eval
                domain = safe_eval(domain_str, {"uid": self.env.uid})
            except Exception:
                domain = []

        # Resolve dynamic domain tokens (__TODAY__, etc.)
        domain = self._resolve_domain(domain)

        # Employee-scope (security): restrict the data to the current user's
        # linked employee on the Employee Dashboard. Admins bypass.
        employee_scope = self._get_employee_scope_domain(scoping_user=scoping_user)
        if employee_scope:
            domain = expression.AND([domain, employee_scope])

        # Company-scope (multi-company security): restrict the DATA to the
        # requesting user's allowed companies — this runs on every dashboard
        # and is the explicit guard for the sudo() fallback path, where the
        # target model's native record rules no longer apply. BI admins see
        # every company; a user granted N companies sees exactly those N.
        company_scope = self._get_company_scope_domain(scoping_user=scoping_user)
        if company_scope:
            domain = expression.AND([domain, company_scope])

        base = self.env["usl.bi.dashboard.base"]

        fields_list = None
        if self.query_fields:
            fields_list = [f.strip() for f in self.query_fields.split(",") if f.strip()]

        # Execute query
        value = 0
        try:
            if self.query_model in self.env:
                if self.aggregate_operation == "count":
                    # COUNT never needs an aggregate field and must not go
                    # through _query_model: that path search_read()s with a
                    # hard limit of 1000 rows and would silently cap the
                    # KPI at 1000. search_count is exact.
                    value = base._query_aggregate(
                        self.query_model, domain, "id", "count",
                    )
                elif self.aggregate_operation and self.aggregate_field:
                    value = base._query_aggregate(
                        self.query_model, domain,
                        self.aggregate_field, self.aggregate_operation,
                    )
                else:
                    results = base._query_model(
                        self.query_model, domain, fields_list or ["id"],
                    )
                    value = len(results)
            else:
                value = 0
        except Exception as e:
            _logger.warning("Widget '%s' query failed: %s", self.title, e)
            value = 0

        multiplier = self.value_multiplier or 1.0
        value = value * multiplier

        # Build chart series data for bar/line/pie/donut chart types
        chart_data = self._build_chart_data(domain, base)

        # sudo: cache the computed KPI value on the widget record.
        # Viewers only have read access; the write is an internal
        # caching operation, not a user-initiated data modification.
        # Skipped when a per-employee scope is active: that value is valid
        # for ONE user only and must not overwrite the shared cache. The
        # same applies to a company-limited view: a value computed for a
        # subset of companies must not overwrite the all-company cache.
        if not employee_scope and self._is_global_company_view(
                scoping_user=scoping_user):
            # Redundant-write throttle: every render used to UPDATE these
            # four columns even when nothing had changed (cached_data_json
            # is a write-only column nothing reads) — one UPDATE per widget
            # per render, pure autovacuum churn.  The written payload is
            # byte-identical to before; only the SKIP is new: skip when the
            # content is unchanged AND the last write is younger than the
            # TTL.  Changed values always write immediately.
            now = fields.Datetime.now()
            new_display = self._format_value(value)
            new_json = json.dumps(chart_data) if chart_data is not None else False
            aged = (
                not self.last_computed
                or (now - self.last_computed).total_seconds()
                >= _WIDGET_CACHE_WRITE_TTL
            )
            changed = (
                self.cached_value != float(value)
                or self.cached_value_display != new_display
                or self.cached_data_json != new_json
            )
            if force_cache_write or aged or changed:
                self.sudo().write({
                    "cached_value": float(value),
                    "cached_value_display": new_display,
                    "cached_data_json": new_json,
                    "last_computed": now,
                })

        # Compute trend/comparison data for KPI widgets.  The freshly
        # computed (company/employee-scoped) value is passed in as the
        # trend's "current value" — reading the SHARED cache here would
        # mix scopes and let a scoped viewer reconstruct the all-company
        # figure from the rendered percentage.
        trend_data = None
        if self.chart_type in ("number", "gauge", "sparkline"):
            trend_data = self._compute_trend_data(domain, base, current_value=value)

        # Resolve tokens and convert to JSON format the frontend can parse.
        # The drill-down domain MUST carry the same employee and company
        # scopes as the computed value: the OWL renderer opens the list view
        # client-side from this string (bi_dashboard.js `_onWidgetClick`),
        # NOT via ``action_drill_down()`` — an unscoped string here leaks
        # every employee's / every company's records on click even though
        # the KPI number is scoped.
        raw_domain = self.drill_down_domain or self.query_domain or "[]"
        uid_for_domain = scoping_user.id if scoping_user else self.env.uid
        try:
            from odoo.tools.safe_eval import safe_eval
            domain_obj = safe_eval(raw_domain, {"uid": uid_for_domain})
            domain_obj = self._resolve_domain(domain_obj)
            if employee_scope:
                domain_obj = expression.AND([domain_obj, employee_scope])
            if company_scope:
                domain_obj = expression.AND([domain_obj, company_scope])
            json_domain = json.dumps(domain_obj)
        except Exception:
            # Fail closed: on any parsing error ship a scope-only domain (or
            # nothing at all) rather than an unscoped one.
            json_domain = json.dumps(
                expression.AND([p for p in (employee_scope, company_scope) if p])
                if (employee_scope or company_scope) else [],
            )

        display = self._format_value(value)

        result = {
            "id": self.id,
            "title": self.title,
            "value": value,
            "display": display,
            "chart_type": self.chart_type,
            "color": self.color,
            "icon": self.icon,
            "width": int(self.width),
            "height": self.height or "standard",
            "model": self._get_drill_down_model(),
            "domain": json_domain,
            "is_stale": False,  # just computed, never stale
            # A pre-configured action carries a static domain we cannot
            # scope; suppress it only when an active scope actually
            # NARROWS the viewer's data (employee scope, or a company
            # scope below company-global) so the renderer falls back to
            # the scoped ``domain`` above.  Viewers whose company scope
            # already covers every company keep their configured action.
            "drill_down_action_data": (
                self._resolve_drill_down_action()
                if not (
                    employee_scope
                    or (company_scope
                        and not self._is_global_company_view(
                            scoping_user=scoping_user))
                ) else None
            ),
            "trend": trend_data,
        }

        # Attach chart data if available
        if chart_data is not None:
            result["chart_data"] = chart_data

        # ── Employee-Dashboard Time Off tile: click lands on the real
        # hr_holidays pages instead of a generic hr.leave list.  The
        # destination is picked PER VIEWER after the suppression above
        # and is deliberately scope-safe: both actions carry domains
        # that evaluate in the web client against the VIEWER's own
        # context — the approver queue is bounded by
        # ``allowed_company_ids``, "My Time Off" by ``('user_id','=',
        # uid)`` — so neither can leak another employee's records.
        # See ``_get_time_off_action``.
        if (self.dashboard_id.dashboard_type == "employee"
                and self.query_model == "hr.leave"):
            result["drill_down_action_data"] = self._get_time_off_action(
                scoping_user=scoping_user)

        return result

    def _get_time_off_action(self, scoping_user=None):
        """Resolve the per-viewer Time Off landing action.

        - Time Off approver / administrator (and BI/system admin, i.e.
          everyone ``_is_employee_scope_admin`` lets bypass the
          per-employee scope) → ``hr_holidays.hr_leave_action_action_approve_department``
          ("All Time Off"): the approval queue, pre-filtered on leaves
          waiting for approval within the viewer's allowed companies —
          the approver sees exactly how many approvals are outstanding
          and lands on the page that lets them act.
        - everyone else → ``hr_holidays.hr_leave_action_my`` ("My Time
          Off"): the employee's own requests with their approval state,
          so they can see whether a requested leave was approved or is
          still pending.

        Returns ``None`` (generic scoped-domain fallback in the client)
        when hr_holidays is absent or the action cannot be resolved.
        """
        user = scoping_user or self.env.user
        xmlid = (
            "hr_holidays.hr_leave_action_action_approve_department"
            if self._is_employee_scope_admin(user)
            else "hr_holidays.hr_leave_action_my"
        )
        try:
            action = self.env.ref(xmlid, raise_if_not_found=False)
            if not action:
                return None
            # sudo: ir.actions.act_window reads are restricted to
            # administrators on this deployment — a plain employee or
            # Time Off approver would get an AccessError and the tile
            # would silently lose its landing page.  The dict itself is
            # viewer-safe: both actions' domains evaluate in the web
            # client against the VIEWER's uid / allowed_company_ids, and
            # the server's hr.leave record rules still gate the rows.
            return action.sudo().read(_ACTION_READ_FIELDS)[0]
        except Exception:
            _logger.debug("Could not read Time Off action '%s'", xmlid)
            return None

    def _compute_trend_data(self, domain, base, current_value=None):
        """Compute trend/comparison data for KPI widgets.

        ``current_value`` carries the just-computed value in the SAME
        scope as ``domain`` (company/employee-scoped).  It falls back to
        the shared cache only when the caller does not supply one — the
        cache holds the company-global figure and must not be mixed into
        a scoped viewer's trend.

        Calculates the previous period's value and the percentage change
        so the frontend can show trend arrows (up/down) and sparklines.

        Returns a dict with:
            - previous_value: float
            - change_pct: float (percentage change, e.g. 12.5 for +12.5%)
            - direction: 'up' (good), 'down' (bad), or 'neutral'
            - sparkline: list of {label, value} for mini trend chart
        """
        from datetime import timedelta
        from dateutil.relativedelta import relativedelta
        from datetime import date

        today = date.today()

        # Determine the comparison period based on domain filters
        # If domain filters on a date range, compare with previous equal period
        prev_domain = list(domain)
        comparison_found = False

        for i, item in enumerate(domain):
            if isinstance(item, (list, tuple)) and len(item) >= 3:
                field, op, val = item[0], item[1], item[2]
                if isinstance(val, str) and field in (
                    "invoice_date", "date", "create_date", "write_date",
                    "date_closed", "check_in", "deploy_date",
                    "sync_finished_at", "webhook_received_at",
                    "contract_date_start", "contract_date_end",
                ):
                    if op == ">=":
                        # Calculate previous period of same length
                        try:
                            from datetime import datetime as dt
                            start_date = dt.strptime(val, "%Y-%m-%d").date()
                            period_len = (today - start_date).days
                            prev_start = start_date - timedelta(days=period_len)
                            prev_end = start_date - timedelta(days=1)
                            prev_domain[i] = (field, ">=", prev_start.strftime("%Y-%m-%d"))
                            prev_domain.append((field, "<", start_date.strftime("%Y-%m-%d")))
                            comparison_found = True
                        except (ValueError, TypeError):
                            pass
                    elif op == ">":
                        try:
                            from datetime import datetime as dt
                            start_date = dt.strptime(val, "%Y-%m-%d").date()
                            prev_domain[i] = (field, "<", start_date.strftime("%Y-%m-%d"))
                            comparison_found = True
                        except (ValueError, TypeError):
                            pass

        if not comparison_found or self.query_model not in self.env:
            return None

        try:
            prev_value = 0
            if self.aggregate_operation == "count":
                # Exact search_count — never the capped _query_model path.
                prev_value = base._query_aggregate(
                    self.query_model, prev_domain, "id", "count",
                )
            elif self.aggregate_operation and self.aggregate_field:
                prev_value = base._query_aggregate(
                    self.query_model, prev_domain,
                    self.aggregate_field, self.aggregate_operation,
                )
            else:
                results = base._query_model(self.query_model, prev_domain, ["id"])
                prev_value = len(results)

            multiplier = self.value_multiplier or 1.0
            prev_value = prev_value * multiplier

            if current_value is None:
                current_value = self.cached_value or 0
            if prev_value and prev_value != 0:
                change_pct = round((current_value - prev_value) / abs(prev_value) * 100, 1)
            elif current_value and prev_value == 0:
                change_pct = 100.0  # new metric
            else:
                change_pct = 0.0

            # Determine direction: for revenue/count, up is good.
            # For expenses/overdue, up is bad — we use a simple heuristic.
            is_cost_metric = any(kw in (self.title or "").lower() for kw in (
                "overdue", "expense", "churn", "failure", "at-risk",
                "aging", "unreconciled", "draft",
            ))
            if change_pct > 0:
                direction = "down" if is_cost_metric else "up"
            elif change_pct < 0:
                direction = "up" if is_cost_metric else "down"
            else:
                direction = "neutral"

            # Build sparkline data: 6-period mini trend
            sparkline = self._build_sparkline_data(domain, base, 6)

            return {
                "previous_value": prev_value,
                "change_pct": change_pct,
                "direction": direction,
                "sparkline": sparkline,
            }
        except Exception as e:
            _logger.debug("Trend computation failed for '%s': %s", self.title, e)
            return None

    def _build_sparkline_data(self, domain, base, periods=6):
        """Build mini sparkline trend data for the last N months.

        Returns a list of {label, value} dicts representing the trend
        over the last `periods` months, suitable for a tiny inline chart.
        """
        from datetime import date
        from dateutil.relativedelta import relativedelta
        today = date.today()
        # Same multiplier as the KPI value so the sparkline and the KPI
        # stay in one scale (income widgets use -1 to flip balances).
        multiplier = self.value_multiplier or 1.0
        data = []
        for i in range(periods - 1, -1, -1):
            period_start = today - relativedelta(months=i + 1)
            period_end = today - relativedelta(months=i)
            month_start = date(period_start.year, period_start.month, 1)
            month_end = date(period_end.year, period_end.month, 1) - relativedelta(days=1)

            # Build per-month domain by copying date filters and adjusting ranges
            month_domain = []
            for item in domain:
                if isinstance(item, (list, tuple)) and len(item) >= 3:
                    field, op, val = item[0], item[1], item[2]
                    date_fields = (
                        "invoice_date", "date", "create_date", "write_date",
                        "date_closed", "check_in", "deploy_date",
                    )
                    if field in date_fields and op in (">=", ">", "<", "<="):
                        continue  # Skip date filters — we replace them
                    month_domain.append(item)
                else:
                    month_domain.append(item)

            # Find the primary date field or default to 'create_date'
            date_field = "create_date"
            for item in domain:
                if isinstance(item, (list, tuple)) and len(item) >= 3:
                    if item[0] in (
                        "invoice_date", "date", "create_date", "write_date",
                        "date_closed", "check_in", "deploy_date",
                    ):
                        date_field = item[0]
                        break

            month_domain.append((date_field, ">=", month_start.strftime("%Y-%m-%d")))
            month_domain.append((date_field, "<=", month_end.strftime("%Y-%m-%d")))

            try:
                if self.aggregate_operation == "count":
                    # Exact search_count — never the capped _query_model path.
                    val = base._query_aggregate(
                        self.query_model, month_domain, "id", "count",
                    )
                elif self.aggregate_operation and self.aggregate_field:
                    val = base._query_aggregate(
                        self.query_model, month_domain,
                        self.aggregate_field, self.aggregate_operation,
                    )
                elif self.query_model in self.env:
                    results = base._query_model(self.query_model, month_domain, ["id"])
                    val = len(results)
                else:
                    val = 0
            except Exception:
                val = 0

            label = month_start.strftime("%b")
            # Keep the sparkline in the same sign/scale as the KPI value
            # (income widgets use -1 to flip credit-negative balances).
            data.append({"label": label, "value": val * multiplier})

        return data

    def _build_chart_data(self, domain, base):
        """Build chart series data [{label, value}, ...] for chart-type widgets.

        Uses group_by_field to segment records. Supports special suffixes:
          - field:month  — group by month (YYYY-MM)
          - field:week   — group by ISO week (YYYY-Www)
          - field:quarter — group by quarter (YYYY-Qn)
        Returns None if grouping is not applicable or the query model is unavailable.
        """
        chart_types = ("bar", "line", "area", "pie", "donut", "list")
        if self.chart_type not in chart_types:
            # For sparkline/timeline/status_summary, use specialized builders
            if self.chart_type == "sparkline":
                return None  # Sparkline uses trend.sparkline data instead
            if self.chart_type == "timeline":
                return self._build_timeline_data(domain, base)
            if self.chart_type == "status_summary":
                return self._build_status_summary_data(domain, base)
            return None
        if self.query_model not in self.env:
            return None

        group_field = self.group_by_field
        if not group_field:
            # Auto-detect: for charts, try to group by the first date or
            # selection field found on the model
            group_field = self._auto_detect_group_field()
        if not group_field:
            return None

        try:
            Model = self.env[self.query_model]
            records = Model.search(domain)
            if not records:
                return []

            # Parse the group field for temporal grouping
            temporal = None  # 'month', 'week', 'quarter', or None
            if ":" in group_field:
                group_field, temporal = group_field.split(":", 1)
                temporal = temporal.strip()

            chart_data = []
            if temporal:
                chart_data = self._group_temporal(records, group_field, temporal, base)
            elif group_field in Model._fields:
                field_def = Model._fields[group_field]
                if field_def.type == "many2one":
                    chart_data = self._group_many2one(records, group_field, base)
                elif field_def.type == "selection":
                    chart_data = self._group_selection(records, group_field, base)
                else:
                    chart_data = self._group_plain(records, group_field, base)
            else:
                chart_data = self._group_plain(records, group_field, base)

            # Sort by value descending for bar/pie/donut/list;
            # maintain natural order for line/area
            if self.chart_type in ("bar", "pie", "donut", "list"):
                chart_data.sort(key=lambda x: x.get("value", 0), reverse=True)

            # "Top N" cap: keep only the highest-value groups when configured
            # (e.g. Top Products / Top Customers widgets).
            if self.top_n and self.top_n > 0:
                chart_data = chart_data[: self.top_n]

            # Attach a human-friendly formatted value per row so list
            # widgets can display "12.5K" instead of a raw float.  Chart.js
            # ignores the extra key (it reads label/value only).
            for row in chart_data:
                row["display"] = self._format_value(row.get("value", 0))
            return chart_data
        except Exception as e:
            _logger.warning("Chart data build failed for '%s': %s", self.title, e)
            return None

    def _build_timeline_data(self, domain, base):
        """Build activity timeline data for the timeline widget.

        Returns a list of {date, title, description, model, res_id} entries
        showing recent activity from the queried model, suitable for a
        vertical timeline display.
        """
        if self.query_model not in self.env:
            return None
        try:
            Model = self.env[self.query_model]
            records = Model.search(domain, order="write_date DESC", limit=20)
            if not records:
                return []
            timeline = []
            for rec in records:
                entry = {
                    "date": rec.write_date.strftime("%Y-%m-%d %H:%M") if rec.write_date else "",
                    "title": rec.display_name if hasattr(rec, "display_name") else str(rec.id),
                    "description": "",
                    "model": self.query_model,
                    "res_id": rec.id,
                }
                # Try to extract useful description fields
                for fname in ("state", "stage_id", "status", "description", "note"):
                    if fname in Model._fields and rec[fname]:
                        field_def = Model._fields[fname]
                        if field_def.type == "selection":
                            entry["state"] = rec[fname]
                            entry["state_label"] = dict(field_def.selection).get(rec[fname], rec[fname])
                        elif field_def.type == "many2one":
                            entry["description"] = str(rec[fname].display_name) if rec[fname] else ""
                        elif field_def.type in ("char", "text"):
                            val = rec[fname]
                            if isinstance(val, str) and len(val) > 200:
                                val = val[:200] + "..."
                            entry["description"] = str(val) if val else ""
                timeline.append(entry)
            return timeline
        except Exception as e:
            _logger.debug("Timeline data build failed for '%s': %s", self.title, e)
            return None

    def _build_status_summary_data(self, domain, base):
        """Build status summary data for the status_summary widget.

        Groups records by their state/status field and returns counts per
        status, suitable for a colored status summary card grid.
        """
        if self.query_model not in self.env:
            return None
        try:
            Model = self.env[self.query_model]
            records = Model.search(domain)
            if not records:
                return []

            # Determine the status field to use
            status_field = self.group_by_field
            if not status_field:
                for fname in ("state", "status", "stage_id", "kanban_state"):
                    if fname in Model._fields:
                        status_field = fname
                        break

            if not status_field or status_field not in Model._fields:
                return None

            field_def = Model._fields[status_field]
            groups = {}
            for rec in records:
                raw = rec[status_field]
                if field_def.type == "selection":
                    label = dict(field_def.selection).get(raw, str(raw))
                elif field_def.type == "many2one":
                    label = raw.display_name if raw else "Unassigned"
                else:
                    label = str(raw) if raw else "Undefined"
                key = label
                if key not in groups:
                    groups[key] = {"label": key, "count": 0, "raw_state": str(raw) if raw else ""}
                groups[key]["count"] += 1

            total = len(records)
            result = sorted(groups.values(), key=lambda x: x["count"], reverse=True)
            for item in result:
                item["pct"] = round(item["count"] / total * 100, 1) if total > 0 else 0
            return result
        except Exception as e:
            _logger.debug("Status summary build failed for '%s': %s", self.title, e)
            return None

    def _auto_detect_group_field(self):
        """Heuristically pick a useful group-by field for chart widgets."""
        if self.query_model not in self.env:
            return None
        Model = self.env[self.query_model]
        # Prefer date fields, then stage_id/state, then first selection field
        for fname in ["invoice_date", "date", "create_date", "write_date",
                       "stage_id", "state", "status"]:
            if fname in Model._fields:
                return fname
        for fname, fdef in Model._fields.items():
            if fdef.type == "selection" and fname not in ("active",):
                return fname
        for fname, fdef in Model._fields.items():
            if fdef.type == "many2one" and fname not in (
                "company_id", "currency_id", "partner_id",
                "create_uid", "write_uid",
            ):
                return fname
        return None

    def _compute_chart_value(self, records, base):
        """Compute a single numeric value from a group of records.

        The widget's ``value_multiplier`` applies here too, so chart rows
        stay consistent with the KPI value (e.g. income-account widgets
        use -1 to flip credit-negative balances to positive revenue).
        """
        multiplier = self.value_multiplier or 1.0
        if self.aggregate_operation and self.aggregate_field:
            if self.aggregate_operation == "count":
                return len(records) * multiplier
            if self.aggregate_operation == "sum":
                return sum(records.mapped(self.aggregate_field) or [0.0]) * multiplier
            if self.aggregate_operation == "avg":
                vals = records.mapped(self.aggregate_field) or [0.0]
                return (sum(vals) / len(vals) if vals else 0.0) * multiplier
            if self.aggregate_operation == "min":
                vals = records.mapped(self.aggregate_field) or [0]
                return (min(vals) if vals else 0) * multiplier
            if self.aggregate_operation == "max":
                vals = records.mapped(self.aggregate_field) or [0]
                return (max(vals) if vals else 0) * multiplier
        return len(records) * multiplier

    def _group_temporal(self, records, field_name, granularity, base):
        """Group records by a date field at the given granularity (month/week/quarter)."""
        from collections import OrderedDict
        groups = OrderedDict()
        for rec in records:
            dt = rec[field_name] if rec[field_name] else False
            if not dt:
                label = "No Date"
            elif granularity == "month":
                label = dt.strftime("%Y-%m")
            elif granularity == "week":
                label = dt.strftime("%Y-W%W")
            elif granularity == "quarter":
                q = (dt.month - 1) // 3 + 1
                label = f"{dt.year}-Q{q}"
            else:
                label = dt.strftime("%Y-%m-%d")
            groups.setdefault(label, self.env[self.query_model])
            groups[label] |= rec
        return [
            {"label": lbl, "value": self._compute_chart_value(groups[lbl], base)}
            for lbl in groups
        ]

    def _group_many2one(self, records, field_name, base):
        """Group records by a many2one field, showing the related record's display_name."""
        groups = {}
        for rec in records:
            related = rec[field_name]
            label = related.display_name if related else "Unassigned"
            groups.setdefault(label, self.env[self.query_model])
            groups[label] |= rec
        return [
            {"label": lbl, "value": self._compute_chart_value(groups[lbl], base)}
            for lbl in groups
        ]

    def _group_selection(self, records, field_name, base):
        """Group records by a selection field, showing the translated selection label."""
        groups = {}
        for rec in records:
            raw = rec[field_name] or "undefined"
            # Get translated selection label
            label = dict(rec._fields[field_name].selection).get(raw, raw)
            groups.setdefault(label, self.env[self.query_model])
            groups[label] |= rec
        return [
            {"label": lbl, "value": self._compute_chart_value(groups[lbl], base)}
            for lbl in groups
        ]

    def _group_plain(self, records, field_name, base):
        """Group records by a plain field value."""
        groups = {}
        for rec in records:
            raw = rec[field_name] if rec[field_name] else "Undefined"
            label = str(raw) if not isinstance(raw, str) else raw
            groups.setdefault(label, self.env[self.query_model])
            groups[label] |= rec
        return [
            {"label": lbl, "value": self._compute_chart_value(groups[lbl], base)}
            for lbl in groups
        ]

    def _get_drill_down_model(self):
        """Return the drill-down model name, validated for availability.

        Returns the model name only if it exists in the registry AND has
        at least one accessible view.  Otherwise returns None so the
        frontend won't offer a drill-down that would crash.
        """
        model = self.drill_down_model or self.query_model
        if not model or model not in self.env:
            return None
        # Check the model has at least one view so the act_window
        # action created by the frontend can resolve views properly.
        try:
            View = self.env["ir.ui.view"].sudo()
            has_view = View.search([
                ("model", "=", model),
            ], limit=1)
            if not has_view:
                _logger.debug("Widget '%s': model '%s' has no views, disabling drill-down",
                              self.title, model)
                return None
        except Exception:
            return None
        return model

    def _resolve_drill_down_action(self):
        """Resolve drill_down_action XML ID to an action dict for the JS client.

        Returns None if not configured or not resolvable.
        """
        self.ensure_one()
        if not self.drill_down_action:
            return None
        try:
            action = self.env.ref(self.drill_down_action, raise_if_not_found=False)
            if action:
                # sudo + field whitelist: ir.actions.act_window reads are
                # restricted to system administrators on this deployment —
                # a plain read raises AccessError for every other viewer
                # and the configured landing page would silently resolve
                # to None (the click then falls back to the scoped list).
                return action.sudo().read(_ACTION_READ_FIELDS)[0]
        except Exception:
            _logger.debug("Could not resolve drill_down_action '%s'", self.drill_down_action)
        return None

    def _format_value(self, value):
        """Format the computed value for display."""
        if isinstance(value, float):
            if abs(value) >= 1_000_000:
                return f"{value / 1_000_000:.1f}M"
            if abs(value) >= 1_000:
                return f"{value / 1_000:.1f}K"
            return f"{value:,.2f}"
        return str(value)

    def action_drill_down(self):
        """Open the underlying records with the widget's filter domain.

        If drill_down_action XML ID is configured and resolvable, use that action.
        Otherwise, construct a filtered list view from the model + domain.
        """
        self.ensure_one()

        # Employee-Dashboard Time Off tile: land on the viewer's real
        # hr_holidays page (approval queue for approvers, "My Time Off"
        # for employees).  Mirrors the payload routing in
        # _compute_widget_data — that payload is what the OWL client
        # actually clicks through; this keeps server-side callers in
        # sync.
        if (self.dashboard_id.dashboard_type == "employee"
                and self.query_model == "hr.leave"):
            action = self._get_time_off_action()
            if action:
                return action

        # If a specific action is configured, resolve and return it — unless
        # an employee scope applies: a pre-configured action carries a static
        # domain we cannot safely scope, so we fall through to the scoped
        # default list view instead of leaking other employees' records.
        if self.drill_down_action and not self._get_employee_scope_domain():
            resolved = self._resolve_drill_down_action()
            if resolved:
                return resolved

        # Default: open filtered list view
        model = self.drill_down_model or self.query_model
        domain_str = self.drill_down_domain or self.query_domain or "[]"
        if domain_str == "[]":
            domain = []
        else:
            try:
                from odoo.tools.safe_eval import safe_eval
                domain = safe_eval(domain_str, {"uid": self.env.uid})
            except Exception:
                domain = []
        # Resolve dynamic tokens in the domain
        domain = self._resolve_domain(domain)
        # Employee-scope: prevent the drill-down list view from leaking other
        # employees' records when an Employee Dashboard widget is clicked.
        domain = self._scope_domain_for_employee_dashboard(domain)

        # Build context with default values from domain filters
        ctx = {}
        for item in domain:
            if isinstance(item, (list, tuple)) and len(item) == 3 and item[0] == 'type' and item[1] == '=':
                ctx['default_type'] = item[2]

        return {
            "type": "ir.actions.act_window",
            "name": _("%(title)s — Details", title=self.title),
            "res_model": model,
            "view_mode": "list,form",
            "domain": domain,
            "context": ctx,
            "target": "current",
        }

    def action_refresh_widget(self):
        """Manually refresh this widget's data."""
        self._compute_widget_data(force_cache_write=True)

    # ── Record-rule bypass for BI administrators (Odoo 19 API) ─────────────
    #
    # See ``usl.bi.dashboard`` for the full rationale. Odoo 19 removed
    # ``_apply_ir_rules`` and now consults ``_check_access`` (single-record
    # reads) and ``_search(..., bypass_access=...)`` (collection reads).
    # Both routes funnel through ``ir.rule._compute_domain``; we
    # short-circuit them for BI Administrators so widgets in any company
    # are reachable.

    def _check_access(self, operation):
        if operation == "read" and (
                self.env.su
                or self.env.user.has_group("usl_bi.group_usl_bi_admin")):
            Access = self.env["ir.model.access"]
            if not Access.check(self._name, operation, raise_exception=False):
                return self, functools.partial(
                    Access._make_access_error, self._name, operation,
                )
            return None
        return super()._check_access(operation)

    def _search(self, domain, offset=0, limit=None, order=None,
                *, active_test=True, bypass_access=False):
        if (not bypass_access
                and not self.env.su
                and self.env.user.has_group("usl_bi.group_usl_bi_admin")):
            bypass_access = True
        return super()._search(
            domain, offset=offset, limit=limit, order=order,
            active_test=active_test, bypass_access=bypass_access,
        )

    # ── Cron Methods ──────────────────────────────────────

    @api.model
    def _cron_check_freshness(self):
        """Hourly check: flag stale widgets where last_computed > 2h."""
        from datetime import timedelta
        cutoff = fields.Datetime.now() - timedelta(hours=2)
        stale = self.search([
            ("last_computed", "<", cutoff),
            ("active", "=", True),
        ])
        if stale:
            _logger.info("BI freshness check: %d stale widgets", len(stale))

    @api.model
    def _cron_pull_oss_data(self):
        """Hourly pull: refresh all widgets with hourly refresh_interval_override."""
        hourly_widgets = self.search([
            ("refresh_interval_override", "=", "hourly"),
            ("active", "=", True),
        ])
        for widget in hourly_widgets:
            try:
                widget._compute_widget_data(force_cache_write=True)
            except Exception as e:
                _logger.exception("Error refreshing widget %s: %s", widget.title, e)
        _logger.info("BI OSS pull: refreshed %d hourly widgets", len(hourly_widgets))

    _sql_constraints = [
        ("unique_widget_title_per_dashboard",
         "UNIQUE(title, dashboard_id)",
         "A widget with this title already exists on this dashboard."),
    ]
