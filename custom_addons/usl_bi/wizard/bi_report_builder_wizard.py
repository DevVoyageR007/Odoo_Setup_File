# usl_bi/wizard/bi_report_builder_wizard.py

import json
import logging
from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class BIReportBuilderWizard(models.TransientModel):
    _name = "usl.bi.report.builder.wizard"
    _description = "Self-Service Report Builder"

    name = fields.Char(string="Report Name", required=True)
    query_model = fields.Char(string="Base Model", required=True)
    field_ids_json = fields.Text(
        string="Selected Fields",
        help="JSON list of field names. Example: ['name','amount_total','state']",
    )
    filter_domain_json = fields.Text(
        string="Filters", default="[]",
        help="JSON domain string. Example: [['state','=','done']]",
    )
    group_by_json = fields.Text(string="Group By")
    chart_type = fields.Selection([
        ("table", "Table"), ("bar", "Bar Chart"),
        ("line", "Line Chart"), ("pie", "Pie Chart"),
    ], string="View", default="table")
    sort_by = fields.Char(string="Sort By")
    sort_order = fields.Selection([
        ("asc", "Ascending"), ("desc", "Descending"),
    ], default="asc")
    description = fields.Text(string="Description")
    is_shared = fields.Boolean(string="Share with Others")

    def action_preview(self):
        """Preview the report without saving."""
        self.ensure_one()
        try:
            domain = json.loads(self.filter_domain_json or "[]")
        except json.JSONDecodeError:
            domain = []

        if self.query_model not in self.env:
            raise UserError(_("Model '%s' is not available.", self.query_model))

        return {
            "type": "ir.actions.act_window",
            "name": _("Preview: %(name)s", name=self.name),
            "res_model": self.query_model,
            "view_mode": "list,pivot,graph",
            "domain": domain,
            "target": "current",
        }

    def action_save_report(self):
        """Save as a custom report."""
        self.ensure_one()
        report = self.env["usl.bi.custom.report"].create({
            "name": self.name,
            "query_model": self.query_model,
            "field_ids_json": self.field_ids_json,
            "filter_domain_json": self.filter_domain_json,
            "group_by_json": self.group_by_json,
            "chart_type": self.chart_type,
            "sort_by": self.sort_by,
            "sort_order": self.sort_order,
            "description": self.description,
            "is_shared": self.is_shared,
        })
        return {
            "type": "ir.actions.act_window",
            "name": _("Report Saved"),
            "res_model": "usl.bi.custom.report",
            "res_id": report.id,
            "view_mode": "form",
            "target": "current",
        }
