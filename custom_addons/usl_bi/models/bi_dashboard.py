# usl_bi/models/bi_dashboard.py

import functools
import logging
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)


class BIDashboard(models.Model):
    _name = "usl.bi.dashboard"
    _description = "BI Dashboard"
    _inherit = ["mail.thread"]
    _order = "sequence ASC, name ASC"
    _rec_name = "name"
    # Keep _check_company_auto = True so non-admin writes are validated
    # against ``user.company_ids`` (the ir.rule only enforces READ scoping
    # in this module). The admin bypass for reads lives in the
    # ``_check_access`` and ``_search`` overrides below.
    _check_company_auto = True

    name = fields.Char(
        string="Dashboard Name",
        required=True,
        index=True,
    )
    active = fields.Boolean(default=True)
    # company_id is OPTIONAL on purpose: a dashboard with no company is
    # SHARED across every company (standard Odoo convention). The seeded
    # role dashboards (Executive, Financial, …) are shared — every user
    # opens the SAME dashboard record and the widgets scope their DATA by
    # the viewer's own allowed companies (see
    # ``usl.bi.dashboard.widget._get_company_scope_domain``). A dashboard
    # created with a company stays company-private via the record rule.
    company_id = fields.Many2one(
        "res.company", string="Company",
        default=lambda self: self.env.company,
        index=True,
    )

    # ── Configuration ─────────────────────────────────────

    sequence = fields.Integer(string="Menu Sequence", default=10)
    role_group_id = fields.Many2one(
        "res.groups", string="Role Group",
        help="Security group that can access this dashboard.",
        index=True,
    )
    user_ids = fields.Many2many(
        "res.users", "usl_bi_dashboard_user_rel", "dashboard_id", "user_id",
        string="Assigned Users",
        copy=False,
        help="Users that can open this dashboard. Applies to users whose BI "
             "Dashboard access level is User; administrators always have access.",
    )
    menu_id = fields.Many2one(
        "ir.ui.menu", string="Submenu",
        readonly=True, copy=False,
        help="Auto-generated submenu entry under the BI root menu.",
    )
    action_id = fields.Many2one(
        "ir.actions.client", string="Client Action",
        readonly=True, copy=False,
        help="Auto-generated ir.actions.client that opens the renderer.",
    )
    dashboard_type = fields.Selection([
        ("executive", "Executive (Chairman/CTO)"),
        ("management", "Management (GM)"),
        ("financial", "Financial (AM)"),
        ("project", "Project (PM)"),
        ("sales", "Sales (BDM)"),
        ("hr", "HR"),
        ("engineering_dora", "Engineering DORA (CTO/PH/TL)"),
        ("qa", "QA / Quality (QA Engineer/Lead)"),
        ("saas", "SaaS (CSM)"),
        ("customer_success", "Customer Success (CSM)"),
        ("practice_scorecard", "Practice Scorecard (PH)"),
        ("programme", "Programme (PD)"),
        ("purchase", "Purchase"),
        ("inventory", "Inventory"),
        ("crm", "CRM"),
        ("marketing", "Marketing"),
        ("employee", "Employee Self-Service"),
        ("portal_client", "Client Portal"),
        ("portal_vendor", "Vendor Portal"),
        ("system_health", "System Health"),
        ("custom", "Custom"),
    ], string="Dashboard Type", required=True, index=True)
    refresh_interval = fields.Selection([
        ("realtime", "Real-time"),
        ("5min", "Every 5 Minutes"),
        ("hourly", "Hourly"),
        ("daily", "Daily"),
        ("manual", "Manual Only"),
    ], string="Refresh Interval", default="realtime")
    description = fields.Text(string="Description")
    include_inter_company = fields.Boolean(
        string="Include Inter-Company",
        help="Show consolidated data across all companies.",
    )

    # ── Relations ─────────────────────────────────────────

    widget_ids = fields.One2many(
        "usl.bi.dashboard.widget", "dashboard_id",
        string="Widgets",
    )
    widget_count = fields.Integer(
        string="Widget Count", compute="_compute_widget_count",
    )

    @api.depends("widget_ids")
    def _compute_widget_count(self):
        for rec in self:
            rec.widget_count = len(rec.widget_ids)

    # ── Menu Sync ─────────────────────────────────────────
    # Each usl.bi.dashboard record owns one submenu under the BI root menu.
    # The menu is created on record create, kept in sync on write, and
    # removed on unlink or when the record is archived. The submenu opens an
    # ir.actions.client that loads the dashboard renderer with this record's
    # id and type — no XML menu items per dashboard required.

    _ROOT_MENU_XMLID = "usl_bi.menu_usl_bi_root"

    def _get_or_create_action(self):
        """Return an ir.actions.client record routing to the BI renderer."""
        self.ensure_one()
        if self.action_id:
            return self.action_id
        action = self.env["ir.actions.client"].create({
            "name": self.name,
            "tag": "usl_bi_dashboard_renderer",
            "params": {
                "dashboard_type": self.dashboard_type,
                "dashboard_id": self.id,
            },
        })
        self.with_context(skip_menu_sync=True).write({"action_id": action.id})
        return action

    def _create_menu(self):
        self.ensure_one()
        if self.menu_id:
            return self.menu_id
        root = self.env.ref(self._ROOT_MENU_XMLID, raise_if_not_found=False)
        if not root:
            _logger.warning("BI root menu not found, cannot create submenu for %s", self.name)
            return self.env["ir.ui.menu"]
        action = self._get_or_create_action()
        menu = self.env["ir.ui.menu"].create({
            "name": self.name,
            "parent_id": root.id,
            "sequence": self.sequence or 10,
            "action": f"ir.actions.client,{action.id}",
        })
        self.with_context(skip_menu_sync=True).write({"menu_id": menu.id})
        return menu

    def _update_menu(self, vals):
        for rec in self:
            if not rec.menu_id:
                if rec.active:
                    rec._create_menu()
                continue
            menu_vals = {}
            if "name" in vals:
                menu_vals["name"] = vals["name"]
            if "sequence" in vals:
                menu_vals["sequence"] = vals["sequence"] or 10
            if "active" in vals:
                menu_vals["active"] = bool(vals["active"])
            if menu_vals:
                rec.menu_id.with_context(skip_dashboard_sync=True).write(menu_vals)
            elif vals.get("active") is False:
                rec.menu_id.with_context(skip_dashboard_sync=True).write({"active": False})

    def _unlink_menu(self):
        for rec in self:
            if rec.menu_id:
                rec.menu_id.unlink()
            if rec.action_id:
                rec.action_id.unlink()

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        if not self.env.context.get("skip_menu_sync"):
            for rec in records:
                if rec.active:
                    rec._create_menu()
        return records

    def write(self, vals):
        records = super().write(vals)
        if self.env.context.get("skip_menu_sync"):
            return records
        if any(k in vals for k in ("name", "sequence", "active", "dashboard_type")):
            for rec in self:
                rec._update_menu(vals)
        return records

    def unlink(self):
        if not self.env.context.get("skip_menu_sync"):
            self._unlink_menu()
        return super().unlink()

    @api.constrains("dashboard_type", "company_id", "active")
    def _check_unique_active_dashboard_type_per_company(self):
        if self.env.context.get("install_mode"):
            return
        for rec in self:
            if not rec.active:
                continue
            dup = self.search([
                ("id", "!=", rec.id),
                ("dashboard_type", "=", rec.dashboard_type),
                ("company_id", "=", rec.company_id.id),
                ("active", "=", True),
            ], limit=1)
            if dup:
                raise ValidationError(_(
                    "An active dashboard of this type already exists for this company."
                ))

    # ── Public API (called from JS client action) ─────────

    # Profile group XML IDs → dashboard types (priority order: first match wins)
    PROFILE_TO_DASHBOARD = [
        ("usl_security_profile.group_profile_admin", "executive"),
        ("usl_security_profile.group_profile_chairman", "executive"),
        ("usl_security_profile.group_profile_gm", "executive"),
        ("usl_security_profile.group_profile_finance", "financial"),
        ("usl_security_profile.group_profile_hr", "hr"),
        ("usl_security_profile.group_profile_engineering", "engineering_dora"),
        ("usl_security_profile.group_profile_delivery", "project"),
        ("usl_security_profile.group_profile_quality_release", "qa"),
        ("usl_security_profile.group_profile_sales", "sales"),
        ("usl_security_profile.group_profile_csm", "customer_success"),
        ("usl_security_profile.group_profile_marketing", "marketing"),
        ("usl_security_profile.group_profile_saas", "saas"),
        ("usl_security_profile.group_profile_portal", "portal_client"),
        # Real module groups (usl_security_profile is not installed on this
        # deployment — its entries above simply never match).
        ("usl_engineering.group_usl_engineering_practice_head", "engineering_dora"),
        ("usl_engineering.group_usl_engineering_tech_lead", "engineering_dora"),
        ("usl_engineering.group_usl_engineering_engineer", "engineering_dora"),
        ("usl_saas.group_usl_saas_manager", "saas"),
        ("usl_saas.group_usl_saas_user", "saas"),
        ("usl_csm.group_usl_csm_manager", "customer_success"),
        ("usl_csm.group_usl_csm_user", "customer_success"),
        ("usl_test.group_usl_qa_administrator", "qa"),
        ("usl_test.group_usl_qa_engineer", "qa"),
        ("usl_psa.group_psa_manager", "programme"),
        ("usl_bi.group_usl_bi_executive", "executive"),
        ("usl_bi.group_usl_bi_financial", "financial"),
        ("usl_bi.group_usl_bi_management", "management"),
        ("usl_bi.group_usl_bi_purchase", "purchase"),
        ("usl_bi.group_usl_bi_inventory", "inventory"),
        ("usl_bi.group_usl_bi_crm", "crm"),
        ("usl_bi.group_usl_bi_employee", "employee"),
        ("usl_bi.group_usl_bi_portal_client", "portal_client"),
        ("usl_bi.group_usl_bi_portal_vendor", "portal_vendor"),
        ("usl_bi.group_usl_bi_system_health", "system_health"),
        ("account.group_account_user", "financial"),
        ("account.group_account_manager", "financial"),
        ("sales_team.group_sale_salesman", "sales"),
        ("sales_team.group_sale_manager", "sales"),
        ("hr.group_hr_user", "hr"),
        ("hr.group_hr_manager", "hr"),
        ("project.group_project_user", "project"),
        ("project.group_project_manager", "project"),
        ("purchase.group_purchase_user", "purchase"),
        ("purchase.group_purchase_manager", "purchase"),
        ("stock.group_stock_user", "inventory"),
        ("stock.group_stock_manager", "inventory"),
        ("base.group_system", "system_health"),
    ]

    DASHBOARD_TYPE_GROUPS = {
        "executive": (
            "usl_security_profile.group_profile_chairman",
            "usl_security_profile.group_profile_admin",
            "usl_bi.group_usl_bi_executive",
        ),
        "management": (
            "usl_security_profile.group_profile_gm",
            "usl_bi.group_usl_bi_management",
            "usl_bi.group_usl_bi_executive",
        ),
        "financial": (
            "usl_security_profile.group_profile_finance",
            "usl_bi.group_usl_bi_financial",
            "account.group_account_user",
            "account.group_account_manager",
        ),
        "project": (
            "usl_security_profile.group_profile_delivery",
            "project.group_project_user",
            "project.group_project_manager",
        ),
        "sales": (
            "usl_security_profile.group_profile_sales",
            "sales_team.group_sale_salesman",
            "sales_team.group_sale_manager",
        ),
        "hr": (
            "usl_security_profile.group_profile_hr",
            "hr.group_hr_user",
            "hr.group_hr_manager",
        ),
        "engineering_dora": (
            "usl_security_profile.group_profile_engineering",
            "usl_engineering.group_usl_engineering_practice_head",
            "usl_engineering.group_usl_engineering_tech_lead",
            "usl_engineering.group_usl_engineering_engineer",
            "usl_engineering.group_usl_engineering_admin",
        ),
        "qa": (
            "usl_test.group_usl_qa_engineer",
            "usl_test.group_usl_qa_administrator",
            "usl_security_profile.group_profile_quality_release",
            "usl_bi.group_usl_bi_qa",
        ),
        "saas": (
            "usl_security_profile.group_profile_saas",
            "usl_saas.group_usl_saas_user",
            "usl_saas.group_usl_saas_manager",
        ),
        "customer_success": (
            "usl_security_profile.group_profile_csm",
            "usl_csm.group_usl_csm_user",
            "usl_csm.group_usl_csm_manager",
        ),
        "practice_scorecard": (
            "usl_security_profile.group_profile_engineering",
            "usl_security_profile.group_profile_delivery",
            "usl_engineering.group_usl_engineering_practice_head",
        ),
        "programme": (
            "usl_security_profile.group_profile_gm",
            "usl_security_profile.group_profile_delivery",
            "usl_psa.group_psa_manager",
            "project.group_project_manager",
        ),
        "purchase": (
            "usl_bi.group_usl_bi_purchase",
            "purchase.group_purchase_user",
            "purchase.group_purchase_manager",
        ),
        "inventory": (
            "usl_bi.group_usl_bi_inventory",
            "stock.group_stock_user",
            "stock.group_stock_manager",
        ),
        "crm": (
            "usl_bi.group_usl_bi_crm",
            "usl_security_profile.group_profile_sales",
            "usl_security_profile.group_profile_csm",
            "usl_security_profile.group_profile_marketing",
        ),
        "marketing": (
            "usl_security_profile.group_profile_marketing",
            "usl_marketing.group_marketing_user",
            "usl_marketing.group_marketing_manager",
            "usl_bi.group_usl_bi_crm",
        ),
        "employee": (
            "usl_bi.group_usl_bi_employee",
            "usl_security_profile.group_profile_finance",
            "usl_security_profile.group_profile_hr",
            "usl_security_profile.group_profile_engineering",
            "usl_security_profile.group_profile_delivery",
            "usl_security_profile.group_profile_quality_release",
            "usl_security_profile.group_profile_sales",
            "usl_security_profile.group_profile_csm",
            "usl_security_profile.group_profile_marketing",
            "usl_security_profile.group_profile_saas",
        ),
        "portal_client": (
            "usl_bi.group_usl_bi_portal_client",
            "usl_security_profile.group_profile_portal",
        ),
        "portal_vendor": (
            "usl_bi.group_usl_bi_portal_vendor",
        ),
        "system_health": (
            "usl_bi.group_usl_bi_system_health",
            "base.group_system",
        ),
    }

    @api.model
    def _get_user_group_xmlids(self, user=None):
        """Return the set of external XML IDs for a user's effective groups."""
        user = user or self.env.user
        groups = user.all_group_ids
        ext_ids = groups.get_external_id()
        return {xmlid for xmlid in ext_ids.values() if xmlid}

    @api.model
    def _user_has_any_group(self, xmlids, user=None):
        """Check whether the user belongs to any of the given group XML IDs."""
        if not xmlids:
            return True
        user_xmlids = self._get_user_group_xmlids(user)
        for xmlid in xmlids:
            if xmlid in user_xmlids:
                return True
            short = xmlid.split(".", 1)[-1]
            if short in user_xmlids:
                return True
        return False

    @api.model
    def user_can_access_dashboard(self, dashboard, user=None):
        """Authoritative per-record access check.

        Administrators see everything; everyone else is restricted to the
        dashboards explicitly assigned to them (res.users.bi_dashboard_ids).
        """
        user = user or self.env.user
        if user.has_group("usl_bi.group_usl_bi_admin"):
            return True
        # sudo: this method IS the access decision (used by the menu filter
        # and check_dashboard_access), so it must not itself be blocked by
        # the read record rules it enforces — an unassigned dashboard read
        # would raise AccessError and knock _visible_menu_ids onto its
        # group-based fallback.
        dashboard = self.sudo().browse(dashboard) if isinstance(dashboard, int) else dashboard.sudo()
        if not dashboard or not dashboard.exists() or not dashboard.active:
            return False
        return dashboard.id in user.sudo().bi_dashboard_ids.ids

    @api.model
    def user_can_access_dashboard_type(self, dashboard_type, user=None):
        """Return True if the user may view the given dashboard type."""
        user = user or self.env.user
        if user.has_group("usl_bi.group_usl_bi_admin"):
            return True
        if dashboard_type == "custom":
            return user.has_group("usl_bi.group_usl_bi_analyst")
        allowed_groups = self.DASHBOARD_TYPE_GROUPS.get(dashboard_type)
        if allowed_groups is None:
            return user.has_group("usl_bi.group_usl_bi_viewer")
        return self._user_has_any_group(allowed_groups, user)

    @api.model
    def check_dashboard_access(self, dashboard_id):
        """Return access status for a dashboard (used by the OWL client)."""
        dashboard = self.browse(dashboard_id)
        if not dashboard.exists():
            return {"allowed": False, "reason": "not_found"}
        allowed = self.user_can_access_dashboard(dashboard)
        return {
            "allowed": allowed,
            "dashboard_type": dashboard.dashboard_type,
            "reason": False if allowed else "forbidden",
        }

    @api.model
    def get_accessible_dashboard_types(self, user=None):
        """Return dashboard types the user is allowed to open.

        Administrators: every type. Otherwise: the types of the dashboards
        assigned to the user (record rules still apply on top).
        """
        user = user or self.env.user
        if user.has_group("usl_bi.group_usl_bi_admin"):
            return [
                dash_type for dash_type, _label in self._fields["dashboard_type"].selection
            ]
        # Rule-visible slice of the assigned set (keeps company scoping).
        assigned = self.with_user(user).search(
            [("id", "in", user.sudo().bi_dashboard_ids.ids)],
        )
        types = []
        for dash_type, _label in self._fields["dashboard_type"].selection:
            if any(d.dashboard_type == dash_type for d in assigned):
                types.append(dash_type)
        return types

    @api.model
    def get_dashboard_widget_data(self, dashboard_id):
        """Return computed widget data for the dashboard renderer.

        Called from the OWL client action via RPC.
        Returns a list of widget data dicts ready for rendering.
        """
        dashboard = self.browse(dashboard_id)
        if not dashboard.exists():
            return []
        if not self.user_can_access_dashboard(dashboard):
            return []
        base = self.env["usl.bi.dashboard.base"]
        return base._get_dashboard_widgets(dashboard_id)

    @api.model
    def get_dashboard_by_type(self, dashboard_type, company_id=None):
        """Find a dashboard by type and return its data for menu-directed navigation."""
        if not company_id:
            company_id = self.env.company.id
        dashboard = self.search([
            ("dashboard_type", "=", dashboard_type),
            ("company_id", "=", company_id),
        ], limit=1)
        if not dashboard:
            # Shared dashboards (company_id = False) are the canonical
            # seeded records in the multi-company design: prefer them over
            # some other company's owned dashboard.
            dashboard = self.search([
                ("dashboard_type", "=", dashboard_type),
                ("company_id", "=", False),
            ], limit=1)
        if not dashboard:
            # Fall back to any company
            dashboard = self.search([
                ("dashboard_type", "=", dashboard_type),
            ], limit=1)
        return dashboard.id if dashboard else False

    # ── Actions ───────────────────────────────────────────

    def action_refresh_dashboard(self):
        """Refresh all widget data for this dashboard."""
        self.ensure_one()
        for widget in self.widget_ids.filtered("active"):
            widget._compute_widget_data(force_cache_write=True)
        _logger.info("Dashboard refreshed: %s", self.name)

    def action_open_dashboard(self):
        """Return the action to view this dashboard."""
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.name,
            "res_model": "usl.bi.dashboard",
            "res_id": self.id,
            "view_mode": "form",
            "target": "current",
        }

    def action_view_dashboard(self):
        """Open the visual KPI dashboard (client action)."""
        self.ensure_one()
        return {
            "type": "ir.actions.client",
            "tag": "usl_bi_dashboard_renderer",
            "name": self.name,
            "params": {
                "dashboard_id": self.id,
            },
            "target": "current",
        }

    # ── Smart Role-Based Home Action ─────────────────────

    @api.model
    def action_smart_home(self):
        """Return the role-appropriate dashboard for users who opted in via Home Action.

        Only used when res.users.action_id is explicitly set to the smart home
        client action. Does not override standard Odoo Apps landing for other users.
        """
        user = self.env.user
        is_admin = user.has_group("usl_bi.group_usl_bi_admin")
        assigned_ids = user.sudo().bi_dashboard_ids.ids
        # Ordered preference: profile hint first, then any assigned type.
        preferred = self._resolve_user_dashboard_type(user)
        candidates = [preferred] if preferred else []
        candidates += [t for t in self.get_accessible_dashboard_types(user) if t != preferred]
        dashboard_id = False
        for dashboard_type in candidates:
            domain = [("dashboard_type", "=", dashboard_type)]
            if not is_admin:
                domain.append(("id", "in", assigned_ids))
            dashboard = self.search(domain, limit=1)
            if dashboard:
                dashboard_id = dashboard.id
                break
        if not dashboard_id:
            return self.env.ref("base.action_client_base_menu").read()[0]
        dashboard = self.browse(dashboard_id)
        return {
            "type": "ir.actions.client",
            "tag": "usl_bi_dashboard_renderer",
            "name": dashboard.name or "Dashboard",
            "params": {
                "dashboard_id": dashboard_id,
                "dashboard_type": dashboard_type,
            },
            "target": "current",
        }

    @api.model
    def _resolve_user_dashboard_type(self, user):
        """Map a user's security groups to a preferred dashboard type.

        Priority order: first matching profile group that is actually
        accessible to the user wins. Returns the dashboard_type string
        (e.g. 'executive', 'financial'), or False when nothing is accessible.
        """
        group_xmlids = self._get_user_group_xmlids(user)
        accessible = self.get_accessible_dashboard_types(user)

        for xmlid, dash_type in self.PROFILE_TO_DASHBOARD:
            short = xmlid.split(".", 1)[-1]
            if xmlid in group_xmlids or short in group_xmlids:
                if dash_type in accessible:
                    return dash_type

        return accessible[0] if accessible else False

    def action_export_dashboard(self, export_format="xlsx"):
        """Export this dashboard's widget data."""
        self.ensure_one()
        # Delegates to the export wizard
        return {
            "type": "ir.actions.act_window",
            "name": _("Export Dashboard"),
            "res_model": "usl.bi.export.wizard",
            "view_mode": "form",
            "target": "new",
            "context": {
                "default_dashboard_id": self.id,
                "default_export_format": export_format,
            },
        }

    # ── Record-rule bypass for BI administrators (Odoo 19 API) ─────────────
    #
    # Odoo 19 reorganised record-rule enforcement. The old hook
    # ``BaseModel._apply_ir_rules(query, mode='read')`` was removed; in its
    # place, ``BaseModel._check_access(operation)`` is consulted by
    # ``check_access()`` / ``fetch()`` for single-record reads, and
    # ``BaseModel._search(..., bypass_access=...)`` is consulted by
    # ``search()`` / ``_read_group()`` / ``search_count()`` for collection
    # reads. Both routes funnel through ``ir.rule._compute_domain()`` to
    # build the security domain; we short-circuit them here so the BI
    # Administrator can read across every company in the deployment.
    #
    # Model-level ACLs (``ir.model.access``) are still enforced — admin
    # privileges are already granted via the BI group's ACL lines in
    # ``security/ir.model.access.csv``, so we keep that layer intact.
    #
    # Why two overrides instead of one?
    # ---------------------------------
    # ``_check_access`` covers browse → fetch → check_access('read').
    # ``_search``       covers search / search_count / _read_group.
    # Both go through ``ir.rule._compute_domain``; bypassing only one
    # leaves the AccessError for the other path.

    def _check_access(self, operation):
        """Bypass ir.rule for BI administrators on read operations.

        The base implementation in Odoo 19 calls
        ``ir.rule._compute_domain(self._name, operation)`` and returns
        the subset of ``self`` that violates the resulting rule
        expression. We return ``None`` for BI Administrators on reads,
        signalling "no forbidden records" — without ever calling the
        base method, so the company rule never has a chance to filter.
        """
        if operation == "read" and (
                self.env.su
                or self.env.user.has_group("usl_bi.group_usl_bi_admin")):
            # Model ACL still applies even on bypass.
            Access = self.env["ir.model.access"]
            if not Access.check(self._name, operation, raise_exception=False):
                return self, functools.partial(
                    Access._make_access_error, self._name, operation,
                )
            return None
        return super()._check_access(operation)

    def _search(self, domain, offset=0, limit=None, order=None,
                *, active_test=True, bypass_access=False):
        """Bypass rule-domain injection for BI administrators.

        The base implementation in Odoo 19 (see
        ``odoo/orm/models.py`` line ~5374) appends
        ``ir.rule._compute_domain(self._name, 'read')`` to the SQL
        ``WHERE`` clause whenever ``bypass_access`` is False. We flip
        ``bypass_access`` to True for BI Administrators so that
        company rules are not added — the resulting query returns the
        full unfiltered dataset, then the calling code uses it
        directly.
        """
        if (not bypass_access
                and not self.env.su
                and self.env.user.has_group("usl_bi.group_usl_bi_admin")):
            bypass_access = True
        return super()._search(
            domain, offset=offset, limit=limit, order=order,
            active_test=active_test, bypass_access=bypass_access,
        )
