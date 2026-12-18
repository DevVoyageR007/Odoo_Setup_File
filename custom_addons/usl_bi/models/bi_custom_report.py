# usl_bi/models/bi_custom_report.py

import functools
import json
import logging
from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class BICustomReport(models.Model):
    _name = "usl.bi.custom.report"
    _description = "BI Custom Report (Self-Service Report Builder)"
    _inherit = ["mail.thread"]
    _order = "create_date DESC"
    _rec_name = "name"
    _check_company_auto = True

    name = fields.Char(string="Report Name", required=True, index=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company", default=lambda self: self.env.company,
        required=True, index=True,
    )
    user_id = fields.Many2one(
        "res.users", string="Created By",
        default=lambda self: self.env.user, index=True,
    )

    # ── Report Configuration ──────────────────────────────

    query_model = fields.Char(string="Base Model", required=True)
    field_ids_json = fields.Text(
        string="Selected Fields (JSON)",
        help="JSON list of field names to include in the report.",
    )
    filter_domain_json = fields.Text(
        string="Filter Domain (JSON)", default="[]",
    )
    group_by_json = fields.Text(
        string="Group By (JSON)",
        help="JSON list of field names for grouping.",
    )
    sort_by = fields.Char(string="Sort By")
    sort_order = fields.Selection([
        ("asc", "Ascending"), ("desc", "Descending"),
    ], default="asc")

    # ── Display ───────────────────────────────────────────

    chart_type = fields.Selection([
        ("table", "Table"), ("bar", "Bar Chart"),
        ("line", "Line Chart"), ("pie", "Pie Chart"),
    ], string="Default View", default="table")
    is_shared = fields.Boolean(
        string="Shared Report",
        help="If checked, other users in the same group can view this report.",
    )
    shared_group_ids = fields.Many2many(
        "res.groups", string="Shared With Groups",
    )
    description = fields.Text(string="Description")

    _sql_constraints = [
        ("unique_report_name_per_user",
         "UNIQUE(name, user_id)",
         "You already have a custom report with this name."),
    ]

    # ── Actions ───────────────────────────────────────────

    def action_execute_report(self):
        """Execute this custom report and return results."""
        self.ensure_one()
        try:
            domain = json.loads(self.filter_domain_json or "[]")
        except json.JSONDecodeError:
            domain = []

        try:
            fields_list = json.loads(self.field_ids_json or "[]")
        except json.JSONDecodeError:
            fields_list = ["id", "name"]

        if self.query_model not in self.env:
            raise UserError(_("Model '%s' is not available.", self.query_model))

        records = self.env[self.query_model].search(domain)
        if self.sort_by:
            order = self.sort_by if self.sort_order == "asc" else f"{self.sort_by} desc"
            records = records.sorted(order)

        return {
            "type": "ir.actions.act_window",
            "name": self.name,
            "res_model": self.query_model,
            "view_mode": "list,pivot,graph",
            "domain": domain,
            "target": "current",
        }

    def action_export_report(self, export_format="xlsx"):
        """Export this custom report."""
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": _("Export Report"),
            "res_model": "usl.bi.export.wizard",
            "view_mode": "form",
            "target": "new",
            "context": {
                "default_custom_report_id": self.id,
                "default_export_format": export_format,
            },
        }

    # ── Record-rule bypass for BI administrators (Odoo 19 API) ─────────────
    # See ``usl.bi.dashboard`` for the full rationale.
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
